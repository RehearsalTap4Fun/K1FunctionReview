"""Inspect final Android archive ELF LOAD/GNU_RELRO alignment; no APK mutation."""
import argparse,collections,datetime,hashlib,json,pathlib,struct,zipfile
PAGE=16384
p=argparse.ArgumentParser();p.add_argument('archive',type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path);args=p.parse_args()
results=[];old=[]
with zipfile.ZipFile(args.archive) as z:
 entries=z.infolist()
 for info in entries:
  if 'native-googlesignin' in info.filename:old.append(info.filename)
  if not info.filename.endswith('.so'):continue
  with z.open(info) as f:
   head=f.read(64)
   if head[:4]!=b'\x7fELF':raise ValueError('Non-ELF .so: '+info.filename)
   bits={1:32,2:64}[head[4]];endian={1:'<',2:'>'}[head[5]]
   phoff=struct.unpack_from(endian+('Q' if bits==64 else 'I'),head,32 if bits==64 else 28)[0]
   entsize,num=struct.unpack_from(endian+'HH',head,54 if bits==64 else 42)
   f.seek(phoff);table=f.read(entsize*num)
  segments=[]
  for n in range(num):
   row=table[n*entsize:(n+1)*entsize]
   if bits==64:typ,flags,off,va,pa,fs,ms,align=struct.unpack_from(endian+'IIQQQQQQ',row)
   else:typ,off,va,pa,fs,ms,flags,align=struct.unpack_from(endian+'IIIIIIII',row)
   segments.append(dict(type=typ,flags=flags,offset=off,vaddr=va,filesz=fs,memsz=ms,align=align,end=va+ms))
  loads=[s for s in segments if s['type']==1];rels=[s for s in segments if s['type']==0x6474e552]
  load_pass=all(s['align']>=PAGE and (s['vaddr']-s['offset'])%PAGE==0 for s in loads)
  checks=[]
  for rel in rels:
   containers=[s for s in loads if s['vaddr']<=rel['vaddr'] and s['end']>=rel['end']]
   writable_tail=any(s['flags']&2 and s['end']>rel['end'] for s in containers)
   passed=rel['end']%PAGE==0 or not writable_tail
   checks.append(dict(start=rel['vaddr'],memsz=rel['memsz'],end=rel['end'],remainder=rel['end']%PAGE,writableTailInSameLoad=writable_tail,passed=passed,containingLoads=containers))
  digest=hashlib.sha256()
  with z.open(info) as f:
   while True:
    chunk=f.read(1024*1024)
    if not chunk:break
    digest.update(chunk)
  results.append(dict(path=info.filename,bits=bits,size=info.file_size,sha256=digest.hexdigest(),loadPassed=load_pass,relroPassed=all(x['passed'] for x in checks),loads=loads,relros=checks))
 old_java=[]
 for info in entries:
  if info.filename.endswith('.dex'):
   data=z.read(info)
   if b'Lcom/google/googlesignin/' in data:old_java.append(info.filename)
sha=hashlib.sha256()
with args.archive.open('rb') as f:
 while True:
  c=f.read(8*1024*1024)
  if not c:break
  sha.update(c)
fail=[r['path'] for r in results if r['bits']==64 and (not r['loadPassed'] or not r['relroPassed'])]
r=dict(archive=str(args.archive),size=args.archive.stat().st_size,sha256=sha.hexdigest(),checkedAt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),nativeLibraries=len(results),libraries64=sum(x['bits']==64 for x in results),failures64=fail,oldNativeEntries=old,oldJavaBridgeDex=old_java,libraries=results)
args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in r.items() if k!='libraries'},indent=2))
if fail or old or old_java:raise SystemExit(1)
