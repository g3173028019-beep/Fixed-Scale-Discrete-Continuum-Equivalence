# A scalar inverse with an unknown spectral clock

The inverse in [I1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) used the known logarithm of a heat step. Here even the function converting geometric frequencies into transition eigenvalues is unknown. Recovering the order of the frequencies suffices. The principal argument is a quantile comparison, which works even on reached subspaces with invisible multiplicities.

## B1. Statement

On a closed connected smooth Riemannian manifold \(X\) of positive dimension use a smooth positive probability density \(\mu_X\) and write \(L_X\ge0\) for the weighted Laplacian defined by
\[
  \langle u,L_Xv\rangle=\int_X \langle \nabla u,\nabla v\rangle\,d\mu_X
\]
for real smooth functions. Let \(K_X=k_X(L_X)\) be a Markov step, where \(k_X(0)=1\) and \(k_X\) is strictly decreasing and positive on the distinct Laplace energies. No regularity, interpolation between energies, decay rate or convergence to zero is required of \(k_X\). Positivity preserving is a separate hypothesis on \(K_X\). Observe stationary conditionally independent bits with smooth plus probability \(p:X\to[0,1]\). Use the analogous notation \(Y,\mu_Y,L_Y,K_Y,k_Y,q\) for a second source, with no common calibration assumed.

Form the countable list \(\mathcal H_X\) from \(1,p\) by products, rational linear combinations and
\(\Gamma_X(f,h)=\langle\nabla f,\nabla h\rangle\). Assume its joint coordinate map is injective on a Borel set of full \(\mu_X\)-measure. In particular \(p\) is nonconstant.

**Theorem B1.** The binary laws coincide if and only if there are a smooth surjection \(\pi:Y\to X\) and \(c>0\) with
\[
 \begin{split}
 q=p\circ\pi,\qquad &\pi_*\mu_Y=\mu_X,\\
 L_Y(f\circ\pi)&=c(L_X f)\circ\pi\qquad(f\in C^\infty(X)),\\
 k_Y(c\lambda)&=k_X(\lambda)\qquad(\lambda\in\operatorname{spec} L_X).
 \end{split}                                                     \tag{B1}
\]
The map and the factor are unique. The map is a Riemannian submersion from \((Y,cg_Y)\) to \((X,g_X)\). For two sensors satisfying the hypothesis the map is a diffeomorphism. Thus the law recovers the minimal dimension, the metric up to scale, the probability density, the sensor and the clock on the visible spectrum in the same units. Invisible energies need not be calibrated.

For normalized volume, [I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) supplies separating single sensors in sufficiently high finite bands. The unknown clock may be different in each comparison. The observation order needed for those bands is a separate issue.

## B2. Quantiles calibrate spectral order

Use the positive-gap Gram argument of I1. The law identifies a unitary \(U:W_X\to W_Y\) preserving the units, intertwining the steps and intertwining multiplication by \(p,q\) on the respective reached spaces. These are the closed spans of the unit and all vectors
\[
 K^{a_1}M_p K^{a_2}M_p\cdots K^{a_j}M_p1,\qquad a_i\ge1
\]
with \(q\) on the second side. They reduce both operators. Indeed self-adjointness gives reduction for \(K\), and injectivity cancels a leading \(K\) in both the invariance and intertwining for \(M_p\). In particular \(q\) is nonconstant since \(U1=1,\ Up=q\).

The reached spaces reduce the Laplacians by their pure point spectral expansions and strict monotonicity. Write \(S_X,S_Y\) for the energies occurring there. Each space contains all powers of its nonconstant sensor, hence is infinite dimensional. The step eigenvalues give a strictly increasing bijection \(F:S_X\to S_Y\) with \(k_Y(F(\lambda))=k_X(\lambda)\). Each reached eigenspace at \(\lambda\) maps unitarily to the one at \(F(\lambda)\).

**Lemma B2.** For any two nonconstant sensors as above, with no separation hypothesis, equality of laws forces
\[
                        F(\lambda)/\lambda\longrightarrow c\in(0,\infty)
                        \quad(\lambda\to\infty,\ \lambda\in S_X).
                                                               \tag{B2}
\]

For a real smooth \(h\), the spectral probability of \(L/n^2\) in \(e^{inh}\) converges weakly to the distribution of \(\Gamma(h,h)\) under the underlying probability measure. To see this, conjugate \(L/n^2\) by multiplication by \(e^{inh}\). The resulting operator is
\[
 M_{\Gamma(h,h)}+ i n^{-1}(M_{Lh}-2\nabla h\cdot\nabla)+n^{-2}L .
\]
For each fixed power its action on the unit converges smoothly to the same power of \(\Gamma(h,h)\). The probability moments converge, the first moment gives tightness and the next higher moments give uniform integrability. The limiting compactly supported distribution is determined by its moments.

Apply this to \(p,q\). The two unscaled spectral probabilities in \(e^{inp}\) and \(e^{inq}\) correspond exactly under \(F\) by functional calculus for the sensor. Their limits after division by \(n^2\) have supports equal to the intervals \([0,\max|\nabla p|^2]\) and \([0,\max|\nabla q|^2]\). This uses connectedness, compactness and full support. Choose a probability rank \(u<1\) greater than both limiting masses at zero. The lower \(u\)-quantiles of the limits are positive numbers \(a,b\). A probability supported on a whole compact interval has continuous quantile at every interior probability rank, even in the presence of atoms, since immediately on either side of its quantile the distribution crosses that rank strictly. Thus the unscaled quantiles satisfy
\[
                   x_n/n^2\to a,\qquad F(x_n)/n^2\to b .
\]
Here \(x_n\) is an actual reached eigenvalue, and the second quantile is exactly \(F(x_n)\). To compare any large reached energy \(\lambda\), bracket it by \(x_{n_-},x_{n_+}\) for integers near \((1\mp\epsilon)\sqrt{\lambda/a}\). The asymptotics give the bracketing for every sufficiently large \(\lambda\), without requiring monotonicity in \(n\). Monotonicity of \(F\) now bounds the limiting ratios between \((1\mp\epsilon)^2 b/a\). This proves (B2) with \(c=b/a\).

The integer \(n\) changes only a test vector in the recovered Hilbert space. The measured step and the microscopic spacing stay fixed.

## B3. From asymptotic order to the exact clock

By (B2), \(U\) identifies the reached form domains and the smooth vectors, the latter by elliptic regularity applied to all spectral powers. For every \(\epsilon>0\) and reached form vector \(v\),
\[
 \left|\mathcal E_Y(Uv)-c\mathcal E_X(v)\right|
 \le \epsilon\mathcal E_X(v)+C_\epsilon\|v\|^2,\qquad
 \mathcal E_X(v)=\|L_X^{1/2}v\|^2 .
                                                               \tag{B3}
\]
Suppose real smooth multipliers \(h,h'\) reduce the reached spaces and correspond under \(U\). The multiplier \(\Gamma(h,h)\) also reduces its reached space. Indeed the corresponding orthogonal projection commutes with \(L\), preserves smooth vectors, and commutes on them with \([M_h,[L,M_h]]/2=M_{\Gamma(h,h)}\). Extend by density. Next apply (B3) to \(e^{inh}v\), divide by \(n^2\), let \(n\to\infty\), then \(\epsilon\to0\). The Dirichlet integral gives
\[
 \int_Y |Uv|^2\Gamma_Y(h',h')\,d\mu_Y
       =c\int_X |v|^2\Gamma_X(h,h)\,d\mu_X .
\]
Polarization and density therefore intertwine the two gradient multipliers, with the factor \(c\). Replace \(g_Y\) by \(cg_Y\) keeping the probability measure fixed, so \(L_Y,\Gamma_Y\) are divided by \(c\). In these units all listed multipliers in \(\mathcal H_X,\mathcal H_Y\) correspond exactly by induction. No separation was used through this step.

Their joint laws coincide by polynomial moments and compactness. Their coordinate maps \(H_X,H_Y\) thus give a measurable map \(\pi=H_X^{-1}H_Y\) almost everywhere, with inverse taken on the specified full-measure set. One may first exhaust that set up to a null set by countably many compact pieces on which the inverse is continuous. Consequently \(W_X=L^2(X)\) and \(U\) is pullback by \(\pi\), first on polynomials in the coordinates, then by density on all of \(L^2(X)\).

For any smooth embedding of \(X\) in Euclidean space the image coordinate functions pulled back by \(U\) are smooth. Their joint values lie in the embedded manifold everywhere, by closedness and full support. They define a smooth version of \(\pi\), onto by compactness and measure preservation. Every smooth multiplier on \(X\) now corresponds to its pullback on the reached space. Repeating the gradient argument gives the submersion assertion pointwise. In the original units the Dirichlet forms agree exactly with factor \(c\) on all smooth pullbacks. Since their closed span reduces the Laplacian, testing against all such pullbacks gives \(L_YUf=cUL_X f\). Thus \(F(\lambda)=c\lambda\) at **every** source energy. The coordinate formula fixes \(\pi\) almost everywhere and hence everywhere. If the second sensor satisfies the same essential separation hypothesis, the identical argument in reverse gives a smooth inverse.

Conversely (B1) intertwines steps on pullbacks by the spectral expansion, and multiplication and stationary integration by assumption. This gives all laws. A global rescaling of the metric and inverse adjustment of the energy argument of the clock indeed leaves the experiment unchanged.

## B4. One resolved patch and an arbitrarily large blind region

Say \(p\) resolves an open patch if some nonempty open \(O\subset X\) satisfies
\[
        H_X^{-1}(H_X(x))=\{x\}\quad(x\in O).
\]
The condition concerns collisions with **all** of \(X\). No injectivity is assumed elsewhere.

**Theorem B4.** Suppose \(p\) resolves an open patch and the laws coincide.

1. For arbitrary smooth competitors, \(W_X=L^2(X)\), all reached frequencies obey \(F(\lambda)=c\lambda\), and the dimension of \(Y\) is at least that of \(X\). There is a measure-preserving Riemannian submersion over the patch in the rescaled units.
2. If \(W_Y=L^2(Y)\), in particular if \(q\) resolves any open patch of its own, the whole weighted manifolds and sensors are isometric in those units.
3. If both metrics and probability densities are real analytic in real analytic structures, the full equivalence (B1) holds against **every** competitor in this class. The two sensors may still be merely smooth. In particular \(p\) may be constant outside an arbitrarily small ball.

**Local recovery.** Work in the rescaled units of B3 where \(c=1\). The images under \(H_X,H_Y\) agree by full support. The set \(H_X(O)\) is relatively open in this image since its complement is \(H_X(X\setminus O)\). Its inverse into \(O\) is continuous by compactness and the singleton fibers. Thus on \(O'=H_Y^{-1}(H_X(O))\) there is a continuous surjection \(\pi_0=H_X^{-1}H_Y:O'\to O\) preserving the restricted measures.

All \(L^2\) functions supported in \(O\) belong to \(W_X\) since they are measurable in the coordinates. If \(W_X^\perp\ne0\), it contains a nonzero Laplace eigenfunction vanishing there, contrary to unique continuation. Here and below one can use [Laurent–Léautaud, Theorem 3.24](https://arxiv.org/pdf/2307.02155#page=38) for the wave equation, applied to a standing wave for this first assertion. Multiplication by the square root of the smooth density relative to volume reduces the weighted Laplacian to the ordinary Laplacian plus a smooth potential.

The unitary intertwines multiplication by indicators of common coordinate sets, by bounded measurable functional calculus. It follows that \((Uf)|_{O'}=f\circ\pi_0\) for every \(f\in L^2(X)\). Smooth vectors correspond, so \(\pi_0\) is smooth and this equality holds pointwise for smooth \(f\). Every smooth \(h\) supported compactly in \(O\) is a coordinate-measurable multiplier, and its corresponding multiplier on \(Y\) is the smooth function \(Uh\). Using B3 for such multipliers proves the Riemannian submersion assertion throughout \(O'\).

For an eigenfunction \(e\) of energy \(\lambda\) and any smooth \(h\) compactly supported in \(O\), the form pairing of \(Ue,Uh\) equals that of \(e,h\) by this local submersion and measure identity. Consequently
\[
           (F(\lambda)-\lambda)\langle e,h\rangle=0 .
\]
Unique continuation supplies \(h\) making the second factor nonzero. Thus the full reached Laplacians intertwine exactly. This proves part 1.

**Global recovery when both spaces are reached.** On the patches the pullback is now onto \(L^2(O')\). The submersion \(\pi_0\) must be one-to-one. Otherwise two disjoint open neighborhoods over the same small base ball would each push their smooth positive measures to measures dominating a positive smooth density there by submersion charts. The indicator distinguishing these neighborhoods could not be a pullback. Hence the patches are diffeomorphic and isometric.

For an open \(B\subset O\) and \(r>0\), the closed linear span of
\[
    \frac{\sin(t\sqrt L)}{\sqrt L}\,f,\qquad |t|<r,\quad f\in L^2(B)
\]
is \(L^2(\{x:d(x,B)<r\})\), using the value \(t\) at zero. Finite propagation gives inclusion. For the reverse inclusion an orthogonal vector \(v\) has wave with initial position zero and velocity \(v\) vanishing on \((-r,r)\times B\). The cited theorem makes its initial velocity vanish on the indicated neighborhood. Intertwining these wave operators thus transports the **orthogonal projections** onto all such neighborhood spaces. Taking nested shrinking balls about any \(z\in O\) with closure in the patch transports multiplication by \(d_X(\,\cdot\,,z)\) to multiplication by \(d_Y(\,\cdot\,,\pi_0^{-1}z)\), by first using distances to the balls and then uniform convergence.

Distances to a countable dense set in the open patch distinguish all points. Indeed equal distance functions there have equal derivatives at a common regular point outside the two cut loci and the two target points. Equal lengths and initial directions give the same endpoint. These distance coordinates now give a global measure-preserving homeomorphism by compactness, equality of joint laws and full support, with \(U\) its pullback. Smoothness and the metric assertion follow as in B3. This proves part 2.

**Global recovery with analytic geometry.** For eigenfunctions \(e,f\) of \(L_X\) the product \(ef\) is analytic by analytic elliptic regularity. Its image \(U(ef)\) is analytic as well. Here is the argument for this last step. The analytic Cauchy problem \(\partial_s^2w=L_X w\) with \(w(0)=ef,\ w_s(0)=0\) has a solution on a uniform strip about zero by Cauchy–Kowalevski, uniqueness on overlaps and compactness. The function \(Uw(s)\) solves the analogous elliptic equation on the second strip by the exact spectral intertwining. It is smooth by continuity on every Laplacian graph norm and smooth dependence on \(s\), hence real analytic by analytic elliptic regularity. At \(s=0\) this proves the claim.

The identity \(U(ef)=(Ue)(Uf)\) holds on \(O'\). Both sides are analytic, so it holds everywhere by connectedness. Finite spectral sums approximate smooth functions smoothly, also after applying \(U\). Thus \(U\) respects all smooth products. For each \(y\), the unital real character \(f\mapsto(Uf)(y)\) is evaluation at a unique point of \(X\). Indeed its kernel has a common zero by compactness, since otherwise a finite sum of squares in the kernel would be invertible. Taking smooth embedding coordinates gives a smooth map \(\pi\), and the conclusion follows as in B3. This proves part 3.

**Sensors confined to a ball.** Choose a coordinate ball \(B\), a smooth bump \(\chi\) supported in its closure and strictly positive throughout \(B\), and \(p=\beta+\chi P\) with \(P\) a polynomial in the chart of sufficiently high degree. One can restrict to small coefficients with \(P>0\) throughout the ball and \(0<p<1\). At every pair of distinct points in \(B\) the perturbations \(\chi\,\delta P\) realize arbitrary two-point jets through order \(k=2\dim X\). For example multiply by the \((k+1)\)-st power of an affine function zero at the other point and nonzero at the chosen point, then match the desired jet by a degree-\(k\) Taylor polynomial after division. The pair argument of [I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) now gives almost sure injectivity on \(B\) for Lebesgue-almost every such coefficient vector. The strict inequality \(p>\beta\) there rules out every collision with the exterior. All the exterior points have identical coordinates. This exhibits the difference between the patch and essential separation assumptions whenever the exterior has interior.

## B5. Sparse observations without any decay assumption

For \(j\ge2\), retain only the probabilities \(s_j(m)\) of pluses at successive gaps \(m,m^2,\ldots,m^{j-1}\), on any unbounded set of positive integers, as in [J1–J3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md).

**Lemma B5.** These data force all positive-gap probabilities through order \(j\) for sources with nonzero mean in B1, even for noncompact steps.

Use energies \(E=-\log k(\lambda)\). The union of the two energy lists is well ordered, since each list is increasing and indexed by nonnegative integers. Set a missing spectral projection to zero. For a tuple \(E\) the spectral coefficient is the matrix element between units of
\[
               M_p\Pi_{E_1}M_p\cdots \Pi_{E_{j-1}}M_p
\]
and analogously for \(q\). If there is any difference take its first tuple \(E^*\) in lexicographic order starting from the **last** coordinate. A difference at highest index \(i\) with \(E_i>E_i^*\) contributes in aggregate at most
\[
          2\exp\left(-\sum_{\ell>i}m^\ell E_\ell^*
                            -m^i(E_i^*+\delta_i)\right)
\]
where \(\delta_i>0\) is the gap to the next union energy, omitting empty tails. Indeed keep the higher projections fixed, put the whole upper spectral tail of the step at index \(i\), and leave the lower steps intact. All multipliers and omitted factors are contractions. This argument needs no absolute summability. For rigor first truncate both energy lists to finite initial segments containing the distinguished tuple where present. The earlier tuples cancel coefficientwise and the same norm bound holds for the truncated factors. Pass to the strong limit at each fixed \(m\). The finite sum over \(i\) is exponentially smaller than the distinguished exponential, so the difference eventually has fixed strict sign. If every coefficient agrees, the same truncation gives equality for every gap pattern. The step powers converge to the unit projection, so letting gaps tend to infinity recovers the common mean and all shorter probabilities as in J3.

**Corollary B6.** On a fixed analytic weighted manifold and in any sufficiently small chart ball \(B\), take \(p=\beta+\chi v\) with \(\chi\) as above and \(v\) varying in a nonempty open subset of the smooth functions positive on \(\overline B\), with \(0<p<1\). For a residual set of \(v\), simultaneously for every admissible clock,

* \(s_5\) suffices for global isometry in rescaled units among experiments with full depth-two spans, even with a merely smooth competitor geometry.
* \(s_6\) suffices for (B1) against every analytic weighted competitor with arbitrary smooth sensor.

Indeed the patch argument persists for residual smooth \(v\) by the same jet perturbations on a countable compact exhaustion of the distinct pairs inside \(B\). For the span we give the needed localization detail in [J2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md). That proof uses, for a unit positive-energy eigenfunction \(h\), finitely many disjoint spectral blocks \(P_i\) for which
\[
              A_a=\sum_i a_i(P_iM_h+M_hP_i)
\]
has arbitrarily prescribed large rank uniformly over unit vectors \(a\). Its spectral-block argument applies to the weighted Laplacian, since the same commutator has principal term \(-2\nabla h\cdot\nabla\) and the operator has the same polynomial counting bound. The range of \(A_a\) consists of analytic functions. Thus \(M_\chi A_a M_\chi\) has exactly the same rank. Multiplication by \(\chi\) is injective on this finite-dimensional range, and taking adjoints gives the equality of ranks on the other side as well. The derivative in \(v\) of the vector \(M_\chi A_a p\) therefore has the same large rank. The parameter avoidance argument of J2 excludes its vanishing simultaneously over \(h,a\). Consequently the gradients in \(v\) of the scalar equations \(\langle h,p(P_i p)\rangle=0\) are independent there. A second application excludes simultaneous solutions, using more blocks than the dimension of the unit eigenfunction sphere. Intersect over the countably many eigenspaces and their local block choices. This proves the full depth-two span, since each finite energy block is an isolated spectral set of every admissible step and its projection is approximable by polynomials in the step without constant term. The countable conditions use the Laplace blocks alone.

Lemma B5 and the Gram argument of J now give the entire law at orders five and six in their respective classes. Apply B4. The bound is on the number of readings per probability, with an unbounded sequence of gap choices. It makes no fixed-order assertion for arbitrary finite-band sensors.

## B7. Relation to a fractal graph

Every distribution-graph inverse recovering the binary law up to bit exchange can feed B1 and B4, with the same exchange ambiguity for the sensor. For example the open-arc proof of [GL](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/arc.md) applies when both likelihoods are strictly positive and the steps have smooth strictly positive kernels. The replacement for positivity of the square root is exactly the factorization in [U, §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse3.md). The step is compact under this kernel hypothesis, mixing by the simple eigenvalue one, and injective. Infinite reached dimension follows from powers of the nonconstant sensor. The one-tick covariance is strictly positive. These properties, together with uniform kernel bounds on the compact manifold, supply the same memory, switching and forgetting arguments. No claim about recovering a law from an open arc for arbitrary noncompact clocks is needed.
