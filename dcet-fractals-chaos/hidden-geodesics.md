# One invisible circle permits arbitrarily large geodesic entropy

**Theorem 14.** There are smooth metrics on the *same four-torus* with identical complete-band heat data at every positive gap and every order, with unit geodesic entropy ranging from zero to arbitrarily large values. For each prescribed compact interval of positive times one fixed-spacing comparison in four coordinates serves the entire family. In the positive-entropy examples there are compact invariant sets of noninteger Hausdorff dimension strictly between two and three carrying positive entropy. Their entropy can also be made arbitrarily large. The visible differential rank is three. A single additional observed direction attaining rank four somewhere would exclude those chaotic examples in the high-time-rank regime.

The chaos is introduced through a geometric degree of freedom invisible to this entire band. The [forecast fractals](prediction.md), in contrast, are determined by the specified affine readout of the shared record. Neither changing the microscopic spacing nor appending an independent chaotic factor is needed for the example. The hidden fiber is a circle with constant length.

## 1. Exactly the same observation operator

On \(M=\mathbb T^3\times S^1\) use coordinates \((x,y,z,\theta)\) of period \(2\pi\). Let \(0<\eta<1\) and let \(A=A_1(x,y)\,dx+A_2(x,y)\,dy\) be a smooth real one-form. Use the metric
\[
                g_A=dx^2+dy^2+dz^2+\eta^2(d\theta+A)^2 .          \tag{31}
\]
Normalized volume is the same Haar probability for every \(A\). The orthonormal frame
\[
        \partial_x-A_1\partial_\theta,\quad
        \partial_y-A_2\partial_\theta,\quad
        \partial_z,\quad\eta^{-1}\partial_\theta
\]
has divergence zero term by term. Thus on functions independent of \(\theta\) the nonnegative Laplacian is exactly the square three-torus Laplacian. On the vertical Fourier component \(k\ne0\), the last square in the energy form alone gives the lower bound \(k^2/\eta^2>1\). All modes separate by \(k\) because the coefficients are independent of \(\theta\).

The complete cutoff through energy one therefore consists precisely of the unit and both coordinate phases of \(x,y,z\). Their products and heat continuations stay in the \(\theta\)-independent sector. Consequently **all** positive-gap words coincide for the entire family. The reached space is exactly that sector since coordinate characters generate every three-torus frequency. [H2A](../dcet22/hom_a2.md) gives the same minimum four for one listed time or for any prescribed compact positive interval. Choosing one comparison for the base works simultaneously for all metrics in (31). Even the upper cutoff can be taken at any fixed finite energy \(\Lambda\ge1\) by first choosing \(\eta^{-2}>\Lambda\). Keep the corresponding complete base band throughout that experiment.

## 2. A chaotic invariant subsystem at nonzero fiber momentum

The geodesic Lagrangian is half the squared speed in (31). The constant momentum \(q=\eta^2(\dot\theta+A(\dot x,\dot y))\) gives the unit-speed identity
\[
       \dot x^2+\dot y^2+\dot z^2=1-q^2/\eta^2.
\]
Fix \(0<q<\eta\), set \(z=0,\dot z=0\), and put \(v=(\dot x,\dot y)\). Eliminating \(\dot\theta\) gives the reduced Lagrangian \(|v|^2/2+q A(v)-q^2/(2\eta^2)\), by subtracting \(q\dot\theta\) before substitution. The resulting equations are
\[
       \dot X=v,\quad \dot v_i=q\sum_j(\partial_i A_j-\partial_j A_i)v_j,
       \quad \dot\theta=q/\eta^2-A(v),\qquad X=(x,y).
\]
This is the standard magnetic flow in the mathematical sense of a geodesic equation twisted by an exact two-form. The first two equations are autonomous on a compact three-dimensional constant-speed bundle. The last equation makes the lift a circle extension.

On the flat two-torus at the chosen positive energy, the zero two-form has nonhyperbolic closed orbits, for instance the parallel family of closed coordinate lines. [Miranda, Theorem 1.1 and the discussion immediately above it](https://arxiv.org/pdf/math/0606740#page=2) supplies a smooth exact two-form \(d\alpha\) with strictly positive flow entropy there. In the convention of that paper the reduced Lagrangian is \(|v|^2/2-\alpha(v)\), so take \(A=-\alpha/q\). The lifted geodesic subsystem projects onto this flow, giving positive entropy by factor monotonicity. For \(A=0\) the full geodesic motion is flat with derivative growing at most linearly, so its entropy vanishes.

Now put \(A_N=\sum_{i=1}^2 A_i(Nx,Ny)\,dX_i\) for any positive integer \(N\). The coefficients themselves are composed with the cover. The derivatives acquire the factor \(N\). The map \((X,v)\mapsto(NX,v)\) intertwines the new reduced flow at time \(s\) with the original one at time \(Ns\). The entropy of the full unit geodesic flow is at least \(N h_0\), where \(h_0>0\) is the original reduced entropy. Throughout, \(\eta\), the base length scale, the band and the microscopic comparison remain fixed. In particular the family can stay uniformly comparable to one fixed flat metric in quadratic-form norm.

## 3. Genuine fractal sets in the unit tangent bundle

Positive entropy of this nonsingular smooth three-dimensional reduced flow gives a transverse homoclinic orbit and a hyperbolic horseshoe for an iterate of a section return. See [Miranda](https://arxiv.org/pdf/math/0606740#page=2) and [the flow horseshoe theorem in Hasselblatt's notes](https://www.ms.u-tokyo.ac.jp/publication/docs/lecturenotes16-hasselblatt.pdf#page=316). We detail the dimension step so that a noninteger value is guaranteed.

Choose the two-symbol horseshoe for a fixed iterate \(F\) of the return map. In its coding, agreement on indices \(-j,\ldots,j\) gives section distance at most \(C\beta^j\) for some \(0<\beta<1\), by the uniform contraction and expansion of the two-sided hyperbolic strips. Conversely take \(B>1\) bounding Lipschitz constants of \(F,F^{-1}\) on this compact horseshoe. Differing symbols at some \(|i|\le j\) give distance at least \(cB^{-j}\) by separation of the two compact strips. Retain the sequences free only at multiples of an integer \(l\), fixing zero elsewhere. The section set \(E_l\) is invariant for \(F^l\), still a binary full shift for that iterate. Covering by the central cylinders and using fair independent digits at free positions gives
\[
              0<\frac{2\log2}{l\log B}
                \le\dim_H E_l\le\frac{2\log2}{l|\log\beta|}.
\]
Choose \(l\) large enough for the upper bound to be below one. The union of its \(l\) phases for \(F\) has positive entropy. Return times on the horseshoe are positive and bounded above, hence its flow saturation has positive entropy by the suspension entropy formula. See [the Abramov formula for suspensions, §3.2.4](https://burguet.pages.math.cnrs.fr/files/JDE.pdf#page=22). The saturation has dimension \(1+\dim_H E_l\): a short flow box contains a bi-Lipschitz product with an interval, and a bounded segment of flow from finitely many section pieces covers the saturation. The full preimage in the circle extension has dimension \(2+\dim_H E_l\) by local product charts and entropy at least that of the factor. The degree-\(N^2\) finite covering used above preserves Hausdorff dimension of the reduced preimage and multiplies the entropy lower bound by \(N\). This proves the fractal statement.

## 4. Where equivalence excludes chaos

Horizontal motion \(q=0\) in (31) projects to straight lines. Turning on the conserved \(q\) creates the curvature term in the projected equation. The band cannot see it. For full gradient rank at even one point the opposite conclusion on geodesic entropy holds in the high-rank observation regime by [GD](../dcet21/geo_final_dynamics.md). The same exclusion extends to the **closure of the unaligned reversible output laws** in [Theorem 13](word-closure.md). Indeed (30) gives uniform projected-row supports after every fixed number of letters and energy projections, including any fixed gradient expression by the double commutator. The integral Parseval reduction gives the frame hypothesis of [H](../dcet21/lead_horizontal.md), or the spanning hypothesis of [SV](../dcet21/lead_spanning.md). This supplies exactly the finite geodesic frequencies, the finite isometric quotient, and the finite spectral word inputs to GD. Its argument after that point uses only these continuum conclusions. Thus positive geodesic entropy with full gradient rank precludes even arbitrarily accurate stationary reversible realizations of a fixed spanning output law at a fixed jump bound and time rank greater than \(n\).

This yields a finite witness in principle. If no finite family of output words had a positive uniform discrepancy over the candidate models, approximating the first \(j\) words to \(1/j\) would contradict the exclusion. The proof gives existence of a finite witness, with no numerical length estimate for a general metric.
