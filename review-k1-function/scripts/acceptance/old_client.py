"""Resolve one version acceptance result before writing the release sheet."""

from pathlib import Path

from .core import require


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def texts(v):
    return isinstance(v, list) and bool(v) and all(map(filled, v))


def assessment(request, item):
    data = request.get('compatibility')
    require(isinstance(data, dict) and filled(data.get('basis')), 'COMPATIBILITY_BASIS_REQUIRED')
    decision = data.get('decision')
    require(decision in ('not_required', 'required', 'undetermined'), 'COMPATIBILITY_DECISION_REQUIRED')
    require(request.get('functionPassed') is True, 'FUNCTION_PASS_EVIDENCE_REQUIRED')
    if decision == 'not_required':
        require(not item.get('compatibilityFixOpen'), 'OLD_PACKAGE_RETEST_REQUIRED')
        require(texts(data.get('references')) and not data.get('tests'), 'NO_IMPACT_REFERENCES_REQUIRED')
        return 'passed', '已完成'
    if decision == 'undetermined':
        require(not data.get('tests'), 'COMPATIBILITY_DECISION_CONFLICT')
        return 'waiting_compatibility', '验收中'
    tests = data.get('tests', [])
    require(isinstance(tests, list), 'OLD_PACKAGE_TEST_LIST_REQUIRED')
    if not tests:
        return 'waiting_compatibility', '验收中'
    target = data.get('target')
    keys = ('sid', 'serverBuild', 'configBuild')
    require(isinstance(target, dict) and all(filled(target.get(k)) for k in keys), 'CANDIDATE_SERVER_REQUIRED')
    profiles = data.get('profiles')
    require(isinstance(profiles, list) and bool(profiles), 'REPRESENTATIVE_PACKAGES_REQUIRED')
    by_id, covered = {}, set()
    for p in profiles:
        require(isinstance(p, dict) and all(filled(p.get(k)) for k in ('id', 'packageBuild', 'hotfix', 'basis'))
                and texts(p.get('covers')), 'PACKAGE_PROFILE_INVALID')
        require(p['id'] not in by_id and len(set(p['covers'])) == len(p['covers'])
                and not covered.intersection(p['covers']), 'PACKAGE_PROFILE_OVERLAP')
        by_id[p['id']] = p
        covered.update(p['covers'])
    verified, failed = set(), False
    for test in tests:
        require(isinstance(test, dict) and filled(test.get('profile')) and test['profile'] in by_id
                and test['profile'] not in verified, 'UNKNOWN_OR_DUPLICATE_PACKAGE_TEST')
        p = by_id[test['profile']]
        require(test.get('path') == 'installed_package' and filled(test.get('device'))
                and all(test.get(k) == p[k] for k in ('packageBuild', 'hotfix'))
                and all(test.get(k) == target[k] for k in keys), 'INSTALLED_PACKAGE_TARGET_MISMATCH')
        require(test.get('result') in ('passed', 'failed') and filled(test.get('scenario'))
                and filled(test.get('observed')) and texts(test.get('evidence'))
                and all(Path(f).is_file() and Path(f).stat().st_size for f in test['evidence']),
                'OLD_PACKAGE_RUNTIME_EVIDENCE_REQUIRED')
        verified.add(test['profile'])
        failed |= test['result'] == 'failed'
    if failed:
        return 'failed', '需要兼容处理'
    if (verified != set(by_id) or not texts(data.get('admitted'))
            or set(data['admitted']) != covered or not filled(data.get('admissionEvidence'))):
        return 'waiting_compatibility', '验收中'
    return 'passed', '已完成'
