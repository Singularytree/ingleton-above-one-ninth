from pathlib import Path
src=Path(__file__).with_name('Row.lean').read_text(encoding='utf-8').split('theorem row0')[0]
with open(Path(__file__).with_name('Rows.lean'),'w',encoding='utf-8') as f:
 print(src,file=f)
 for d in range(101):
    print(f'theorem row{d} : rowCert {d} := by decide +kernel',file=f)
 print('theorem rows (d : F) : rowCert d := by\n  have hh (k : ℕ) (hk : k < 101) : rowCert (k : F) := by',file=f)
 def tree(a,b,t='    '):
    if b==a+1:
        print(f'{t}have h : k = {a} := by omega\n{t}subst k\n{t}exact row{a}',file=f)
    else:
        z=(a+b)//2
        print(f'{t}by_cases h{z} : k < {z}',file=f)
        print(t+'·',file=f)
        tree(a,z,t+'  ')
        print(t+'·',file=f)
        tree(z,b,t+'  ')
 tree(0,101)
 print('  simpa only [ZMod.natCast_zmod_val] using hh d.val (ZMod.val_lt d)\nend Advance',file=f)
