# An Ingleton violation above one ninth with an independent pair

**[Singularitree](https://github.com/Singularytree)** · Research preprint · v1.0.0

**Can four finite random variables violate Ingleton’s inequality by more than one ninth of their joint entropy?**

We prove they can. We found a construction in which **all four variables are uniform** and **the last two are independent**. The normalized violation is strictly greater than **0.11168443207188818871**.

[Read the six-page paper](IngletonStrong.pdf) · [Inspect the Lean theorem](proof/IngletonStrong.lean#L3169-L3178) · [Reproduce the checks](VERIFY.md)

## Why the independent pair matters

Ingleton’s inequality holds for the dimensions of linear subspaces. Entropies of random variables can violate it. We ask how large a violation can be relative to the information in the whole system.

In our example, knowing either $C$ or $D$ reduces the information shared by $A$ and $B$ so much that the two conditional quantities together fall well below the original mutual information. Yet $C$ and $D$ share no information with each other. Their joint value determines both $A$ and $B$.

## What we prove

We use the sign convention in which a positive numerator means a violation. Our finite example satisfies

```math
\frac{I(A;B)-I(A;B\mid C)-I(A;B\mid D)-I(C;D)}{H(A,B,C,D)}
> \frac{11168443207188818871}{10^{20}} > \frac{1}{9}.
```

More precisely, for some finite vector space $G=\mathbb F_{101}^{m}$, we take a uniform sample from $G^2$. The same four functions from $G^2$ to $G$ have all the following properties.

- Every marginal is uniform on $G$.
- The map to $(C,D)$ is bijective, so $I(C;D)=0$.
- $A+B=C+D$ holds at every outcome.
- The joint entropy is positive.

We give a finite existence proof. We do not enumerate the enormous final distribution or determine the exact supremum. The decimal above is an exact rational threshold. It is not a rounded estimate of an optimum.

## How we obtain the example

We start with a table of integer weights over a field with 101 elements. Two linear maps give a dense set of differences. We cover the whole group with translates of this set, controlling how much the three relevant images grow. This gives exact independence while retaining enough of the violation to exceed one ninth.

See [the mathematical argument and prior work](RESULT.md) and [the editable paper](IngletonStrong.tex).

## Verification

On Windows, extract the release ZIP and double-click **Verify.cmd**. On Linux or macOS run `python3 -B verify.py`. This offline check requires only Python 3.9 or later. Look for `PASS independent arithmetic, cover tests and negative controls`.

For the formal proof, double-click **VerifyLean.cmd** on Windows or run `python3 -B verify.py --setup` with Git and Elan installed. First setup downloads public dependencies. The main theorem is `Advance.finite_strong`. Its statement includes the numerical threshold, all four uniform marginals, bijectivity, independence, the additive identity and the positive denominator.

[Verification guide](VERIFY.md) · [Lean build and replay log](logs/lean.txt) · [Arithmetic log](logs/arithmetic.txt)

## Credit and review

**Singularitree** directed this research. We build on earlier work by Søren Riis and Gökhan Mergen. We describe their contributions, our use of AI and the review status in [NOTICE.md](NOTICE.md). Citation details are in [CITATION.cff](CITATION.cff).

We welcome independent audits. Please open an issue if you find a counterexample, a discrepancy between the mathematics and Lean, or an earlier result with equivalent or stronger conclusions.
