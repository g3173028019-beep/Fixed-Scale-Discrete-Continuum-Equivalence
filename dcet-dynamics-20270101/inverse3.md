# Undoing an unknown weighting and an unknown sampling stride

A single open arc of a binary distribution graph can determine the original manifold, the probe, the weighting, the two strengths and the integer sampling stride. The graph may be known only up to a local \(C^1\) change of plane coordinates. In the affine experiment of [I5](inverse.md), **neither the numerical baseline nor the stride has to be supplied**. There is one unavoidable continuous ambiguity. Multiplying the metric tensor and the time per tick by the same positive constant changes no heat operator.

The argument separates two inverse problems. The high-frequency part of the logarithm of a weighted heat step still measures the original metric in sampling units. Once that metric is known, the exact operator distinguishes a sandwich by a nonconstant multiplier from every different positive power of another such sandwich. Both statements survive a possible change of the volume density in a competing realization.

## 1. Model and result

Let \(X\) be a closed connected smooth Riemannian manifold of positive dimension with metric \(g\), normalized volume \(\mu\), and nonnegative Laplacian \(L_g\). Use an arbitrary step \(t>0\), an integer stride \(N\ge1\), a smooth positive weight \(a\) normalized by \(\int a\,d\mu=1\), and a smooth nonconstant probability \(0<p<1\). This includes the ordinary experiment \(a=1\) and the affine weighting
\[
  a=1+\eta f,\qquad ap=\beta a+\delta f,\qquad
  \int f\,d\mu=0,\quad \|f\|_2=1,\quad
  0<\beta<1,\quad \eta,\delta>0 .                                \tag{U1}
\]
Here the only size restrictions are positivity of the weights and likelihoods. At each original tick apply weight \(a\), replacing it at selected readings by \(ap\) or \(a(1-p)\). Normalize by the unobserved total weight in stationary buffers, with consecutive read opportunities \(N\) ticks apart. As shown in [I5](inverse.md), put
\[
 A=M_{\sqrt a}e^{-tL_g}M_{\sqrt a},\quad
 \rho=\|A\|,\quad Au=\rho u,\quad u>0,\quad\|u\|_2=1,
 \qquad \nu=u^2\mu .
\]
Writing \(J:L^2(\nu)\to L^2(\mu)\) for multiplication by \(u\), the resulting process is the stationary binary readout \(p\) of
\[
          T=J^{-1}(A/\rho)^N J .                                \tag{U2}
\]
Thus the experiment has a single calibrated word law even though the hidden weights, stride and baseline are unknown. Formula (U1) alone requires just one affine factor at each original tick. More general weights define a larger mathematical comparison class without that requirement.

Call \(p\) separating if \(p,\Gamma_g(p,p),\Gamma_g(p,\Gamma_g(p,p)),\ldots\) distinguish points, with \(\Gamma_g(v,w)=\langle\nabla v,\nabla w\rangle_g\). For (U1) this is equivalent to the same property for \(f\). Indeed, for \(p=F(f)\) the \(j\)-th iterated function has leading term \(F'(f)^{j+1}h_j(f)\) for \(j\ge1\), plus an expression in the preceding functions. This follows by differentiating along \(\nabla p\), and \(F'=\delta/a^2>0\). The generic finite-band statement of [I2](inverse.md) therefore applies to \(f\).

**Theorem U.** Assume the sensor on \(X\) separates. Compare with a second experiment of the class above on \(Y\), using primes for its data. Assume either that \(p'\) separates or that \(a'\) is a function of \(p'\). The latter includes every ordinary or affine experiment regardless of the competing sensor. More generally it suffices that the vector \(a'\) belongs to the reached space of \(T',M_{p'},1\). Set
\[
             g_*=\frac{g}{Nt},\qquad g'_*=\frac{g'}{N't'} .
\]
The stationary laws coincide if and only if the following conditions hold.

1. There is a smooth surjective Riemannian submersion \(\pi:(Y,g'_*)\to(X,g_*)\) preserving normalized volume and intertwining the Laplacians on pullbacks.
2. \(p'=p\circ\pi,\ a'=a\circ\pi\).
3. If \(a\) is nonconstant, \(N'=N\). If \(a=1\), the strides need not agree.

In particular, two separating experiments have isometric minimal manifolds in these units. In (U1) the baseline \(\beta\), the two strengths \(\eta,\delta\), and the normalized sensor \(f\) on the minimal manifold are determined. A nonconstant weighting cannot masquerade as an ordinary fixed-time heat observation even via an arbitrary smooth nonseparating sensor.

Equivalently, one may supply **any nontrivial open arc** of the graph of the distribution function of the dyadic bit history, up to ambient local \(C^1\) equivalence. In this statement allow global bit exchange in condition 2. Ordinary experiments retain this exchange ambiguity. In the nontrivial affine class (U1), the required positive correlation of \(p\) with \(a\) fixes the orientation too. The result concerns a distribution graph on the history coordinate, distinct from the real set of first forecasts considered in [A1](affine.md).

## 2. The metric from a logarithm with no calibration

Use a closed manifold with nonnegative Laplacian \(L\). Let \(M\) be multiplication by a strictly positive smooth function and assume \(B=M e^{-L}M\) has norm at most one. Put \(H=-\log B\) by spectral calculus. All operators are on normalized volume. Write \(P,Q\) for the spectral projections of \(L,H\), respectively, with the interval indicated by a subscript.

**Lemma U2.** For every \(\epsilon>0\) there is \(C_\epsilon<\infty\) such that in quadratic form sense
\[
       H\le(1+\epsilon)L+C_\epsilon I,\qquad
       L\le(1+\epsilon)H+C_\epsilon I.                           \tag{U3}
\]
Moreover \(H\) and \(L\) have the same domains of all positive powers.

**Proof.** First, for any smooth multiplier \(F\), \(0<c_1<c_2\) and integer \(k\ge1\),
\[
          \|P_{>c_2 R} F P_{\le c_1R}\|
                     \le C_{k,c_1,c_2,F} R^{-k/2}\qquad (R\ge1).
 \tag{U4}
\]
Indeed \(\operatorname{ad}_L^k(F)\) has differential order at most \(k\), since each commutator with the scalar Laplacian raises the order by at most one. On the low space its norm is \(O(R^{k/2})\) by elliptic estimates. Inverting each commutator across the spectral gap costs at most \(((c_2-c_1)R)^{-1}\). Explicitly, for a high-to-low spectral split with \(D_{\rm hi}\ge b,\ D_{\rm lo}\le a<b\), the solution to \(D_{\rm hi}X-XD_{\rm lo}=Y\) from low to high is
\[
                  X=\int_0^\infty e^{-sD_{\rm hi}}Y e^{sD_{\rm lo}}\,ds .
\]
Its norm is at most \(\|Y\|/(b-a)\). The identity follows by differentiation, or on individual spectral vectors. This proves (U4).

Fix \(0<\zeta<1/2\). Directly from \(B=M e^{-L}M\),
\[
 \|Q_{>R}M P_{\le (1-\zeta)R}\|\le e^{-\zeta R/2},\qquad
 \|P_{>R} M^{-1}Q_{\le (1-\zeta)R}\|\le e^{-\zeta R/2}.
\]
For the first estimate compress \(B\) to \(Q_{>R}\), where its norm is at most \(e^{-R}\), and retain the low part of \(e^{-L}\), which is at least \(e^{-(1-\zeta)R}\) there on the indicated low space. The second estimate uses \(e^{-L}=M^{-1}B M^{-1}\).

Insert \(M M^{-1}\) with a split by \(P_{\le(1-\zeta)R}\) and its complement. Using (U4) on \(M^{-1}\) for the first product below and on \(M\) for the second gives, for any \(D>0\),
\[
       \|Q_{>R}P_{\le(1-2\zeta)R}\|
       +\|P_{>R}Q_{\le(1-2\zeta)R}\|\le C_{\zeta,D}R^{-D}.       \tag{U5}
\]
For example the low intermediate piece in the first term uses the exponential estimate, and the high intermediate piece uses (U4). For the second term the low intermediate piece uses (U4) and the high piece uses the reverse exponential estimate with a gap of \(\zeta R\).

Thus \(\|Q_{>R}v\|\le\|P_{>(1-2\zeta)R}v\|+C_{\zeta,D}R^{-D}\|v\|\), and conversely. Square using the factor \(1+\zeta\) on the first summand. Integrating against \(sR^{s-1}\,dR\) for any \(s>0\), with \(2D>s\) and a trivial bound below one, compares the quadratic forms of \(H^s,L^s\) with leading factor \((1+\zeta)/(1-2\zeta)^s\) and an additive bounded term. This proves the domain statement and, at \(s=1\) with small \(\zeta\), (U3).

**Recovering multiplication by gradient products.** Return to (U2), and let \(H_T=-\log T\). Applying U2 to \(L=tL_g\), \(M=M_{\sqrt{a/\rho}}\), then multiplying by \(N\) and undoing \(J\), gives
\[
 \lim_{n\to\infty} n^{-2}\| H_T^{1/2} e^{in M_h}v\|_{L^2(\nu)}^2
             =\int_X |v|^2\,\Gamma_{g_*}(h,h)\,d\nu              \tag{U6}
\]
for real smooth \(h\) and every form-domain vector \(v\). Indeed \(L_{g_*}=Nt L_g\), and in the ordinary Dirichlet integral of \(e^{inh}u v\) the quadratic term in \(n\) is the right-hand side. The other terms grow at most linearly. Apply (U3) in both directions and let \(\epsilon\downarrow0\). We complexify the real spaces for this test. The phase index \(n\) changes no heat time. Also \(\bigcap_{k\ge1}\operatorname{Dom} H_T^k=C^\infty(X)\), because \(u\) is smooth strictly positive and U2 identifies these domains with the ordinary elliptic ones.

The [quantitative estimate (V1)](review-U.md) sharpens (U6) to an error \(O_{h,v}(n^{-1})\). Splitting into unit intervals for \(\sqrt H,\sqrt L\) in U2 gives rapidly decreasing overlap norms in the difference of interval indices. In particular \(\sqrt H-\sqrt L\) is bounded on \(L^2\). The norm of the unperturbed square root on \(e^{inh}uv\) is \(O_{h,v}(1+n)\), giving the claimed rate after squaring. This is convergence of the phase test at one fixed experiment.

The law gives the unit, \(T\) and \(M_p\) on the reached space \(W\) by the positive-gap Gram proof in [I1](inverse.md). Here \(T\) is self-adjoint and injective. If \(W\) reduces \(M_h\), then \(W\) reduces the multiplier in (U6). Indeed \(W\) reduces \(H_T\), and the polarized form on the left has zero cross terms between \(W\) and \(W^\perp\). The form domain is dense in both summands. The same limit also intertwines on two reached spaces with identical data. Polarize in \(h\) as well to get every \(\Gamma_{g_*}(h,k)\) from the corresponding multipliers. Starting with \(p\), this recovers the separating list of §1. Its polynomials acting on the unit are dense by Stone–Weierstrass and full support of \(\nu\), so \(W_X=L^2(\nu)\).

## 3. The hidden part of a competing realization

Suppose the two laws agree. As in [I1](inverse.md), the joint images of the gradient lists on \(X,Y\) coincide because all their polynomial moments agree and the driven measures have full support. The separating list on \(X\) therefore gives a unique continuous surjection \(\pi:Y\to X\), with \(\pi_*\nu'=\nu\) and \(p'=p\circ\pi\). The reached isometry \(U\) is pullback by \(\pi\). The smooth-vector characterization following (U6) makes \(\pi\) smooth by testing cutoff coordinate functions. For every smooth \(h\) on \(X\), multiplication by \(h\circ\pi\) preserves the pullback space and intertwines \(M_h\). Applying (U6) to these multipliers shows that \(d\pi^*\) is isometric on cotangent spaces for the effective metrics. Thus \(\pi\) is a Riemannian submersion.

At this stage it is the **driven** measure that is preserved. We must still rule out a nonconstant density for \(\pi_*\mu'\). The vector \(a'\) belongs to \(W_Y\) automatically if \(p'\) separates by the proof of §2, or if \(a'\) is a measurable function of \(p'\) by bounded functional calculus. In general the reached-space condition implies \(a'=a_0\circ\pi\) with \(a_0\) smooth on \(X\), by smooth-vector intertwining and continuity. Consequently \(W_Y=U L^2(\nu)\) reduces multiplication by \((a')^{-1/2}\) as well as the positive \(N'\)-th root of \(T'\). Formula (U2) then shows that it reduces
\[
                        (J')^{-1}e^{-t'L_{g'}}J' .
\]
The unit top eigenvector \(1/u'\) of this last operator has positive inner product with the unit in \(W_Y\). The top eigenvalue is simple, so \(1/u'\in W_Y\). Smooth-vector intertwining gives \(u'=u_0\circ\pi\) for a smooth positive \(u_0\) on \(X\). In particular
\[
          \pi_*\mu'=\omega\mu,\qquad \omega=(u/u_0)^2>0 .
\]
The ordinary pullback space \(J'W_Y\) reduces the heat step and hence the effective Laplacian on \(Y\). On \(L^2(X,\omega\mu)\) the induced Laplacian is
\[
   L_\omega h=L_*h-\Gamma_{g_*}(\log\omega,h),\qquad L_*=L_{g_*}.
\]
This follows by testing the Dirichlet form against smooth pullbacks, using the submersion and integrating by parts. Conjugating by \(\sqrt\omega\) gives \(L_*+V\) on \(L^2(\mu)\), with
\[
                     V=-\frac{L_*\sqrt\omega}{\sqrt\omega}.
\]
These identities on smooth functions determine the self-adjoint operators, since the smooth domain is a core for the elliptic operator with smooth bounded potential. Equivalently, the restriction is a self-adjoint extension of this essentially self-adjoint expression.

On the common \(L^2(\mu)\) representation the identical driven step is therefore
\[
       ( M_1 e^{-L_*/N} M_1)^N
          =( M_2 e^{-(L_*+V)/N'} M_2)^{N'},\qquad
       M_1=M_{\sqrt{a/\rho}},\quad M_2=M_{\sqrt{a_0/\rho'}} .
 \tag{U7}
\]
Indeed multiplication by \(\sqrt\omega\) on the quotient sends the driven unit \(u_0\) to \(u\), just as \(J\) does. Both generators in (U7) are nonnegative with bottom eigenvalue zero. The next lemma resolves the remaining ambiguity.

## 4. Rigidity of weighted powers of a heat operator

**Lemma U4.** On a closed connected manifold suppose \(L_0,L_1\) are the same Laplacian plus possibly different smooth real potentials, both having bottom eigenvalue zero. Let \(M_0,M_1\) be positive smooth invertible multipliers, and \(n_0,n_1\) positive integers. If
\[
   (M_0 e^{-L_0/n_0} M_0)^{n_0}
            =(M_1 e^{-L_1/n_1} M_1)^{n_1}
\]
has norm one, then \(L_0=L_1,\ M_0=M_1\), and either \(n_0=n_1\) or the multipliers are both the identity.

**A fractional power comparison.** Relabel so \(n_0\le n_1\), and set \(K=e^{-L_0/n_0}\), \(B=M_0 K M_0\), \(\tau=n_0/n_1\), \(s=1/n_1\). Taking the positive root gives \(B^\tau=M_1 e^{-sL_1}M_1\). For a bounded positive operator \(K\) and invertible positive multiplier \(M\),
\[
         (M K M)^\tau\asymp M K^\tau M,\qquad 0<\tau\le1,         \tag{U8}
\]
where \(\asymp\) denotes two-sided quadratic-form comparison by positive constants. At \(\tau=1\) this is equality. For \(0<\tau<1\), first take a positive contraction \(C\) and the isometry \(W=(C,(I-C^2)^{1/2})^{\mathsf T}\). For \(D=K\oplus0\), the variational formula for the inverse of a strictly positive operator gives
\((W^*(D+v)W)^{-1}\le W^*(D+v)^{-1}W\) for \(v>0\), by restricting the supremum to the range of \(W\). Subtract \(v\) times this inequality from the identity. Integration against \(v^{\tau-1}\,dv\), using \(\int_0^\infty v^{\tau-1} x/(x+v)\,dv=c_\tau x^\tau\), gives \((C K C)^\tau\ge C K^\tau C\). Scale \(M\) down to a contraction and apply the resulting lower bound also to \(M^{-1}(M K M)M^{-1}\). This proves (U8).

Since multipliers commute, with \(h=M_0/M_1\) denoting the positive ratio function we have
\[
                    M_h e^{-sL_0} M_h\asymp e^{-s L_1}.           \tag{U9}
\]

**The multiplier ratio is constant.** Write \(P,Q\) for the spectral projections of \(L_0,L_1\). Compressing the upper bound in (U9) to \(Q_{\ge b}\) and retaining \(P_{\le a}\) in \(e^{-sL_0}\) shows that for \(b>a\)
\[
               \|Q_{\ge b}M_hP_{\le a}\|
                             \le C e^{-s(b-a)/2}.
\]
Let \(c=(a+b)/2\). The between-operator estimate
\(\|P_{\ge b}Q_{\le c}\|\le \|L_0-L_1\|/(b-c)\) follows from the integral in U2 applied to the block of the identity between the two operators. Here the difference of the two generators is bounded. Inserting \(Q_{\le c}+Q_{>c}\) gives
\[
               \|P_{\ge b}M_hP_{\le a}\|\le C/(1+b-a).           \tag{U10}
\]
The adjoint gives the opposite direction.

For clarity, (U10) gives the logarithmic bound
\[
     \|P_{[0,R)}[L_0,M_h]P_{[0,R)}\|\le C\log(2+R).
 \tag{U11}
\]
Enlarge \(R\) to a power of two. At scale \(D=2^j\ge1\), partition the spectrum below this cutoff into intervals \([kD,(k+1)D)\). Assign each pair of unit intervals with nonadjacent indices to the *largest* scale where their enclosing interval indices differ by at least two. At that scale the enclosing indices differ by two or three and the two parents are adjacent. This assignment uses entire rectangular blocks. Their spectral gap is at least \(D\), so (U10) bounds each multiplier block by \(C/D\). For its commutator block, subtract the same scalar from \(L_0\) on both sides, choosing an endpoint of the combined intervals. Each remaining spectral norm is at most \(4D\), giving \(O(1)\) per commutator block. There are at most four partners in each row and column at a given scale, so the operator norm per scale is bounded. Unit intervals with equal or adjacent indices cost \(O(1)\) by the same scalar subtraction and boundedness of \(M_h\). Summing over scales proves (U11).

If \(h\) were nonconstant, take \(v_j=\chi e^{ijh}\) for a real smooth nonzero cutoff where \(\nabla h\ne0\). Then
\[
         \langle v_j,[L_0,M_h]v_j\rangle
                     =-2ij\int\chi^2|\nabla h|^2\,d\mu .
\]
The real terms cancel by integration by parts, and the potential commutes with the multiplier. Truncation at \(R=j^4\) changes this by \(O(j^{-1})\). Indeed \(\|(1+L_0)v_j\|=O(j^2)\), so the discarded part has \(L^2\) norm \(O(j^{-2})\). Both the full and retained vectors have \(H^1\) norm \(O(j)\). By skew symmetry each error term pairs the discarded vector against the first-order commutator applied to one of those two vectors. This contradicts (U11). Hence \(h\) is constant.

**The potential difference is constant.** Now \(e^{-sL_0}\asymp e^{-sL_1}\). Applying the gap estimate in both directions to unit spectral intervals \(P_j,Q_k\) gives
\[
                 \|Q_k P_j\|\le C e^{-s|k-j|/2}
\]
after adjustment by a constant. Put \(V=L_1-L_0\). In \(Q_k V P_j\), subtracting the same scalar from the two generators on the sides of \(Q_k P_j\) bounds this block by \(C(1+|k-j|)e^{-s|k-j|/2}\). Repeating for \(Q_k(L_1V-VL_0)P_j\) gives the bound with a squared polynomial factor. Summability in the index difference implies a bounded operator, first on finite spectral sums. But
\[
                        L_1 V - V L_0=[L_0,V]+V^2 .
\]
Spectral truncations of a smooth input for \(L_0\) converge in \(H^1\), so the bounded extension agrees with this first-order expression on every smooth input. Thus the commutator with the smooth potential difference is bounded, impossible for a nonconstant function by the same oscillatory test. The two bottom eigenvalues are zero, so \(V=0\).

**Strictness for different strides.** Write \(M_1=cM_0\), \(c>0\). If \(\tau=1\), equality of the sandwiched operators forces \(c=1\). If \(0<\tau<1\), we have \(B=M_0KM_0\), \(B^\tau=c^2 M_0 K^\tau M_0\). By polar decomposition there are unitaries \(U_0,U_1\) with
\[
          M_0 K^{1/2}=B^{1/2}U_0,\qquad
          cM_0 K^{\tau/2}=B^{\tau/2}U_1 .
\]
The polar factors are unitary because both products are injective with dense range. Multiply the second equality on the right by \(K^{(1-\tau)/2}\), use the first, and cancel the injective \(B^{\tau/2}\). This gives
\[
     U_1 K^{(1-\tau)/2}=c B^{(1-\tau)/2}U_0,\qquad
     K^{1-\tau}=c^2 U_0^* B^{1-\tau} U_0 .
\]
Taking norms gives \(c=1\), then the positive root gives \(K=U_0^* B U_0= K^{1/2} M_0^2 K^{1/2}\). Density of the range of \(K^{1/2}\) forces \(M_0^2=I\). This proves U4. No unbounded inverse of a heat step has been applied to a trial vector.

## 5. Finishing the inverse and locating the unavoidable ambiguity

Apply U4 to (U7). The potential vanishes, hence \(\sqrt\omega\) is harmonic and constant on the connected manifold. Normalization gives \(\omega=1\). The induced Laplacian is the ordinary \(L_*\), proving the full submersion assertion. Equality of the two multipliers gives \(a/\rho=a_0/\rho'\). Both weights have normalized integral one now that \(\pi\) preserves volume. Thus \(a=a_0,\ \rho=\rho'\), and unequal strides force constant weight. Conversely the stated submersion intertwines the effective heat semigroups on pullbacks. For equal strides it intertwines each weighted step, and the strictly positive lifted Perron vector is the top one. For constant weights the driven step is simply effective unit-time heat. This proves the converse of U.

In the separating realization there is also a direct prescription for finding the stride. The recovered multiplication algebra, the smooth vectors and (U6) give the effective metric, hence its normalized volume. The driven unit state gives \(\nu\), so \(u=\sqrt{d\nu/d\mu}\) and \(J\) are determined. For each positive integer \(n\), put \(D_n=(J T J^{-1})^{1/n}\), \(K_n=e^{-L_*/n}\). A possible multiplier must equal
\[
                    m_n(x)=\sqrt{D_n(x,x)/K_n(x,x)}
\]
in integral kernels for \(\mu\), and must satisfy \(D_n=M_{m_n} K_n M_{m_n}\) on the whole space. Indeed these kernels are smooth. For \(D_n\) the exponential of the log generator maps into every Sobolev space by U2. More explicitly the form and domain comparisons bound Sobolev norms of its underlying generator's eigenvectors polynomially in their eigenvalues, and (U3) gives polynomial eigenvalue counts by the variational principle. Thus the kernel series and all its derivatives converge. The top eigenfunction \(u>0\) gives strictly positive diagonal. The true integer passes the test, uniquely for nonconstant weight, and \(a=m_n^2/\int m_n^2\,d\mu\).

For (U1) one now has
\[
   \eta=\|a-1\|_{L^2(\mu)},\quad f=(a-1)/\eta,\quad
   \beta=\int ap\,d\mu,\quad
   \delta=\int f\,a(p-\beta)\,d\mu .
\]
If the binary names were unknown, exactly one orientation gives \(\delta>0\), because \(p\) is a strictly increasing function of \(a\) in this model. This identifies all the numerical calibrations except the common length-time scale. The equivalence \((g,t)\mapsto(cg,ct)\) is exact. If actual volume \(V\) is independently known, then \(Nt=(V/\operatorname{Vol}_{g_*} X)^{2/d}\), so the original time per tick follows in the nonconstant case. Normalized probability volume alone supplies no such \(V\).

## 6. One open distribution arc and the scope of the result

The [local graph theorem GL](arc.md) applies also to the driven law (U2). Its step is compact, self-adjoint, positive semidefinite, injective and has a strictly positive smooth kernel on the compact manifold. It is mixing, and positive likelihoods and the kernel bounds give the same continuous positive reverse conditional probabilities as in GL. Infinite memory follows from the reached Gram argument: the reached space contains every polynomial in the nonconstant continuous \(p\), hence has infinite dimension. An order-\(k\) Markov law would instead have finite rank across a central blank. Its one-step covariance is strictly positive.

One adjustment to the rotation argument of GL is worth making explicit. No positivity-preserving square root of the driven step needs to be assumed. Let \(p_1=p,\ p_0=1-p\) and
\[
        X_i=T^{1/2}M_{\sqrt{p_i}},\qquad B_i=X_i X_i^*,\qquad
        C_i=X_i^*X_i=M_{\sqrt{p_i}}T M_{\sqrt{p_i}} .
\]
The strictly positive kernel of \(C_i\) gives a simple unit top vector \(v_i>0\). Hence \(B_i\) has the same simple top eigenvalue and its top vector is proportional to \(X_i v_i\), which has positive pairing with \(1\) since \(T^{1/2}1=1\). The two top lines cannot agree. Otherwise the common line is an eigenline of \(B_0+B_1=T\) with nonzero constant pairing, hence the constant line. Then \(T^{1/2}p_i\) is constant, contradicting injectivity and nonconstancy. These are exactly the spectral facts needed for the strict switching bound of GL §4. Its proof of the absence of rotation symmetries and its local conjugacy argument now give the word law up to complement. This proves the open-arc version of Theorem U.

In fact the same proof verifies the hypotheses used in [GM1–GM2](germ.md). Exponential forgetting yields summable log variations and the quasi-Bernoulli estimate, and we have just verified mixing, trivial rotation group and infinite memory. Thus a bi-Lipschitz correspondence of open arcs with one invertible **strict** differential in the two-point sense of (Gm4) also suffices in Theorem U. This extension requires no differentiability at points typical for the singular Stieltjes measure.

The same unweighting also strengthens [A1](affine.md) once that theorem has recovered the word law from the affine shape of a first-forecast support. Its small-width, range and genericity assumptions still apply at the shape-to-law step. The numerical \(\beta,N\) need no longer be public in the subsequent law-to-manifold step.

The reached-space restriction on the competing weight matters for a nonseparating realization. Even without it the first paragraph of §3 still forces the effective Riemannian submersion, the pulled-back sensor and agreement of driven measures. But if an unobserved product factor has its own positive nonconstant normalized weight \(b\), the product weight \(a(x)b(y)\) drives a tensor product of chains while \(p(x)\) gives the very same observed law. Its extra weight is invisible. All scalar sensors in the ordinary unweighted class, and all positive affine experiments of (U1), are covered even when the competing sensor is unknown and fails to separate.

## 7. Finite observation order without the calibrations

**Corollary U7.** In (U1), take a generic smooth centered unit \(f\) at a fixed positive heat step and a sufficiently small positive tilt outside a countable set, as in [J7](inverse2.md). Every finite stride and every baseline and strength giving strictly positive likelihoods have the following property. Record only the probability of \(q\) pluses at successive gaps \(m,m^2,\ldots,m^{q-1}\) on any unbounded set of positive integers \(m\). Then \(q=5\) suffices for the full inverse among such experiments. For \(q=6\) the conclusions of U hold against every competitor allowed there. Neither experiment has to supply its stride, weight or numerical baseline.

Indeed the depth-two span in [J2](inverse2.md) remains full under the tilt and stride by the analytic projection proof of J7, and is unchanged by any nonconstant affine rescaling of \(f/a\). The driven step has strictly positive eigenvalues, simple constant and finite trace. Thus the proof of [J3](inverse2.md) applies with the energies now equal to the negative logs of these eigenvalues. It recovers all positive-gap probabilities through the indicated order. The five- and six-observation Gram arguments in §1 of that note give all word laws in their respective classes. Apply U to those laws. This conclusion uses a generic smooth probe with unrestricted spectral support. The open-arc inverse needs only separation and therefore also applies to generic sufficiently high finite-band probes.

The same calibrations can be omitted if using the five or six **derivatives** of periodic dimensions under the separate weak-readout and simple-mode conditions of [J6–J7](inverse2.md). In that setting the two limiting local dimensions at the fixed points, \(d_+,d_-\), equal \(-\log\beta_s/|\log r|\). The unique positive solution of
\[
                      e^{-\ell d_+}+e^{-\ell d_-}=1
\]
recovers \(|\log r|\) and the two baseline probabilities. The larger baseline orients the symbols under the convention \(\beta>1/2\). J6 now yields the moments of the driven probe through the required order. The same Gram argument restores the entire law of a common sufficiently weak hypothetical positive readout. Theorem U determines the missing stride and original weighting. As in J7, this version uses every period and Taylor coefficients in a specified readout parameter.
