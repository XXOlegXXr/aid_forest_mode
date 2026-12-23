from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
import json
p=Path('hades_realm.zip')
with ZipFile(p) as z:
 files={i.filename.replace(chr(92),'/'):z.read(i) for i in z.infolist() if not i.filename.endswith(('/',chr(92)))}
assert set(files)=={'pack.mcmeta'}|{x.as_posix() for x in Path('data').rglob('*') if x.is_file()}
with ZipFile(p,'w',ZIP_DEFLATED) as z:
 for k,v in files.items():
  assert v==Path(k).read_bytes()
  if k.endswith(('.json','.mcmeta')):json.loads(v)
  z.writestr(k,v)
