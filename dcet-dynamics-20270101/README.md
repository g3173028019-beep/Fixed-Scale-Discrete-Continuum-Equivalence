# DCET · Dynamics and fractal functions

[DCET home](../README.md) · [中文](../README.zh-CN.md) · [Theorem guide](../THEOREMS.md) · [All volumes](../LIBRARY.md)

**[Read the 10-page synthesis](synthesis.pdf)** · [431-page proof volume](proofs.pdf) · [Download the edition](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/dynamics-2027-01-01)

How much of a dynamical system can one real function reveal? The first part constructs functions whose graphs detect positive entropy. The inverse results ask how much information survives when the coordinates, observation labels or most of the graph are lost. The final placement results compare the cost of a directed and a reversible microscopic model at fixed positive spacing.

## Reading paths

| Question | Start here | Follow through |
|---|---|---|
| When does a scalar response detect positive entropy? | [Orbit geometry](readings.md) | [One smooth seed](scalar-resolvent.md) · [Sharpness](review-readings.md) |
| Can the optimized dimension bound strictly exceed entropy? | [Interval maps](interval.md) | [Stable measurements](stable.md) · [General dichotomy](light.md) · [Refinement](review-light.md) |
| Can a fractal record determine its dynamics? | [Unlabelled events](common.md) | [Countable tests](countable.md) · [An unmarked curve](trace.md) |
| What can an open arc reveal about a manifold? | [Graph fragment](arc.md) | [Minimal quotient](inverse.md) · [Sparse observations](inverse2.md) |
| How much memory survives at the critical point? | [Critical law](critical.md) | [Dimension at all parameters](critical2.md) |
| What does detailed balance cost? | [Directed lower bounds](directed2.md) | [Exact realization](construction.md) · [Near balance](construction2.md) |

The [December edition](../dcet-fractals-chaos/README.md) supplies the preceding results on support and prediction. The [research notes](CHECKPOINT.md) specify the hypotheses and outstanding questions.

[Chapter keys](chapters.txt) · [Synthesis TeX](synthesis.tex) · [Volume TeX](proofs.tex) · [Source generation](book_build.py)

## 1 / Entropy and real functions

- 1. [Positive entropy detected by one real function](readings.md) · [PDF p. 6](proofs.pdf#page=6) · [TeX](book-src/readings.tex)
- 2. [Reconstructing a map from one scalar response with an auxiliary rotation](phase.md) · [PDF p. 11](proofs.pdf#page=11) · [TeX](book-src/phase.tex)
- 3. [Phase reconstruction and the exact arithmetic condition for its metric bound](review-P.md) · [PDF p. 14](proofs.pdf#page=14) · [TeX](book-src/review-P.tex)
- 4. [Ordinary resolvents of one fixed smooth scalar seed](scalar-resolvent.md) · [PDF p. 16](proofs.pdf#page=16) · [TeX](book-src/scalar-resolvent.tex)
- 5. [What one discounted function reveals about the expansion spectrum](discount.md) · [PDF p. 23](proofs.pdf#page=23) · [TeX](book-src/discount.tex)
- 6. [One fixed spatial observable suffices for the discounted graph laws](autonomous.md) · [PDF p. 32](proofs.pdf#page=32) · [TeX](book-src/autonomous.tex)
- 7. [Scalar resolvents, close returns and unequal discounts](review-SR.md) · [PDF p. 38](proofs.pdf#page=38) · [TeX](book-src/review-SR.tex)
- 8. [Recovering torus dynamics from one rough scalar function](weierstrass.md) · [PDF p. 45](proofs.pdf#page=45) · [TeX](book-src/weierstrass.tex)
- 9. [Recovering a map from one scalar function](entropy3.md) · [PDF p. 58](proofs.pdf#page=58) · [TeX](book-src/entropy3.tex)

## 2 / Entropy and the choice of metric

- 10. [HausLip for arbitrary continuous interval and graph maps](interval.md) · [PDF p. 66](proofs.pdf#page=66) · [TeX](book-src/interval.tex)
- 11. [Interval review and sharp Lipschitz costs on products](review-interval.md) · [PDF p. 72](proofs.pdf#page=72) · [TeX](book-src/review-interval.tex)
- 12. [Optimizing a Lipschitz metric by exact contacts](topological.md) · [PDF p. 77](proofs.pdf#page=77) · [TeX](book-src/topological.tex)
- 13. [The HausLip equality for light maps, with arbitrary periodic sets](light.md) · [PDF p. 82](proofs.pdf#page=82) · [TeX](book-src/light.tex)
- 14. [Entropy zero, infinite HausLip in finite topological dimension](counter.md) · [PDF p. 87](proofs.pdf#page=87) · [TeX](book-src/counter.tex)
- 15. [The sharp Hölder dimension of a collapsing fan](review-counter.md) · [PDF p. 91](proofs.pdf#page=91) · [TeX](book-src/review-counter.tex)
- 16. [Finite differentiability admits excess dimension at zero entropy](finite-smooth.md) · [PDF p. 95](proofs.pdf#page=95) · [TeX](book-src/finite-smooth.tex)

## 3 / Which histories have positive dimension?

- 17. [Recovering a dynamical system from positive-dimensional binary histories](common.md) · [PDF p. 101](proofs.pdf#page=101) · [TeX](book-src/common.tex)
- 18. [When a countable graph of dimensions determines the dynamics](countable.md) · [PDF p. 112](proofs.pdf#page=112) · [TeX](book-src/countable.tex)

## 4 / From a graph fragment to the space

- 19. [A single plane curve recovers a stationary process](curve.md) · [PDF p. 118](proofs.pdf#page=118) · [TeX](book-src/curve.tex)
- 20. [Local reconstruction from any open arc](arc.md) · [PDF p. 121](proofs.pdf#page=121) · [TeX](book-src/arc.tex)
- 21. [What one patch determines and when its symmetries disappear](germ.md) · [PDF p. 123](proofs.pdf#page=123) · [TeX](book-src/germ.tex)
- 22. [From periodic local dimensions to a Riemannian quotient](inverse.md) · [PDF p. 133](proofs.pdf#page=133) · [TeX](book-src/inverse.tex)
- 23. [Five observations of one smooth sensor](inverse2.md) · [PDF p. 143](proofs.pdf#page=143) · [TeX](book-src/inverse2.tex)
- 24. [Undoing an unknown weighting and an unknown sampling stride](inverse3.md) · [PDF p. 154](proofs.pdf#page=154) · [TeX](book-src/inverse3.tex)

## 5 / Predictive geometry without addresses

- 25. [Reconstructing a heat record from an unlabeled metric dynamical system](multiplicity.md) · [PDF p. 161](proofs.pdf#page=161) · [TeX](book-src/multiplicity.tex)
- 26. [The metric set alone can determine the dynamics and the manifold](angular-set.md) · [PDF p. 168](proofs.pdf#page=168) · [TeX](book-src/angular-set.tex)
- 27. [A canonical metric Cantor set at every positive heat time](angular2.md) · [PDF p. 172](proofs.pdf#page=172) · [TeX](book-src/angular2.tex)
- 28. [Reading dynamics from an unlabelled forecast set](rigidity.md) · [PDF p. 177](proofs.pdf#page=177) · [TeX](book-src/rigidity.tex)
- 29. [Recovering probability calibration by time reversal](affine.md) · [PDF p. 184](proofs.pdf#page=184) · [TeX](book-src/affine.tex)

## 6 / Scalar forecasts and critical behavior

- 30. [What the jumps of a chaotic forecast remember](regularity.md) · [PDF p. 189](proofs.pdf#page=189) · [TeX](book-src/regularity.tex)
- 31. [Local jump data and the stationary law](regularity2.md) · [PDF p. 205](proofs.pdf#page=205) · [TeX](book-src/regularity2.tex)
- 32. [Superpolynomially small intervals and a binary family of fractal functions](interior.md) · [PDF p. 215](proofs.pdf#page=215) · [TeX](book-src/interior.tex)
- 33. [The pressure boundary has zero length](interior2.md) · [PDF p. 228](proofs.pdf#page=228) · [TeX](book-src/interior2.tex)
- 34. [Exact memory and the arcsine law at the entropy threshold](critical.md) · [PDF p. 236](proofs.pdf#page=236) · [TeX](book-src/critical.tex)
- 35. [Dimension at every cosine parameter by moving the forecast chart](critical2.md) · [PDF p. 249](proofs.pdf#page=249) · [TeX](book-src/critical2.tex)

## 7 / Dimension as a measurement

- 36. [Signed words from entropy and fractal dimension](entropy.md) · [PDF p. 264](proofs.pdf#page=264) · [TeX](book-src/entropy.tex)
- 37. [One sparse dimension curve with an unknown sampling pattern](entropy2.md) · [PDF p. 272](proofs.pdf#page=272) · [TeX](book-src/entropy2.tex)

## 8 / Hidden entropy and placement

- 38. [Hidden entropy without spectral gaps](hidden.md) · [PDF p. 280](proofs.pdf#page=280) · [TeX](book-src/hidden.tex)
- 39. [Hidden chaos forced by the complete output law](directed.md) · [PDF p. 288](proofs.pdf#page=288) · [TeX](book-src/directed.tex)
- 40. [A sharp mixed-time dimension bound without a finite preparation](directed2.md) · [PDF p. 293](proofs.pdf#page=293) · [TeX](book-src/directed2.tex)
- 41. [Reconstructing a spectral gap from long wavelengths](geometry.md) · [PDF p. 301](proofs.pdf#page=301) · [TeX](book-src/geometry.tex)
- 42. [Alternating cuts recover the directed placement dimension](geometry2.md) · [PDF p. 310](proofs.pdf#page=310) · [TeX](book-src/geometry2.tex)
- 43. [Review of alternating cuts and tests at infinity](review-AC.md) · [PDF p. 316](proofs.pdf#page=316) · [TeX](book-src/review-AC.tex)
- 44. [Conditional escape, entropy cost and the remaining directed case](geometry3.md) · [PDF p. 324](proofs.pdf#page=324) · [TeX](book-src/geometry3.tex)
- 45. [Exact directed realization in the spectral lattice dimension](construction.md) · [PDF p. 330](proofs.pdf#page=330) · [TeX](book-src/construction.tex)
- 46. [Sharp displacement cost for arbitrarily small hidden time asymmetry](construction2.md) · [PDF p. 344](proofs.pdf#page=344) · [TeX](book-src/construction2.tex)

## 9 / Geometric classification and sharpness

- 47. [Repeated periodic contacts with exactly D parameters](review-light.md) · [PDF p. 359](proofs.pdf#page=359) · [TeX](book-src/review-light.tex)
- 48. [Final check of RL1–RL2 and sharp nonattainment](review-RL.md) · [PDF p. 363](proofs.pdf#page=363) · [TeX](book-src/review-RL.tex)
- 49. [Periodic smoothing checks and the sharp zero-entropy coefficient](review-FS.md) · [PDF p. 366](proofs.pdf#page=366) · [TeX](book-src/review-FS.tex)
- 50. [A plane curve that recovers its generating dynamics](trace.md) · [PDF p. 373](proofs.pdf#page=373) · [TeX](book-src/trace.tex)
- 51. [An integer read from finite orbit experiments](stable.md) · [PDF p. 376](proofs.pdf#page=376) · [TeX](book-src/stable.tex)
- 52. [Trace review and the information in an untagged arc](review-trace.md) · [PDF p. 378](proofs.pdf#page=378) · [TeX](book-src/review-trace.tex)

## 10 / Further results and proof checks

- 53. [Audit of the graph germs and angular sets](review-GM.md) · [PDF p. 382](proofs.pdf#page=382) · [TeX](book-src/review-GM.tex)
- 54. [Review of hidden entropy and a direct return-time bound](review-H.md) · [PDF p. 386](proofs.pdf#page=386) · [TeX](book-src/review-H.tex)
- 55. [Review of L1–L4 and a limit of local inversion](review-L.md) · [PDF p. 389](proofs.pdf#page=389) · [TeX](book-src/review-L.tex)
- 56. [Independent review of the small-asymmetry construction](review-S.md) · [PDF p. 393](proofs.pdf#page=393) · [TeX](book-src/review-S.tex)
- 57. [Audit of the weighted inverse and a quantitative spectral estimate](review-U.md) · [PDF p. 396](proofs.pdf#page=396) · [TeX](book-src/review-U.tex)
- 58. [Review of WA and WH, with a critical extension](review-WA.md) · [PDF p. 400](proofs.pdf#page=400) · [TeX](book-src/review-WA.tex)
- 59. [Independent audit of the support and calibration inverses](review-affine.md) · [PDF p. 404](proofs.pdf#page=404) · [TeX](book-src/review-affine.tex)
- 60. [Proof checks for the distribution curves and the angular set](review-arc.md) · [PDF p. 406](proofs.pdf#page=406) · [TeX](book-src/review-arc.tex)
- 61. [Independent check of the critical inverse and arcsine law](review-critical.md) · [PDF p. 409](proofs.pdf#page=409) · [TeX](book-src/review-critical.tex)
- 62. [Check of the discounted affine and conformal graph formulas](review-discount.md) · [PDF p. 411](proofs.pdf#page=411) · [TeX](book-src/review-discount.tex)
- 63. [Independent check of the sparse uncalibrated inverse](review-entropy2.md) · [PDF p. 413](proofs.pdf#page=413) · [TeX](book-src/review-entropy2.tex)
- 64. [Graph spectra across all charts](review-graphs.md) · [PDF p. 415](proofs.pdf#page=415) · [TeX](book-src/review-graphs.tex)
- 65. [Independent check of the pressure boundary and graph extension](review-interior2.md) · [PDF p. 418](proofs.pdf#page=418) · [TeX](book-src/review-interior2.tex)
- 66. [Checks on the discounted reading theorem](review-readings.md) · [PDF p. 422](proofs.pdf#page=422) · [TeX](book-src/review-readings.tex)
- 67. [Independent check of the moving-chart dimension argument](review-sumset.md) · [PDF p. 424](proofs.pdf#page=424) · [TeX](book-src/review-sumset.tex)
