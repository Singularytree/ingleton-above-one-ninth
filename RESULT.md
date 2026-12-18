# The finite lower bound

**Singularitree** · v1.0.0 · [Full proof](IngletonStrong.pdf) · [Lean source](proof/IngletonStrong.lean)

## Statement and conventions

For finite random variables, let $H$ be Shannon entropy. We use $H(XY)$ for the entropy of the pair. Define $I(X;Y)=H(X)+H(Y)-H(XY)$ and $I(X;Y\mid Z)=H(XZ)+H(YZ)-H(Z)-H(XYZ)$. Let

$$
V=I(A;B)-I(A;B\mid C)-I(A;B\mid D)-I(C;D).
$$

We prove that on the uniform square of some $G=\mathbb F_{101}^{m}$ there are four functions into $G$ with positive joint entropy and

$$
V > \alpha H(ABCD), \qquad \alpha=11168443207188818871/10^{20}.
$$

The map to $(C,D)$ is bijective, all four marginals are uniform, and $A+B=C+D$ at every input. Hence $C,D$ are independent. The very same witness works for all these conclusions. Some authors use the negative of our score, in which convention our example has score strictly below $-\alpha$.

## How we obtain the bound

1. **Certify local inequalities.** We assign integer weights to the 10,201 pairs $(d,i)$ of field elements, then use $u=i$, $v=i-d$ and $p=u+v$. We check equation (1) on page 2 on all 3,031 positive cells. Each of ten repeated-power steps raises its input to the power 256. The proof uses integer comparisons to bound logarithms, with a separate argument for zero cells. We use a discretized Gaussian to select candidate integers. The theorem depends only on the accepted integers and inequalities.
2. **Choose a family of words.** At length $2^{110}$ we group words by symbol counts. In a class of maximum total weight, all product weights are constant. The sets of first, second and sum labels and the largest fibre of the difference map then satisfy equation (3). The factor for the number of classes is included in the strict estimate.
3. **Separate differences.** A first linear map controls collisions and all three projected image sizes simultaneously. We use a union bound, so the four bad events can be dependent. Retaining a common pair of mapped values gives distinct differences. A second linear map produces a subset $E$ in a group $G$ of size $g$ with $g\le512|E|$.
4. **Cover every group element.** At most $2^{124}$ translates of $E$ cover $G$. Choose one representation per group element. We get functions $a,b$ with $a(z)-b(z)=z$ everywhere. The cover consumes at most $3\cdot124=372$ bits of a strict margin exceeding 500 bits in the weighted image-size estimate.
5. **Construct the variables.** Take independent uniform $X,Z$ in $G$. Set $A=X$, $B=X+a(Z)+b(Z)$, $C=X+a(Z)$ and $D=X+b(Z)$. For fixed $Z$, each output is a translation of $X$. Recover $Z$ as $C-D$ and $X$ as $C-a(Z)$. The additive identity recovers the missing variable from either $ABC$ or $ABD$. Expanding the numerator and applying equation (4) now gives the strict inequality.

The decimal threshold describes a guaranteed lower bound. The diagnostic ratio printed for the numerical starting table is a different quantity. No explicit enumeration of the final distribution is needed.

## Formal scope

The main result is [Advance.finite_strong](proof/IngletonStrong.lean#L3169-L3178). Its domain is a finite uniform square. The entropy definition sums over sample points. Grouping by equal outputs gives the ordinary Shannon formula, as shown on page 6. The paper uses bits and Lean uses natural logarithms. The ratio is unchanged.

[Advance.at_one_ninth](proof/IngletonStrong.lean#L3180-L3183) gives the shorter threshold. The file also includes a separate five-symbol argument above one tenth. The numerical certificate, counting argument and construction are all part of the strong Lean theorem. See [VERIFY.md](VERIFY.md) for the trust assumptions.

We do not determine the exact supremum over finite joint laws. We make no claim that our witness attains an optimum or that its alphabet size is minimal.

## Related work

We use the following comparisons to explain the question and the methods. Neither reported numerical lower bound is an input to our proof.

- Søren Riis, [An almost-entropic Ingleton score below −0.09738](https://doi.org/10.5281/zenodo.23662511), 26 October 2026. Riis reports a normalized violation of at least 0.097387436922 in the almost-entropic setting using binary conditional hashing.
- Gökhan Mergen, [Finite-Field Conditional Parity Hashing and Improved Bounds on the Four-Variable Ingleton Score](https://www.gokhanmergen.com/agentic-information-theory/papers/ingleton-score-four-variable.html), 15 December 2026. Mergen reports a lower bound above 0.09812824645877887078 with a finite-field construction.
- Jiang Chang, [Improved Bounds on the Ingleton Score of Four Random Variables](https://arxiv.org/abs/2610.05168), and [Physics Commons submission 1438](https://github.com/OpenRSI-Foundation/physics-commons/issues/1438) address universal upper bounds. We make no upper-bound claim in this release.

We checked indexed literature, project pages and public solutions through 18 December 2026, including both sign conventions. We have not independently verified every external result. Indexing and access are incomplete. We invite references to earlier equivalent results and make no claim of historical priority.
