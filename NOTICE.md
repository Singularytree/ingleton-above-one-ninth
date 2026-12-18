# Authorship, related work and AI assistance

## Authorship

We publish this preprint and its formal proof under the pseudonym **[Singularitree](https://github.com/Singularytree)**. The account name is **Singularytree**. Singularitree selected the question, directed the investigation, requested stronger results and arranged a separate AI audit. We use “we” throughout the manuscript as an authorial convention.

## Related work

We build on common shifts and conditional hashing. We credit [Søren Riis](https://doi.org/10.5281/zenodo.23662511) for the binary conditional hashing construction and [Gökhan Mergen](https://www.gokhanmergen.com/agentic-information-theory/papers/ingleton-score-four-variable.html) for the finite-field development. Our paper describes the weighted construction, two linear maps and translation covering that lead to our finite witness. We make no claim of priority for the general methods. See [RESULT.md](RESULT.md) for the comparison and its limits.

## Tools and review

We used an OpenAI AI assistant to investigate the literature, develop the construction and arguments, write the Lean and Python code, run the checks, and prepare the manuscript and repository. A separate AI reviewer reported recompiling and replaying the lower proof, independently checking its numerical data and attempting to falsify the result. It did not audit every proof line. We have no independent human peer review to report.

Lean verifies the mathematical statement as formalized. The interpretation of the definitions, attribution, novelty and scientific importance require separate judgment. The exact optimum remains open.

## Distribution

The repository provides our research materials for inspection. We grant no additional license in this release. The cited works and external dependencies retain their respective terms. We refer to [Lean](https://github.com/leanprover/lean4/tree/v4.24.0) and [Mathlib](https://github.com/leanprover-community/mathlib4/tree/v4.24.0) as dependencies. Their source trees, binary distributions and caches are excluded from the release.
