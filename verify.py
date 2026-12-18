"""Offline audit and optional Lean verification. Python 3.9+ standard library."""
from pathlib import Path
import os,hashlib,subprocess,sys,argparse,tempfile
base=Path(__file__).resolve().parent
def check_manifest():
    records=(base/'SHA256SUMS').read_text(encoding='ascii').splitlines()
    for row in records:
        hexd,name=row.split('  ',1)
        if hashlib.sha256((base/name).read_bytes()).hexdigest()!=hexd:
            raise RuntimeError('SHA-256 mismatch '+name)
    print('SHA-256 PASS for',len(records),'files',flush=True)
def run(cmd,cwd=base,capture=False):
    print('>',*cmd,flush=True)
    p=subprocess.run(cmd,cwd=cwd,check=False,stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.STDOUT if capture else None,encoding='utf-8',errors='replace')
    if capture:
        print(p.stdout,flush=True)
    p.check_returncode()
    if capture: return p.stdout
def main():
    os.environ['PYTHONUTF8']='1'
    os.environ['PYTHONDONTWRITEBYTECODE']='1'
    parser=argparse.ArgumentParser()
    parser.add_argument('--setup',action='store_true',help='fetch public Mathlib dependencies and check Lean')
    parser.add_argument('--lean',action='store_true',help='also check Lean via configured Lake project')
    parser.add_argument('--direct',action='store_true',help='also check Lean with an existing LEAN_PATH')
    parser.add_argument('--regenerate',action='store_true',help='also regenerate and compare the numerical data')
    args=parser.parse_args()
    check_manifest()
    if not sys.flags.optimize==0: raise RuntimeError('Run without -O')
    for f in ('audit.py','laws.py'):
        run([sys.executable,'-B',str(base/'checks'/f)])
    if args.regenerate: run([sys.executable,'-B',str(base/'checks'/'regenerate.py')])
    if not (args.lean or args.setup or args.direct):
        print('Arithmetic checks passed. Formal proof skipped. For first-time Lean setup use --setup.')
        return
    work=base/'proof'
    # Keep Lake packages and build output outside the public file set.
    if not args.direct:
        cache=base/'.verify-cache'
        cache.mkdir(exist_ok=True)
        for f in ('IngletonStrong.lean','Replay.lean','lean-toolchain','lakefile.toml'):
            if not (cache/f).exists() or (cache/f).read_bytes()!=(work/f).read_bytes():
                (cache/f).write_bytes((work/f).read_bytes())
        work=cache
    if args.setup:
        run(['lake','update'],work)
        modules=[s.split()[1] for s in (work/'IngletonStrong.lean').read_text(encoding='utf-8').splitlines() if s.startswith('import Mathlib.')]
        run(['lake','exe','cache','get',*modules],work)
    lean=['lean'] if args.direct else ['lake','env','lean']
    version=run(lean+['--version'],work,True)
    if 'version 4.24.0,' not in version: raise RuntimeError('Expected Lean 4.24.0')
    with tempfile.TemporaryDirectory(dir=work) as td:
        target=Path(td)/'IngletonStrong.olean'
        # Build every declaration from source. Replay reads this fresh object.
        text=run(lean+['-j4','-o',str(target),'IngletonStrong.lean'],work,True)
        for t in ('IngletonScore.ingleton_gt_tenth','IngletonScore.finite_random_variables','Advance.finite_strong','Advance.at_one_ninth'):
            if "'"+t+"' depends on axioms: [propext, Classical.choice, Quot.sound]" not in text:
                raise RuntimeError('Unexpected theorem or trust report')
        # Use the project directory for Lake. Keep any existing local object intact.
        script=(work/'Replay.lean').read_text(encoding='utf-8').replace('"IngletonStrong.olean"','"'+Path(td).name+'/IngletonStrong.olean"')
        replay=Path(td)/'Run.lean'
        replay.write_text(script,encoding='utf-8')
        out=run(lean+['--run',str(replay)],work,True)
        if 'PASS kernel replay' not in out: raise RuntimeError('replay failed')
    run([sys.executable,'-B',str(base/'checks/reject_lean.py')]+(['--direct'] if args.direct else []),work)
    print('PASS: strong theorem and one ninth in Lean, fresh replay, independent arithmetic and negative controls.')
if __name__=='__main__':main()
