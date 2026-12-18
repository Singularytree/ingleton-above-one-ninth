"""Linux run logger for the archived transcript. Not needed on Windows."""
import os,sys,time,platform,subprocess
from pathlib import Path
def run(cmd,cwd='.'):
    print('$',*cmd,'(in '+cwd+')',flush=True)
    t=time.monotonic()
    child=subprocess.Popen(cmd,cwd=cwd)
    _,status,usage=os.wait4(child.pid,0)
    child.returncode=os.waitstatus_to_exitcode(status)
    print(f'exit={child.returncode} wall_s={time.monotonic()-t:.3f} user_s={usage.ru_utime:.3f} sys_s={usage.ru_stime:.3f} peak_rss_KiB={usage.ru_maxrss}',flush=True)
    if child.returncode: raise SystemExit(child.returncode)
def main():
    print(platform.system(),platform.machine(),platform.python_version(),flush=True)
    print(next(l for l in Path('/proc/cpuinfo').read_text().splitlines() if l.startswith('model name')),flush=True)
    print('available CPUs',len(os.sched_getaffinity(0)),flush=True)
    if sys.argv[1]=='lean':
        Path('proof/IngletonStrong.olean').unlink(missing_ok=True)
        run(['lean','--version'],'proof')
        run(['lean','-j4','-o','IngletonStrong.olean','IngletonStrong.lean'],'proof')
        run(['lean','--run','Replay.lean'],'proof')
    else:
        for name in sys.argv[1:]:run(['python3','-B',name])
if __name__=='__main__':main()
