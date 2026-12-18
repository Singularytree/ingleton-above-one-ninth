"""Check the real trace, refute a forged version, and require a compiler failure on a false toy trace."""
from pathlib import Path
import tempfile,subprocess,sys,re
src=Path('IngletonStrong.lean').read_text(encoding='utf-8')
header=src.split('/- Singularitree')[0]
part=src[src.index('abbrev PathData'):src.index('theorem upProof')]
x,z,data=re.search(r'^def c0 : Dn := lower (\d+) (\d+) (\[.*\]) \(by decide \+kernel\)$',src,re.M).groups()
with tempfile.TemporaryDirectory(dir='.') as tmp:
    path=Path(tmp)/'Reject.lean'
    text=header+part+f"""
set_option maxRecDepth 8192
example : dnC 10 {x} {z} {data} = true := by decide +kernel
example : dnC 10 {x} {int(z)+1} {data} = false := by decide +kernel
example : dnC 1 2 256 [(255,2,1)] = true := by decide +kernel
def forged : Prop := dnC 1 2 257 [(255,2,2)] = true
instance : Decidable forged := by unfold forged; infer_instance
example : forged := by decide +kernel
"""
    path.write_text(text,encoding='utf-8')
    cmd=(['lean'] if '--direct' in sys.argv else ['lake','env','lean'])+[str(path)]
    result=subprocess.run(cmd,capture_output=True,encoding='utf-8',errors='replace')
    msg=result.stdout+result.stderr
    if not result.returncode or msg.count('error:')!=1 or 'decide' not in msg or 'false' not in msg or 'forged' not in msg:
        raise RuntimeError(msg[:2000])
    print('PASS Lean accepted the real trace, refuted its mutation and rejected the forged toy trace.')
    print(msg)
