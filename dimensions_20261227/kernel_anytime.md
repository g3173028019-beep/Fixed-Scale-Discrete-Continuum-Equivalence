# A compact-defect lattice at an arbitrary specified heat time

27 December 2026. This note removes the time restriction of [KL and KL-log](kernel_lattice.md) for tori and, by Section 6, every closed flat manifold. It uses the same Euclidean dimensions. The low-frequency angular law adapts the perturbation of [TA](../reconstruction_20261226/dimension_bands_anytime.md). The ordinary Gram, sparse equations, recombination, and Euclidean lift use KL. We give the changes in detail since a bound on each retained value alone would not ensure positivity for short times.

**Theorem KT.** Fix a flat \(d\)-torus with any positive-definite cometric, any complete finite Laplace cutoff containing nonconstants, any heat time \(\tau>0\) and any \(a>0\). A single bounded-jump reversible positive semidefinite stochastic step on a strictly positive probability on all of \(a\mathbb Z^n\) matches the complete band, its restricted transition, and every stationary word with strictly positive integer gaps in that band. Its support contains all lattice nearest-neighbor pairs and every loop. Its forced multiplier errors satisfy the indicated estimates in the following dimensions:
\[
 \begin{array}{ll}
 n\ge 8d+3 &s_j(L_f)\le C_f j^{-1/d},\\
 n\ge 9d+4 &s_j(L_f)\le C_f j^{-1/d}/\log(2+j).
 \end{array}
\]
Thus on the square four-torus with first phases observed, at every positive time the minimum Euclidean dimension subject to compact errors lies between 13 and 35. With simultaneous membership in all \(S_{4,q},\ q>1\), it lies between 13 and 40. The lower bounds use [KF](kernel_freedom.md). No uniformity of jump length, masses or row support as \(\tau\) changes is claimed.

## 1. Parameters and the decomposition at a finite auxiliary cutoff

Define \(\lambda_p=\exp(-\tau a_0(p)/2)\), the half-time multipliers, and let \(\mathcal O\) denote the nonzero signed observed frequencies, of Euclidean and sup norms at most the fixed integer \(J_0\). For the specified cutoff energy \(s_*\), use \(\beta=\exp(-\tau s_*/2)>0\). Write \(\chi_p(\theta)=e^{\mathrm i p\cdot\theta}\) and work with the usual conjugate real form. The real observed basis consists of \(f_i=\sqrt2\cos(p\cdot\theta),\sqrt2\sin(p\cdot\theta)\), one pair per opposite pair of frequencies, \(1\le i\le m\). A complex character value \(w\) corresponds to a real pair \(\sqrt2(\Re w,\Im w)\). For a centered tuple the real and complex multiplier equations are equivalent by linearity and conjugation.

The half-time Fourier series is a strictly positive heat density with positive minimum \(c_*>0\), by summing the positive Euclidean Gaussian over periods. Its Fourier coefficients are summable. Take \(0<\varepsilon<1/8\) sufficiently small that
\[
        10\varepsilon\sum_{p\ne0}\lambda_p<c_*/4 .
\]
The conditional labels below will satisfy \(|Y_p-\chi_p(\theta)|\le 3\varepsilon\) for a single angle tuple at each site and all nonzero low frequencies \(p\). Choose \(0<\delta_0<c_*/8\).

Let \(H\) be a sufficiently large integer, to be fixed last. The low frequencies are \(\mathcal L=[-H,H]^d\cap\mathbb Z^d\), including zero, with \(\mathcal O+\mathcal O\subset\mathcal L\). The high space has all remaining Fourier coordinates. This auxiliary division introduces no new observed products. Only multiplication by \(s\in\mathcal O\) is prescribed. We require \(H>4J_0\). The low cutoff may be much larger than the observed one.

For high \(p\) write \(j_p=\|p\|_\infty-H\), and put
\[
 \theta_p=\frac{\pi}{2}\min\{1,\max(0,(j_p-J_0)/T)\},\qquad
 \alpha_p=\cos\theta_p .
\]
The positive integer \(T\) will be a sufficiently large constant independent of \(H\). The head high labels are indexed by \(\mathcal A=\{p\notin\mathcal L:\theta_p<\pi/2\}\). We set \(\alpha_p=0\) exactly at the upper endpoint. In particular, every high frequency adjacent to a low one by an observed shift has \(\alpha_p=1\). At a high-high pair \(q=p+s,\ s\in\mathcal O\), write
\[
                         \omega_{pq}=\sec(\theta_p-\theta_q).
\]
These numbers are uniformly near one for large \(T\).

Use the balanced type hierarchy and motion of KL Section 6 in the desired dimension, with the same type count \(r=n_0-1\) for the chosen sufficient bound \(n_0\). We choose the geometric parameter small enough for a strict norm gap on the cluster motion \(D\), and the type parameter small enough that the conditional head probability \(p_0\) is arbitrarily close to one. These are fixed independently of \(H\). The quantitative smallness requirements on \(p_0\) and the largeness requirements on \(T\) are specified below. The countable type lattice and its balancing are independent of which coefficient rows will be placed at each type.

## 2. Conditional angular laws

At every cluster there are conjugate labels \(Y_p\), \(p\in\mathcal L\), with \(Y_0=1\). At a head add the labels \(Y_p\), \(p\in\mathcal A\). They are orthonormal on the conditional probability space. For every \(s\in\mathcal O\), multiplication by \(Y_s\) compressed to these labels has nonzero entries only for \(p\longrightarrow q=p+s\) in the label set, and their values are
\[
 \begin{cases}
 1& p,q\in\mathcal L,\\
 p_0^{-1/2}&\text{one low and one high},\\
 \omega_{pq}& p,q\in\mathcal A .
 \end{cases}                                                    \tag{KT1}
\]

Here is a finite law proving these assertions. On a uniform angular product grid of order larger than \(6(H+T+J_0+1)\), translated by any chosen angle, take \(Y_p=\chi_p(\theta) R_p\) with independent-of-angle amplitudes, \(R_{-p}=\overline{R_p},\ R_0=1\). Use the lexicographic positive cone for the nonzero indices. A resonant triple of nonzero frequencies has, up to conjugation, two positive indices and one negative. Put
\[
 c=\frac{(1+\varepsilon^2)^{3/2}-1}{2\varepsilon^2},\qquad
 \kappa=\frac{\varepsilon^3(1-c)^{3/2}}{(1+\varepsilon^2)^{3/2}},\qquad
 R_p=\frac{1+\varepsilon(\sqrt c\,Z+\sqrt{1-c}\,V_p)}
                      {\sqrt{1+\varepsilon^2}}
\]
on the positive cone. Here \(3/4\le c\le0.8\), and \(Z\) is uniform on the fourth roots of unity, independent of the \(V\)'s. The \(V_p\) are centered, with identity conjugated covariance and zero unconjugated second moments on the positive cone. Extend by conjugation. We arrange that a resonant signed triple \(s,u,v\), with \(s\in\mathcal O\), has
\[
           \mathbb E V_s V_u V_v=(\omega-1)/\kappa ,
\]
where \(\omega\) is its required weight in (KT1), reading the three signed indices as \(s,p,-q\). Every triple whose weight differs from one contains precisely one observed index, since \(H>4J_0\). Thus no conflicting weight arises.

Indeed give the positive observed indices independent uniform fourth roots \(\xi_s\), with \(V_s=\xi_s\) and conjugation on negatives. On the remaining **signed** indices take a conditional covariance matrix \(I+F\). When \(s+u+v=0\) with the unique designated observed index and \(u,v\) remaining, set
\[
                  F_{u,-v}=\overline{\xi_s}(\omega-1)/\kappa ,
\]
including all signed orientations. All unspecified entries are zero. This is Hermitian, zero-diagonal and compatible with conjugation \(u\leftrightarrow -u\). No row has more than \(|\mathcal O|\) assigned entries, so require
\[
 \max\{p_0^{-1/2}-1,\ \sec(\pi J_0/(2T))-1\}
                    \le\kappa/(2|\mathcal O|).
\]
The absolute row sums are at most \(1/2\). Apply \((I+F)^{1/2}\) to independent fourth roots on positive remaining labels and their conjugates on negatives. The output \(V\) respects conjugation, and its modulus is at most two by the absolutely convergent binomial series in the maximum row-sum norm. Its conditional conjugated covariance is \(I+F\) since the signed input covariance is the identity. Unconditional covariance is therefore the identity on signed indices. The required third moments follow by conditioning. When at least two indices are observed the desired third moment is zero, by centering of the conditional remaining variables or by the joint sign symmetry of the observed roots.

Expansion gives \(\mathbb E|R_p|^2=1\). For each resonant triple the constant and second-order terms in the product give \((1+2c\varepsilon^2)/(1+\varepsilon^2)^{3/2}=1\). Indeed precisely two pairs have opposite signs, no opposite pair cancels to zero, and the two same-sign variables have zero unconjugated covariance even when their indices coincide. The remaining contribution is \(\kappa\mathbb E V_sV_uV_v\). Cases involving the unit are given by orthogonality. This proves (KT1) and the bound \(|R_p-1|\le 3\varepsilon\).

### 2.1. Additional scalar channels at nonheads

At nonheads the law just given uses \(F=0\). Mix it equally with the ordinary phase law \(R_p=1\) for every \(p\). Both have the identical required first, second and third arrays there. In the perturbed half the event \(Z=1,\ \xi_s=1\) for every positive observed \(s\) has a fixed positive probability independent of \(H\). On this event the observed signed phases are all multiplied by the common real constant
\[
       R_*=\frac{1+\varepsilon(\sqrt c+\sqrt{1-c})}
                          {\sqrt{1+\varepsilon^2}}>1+\varepsilon .
\]
Only the observed signs are constrained on this event.

We can add any finite list of real orthonormal nonhead labels \(z_a\), orthogonal to the low labels, with compressed real multiplication diagonal \(D_i\) on those channels and all low-to-high multiplication entries zero. The permitted diagonal tuples used below are

* an ordinary real observed phase tuple, on which \(g_i z_a=(D_i)_{aa} z_a\) is required pointwise, with \(g_i\) the real form of \(Y_s\),
* the same phase tuple multiplied by any common scalar in \([1,R_*]\),
* any tuple in a fixed sufficiently small ball about zero.

To prove this, split the conditional probability into equally weighted components indexed by the requested channels, using a translated angular grid in each. All translations give the same moment arrays. For an ordinary tuple reserve its specified angle in the ordinary half. For the scaled tuple use that angle in the ordinary half and also in the specified event of the perturbed half. Their two values span the desired segment by convex combination. For the small ball use only the ordinary grid. A vector \(v\) there is attained as a mean by weighting the uniform grid by \(1+\sum_i v_i f_i\), nonnegative for small \(\|v\|\) and exact by grid orthogonality. On the selected component choose \(z_a\) as a centered independent sign times the square root of the density of the chosen probability relative to the full conditional law, and zero off that component. Thus \(z_a^2\) selects the needed averages. The disjoint supports and centered signs give all other claims. If a list is empty no additional component is needed. For lists of size polynomial in \(H\), the supremum norms of these high labels are at most polynomial in \(H\), since the grid size is polynomial and the selected amplitude event has fixed positive probability. No conditioning on all the unobserved amplitudes is used.


## 3. The high frame with restricted diagonal values

We construct the isometry \(Q\) on the high space and a coefficient operator \(S\) as in KL, with two changes. On the head use the high angular labels above, so the compressed multiplication on that block is the known weighted shift from (KT1), instead of a zero diagonal. On nonheads use only the admissible diagonal tuples in Section 2.1. Write \(C_i'\) for the resulting block-diagonal coefficient multiplication, in the real basis of probes, and \(A_i\) for the ordinary high compression of \(M_{f_i}\) on the continuum. We will have
\[
 Q^*Q=I,\qquad Q^* C_i' Q=A_i,\qquad
 SQ=Q\Lambda,\qquad S C_i' Q=Q\Lambda A_i ,
 \qquad \Lambda_{pp}=\lambda_p\quad(p\notin\mathcal L).
 \tag{KT2}
\]
The finitely many head coordinates carry \(Q u=(\alpha_p u_p)_{p\in\mathcal A}\) in signed notation with conjugate real form. On the other coordinates we use the complex Fourier calculation of KL and then split outputs into real and imaginary rows. The distinction is that the conjugate pairs on the head are already real channels after the usual cosine-sine change of basis. All first two identities of (KT2) can first be checked on complex Fourier coefficients. After restriction to real inputs the nonhead scalar products are their real parts. The head scalar products on the real form were real to begin with.

### 3.1. Allocating the high Gram budget

Choose small fixed constants \(\nu>0\) and \(\delta>0\), with
\[
       \rho_*=(1-\nu)^{-1}<R_*,\qquad 0<\nu<1/4 .
\]
The constant \(\delta\) can be arbitrarily small relative to \(\nu\) and the radius of the small ball in Section 2.1. Increase \(T\) so that \(\sec(\pi J_0/(2T))-1\le\delta\) as well as the earlier condition. Let \(R_0=(16\sqrt d\, H)^{25/16}\). Use principal windows only at \(|p|>R_0\), following KL Section 2 or KL-log Section 8 for the indicated lattice dimension. Denote by \(\varphi(p)\) the unit vector of window profiles before radial amplitude weighting. These profiles have
\[
 \|\varphi(p)-\varphi(q)\|\le C/L(|p|),\qquad
 L(r)=r\ \text{or}\ r\log r
\]
respectively for adjacent observed shifts at sufficiently large radius. Use a piecewise linear ramp \(\xi(r)\) from zero at \(R_0\) to one at \(2R_0\), constant beyond. Define \(\varphi\) in the near region only if needed, since it has zero coefficient there. Put
\[
 t(r)=\arctan\big(\xi(r)L(r)/R_0^2\big),\qquad
 w(p)=\sin(t(|p|))\varphi(p),\qquad
 b_p=\sin\theta_p\,\cos(t(|p|)).
\]
Use \(t=0\) where \(\xi=0\). The nontrivial supports of \(\alpha\) and \(w\) are separated by more than all observed shifts for sufficiently large \(H\). In particular
\[
                  \alpha_p^2+\|w(p)\|^2+b_p^2=1 .
\]
For a high-high observed shift \(q=p+s\) with \(b_pb_q>0\), set
\[
 r_{pq}=
 \frac{1-\alpha_p\alpha_q\omega_{pq}-\langle w(p),w(q)\rangle}
      {b_p b_q}.
 \tag{KT3}
\]
Then \(1\le r_{pq}\le1+\delta\) for all sufficiently large \(H\). In the near region this is the angle identity
\[
 \alpha_p\alpha_q\omega_{pq}+
       \sin\theta_p\sin\theta_q\,\omega_{pq}=1 .
\]
It still supplies the entire desired value when either \(b\) vanishes. In the far region \(\alpha=0\) and \(r_{pq}-1\) is the squared distance between the two unit vectors \((w,b)\), divided by \(2b_pb_q\). To verify uniform smallness, the angular variation of \(t\), divided by \(\cos t\), is bounded by the derivative of \(\xi L/R_0^2\) divided by \(\sqrt{1+(\xi L/R_0^2)^2}\). This tends uniformly to zero beyond \(R_0\). It is \(O(\log R_0/R_0)\) on the ramp and \(O(1/r)\) beyond it. The logarithmic derivative of \(\cos t\) has the same upper bound in absolute value, so neighboring values are comparable. The change of \(\varphi\) multiplied by \(\tan t\) is \(O(1/R_0^2)\). This proves (KT3)'s bounds also across the ends of the ramp. Positive neighboring \(b\)'s have a bounded ratio independent of \(H\) and large \(T\), since near the inner shell the smallest positive argument of the sine is \(\pi/(2T)\) and at most \(J_0\) steps are taken. Everywhere on the positive support \(b_p^{-1}\le C_T(1+|p|)\log(3+|p|)\).

Use the principal blocks from KL with amplitudes \(w\), and their nonprincipal recombination layers. Their high diagonal values at principal rows are the ordinary phase tuples. At all other recombination nodes replace the signed basis diagonal tuples \(\pm e_i\) by \(\pm c_0 e_i\), for a fixed \(c_0>0\) small enough that these and the entire scaled simplex of KL are in the allowed ball. Divide the coefficient for a nonzero multiplier block in the two-child rule by \(c_0\). This leaves all equations intact and changes only the fixed bounded factors in (KL6). Thus the subprincipal recombination rows have zero weighted Gram and take at most \(\nu b_p^2/8\) from the diagonal budget. The tail estimate is unchanged, with constants for the finally fixed \(H\). Every active window has lower radius at least \(8\sqrt d\,H\) in the wide construction, since its upper radius exceeds \(R_0\). In the narrower construction the lower radius is comparable to \(R_0\). In particular every frequency touched in a nonzero raw row or by the incident finite shifts has sup norm greater than \(2H\), for large \(H\).

### 3.2. A finite-width correction for the remaining shift Gram

We must supply the nearest measured coefficients \(b_p b_q r_{pq}\) in signed character notation, with only near-phase or small diagonal values. Fix a constant integer \(W\) so large that
\[
 \gamma_s=\prod_{j=1}^d (1-|s_j|/W)\ge1-\delta
                     \qquad(s\in\mathcal O).
\]
For each translate of the integer cube \(\{0,\ldots,W-1\}^d\), form a Fourier synthesis block with zero guards of width greater than \(J_0\), using any fixed cyclic size that prevents wrapping. Give a high coordinate \(p\) in this cube the amplitude \(\sqrt{1-\nu}\,b_p/W^{d/2}\), all other inputs zero. At these rows use the grid phase tuple multiplied by \(\rho_*\). These are admissible values. Counting the cubes at \(p\) and at a pair \(p,p+s\) gives ordinary Gram \((1-\nu)b_p^2\) and signed shift entries \(b_pb_q\gamma_s\). Thus the residual for a real entry \(i,p,q\) is
\[
            r=(A_i)_{pq} b_p b_q(r_{pq}-\gamma_{q-p})
\]
where both \(b\)'s are positive, and zero otherwise. It is at most \(2\delta |(A_i)_{pq}|b_pb_q\) in modulus. Fill each such entry by the exact two-row formula of K Section 4, using diagonal vectors \(\pm c_0 e_i\), that is, the pair amplitudes \(\sqrt{|r|/(2c_0)}\). The diagonal cost is at most \(\nu b_p^2/8\) by the uniform bound on positive neighboring ratios, finite shift incidence, and a sufficiently small fixed \(\delta\). We therefore fix \(\nu,c_0\), then \(\delta\), then \(T,W\).

Reserve simplex groups of KL Section 4 with total ordinary cost \(\nu b_p^2/4\) at frequencies \(b_p>0\), and simplex diagonals scaled by \(c_0\). The remaining nonnegative diagonal budget is filled by one more coordinate row per frequency with diagonal zero. No nonhead row uses a column where \(b_p=0\). This gives both Gram identities in (KT2). Away from the heads the entire nonprincipal Gram is at most \(b_p^2\) on the tail. Each extra finite-width block or two-row correction has bounded support in frequency distance and a uniformly bounded number occurs per frequency. Such blocks can be placed at the group identity as in KL, on the slot for one of their frequencies. Their incident frequencies are within a fixed distance depending only on \(W,d\).


## 4. Two pieces of the high heat block

The near frequencies, on which the conditional multiplication can be nondiagonal, use a finite compression. Take \(W_0>10(T+W+J_0+1)\), increasing it if needed by a fixed factor depending on \(d\). Split the high diagonal as \(\Lambda_{\rm in}\) on \(\|p\|_\infty\le H+W_0\) and \(\Lambda_{\rm out}\) beyond. Use
\[
                        S_{\rm in}=Q\Lambda_{\rm in}Q^*
\]
on the real coefficient space. Its norm is at most \(\exp(-c H^2)\) for some \(c>0\). It gives exactly the near portions of both remaining equations of (KT2), by the two Gram identities. The only rows used are the finitely many head labels, the finite-width blocks and two-row corrections meeting this region, the final singleton rows and the reservoirs there. Their number is polynomial in \(H\), because the radius of the group balls for the ordinary reservoir lists is \(O(1+H)\), with fixed polynomial cardinality. There are no principal-block or recombination contributions there.

For the outer frequencies apply the KL solver with target
\[
            G_{\rm out}=Q\Lambda_{\rm out}[I,A_1,\ldots,A_m],
      \qquad F=[Q,C_1'Q,\ldots,C_m'Q].
\]
Here the subscripts on \(C_i'\) label real multiplier blocks. No \(J\) or special reservoir is needed. \(F^*G_{\rm out}\) is Hermitian by the two Gram identities. All nonzero requirements belong to the region where \(b_p>0\), far from every head coefficient. In detail, the active recombination equations use only frequencies beyond \(2H\), up to bounded shifts in a fixed Euclidean norm. A finite-width row contributing to \(G_{\rm out}\) has some frequency of sup norm above \(H+W_0\), and all its column support is within \(W+J_0+1\) in sup norm of such a frequency. The leaf corrections and the subtracted terms \(XF\) use only that same bounded neighborhood, by the construction of KL Section 4. The reservoir equations can be solved independently per pair of required types, with every other edge taken zero. There is no need to connect to any head row or to any column with \(b_p=0\).

For this argument one may work on the nonhead complex rows first. The head component of \(G_{\rm out}\) is zero, so its omission preserves the Hermiticity identity. Here \(C_i'\) is real diagonal on the remaining rows. Restrict inputs to real functions and split nonhead outputs into real and imaginary parts only after the solution. The outer equations then hold on the real form, and the near operator just defined is taken on that same real coefficient space.

All bounds of the solver are uniform as \(H\) grows in the following sense. For every fixed power \(D_0\),
\[
                       \|S_{\rm out}\|\le C_{D_0}(1+H)^{-D_0}.
 \tag{KT4}
\]
Indeed the layer bound (KL6) with fixed half-time has exponential factor \(\exp(-c'R^2+C_B R\log R)\) at lower radius \(R\) and the number of slots and states is polynomial in \(R\). Each incidence is at an actual frequency \(p\) at most a fixed power of \(R\). All nonzero leaf requirements either come from these terms or have the factor \(\lambda_p\) for outer \(p\), beyond the growing auxiliary cutoff. The inverse norms of the simplex groups and counts entering the local reservoir completion grow at most polynomially with \(1+|p|\), uniformly in \(H\). The reason is the bound on \(b_p^{-1}\) above and the fixed scale factors \(c_0,\nu\). The ordinary group list at \(p\) is the same polynomial list as in KL. The new finite-width and pair rows multiply the incidence bound by only a fixed factor. These observations give arbitrary polynomial decay on the outer blocks, with uniformly bounded nonzero counts per row before any combination with \(S_{\rm in}\). This proves (KT4). Thus \(S=S_{\rm in}+S_{\rm out}\) is self-adjoint, satisfies (KT2), and its operator norm decays faster than every negative power of \(H\).

### Keeping the type displacement independent of \(H\)

Before folding the ordinary integer coordinates of KL into nonnegative types, replace each coordinate \(t\) by
\[
 t\longmapsto \operatorname{sign}(t)\max(0,|t|-C_4(1+H)).
\]
Use a fixed sufficiently large integer \(C_4\). This contraction sends to zero the coordinates of every nonhead row used by \(S_{\rm in}\). In fact the frequency coordinates have size \(O(1+H)\), including the nearest-neighbor ordering \(\Psi\) when used. The reservoir labels have word length \(O(1+H)\), and the integer embedding has a bounded image per generator step, so all its coordinates satisfy the same estimate. The contraction has at most polynomially many preimages per point in fixed dimension. Now fold and reserve type zero for heads exactly as in KL. The resulting type distances across every nonzero entry are bounded by a constant **independent of** \(H\). Each type has at most polynomially many coefficient rows in \(H\). Every head coefficient has type zero and every nonhead coefficient has nonzero type. This placement allows a large finite angular panel at the heads without propagation constants growing with \(H\).

## 5. Positive realization at the given time

Let \(D,E_*,T_{uv}\) be the cluster motion, averaging at locations, and conditional type transfers of KL Section 6. All type parameters have now been fixed. For the type distance bound in Section 4, let \(J_1\) bound the length of all required coordinate paths. Choose one \(N\ge\max(3,J_1)\) so large that \(\|D|_{\mathbf1^\perp}\|^{N-2}<\beta/2\), independently of \(H\). Use
\[
 B'=D^N,\qquad B_1=E_*D^{N-2}E_*,
             \qquad B_0=(1-\delta_0)B_1+\delta_0 B'.
\]
Both \(B_0,B_1\) have norm below \(\beta/2\) off constants. As in (KL9), \(B'\) dominates every required type transfer up to a fixed multiplicative constant, independent of \(H\). It also has positive entries on all pairs at neighboring locations and all pairs at the same location. As before lift \(S\) by the blocks \(\sqrt{p_v/p_u}\,S_{ab}T_{uv}\) on high coefficient channels and lift high vectors by \(\mathcal I\), division by \(\sqrt{p_u}\) at each type. The resulting \(\widehat S\) satisfies \(\widehat S\mathcal I=\mathcal I S\). It has norm below \(\beta/2\) for sufficiently large \(H\), by (KT4), the near estimate, and the polynomial bounds on the channel counts and row supports.

Take \(P\) on conditional means to be \(B_0\), on each nonconstant low coefficient \(p\in\mathcal L\) to be \(\lambda_p B_1\), on the high channels to be \(\widehat S\), and zero on all other directions. Use precisely the conditional laws of Section 2. The head channels are the angular high labels there. On nonheads use the scalar labels described in Section 2.1 for the associated diagonal values. This defines a real self-adjoint operator fixing the unit.

For positivity divide a site transition entry by its destination conditional probability. The mean and low part is
\[
 \delta_0 B'(x,y)+B_1(x,y)\left(
  1-\delta_0+\sum_{p\in\mathcal L\setminus\{0\}}
    \lambda_p Y_p(x,\mathrm{site})\,\overline{Y_p(y,\mathrm{site}')}\right).
\]
The expression in parentheses is at least \(c_*/4\) for large \(H\). Indeed one product differs from the corresponding ordinary phase by at most \(6\varepsilon+9\varepsilon^2\le10\varepsilon\). The missing Fourier tail is less than \(c_*/4\), and the angular perturbation and \(\delta_0\) were chosen in Section 1. For the high correction the ratios \(p_v/p_u\) are uniformly bounded on its edges, \(B'\) dominates the transfers, and both conditional label bounds and channel counts are polynomial in \(H\). The estimates of Section 4 therefore bound the entire high correction in modulus by \((\delta_0/2)B'(x,y)\) after increasing \(H\) once. This verifies stochasticity at one finite \(H\) and positive entries on all conditional pairs at neighboring locations. All jumps are bounded in location distance. The complete band of \(P\) through \(\beta\) is the intended one because the globally constant low channels have eigenvalues \(\lambda_p\), the unobserved ones among them are strictly below \(\beta\), and every other complementary norm is below \(\beta/2\).

### Exact product equations

Set \(U\chi_p=Y_p\) for \(p\in\mathcal L\), and on high inputs use the high labels with coefficients \(\mathcal I Q\). Orthogonality and (KT2) give isometry and \(PU=UK\) for the half-time heat \(K\). For a low input \(p\) and observed \(s\), (KT1) gives the correct constant or low coefficient when \(q=p+s\) is low. When \(q\) is high it is a boundary frequency with \(\alpha_q=1\). Its conditional coefficient is \(p_0^{-1/2}\) at heads, zero elsewhere, exactly \(\mathcal I Q e_q\) in the high channels. Here \(e_q\) denotes the unit Fourier coordinate. For a high input the high coefficient after multiplication is the lift of \(C_s'Q\), in signed notation. The propagated result is correct by (KT2). A low output \(p\) from high \(q\) requires \(p=q+s\), forcing \(\alpha_q=1\). Its coefficient is \(1/p_0\) at heads and zero elsewhere, by the lift and (KT1). The first \(E_*\) of \(B_1\) sends this to one on all clusters. A high input cannot produce the constant since \(-s\) is low. All other claimed zero coefficients follow by (KT1) and the signs on nonheads. This proves
\[
                   P M_{Y_s}U=UK M_{\chi_s}.
\]

Take \(P^2\) for the actual step at time \(\tau\). It is positive semidefinite, and positive holding gives the required neighbor support. The spectral norm bounds prove the entire cutoff claim. The identities yield every stationary positive-gap word. The duplication and full lattice assignment of KL Section 7 give bounded Euclidean jumps and positive probability at every lattice site.

Finally consider an input above a Fourier radius \(N'\) beyond the fixed auxiliary division and head frequencies. On the principal channels ordinary phases multiply the labels pointwise, by the choice in Section 2.1. On every remaining channel only uniform boundedness of the observed values and the tail Gram bound for \(Q_{\rm other}\) are needed. In particular, the operator norm of the omitted product terms is at most \(C\|Q_{\rm other}|_{|p|>N'-C}\|\). The latter is \(O(1/L(N'))\) by the actual radial amplitudes \(b_p\), with constants for the now fixed \(H\). The principal error is \(O(1/L(N'))\) by the neighboring profile estimate. Thus the same Fourier-ball truncation as for KL and KL-log gives the claimed singular values. This proves KT. \(\square\)

The result supplies an individual graph and step at each specified time. It does not assert a single family of commuting compact-defect transitions for an interval of times. The angular head argument here uses the signed Fourier multiplication rule on a torus. The earlier long-step result KL-log covers finite flat quotients directly.


## 6. Removing the time restriction for finite flat quotients

**Corollary KTQ.** The same result, at each arbitrary positive time and in both dimension ranges, holds on every closed flat \(d\)-manifold with a complete finite band containing nonconstants.

**Proof.** Use the finite torus covering of [TF](../reconstruction_20261226/dimension_bands_flat.md) with deck isometry group \(G\). Write its elements \(g\theta=M_g\theta+t_g\), and let \(s_*\) be the cutoff energy. Use all nonzero covering-torus frequencies of energy at most \(s_*\) as \(\mathcal O\), including noninvariant ones, and \(\beta=e^{-\tau s_*/2}\). Use the \(G\)-invariant norm
\[
             \|p\|_*=\max_{g\in G}\|M_g^\top p\|_\infty
\]
for the low set \(\mathcal L\), the boundary index \(j_p\) and the near/outer split in Section 4. Take \(J_0\) large enough in this norm. The preceding construction is unchanged up to fixed constants. Indeed this integer-valued norm on lattice points is equivalent to the sup norm, the low set is contained in the sup-norm cube of radius \(H\), the width \(W_0\) can dominate the fixed transformed correction diameters, and all uses of the one-step bound on \(j_p\) follow by the triangle inequality. When passing from the frequency windows to the outer split, \(\|p\|_*\ge |p|/\sqrt d\). The initial radius can therefore be increased by a fixed factor depending on \(d,G\) so that all nonzero raw incidences lie beyond the outer split. All polynomial and exponential estimates persist.

Let \(P_{\rm cov}\) be the resulting half-time operator before any projection. The low nonconstant conditional label space at each cluster is identified by its orthonormal labels with the corresponding torus low space. On this block apply the orthogonal averaging projection
\(\Pi_G f=|G|^{-1}\sum_{g\in G} f(g\theta)\)
to the frequency coefficients, identically at every cluster. Extend this operator as identity on the mean and all other blocks and call it \(\mathcal P\). It commutes with \(P_{\rm cov}\), since the low space is \(G\)-invariant and the diagonal heat multipliers commute with \(\Pi_G\). Thus \(P_{\rm inv}=\mathcal P P_{\rm cov}\) is self-adjoint, fixes one and removes every noninvariant low coefficient. The high block needs no projection.

Check entry signs again, since a projection in coefficient space need not be positive in site coordinates. In the low contribution of Section 5 replace the sum by
\[
 \frac1{|G|}\sum_{g\in G}\sum_{p\in\mathcal L\setminus\{0\}}
 \lambda_p e^{\mathrm i p\cdot t_g}
    Y_{M_g^\top p}(x,\mathrm{site})\,
                  \overline{Y_p(y,\mathrm{site}')}.
\]
For the ordinary angles this is the average of the truncated heat densities from \(g\theta_x\) to \(\theta_y\), with the unit term handled separately. Each full density has lower bound \(c_*\). The same summable estimate applies to the phase perturbation at every \(g\), since \(M_g^\top p\) stays in the low set. Therefore the positivity proof, including the lower bound by a multiple of \(B'\), holds verbatim.

For invariant inputs the original isometry \(U_{\rm cov}\) has invariant low coefficients at every cluster. Both the heat image of an invariant input and its heat image after multiplication by an invariant observed function are invariant. Postcomposing the two propagated identities by \(\mathcal P\) leaves their right sides unchanged. Restrict \(U_{\rm cov}\) to invariant functions, identified with quotient functions. All noninvariant low labels now have eigenvalue zero. The remaining norm and cutoff bounds are unchanged. Square \(P_{\rm inv}\) and use the same lattice placement. The multiplier errors on the quotient are restrictions of the corresponding errors on the covering torus, so their upper bounds persist. This proves KTQ. \(\square\)

Here the torus comparison is used to construct the quotient comparison. Invariance is imposed on the finite low coefficient block only, with a separate entrywise proof. No action of the deck group on the lattice sites is required.



## 7. Verification

[The angular law check](kernel_anytime_checks.py) uses 280 oriented two-dimensional triples, including mixed signs. It enumerates all observed fourth-root assignments and computes the exact conditional second-moment matrices by a numerical spectral square root. The maximum absolute covariance residual was below \(1.7\cdot10^{-15}\), the compressed cubic residual below \(10^{-15}\), and a separate weighted angular overlap check gave a residual below \(2.3\cdot10^{-16}\). The script uses two sampled high shells, with small prescribed perturbations. It verifies the local matrix identities and their signs. The existence of the infinite models, choice of the auxiliary cutoff, positivity domination and quotient projection rely on the proofs above, not on a finite truncation.



## 8. A dimension criterion with lattice competitors only

Suppose the original data at the specified time have a full-rank closed flat realization of dimension \(d\), meaning the retained evaluation has differential rank \(d\) at some point. Fix any positive lattice spacing. Then
\[
 d=\inf\{p\ge1:\ \text{some finite-dimensional Euclidean lattice realization}
        \text{ has all forced errors in }S_p\}.
\]
The comparison includes the whole retained band, the same time and all positive-gap words. One may require full lattice support of the probability, all nearest-neighbor edges, bounded jumps and a positive semidefinite step. The infimum is attained exactly for \(d>1\). With first Lorentz index \(d\), the same class of competitors succeeds simultaneously for every secondary index greater than one and fails at one.

Indeed the direct rank obstruction of H3 and its reached-space version apply to every competitor regardless of geometry. KTQ supplies the opposite inequality and attainment where stated. In particular this test needs no thinning of the observation times. In the torus basis-phase case, the stronger [KF](kernel_freedom.md) obstruction still gives a separate condition on the ambient lattice dimension of every compact-error competitor.
