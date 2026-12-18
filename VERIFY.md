# Reproducing the proof and checks

We supply the complete Lean source, the arithmetic checker and the recorded transcripts. The default verification uses Python 3.9 or later and its standard library. Run it from a clean checkout or extract the entire research ZIP to a short, writable folder. Keep file bytes unchanged. The SHA-256 manifest covers every distributed file except the manifest itself.

## Windows

Double-click **Verify.cmd** for the offline arithmetic checks. For the Lean build, install [Git for Windows](https://git-scm.com/download/win) and [Elan](https://github.com/leanprover/elan/releases) and double-click **VerifyLean.cmd**. First setup fetches the pinned public dependencies. If it is interrupted, run the setup command again.

PowerShell equivalents, in the project root, are below. Choose the appropriate command.

```powershell
py -3 -B verify.py
py -3 -B verify.py --regenerate
py -3 -B verify.py --setup
py -3 -B verify.py --lean
```

## Linux and macOS

```sh
python3 -B verify.py
python3 -B verify.py --regenerate
python3 -B verify.py --setup
python3 -B verify.py --lean
```

The first command verifies the manifest, reads the table directly from the Lean file, checks rigorous logarithm enclosures and exercises negative controls, covers and small finite laws. The second also regenerates the Numbers and Rows sections in a temporary directory and compares them with the source. It uses decimal approximations only for candidate selection. Both commands skip Lean.

The third command runs the checks and configures a local Lake project in `.verify-cache` before compilation and replay. Use the fourth command on later runs. You can also use `python3 -B verify.py --direct` if Lean 4.24.0 is on PATH and Mathlib v4.24.0 and its dependencies are on LEAN_PATH. The direct option uses the existing environment without downloading dependencies. Omit Python optimization flags.

## Expected evidence

The offline run should include these lines.

```text
Read 10201 cells. Positive cells 3031
PASS independent arithmetic, cover tests and negative controls
PASS exact joint-law and entropy identities for all 3412 functions on cyclic groups of order 2 through 5
PASS rejected uniform but dependent marginals
```

The additional formal run should include

```text
'Advance.finite_strong' depends on axioms: [propext, Classical.choice, Quot.sound]
PASS kernel replay of Advance.finite_strong (module contains 2526 declarations)
PASS Lean accepted the real trace, refuted its mutation and rejected the forged toy trace.
```

The last test deliberately causes one Lean error in a temporary toy example. Its wrapper verifies the diagnostic and fails if Lean accepts the false statement. The recorded compilation also contains linter and normalization warnings, including a large exponent left unevaluated by a tactic. The build completed and the declarations replayed.

## What to inspect

| Question | File |
|---|---|
| What exactly is quantified? | [Main theorem](proof/IngletonStrong.lean#L3169-L3178) |
| What does entropy mean? | [Uniform fibres](proof/IngletonStrong.lean#L249-L261) and [mutual information](proof/IngletonStrong.lean#L477-L484) |
| How are logarithms certified? | [Lean trace lemmas](proof/IngletonStrong.lean#L772-L856) and [separate integer series](checks/intervals.py) |
| What data are checked? | [Embedded integers](proof/IngletonStrong.lean#L1393), [row proofs](proof/IngletonStrong.lean#L2431) and [Python audit](checks/audit.py) |
| How is the final probability law tested? | [Small examples and counterexample](checks/laws.py) |
| How does replay work? | [Replay program](proof/Replay.lean) and [negative test](checks/reject_lean.py) |

For a manual build with the above environment configured, run the following from the proof folder in a disposable copy.

```sh
lean --version
lean -j4 -o IngletonStrong.olean IngletonStrong.lean
lean --run Replay.lean
```

## Evidence and limitations

We recorded the [Lean build and replay](logs/lean.txt) with Lean 4.24.0 on Linux x86-64. The [toolchain file](proof/lean-toolchain) and [Lake project](proof/lakefile.toml) specify the versions. Compilation took about 269 seconds with 5,912,432 KiB peak resident memory. Replay took about 336 seconds with 2,617,120 KiB peak. The system exposed nine logical CPUs of a Xeon Platinum 8370C. Actual times depend on the machine. Allow several GB of storage for Lean and Mathlib.

The release differs from that checked Lean source only in its one-line authorship comment, which now identifies version 1.0.0. We compared the entire file after restoring the old header. All imports, definitions, proofs and data are byte-identical. The original source SHA-256 is `c64d4483b89db8088466ce799d78ab0315fba769284fc7299b31d5b39704e1aa`. We reran the offline checks and regeneration when packaging. We did not repeat the Lean compilation in the packaging environment. Native Windows and a clean online dependency installation have not been tested.

The theorem uses propositional extensionality, classical choice and quotient soundness. We use Lean's kernel for the large integer decisions. The replay uses the same kernel implementation and imported Mathlib modules in a fresh environment. The auxiliary Python checks are separate from that trust base. Small examples test the identities and cannot replace the universal counting argument.

[Arithmetic](logs/arithmetic.txt) · [Generation](logs/generation.txt) · [Small laws](logs/laws.txt) · [Expected rejection](logs/rejection.txt). The absolute temporary path in the rejection log has been removed. The optional [Linux measurement utility](measure.py) records time and peak resident memory.

To rebuild the paper in a separate working copy, run `pdflatex -halt-on-error IngletonStrong.tex` twice with Latin Modern, AMS fonts, microtype, booktabs, geometry, hyperref, xcolor and fancyhdr installed. Build metadata may change the PDF digest.
