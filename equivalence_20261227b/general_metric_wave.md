# Exponential growth from a complex pole without a scalar quotient

## 1. An analytic class in every dimension \(d\ge2\)

The [scalar singularity obstruction](general_metric_scalar.md) used \(|df|^2=a(f)\). Here the speed can vary along every regular level. The obstruction holds on the entire heat range, including vectors depending on all transverse coordinates. The proof uses continuation in one coordinate and an energy estimate at a degenerating wave equation. All comparison times and microscopic spacings stay fixed.

Use coordinates \((s,y_1,\ldots,y_{d-1})\) of period \(2\pi\) on \(\mathbb T^d\), with \(t=\cos s\). Choose a positive constant \(0<\delta<1\), put \(R=(1/\delta-1)^{1/2}\), and take
\[
 \begin{split}
 U(t,y)&=(1-\delta(1-t^2))^2 V(t,y),\\
 D(t,y)&=\exp\left(\int_0^t
                    \frac{w(1-U(w,y))}{1-w^2}\,dw\right),\\
 g&= U\,ds^2+\tfrac12D^2 U\,dy_1^2
                                  +\tfrac12\sum_{j=2}^{d-1}dy_j^2 .
 \end{split}                                                     \tag{MW1}
\]
Assume \(V\) real analytic and periodic in the angular variables, even in \(t\), with \(V(\pm1,y)=1\). Require a holomorphic extension near \(([-1,1]\cup\mathrm i[0,R])\times\mathbb T^{d-1}\) in the complexified variables, real and strictly positive on both displayed segments for real \(y\). The integral has removable singularities at \(\pm1\). It is taken on the indicated segments and extends on a sufficiently small simply connected neighborhood in \(t\). In particular \(D\) is real and positive on both segments. The torus metric is real analytic and positive definite.

**Theorem MW.** Let \(L=\Delta_g\ge0,\ K=e^{-\tau L}\) with any \(\tau>0\). On the full \(L^2\) space, the only vector \(u\) such that
\[
                      u,\quad t u,\quad t^2u\ \in\operatorname{ran} K
                                                                    \tag{MW2}
\]
is zero. The observable \(t\) is an eigenfunction of energy one. Any reversible atomic comparison with bounded representatives and positive masses matching all stationary positive-gap records of \(1,t\) has at least \((3/2)^k\) sites in every radius-\(k\) ball. Thus no finite microscopic Euclidean dimension permits positive separation and bounded jumps. This holds for any complete band containing \(t\).

For a strengthening to the full two-letter ranks in a subclass see [MWR](general_metric_wave_rank.md). For an example of MW take any fixed real-analytic nonconstant \(b(y)\) with \(\|b\|_\infty\le1\) and
\[
                    V=1+\delta^2(1-t^2)b(y).
                                                                    \tag{MW3}
\]
Both required positivity conditions hold. For all small positive \(\delta\), \(t\) is the simple first positive eigenfunction up to normalization. The complete band through \(5/2\) embeds the torus. In particular in dimension four this gives an infinite family of analytic nonhomogeneous examples with speed varying on the observed levels, a simple scalar first band, and an embedding band of differential rank four. There is no assumption of a generic metric in MW.

## 2. The real operator and its wave equation

The real volume density is proportional to \(D U\). For functions depending also on \(y\), using \(t\) as coordinate on a regular strip gives
\[
 L=-\frac{1-t^2}{U}\partial_t^2+t\partial_t
   -\frac1{D U}\left[
       \partial_{y_1}(2D^{-1}\partial_{y_1})
       +\sum_{j\ge2}\partial_{y_j}(2 D U\partial_{y_j})\right].
                                                                    \tag{MW4}
\]
Indeed the radial part is \(-(D U)^{-1}\partial_s(D\partial_s)\), and \((1-t^2)D_t=t(1-U)D\). Hence \(Lt=t\) while \(|dt|^2=(1-t^2)/U\).

For a normalized eigenfunction of energy \(\nu\), initially near \(s=\pi/2\), continue in \(t\) by \(t=\mathrm i r\). Denote the resulting function by \(Y(r,y)\), and in the next two sections evaluate all scalar coefficient functions at \((\mathrm i r,y)\). Set
\[
      w=(1+r^2)D,\quad C_1=2D^{-1},\qquad
      C_j=2D U\quad(j\ge2),\qquad
      a_0(r)=(1-\delta(1+r^2))^2.
\]
The equation becomes
\[
        wY_{rr}+r D U Y_r-\sum_j\partial_{y_j}(C_j\partial_{y_j}Y)
                                                 =\nu D U Y .    \tag{MW5}
\]
The coefficients are real analytic on a neighborhood of \(0\le r\le R\), \(w,C_1\) are bounded above and below by positive constants, and for \(j\ge2\) the \(C_j\) are \(a_0\) times uniformly positive analytic functions. Because \(a_0\) decreases on \([0,R]\), one has \(\partial_r C_j\le C C_j\) for every \(j\). This is an upper estimate and does not require a uniform lower bound on the transverse speeds at \(R\).

We will prove that the continuation along this segment exists through the endpoint and has bounds \(C e^{C\sqrt{1+\nu}}\) on a common complex neighborhood in \(r\), with values in \(L^2(dy)\) and also in each fixed finite angular Sobolev norm after reducing that neighborhood. Constants may depend on the metric and the differentiability order. The uniformity in \(\nu\) is the ingredient needed for a heat range.

## 3. Angular estimates up to the degenerate end

First, the original eigenfunctions have uniform local analytic bounds
\[
        \|\partial^\alpha \phi_\nu\|_\infty
              \le C e^{C\sqrt{1+\nu}} C_1'{}^{|\alpha|}|\alpha|!
                                                                    \tag{MW6}
\]
on a real strip about \(t=0\) in \((t,y)\) coordinates. One elementary derivation is to append a real coordinate \(z\) and use the harmonic function \(e^{\sqrt\nu z}\phi_\nu\) for the product metric \(g+dz^2\). On fixed compact charts its first derivative bounds are polynomial in \(1+\nu\) times \(e^{C\sqrt\nu}\) by ordinary elliptic regularity. For clarity the analytic estimate follows from [HA8–HA11](lead_analytic.md) with the following simplifications. The coefficients of the harmonic equation already satisfy \([a]_j+[b]_j\le C_a A^{j-1}j!/(j+1)^2\) for all sufficiently large \(A\) by analyticity on the compact charts. There is one function, with zero right side, so the term \([V_{l+1}]_k\) is absent. The first principal commutator term is absorbed by choosing the ball-radius factor \(\epsilon\) small. The remaining principal terms after division by \(M A^k(k+1)!/(k+2)^2\) cost at most \(C\epsilon C_a\) by the same factorial convolution. For a general analytic drift, the factorial ratio is \((k-s+1)/(k+1)\le1\) at derivative order \(s\), and the powers of \(A\) give an extra \(1/A\), so the entire drift sum costs \(C\epsilon C_a/A\). The direct lower derivative term costs \(C/(\epsilon A)\). Thus one may take \(A\) independent of \(\nu\) and \(M=C e^{C\sqrt{1+\nu}}\). Taylor expansion on smaller balls and a finite cover give (MW6). This proves the initial continuation and the derivative bounds for \(Y(0,\cdot)\) and \(Y_r(0,\cdot)\).

Write \(\omega=\sqrt{1+\nu}\). Work on any initial real \(r\)-interval on which this analytic continuation exists. For a smooth angular derivative \(v\) of the solution set
\[
   E(v)^2=\int \left[w(|v_r|^2+\omega^2|v|^2)
                           +\sum_j C_j|\partial_{y_j}v|^2\right]dy .
\]
If the left side of (MW5) less its right side, divided by \(w\), is \(F\) for \(v\), differentiating the energy and integrating by parts on the angular torus gives
\[
             \partial_r E(v)\le C\omega E(v)+C\|F\|_2 .
\]
Use real parts for complex solutions. The principal mixed terms cancel, the possible positive contribution of \(\partial_r C_j\) is controlled by \(C C_j\), and each term with a factor \(\omega^2 v\overline{v_r}\) costs \(C\omega E(v)^2\) before division. At zero energy one may use the upper right derivative, or first add a small positive constant to the squared energy.

Let \(E_m=\max_{|\alpha|=m}E(\partial_y^\alpha Y)\). Differentiate the equation after dividing by \(w\) and expanding the angular divergence. The upper right derivatives satisfy
\[
    E_m'\le C\omega E_m+
     \sum_{s=1}^m {m\choose s} C_2^{s+1}s!
               \left(E_{m-s+1}+\omega E_{m-s}\right).              \tag{MW7}
\]
Indeed for \(j\ge2\) every angular derivative of the coefficient of \(\partial_{y_j}^2\) retains the factor \(a_0\). One derivative on the input is controlled with weight \(\sqrt{a_0}\) by \(E_{m-s+1}\), and the remaining factor is bounded. For \(j=1\) the weight is bounded below. All other spatial terms use at most one derivative, and the term with \(\nu\) costs \(C\omega E_{m-s}\). Analytic coefficient bounds in the angular variables are uniform on the closed segment. The binomial coefficient counts the subsets of the \(m\) derivatives assigned to coefficients.

For fixed sufficiently large \(D_1,B_1\) a common majorant for (MW7) is
\[
      E_m(r)\le C e^{C\omega}\,D_1^m m!\,e^{B_1(m+\omega)r}.
\]
By (MW6) choose \(D_1>2C_2\) and enlarge the initial factor to cover all \(m\). On substituting this majorant the ratios contributed by the sums are bounded by
\[
      \sum_{s\ge1}C_2^{s+1}
              \big((m+1)D_1^{1-s}+\omega D_1^{-s}\big)
                                      \le C_3(m+\omega).
\]
Choose \(B_1>C+C_3\). Comparison of the finite systems through any maximum index proves the claim, since no \(E_{m+1}\) occurs on the right. Thus everywhere on the initial continuation interval, with constants independent of its length up to \(R\),
\[
        \|\partial_y^\alpha Y\|_2+\|\partial_y^\alpha Y_r\|_2
             \le C e^{C\omega} D_2^{|\alpha|}|\alpha|! .          \tag{MW8}
\]

## 4. Uniform continuation in \(r\)

To include arbitrary \(r\)-derivatives without a repeated loss of \(\nu\), set \(Z=e^{\sqrt\nu z}Y\) using a new variable \(z\). In the divided equation replace \(\nu Z\) by \(\partial_z^2 Z\). Write \(\partial_*^\alpha\) for derivatives in \((y,z)\), and take the \(L^2(dy)\) norms at \(z=0\). We claim
\[
    \|\partial_r^h\partial_*^\alpha Z\|_2
        \le C e^{C\omega} A^h D_3^{|\alpha|}(h+|\alpha|)!         \tag{MW9}
\]
for fixed \(A,D_3\) independent of \(\nu\). For \(h=0,1\) this follows from (MW8) using \(\nu^{j/2}\le j! e^{\sqrt\nu}\). Increase \(D_3\) to exceed twice the analytic coefficient growth constant \(C_4\) in the divided equation.

For the step to \(h+2\), differentiate the equation solved for \(Z_{rr}\) a further \(h\) times in \(r\) and \(m=|\alpha|\) times in the other variables. The right sides involve second or first spatial derivatives and \(Z_r\), with no second \(r\)-derivative before differentiation. If \(j\) derivatives hit a coefficient, the factorial ratio is at most
\[
              {h+m\choose j}j!
                        \frac{(h+m-j+2)!}{(h+m+2)!}\le1 .
\]
For fixed \(j\) the binomial already counts the sum of choices of radial and spatial derivatives. For \(A\ge D_3\) the power ratio including the analytic coefficient growth is at most \(C(C_4/D_3)^j\) times \(D_3^2/A^2\) for a second spatial derivative, \(D_3/A^2\) for a first spatial derivative, or \(1/A\) for a first \(r\)-derivative. Sum the geometric series and choose \(A\) sufficiently large. This proves (MW9) for every spatial order by induction in radial order.

The Taylor series in \(r\) now have a common positive radius as \(L^2(dy)\)-valued functions, independent of the real center anywhere on the initial interval. The same holds with any fixed number of spatial derivatives after shrinking that radius, using \((h+m)!\le2^{h+m}h!m!\). Taylor's remainder gives equality on the real part of the previous interval near the center. The extended series solve (MW5) by the identity theorem, after restricting to a common complex neighborhood of its coefficients. Thus there can be no first endpoint of analytic continuation before or at \(R\): taking a center just to its left would extend past it by the same positive radius. This proves the continuation and estimates promised in Section 2. In particular it does not presume a uniform positive lower bound on the degenerating angular coefficients.

## 5. Orders at the double pole

For any \(u\in\operatorname{ran}K\), the preceding continuation applies termwise to its spectral expansion and to all \(L^j u\), \(j\ge0\), by Cauchy–Schwarz, polynomial eigenvalue counting, and \(e^{-\tau\nu}e^{C\sqrt{1+\nu}}\nu^j\) decay. The resulting \(L^2(dy)\)-valued germs near \(r=R\) are analytic. The same convergence with two angular derivatives is available. An identically zero germ would force vanishing on the initial strip, so the original heat vector would be zero by heat-time analyticity and unique continuation as in [MS](general_metric_scalar.md).

Write \(\mathcal Y_j\) for the germ of \(L^j u\). The exact identity from (MW5) is
\[
    D U\,\mathcal Y_{j+1}
        = w\,\partial_r^2\mathcal Y_j+r D U\,\partial_r\mathcal Y_j
                   -\sum_i\partial_{y_i}(C_i\partial_{y_i}\mathcal Y_j).
\]
At \(r=R\), \(D U\) has a double zero with nowhere vanishing leading coefficient and \(w\) is strictly positive. If \(\mathcal Y_j\) has finite order \(n\ge2\) in \(r-R\), the first term on the right has exact order \(n-2\). The angular terms have order at least \(n\), since the earlier zero coefficients vanish as functions of all angular variables. The drift has order at least \(n+1\). Consequently the next germ has order \(n-4\), and a negative order is impossible. Iterating shows that every nonzero heat vector has order congruent to 0 or 1 modulo four on this branch.

If (MW2) held for \(u\ne0\), then \((t-\mathrm i R)^2u\) also lies in the complex heat range. Its continued order is larger by two, violating the two permitted classes. This proves (MW2). The scalar dimension count of [HA](lead_analytic.md), or the direct two-condition proof in Section 6 of MS, now proves the ball estimate. It applies to the scalar reached subspace because the common domain already vanishes in the full smooth space.

## 6. First simplicity and differential rank

For (MW3) the background at \(\delta=0\) is the flat product of the first circle of energy one and transverse circles of first energy two. The first positive level has basis \(\sqrt2\cos s,\sqrt2\sin s\). At every real parameter the metric is invariant under \(s\mapsto-s\). The cosine remains an eigenfunction at 1. For the sine branch let \(u(t)=\dot U=-2(1-t^2)\), \(v(t)=\dot D\) at zero. Its first energy derivative by the Rayleigh form is
\[
      2\int\big(v(\cos s)\cos(2s)-u(\cos s)\sin^2s\big)
                                          \,\frac{ds}{2\pi}
                  = -2\int u(\cos s)\,\frac{ds}{2\pi}=2 .
\]
Indeed \(\partial_s v(\cos s)=\cos s\,u(\cos s)/\sin s\) with a removable endpoint expression, and integration by parts against \(\cos(2s)\) gives the equality. The \(b(y)\) term first occurs at order \(\delta^2\). The sine eigenvalue therefore moves strictly above one for small positive \(\delta\), with all other positive modes still separated by the original gap. At cutoff \(5/2\), the round product's individual sine-cosine pairs from all coordinates form the nonconstant part of the band and give an embedding. Isolated spectral projection of this finite list remains \(C^1\)-close under the metric changes by elliptic regularity. The embedding persists by compactness and the local immersion charts. The speed varies with \(y\) on the regular levels for nonconstant \(b\), and the first simple nonconstant eigenfunction rules out a transitive isometry group because its absolute value would be invariant. This proves MW. \(\square\)
