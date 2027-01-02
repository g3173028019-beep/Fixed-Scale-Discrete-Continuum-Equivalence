# Critical decoding beyond the cosine, and exact block collapse

At equality of the sign entropy \(h\) and the mean logarithmic scalar contraction \(\chi\), two opposite outcomes occur even in weak binary experiments with strictly positive reversible kernels and positive spectra.

* On round spheres of **every fixed dimension**, with a sufficiently weak binary height sensor and the heat tick chosen at equality, one scalar cell of mesh \(e^{-\chi N}\) recovers the first \(aN\) signs with limiting optimal probability \(2\arccos\sqrt a/\pi\), \(0<a<1\). The same holds for a quantitative family of Jacobi filters, including open families with finitely many states.
* For a two-state filter at a sequence of arbitrarily weak positive strengths on the equality curve, even the exact scalar leaves a positive conditional entropy rate. Optimal success for a growing prefix decays exponentially. On both sides the log mass-to-width sum has strictly positive asymptotic variance.

The obstruction comes from exact equalities between products of the two update matrices. The positive theorem uses quantitative separation of the plane of the measurement rows, including at near contacts of the two first-sign cylinders. Positivity and a central limit theorem for cylinder weights by themselves cannot distinguish these cases.

**UJ in §§2–6** gives the sufficient class, with sphere and finite-state realizations in §7. **UA in §9** permits a sensor combining the first and third harmonic on any fixed round sphere. **UI in §10** recovers the sphere dimension, heat multiplier and both sensor coefficients from one typical radial mass profile of two distinct readings. Section 8 shows that filters of finite rank can match both leading invariants while their full stationary tables rule out any closed connected smooth ordinary heat realization. A classification by rank remains open, including three-dimensional sectors.

## 1. An exact collapse along the critical curve

Let the two hidden states be \(\pm1\) with uniform law and transition \(K(x,y)=(1+rxy)/2\), \(0<r<1\), and emit sign \(s\) with probability \((1+s\epsilon x)/2\), \(0<\epsilon<1\). In the orthonormal basis \(1,x\) take the symmetric letters
\[
      M_s=\begin{pmatrix}1&s\epsilon\sqrt r\\
                          s\epsilon\sqrt r&r\end{pmatrix},
 \qquad
      L_s(u)=\frac{s\epsilon\sqrt r+r u}{1+s\epsilon\sqrt r\,u}.
\]
Products use newest sign first. The sign word law satisfies \(\nu[w]=2^{-|w|}(M_w)_{00}\). The infinite normalized column is \((1,u_z)\), where \(u_{sz}=L_s(u_z)\); the actual forecast is \((1+\epsilon\sqrt r\,u_z)/2\). These statements follow by multiplying the two diagonal likelihood kernels in the state basis with the Markov steps, or by conjugating by the positive square root of the step. Near \(r=1/2,\epsilon=0\) the two scalar maps are increasing contractions on a common interval of radius \(C\epsilon\). Their extreme points are the two constant histories. Every scalar cylinder width satisfies
\[
       W_w\asymp\frac{[r(1-\epsilon^2)]^{|w|}}{(M_w)_{00}^2}.
\]
Indeed this is the derivative at zero of \(L_w\), and the two denominators in the endpoint chord differ from \((M_w)_{00}\) by relative \(O(\epsilon^2)\). A fixed normalized initial history changes widths by bounded factors.

With \(h\) the actual sign entropy, this gives
\[
        \chi=-\log[r(1-\epsilon^2)]+2(\log2-h),\qquad
        h=\log2-\frac{r^2}{2(1-r^2)}\epsilon^4+O(\epsilon^6).
                                                                    \tag{U1}
\]
For the second formula expand \(u_z=\epsilon\sqrt r\sum_{j\ge0}r^j z_j+O(\epsilon^3)\) uniformly and use the binary entropy at the actual conditional probability. Distinct signs have correlation \(\epsilon^2 r^{|i-j|}\) by the hidden chain. The expansions hold analytically by the uniformly contracting rational maps and the normalized Hölder sign potential, with parity under simultaneous sign reversal. At zero the derivative of \(h-\chi\) in \(r\) is \(1/r\). There is a unique local analytic equality curve \(r=r_M(\epsilon)\). From (U1),
\[
       r_M(1-\epsilon^2)=\tfrac12\exp(\epsilon^4/2+O(\epsilon^6)),
       \qquad r_M=\tfrac12+\tfrac12\epsilon^2+\tfrac34\epsilon^4
                                                     +O(\epsilon^6).
                                                                    \tag{U2}
\]
The centered log mass-to-width sum has asymptotic variance \(3\epsilon^4+O(\epsilon^6)>0\). Indeed its fluctuating part is three times the log of the leading normalizer, whose order-\(\epsilon^2\) term is \(\sum_{j\ge1}r^j z_0z_j\). At the fair law the lagged products over different starting indices and lags are orthogonal. Thus the variance coefficient is \(9\sum_{j\ge1}4^{-j}=3\), with the error controlled by analytic dependence of the pressure Hessian.

### An anti-palindrome with a diagonal matrix

Let \(u_*=u_{+^\infty}>0\) and \(z=L_+(-u_*)\). The fixed point obeys
\[
          \epsilon\sqrt r\,u_*^2+(1-r)u_*=\epsilon\sqrt r .
\]
Consequently \(z=0\) exactly at \(r_0=(1+\epsilon^2)/2\), by substituting \(u_*=\epsilon/\sqrt r\). The ratio \(z/\epsilon\) at zero strength is the analytic continuation \(\sqrt r(1-2r)/(1-r)\), with derivative \(-2\sqrt2\) at \(r=1/2\). Hence at the equality curve
\[
                            z/\epsilon=
                   -\tfrac32\sqrt2\,\epsilon^4+O(\epsilon^6).   \tag{U3}
\]
In particular the two child intervals overlap strictly. Their union covers the hull, so the scalar support is a full interval.

Take
\[
           w_n=+\, -^n\, +^n\, -,\qquad \bar w_n=-w_n,
                 \qquad l_n=2n+2 .
\]
Here \(\bar w\) denotes reversal and \(-w\) global sign change. For every sufficiently large \(n\) there is a strength on the equality curve satisfying
\[
          \epsilon_n\sim (2/3)^{1/4}2^{-n/4},
                           \qquad M_{w_n}=M_{\bar w_n}.          \tag{U4}
\]
Indeed put \(\epsilon=c2^{-n/4}\) with \(c\) in a fixed compact positive interval. The input \(L_+^n L_-(0)\) to the \(n\) minuses differs from \(u_*\) by \(O(\epsilon\,0.51^n)\). Every derivative on the working interval is \((1/2)(1+O(\epsilon^2))\), and \(n\epsilon^2\to0\). Comparing to the starting value \(-u_*\), fixed by the minus map, gives
\[
  L_{w_n}(0)-z=
      2^{-n-1}\big(2u_*+O(\epsilon\,0.51^n)\big)(1+o(1))
                      =\sqrt2\epsilon\,2^{-n}(1+o(1)).
\]
By (U3) the normalized value \(L_{w_n}(0)/(\sqrt2\epsilon 2^{-n})\) tends uniformly to \(1-\tfrac32 c^4\). A zero follows by continuity and the stated asymptotic by uniqueness of the positive limiting zero. At this strength \((M_{w_n})_{10}=0\). The symmetric letters and sign conjugacy give \(M_{w_n}^{\mathsf T}=D M_{w_n} D\) with \(D=\operatorname{diag}(1,-1)\). The other off-diagonal entry also vanishes. This is the exact matrix identity (U4), not just a collision at one input.

### How much information is lost

Fix a strength from (U4) and abbreviate \(w=w_n,\ l=l_n\). Divide the input into consecutive disjoint \(l\)-blocks starting at zero. In a skeleton record replace occurrences of either \(w\) or \(\bar w\) by one common symbol, retaining every other block. All choices on the marked blocks are conditionally independent fair bits given the entire skeleton. On each finite skeleton this follows by replacing letters in the matrix formula without changing any word probability, also when the marked blocks are surrounded by arbitrary other blocks. Passage to the infinite skeleton follows by conditional expectation. The exact scalar is already determined by the skeleton since all block products are. So is the full predictive state, and any collection of its prescribed chart readings.

Let \(p=\nu[w]+\nu[\bar w]\) and \(\delta=((1-\epsilon)/2)^l\). For every prefix length \(m\), with \(Y\) the exact scalar,
\[
 \begin{split}
       H(Z_m\mid Y)&\ge\lfloor m/l\rfloor p\log2,\\
       \Pr\{\text{optimal exact prefix guess from }Y\}
                    &\le(1-\delta)^{\lfloor m/l\rfloor}.         \tag{U5}
 \end{split}
\]
For the first assertion condition further on the entire skeleton. For the second, even with that information the success is at most \(2^{-J}\) if \(J\) blocks are marked among the first \(\lfloor m/l\rfloor\). Given earlier blocks, the next mark has probability at least \(2\delta\) by the emission floor. Iterate the conditional expectation bound.

There is even a dimension drop. Along almost every input, the number of marked blocks divided by their total number tends to \(p\) by mixing, and the log cylinder mass and log width per sign tend to \(-h=-\chi\). At every completed block depth the projected cylinder has at least \(2^J\) times its symbolic mass in the same hull. Centering a ball at the sampled value with radius that hull width, and interpolating between consecutive block stops by bounded ratios, yields upper local dimension at most
\[
                             1-\frac{p\log2}{l\chi}<1 .          \tag{U6}
\]
Thus strict spectral positivity, interval support, positive variance and the nominal equality of entropy and scalar width do not suffice for either exact inversion or the critical decoding law.

## 2. A Jacobi class with critical decoding

Let \(K\) be a reversible stationary Markov step, \(f\) a real bounded mark of mean zero and variance one, and \(J\) multiplication by \(f\). Assume the invariant sector generated from the constant has a real orthonormal basis \(e_0=1,e_1=f,\ldots\), finite or infinite with at least four elements, in which
\[
 K e_j=\lambda_j e_j,\qquad
 J e_j=a_j e_{j-1}+a_{j+1}e_{j+1},\qquad a_1=1.                \tag{U7}
\]
Absent terms are zero. Take the existing links positive, \(0\le\lambda_j\le1\), \(\lambda_0=1\). No assumption on invisible sectors is used. Write
\[
       r=\lambda_1,\quad s=\lambda_2,\quad t=\lambda_3,\quad
                      \sigma=s/r,\quad \zeta=t/s .
\]
Fix \(0<\delta<1/100\), \(M>1\), and impose
\[
 \begin{gathered}
  0.49\le r\le0.51,\qquad
  \delta\le\sigma,\zeta\le 1/2-\delta,\qquad
  \sup_{j\ge4}\lambda_j/t\le1/2-\delta,\\
        \|J\|\le M,\quad a_2,a_3\ge\delta,\qquad a_2^2\le3-\delta .
 \end{gathered}                                                  \tag{U8}
\]
Take the tail supremum as zero for four states. The sign emission probabilities are \((1\pm\epsilon f)/2\). These are strictly positive at the small positive strengths considered. In this section \(s,t\) without a sign subscript denote eigenvalues.

Use the symmetric letters \(M_i=K^{1/2}(I+i\epsilon J)K^{1/2}\), \(i=\pm1\), the ordered products \(M_w\), and the leading minors and normalized columns
\[
 E_j=e_0\wedge\cdots\wedge e_{j-1},\quad
 N_j(w)=\langle E_j,(\wedge^j M_w)E_j\rangle,\qquad
 V_j(w)=(\wedge^j M_w)E_j/N_j(w).
\]
Then \(\nu[w]=2^{-|w|}N_1(w)\) for the actual sign law. Put
\[
              A(w)=N_2(w)/N_1(w)^2,\qquad
              D(w)=N_1(w)N_3(w)/N_2(w)^2,\qquad C(w)=A(w)D(w).
\]
Write \(T_p(z)\) for the affine endpoint normalization of the scalar after inserting the reversed history \(p\) ahead of \(z\), including its continuous extension to infinite \(p\) described below. The actual next-plus forecast corresponds to the empty chart and its invertible affine change. Let \(h\) be the sign entropy, \(\chi\) the mean rate of \(-\log A\), \(\chi_2\) that of \(-\log C\), and \(v^2\) the asymptotic variance of \(\log(\nu[Z_n]/A(Z_n))\).

**Theorem UJ.** For \(\epsilon>0\) sufficiently small depending only on \(\delta,M\), at every instance of (U7)–(U8) with \(h=\chi\), one has \(v^2>0\). Uniformly over deterministic initial charts and translated grids of mesh \(e^{-\chi N}\), for \(0<a<1\),
\[
   \left(\frac{-\log P_N(a)}{\sqrt N},\,P_N(a)\right)
     \Longrightarrow
    \left(\max_{[0,1]}X-\max_{[a,1]}X,\
                       1_{\{\arg\max_{[0,1]}X>a\}}\right),       \tag{U9}
\]
where \(X=vB\) is Brownian motion and \(P_N(a)\) is the posterior probability assigned to the sampled \(\lfloor aN\rfloor\)-word. Convergence is joint with the rescaled log-ratio path and in first moments. Consequently the optimal prefix success tends to \(2\arccos\sqrt a/\pi\), and in every prescribed chart the exact scalar has an almost-sure inverse. In fact at integer dyadic precisions \(j\), writing \(I_j\) for the sampled cell and \(\tau_j\) for first width at most \(2^{-j}\),
\[
 \Pr\!\left\{\left|\log(2^j\mu_p(I_j))-
       \max_{0\le i\le\tau_j}\log\frac{\nu[Z_i]}{W_{Z_i}(p)}
                         \right|>u\right\}\le C(1+j)^2e^{-cu},
                   \qquad \mu_p=(T_p)_*\nu .                    \tag{U10}
\]
Here \(W_w(p)\) is the actual cylinder width. The rates in probability bounds may depend on the fixed experiment; the positive Fourier powers used before shrinking the window can depend on \(\delta,M\), independently of \(\epsilon\).

The following proof shows where each hypothesis enters. It reuses the general sign, Fourier and occupation arguments of the preceding notes by verifying their inputs, including the geometry at arbitrarily long common words. The logarithmic comparison (U10) alone would not imply the second component of (U9).

## 3. Geometry and pressure of the new letters

The normalized actions on the three leading exterior powers preserve balls of radius \(C\epsilon\) about \(E_j\) in the leading-coordinate-one slices. The derivative norms there are bounded by \(r+O(\epsilon),\sigma+O(\epsilon),\zeta+O(\epsilon)\), respectively. At zero strength these are the ratios of the next diagonal entries to the leading ones. All operator perturbations are \(O_{\delta,M}(\epsilon)\), the leading entries bounded below in terms of \(\delta\), proving both the inward and derivative estimates. The same argument for \(\wedge^2(\wedge^2 M_i)\) at \(E_2\wedge(e_0\wedge e_2)\) gives contraction \(\max(r,\zeta)+O(\epsilon)\). These facts apply to infinite-dimensional sectors with the operator norm used throughout.

The potentials
\[
        \varphi_j(z)=\log\langle E_j,(\wedge^j M_{z_0})
                                                     V_j(\sigma_{\rm sh}z)\rangle
\]
have geometric variations, where \(\sigma_{\rm sh}\) is the symbol shift. Their sums on a word agree with \(\log N_j(w)\) up to bounded errors by
\[
      N_j(uw)=N_j(u)N_j(w)\langle V_j(\bar u),V_j(w)\rangle .      \tag{U11}
\]
All minors are invariant under reversal. The potentials are analytic in strength in a common Hölder norm by the same contraction on a small complex neighborhood, using bilinear extension. They are even by conjugation with \(\operatorname{diag}((-1)^i)\). The normalized sign potential and the two geometric potentials are
\[
              \psi=\varphi_1-\log2,\qquad
              \phi=\varphi_2-2\varphi_1,\qquad
              \xi=\varphi_3-\varphi_2-\varphi_1 .
\]
In particular the sign law is the mixing full-shift Gibbs law of \(\psi\), and continuations after a word \(w\) have likelihood \(\langle V_1(\bar w),V_1(z)\rangle\) relative to \(\nu\). The normalization, likelihood identity and reversal follow directly from the hidden word formula and (U11).

The order-two variable part of \(\varphi_1\) is \(\sum_{j\ge1} r^j z_0z_j\), and that of \(\varphi_2\) is \(a_2^2\sum_{j\ge1}\sigma^j z_0z_j\). Indeed at first order only the first exterior transverse entry is forced in each case. The respective coefficients after division by the diagonal are \(\sqrt r\) and \(a_2\sqrt{\sigma}\), with subsequent ratios \(r\) and \(\sigma\). Multiplication back into the leading row supplies the same factors. The leading diagonal minors are \(1,r(1-\epsilon^2)\). Since the actual sign law is fair at zero, and varies analytically and evenly on Hölder tests, it follows that
\[
 \begin{split}
             h&=\log2+O(\epsilon^4),\\
             \chi&=-\log r+\epsilon^2+O(\epsilon^4),\qquad
             \chi_2=-\log s+O(\epsilon^2),\\
             v^2&=\epsilon^4\sum_{j\ge1}
                            (3r^j-a_2^2\sigma^j)^2+O(\epsilon^6).
 \end{split}                                                     \tag{U12}
\]
For the variance use the pressure Hessian at the fair law as in (U1). Thus at equality \(r=\tfrac12+\tfrac12\epsilon^2+O(\epsilon^4)\), and for sufficiently weak strength \(r>\sigma\) and \(3r-a_2^2\sigma\) is uniformly positive in terms of the stated margins. The variance is strictly positive. For families with the other coefficients fixed or analytic in \(r\) near \(1/2\) and with uniform local contraction, equality occurs on the local analytic branch by the implicit function theorem. This is an assertion of existence on such a family, separate from the theorem conditional on equality.

### Lines, planes and charts

Write
\[
 V_1(p)=e_0+u_p,\qquad
 V_2(p)=(e_0+A_p)\wedge(e_1+b_p),\qquad A_p,b_p\perp e_0,e_1.
\]
The vector \(A_p\) is distinct from the positive scalar \(A(w)\). Since the line lies inside the plane, \((u_p)_{\ge2}=A_p+(u_p)_1 b_p\). With \(Z_p=V_2(p)-E_2\), define
\[
     G_p(u)=\frac{\langle e_1+b_p,u\rangle}{1+\langle A_p,u\rangle},
 \qquad
     Q_p(u)=\frac{G_p(u)}{1+(u_p)_1G_p(u)} .
\]
The chart \(T_p\) is \(Q_p(u_z)\) normalized affinely to send the constant minus and plus addresses to zero and one. Indeed for finite histories the two rows of the scalar update are obtained by transposing \(M_{\bar p}\); removing the multiple of the constant row gives exactly this quotient up to a positive affine factor. Infinite histories follow by continuity. The signed forecast is \((1+\epsilon\sqrt r\,(u_z)_1)/2\).

The scaled first state at zero is \(\sqrt r\sum_{j\ge0}r^j z_j\). At \(r=1/2\) the normalized chart is the binary interval map. Uniform perturbation then gives the relative child widths \(1/2+O(\epsilon^2)\), with the minus child retaining zero and the plus child retaining one by endpoint normalization. These are the actual extrema: the restrictions are increasing affine copies with those ratios by row composition, and all nested intervals shrink to the chart value. In particular
\[
                 T_p(wz)=a_w(p)+W_w(p)T_{\bar w p}(z).
\]
At the empty chart the chord computation from the normalized derivative gives \(W_w\asymp A(w)\). More explicitly the first derivative row of the normalized column map at zero is \(A(w)(e_1+b_{\bar w})\) by bordered minors; the exact chord from the base value divides by \(1+\langle u_{\bar w},u\rangle\). The two endpoint inputs have first coordinates \(\pm\epsilon(\sqrt r/(1-r)+O(\epsilon^2))\) and transverse norms \(O(\epsilon^2)\), giving the comparability. Then use (U11) for restriction by a finite preceding word and pass to limits for every chart. Single-letter ratios of \(A,D,C\) on either end are \(r,\sigma,s\) up to \(O(\epsilon^2)\) by (U11). All cylinders and their mass ratios have bounded log distortion.

### Uniform secants

Use \(H(p,q)=|(u_p-u_q)_1|+|(b_p-b_q)_2|\). On a first discrepancy of histories, with termination treated as digit zero, the difference of their planes has a \(J_0=e_0\wedge e_2\) component of size comparable to \(\epsilon\), with all other components \(O(\epsilon^2)\). In fact
\[
 (b_p)_2=\epsilon a_2\sqrt{\sigma}\sum_{j\ge0}\sigma^j p_j
                                                       +O(\epsilon^2).
\]
The first digit dominates since \(\sigma\le1/2-\delta\). The normalized derivative in the leading plane direction has size \(\sigma+O(\epsilon)\); transverse components have relative norm at most \(\max(r,\zeta)+O(\epsilon)\). The cone of oriented secants \(J_0+O_{\delta,M}(\epsilon)\) after leading normalization is therefore preserved by integrating the derivative along each segment. For a split after \(k\) common signs this gives
\[
 \begin{split}
  c\epsilon(\sigma-O(\epsilon))^k
        &\le |(b_p-b_q)_2|
                     \le C\epsilon(\sigma+O(\epsilon))^k,\\
    \|\Delta b_{\ge3}\|+\|\Delta A\|
        &\le C\epsilon|\Delta b_2|,\qquad
                   \|\Delta u_{\ge2}\|\le C\epsilon H(p,q).
 \end{split}                                                     \tag{U13}
\]
The last term follows by line inclusion. As with (F7), \(H(ip,iq)\asymp H(p,q)\), since the new line difference in coordinate one is \(r\Delta u_1+O(\epsilon^2 H)\) and the plane difference has the lower bound per digit. The formulas hold also for one history empty. We use \(\Delta\) for subtraction in the indicated pair.

For later use the normalized column map has the expansion, for any continuation \(z\),
\[
  u_{wz}=u_w+A(w)\big((e_1+b_w)Q_{\bar w}(u_z)+O(C_\epsilon D(w))\big).
                                                                   \tag{U14}
\]
Here is the stronger remainder compared with merely using the largest contraction of the plane action. In \(\wedge^2 M_w/N_2(w)\) subtract the product of the leading column and row. The transverse remainder has norm bounded by
\(\|\wedge^2(\wedge^2 M_w)\|/N_2(w)^2\) by bordered minors. The leading entry of this last exterior product before division is \(N_1(w)N_3(w)\), by the bordered determinant identity. Its whole norm is at most a constant times this entry. Indeed the leading normalized row and column are bounded by the projective contraction argument, and the transverse remainder after their product is exactly the derivative at the base of the normalized action, bounded by contraction along the orbit. Compressing the plane matrix by \(v\mapsto e_0\wedge v\) and dividing the exact secant by \(1+\langle u_{\bar w},u_z\rangle\) proves (U14).

The same argument one exterior level higher gives, for \(D=D(w)\),
\[
       Z_{wp}=Z_w+D\left(
       h_w\,\frac{\langle h_{\bar w},Z_p\rangle}
                          {1+\langle Z_{\bar w},Z_p\rangle}
                     +E_w(Z_p)\right),
 \quad h_w=J_0+O(\epsilon),\qquad
                  \|E_w\|_{C^1}\le C_\epsilon\,0.52^{|w|}.      \tag{U15}
\]
Here \(h_w\) is the normalized leading column of the double exterior action compressed by \(Z\mapsto E_2\wedge Z\), exactly as in [B5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md). Use contraction at rate at most \(0.52\) in that action. The quotient in (U15) has absolute secant size comparable to \(\|Z_p-Z_q\|\) by (U13), since its derivative on the oriented secant cone is bounded away from zero. In particular \(|\Delta b_2|\asymp_\epsilon D(w)\) for a pair first differing just after \(w\).

### Where the fourth state enters

For opposite first signs write
\(\Phi(Z)=G(Z,u_x)-G(Z,u_y)\), using the corrected quotient above as a smooth function of the plane coordinates. We show that for all sufficiently long histories \(w\)
\[
               |\Phi(Z_w)|\le\epsilon^5
                \quad\Longrightarrow\quad
                   |d\Phi(Z_w)h_w|\ge c_\epsilon>0.              \tag{U16}
\]
The exponent 5 here is in symmetric state coordinates, before dividing the scalar by \(\epsilon\).

Write \(u_+=u_{+^\infty}\). The tridiagonal recursion gives \(\|(u_z)_{\ge j}\|=O(\epsilon^j)\) for \(1\le j\le5\), by successively bounding the transverse recurrence with its only lower-coordinate forcing through \(a_j\); absent coordinates are zero. At the constant plus state its first three coefficients are
\[
       \epsilon X+O(\epsilon^3),\quad
       \epsilon^2 Y+O(\epsilon^4),\quad
       \epsilon^3 Z_*+O(\epsilon^5),
 \quad X=\frac{\sqrt r}{1-r},\quad
 Y=\frac{a_2\sqrt{rs}X}{1-s},\quad
 Z_*=\frac{a_3\sqrt{st}Y}{1-t}.
\]
Parity sends \(u_{-^\infty,j}\) to \((-1)^j u_{+,j}\). In the switched state \(u_{+-^\infty}\), each odd coordinate \(j\) is precisely
\[
           \frac{(1-2\lambda_j+\epsilon\sqrt r\,u_{+,1})u_{+,j}}
                              {1-\epsilon\sqrt r\,u_{+,1}} .
\]
This follows by eliminating the neighboring even-coordinate terms through the fixed plus equation. At equality \(1-2r+\epsilon\sqrt r\,u_{+,1}=O(\epsilon^4)\) by (U12). Thus the difference of the two inner endpoint states has first coordinate \(O(\epsilon^5)\), second coordinate zero, third coordinate \(2(1-2t)Z_*\epsilon^3+O(\epsilon^5)\) and higher norm \(O(\epsilon^5)\).

For any opposite-sign pair, plus first, the state difference is that endpoint difference plus \(g\) with \(g_1\ge0\), \(\|g_{\ge2}\|\le C\epsilon g_1\). Indeed between an extreme constant address and any other input, remove the common signs until the first split. The initial first-coordinate separation is then at least \(c\epsilon\), the transverse bound \(C\epsilon^2\), and the oriented cone is preserved by the normalized one-letter derivatives since \(s/r<1\) with a fixed gap. Prepend the first sign and add the two displacements. The corrected quotient has leading derivative \(1+O(\epsilon^2)\), derivative \(O(\epsilon)\) in coordinate two and \(O(\epsilon^2)\) in the remaining directions by the tridiagonal expansion of \(b_w\). Applying it to the endpoint pair gives \(O(\epsilon^5)\); the two displacements contribute at least \(g_1/2\). Thus at the small gap in (U16), the actual difference \(H=u_x-u_y\) satisfies
\[
 H_1=O(\epsilon^5),\quad H_2=O(\epsilon^6),\quad
 H_3=2(1-2t)Z_*\epsilon^3+O(\epsilon^5),\quad
                      \|H_{\ge4}\|=O(\epsilon^5).
\]

Consider the two histories \(w+\) and \(w-\). Under a common new sign \(i\), the ratio \(R=\Delta b_3/\Delta b_2\) obeys
\[
                    R_{\rm new}=\zeta R+
                            i\epsilon a_3\sqrt{\zeta}+O(\epsilon^2).
\]
To verify this in the plane matrix, the \(03,02\) entry before leading normalization is \(i\epsilon a_3\sqrt{st}\), with diagonal entries \(t,s\). Every other transverse discrepancy is \(O(\epsilon|\Delta b_2|)\) by (U13), and enters the \(03\) row with coefficient \(O(\epsilon)\) off its diagonal. The leading-normalizer correction uses \(b_3=O(\epsilon^2)\) and row displacement \(O(\epsilon|\Delta b_2|)\). The new \(02\) difference has leading factor \(\sigma+O(\epsilon)\). These give the displayed formula. After many common symbols the last added sign dominates the earlier ones because \(\zeta<1/2\) with strict margin. Therefore
\[
                      |\Delta b_3|\ge c\epsilon|\Delta b_2| .
\]
In the difference of the two corrected quotients the leading linear functional is \(\langle\Delta b,u\rangle\). The remaining Lipschitz norm on the state ball is \(O(\epsilon^2|\Delta b_2|)\) since \(\|\Delta A\|\le C\epsilon|\Delta b_2|\). Pair with \(H\). The leading contribution is \(\Delta b_3 H_3\), of order \(\epsilon^4|\Delta b_2|\), and all errors are \(O(\epsilon^5|\Delta b_2|)\). By (U15) the secant displacement for \(w+,w-\) is a multiple of \(D(w)h_w\) plus \(O_\epsilon(D(w)0.52^{|w|})\), with \(|\Delta b_2|\asymp_\epsilon D(w)\). Taylor expansion proves (U16).

### A chart invariant at the endpoint landmarks

The four addresses \(-^\infty,--+^\infty,-+^\infty,+^\infty\) have normalized positions near \(0,1/4,1/2,1\). Their log cross-ratio
\[
             \mathcal R(p)=\log\frac{(x_L-x_0)(x_1-x_M)}
                                        {(x_M-x_0)(x_1-x_L)}
\]
separates all histories \(p\), with the letters on \(x\) denoting these four values in order. Use \(G_p\) instead of \(T_p\) by fractional invariance. In units \((u_1/\epsilon,u_2/\epsilon^2)\) the four pairs, up to \(O(\epsilon^2)\), are
\[
                 (-X,Y),\quad (-X/2,s(2s-1)Y),\quad
                            (0,(2s-1)Y),\quad (X,Y).
\]
This is the constant and switched calculation with one further minus update at the second point. On subtracting two charts, the change of each \(G\)-value is \(\Delta b_2 u_2+O(\epsilon^4|\Delta b_2|)\), using (U13) and the state-coordinate bounds in the quotient. Differentiating the log cross-ratio at the indicated positions consequently gives
\[
   \mathcal R(p)-\mathcal R(q)
         =\epsilon\Delta b_2
                  \left(\frac{4(1-s)(1-4s)}3\,\frac{Y}{X}
                                            +O(\epsilon^2)\right).
                                                                    \tag{U17}
\]
Indeed the numerator of the linear combination of the second coordinates is \(\tfrac83(s(2s-1)-1)Y-2((2s-1)-1)Y\). The coefficient is bounded away from zero since at equality \(s=r\sigma<1/4\) with a fixed margin for the chosen class. Together with (U13) this proves separation, including the reflected test with signs reversed.

## 4. Fourier and growth estimates that survive the change of sensor

We verify the inputs for [F1, F11](fourier.md), [AC](contact.md) and [B10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md). The adjustment to the logarithmic smoothing proof is important for spheres of larger dimension, where the plane contracts more slowly than in the cosine case.

**Crude ball and word estimates.** For every fixed small \(\eta>0\), after decreasing the strength window, the number of first-width-\(u\) words meeting an interval of length \(u\) is \(O_\eta(u^{-\eta})\), and each chart projection under \(\nu\) has interval bound \(C_\eta u^{1-\eta}\). Indeed all child ratios are near \(1/2\) and the relative overlap is at most \(C\epsilon^2\). Fix a large \(l\) and take this overlap below \(3^{-2l-3}\). Where a test meets both children of a word of width \(W>3^{2l+3}u\), both continuations must stay close to the corresponding inner endpoints, within \(u+3^{-2l-3}W\). For the next \(l\) digits they must follow that endpoint, since any departure leaves distance at least \(3^{-l-2}W\). Along each branch there are therefore at most \(O(1+|\log u|/l)\) splitting positions plus a constant depending on \(l\). The binary tree bound and the near-half word masses give the assertions, by choosing \(l\) first. This is enough for every use of B2 in the Fourier argument, including finite words at scales above their truncation error. For the latter note that \((u_z)_1\) is a fixed affine function of \(T_\varnothing(z)\).

### Smoothing both log widths

For \(Q(w)=A(w)\) or \(D(w)\), a random word with a free segment of \(C_*\log_2 R\) or more signs obeys
\[
              \sup_y\Pr\{|\log Q(w)-y|\le R^{-1}\}
                                    \le C_\epsilon/R,\quad R\ge2. \tag{U18}
\]
This holds conditionally on arbitrary preceding and following words, under the actual sign law. To check it use [B3–B4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md) with minor coefficients \((-2,1,0)\) or \((1,-2,1)\).

Here are the changed exponents for a single cut at frequency \(T\). Take \(b_0=1/2-\delta/2\), \(b_1=1/2+\kappa\) with \(\kappa\) arbitrarily small by weakening strength. All plane and third exterior forward contractions are at most \(b_0\), and the line contraction and ratios of \(A\) are at most \(b_1\). Choose \(1/3<\lambda<1/2\) and \(\kappa\) small with
\[
             2\lambda|\log_2 b_0|>1,\qquad
             3\lambda|\log_2 b_1|>1 .
\]
Freeze \(d=\lfloor\lambda\log_2 T\rfloor\) digits incident on the cut on each side, in independent free halves of length at least \(10\log_2 T\). In the logarithms of the inner products of \(V_2,V_3\) in (U11), subtract the two individual phases at reference values, adding the common constant back once. The mixed remainder is \(O(b_0^{2d})\) by bounded mixed derivatives. Keeping only one factor \(b_0^d\) here would fail for some of the stated parameters.

For the first vectors use (U14). Each secant differs from its first-coordinate change times the corresponding fixed direction by \(O_\epsilon((b_1 b_0)^d)\), since \(D\) also has ratios at most \(b_0\). Thus the logarithm of their inner product, up to individual phases, is \(c\,\Delta x\,\Delta y+O_\epsilon(b_1^{3d})\), with \(c\) the first minor coefficient plus \(O(\epsilon)\), bounded away from zero. Both remainders times \(T\) gain fixed positive powers. Now smooth the complex measures in the two first coordinates at scale \(T^{-1-\eta}\), paying \(O(T^{-\eta})\). Their squared density norms are bounded by \(C_\epsilon T^{(1+\eta)\eta}\) times their box masses by the preceding ball bound. The bilinear Plancherel estimate costs \(O(T^{-1/2})\) times the norms; summing the square roots of box masses costs at most \(2^d\) jointly. Take \(\eta\) with \(\lambda+2\eta<1/2\). This gives a power \(T^{-c_*}\) for the one-cut characteristic function as in B3, with \(c_*>0\) independent of the strength.

Use more than \(2/c_*\) blocks with long fixed buffers as in B4. The conditional law for all free halves is dominated by a constant times their independent product by Gibbs bounds. Replacing the other blocks by references gives a sum of single-block log changes with error \(O_\epsilon(R^{-3})\) by (U11) and contraction across buffers of length \(30\lceil\log_2 R\rceil\). Apply the domination only to the positive small-interval event. Under the independent product the summed characteristic function has an integrable upper bound through frequency \(R\). The squared-sinc interval majorant proves (U18).

### Oscillation in the common input and in the chart

For arbitrary \(b,d>0\) and histories \(p,q\) the uniform common-input bound is
\[
 \left|\int e^{i\omega(bT_p(x)-dT_q(x))}\,d\nu(x)\right|
      \le C_\epsilon\left(1+|\omega|
            (|b-d|+\min(b,d)\epsilon H(p,q))\right)^{-\gamma}
                                                                  \tag{U19}
\]
for a positive exponent depending only on \(\delta,M\). It allows input conditioning on any previous word. Here is the verification of [F §§1–4](fourier.md). The rational chart and line identities (F3)–(F5), the variation (F7) and the child separation (F10) follow from §3 and (U13). In the three-point derivative test (F9) the arrays \(((b_x)_2/\epsilon,(u_x)_1/\epsilon)\) at the two constant addresses are opposite to first order. At \(+-^\infty\) the first coordinate tends to \(a_2\sqrt{\sigma}(1-2\sigma)/(1-\sigma)\), bounded away from zero, and the second tends to zero. Thus the augmented determinant is uniformly separated from zero, while the only leading terms in the quotient derivative remain
\[
           1+(b_p)_2(b_x)_2-2(u_p)_1(u_x)_1+O(\epsilon^4).
\]
The difference of the remainders between histories is \(O(\epsilon^3 H(p,q))\) by the tail estimates in (U13). The same exclusion of a fixed subcylinder at every descendant yields the power bound (F8) for the small derivative. In F §4 use (U18) for \(A\), and (U14) in place of F12. The remainder \(D(w)\le b_0^{|w|}\) still leaves the required power at length \(\lfloor(1-\beta)\log_2\Omega\rfloor\) for small enough \(\beta>0\), where \(\Omega\) is the frequency times the denominator in the normalized phase. The middle third supplies (U18) at parameter \(\Omega^{2\beta}\). The remaining quotient law has the near-one interval bound, and the same frequency-square sum and Cauchy–Schwarz calculation prove (U19).

For the angular lemma (B7) the relevant base of logarithms changes from \(8\) to \(1/\sigma\). By (U13) the one-dimensional quotient of \(Z_p\) in (U15) under the sign law has interval exponent at least a fixed \(0<\alpha<1\), taking \(\alpha<\log(0.51)/\log(\delta/2)\), including bounded Gibbs changes of input. Use \(\theta_0=\alpha/10\). At angular frequency \(R\), fix
\[
             n=\left\lfloor(1-\beta)\log_{1/\sigma}R\right\rfloor
\]
with \(\beta>0\) small enough that the middle third meets (U18) at \(R^{2\beta}\) and \(R^{2\beta}0.52^{\lfloor n/3\rfloor}\le R^{-\beta}\) for large \(R\). Decrease the strength so \(R D(w)\) lies between \(R^{(1-\theta_0)\beta}\) and \(R^{(1+\theta_0)\beta}\) on every length-\(n\) word for large \(R\). For any phase with the B6 lower derivative along \(h_w\), (U15) gives the same Taylor expansion as B7. Freeze the ends of \(w\) and the suffix likelihood as there. The variable frequency of the remaining scalar quotient has conditional probability \(O_\epsilon(R^{-(1-\theta_0)\beta})\) in each unit interval by (U18). Up to the largest possible frequency \(C_\epsilon R^{(1+\theta_0)\beta}\), the sum of squared unit-interval transform suprema is \(O_\epsilon(R^{(1+\theta_0)(1-\alpha)\beta})\) by Gaussian majorization and the unit-interval Sobolev bound. The combined exponent is strictly negative. This proves B7 with a positive power uniform for the class. The same proof permits the conditional input likelihood by (U11).

In applying this result to a pair of opposite first signs, use (U16) in place of B8. The threshold \(\epsilon^5\) is fixed for the experiment, so all sufficiently small proximity tests meet it. The normalized difference after removing a common angular prefix satisfies B6 by (U15) and its \(C^1\) error. This proves the angular cancellation (B9). The proof of (B11) now applies with the same width stops \(D(w)\asymp R^{-0.9}\), box depth \(\lceil0.2\log_2 R\rceil\) and error \(O_\epsilon(R^{-0.08})\). The number of angular prefix symbols does not enter the degree estimate for the future boxes. Choose the crude congestion and projection exponent loss smaller than one hundredth of the new angular power. It follows that under independent sign samples
\[
 \iiint 1_{\{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le u\}}\,
                         d\nu(p)d\nu(x)d\nu(y)\le C_\epsilon u.   \tag{U20}
\]
The proof gives the signed annular power bound itself, so also [Q30](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md) for stopped words of width \(D\) with prescribed continuations. Its extra factor \(1+TD\) at frequency \(T\) is absorbed by taking the allowed precision exponent in Q30 below half the new annular power. The angular small-ball estimate Q28 for two fixed tails follows from (U13), (U15) and (U16) directly. In a fixed sufficiently long angular cylinder, if one value is sufficiently close to a split collision, the scalar difference for any two histories there changes by at least \(c_\epsilon\) times their plane distance. Indeed the secant has direction \(h_w+O_\epsilon(0.52^{|w|})\) after normalization by (U15) and its quotient separation, and the phase derivative changes by \(O_\epsilon(D(w))\) in the cylinder. Thus a near-zero event forces a long common prefix, and the conditional cylinder masses decay geometrically. For tails with a common initial word, remove it and apply the same argument to the prepended history, allowing an exponential factor in the word length by Gibbs comparison. This is the asserted Q28 bound.

### The heavy-cell theorem applies before any exact inverse

We now apply [AC §§1–4](contact.md) and [FB](fourier.md). To avoid ambiguity about the numerical exponents, keep the constants of the present class fixed and use a new \(\delta_0\) for the parameter annulus in AC. Its smallness is chosen first relative to the free-block lengths in (U18) and to a positive \(d_0\) as follows. Two parameter points in AC2 at distance at most \(2^{-k/2}\) now have at least \(d_0k\) common history signs for all large \(k\), by (U13), taking for example \(d_0=1/(4|\log_2(\delta/2)|)\). Here the histories include at least \(k\) true preceding symbols. Thus the input-law freezing error there is \(O_\epsilon(0.51^{d_0 k})\). Choose \(\delta_0<d_0/100\) and replace the bound \(T^{-0.19}\) by \(T^{-d_0/2}\) if needed. The error after summing the near-pair squares still gains a fixed power because the crude width box count loss is only \(T^{2\delta_0+O(\eta)}\). For (AC4), the changed remainder (U14) and the uniform \(0.52\) contraction are more than sufficient at box depth \((1-2\delta_0)\log_2 T\); (U18) gives the unit-frequency bound there. The small-angle pair integral uses (U19). The large-translation alternative is unchanged by the same \(C^1\) estimates from §3.

In the long-suffix test use \(d_0k\) in place of \(k/6\) for the forced common run. The conditional co-resonance probability for each distinct-start pair decays exponentially by (U19), since differing last signs separate the new plane by \(c\epsilon\) and one-sided starts separate their scales. The word widths and masses may still be taken within \(2^{-1\pm\eta}\) for arbitrarily small fixed \(\eta\). Thus the normalized pair sum AC5 gains a positive exponent. In AC9 use \(d_0\) in the restriction on the number of removed digits, and use the inverse bounds following (U13) per digit. The remaining phase, packing and chronological selection arguments are unchanged. Concretely choose the number of precursor levels after the long-suffix exponent is fixed, then the parameter mass-drop exponent, and finally \(\eta\) below all the required margins. No Fourier gain is required to exceed a fixed positive dimension loss as the strength tends to zero. This proves the heavy-cell estimate and its deterministic excess recursion (F13)–(F16), hence (U10). Conditioning on an initial word uses just (U11) and the affine restriction, giving the simultaneous supplied-prefix version F17.

## 5. Entropy on fibers and the endpoint penalty

We justify the less immediate geometric input for the saturation step of (U9). It is essential to control masses at exceptional sparse endpoints, in addition to ordinary typical scalar dimension.

### A planar state without choosing the first two ambient modes

The proof of [X12](crossover.md) uses precisely (U13), (U15), the near-zero test (U16), and the smooth corrections from \(G_p\) to \(T_p\). Thus for a pair of codes \(x,y\) splitting just after \(w\), \(|w|\ge n_0\), we have, with \(d(p,q)=\|Z_p-Z_q\|\),
\[
             |T_p(x)-T_p(y)|+|T_q(x)-T_q(y)|
                           \ge c_\epsilon C(w)d(p,q).           \tag{U21}
\]
Indeed if the first corrected difference after removing \(w\) has size more than a small constant times \(D(w)d(p,q)\), this suffices. Otherwise compare the two angular parameters after prepending \(\bar w\) by (U15). Their secant has length comparable to \(D(w)d(p,q)\) and direction within \(O_\epsilon(0.52^{|w|})\) of the leading one, on which the phase derivative is bounded below by (U16). This gives the other case.

Fix two distinct histories \(p_1,p_2\). Mark the first \(n_0\) symbols and within each piece use the planar state
\[
                         V(x)=(G_{p_1}(u_x),G_{p_2}(u_x)).
\]
With one fixed choice of equivalent Euclidean norms on the pieces, uniformly in \(p\),
\[
  \|V(x)-V(y)\|\asymp_\epsilon\|u_x-u_y\|
               \asymp_\epsilon |T_p(x)-T_p(y)|+C(w).            \tag{U22}
\]
For the upper bound on the state norm, (U14) puts the difference along \(e_1+b_w\) up to \(O_\epsilon(C(w))\). Every chart has first derivative bounded away from zero along that direction, throughout the state ball. Apply the integral derivative formula. For the converse, each chart is Lipschitz in the full state norm and the planar distance bounds \(C(w)\) from below by (U21) with \(p_1,p_2\). This proves both comparisons. In particular the compact marked state determines the code.

The functions \(P=G_p\), \(Q=G_q\) on those states, and \((Q-P)/d(p,q)\) for \(p\ne q\), are bounded and uniformly Lipschitz on each piece, by (U13), the quotient expression and (U22). On any one \(P\)-fiber within a piece the last function is uniformly bi-Lipschitz by (U21)–(U22). These give the two geometric estimates D3–D4 of [the dimension proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md), with this bounded number of pieces instead of two. Angular distance at first split after \(k\) symbols lies between two exponentials of \(k\) times fixed positive factors by (U13).

### The entropy formula used in the local word count

For any stationary ergodic test law \(\omega\) on the binary shift, write \(h_\omega\) for its entropy, \(\chi_\omega=-\omega(\phi)\), \(\chi_{2,\omega}=-\omega(\xi)\). For its own stationary joint past-future pair \((p,z)\), the same forecast maps satisfy
\[
          b_\omega=H_\omega(z_0\mid p,T_p(z))
                            =(h_\omega-\chi_\omega)_+.         \tag{U23}
\]
Here the test law need not coincide with the actual sign input. We use [January D5–D16 and §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) including the discretized sumset theorem stated there as D8–D9. These are the details of the transfer.

* The affine restriction and exact shift of scalar fibers give conditional sampled prefix information \(b_\omega n+o(n)\) by the same chain rule and ergodic theorem. Relative widths have mean log cost \(\chi_\omega\). The ball argument D5–D7 uses bounded branch contractions, the one-dimensional centered interval differentiation bound, and (U22). It gives scalar dimension \(d=(h_\omega-b_\omega)/\chi_\omega\), dimension \(f=b_\omega/\chi_{2,\omega}\) on the planar fibers, and dimension \(d+f\) of the marked planar state. Retaining \(n_0\) signs is finite conditioning and leaves all descendant ratios after those signs unchanged.
* If \(f>0\) and \(d<1\), the spreading test D10 for \((Q-P)/d(p,q)\) holds uniformly on each fixed marked piece, by its fiber metric bounds above. Almost every sampled conditional word probability tends to zero as word length increases, giving the common positive-frequency contraction tests there. Work in one marked piece of positive selected mass. The shared-history choice D26a–D27 uses only the entropy theorem at \(h_\omega>0\) and conditional word probabilities, hence gives two histories with common length between \(m\) and \(2m-1\) and a subexponentially large common accessible portion after word truncation. The resolution \(2^{-n}\asymp d(p,q)\) has \(n\asymp m\), and a fixed large multiple of \(m\) digits approximates every scalar to \(o(2^{-2n})\).
* All translations and sums in D14–D15 now use \(t=d(p,q)\), \(Q=P+t((Q-P)/t)\) on the new plane. The common accessible portion costs only \(e^{o(n)}\) in mass. Its spreading test transfers by the relative entropy estimate in January §8. At \(d=0\), the \(Q\)-separation on one fiber directly contradicts the upper projected count. At \(d>0\), the two projected counts at mesh \(2^{-2n}\) in a radius \(O(2^{-n})\) remain at most \(2^{n(d+6\eta)}\). Each translated bin set has size at least \(2^{n(d-6\eta)}\) using the cell mass \(2^{-n(d+f+\eta)-o(n)}\) and the conditional slice upper estimate. These are precisely the three counts D15, impossible by D8–D11. The proof uses no derivative of the map on this plane, only the Lipschitz estimates on the compact marked set.

Thus \(f=0\) or \(d=1\), proving (U23) by \(d\le1\). The entropy-zero case is immediate. This records the external additive-combinatorics dependency of the endpoint step; the earlier heavy-cell proof did not use it.

### Penalizing changes of sign

Let \(d_*\) be the ratio of the log conditional sign probability to the log child width at the all-plus history and plus child. By sign conjugacy the all-minus value is identical. Then \(d_*=1+O(\epsilon^2)<1\). In fact the log ratio of mass to width per symbol at the plus fixed point equals
\[
             \epsilon^2 \sum_{j\ge1}(3r^j-a_2^2\sigma^j)
                                                   +O(\epsilon^4)>0
\]
by §3 and the equality of the mean rates. Thus the negative log probability is smaller than the negative log width there.

For every invariant ergodic \(\omega\) with \(h_\omega\le\chi_\omega\), subtract the value at the constant continuation of the first sign in the Hölder potential \(\psi-d_*\phi\). Its variable second-order coefficients are
\[
                 c_j=(1+2d_*)r^j-d_*a_2^2\sigma^j,\qquad j\ge1.
\]
They are positive with \(c_1\) bounded away from zero, since \(\sigma<r\) and \(a_2^2\le3-\delta\) at sufficiently weak strength. The integrated higher-order error after subtraction is bounded by \(C\epsilon^4\omega\{z_0\ne z_1\}\). Indeed the remainder has geometric variations of that order by analytic contraction and evenness. Sum over the distance to the first sign change using invariance. We obtain
\[
 \int\psi\,d\omega+b_\omega+d_*\chi_\omega
                 \le-c\epsilon^2\omega\{z_0\ne z_1\}.           \tag{U24}
\]
When \(h_\omega>\chi_\omega\), (U23) and \(P(\psi)=0\) give an upper bound \(-(1-d_*)\chi_\omega<0\), so (U24) still holds with a smaller constant. It holds by integration for nonergodic invariant laws since the component is measurable from the infinite past. The uniform empirical word count of [intervals §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/intervals.md) now gives Q27: in every initial chart the total mass of first-width-\(u\) words meeting one interval of length \(O(u)\) and having at least a fixed positive proportion of switches is \(O(u^{d_*+\eta'})\) for some \(\eta'>0\). Indeed the trial predictor on an empirical neighborhood gives a word count at most \(e^{n(b_\omega+\eta)}\), and their individual probabilities and widths have exponents within \(\eta\) of their invariant means. A finite cover of the laws above half the required switch frequency gives the strict margin by (U24). Without a switch lower bound the same argument gives \(O_\eta(u^{d_*-\eta})\). The trial predictor needs only the affine restriction, bounded digit ratios and exponential history forgetting, already checked.

## 6. From the logarithmic estimate to true prefix success

We give the dependencies of the saturation argument in detail, to distinguish those specific to the new sensor from inputs that hold for any centered Hölder sum. Start with (U10) and its supplied-prefix version. By the variance in (U12) and the mixing Gibbs law, the functional central limit theorem gives \(X=vB\) for the log ratios and the width crossing divided by \(N\) tends to the prescribed time. The bounded martingale approximation [C17–C18](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) applies: reverse by (U11), center the potential, and use the Hölder Poisson sum of the normalized transfer operator. A nonzero martingale difference on a finite past cylinder yields the positive conditional block variance as there. Thus (AC17), the maximal bounds and the small-frequency Gaussian spectral estimate used in [the posterior proof, AC14–AC20](contact.md) hold here with zero drift. Integrating (U10) controls the first moments of the log errors. This proves the normalized log assertion of (U9).

### Recognition in the record limits

At the selected bounded-drawdown times of the AC15 proof, the two-sided window laws have the polynomial domination by the stationary law, and the backward ratios escape every fixed strip at rate at least \(c j^\rho\) eventually for \(0<\rho<1/6\). For clarity, the proof there for the late cut \(m=\lfloor bN\rfloor\), terminals in a compact subinterval of \((b,1.1b)\) in units of \(N\), uses the following input list.

* The visit count at height \(H\) has expectation at most \(C(1+H)\sqrt N\) by reversal and the bounded martingale exit estimate. The three-block test for a backward height \(\le j^\rho\) has cost \(C_H(1+j^\rho)^3 j^{-3/2}\sqrt N\) after including the earlier visit. These estimates use only centered Hölder sums, (U11) and positive variance.
* The opposite-branch mass test at lag \(j\) uses \(O((1+j)^2 e^{-j^\rho/2}\sqrt N)\) expected exceptions as in AC18. Its padding of \(\lceil1.5j\rceil\) digits on each side works because \(0.52^{1.5}<0.49\), and (U20) replaces B10. Thus the actual broad bound (AC18) and the summable scenery tails follow. Every limiting marked triple has (Q29) by these tests. At each fixed ancestor the conditional law and width ratios converge by exponential forgetting and (U11).
* The common grid and supplied-grid entropy tests CT2–CT7 and CT11 concern binary partitions on the output line. They use only the expected log budgets from the simultaneous mass comparison. The crossing-phase, ladder and count arguments following AC20 require precisely these tests, the one-path visit and tail estimates, and contraction ratios in \([0.49,0.51]\).

For these limits [Theorem E′, Q29–Q35](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md) therefore recognizes all eventually constant endpoints and their sides. Its other hypotheses have now been supplied: (U24) gives the sparse-word estimates Q27, the angular small-ball test Q28 follows in §4, and the estimate for two prescribed continuations Q30 follows there from the signed annular bound. The unit-piece proof Q31–Q34 compares two distinct layers after lifting them to their common ancestor, using only those bounds and the exact conditional restriction. The orientation test at non-eventual addresses uses the fixed lower bound on the relative mass of each three-letter cylinder and the near-half widths. Thus the intrinsic marks and the extra positive power of radius for the other contributions in E′ are available, without any assumption about gaps in the scalar support.

There is a short way to check the remaining center-uniqueness condition. If the history law \(\Lambda\) has \(\Lambda[w]\le C(1+|w|)^B\nu[w]\), the expected sibling cross-density at dyadic precision \(j\), averaged over \(\Lambda\) and tested on any one fixed split word, is \(O((1+j)^B)\). Pad the history after \(C'j\) digits with error \(o(2^{-j})\), apply the polynomial domination, then (U20) with bounded enlargement. A fixed prepended word has bounded Gibbs likelihood cost. In contrast the sampled total density divided by its mesh density unit exceeds \(\exp(j^{1/4})\) with probability tending to one by (U10) and the strictly positive Brownian running maximum at positive time. Thus on the sampled split side the grid posterior of the opposite side tends to zero in probability, by Markov applied to its mass divided by the mesh. Martingale convergence on nested grids gives zero probability of an ambiguous exact split. Use all fixed words. This proves uniqueness on a simultaneous full-measure set for the product of \(\Lambda\) and the actual future law \(\nu\). A common shift-invariant set follows as in Q §13.3 by including the two dominating history laws, their finite shifts and finite prependings with summable weights small enough to preserve a polynomial cylinder bound. Here prepending a fixed word costs at most the reciprocal of its positive cylinder mass times a constant. This use of (U10) avoids assuming the desired all-chart inverse to establish the center test.

### Equal limiting sceneries force matching terminal signs

With \(Q(p,i)\) the conditional sign probability and \(c(p,i)\) the relative child width, put \(g(p,i)=\log Q(p,i)-d_*\log c(p,i)\). This is Hölder, zero at either constant fixed sign. The action on a two-sided sign path constant near both ends with \(K'\) adjacent changes is
\[
             \sum_i g(p_i,z_i)
                 =-2\epsilon^2 \sum_{j\ge1} c_j D_j+O(\epsilon^4 K'),
 \quad D_j=\#\{i:z_i\ne z_{i+j}\},                             \tag{U25}
\]
with the positive coefficients of §5. This is [O9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-reading.md) with \(a_2^2\sigma^j\) replacing \(r^{3j}/2\). Indeed periodic sums agree with sums of \(\psi-d_*\phi\) by (U11) and bounded distortion repeated over arbitrarily many periods. The higher-order errors sum geometrically according to distance to the next change. Close a finite changing path by long constant buffers, using a second sign-reflected copy for opposite ends. Let the buffers grow, using \(D_j\le jK'\). This proves (U25).

For opposite ends \(D_j\ge j\) by the residue classes modulo \(j\). A single switch has equality at every lag. The strict excess \(D_1-1=K'-1\) of any other path therefore lowers its action by at least \(c\epsilon^2(K'-1)\) at sufficiently weak strength. Without fixing the ends the action is at most \(-c\epsilon^2 K'\). These are O10–O11, also for an arbitrary initial history in the upper estimate after adding a bounded term by Hölder variation.

The charge argument O12–O15 now applies as follows. The charge of a recognized endpoint is its eventual-address weight \(\exp\sum g\) times its ancestor scale and mass factors, with one common terminal constant on both sides by sign symmetry. This follows by following its constant tail to a fixed normalized radius and applying the E′ error bound. On a compact window all marks above a fixed positive charge belong to some finite ancestor by the decaying sibling tails and the upper weight bound. Inside that ancestor they have a bounded number of changes. Hence the opposite-side marks with nearly maximal charge ratio approaching a plus endpoint are exactly the successive single-switch addresses \(w+^n-^\infty\) for all sufficiently large \(n\), by the strict gap just proved and compactness of paths with bounded switch count. Three successive such marks and the endpoint give the reflected test (U17). Equality up to a positive factor of two entire sceneries therefore identifies a pair of normalized restriction charts with the same embedded endpoints. Cancellation of the common final word as in O15 aligns the ancestor charts, and center uniqueness identifies their actual tails. Strict crossing of the common mesh, ensured by the auxiliary uniform log phase, makes the present triples identical.

### Completion of the posterior argument

Under the posterior-pair coupling suppose that with positive limiting probability the inputs disagree through \(aN\) and the global maximum lies after \(a\). Their full maximum paths coincide by (U10) and the adjacent-cell test. Hence choose the rational late interval with two positive rises as in AC19, with the supplied cut \(b>a\) close enough for the preceding record estimates. By the simultaneous mass comparison, after the first rise the supplied and unsupplied log densities differ by at most \(O(\log N)\). The binary entropy comparison AC20 and the ladder selection therefore give positive selected mass of proportional full sceneries on common bounded-drawdown scales, by the preceding input checks. Their equal triples imply at least \(c\sqrt N\) distinct matched terminal indices with arbitrarily long **fixed** common suffix, with a positive probability bound independent of the tested length.

The exclusion after AC20 uses just (U19) for the trial estimate AC6, the broad bound AC18, and near-half masses and widths. Explicitly a run of length \(l\) after different last signs forces a common-tail scalar discrepancy at most \(C\,0.51^l\) relative to the larger starting width. By (U19) and Gaussian majorization this costs \(C_\epsilon e^{-cl}\) conditionally on each candidate pair. One empty initial word instead separates the widths. The count of earlier candidates per supplied list slot under AC18 is \(O(2^{2\eta l})\), with \(\eta\) arbitrarily small by weakening strength. The earlier list is polynomial by the first strict rise and the simultaneous log comparison. The exponential payment for disjoint runs then beats this list, using the same predictable visit penalty \(O(e^{-c'L}\sqrt N)\) in expectation for lengths \(l\ge L\). The exclusion of runs of linear length uses the same trial estimate and the uniform subexponential ambient mass bound from (U10). This is the contradiction in the proof of AC15.

When the maximizer lies before \(a\), the positive normalized log loss already forces vanishing posterior. The conditional-mean identity between the sampled posterior and pair agreement therefore gives (U9). The success limit follows by reflection. To see exact inversion, fix any prefix length \(m\). At each fixed \(a>0\) the limiting success on \(m\) digits is at least the limit for \(aN\) digits. Send \(a\downarrow0\). The exact scalar dominates every finite grid observation, so its optimal success for each \(m\) is one. Countably many prefixes give a measurable inverse almost surely. This finishes Theorem UJ.

## 7. Concrete sensors and what their common limit fails to identify

### Ordinary heat in every positive dimension

On a round \(d\)-sphere with normalized volume, take \(f=\sqrt{d+1}\,x_1\) using the unit sphere coordinate and unit-radius heat time \(\tau>0\). The sector of functions of \(x_1\) has Gegenbauer polynomial basis with eigenvalues
\[
                       \lambda_j=e^{-\tau j(j+d-1)}.
\]
Indeed the nonnegative radial operator is \(-(1-x^2)\partial_x^2+d x\partial_x\), self-adjoint for density proportional to \((1-x^2)^{d/2-1}\). It preserves polynomial degree with that leading eigenvalue. Multiplication by the normalized height gives (U7) by orthogonality and parity. For \(d\ge2\) the recurrence coefficients satisfy
\[
           a_j^2=\frac{(d+1)j(j+d-2)}
                             {(2j+d-3)(2j+d-1)} ,
                   \qquad a_2^2=\frac{2d}{d+3}<2.
\]
One may get the recurrence by using the monic eigenpolynomials: their degree-\((j-2)\) coefficient is \(-j(j-1)/(2(2j+d-3))\) by the radial operator. Subtracting the next such coefficient gives the monic three-term coefficient, which is the square of the orthonormal one before the height normalization. For \(d=1\) the sector is the usual cosine basis with \(a_1=1,\ a_j=1/\sqrt2\) for \(j\ge2\).

Here \(r=e^{-\tau d}\),
\[
                 \sigma=r^{1+2/d},\quad
                 \zeta=r^{1+4/d},\quad \lambda_4/t=r^{1+6/d}.
\]
At \(r=1/2\) all three ratios are strictly below \(1/2\) for every fixed \(d\). Thus (U8) holds on a neighborhood with some \(\delta,M\) depending on \(d\), and (U12) supplies the analytic equality curve. Analyticity of the heat diagonal in \(r\) as a bounded operator follows from the uniform decay of these powers on compact subintervals of \((0,1)\). Theorem UJ applies. The strength threshold need not be uniform as the sphere dimension goes to infinity.

The least closed smooth ordinary heat dimension of this binary word table is exactly \(d\). In the notation of [the height certificate](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/height-selector.md) the single height has scale \(\tau\), dimension parameter \(d\), and the affine sign alphabet spans the height and unit. Its gradient identity is \(\Gamma(x,x)=\tau(1-x^2)\) with \(Lx=\tau d\,x\). Transfer to any smooth competitor forces \(-\nabla^2x/\tau\) at \(x=1\) to be a rank-\(d\) orthogonal projection. The directed minimum with stationary concentration is one, and the reversible minimum without it is two, by the same single-tick height theorem. This includes a minimum smooth dimension four with a one-coordinate stationary directed placement at each prescribed positive spacing.

### Four hidden states

For a finite example put \(\theta_j=(2j-1)\pi/8\), \(1\le j\le4\), and take the uniform law on these four states. Use \(e_0=1\), \(e_k(j)=\sqrt2\cos(k\theta_j)\) for \(1\le k\le3\), and \(f=e_1\). The finite cosine orthogonality and \(\cos(4\theta_j)=0\) give (U7) with \(a_2=a_3=1/\sqrt2\). Use the kernel
\[
     K(i,j)=\tfrac14\big(1+r e_1(i)e_1(j)
                     +s e_2(i)e_2(j)+t e_3(i)e_3(j)\big)
\]
near \(r=1/2,\ s=1/16,\ t=1/512\). The three sup norms squared are \(1+1/\sqrt2,1,1+1/\sqrt2\). Their weighted sum is strictly below one at the indicated values. Hence the kernel is strictly positive, reversible, stochastic and has strictly positive spectrum on an open neighborhood. It meets (U8). One can also move the two positive support values of \(f\) and their symmetric pair masses independently near these values, rescaling to variance one, and use the first four orthonormal polynomials for the changed measure. Parity and the three-term recurrence persist, with coefficients continuous by Gram orthogonalization. Kernel positivity is open. This gives a family of genuinely finite filters at exact equality.

In this example the minimum number of hidden Markov states is four. The column span of products \(M_w e_0\) contains \(e_0\), and is invariant under \((M_+-M_-)/(2\epsilon)=K^{1/2}J K^{1/2}\), which has three nonzero successive off-diagonal links. Its first four powers on \(e_0\) are triangular with nonzero leading terms. The Hankel matrix \(\nu[\bar u v]\) is their Gram matrix up to the word factors and therefore has rank four. Every \(k\)-state model factors that matrix through \(k\) dimensions.

No closed connected smooth ordinary heat manifold with a continuous nonconstant mark can give this finite-rank table. In the symmetric realization the span of columns of the heat-sandwiched letters would then be finite-dimensional by the same Gram argument. It is invariant under their sum, the injective self-adjoint heat step, hence also its square root and inverse square root on that space. Cancelling the heat factors shows invariance under the observed multiplication. It contains all powers of the mark, impossible by the full support of volume and the interval of values of a continuous nonconstant mark. A constant mark cannot match the nonzero lag-one sign correlation \(\epsilon^2r\).

### Even the absolute fluctuation coefficient can agree

In all these families the scalar log-mass process on log radius has the law and almost-sure logarithmic empirical limit of [X2–X4](crossover.md) with one coefficient \(v/\sqrt\chi\). The derivation of X3 uses only (U10), the bounded centered martingale decomposition, the conditional exit times of [F41](fourier.md) and centered Hölder width deviations. All are available here. By (U12), on each fixed analytic equality branch this coefficient is analytic and strictly increasing in \(\epsilon^2\) near zero with positive first derivative. Therefore any finite list of sphere dimensions, together with the four-state example, can be tuned to the same sufficiently small **nonzero** coefficient. Their full Brownian radial limits and their entire fixed-fraction success curves agree. Their stationary tables have different minimum smooth dimensions, and the last table has no such realization at all. This is an obstruction to extending the one-family inverse from the leading radial fluctuation law alone.

## 8. Two readings find the sphere dimension, and finite filters can still imitate them

The angular separation (U21) and smooth comparison of the two corrected charts from (U15) give both lines of [X12](crossover.md). In particular, when two inputs have common prefix \(w\), their normalized output differences under \(p,q\), after removing the respective width factors, differ by at most
\[
        C_\epsilon\!\left(0.52^{|w|}
                     |\Delta_p|/W_w(p)+D(w)d(p,q)\right).
\]
Use the fractional denominator correction and the geometric contraction of the line to compare the postcompositions in \(C^1\). Thus the shifted observation and cross-prediction theorems X14–X15, X18–X19 and X22 hold under (U7)–(U8) at equality. Their probability inputs are (U9)–(U10), ordinary likelihood comparison and B2. For the mesh boundary in X18, the one-level uniformity proof X16 uses the extension to \(B>0\) of the heavy-cell estimate, valid here by the same diagonal comparison, and the width-stopped drawdown bound F24. The latter uses only reversal, \(A(w)\asymp W_w\) and bounded martingale survival. No new regularity of a sphere quotient is required.

One convenient scalar test is to give the cell of one prescribed chart at precision \(l\), then predict the reading in another **distinct** chart on the same input to within \(e^{-\alpha l}\), \(0<\alpha<1\), using natural log precision. The limiting success is
\[
                    P(\alpha)=\frac2\pi\arccos\sqrt{\alpha\theta},
                             \qquad\theta=\chi/\chi_2.          \tag{U26}
\]
An unknown bi-Lipschitz change in either scalar is harmless. With unknown separate positive local power exponents as in X22 take both directions near \(\alpha=0\); the geometric mean of their values of \(\cos^2(\pi P(\alpha)/2)/\alpha\) gives \(\theta\). For a concrete pair of readings one may use the ordinary forecast and its update after a fixed plus sign, with their harmless endpoint normalizations.

The second ratio is particularly informative. In (U7), the third leading diagonal minor is \(rs(1-(1+a_2^2)\epsilon^2)\). The other order-two changes of its log normalizer pair the first letter with a first-order tail and have zero mean at the fair law. The same argument as in (U12) yields
\[
                     \chi_2=-\log s+a_2^2\epsilon^2+O(\epsilon^4).
\]
For the sphere put \(\kappa_d=2(d+1)/d\), so \(s=r^{\kappa_d}\). Along its critical curve
\[
       \theta_d=\frac{1}{\kappa_d}
                   +\frac{\kappa_d-a_2^2}{\kappa_d^2\log2}
                                      \epsilon^2+O_d(\epsilon^4). \tag{U27}
\]
All derivatives in \(\epsilon^2\) are analytic. In particular \(\kappa_d>a_2^2\) for every \(d\). By taking the weak window in each dimension sufficiently small, the strict increasing ranges in (U27) are disjoint: keep the variation below one third of the distance from \(d/(2d+2)\) to its nearest other value in this sequence. This defines a class allowing **every positive integer dimension**, without a dimension-independent strength threshold. In that class (U26) alone determines \(d\), the strength, the heat multiplier, the entire binary word law and the sphere realization in fixed tick units.

### Matching both invariants with finite rank

Even joint knowledge of \(c=v/\sqrt\chi\) and \(\theta=\chi/\chi_2\) does not certify a smooth source among the larger Jacobi family. For each fixed sphere dimension \(d\), every sufficiently large fixed rank \(m\), and all sufficiently small positive strengths on the sphere's equality curve, there is an \(m\)-state reversible positive-spectrum filter at its own nominal equality with **exactly the same** \(c,\theta\). Its one-chart and multi-chart Brownian radial limits and shifted arcsine laws at all fixed distinct charts agree with the sphere's. Its stationary word law is different and has no smooth connected ordinary heat realization.

To construct it, compress the height multiplication \(J\) to the first \(m\) orthogonal polynomials including the unit. Its matrix \(J_m\) is a finite Jacobi matrix with positive links. The spectral measure at \(e_0\) has \(m\) atoms, each of positive weight: \(e_0\) is cyclic by the triangular powers, so all eigenvalues are simple and visible. They lie in the range of the height by the multiplication quadratic form. In this measure the first \(m\) orthonormal polynomials are exactly the original ones by their three-term recurrence through degree \(m-1\). Parity makes the atom law symmetric. Use those polynomials as eigenvectors of a step with multipliers \(\lambda_0,\ldots,\lambda_{m-1}\) taken initially from the sphere at \(r=1/2\).

This is a strictly positive Markov kernel for all sufficiently large \(m\). On the original compact height interval the series for the full radial heat kernel converges uniformly. In fact the sup norm of a normalized degree-\(j\) zonal harmonic is at most the square root of the full degree multiplicity, by summing squares of an orthonormal basis and rotational invariance. The multiplicity grows at most polynomially by counting polynomials, while the multipliers decay as a Gaussian. The kernel has a strictly positive minimum by averaging the full heat kernel over height fibers. Thus its truncation to \(m\) terms is positive everywhere for large \(m\), in particular on the atom pairs. There it is exactly the transition density relative to the new atom weights. Orthogonality gives stochasticity and reversibility.

Fix such an \(m\). The first two nonconstant eigenvalues \(r,s\) can vary independently near their original values with all others fixed. The finite matrix remains positive and (U8) persists, with margins chosen for the original \(d\). Within this finite family solve the equality curve for \(r=r_M(e,s)\), \(e=\epsilon^2\), using (U12). Then
\[
                (e,s)\longmapsto (c(e,s),\theta(e,s))
\]
extends analytically across \(e=0\) by taking the positive leading square root in \(v^2/e^2\) and setting \(v=e\sqrt{v^2/e^2}\). At \((0,2^{-\kappa_d})\) its Jacobian has first row \((c_e,0)\), \(c_e>0\), and second entry in its second row \((\log2)/(s(\log s)^2)>0\). The map is locally invertible. The sphere targets approach this point with \(c>0\), so their inverse has \(e>0\). This proves the exact matching. The count of states and smooth impossibility follow by the same Hankel proof as for four states, using all \(m-1\) nonzero links. The threshold on the sphere strength may depend on \(m\).

The match concerns the leading limiting curves and radial processes, including the moving-maximum reconstruction kernel [XM–XE](crossover.md). It does not identify site labels, the full finite-resolution distributions, or the mesh-scale slope ratio of X18. In particular the rank obstruction is preserved in the full stationary words even when both leading invariants have been matched.

## 9. A non-eigenfunction analytic sensor

The Jacobi theorem uses the observed height as an eigenfunction. There is also a less symmetric version of its proof for a mark containing two distinct energies on the same circle. Let the step have multipliers \(r^{j^2}\) in the cosine basis \(e_j=\sqrt2\cos(jx)\), \(j\ge1,\ e_0=1\), and take
\[
                f_\gamma=e_1+\gamma e_3,\qquad
                p_\pm=(1\pm\epsilon f_\gamma)/2 .
\]
The observations are single binary letters; neither Fourier component of the mark is supplied separately.

**Theorem UA.** For each fixed sufficiently small \(0<|\gamma|\le\gamma_0\), at all sufficiently small positive strengths on the analytic curve \(h=\chi\) near \(r=1/2\), the actual forecast and every prescribed finite or infinite chart satisfy (U9) and (U10), including almost-sure inversion. Here strength can be chosen with \(\epsilon^2\le c|\gamma|\) and a sufficiently small absolute upper bound. The separation proof below does not cover an unrestricted simultaneous approach with \(\gamma\) of order \(\epsilon^2\) and arbitrary sign.

There are two technical differences from the Jacobi case. The inner endpoint separation in mode three now starts at first order instead of third order. Also the initial measurement plane for the actual forecast is changed. We treat the latter at short histories separately; approximating all finite histories by infinite ones at the measurement mesh would not be valid.

### 9.1. The reference columns and the actual scalar rows

Keep the minors and \(V_j\) of §2 using the new letters, with the **same** leading basis wedges \(E_j\). The previous projective contractions hold, with \(\sigma=r^3,\ \zeta=r^5\). The matrix of multiplication by \(f_\gamma\) is an \(O(|\gamma|)\) perturbation in operator norm of the circle Jacobi matrix. It interchanges parity sectors exactly. The actual word likelihood (U11) still holds for the line columns. Its order-two leading normalizer has no constant term, and the leading two-minor diagonal remains \(r(1-\epsilon^2)\), because the \(01\) entry of the mark is one and the diagonal is zero. All the other order-two terms in these logarithms have zero fair mean by the independent initial sign. Thus \(h=\log2+O(\epsilon^4)\), \(\chi=-\log r+\epsilon^2+O(\epsilon^4)\), and equality has the same local existence and leading location. The variance coefficient in (U12) at \(r=1/2\) changes by \(O(|\gamma|)\), by analytic contraction and the pressure Hessian, so remains positive.

Call the charts of the plane \(V_2(p)\) the reference charts. For an actual finite chart replace its initial wedge \(E_2\) by
\[
             \widetilde E_2=e_0\wedge
                        (e_1+\gamma\sqrt{t/r}\,e_3),\qquad t=r^9 .
\]
Indeed the true signed forecast is \((1+\epsilon\langle K^{1/2}f_\gamma,u_z\rangle)/2\). Transpose gives the normalized plane \(\widetilde V_2(p)\) obtained from this new wedge. The line column \(V_1(p)\) is unchanged. The graph and fractional formulas of §3 hold with the actual plane. For infinite \(p\) the actual and reference planes agree. For finite \(p\)
\[
           \|\widetilde V_2(p)-V_2(p)\|
                      \le C|\gamma|\,0.15^{|p|}.                \tag{U28}
\]
In fact at zero strength the normalized two-minor map is linear on the entire leading slice with transverse norm \(r^3\); on a fixed small ball the derivative bound persists throughout the window. All endpoint widths are still comparable to \(A(w)\). For the empty actual row this follows from (U14) and the nonzero directional derivative of the readout on the propagated leading direction. More explicitly the normalized derivative matrix of the line map after \(w\), divided by \(A(w)\), has leading \(11\) entry one and bounded remaining norm by the two-minor calculation. The extra output row costs \(O(|\gamma|)\) in these units, hence the endpoint chord remains comparable to \(\epsilon A(w)\). Use (U11) for arbitrary initial charts. All normalized charts and child ratios are uniformly close to the ordinary binary ones with error \(O(\gamma^2+\epsilon^2)\), as also follows from the state estimates below. In every use of a small fixed exponent loss in the crude word and ball bounds one may therefore choose \(\gamma_0\) and the strength sufficiently small.

### 9.2. The split and direction bounds for reference planes

Parity and the first-order vector recursion give
\[
 \begin{split}
  (u_z)_1&=\epsilon\sqrt r\sum_{j\ge0} r^j z_j+O(\epsilon^3),\\
  (u_z)_3&=\epsilon\gamma\sqrt t\sum_{j\ge0} t^j z_j+O(\epsilon^3),\\
  \|(u_z)_{\mathrm{even}}\|&=O(\epsilon^2),\qquad
              \|(u_z)_{\mathrm{odd},\ge5}\|=O(\epsilon^3).
 \end{split}                                                     \tag{U29}
\]
Here parity labels on \(u\) omit the constant mode. For \(Z_p=V_2(p)-E_2\), split the transverse wedge into the direction \(J_0=e_0\wedge e_2\), the rest of the even-sum-index sector, and the odd-sum-index sector. The leading vector \(E_2\) has odd sum of indices. Thus the first change is in the even sector, whose component off \(J_0\) is \(O(|\gamma|\epsilon+\epsilon^3)\); the odd transverse sector is \(O(\epsilon^2)\). The leading \(02\) coordinate is
\[
          \epsilon\frac{1+\gamma}{\sqrt2}\sqrt{\sigma}
                             \sum_{j\ge0}\sigma^j p_j+O(\epsilon^3).
\]
The first term dominates a sign split, also against termination.

For differences of arbitrary reference planes write \(b=\Delta b_2\), meaning the difference of their \(02\) coordinates. Then the two remaining sectors of their secant satisfy
\[
 \|\Delta Z_{\mathrm{even},\perp J_0}\|
                     \le C(|\gamma|+\epsilon^2)|b|,\qquad
 \|\Delta Z_{\mathrm{odd}}\|\le C\epsilon |b|.                  \tag{U30}
\]
At a first split this was just checked. During a common symbol the same-sector derivative blocks differ from their diagonal matrices by \(O(\epsilon^2)\), and cross-sector blocks are \(O(\epsilon)\). This follows by parity of the exterior letter's matrix coefficients, with the normalized derivative correction given by its normalized image times the leading row. On reference planes the even and odd deviations are \(O(\epsilon)\) and \(O(\epsilon^2)\). The relative contraction on the entire complement of \(J_0\) is at most \(0.52\) at zero for the stated \(r\). Integrating the derivative along a segment therefore preserves (U30): first choose a large odd-sector constant to absorb the leading \(O(\epsilon)\) forcing, then the even-sector constant to absorb the \(O(\epsilon^2)\) forcing from the odd sector, and finally shrink the parameters to absorb the remaining cross terms. The signed \(02\) factor lies between \(0.11\) and \(0.14\). This proves the required leading secant separation and (U15)'s scalar quotient separation. From the line inclusion one also has
\[
        \|\Delta u_{\rm even}\|\le C\epsilon H,\qquad
        \|\Delta u_{\rm odd,\ge3}\|\le C(|\gamma|+\epsilon^2)H.
\]
Here \(H=|\Delta u_1|+|b|\). The new first-coordinate difference is \(r\Delta u_1+O(\epsilon^2 H)\) by (U29) and the one-step matrix, so the angle pair is still uniformly comparable under a single restriction. For clarity, the first row couples only to even modes, and the normalizer derivative contributes \(O(\epsilon^2 H)\).

In the proof of (U19), the leading directional derivative used in F9 changes, after subtraction between charts, by at most
\[
              C(\gamma^2+\epsilon^2)\epsilon H
\]
beyond the two displayed nonconstant terms of §4. Indeed in the inner products of the two line states use (U29)–(U30) for all but the first coordinate, and in the plane vector inner products use them for all but coordinate two. In the product of the two linear factors in the derivative of the quotient, the transverse pairings are \(O(\epsilon^3)\) with changes \(O(\epsilon^2H)\), by the opposite parity orders of the line and plane deviations. The three-point separation and its uniform descendant test therefore persist. The powers from (U18) also persist, since all base contractions have fixed slack and the crude near-one interval bound was verified in §9.1. This proves (U19) for reference charts without introducing a power loss as \(\gamma\to0\).

The cross-ratio calculation (U17) likewise changes by \(O((|\gamma|+\epsilon^2)\epsilon |b|)\) from its nonzero leading expression at \(\gamma=0\). The second coefficients of the four line states, in units \(\epsilon^2\), change by \(O(|\gamma|+\epsilon^2)\) from the indicated leading ones. The third coordinates are \(O(\epsilon(|\gamma|+\epsilon^2))\) and are paired with \(O(\epsilon|b|)\) in the plane difference. The other even transverse differences are \(O((|\gamma|+\epsilon^2)|b|)\). In the denominator, \(\Delta A_{\rm odd,\ge3}\) has this latter bound and \(\Delta A_{\rm even}=O(\epsilon|b|)\), giving the same error after endpoint normalization. This establishes separation at the four landmarks, in particular for all infinite histories.

### 9.3. The new angular contact

The endpoint elimination of §3 applies to each odd coordinate because the new multiplication still interchanges parity. Its normalizer now uses \(D=\epsilon(\sqrt r\,u_{+,1}+\gamma\sqrt t\,u_{+,3})\). The switched odd coordinate is \((1-2\lambda_j+D)u_{+,j}/(1-D)\). At equality the difference of switched inner endpoints therefore has first coordinate
\[
       \frac{2\sqrt r}{1-r}\epsilon^3\gamma^2\frac{t}{1-t}
                         +O(\epsilon^5)=O(\epsilon^3),
\]
by (U29) and \(1-2r=-\epsilon^2+O(\epsilon^4)\). All even coordinates vanish, and the third coordinate equals
\[
                 2\epsilon\gamma\frac{(1-2t)\sqrt t}{1-t}
                                                    +O(\epsilon^3).
\]
The remaining odd norm is \(O(\epsilon^3)\). For the displacements from these endpoints the oriented cone now reads
\[
               g_1\ge0,\qquad \|g_{\rm even}\|\le C\epsilon g_1,
       \qquad \|g_{\rm odd,\ge3}\|\le C(|\gamma|+\epsilon^2)g_1 .
\]
Indeed the first split from an outer endpoint has the first-coordinate lower bound \(c\epsilon\) and satisfies these estimates by (U29). In the derivative the even block receives \(O(\epsilon)\) forcing from the first coordinate; other odd modes receive \(O(\epsilon^2)\) from it and \(O(\epsilon)\) from the even modes. The remaining diagonal entries are at most \(s\) versus \(r\) in coordinate one. This gives invariance of the displayed bounds and proves the assertion by the same endpoint comparison as before.

For a corrected near contact \(|\Phi(Z_w)|\le\epsilon^5\) the corrected endpoint difference is now \(O(\epsilon^3)\), so \(g_1=O(\epsilon^3)\). Thus the actual state difference satisfies
\[
 \begin{split}
     H_1&=O(\epsilon^3),\qquad \|H_{\rm even}\|=O(\epsilon^4),\\
     H_3&=2\epsilon\gamma(1-2t)\sqrt t/(1-t)+O(\epsilon^3),
       \qquad \|H_{\rm odd,\ge5}\|=O(\epsilon^3).
 \end{split}
\]
Both first coordinates are individually \(O(\epsilon^3)\) by the cone comparison, so both corrected readings are \(O(\epsilon^3)\). For a common plane digit \(i\), the ratio of the \(03\) and \(02\) discrepancies obeys
\[
           R_{\rm new}=(t/s)R+
                     i\epsilon\sqrt{t/s}/\sqrt2
                          +O(\epsilon|\gamma|+\epsilon^2).
\]
Indeed the additional \(02\)-to-\(03\) coefficient is \(O(\epsilon|\gamma|)\), and the other columns are bounded by (U30) with the parity orders of the single-letter matrix. Hence \(|\Delta b_3|\ge c\epsilon|b|\) between \(w+\) and \(w-\) for long \(w\).

In the variation of the corrected difference the term \(\Delta b_3 H_3\) has size at least \(c\epsilon^2|\gamma b|\) if \(\epsilon^2\le c'|\gamma|\) for small enough \(c'\). The remaining contributions are \(O(\epsilon^4|b|)\). For the denominator use the exact quotient subtraction: its discrepancy term is the reading \(O(\epsilon^3)\) times \(\langle\Delta A,u\rangle=O(\epsilon |b|)\) on each of the two inputs. The factor dividing the numerator is \(1+O(\epsilon^2)\); the change of this factor between inputs multiplies a numerator discrepancy \(O(\epsilon^2|b|)\). The other numerator terms have the required bound directly by (U30) and the estimates on \(H\). Thus the angular test (U16) follows by (U15) with lower bound depending on the fixed positive parameters. This also verifies (U20), the angular small-ball and prescribed-continuation bounds, and the planar metric comparison (U21)–(U22) for the reference family.

### 9.4. Actual finite initial rows

The full actual forecast uses the changed starting row in (U28), including at zero history length. The logarithmic comparison has two places where the distinction must be retained.

First, in AC2 and AC9 use the **actual** translations and widths of the cut words, and the **reference** pair of line and plane coordinates for their angular parameters. At a distance \(k\) from the target the tested words and all earlier words reached by the AC9 stripping have length at least \(k\), by \(j\ge3K+2\) there. The conditional input density is the original one from (U11). The reference chart changes the normalized output of a component by at most \(C_{\epsilon,\gamma}0.15^k\) by (U28). In the signed parent-cell test at mesh \(2^{-k}\), changing the chart only affects \(O(2^k)\) boundary intervals of that radius per component. Even the interval exponent \(1/2\) gives exponentially small total error since \(2\sqrt{0.15}<1\). The inverse propagation of the actual origins and widths earns an extra additive \(O_{\epsilon,\gamma}(0.15^k)\) per digit in the recurrence preceding AC9, since the reference child functions are Lipschitz in the reference angles. After multiplication by \(C_3^{r+2}\) this fits in the same strict radius margins by taking the relative step small. Thus the mixture and propagation use the full parameter gain. In particular this comparison does not replace a short initial row by an infinite row at the final observation scale.

Second, the long-run comparison AC6, also used in the terminal matching proof, may start immediately after a first discrepancy, with either remaining prefix arbitrarily short. We verify its exponential bound for these actual rows. For two actual histories differing at their first digit the initial \(02\) difference has magnitude at least \(c\epsilon\). In fact its expansion through order one is that of the reference plane with a uniform \(O(|\gamma|\epsilon+\epsilon^2)\) error: at zero strength the initial extra \(03\) coordinate remains in that coordinate and has no \(02\) projection, and its first-order contribution is \(O(|\gamma|)\) by the contracting derivative recursion. The remaining transverse discrepancy is \(O(\epsilon+|\gamma|)\).

Let \(x\) be the absolute \(02\) discrepancy and \(y\) the norm of the other transverse differences. Along common further digits,
\[
              x'\ge(\sigma-C\epsilon)x-C\epsilon y,\qquad
              y'\le0.6\sigma y+C\epsilon x .
\]
At zero strength the relative contraction on the complementary block is at most \(0.51\), and the perturbation bounds are uniform on the small fixed ball of §9.1. Starting with \(\epsilon y/x\le C(|\gamma|+\epsilon)\) sufficiently small, its next value is at most \(0.8\,\epsilon y/x+C'\epsilon^2\), and \(x'\ge0.10 x\). Thus after a fixed number \(l_0=O(1+\log(1/\epsilon))\) of common letters, and forever afterwards, \(y\le C\epsilon x\). Increase \(l_0\) so each individual plane is also within \(O(\epsilon^3)\) of its reference plane.

One further contraction gives the full parity bounds of (U30). The odd complementary discrepancy divided by \(x\) is already \(O(\epsilon)\). For the even complementary discrepancy divided by \(x\), the next value is at most \(0.6\) times its previous value plus \(C\epsilon^2\). Indeed the same-sector off-diagonal terms are \(O(\epsilon^2)\) once the individual planes have the reference parity sizes, and the odd-to-even terms cost \(O(\epsilon)\) times the existing odd ratio. The leading signed factor is then \(\sigma+O(\epsilon^2)\). After an additional \(O(1+\log(1/\epsilon))\) common signs the even discrepancy divided by \(x\) is \(O(\epsilon^2)\). Include these signs in \(l_0\). The two individual parity bounds, (U30) and exact line inclusion now give the angle comparison, derivative and normalized difference estimates of §9.2 for this pair and all common descendants. The directional fields of the input states in the Fourier proof are the infinite-history fields, unaffected by (U28). Therefore (U19) holds for the two resulting actual charts by the same proof, with the same positive power. Its angle separation after \(l_0\) digits is bounded below at this fixed experiment, since \(x\ge c\epsilon(0.10)^{l_0}\).

For a proposed run longer than \(l_0\), condition first on these \(l_0\) common signs of the first path. The two remaining starting widths are comparable by distortion, with positive lower factors depending only on the fixed experiment. The small-ball argument of AC6 with (U19) gives exponential decay in the remaining run length. Absorb the fixed initial length into the multiplicative constant, including shorter runs. If one start is empty and the other nonempty, the smaller initial width is at most \(0.51\) of the larger. In this case the derivative along the input direction of the difference of the two charts, scaled by the larger width, is bounded away from zero already at the start: the individual normalized derivatives on that direction are \((1+O(|\gamma|+\epsilon))/(2\sqrt2\epsilon)\) on the orbit. The Taylor and width-smoothing proof of (U19) now uses this direct lower bound and the uniform \(C^2\) bound at fixed strength, with no exceptional small-derivative set. This covers every initial run of the AC5 and terminal matching proofs.

### 9.5. Completion

The word count and the spectral cut in §5 use the infinite stationary charts, identical to the reference ones. Tests in a finite initial chart approach them exponentially by (U28) and the earlier contractions. The lag tests use the infinite reference law for their stationary comparisons, with the same geometric padding. The potential in the sign-change proof, after subtracting its value at the constant sequence, changes from the unperturbed expression by a remainder of Hölder norm \(O((|\gamma|+\epsilon^2)\epsilon^2)\) at the same \(r,d_*\), by analytic dependence. Its integrated cost in (U24) is at most this order times the switch frequency, and its finite-defect cost in (U25) at most this order times \(K'\). Taking \(\gamma_0\) sufficiently small preserves both strict inequalities by the lag-one gap. The constant-history exponent is still strictly below one by the same perturbation and critical centering. Limiting scenery landmarks use infinite charts, for which §9.2 gives (U17)'s separation. The proof in §6 now yields (U9) for the actual sensor. This proves Theorem UA.

### 9.6. Third harmonics on arbitrary round spheres

The same theorem holds in every fixed sphere dimension of §7 with
\[
       f_\gamma=e_1+\gamma e_3 ,
\]
where \(e_1\) is the normalized height and \(e_3\) is the normalized degree-three zonal polynomial with positive leading coefficient. Here and below all weakness thresholds may depend on the fixed dimension. We give the necessary changes to the argument.

The extra multiplication is bounded, parity reversing and has matrix bandwidth three by the original recurrence. Its only coupling from \(e_0\) is to \(e_3\). Its \(12\) entry is \(a_3\) by \(e_1 e_2=a_2e_1+a_3e_3\). Thus the leading \(02\) coefficient in §9.2 becomes \((a_2+\gamma a_3)\sqrt\sigma\) and the \(03\)-secant forcing in §9.3 becomes \(i\epsilon a_3\sqrt\zeta+O_d(\epsilon|\gamma|)\). All constants in (U29)–(U30) may depend on dimension. The first term of the \(02\) recursion still dominates because \(\sigma<1/2\) with a fixed dimension-dependent margin. The exterior contraction off that direction relative to the leading factor is at most \(0.52\) for weak parameters since \(\zeta<1/2\). In §9.4 use \(\sigma/2\) for the lower leading secant factor after decreasing both perturbations. The earlier choice of the small constants in the Fourier proof works with these margins.

In (U28) replace \(0.15\) by a fixed \(b_0\in(\sigma,1/2)\) valid near \(r=1/2\). The only extra care is the component substitution at the mesh test. Use an interval exponent \(\alpha<1\) with \(2 b_0^\alpha<1\), available by §4 after choosing \(\gamma_0\) and the strength small enough. The boundary error is \(O_{d,\epsilon,\gamma}((2b_0^\alpha)^k)\). The inverse-propagation error of order \(b_0^k\) before amplification is smaller than \(2^{-bk}\) in AC9, with \(b<1\). The rest of §9.4 is unchanged. This proves the sphere version.

For two distinct **fixed** actual charts, including those with different terminating rows, the estimates (X12) still hold with constants depending on the charts. Here is the minor additional check for their lower bound. At a first discrepancy, including one terminating history, \(|\Delta\widetilde b_2|\ge c_d\epsilon\), by the sign-split computation in §9.4 and the zero \(02\) entry at termination. The transverse-to-leading ratio enters the cone \(O_d(\epsilon)\) after the fixed further \(l_0\) common digits there, and the leading secant never vanishes. For any sufficiently long common input word first absorb its first \(l_0\) digits by restriction, leaving one of finitely many resulting pairs in that cone. In (U15) the scalar quotient now separates each such pair by a positive amount. The proof of (U21) applies to the remaining word using (U16), with fixed factors from the removed digits by distortion. The upper comparison needs only the contraction and the fractional correction and follows directly as before. This justifies all uses of the joint radial limit below, including the ordinary forecast paired with its fixed plus update.

## 10. A single measured germ reveals the sphere dimension and a non-eigenfunction sensor

Consider the preceding family of round spheres. Allow the pure height \(\gamma=0\), or \(0<|\gamma|\le\gamma_0(d)\) with the strength small as in Theorem UA and §9.6. The entropy equality is imposed at the actual heat step. Take any fixed tuple of charts of one history including at least two distinct ones. Forget their names and locations in the ambient range. Allow the full class of changes (X1) and any absolutely continuous restriction as in [Theorem XG](crossover.md).

**Theorem UI.** The function giving the mass of every sufficiently small ball at **one typical point** determines \(d,\epsilon,\gamma,r\), hence the whole sign law and its three minimum dimensions. In particular the leading information dimension one of the undistorted tuple does not set its least smooth dimension. The conclusion is a family inverse; the finite-rank construction of §8 shows why the family qualification matters.

Indeed by §9.6 the one-history moving-maximum limit (X26) applies with \(\beta=\theta\). It uses only the joint width restriction (X12), (U10) simultaneously on shifted words, width concentration and the martingale exit construction. The radial dimension gives \(1/p\) in the notation of (X1). The empirical limit at time one has the law
\[
                  \frac{c}{\sqrt p}
                       \big(\sqrt\theta\,Z+\sqrt{1-\theta}\,|Z'|\big),
       \qquad c=v/\sqrt\chi,                                   \tag{U31}
\]
for independent standard normals. Its second moment is \(c^2/p\), and its mean is \(c\sqrt{2(1-\theta)/(\pi p)}\). Both are moments of the recovered limiting distribution. This identifies \(c\) and \(\theta\) without a second calibration.

### The two-parameter Jacobian

Use \(e=\epsilon^2,\ \kappa=\kappa_d=2(d+1)/d\), \(Y(\gamma)=(a_2+\gamma a_3)^2\). The leading three-by-three minor is \(rs(1-(1+Y(\gamma))e)\) by parity. Hence
\[
       \theta=\frac1\kappa+
                \frac{\kappa-Y(\gamma)}{\kappa^2\log2}e+O_d(e^2).
                                                                    \tag{U32}
\]
The variance coefficient can be differentiated without computing all third-harmonic terms. At \(r=1/2\), with \(\sigma=s/r\) at this value, put
\[
             P_j=3r^j-Y(0)\sigma^j,\qquad
             V_0=\sum_{j\ge1}P_j^2 .
\]
The analytic expansion of \(c\) has form
\[
 c=e\sqrt{V(\gamma)/\log2}+O_d(e^2),
 \qquad V(0)=V_0,\quad
       V'(0)=-2Y'(0)\sum_{j\ge1}P_j\sigma^j .                   \tag{U33}
\]
To see this, in each exterior power the first-order transverse coefficients of one symmetric letter are propagated by the diagonal ratios and contracted back by the same coefficients. Thus their contribution at lag \(j\) is a sum of **squares** of the corresponding matrix entries times fixed powers of the ratios. In the first power the original coupling to \(e_1\) is unchanged, and all new terms cost \(O(\gamma^2)\). In the second power the original \(02\) coupling has square \(Y(\gamma)\sigma\), while every other new coupling again costs \(O(\gamma^2)\). These remainders have uniformly summable lag coefficients by the fixed gaps. The pressure Hessian at the fair law is the sum of squares of the lag coefficients in the centered difference, proving (U33).

After shrinking the strength and harmonic windows, (U32) distinguishes \(d\) by the disjoint intervals in §8. For this fixed \(d\) consider the analytic map
\[
                    (e,\gamma)\longmapsto
                  \left(c,\frac{\theta-1/\kappa}{c}\right),
\]
with the quotients extended at \(e=0\) by (U32)–(U33). Its first row at the origin is \((\sqrt{V_0/\log2},0)\). The logarithmic derivative of the second component in \(\gamma\) at the origin equals
\[
     Y'(0)\left(
        -\frac{1}{\kappa-Y(0)}+
                \frac{\sum_jP_j\sigma^j}{\sum_jP_j^2}
            \right)<0 .
\]
Indeed \(Y'(0)=2a_2 a_3>0\), all \(P_j>0\), and the ratio is at most
\[
         \max_{j\ge1}\frac{\sigma^j}{P_j}
                  =\frac{1}{3r/\sigma-Y(0)}
                  <\frac1{\kappa-Y(0)}.
\]
The strict inequality follows from \(3r/\sigma=3\cdot2^{2/d}>2+2/d\). Therefore the inverse function theorem gives injectivity of the map on a common neighborhood of \((0,0)\) at that dimension. The analytic parameter calculation is valid there even where the angular lower bound was not asserted. Restricting to the proven sensor class gives the inverse in Theorem UI, including the sign of \(\gamma\).

### The dimensions for the perturbed sensor

At sufficiently small \(|\gamma|\) the mark \(e_1+\gamma e_3\) is strictly increasing in the height, with derivative bounded away from zero on the whole interval. The least smooth dimension is still \(d\). To see it, the positive-gap Gram correspondence at one fixed tick transfers the mark multiplication and the spectral step on the reached sector, by [the single-tick argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-height.md). On any smooth competitor the mark has the same interval of values by its moments, continuity and full support. Recover the height multiplication by uniform polynomial approximation to the smooth inverse on that interval. This is a smooth function on the competitor. Functional calculus of the positive heat step recovers its generator and the gradient identity from the height and its square. The rank-\(d\) pole argument of §7 applies. This smooth functional calculus is not used as a measured operation in the discrete lower bound.

The radial basis has bounded bandwidth three for the given multiplication. The compact quotient has a strictly positive continuous heat kernel. Hence [the directed construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) and [the reversible spectral construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) give upper dimensions one and two, respectively, including positive site likelihoods by the small perturbation of the observed cubature values. For the latter one may include all radial degrees through three before taking the indicated linear combination. The sector has a simple polynomial energy list and sup norms of polynomial growth, so the same construction on the interval with radial probability meets the heat and tail hypotheses. Alternatively include the full finite radial band for either construction at the outset. A finite state space is impossible by the infinite-dimensional polynomial argument of §7.

For sharpness of the reversible lower bound at one tick we give a selector using only the measured cubic height. Multiplication has shifts in \(\{\pm1,\pm3\}\) by parity. Every \(+1\) coefficient is nonzero: the unperturbed Jacobi entries have positive infimum at fixed \(d\), while the perturbation is bounded in norm by \(|\gamma|\|e_3\|_\infty\). One can prepare any fixed degree \(p\) from the constant with cost \(O_d(p+1)\) in positive-step words, projecting at each step on at most four possible energies by a polynomial with no constant term. Thus column growth is at least linear.

Fix an integer \(b\ge2\), put \(q=e^{-2\tau}\), \(\eta=(d-1)/2\). After preparing a degree \(p\) to be specified, use \(b\) measured multiplications. Along a path starting this run at an unknown degree \(n\), let \(H_i\) be the one-tick multiplier at its \(i\)-th visited degree including \(H_0\). If the successive shifts are \(d_i\), the ratios satisfy
\[
      R_i=H_i/H_{i-1}=q^{d_i n+c_i},\qquad
      c_i=d_i\left(\eta+\sum_{j<i}d_j\right)+d_i^2/2 .
\]
The target has every \(d_i=1\) and \(n=p\). For each nonconstant shift vector take an integer vector \(e\) orthogonal to it but not to the all-ones vector. Multiply by the mask \(\prod R_i^{e_i}-q^{\sum e_i c_i}\), which kills that path and is nonzero on the target for all but one possible \(p\). Avoid the finitely many excluded values by choosing a positive integer \(p\). The constant \(\pm3\) paths are killed by \(R_2/R_1-q^9\), nonzero on target. Only the constant \(\pm1\) paths remain; on them \(R_i=R_1 q^{i-1}\). The target \(R_1=q^{p+\eta+1/2}\) forces the positive orientation and \(n=p\).

For original inputs through degree \(M'\), the preparation shifts by at most a constant \(C_b\) depending only on this fixed construction. Thus the possible \(R_1\)'s on the remaining paths form a list of at most \(2(M'+C_b+1)\) numbers. Interpolate to retain only the target. A monomial \(R_1^{bu+r}\), \(0\le r<b\), is a fixed nonzero scalar multiple of
\[
                   (H_b/H_0)^u(H_r/H_0)
\]
on these paths. This follows by multiplying the first \(b\) ratios and the first \(r\) ratios. Hence the full Laurent mask can be implemented by positive waits of cost \(O(M'/b)+O_b(1)\) with the first constant independent of \(b\). Indeed clear the common negative powers and leave at least one positive wait in every slot. The common multiplier is nonzero on target.

Any surviving original degree is at most \(p+C_b\), so a fixed initial heat polynomial kills all positive such degrees and preserves the constant. The resulting operator \(U\) takes \(1\) to a nonzero multiple of the target terminal degree and kills every positive degree through \(M'\). The vector \(U^*U1\) is supported on a fixed finite list for fixed \(b\), since the number of measured multiplications stays fixed. For large \(M'\), \(U^*U/\|U1\|^2\) is therefore the exact constant selector on the tested degrees. Taking \(b\) successively larger gives \(o(M')\) cost. The products of a length-\(s\) word with a reversed one on the constant are supported through degree \(6s\). The nested-span packing proof of [CC §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md) now rules out a reversible line realization by the linear column growth. Thus the minimum dimensions in Theorem UI are \(d\) smooth, one directed and two reversible, with fixed positive spacing and a finite jump cap.
