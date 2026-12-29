# Explicit asymmetric analytic spheres at all positive times

## 1. A simple first probe and a point-separating complete band

**Theorem MX.** In every dimension \(d\ge3\), including four, there are real-analytic metrics on \(S^d\) arbitrarily close in the smooth topology to the unit round metric, with all of the following properties.

* The isometry group is trivial. The first positive eigenvalue is simple, with an explicit eigenfunction \(t\).
* The complete band of the first \(d+1\) positive modes and the unit embeds the manifold, with differential rank \(d\) everywhere.
* Already the scalar first band and the unit exclude every finite-dimensional separated bounded-jump realization of all positive-gap words at any one prescribed positive heat step. All times work for the same source. The obstruction also applies to the larger point-separating band.

For the square-root example below, every site must have at least \(2^{k-1}+1\) destinations in exactly \(k\) steps. Two other examples use a degree-six polynomial or a rational speed with a complex pole. A fourth example has a quartic speed with only simple zeros and uses the nonreal period argument. The metrics here are explicit finite-parameter analytic deformations. No residual selection of the metric is used.

## 2. The scalar geometry

Use ambient coordinates \((x,t)\in\mathbb R^d\times\mathbb R\) with \(|x|^2+t^2=1\). Write \(x=(\sin s)\omega,\ t=\cos s,\ 0<s<\pi,\ \omega\in S^{d-1}\). Let \(c(t)\) be any even real-analytic function on a neighborhood of \([-1,1]\), nonnegative there on the real interval and not identically zero. For small \(\eta>0\) put
\[
 \begin{split}
 A(t)&=1+\eta(1-t^2)c(t),\\
 D(t)&=\exp\left(d\eta\int_1^t\frac{u c(u)}{A(u)}\,du\right),
          \qquad B(t)=(D(t)/\sqrt{A(t)})^{1/(d-1)},\\
 g_\eta&=A(t)^{-1}\,ds^2+\sin^2s\,B(t)^2 g_{S^{d-1}} .
 \end{split}                                                     \tag{MX1}
\]
The functions \(A,D,B\) are positive and even on the interval, with \(A(\pm1)=D(\pm1)=B(\pm1)=1\). The tensor extends analytically at both poles. Indeed it equals \(B^2 g_{\rm round}+(A^{-1}-B^2)dt^2/(1-t^2)\) with removable coefficient singularities. Its volume in the \(t\) coordinate is proportional to
\[
                       b(t)=(1-t^2)^{(d-2)/2} D(t)/A(t)
\]
times the round angular measure. The squared gradient is \(a(t)=(1-t^2)A(t)\). Differentiation gives \((ab)'=-dt\,b\), where \(d\) denotes the dimension and the right side is the product \(-d\cdot t\cdot b(t)\). Thus \(\Delta t=d\,t\). This construction extends the [earlier one-variable torus formula](../reconstruction_20261226/dimension_count.md) to a sphere with smooth collapse at both ends.

At \(\eta=0\) the first positive cluster has eigenvalue \(d\), with orthonormal basis \(\sqrt{d+1}\,x_i,\sqrt{d+1}\,t\) for probability volume. The next energy is \(2(d+1)\). The longitudinal mode \(t\) retains eigenvalue \(d\). All \(d\) transverse first derivatives of the eigenvalues are equal by orthogonal symmetry. Their sum, including the zero longitudinal derivative, is
\[
        (d+1)\int_{S^d}\operatorname{tr}_{g_{\rm round}}
                  \left.\frac{d}{d\eta}g_\eta^{-1}\right|_0\,d\mu_{\rm round}>0 .
\]
To verify this, take the trace of the splitting form obtained by differentiating energy minus \(d\) times the mass on the isolated cluster. The sums of squared values and squared gradient norms are \(d+1\) and \(d(d+1)\), so the volume derivative cancels. The sum of the differential tensors is \((d+1)g_{\rm round}\). The radial cometric derivative is \((1-t^2)c(t)\ge0\), positive somewhere. The angular cometric derivative relative to the round one is \(-2\dot B\ge0\), since
\[
                  (d-1)\dot B
                  =d\int_1^t u c(u)\,du-\tfrac12(1-t^2)c(t)\le0 .
\]
Here dots denote derivatives at zero. Thus the transverse directions move strictly upward. These first-order statements follow by choosing a smooth frame for the isolated cluster via the resolvent contour and differentiating its finite matrix. There is consequently a simple first energy \(d\) for small positive \(\eta\).

The entire cluster remains separated from the next energy and its projection applied to the round coordinates converges in \(C^1\) to those coordinates, by elliptic regularity and the isolated spectral contour. An embedding of a compact manifold remains an embedding under small \(C^1\) perturbation. This follows from local lower estimates in finitely many immersion charts and compactness of the pairs outside a neighborhood of the diagonal. An invertible change of basis preserves this property. Thus the complete cutoff \(\Lambda=(d+2(d+1))/2\) can be used for the larger band near the round metric.

## 3. Destroying all isometries while keeping the scalar sector

On the unit angular sphere write \(P_\omega=I-\omega\omega^{\mathsf T}\). For \(1\le i\le d\) let
\[
    T_i(\omega)=\omega_i\left((P_\omega e_i)(P_\omega e_i)^{\mathsf T}
                       -\frac{1-\omega_i^2}{d-1}P_\omega\right).
\]
These symmetric matrices annihilate the radial vector and have zero angular trace. Define
\[
     S(x,t)=(\sin s)^5\left(\sum_{i=1}^d t^{2i-2} T_i(\omega)
                                               +t T_1(\omega)\right).
\]
Every entry of \(T_i\) has only odd polynomial degrees one, three and five in \(\omega\). Multiplication by \((\sin s)^5\) thus makes each entry a polynomial in \(x\), using \(\sin^2s=|x|^2\). In particular \(S\) extends analytically across the poles. Replace \(g_\eta\) by
\[
            g_{\eta,\zeta}
                 =g_\eta+B^2\langle dx,(\exp(\zeta S)-I)dx\rangle ,
                                  \qquad \zeta\ne0 .             \tag{MX2}
\]
In polar coordinates the new angular block is \(\sin^2s\, B^2\langle d\omega,\exp(\zeta S)d\omega\rangle\), and the radial block and cross terms are unchanged. It is positive definite and has the same determinant in the angular variables because the trace is zero. Hence the volume law, \(a(t)\), and the entire scalar differential operator are preserved. For each small \(\eta>0\), take \(|\zeta|\) sufficiently small to preserve first simplicity and the embedding cluster. One may for example take \(\zeta=\eta^2\) for all sufficiently small \(\eta>0\), since coefficient perturbations of order \(O(\eta^2)\) change the bounded initial eigenvalues by \(O(\eta^2)\) by comparison of the energy and mass forms, while the first splitting is of order \(\eta\).

Any isometry preserves \(t\) up to its sign by simplicity. It sends \(s\) to \(s\) or \(\pi-s\). The angular map is independent of \(s\): the image of the radial direction is perpendicular to the image of each level and the metric has zero cross terms. Since \(A,B\) are even and \(\exp(\zeta S)\to I\) at both poles, comparison of the angular metrics at a pole shows that the angular map is a round isometry, represented by \(O\in O(d)\). Uniqueness of the symmetric logarithm of a positive definite matrix, and the fact that \(S\) annihilates the radial direction, now give
\[
                O^{\mathsf T} S((\sin s)O\omega,\pm t)\,O
                                =S((\sin s)\omega,t).
\]
Divide by \(\sin^5s\) and compare the even powers of \(t\). Each \(T_i\) must be preserved by this same \(O\). For \(d\ge3\) the trace-free part of a nonzero rank-one angular form never vanishes, so the zero set of \(T_i\) is the equator \(\omega_i=0\) and the two isolated points \(\pm e_i\). Hence \(O\) preserves the line \(\mathbb R e_i\), and the sign of that axis is fixed by the odd factor \(\omega_i\). It follows that \(O=I\). The coefficient at the odd power \(t\) excludes the negative sign on the scalar as well. Thus the metric has no nonidentity isometry.

## 4. Four choices of speed

Each row uses the metric (MX2) with the indicated \(c\), and \(\zeta=\eta^2\) for small positive \(\eta\).

| \(c(t)\) | Complex behavior of \(a(t)=(1-t^2)A(t)\) | Consequence |
|---|---|---|
| \(t^2\) | Polynomial of degree six | \(\mathcal D_2=0\) by [MS](general_metric_scalar.md) |
| \(1/(1+t^2)\) | A simple pole at \(t=\mathrm i\) | \(\mathcal D_2=0\) by MS |
| \(2+\sqrt{1+t^2}\) | Nonzero value with a nonzero square-root term at \(t=\mathrm i\) | \(\mathcal D_1\) consists of constants by MS |
| \(1\) | Squarefree quartic with roots \(\pm1,\ \pm\sqrt{1+1/\eta}\) | Finite-dimensional \(\mathcal D_1\) at a sufficiently large integer multiple of the given step by [MP](general_metric_period.md) |

In the first two rows analytic continuation along an ordinary path to the indicated singularity is possible by avoiding finitely many zeros and poles. In the third row at \(t=\mathrm i\), \(1-t^2=2\), so the analytic constant is \(2(1+4\eta)\ne0\) and the first noninteger term has exponent \(1/2\) with nonzero coefficient. One may approach along the imaginary axis from the origin, where all preceding speed values are positive. In the fourth row the two endpoint roots are physical and the other roots lie strictly outside the range. Thus every row gives the asserted exponential growth at every fixed positive heat time. This proves MX. \(\square\)

In dimension four the construction has one simple first mode and a five-mode positive cluster whose joint differential has rank four. It does not use a predetermined continuum-to-site dictionary. An overall finite rescaling by \(R^2\) multiplies wavelengths by \(R\) and leaves the obstruction intact, since the effective time merely changes from \(\tau\) to \(\tau/R^2>0\). This places the entire chosen band at any prescribed scale ratio to a fixed microscopic spacing.
