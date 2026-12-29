# Two clocks in dimension four force large microscopic eigenfunction amplitudes

## 1. A sharp conditional threshold and an unconditional escape statement

Use any smooth four-manifold with the growing output tests (MA3) of [MA](lead_mixed.md), and a normalized positive-energy eigenprobe \(f\) whose square is cyclic. These hypotheses hold on a residual subset of a nonempty full open set of smooth metrics on \(\mathbb T^4\) for the first positive eigenfunction. In invoking MA take its admissible auxiliary rank three to obtain the metric property (MA3). **No rank-three data are required of the comparison.** The output tests are statements about the smooth Laplacian and its eigenfunctions, independent of the particular time list being tested.

Let \(L\phi_i=\lambda_i\phi_i\) be its real orthonormal eigenbasis on probability volume, starting with \(\phi_0=1\). Suppose that at a finite list of positive times of rational rank two a stationary reversible atomic model reproduces all stationary words through five insertions with one common bounded probe \(g\) satisfying the prescribed eigenprobe equations. Require a gap \(\sup\sigma(P_t|_{1^\perp})<1\) for at least one of the listed steps. These assumptions follow from the corresponding complete-band comparison. Let \(\pi\) be the positive stationary law, \(U\) the unique isometry determined by the paired observations as in Section 2, and \(B_D(o)\) a ball in the union of the step support graphs. All gaps may be arbitrary nonempty compositions in the time list. No hidden commutation is assumed.

**Theorem TE.** Suppose \(|B_D(o)|\le C(1+D)^n\) at a single center, where \(n>2\). Put
\[
                             \zeta=\frac{2}{n-2}.
\]
For every fixed \(0<\delta<1\) there are \(a_\delta,c_\delta>0\) and arbitrarily large energy cuts \(X\) such that, among all the indices \(0<\lambda_i<X\), at least the fraction \(1-\delta\) satisfies
\[
       \left\|\mathbf1_{B_{\lfloor a_\delta X^\zeta\rfloor}(o)^c}
                             \, g\, U\phi_i\right\|_2
                                      \ge e^{-c_\delta X^{1/4}} . \tag{T1}
\]
At these cuts the same indices satisfy, for each fixed \(p>2\) including \(p=\infty\) and all sufficiently large cuts,
\[
        \|U\phi_i\|_{L^p(\pi)}\ge \exp(c_{\delta,p}X^\zeta)
                                                       \tag{T2}
\]
provided \(\zeta>1/4\). In particular for \(n=3\) the cost in the logarithm is at least quadratic in the energy, uniformly on arbitrarily large fractions of the low positive spectrum along this sequence. Infinite \(L^p\) norms are allowed. For a fixed \(n\) the argument works also with a slower growth rate of the window error exponent, as discussed below.

**Consequence TE3.** In dimension four at two independent times, impose just the additional condition that for some \(p>2\)
\[
        \log^+\|U\phi_i\|_{L^p(\pi)}=o(\lambda_i^2)
                      \qquad(i\to\infty).                       \tag{T3}
\]
It suffices that (T3) hold on a set of indices of positive lower density. Then \(n\ge4\) is necessary for the above targets. The same obstruction holds if \(|B_D(o)|=O(D^3)\). In particular a single bounded map \(Ue^{-sL}:L^2\to L^p(\pi)\) for some \(s>0,p>2\) is already incompatible with such growth, by applying it to the normalized eigenfunctions.

Condition (T3) has a sharp universal dimension of **four** in this protocol. The upper bound in Section 4 works on every smooth four-manifold and at every rank-two finite list, with \(p=\infty\) and an exponent strictly below two in the logarithm. The conditional setting is stronger than boundedness of the observed finite band. The unconditional conclusion is (T1)–(T2), a necessary feature of any realization in three dimensions. We do not infer (T3) from the observed bound.

## 2. Pair isometry and quantitative rank test

For any composition \(\alpha\) of the list, let \(P_\alpha\) be its atomic product and \(K_\alpha\) the smooth heat at its total time. By four-letter Gram pairing on two copies of the probe pair, including a reversed composition on one side, there is an isometry
\[
                 U K_\alpha f^2=P_\alpha g^2,\qquad
                      P_t U=U K_t .
\]
Only nonempty compositions are used. The fixed two outer gaps are removed by their known eigenvalues. Cyclicity of \(f^2\) gives density on the smooth side using even one time, so \(U\) is unique. At order five the middle insertion identifies
\[
                              U^*M_g U=M_f                    \tag{T4}
\]
by boundedness and the same dense pair tests. Thus \(U^*(g Uv)=fv\) for every smooth Hilbert vector \(v\), independently of the \(L^p\) behavior of \(Uv\). See [FM Section 2](five_mixed_lower.md) for the mixed-gap construction.

Let \(E_D\) be the span of rows \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\) at \(x\in B_D(o)\). For two independent times let \(T=(K_{t_1},K_{t_2})\). Then \(K_{t_j}E_D\subset E_{D+1}\) by taking adjoints of the intertwining. For every positive integer \(D\) choose a maximal set of rows \(h_1',\ldots,h_b'\) of \(E_D\) whose monomial translates \(T^\alpha h_j'\), \(|\alpha|\le D\), are jointly independent. The number satisfies
\[
              b\binom{D+2}{2}\le\dim E_{2D}\le C(1+2D)^n,
                    \qquad b\le C_1 (1+D)^{n-2}.               \tag{T5}
\]
The two rank bounds needed later are for one center. No uniform control of all balls with different centers is used.

We state explicitly the consequence of [FM Section 5](five_mixed_lower.md) needed for growing \(b\). Given \(b+1\) arbitrary real vectors \(y_j\) in \(E_D\), there is a unit direction \(u(\lambda)\in\mathbb R^{b+1}\), defined off polynomially many exceptional energies, with total variation polynomial in \(1+D\) on the complementary intervals, such that
\[
                 \sum_{j=1}^{b+1} u_j(\lambda)\Pi_\lambda y_j=0
                                     \quad\text{there}.          \tag{T6}
\]
The exponent of the polynomial may depend on \(n\), but no constants depend on the sizes of the coefficients in the row representations.

Indeed adding one row to the chosen set gives a linear dependence of their jointly translated vectors, with a nonzero polynomial coefficient on the new row. The degrees are at most \(D\). Multiply together the new-row denominators over the ball, taking 1 on chosen rows. This gives a nonzero polynomial \(d\) with
\[
                     d(T)y_j=\sum_a H_{ja}(T) h_a',
\]
all degrees bounded by \(D|B_D(o)|\). A maximal nonzero minor of the polynomial matrix \(H\), with one further row, gives by cofactors a nonzero polynomial column \(c\) with \(c^{\mathsf T}H=0\), of degree at most \(bD|B_D(o)|\). If \(H=0\) take a constant unit coordinate vector. On an eigenvalue \(\lambda\) evaluate the polynomials at \(e^{-t_1\lambda},e^{-t_2\lambda}\), denoted by square brackets. Distinct monomials have distinct exponential rates by independence. The exceptional zeros of \(d[\lambda]\) and \(c[\lambda]\) are therefore polynomially many by the exponential form of Rolle's theorem. For the normalized column \(u=c[\lambda]/\|c[\lambda]\|\) the derivative of each component has numerator of degree at most three times the degree of \(c\) in the same exponentials. This is seen by multiplying by \(2\|c[\lambda]\|^3\). Each numerator has polynomially many zeros unless identically zero. The coordinates are bounded by one, so summing their variations on the resulting monotonicity intervals proves the asserted polynomial bound, even after multiplication by \(b+1\). This proves (T6).

## 3. The singular values of the escaping part

Use the successful integers \(R\to\infty\) of (MA3), \(N=\lceil\exp(R^{1/3})\rceil\), \(X=B_R\in(R^2,2R^2)\) in the notation of MA. To avoid ambiguity \(X\) is an energy, whereas \(B_D(o)\) denotes a spatial ball. On the mean-zero spectral space
\[
                     V_X=\operatorname{span}\{\phi_i:0<\lambda_i<X\}
\]
there are \(m_N=\lfloor N^{1/16}\rfloor\) disjoint ordered windows \(I_h\) with
\[
  \sigma_{\min}(Y_h)>e^{-R^{1/2}},\qquad
         \|Y_h\|<e^{R^{1/4}}\sigma_{\min}(Y_h),\qquad
        Y_h=\mathbf1_{I_h}(L)M_f|_{V_X}.                       \tag{T7}
\]
The number \(M=\dim V_X\) is comparable to \(X^2\) by Weyl's law. Let \(D\) be any positive integer bounded above by a fixed power of \(R\), and suppose \(b<M\), with \(b\) as in (T5).

I claim at most \(b\) singular values, counting zeros, of the operator
\[
           Z_{X,D}=\mathbf1_{B_D(o)^c} M_g U|_{V_X}
\]
can lie below \(e^{-2R^{1/2}}\). If more did, take \(b+1\) orthonormal vectors \(v_j\) in that singular subspace and put \(y_j=U^*\mathbf1_{B_D(o)} M_g Uv_j\). By (T4), the column map with columns \(y_j-fv_j\) has norm at most \(e^{-2R^{1/2}}\) and Hilbert–Schmidt norm at most \(\sqrt{b+1}\) times this bound. The \(y_j\)'s belong to \(E_D\). As \(D\) is polynomial in \(R\), the number of exceptions of (T6) and the total variation are polynomial in \(R\). Thus one of the \(m_N\) disjoint windows has no exception and has direction oscillation at most \(\epsilon_R=e^{-2R^{1/4}}\). The number lost is at most a polynomial times \(1+\epsilon_R^{-1}\), negligible compared with \(m_N\).

Fix a unit value \(u_0\) of the direction on this window. Let \(Y\) be the matrix of projected \(fv_j\)'s there and \(Y'\) that of projected \(y_j\)'s. On each individual energy subtract the direction of (T6). Orthogonality then gives \(\|Y'u_0\|\le\epsilon_R\|Y'\|_{\rm HS}\). Consequently
\[
 \sigma_{\min}(Y)\le
       \epsilon_R\sqrt{b+1}\|Y\|+(1+\epsilon_R\sqrt{b+1})e^{-2R^{1/2}}.
\]
By (T7) the right side is \(o(\sigma_{\min}(Y))\), because restricting to the orthonormal input columns cannot lower the least singular value or raise the norm. This proves the claim. The estimate is in fact simultaneous for all choices of \(D\) in the indicated polynomial range, as the bounds on discarded windows are uniform for those \(D\).

Now take \(D=\lfloor a_\delta X^\zeta\rfloor\). By (T5) one can choose \(a_\delta>0\) small enough that \(b<\delta M/2\) at all large successful cuts. On the orthogonal complement of the \(b\) smallest right singular directions,
\[
                        \|Z_{X,D}v\|\ge e^{-2R^{1/2}}\|v\|.
\]
Moreover for every \(v\in V_X\) its image has norm at least this constant times the norm of its projection onto that complement, by the spectral theorem for \(Z_{X,D}^* Z_{X,D}\). Among any orthonormal basis at most \(2b\) vectors have projection squared norm less than \(1/2\), by taking the trace of the removed projection. Applying this to the eigenbasis yields (T1).

Finally the lazified step with an upper gap has norm \(\eta<1\) off constants. Its \(D\)-th power on \(\mathbf1_o/\pi_o\) is supported in \(B_D(o)\) and approximates the constant, giving \(\pi(B_D(o)^c)\le\eta^{2D}/\pi_o\). Take \(0<\eta<1\) as an upper bound if necessary. By Hölder,
\[
     \|\mathbf1_{B_D(o)^c} g U\phi_i\|_2
        \le \|g\|_\infty \|U\phi_i\|_p
                        \left(\eta^{2D}/\pi_o\right)^{1/2-1/p}.
\]
The loss \(O(X^{1/4})\) in the logarithm is negligible relative to \(D\) when \(\zeta>1/4\), proving (T2). If \(n=3\), choose \(\delta\) less than the lower density in (T3). Arbitrarily large cuts then contain arbitrarily large indices with \(\log\|U\phi_i\|_p\gtrsim X^2\ge\lambda_i^2\) times a fixed positive constant, contradicting (T3). This proves TE and the lower assertion of TE3. \(\square\)

## 4. The four-dimensional model has strictly subquadratic growth

In fact the [MD](mixed_device.md) construction in \(r+2\) spatial coordinates, for \(d\le4\), can be chosen with
\[
                 \|U\phi_i\|_\infty
                        \le C\exp\!\big(C(1+\lambda_i)^{3/2}\big).
                                                                  \tag{T8}
\]
Here the constants may depend on the smooth source, chosen time list and constructed model. We only change the lattice injection up to bounded multiplicity. In particular at \(r=2\), (T8) proves the asserted upper bound in TE3. The original placement without this change gives exponent \(5/3\), also strictly below two.

### A variant of the row and radial placement

Replace [DF](mixed_device_fold.md) by a bounded-fibre, bounded-neighbor-displacement map \(F':\mathbb N_0^2\to\mathbb Z^3\) obeying
\[
     \|F'(u,m)\|_\infty
        \le C\left[\sqrt{1+m+u}+u^{1/2}(1+m+u)^{1/4}\right].
                                                                  \tag{T9}
\]
This is no larger than a constant times the size allowance in (D13). For \(u\le \sqrt{1+m+u}\) its second term is bounded by the first. Otherwise \(u^{1/2}(1+m+u)^{1/4}\le u^{2/3}(1+m+u)^{1/6}\).

Here is the construction. As in DF let \(p=1+m+u,\ s=\sqrt p,\ w=\lfloor s\rfloor\). On \(w^2\le p<(w+1)^2\) set \(Z=p-w^2\) for even \(w\), \(Z=(w+1)^2-p\) for odd \(w\). Choose the continuous piecewise-linear \(X\) whose even nonnegative integer values vanish and whose odd integer values equal their own index. On each unit branch, \(|X'|\asymp 1+t\) and \(0\le X\le |X'|\). Define
\[
    t=\begin{cases} u/s,&u\le s,\\ (u/s)^{1/2},&u\ge s,\end{cases}
      \qquad F'(u,m)=\big(\lfloor s X(t)\rfloor,\ w,\
                                      \lfloor st+Z(p)\rfloor\big).
\]
The size estimate follows from \(t\le s^{1/2}\) and the displayed expression for \(t\).

For \(t>1\) the partial derivatives of \(sX(t)\) at fixed \(p\) and fixed \(u\) respectively are \(X'(t)/(2t)\) and \((X(t)-tX'(t)/2)/(2s)\). The first is bounded above and away from zero in modulus on each branch. The second is bounded since \(t^2\le s\). For \(st\) the derivatives are \(1/(2t)\) and \(t/(4s)\), also bounded. For \(t\le1\) both expressions equal \(u\). As \(Z\) changes by at most three over adjacent integer \(p\)'s, this proves bounded displacement.

For a fixed output, \(s\in[w,w+1)\), and \(st\) varies by at most \(2w+2\). Thus \(t\) varies in a bounded interval since \(t\le\sqrt{w+1}\). On one fixed branch of \(X\) the first coordinate of \(F'\) implies \(|t_1-t_2|\le (1+|s_1-s_2|)/w\) for any two preimages. Consequently
\[
    |s_1t_1-s_2t_2|
        \le 2+\frac{2+\sqrt{w+1}}{2w}|p_1-p_2|.
\]
Equal last coordinates give \(|p_1-p_2|\le 1+|s_1t_1-s_2t_2|\). For large \(w\) only boundedly many integer \(p\)'s occur. At each fixed \(p\) the first-coordinate derivative bound on that branch gives a bounded number of \(u\)'s. The finitely many small \(w\)'s cause no exception. This proves (T9) with uniformly bounded fibres.

### Individual high eigenvectors

Use (T9) on \(u_0=\lfloor(u'-1)/q\rfloor\) and the radial index \(m\) in [MD Section 6](mixed_device.md). The placement still meets the required estimate there by the comparison with (D13). Every proof of the high matrix identities, positive probabilities and complete cutoff therefore remains unchanged. We estimate one high eigenfunction, indexed locally as in [the radial construction](mixed_device_radial.md) by \(i\), using its energy \(\lambda_i\). In this calculation the auxiliary cutoff, \(q\), the cell size and all label bounds are finite constants of the final model.

Its coefficient slot can be nonzero only if \(m\le L_i=O(1+i)\) and \(u'\le C(i+1)\), by (MD3)–(MD4). Its amplitude at angular degree \(\ell\) is bounded by
\[
                      C\exp[-c\ell(1+\sqrt i)] .
\]
Indeed use the coefficient estimate (D12) on all positive polynomial degrees \(b\ge\max(1,\ell)\), and include the bounded constant coefficient only for \(\ell=0\). The entry of the row rotation has modulus at most one, as does the terminal normalization. Thus the position in the final cell lattice satisfies
\[
                 \|x\|_\infty\le C\big((1+i)^{3/4}+\ell\big)
\]
by (T9) and the angular labels. In undoing the counting normalization the cost of the cell probability is at most \(C e^{C'\|x\|_\infty}\), whereas the conditional labels and number of slots per cell are uniformly bounded for this fixed model. The term \(C'\ell\) in the logarithm is absorbed by the angular amplitude for all sufficiently large \(i\). Finitely many omitted low and primary modes are individually bounded. It follows that
\[
                 \|U\phi_i\|_\infty\le C e^{C'(1+i)^{3/4}} .
\]
Weyl counting in \(d\le4\) gives \((1+i)^{3/4}\le C(1+\lambda_i)^{3/2}\), proving (T8). In particular \(U\exp(-s L^{3/2})\) is a bounded map into \(L^\infty(\pi)\) for all sufficiently large fixed \(s\), by Cauchy–Schwarz and polynomial eigenvalue counting.

If one extra spatial coordinate is available, use two independent square-root traversals for row and radial indices in place of the fold, leaving the angular labels unchanged. This gives \(n=r+3\), and the same proof with \(\|x\|_\infty\le C(\sqrt{1+i}+\ell)\) gives \(\|U\phi_i\|_\infty\le C e^{C'\lambda_i}\). Thus boundedness of \(Ue^{-sL}\) into \(L^\infty\) for at least one fixed \(s>0\) is attainable in five dimensions at rank two. For this stronger heat-smoothing requirement the result here leaves a four-versus-five gap.

## 5. Interpretation for arbitrary realizations

For the above cyclic targets, the isometry in (T3) is forced by the actual observed-pair orbit in the proposed atomic model. No independent extension of it beyond that orbit is selected. Thus a condition on \(U\) concerns concrete high-energy representatives determined by the pair Gram data and the microscopic action. Condition (T3) is still additional to the original realization problem. Boundedness of \(g\), or of \(U K_t f^2\) at each available positive time, does not establish this condition for all eigenfunctions.

More explicitly, if \(n=3\) then along a sequence of entire growing cutoffs most images satisfy a lower \(L^p\) cost exponential in the **square** of the cutoff energy. In the four-dimensional construction they are bounded even in supremum norm by an exponential of the cutoff to power \(3/2\). The comparison is between properties of individual models with the same observed records. The argument does not preclude a three-dimensional model with the very large amplitudes of (T2).

The same proof with \(r\) polynomial variables gives the analogous critical exponent \(2/(n-r)\) for \(n>r\) in smooth dimension four. More generally if growing windows as in MA3 are available with input cut \(X\asymp R^2\) on a \(d\)-manifold, the exponent is \(d/(2(n-r))\), by replacing the Weyl count by \(X^{d/2}\). To use (T2) the logarithmic window error must be of lower order than this spatial radius. In (T7) the loss is \(O(X^{1/4})\). For any fixed smaller desired power, the packet proof of MA can instead take \(N=\lceil e^{R^\alpha}\rceil\) with \(0<\alpha\) sufficiently small, use the lower threshold \(e^{-R^{3\alpha/2}}\) and ratio bound \(e^{R^{\alpha/2}}\), and impose only the output windows. All losses there are polynomial in \(R\) times fixed powers of \(N\), giving these thresholds. The number \(N^{1/16}\) still exceeds every polynomial in \(R\) times \(e^{2R^{\alpha/2}}\). This variant uses the corresponding residual set for that choice of \(\alpha\). Countably many choices can also be intersected.

### Finite placement check

For (T9) I evaluated all \(1{,}125{,}000\) pairs \(0\le u<1250,\ 0\le m<900\). The observed maximum fibre was ten and the maximum sup displacement across adjacent pairs was four. A further 300,000 sampled pairs at each of the three scales \(10^5,10^9,10^{12}\) also gave displacements at most four. These figures are diagnostics only. The proof supplies the all-scale bounds and needs no particular small numerical constant.
