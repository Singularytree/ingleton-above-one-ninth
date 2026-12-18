"""Optional replication of table generation in an isolated temporary directory."""
from pathlib import Path
import subprocess,sys,shutil,tempfile
base=Path(__file__).resolve().parent
src=(base.parent/'proof'/'IngletonStrong.lean').read_text(encoding='utf-8')
with tempfile.TemporaryDirectory() as td:
    for name in ('create.py','emit.py','Row.lean','rows.py'):
        shutil.copyfile(base/name,Path(td)/name)
    for name in ('emit.py','rows.py'):
        subprocess.run([sys.executable,'-B',name],cwd=td,check=True)
    for name in ('Numbers','Rows'):
        piece='\n'.join(l for l in (Path(td)/(name+'.lean')).read_text(encoding='utf-8').splitlines() if not l.startswith('import '))
        if src.count(piece)!=1: raise RuntimeError('mismatch in '+name)
        print(name,'regenerated and matched the proof source')
