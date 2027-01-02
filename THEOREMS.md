# A guide to the results

[Home](README.md) · [中文](README.zh-CN.md) · [Library](LIBRARY.md) · [Review status](STATUS.md)

The [supplementary monograph](dcet3-revised/README.md) has its own [statement index](dcet3-revised/INDEX.md). For the two-sided recognition criterion see [Theorem 1.3](dcet3-revised/DCET-3.0-revised.pdf#page=9), for the directed rank test see [Theorem 33.1](dcet3-revised/DCET-3.0-revised.pdf#page=293), and for the interval result see [Theorem 59.7](dcet3-revised/DCET-3.0-revised.pdf#page=547).

[Supplementary volumes D and N](SUPPLEMENTS.md) provide the longer proofs, original chapter numbers and further examples.

## The data

Let $M$ be closed, connected and smooth with a Riemannian metric and normalized volume. Fix its nonnegative Laplacian $L$ and a nonconstant complete band through energy $\Lambda$. For band functions $f_i$, write $A_f$ for multiplication. At order $m$ the record consists of

$$
\langle 1,A_{f_1} e^{-s_1L} A_{f_2}\cdots e^{-s_{m-1}L}A_{f_m}1\rangle.
$$

There is one factor at each instant. Each gap allows any nonempty ordered composition of the listed steps. Through order five, for example, the number of factors is bounded and the waits are unrestricted. A common unital isometry must identify the observed band, step actions and complete closed cutoffs with the corresponding discrete data. Reversibility means detailed balance with respect to the stationary probability. A complementary cutoff can be relaxed in the finite tests of Theorem J.

For positive times the rational rank is the dimension of their span over the rationals. Two regimes recur in these volumes. One asks if **some** list of rank above the candidate placement dimension works. The other prescribes an infinite set in a compact positive interval and a common finite jump cap. A negative result requiring time rank greater than the candidate dimension excludes only $n<r$ on a fixed finite list of rank $r$.

## Dynamics and fractal functions

The January volume distinguishes detection of positive entropy, recovery of a map and reconstruction of a measured space. Each result uses different observations.

- **Detection on a smooth manifold.** For each fixed smooth self-map in dimension $d$, a single smooth scalar seed drawn from the specified law almost surely detects positive entropy through $d$ readings of a weighted orbit sum at a suitable discount. The test takes a supremum over smooth input maps. [Readings](dcet-dynamics-20270101/readings.md) · [Scalar response](dcet-dynamics-20270101/scalar-resolvent.md)
- **Choice of metric.** Let $\mathrm{HausLip}$ be the infimum of Hausdorff dimension times the positive logarithm of the Lipschitz constant over compatible metrics for which both quantities are finite. The [classification](dcet-dynamics-20270101/light.md) excludes a finite strict gap above topological entropy. [Interval case](dcet-dynamics-20270101/interval.md) · [Nonattainment](dcet-dynamics-20270101/review-RL.md)
- **Inverse problems.** [Event graphs](dcet-dynamics-20270101/common.md) recover ergodic positive-entropy systems up to measure-theoretic conjugacy. [Open arcs](dcet-dynamics-20270101/arc.md) and [sensors](dcet-dynamics-20270101/inverse.md) recover binary heat records and minimal visible geometry.
- **Placement.** The [directed construction](dcet-dynamics-20270101/construction.md) and [matching lower bounds](dcet-dynamics-20270101/directed2.md) give four coordinates on the square four-torus under the specified mixed-time and spectral conditions. The [sharp cost near detailed balance](dcet-dynamics-20270101/construction2.md) concerns one fixed time and does not impose the same uniform cutoff on the invisible complement.

## From one binary process to exact placement

For each candidate dimension $n$, [Theorem 23](dcet-fractals-chaos/binary.md) encodes the mixed positive-gap data in a stationary binary process. A hierarchy of finite, spatially local reversible models characterizes the existence of an exact comparison at freely chosen times of rational rank greater than $n$. The spatial bounds are uniform across stages. Each stage is finite and the criterion requires unbounded depth. It allows unbounded spectral multiplicities.

For a single physical sampling time, [Theorem 16](dcet-fractals-chaos/finite-test.md) uses an additional local waiting-rank test. [Chapter 47](dcet-fractals-chaos/jet-extension.md) reduces that test to a scalar inequality.

### What the observations can distinguish

- [One bit on a torus](dcet-fractals-chaos/scalar-torus.md) and [entropy inversion](dcet-fractals-chaos/entropy-recovery.md) recover active coordinates under the stated cosine model.
- [Hidden geodesics](dcet-fractals-chaos/prescribed-entropy.md) vary the metric while preserving the complete measured band. A higher cutoff reveals an obstruction to finite-dimensional realization.
- [Prediction and memory](dcet-fractals-chaos/fiber-information.md) separate the entropy rate of the signs from the average contraction of the forecast. In the stated parameter window the lost information rate is their positive difference for almost every parameter.

## The 2.2 comparison theorem

For a candidate dimension $n$, ask whether arbitrarily deep finite models admit a uniform bound on jump length divided by spacing. Under the hypotheses below this yields a new all-order model. The input models need not have a common upper bound on their observation amplitudes, nor must their time lists converge.

| Step | Relevant result | Conditions and conclusion |
|---|---|---|
| Recover the criterion | [J](dcet22_delta/sharp.md) · [JA](dcet22_delta/audit_j.md) | One full-rank point or [TV1](dcet22/post_transverse.md), uniformly bounded reached multiplicities and the time quantifier above. Finite valence and $n\ge e+1$ are necessary and sufficient. |
| Identify the exponent | [QS](dcet22/uv_shift.md) · [TV](dcet22/post_transverse.md) | The full-rank answer uses $d$. With invisible fibres and the drift identity, $e$ is the maximum differential rank of the algebra generated by the observables, multiplication and $\Gamma(f,g)=\langle df,dg\rangle$. |
| Allow growing multiplicities | [MP](dcet22/lead_packets.md) · [PX](dcet22/post_paths.md) · [VP](dcet22/post_visible.md) | A criterion for existence in **some** finite dimension under the transition-rank or short-path assumptions. The overlap and sparse frame conditions are part of the tests. |
| Fill sparse relations | [JJ and JT](dcet22_delta/packet.md) · [Review](dcet22_delta/check_jt.md) | Under the overlap hypothesis and JJ1, finite-depth tests imply existence in finite dimension. A tree with bounded span intersections and lower frame control supplies JJ1. The construction can increase dimension. |
| Test the limits of the argument | [Frame obstruction](dcet22_delta/frame.md) · [DCO](dcet22_delta/compact.md) | A sequence can match the record at each depth and still lose absolute integrability in its limit. This leaves open construction of a different realizing model. |

The valence in J counts the union of output energies reached by a single multiplication. If $H_\lambda$ is an input energy space, $\Pi_\mu$ an output energy projection and $A_p$ the centered observable multipliers, the test is

$$
B=\sup_\lambda\#\{\mu:\Pi_\mu A_p\Pi_\lambda\ne 0\text{ for some }p\}<\infty.
$$

## Geometry and observation order

| Question | Where to start | What is proved in the manuscript |
|---|---|---|
| What can be recognized for prescribed countable records? | [R2](dcet2/recognition.md) · [Endpoint example](dcet2/recognition_hidden.md) | A coherent branch through finite feasibility tests is required. There is no general finite stopping rule. |
| What changes at five insertions? | [FP](equivalence_20261227b/plane.pdf) · [F5](equivalence_20261227b/lower.pdf) | For a single positive step and a generic smooth metric in dimension at least two, the minimum is one through four, two through five, and infinite from six. See the [six-factor tests](dimensions_20261227/generic.pdf). |
| Can geometric information alone decide the answer? | [AT](dcet21/lead_lifts.md) · [GH](dcet21/geo_final.md) | In the all-order high-rank regimes, one full-rank point suffices for the flatness classification on aspherical manifolds and the listed classification in locally homogeneous dimensions three and four. |
| What if energy multiplicities grow? | [H9](dcet22/hom_low.md) · [Review](dcet22/depth_review_hom.md) | On compact connected normal homogeneous spaces the effective quotient has minimum $e+1$ through effective dimension nine, including a single prescribed positive step. |
| Can a flow obstruct realization? | [GU](dcet21/lead_uniform.md) · [Orbit review](dcet21/audit_gd.md) | At full rank somewhere, finite all-order realization in the high-rank setting forces polynomial bounds on the differential of the geodesic flow. |
| Which property of a graph matters? | [NY+](dcet21/nil_placement.md) · [RG](dcet21/regular.md) | Support growth, least placement dimension and maximum supportable visible rank are distinct. Regular maps between the indicated equal-dimensional groups force quasi-isometry. |
| What is the cost of preserving the whole operator system? | [UD2](dcet2/duality_dimension.md) · [LP4](dcet21/localdual_poles.md) | For local multiplication and a local Laplacian, the minimum combined cost of coordinates and polynomial site multiplicity equals the algebraic independence rank of the generated gradient algebra. LP4 treats a particular scalar eigenphase setting. |

## A comparison on the square four-torus

Use the first complete band including the constant. Through five observations on a fixed finite time list one coordinate suffices. At all orders with a common infinite time set the minimum is five. Requiring a full local unitary representation of the coordinate multipliers and Laplacian gives four scalar coordinates. At one time and all orders, adding compact multiplication errors on the entire reached space leaves the minimum between 13 and 15. [Detailed comparison](dcet21/report.pdf#page=34) · [Critical error estimates](dcet22/route_frozen.md)
