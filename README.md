# Middle quotas for Boolean antichains

How many sets can sit outside the two middle levels when both of those levels must remain crowded? A family is an antichain if no member contains another.

**On 15 points**, require at least 1,438 sets of size seven and 1,438 of size eight. An equal split above and below those sizes allows at most 1,660 outside sets. The optimum is 2,002, and all of them must be on the same side.

[Read the illustrated introduction: When an Even Split Costs You 342 Sets](article.md)

## Papers

- [When equal quotas force unequal antichains on the Boolean lattice](middle-quotas.pdf) · [LaTeX](middle-quotas.tex). Start here. This paper studies the limiting advantage of allowing unequal outside counts, sharp comparisons for adjacent shadow increments, and unequal middle quotas.
- [How far can an antichain extend beyond two crowded middle levels?](thresholds.pdf) · [LaTeX](thresholds.tex). Companion treatment of the tight-quota staircase and the families attaining its thresholds. The papers overlap in their setup and tight-quota results.

For a ground set of size 2k+1, write B = binom(2k,k+1), the largest feasible common minimum for the two middle levels. Relax each minimum to B−s. As s/B tends to a fixed fraction strictly between zero and one, the gain over the best balanced split, divided by B/k, tends to zero up to and including 1/6 and to a positive limit above 1/6. This is not a prediction of the first finite improvement.

## Reproduce the calculations

Run from the repository root with Python 3.11 or later. The checks use the standard library. Run each suite in its own directory because each has its own quota module. Do not enable Python optimization; the scripts use assertions.

```sh
(cd checks && python3 -B -m unittest -q && python3 -B verify.py && python3 -B check_revision.py)
(cd threshold-checks && python3 -B -m unittest -q && python3 -B verify.py)
```

Compare with [recorded output](verification.txt); timings can vary. Finite checks exercise examples, bounded cases and identities. They cannot establish the asymptotic theorem. The arguments and references are in the papers.

To check the distributed files before rebuilding, run `shasum -a 256 -c SHA256SUMS` (or `sha256sum -c SHA256SUMS`). To rebuild with [Tectonic](https://tectonic-typesetting.github.io/), run `tectonic middle-quotas.tex` and `tectonic thresholds.tex`. The first run may download TeX packages. PDF bytes can change with the build environment.

## Status and credit

Research manuscripts, not peer reviewed. Adam Blake Culler directed the project. GPT-6.3 Astra through Hermes Agent developed the mathematical arguments and prepared the manuscripts and computational checks. Separate model runs reviewed parts of the work. See the research transparency statements in the papers. No claim of priority is made. See [CITATION.bib](CITATION.bib) for title-based citations.
