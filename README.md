# DCET · Discrete–Continuum Equivalence Theory

**How many discrete coordinates does a continuum require?**  
[中文](README.zh-CN.md) · [Theorem guide](THEOREMS.md) · [Nine papers](PAPERS.md) · [Proof library](LIBRARY.md) · [DCET 2.2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v2.2.0)

A manifold supplies observables in a finite spectral band. Measure their correlations at times separated by heat evolution. Can a reversible Markov chain on separated sites reproduce every required measurement exactly, with jumps of bounded length? The microscopic spacing stays positive. The locations of the sites and the identification of the observables are part of the problem.

## Dynamics and fractal functions · 1 January 2027

**[10-page synthesis](dcet-dynamics-20270101/synthesis.pdf)** · [431-page proof volume](dcet-dynamics-20270101/proofs.pdf) · [67 chapters](dcet-dynamics-20270101/README.md) · [Download](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/dynamics-2027-01-01)

How much of a dynamical system can one real function reveal? This edition connects the geometry of a graph, the choice of a metric and the spatial cost of reproducing a continuous record.

- **Entropy and geometry.** For a continuous map on a compact metrizable space, the optimized HausLip bound is either the topological entropy or infinite. [Interval and finite graph maps](dcet-dynamics-20270101/interval.md) give equality. [General result](dcet-dynamics-20270101/light.md)
- **Reconstruction.** In the binary heat experiment, a smooth match between open arcs of two distribution graphs recovers the entire stationary law up to exchange of symbols. [Local inverse](dcet-dynamics-20270101/arc.md)
- **Four or five coordinates?** For the first band of the square four-torus, the directed model needs four and detailed balance requires five under the stated common-time and spectral conditions. [Construction](dcet-dynamics-20270101/construction.md) · [Cost of near reversibility](dcet-dynamics-20270101/construction2.md)

## Supplement · DCET 3.0, revised edition

[**Discrete–continuum equivalence at fixed spacing**](dcet3-revised/DCET-3.0-revised.pdf) brings the main arguments together in 60 chapters. The same four-torus illustrates how the number of coordinates changes with the observations. For the interval question of Roth and Roth, see [Theorem 59.7](dcet3-revised/DCET-3.0-revised.pdf#page=547).

[Reading guide](dcet3-revised/README.md) · [Mathematical index](dcet3-revised/INDEX.md) · [References](dcet3-revised/BIBLIOGRAPHY.md) · [PDF and LaTeX sources](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v3.0-revised-supplement)

**[Additional proof volumes D and N](SUPPLEMENTS.md)** · 324 chapters, two syntheses and the longer proofs cited in Chapters 44 and 47 of the revised monograph.

## Fractals, prediction and discrete dimension · 31 December 2026

**[Read the five-page synthesis](dcet-fractals-chaos/synthesis.pdf)** · [187-page proof volume](dcet-fractals-chaos/proofs.pdf) · [51 chapters](dcet-fractals-chaos/README.md) · [Download the edition](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/fractals-2026-12-31)

How much can a binary signal tell us about the dimension of space? In a family of cosine observations on a square torus, exact probabilities of words up to length 27 suffice to recover four active directions. On another four-torus, a whole finite band of observations can hide any prescribed geodesic entropy.

- [Theorem 23](dcet-fractals-chaos/binary.md) gives a necessary and sufficient hierarchy of finite tests for each proposed dimension when the high-rank times can be chosen freely. One binary process encodes data from several heat times.
- [Theorem 17](dcet-fractals-chaos/fiber-information.md) quantifies how much of the past a single exact forecast can retain in the weak cosine experiment.
- [Theorem 18](dcet-fractals-chaos/prescribed-entropy.md) identifies the first spectral band that exposes a hidden direction in the torus example.

## DCET 2.2 · 30 December 2026

[22-page synthesis](dcet22/report.pdf)　 [17-page addendum](dcet22_delta/proofs.pdf)　 [439-page proof volume](dcet22/proofs.pdf)　 [Scope and review](STATUS.md)

## From finite observations to one model

Suppose deeper and deeper experiments admit different discrete models in $n$ dimensions. The sites, weights, observed values and time lists may all change. When does one jump bound suffice to recover a single all-order model?

[Theorem J](dcet22_delta/sharp.md) gives an exact answer in the following setting. Use a complete nonconstant heat band on a smooth closed connected Riemannian manifold. Assume uniformly bounded multiplicities in the reached spectrum and either full gradient rank somewhere or the [transverse drift identity](dcet22/post_transverse.md). At each finite depth the list of positive times must have rational rank greater than $n$ or contain infinitely many distinct times.

$$
J(n)\quad\Longleftrightarrow\quad B<\infty\ \text{ and }\ n\ge e+1.
$$

- $J(n)$ asks for arbitrarily deep finite comparisons with one bound on the jump-to-spacing ratio. Observations remain bounded in each model.
- $e$ is the maximum differential rank of the algebra generated by the observables under products and gradient inner products.
- $B$ counts, uniformly over input energies, how many distinct output energies can be reached by multiplying once by any one of the observed basis functions.

Under these hypotheses a new all-order comparison exists in the **same dimension** for each prescribed compact interval of positive times, with a common model throughout that interval and complete spectral cutoffs. The construction allows the observed values to lack a common bound across the finite models. [Proof review](dcet22_delta/audit_j.md) · [Why a direct limit can fail](dcet22_delta/compact.md)

## Why an extra coordinate can matter

For a fully observed flat four-torus, let $N$ be the maximum number of insertions and optimize the jump length in spacing units separately at each depth. For one prescribed positive heat step, the [sharp growth law](dcet21/audit_patch.md) gives

| Discrete coordinates | Optimal jump-to-spacing ratio, up to constants |
|---|---|
| 3 | $N^{1/3}$ |
| 4 | $(1+\log N)^{1/4}$ |
| 5 | Bounded independently of $N$ |

In four coordinates the necessary range grows slowly but without bound. Five allow one model for all orders. These conclusions concern stationary correlations. [Full unitary representations](dcet2/duality_dimension.md) impose different conditions and can give a different dimension.

## Explore the collection

| Question | Entry point |
|---|---|
| How does the fifth measurement rule out a line? | [Planar construction](equivalence_20261227b/plane.pdf) · [Generic lower bound](equivalence_20261227b/lower.pdf) |
| Can a small change of metric exclude every finite dimension? | [Two axes](equivalence_20261227b/axes.pdf) · [Aspherical manifolds](dcet21/lead_lifts.md) |
| How much of a manifold is visible? | [Effective dimension](dcet22/post_transverse.md) · [Invisible fibres](dcet22/post_visible.md) |
| Which conclusions survive growing multiplicities? | [Packet criterion](dcet22/lead_packets.md) · [Tree decomposition](dcet22_delta/packet.md) |
| Where can I check the proofs? | [Volume index](LIBRARY.md) · [Searchable list of 1,326 chapters](chapters.tsv) |

The research was developed with AI assistance. The library includes original arguments, internal checks, counterexamples and unfinished directions. Review labels describe the work recorded here. External peer review and historical priority remain open. [Build and integrity instructions](LIBRARY.md#using-the-sources)
