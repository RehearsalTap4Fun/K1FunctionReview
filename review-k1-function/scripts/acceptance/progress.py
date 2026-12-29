"""Requirement-level version progress and a durable notification outbox.

The coordinator records conclusions, never individual testcase completions.
Network delivery is outside the ledger transaction; ambiguous sends need readback.
"""
from contextlib import contextmanager
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
import os
from pathlib import Path
import re
import time

from .core import WorkflowError, atomic_json, canonical_hash, file_hash, read_json, reject_formal_write, require
from .presentation import details, failure_message, summary_message
from .owners import owner_names, apply_mentions
from .old_client import assessment

MODES = {'development': '功能验收', 'mainline_regression': '版本日验收'}
STATUSES = {'pending', 'running', 'waiting_compatibility', 'passed', 'failed', 'blocked'}
FINAL = {'passed', 'failed', 'blocked'}
LABELS = {'passed': '通过', 'failed': '未通过', 'blocked': '阻塞'}


def stamp():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def text(value):
    return isinstance(value, str) and bool(value.strip())


def separate_roles(source):
    version = str(source.get('sheetName') or source.get('versionLabel') or '')
    return bool(re.fullmatch(r'[0-9]{3,8}', version)) and int(version) >= 608


def execution_for(request):
    execution = request.get('execution')
    if execution is None and request.get('status') in ('pending', 'blocked'):
        return None  # Released or blocked before an execution device was available.
    keys = ('device', 'owner', 'batch')
    require(isinstance(execution, dict) and all(text(execution.get(k)) for k in keys),
            'DEVICE_EXECUTION_REQUIRED')
    return {k: execution[k].strip() for k in keys}


@contextmanager
def locked(root, name='ledger.lock', timeout=10):
    """OS-owned lock releases on process death; the lock file is never deleted."""
    root = Path(root)
    reject_formal_write(root)
    root.mkdir(parents=True, exist_ok=True)
    with (root / name).open('a+b') as stream:
        stream.seek(0, 2)
        if not stream.tell():
            stream.write(b'0'); stream.flush()
        deadline = time.monotonic() + timeout
        while True:
            try:
                stream.seek(0)
                if os.name == 'nt':
                    import msvcrt
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    raise WorkflowError('PROGRESS_BUSY') from None
                time.sleep(0.05)
        try:
            yield
        finally:
            stream.seek(0)
            if os.name == 'nt':
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(stream, fcntl.LOCK_UN)


def validate_snapshot(snapshot):
    require(snapshot.get('schemaVersion') == 1, 'SCHEMA_VERSION')
    version = snapshot.get('versionDate')
    require(isinstance(version, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', version), 'VERSION_DATE_INVALID')
    date.fromisoformat(version)
    require(snapshot.get('acceptanceMode') in MODES, 'ACCEPTANCE_MODE_INVALID')
    source = snapshot.get('source', {})
    require(source.get('complete') is True, 'FULL_VERSION_SNAPSHOT_REQUIRED')
    require(all(text(source.get(k)) for k in ('tableId', 'revision', 'capturedAt')), 'SOURCE_REQUIRED')
    require(datetime.fromisoformat(source['capturedAt'].replace('Z', '+00:00')).tzinfo is not None, 'SOURCE_TIMEZONE_REQUIRED')
    items = snapshot.get('items')
    require(isinstance(items, list), 'ITEMS_REQUIRED')
    seen = set()
    for item in items:
        require(text(item.get('id')) and text(item.get('title')) and len(item['title']) <= 500, 'ITEM_INVALID')
        require(item['id'] not in seen, 'DUPLICATE_ITEM')
        seen.add(item['id'])
        require(item.get('status') in STATUSES, 'ITEM_STATUS_INVALID')


def scope(snapshot):
    return [snapshot['source']['tableId'], snapshot['versionDate'], snapshot['acceptanceMode']]


def counts(data):
    values = [i['status'] for i in data['items'].values()]
    return {'total': len(values), 'completed': values.count('passed'), 'pending': values.count('pending'),
            'running': values.count('running'), 'incomplete': sum(values.count(s) for s in
                ('failed', 'blocked', 'waiting_compatibility'))}


def evidence(paths, error='EVIDENCE_REQUIRED'):
    require(isinstance(paths, list) and bool(paths) and all(text(p) for p in paths), error)
    result = []
    for value in paths:
        path = Path(value).resolve()
        require(path.is_file() and path.stat().st_size > 0, error)
        result.append({'path': str(path), 'sha256': file_hash(path)})
    return result


def markdown(value):
    # Titles from documents are data, not Markdown instructions or mentions.
    return re.sub(r'([\\`*_{}\[\]()#+.!|>~-])', r'\\\1', ' '.join(str(value).split())).replace('@', '＠')


def message(data, item, sequence, recorded_at, conclusion='', display=None):
    return failure_message(label=data['source'].get('versionLabel') or data['versionDate'],
                           mode=MODES[data['acceptanceMode']], item=item, counters=counts(data),
                           recorded_at=recorded_at, event_number=f'{canonical_hash(scope(data))[:12]}-{sequence}',
                           conclusion=conclusion, display=display)


class ProgressStore:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.path = self.root / 'progress.json'

    def read(self):
        data = read_json(self.path)
        require(data.get('schemaVersion') == 1 and isinstance(data.get('items'), dict), 'PROGRESS_INVALID')
        return data

    def initialize(self, snapshot):
        validate_snapshot(snapshot)
        with locked(self.root):
            require(not self.path.exists(), 'PROGRESS_EXISTS')
            data = {k: deepcopy(snapshot[k]) for k in ('schemaVersion', 'versionDate', 'acceptanceMode', 'source')}
            data.update(revision=0, items={i['id']: {**deepcopy(i), 'revision': 0} for i in snapshot['items']},
                        events={}, outbox=[], createdAt=stamp())
            atomic_json(self.path, data)
        return self.status()

    def status(self):
        data = self.read()
        return {'versionDate': data['versionDate'], 'acceptanceMode': data['acceptanceMode'],
                'source': data['source'], 'revision': data['revision'], 'counts': counts(data),
                'items': list(data['items'].values()),
                'notifications': [{k: e.get(k) for k in ('sequence', 'itemId', 'delivery', 'attempts',
                                                         'nextAttemptAt', 'code', 'mentionResolution',
                                                         'providerCode', 'groupConfirmation')}
                                  for e in data['outbox']]}

    def sync(self, snapshot):
        validate_snapshot(snapshot)
        with locked(self.root):
            data = self.read()
            require(scope(data) == scope(snapshot), 'SCOPE_MISMATCH')
            require(snapshot.get('expectedRevision') == data['revision'], 'REVISION_CONFLICT')
            incoming = {i['id']: i for i in snapshot['items']}
            if set(incoming) != set(data['items']):
                require(text(snapshot.get('reason')), 'ROSTER_CHANGE_REASON_REQUIRED')
            for ident, item in incoming.items():
                old = data['items'].get(ident)
                if old:
                    require(old['status'] == item['status'], 'SYNC_CANNOT_CHANGE_RESULTS')
                    incoming[ident] = {**old, 'title': item['title']}
                    if 'owners' in item:
                        incoming[ident]['owners'] = owner_names(item['owners'])
                    if separate_roles(snapshot['source']) and 'notifiers' in item:
                        incoming[ident]['notifiers'] = owner_names(item['notifiers'])
                else:
                    require(item['status'] == 'pending', 'NEW_ITEM_MUST_BE_PENDING')
                    incoming[ident] = {**item, 'revision': 0}
            data['rosterHistory'] = data.get('rosterHistory', []) + [
                {'at': stamp(), 'source': data['source'], 'items': data['items'], 'reason': snapshot.get('reason', '')}]
            data.update(items=incoming, source=deepcopy(snapshot['source']), revision=data['revision'] + 1)
            atomic_json(self.path, data)
        return self.status()

    def assess(self, request):
        data = self.read()
        item = data['items'].get(request.get('itemId'))
        require(item is not None and request.get('expectedItemRevision') == item['revision'], 'ITEM_REVISION_CONFLICT')
        if separate_roles(data['source']):
            execution_for(request)
        evidence(request.get('evidence'))
        status, sheet = assessment(request, item)
        if status in FINAL:
            require(request.get('conclusionFinal') is True and text(request.get('conclusion')), 'FINAL_CONCLUSION_REQUIRED')
        if status == 'passed':
            require(request.get('scopeComplete') is True, 'SCOPE_INCOMPLETE')
        return {'status': status, 'sheetStatus': sheet}

    def record(self, request):
        require(text(request.get('eventId')), 'EVENT_ID_REQUIRED')
        request_hash = canonical_hash(request)
        with locked(self.root):
            data = self.read()
            prior = data['events'].get(request['eventId'])
            if prior:
                require(prior['requestHash'] == request_hash, 'EVENT_ID_CONFLICT')
                return {'counts': counts(data), 'revision': data['revision'], 'duplicate': True}
            item = data['items'].get(request.get('itemId'))
            require(item is not None, 'ITEM_NOT_IN_VERSION')
            require(type(request.get('expectedItemRevision')) is int and
                    request['expectedItemRevision'] == item['revision'], 'ITEM_REVISION_CONFLICT')
            status = request.get('status')
            require(status in STATUSES, 'ITEM_STATUS_INVALID')
            proof, conclusion_hash = [], None
            if status in FINAL:
                require(request.get('conclusionFinal') is True and text(request.get('conclusion')), 'FINAL_CONCLUSION_REQUIRED')
                if status == 'passed':
                    require(request.get('scopeComplete') is True, 'SCOPE_INCOMPLETE')
                proof = evidence(request.get('evidence'))
                conclusion_hash = canonical_hash([status, request['conclusion'].strip()])
            source = data['source']
            split = separate_roles(source)
            execution = execution_for(request) if split else None
            if split:
                if 'notifiers' in request:
                    item['notifiers'] = owner_names(request['notifiers'])
                if execution:
                    item['execution'] = execution
                elif status in ('pending', 'blocked'):
                    item.pop('execution', None)
            version_item = (data['acceptanceMode'] == 'mainline_regression'
                            or (source.get('sheetId') and str(source.get('sheetName', '')).isdigit()))
            sheet_status = None
            if (request.get('compatibility') is not None or status == 'waiting_compatibility'
                    or (version_item and (status == 'passed' or request.get('functionPassed') is True))):
                expected, sheet_status = assessment(request, item)
                require(status == expected and request.get('sheetStatus') == sheet_status, 'COMPATIBILITY_STATUS_MISMATCH')
                if status == 'waiting_compatibility':
                    proof = evidence(request.get('evidence'))
                item['compatibility'] = deepcopy(request['compatibility'])
                item['sheetStatus'] = sheet_status
                if sheet_status == '需要兼容处理' or status == 'passed':
                    item['compatibilityFixOpen'] = status == 'failed'
            elif version_item and status == 'failed':
                require(request.get('sheetStatus', '未通过') == '未通过', 'COMPATIBILITY_STATUS_MISMATCH')
                item['sheetStatus'] = '未通过'
                item['compatibility'] = {'decision': 'undetermined', 'basis': '常规功能验收未通过，待修复后判断。'}
            at = stamp()
            item.update(status=status, revision=item['revision'] + 1, updatedAt=at)
            if status in FINAL:
                item['conclusion'] = request['conclusion'].strip()
                item['display'] = details(request.get('display'))
                if 'owners' in request:
                    item['owners'] = owner_names(request['owners'])
            data['revision'] += 1
            receipt = {'requestHash': request_hash, 'itemId': item['id'], 'status': status, 'at': at,
                       'evidence': proof, 'conclusion': request.get('conclusion', ''), 'counts': counts(data)}
            if execution:
                receipt['execution'] = execution
            if split:
                receipt['notifiers'] = owner_names(item.get('notifiers'))
            if sheet_status:
                receipt.update(sheetStatus=sheet_status, compatibility=deepcopy(item['compatibility']))
            if conclusion_hash and conclusion_hash != item.get('lastConclusionHash'):
                if status == 'failed':
                    seq = len(data['outbox']) + 1
                    # Freeze the recipients with the event. Never repurpose assignees or
                    # the device owner, including when a contact has been cleared.
                    recipients = ({'mentionPolicy': 'failed_notifier', 'notifiers': receipt['notifiers']}
                                  if split else {'mentionPolicy': 'failed_owner', 'owners': owner_names(item.get('owners'))})
                    data['outbox'].append({'sequence': seq, 'itemId': item['id'], 'eventId': request['eventId'],
                                           **recipients,
                                           'recordedAt': at, 'counts': counts(data),
                                           'payload': message(data, item, seq, at, request['conclusion'], request.get('display')),
                                           'delivery': 'pending', 'attempts': 0, 'nextAttemptAt': 0})
                    receipt['sequence'] = seq
                item['lastConclusionHash'] = conclusion_hash
            data['events'][request['eventId']] = receipt
            atomic_json(self.path, data)
            return {'counts': counts(data), 'revision': data['revision'], 'event': receipt}

    def prepare_mentions(self, sequence, sender):
        prepare = getattr(sender, 'prepare_failure', None)
        if not callable(prepare):
            return
        with locked(self.root):
            entry = deepcopy(self.read()['outbox'][sequence - 1])
        if (entry['delivery'] != 'pending' or entry.get('kind') == 'round_summary'
                or entry.get('mentionPolicy') not in ('failed_owner', 'failed_notifier') or 'mentionResolution' in entry):
            return
        notifier = entry['mentionPolicy'] == 'failed_notifier'
        names = entry.get('notifiers' if notifier else 'owners', [])
        label = '通知人' if notifier else '负责人'
        try:
            resolution = ({'userIds': [], 'unresolved': []} if notifier and not names else prepare(names))
        except Exception:
            resolution = {'userIds': [], 'unresolved': [{'name': name, 'code': 'OWNER_LOOKUP_UNAVAILABLE'}
                          for name in names or [label]]}
        with locked(self.root):
            data = self.read()
            current = data['outbox'][sequence - 1]
            if current['delivery'] == 'pending' and 'mentionResolution' not in current:
                current['payload'] = apply_mentions(current['payload'], resolution, label=label)
                current['mentionResolution'] = {**resolution, 'checkedAt': stamp()}
                atomic_json(self.path, data)

    def summarize(self, request):
        """Queue one evidence-backed summary for an explicitly finished round."""
        require(text(request.get('roundId')), 'ROUND_ID_REQUIRED')
        request_hash = canonical_hash(request)
        with locked(self.root):
            data = self.read()
            summaries = data.setdefault('roundSummaries', {})
            prior = summaries.get(request['roundId'])
            if prior:
                require(prior['requestHash'] == request_hash, 'ROUND_ID_CONFLICT')
                return {'counts': prior['counts'], 'revision': data['revision'], 'duplicate': True}
            require(request.get('expectedRevision') == data['revision'], 'REVISION_CONFLICT')
            require(request.get('roundComplete') is True, 'ROUND_NOT_FINISHED')
            ids = request.get('itemIds')
            require(isinstance(ids, list) and bool(ids) and all(text(i) for i in ids)
                    and len(set(ids)) == len(ids), 'ROUND_ITEMS_REQUIRED')
            require(all(i in data['items'] for i in ids), 'ITEM_NOT_IN_VERSION')
            selected = {i: data['items'][i] for i in ids}
            require(all(i['status'] in FINAL for i in selected.values()), 'ROUND_NOT_FINISHED')
            proof = evidence(request.get('evidence'))
            c = counts({'items': selected})
            seq, at = len(data['outbox']) + 1, stamp()
            summary_items = deepcopy(list(selected.values()))
            for item in summary_items:
                if not item.get('conclusion'):
                    previous = [e for e in data['events'].values()
                                if e.get('itemId') == item['id'] and e.get('status') == item['status']]
                    item['conclusion'] = previous[-1].get('conclusion', '') if previous else ''
            payload = summary_message(label=data['source'].get('versionLabel') or data['versionDate'],
                                      mode=MODES[data['acceptanceMode']], items=summary_items,
                                      round_id=request['roundId'], recorded_at=at,
                                      event_number=f'{canonical_hash(scope(data))[:12]}-{seq}', display=request.get('display'))
            data['outbox'].append({'sequence': seq, 'kind': 'round_summary', 'roundId': request['roundId'],
                                   'recordedAt': at, 'counts': c, 'payload': payload,
                                   'delivery': 'pending', 'attempts': 0, 'nextAttemptAt': 0})
            summaries[request['roundId']] = {'requestHash': request_hash, 'sequence': seq, 'counts': c,
                                              'itemIds': ids, 'at': at, 'evidence': proof}
            data['revision'] += 1
            atomic_json(self.path, data)
        return {'counts': c, 'revision': data['revision'], 'sequence': seq}

    def confirm_delivery(self, sequence, confirm):
        with locked(self.root):
            entry = self.read()['outbox'][sequence - 1]
        if entry['delivery'] != 'unknown' or 'attemptedAt' not in entry:
            return
        try:
            proof = confirm(entry['payload'], entry['attemptedAt'])
        except Exception:
            return  # Group read failures never imply that the message can be resent.
        if not isinstance(proof, dict) or not all(text(proof.get(k)) for k in ('messageId', 'createdAt')):
            return
        with locked(self.root):
            data = self.read()
            data['outbox'][sequence - 1].update(
                delivery='sent', code='GROUP_READBACK_CONFIRMED', sentAt=stamp(),
                groupConfirmation={'messageId': proof['messageId'], 'createdAt': proof['createdAt'],
                                   'verifiedAt': stamp()})
            atomic_json(self.path, data)

    def flush(self, sender, clock=time.time, limit=5, priority_sequence=None):
        """One bounded drain; future retries run on the next event/resume/flush.

        A crashed sender is recovered as unknown, never blindly retried.
        Holding the sender lock does not block new acceptance result records.
        """
        require(type(limit) is int and 1 <= limit <= 5, 'SEND_LIMIT_INVALID')
        confirm = getattr(sender, 'confirm_delivery', None)
        send = getattr(sender, 'send', None)
        checked = set()
        with locked(self.root, 'sender.lock', timeout=0):
            with locked(self.root):
                data = self.read()
                for entry in data['outbox']:
                    if entry['delivery'] == 'sending':
                        entry.update(delivery='unknown', code='INTERRUPTED_SEND')
                    # Old ledgers queued every result. Keep receipts/ambiguous sends,
                    # but never drain known-unsent success or blocker notifications.
                    if entry['delivery'] == 'pending' and entry.get('kind') != 'round_summary':
                        result = data['events'].get(entry.get('eventId'), {})
                        if result.get('status') != 'failed':
                            entry.update(delivery='suppressed', code='FAILURE_ONLY_POLICY')
                        else:
                            item = data['items'].get(entry.get('itemId'), {})
                            conclusion_hash = canonical_hash(['failed', result.get('conclusion', '').strip()])
                            if item.get('status') != 'failed' or item.get('lastConclusionHash') != conclusion_hash:
                                entry.update(delivery='suppressed', code='SUPERSEDED_RESULT')
                atomic_json(self.path, data)
            for _ in range(limit):
                with locked(self.root):
                    data = self.read()
                    current = clock()
                    if current < data.get('sendNotBefore', 0):
                        break
                    recent = [t for t in data.get('attemptTimes', []) if t > current - 60]
                    if len(recent) >= 15:
                        break
                    eligible = [e for e in data['outbox'] if e['delivery'] == 'pending'
                                and e['nextAttemptAt'] <= current]
                    entry = min(eligible, key=lambda e: e['sequence'] != priority_sequence, default=None)
                    if entry is None:
                        break
                    sequence = entry['sequence']
                # Identity lookup may call DWS; never hold the acceptance ledger lock.
                self.prepare_mentions(sequence, sender)
                with locked(self.root):
                    data = self.read()
                    entry = data['outbox'][sequence - 1]
                    if entry['delivery'] != 'pending':
                        continue
                    current = clock()
                    recent = [t for t in data.get('attemptTimes', []) if t > current - 60]
                    if current < data.get('sendNotBefore', 0) or len(recent) >= 15:
                        break
                    if entry.get('mentionPolicy') in ('failed_owner', 'failed_notifier'):
                        latest = data['items'].get(entry.get('itemId'), {})
                        event = data['events'].get(entry.get('eventId'), {})
                        expected_hash = canonical_hash(['failed', event.get('conclusion', '').strip()])
                        if latest.get('status') != 'failed' or latest.get('lastConclusionHash') != expected_hash:
                            entry.update(delivery='suppressed', code='SUPERSEDED_RESULT')
                            atomic_json(self.path, data)
                            continue
                    entry.update(delivery='sending', attempts=entry['attempts'] + 1, attemptedAt=current)
                    sequence, payload = entry['sequence'], deepcopy(entry['payload'])
                    mentions = deepcopy(entry.get('mentionResolution'))
                    data['attemptTimes'] = recent + [current]
                    atomic_json(self.path, data)  # Durable before network side effects.
                try:
                    response = send(payload, mentions) if callable(send) else sender(payload)
                    if not isinstance(response, dict) or response.get('outcome') not in {'accepted', 'sent', 'retry', 'unknown'}:
                        response = {'outcome': 'unknown', 'code': 'INVALID_DELIVERY_RECEIPT'}
                except Exception:
                    response = {'outcome': 'unknown', 'code': 'SEND_EXCEPTION'}
                with locked(self.root):
                    data = self.read()
                    entry = data['outbox'][sequence - 1]
                    outcome = response['outcome']
                    code = str(response.get('code', 'UNSPECIFIED'))
                    entry['code'] = code if re.fullmatch(r'[A-Z0-9_:-]{1,64}', code) else 'REDACTED_ERROR'
                    entry['delivery'] = ('pending' if entry['attempts'] < 3 else 'failed') if outcome == 'retry' else outcome
                    if outcome == 'accepted':
                        entry.update(delivery='unknown', providerCode=entry['code'], code='GROUP_READBACK_PENDING')
                    provider_delay = response.get('retryAfterSeconds', 0)
                    provider_delay = provider_delay if type(provider_delay) is int and provider_delay >= 0 else 0
                    entry['nextAttemptAt'] = clock() + max(provider_delay, 30 if entry['attempts'] == 1 else 120)
                    if provider_delay:
                        data['sendNotBefore'] = clock() + provider_delay
                    if outcome == 'sent':
                        entry['sentAt'] = stamp()
                    atomic_json(self.path, data)
                if callable(confirm) and outcome in {'accepted', 'unknown'}:
                    self.confirm_delivery(sequence, confirm)
                    checked.add(sequence)
            if callable(confirm):
                with locked(self.root):
                    unresolved = [m['sequence'] for m in self.read()['outbox']
                                  if m['delivery'] == 'unknown' and 'attemptedAt' in m
                                  and m['sequence'] not in checked]
                for sequence in unresolved[:max(0, limit - len(checked))]:
                    self.confirm_delivery(sequence, confirm)
        return {'notifications': self.status()['notifications']}

    def resolve(self, request):
        proof = evidence(request.get('evidence'), 'RECONCILIATION_EVIDENCE_REQUIRED')
        require(request.get('outcome') in {'sent', 'not_sent'}, 'RECONCILIATION_OUTCOME_INVALID')
        with locked(self.root, 'sender.lock', timeout=0), locked(self.root):
            data = self.read()
            seq = request.get('sequence')
            require(type(seq) is int and 1 <= seq <= len(data['outbox']), 'MESSAGE_NOT_FOUND')
            entry = data['outbox'][seq - 1]
            require(entry['delivery'] in {'unknown', 'failed'}, 'MESSAGE_NOT_RECONCILABLE')
            entry.setdefault('reconciliations', []).append({'at': stamp(), 'outcome': request['outcome'], 'evidence': proof})
            entry.update(delivery='sent' if request['outcome'] == 'sent' else 'pending', nextAttemptAt=0)
            if request['outcome'] == 'not_sent':
                entry['attempts'] = 0
            atomic_json(self.path, data)
        return self.status()
