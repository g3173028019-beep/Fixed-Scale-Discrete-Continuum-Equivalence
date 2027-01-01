# Alternating cuts recover the directed placement dimension

## 1. The lower bound

**Theorem AC.** Let \(K_s=e^{-sL}\) be the heat family of a closed connected smooth probability-volume manifold. Use a fixed finite set of bounded real marks including \(1\), allowing complex linear combinations. Suppose a countable stationary directed model matches every positive mixed word, with bounded site marks, one common stationary probability \(\pi\), and steps \(P_s\) of bounded jump at fixed positive spacing. Let \(S\) be the measured time set. It suffices that \(S\) contain a compact subset of \((0,\infty)\) carrying a probability \(\sigma\) with
\[
                 \sigma([x-r,x+r])\le C r^\alpha
                    \quad(x\in\mathbb R,\ 0<r\le1),\qquad \alpha>0.
                                                                    \tag{AC1}
\]
This includes any nondegenerate compact interval and ordinary positive-dimensional self-similar Cantor schedules. Count jumps in the undirected union of the step supports, writing \(V(l)=\sup_x |B_l(x)|\). Assume
\[
  \log N_\pi(e^{-u})=o(u),\qquad
  N_\pi(\eta)=\min\{|F|:\pi(F^c)\le\eta\}.                         \tag{AC2}
\]
For every \(m\ge1\), the continuum propagated space
\[
 W_m=\overline{\operatorname{span}}\{
      K_{s_1}M_{i_1}\cdots K_{s_r}M_{i_r}1:
                      0\le r\le m,\ s_j\in S\}
\]
satisfies the **exact rank bound**
\[
                         \dim W_m\le V(2m+1).                     \tag{AC3}
\]
Here \(M_i\) means multiplication by the \(i\)-th smooth mark. No analytic, continuity, spectral or commutation condition on the **hidden** family enters the proof. The stationary law can have infinite support with no finitely supported signed preparation.

If \(d\) linear combinations of the marks have independent differentials on some chart, then
\[
              \binom{m+d}{d}\le V(2m+1),\qquad n\ge d             \tag{AC4}
\]
for a separated placement in \(n\) dimensions. In particular **the minimum in (C12) of [the directed construction](construction.md) is \(d\)** for a separating band on the flat \(d\)-torus, the round sphere, real projective space and their products covered there. On the square four-torus it is exactly four. The statement uses a nondegenerate interval for general bands. Section 4 also proves a one-time version for the homogeneous experiments with local selectors.

Indeed (C12) implies a strictly contracting centered norm at any one measured step. From an atom \(o\), the \(k\)-step law is supported in a radius-\(Ak\) ball in spacing units. Its density minus one has norm at most \(\|P_s|_{\mathbf1^\perp}\|^k/\sqrt{\pi_o}\) since densities evolve by the adjoint. The squared norm bounds the stationary mass outside this ball. Packing gives \(N_\pi(e^{-u})=O((1+u)^n)\), which is stronger than (AC2). Either orientation of the band action together with a reducing centered norm bound suffices for this application. The directed steps can have substantial stationary circulation.

For (AC4), the span defining \(W_m\) is unchanged if each time ranges over all positive reals. Test its orthogonal complement against each word, continuing one time at a time by scalar analyticity and a positive accumulation point of \(S\). Consequently every \(W_m\) reduces each heat step, since the leftmost time can absorb an additional wait. As \(K_s M_i W_m\subset W_{m+1}\), injectivity and reduction give \(M_i W_m\subset W_{m+1}\). Thus every polynomial of total degree at most \(m\) in the \(d\) selected coordinates belongs to \(W_m\). Such polynomials are independent on the indicated chart. Packing gives \(V(l)\le(1+2Al)^n\), after increasing \(A\) to at least one. Every microscopic word uses only measured positive steps, at the original spacing.

**Derivative and algebraic ranks.** For smooth marks, (AC3) makes every \(W_m\) finite dimensional and hence \(L\)-invariant by reduction. If \(f,g\) act by multiplication with depth costs \(p,q\), so that \(M_f W_m\subset W_{m+p}\) and similarly for \(g\), then \(fg\) and \(\nabla f\cdot\nabla g\) both cost at most \(p+q\). For the latter use \([M_f,[L,M_g]]=2M_{\nabla f\cdot\nabla g}\) for the nonnegative Laplacian. Any \(r\) algebraically independent elements of the resulting gradient algebra of fixed maximal cost \(c\) give \(\binom{m+r}{r}\le V(2cm+1)\), so \(n\ge r\). This covers independence created by derivatives even when the original coordinates miss some directions.

## 2. Why many cuts cost only one preparation

Fix \(D\) independent finite linear combinations defining \(W_m\), and orthonormalize their values on \(1\). Write the resulting operators as \(W_1,\ldots,W_D\), so
\[
                      \langle W_i1,W_j1\rangle=\delta_{ij}.
\]
Subscripts on these operators are labels, distinct from the depth in (AC3). Each summand starts at its left end with a heat step, or is the identity. Use real combinations for real data, or close the alphabet under conjugation. On the hidden model evaluate a formal \(W_i^*\) by the **reversed continuum list** with conjugated coefficients and letters, running the same forward hidden steps. It need not be the hidden adjoint. The model in reverse time also matches these words by stationary reversal and continuum self-adjointness.

For \(\mathbf i,\mathbf j\in [D]^k\) put
\[
 B_l=\begin{cases}
       W_{i_l}^*W_{j_l}& l\ \text{odd},\\
       W_{j_l}^*W_{i_l}& l\ \text{even},
      \end{cases}
\qquad
 H_k(z)_{\mathbf i,\mathbf j}
       =\langle 1,B_1 K_z B_2 K_z\cdots K_z B_k1\rangle .          \tag{AC5}
\]
It is a \(D^k\)-square matrix. Its entries use strictly positive gaps for measured \(z\), since the central join in each pair has the heat steps of the two propagated halves and distinct pairs have the extra step \(K_z\). The expansion can use blanks. The argument below only uses bounded costs at each fixed \(m,D\).

On the hidden side cut **between** \(W^*\) and \(W\) in every pair, with site indices \(x_1,\ldots,x_k\) on the cuts. For example the blocks for four pairs, evaluated by the formal lists, are
\[
 \pi W_{i_1}^*\ \big|\quad
 W_{j_1}P_zW_{j_2}^*\ \big|\quad
 W_{i_2}P_zW_{i_3}^*\ \big|\quad
 W_{j_3}P_zW_{j_4}^*\ \big|\quad
 W_{i_4}1 .
\]
Every block uses row indices alone or column indices alone. For a fixed tuple of cut sites the contribution is a single outer product. Every next cut lies in \(B_{2m+1}(x_l)\). Hence the matrix \(H_k^F(z)\) retaining \(x_1\in F\), for finite \(F\), satisfies
\[
       \operatorname{rank}H_k^F(z)\le |F| V(2m+1)^{k-1},\qquad
       \|H_k(z)-H_k^F(z)\|\le C_0^k\pi(F^c).                     \tag{AC6}
\]
For the norm bound, absolute values of each expanded word are dominated by its absolute coefficient times the product of its mark sup norms and the corresponding stochastic path. Summing over paths landing outside \(F\) at the first cut gives the factor \(\pi(F^c)\) by stationarity, even for mixed steps. Absorb \(D^k\) from entrywise to operator norm into \(C_0^k\). The constant depends on the finite lists and the bound on the hidden marks. Every expansion is absolutely convergent.

The one-preparation factor \(|F|\) is paid once for \(k\) independently chosen indices. Counting a separate initial support for every pair would lose the conclusion. It remains to prove that some measured \(z\) keeps at least half the singular values of \(H_k(z)\) above \(e^{-C_1 k}\), with constants allowed to depend on the original finite lists.

## 3. Passing the rank through a measured set of waits

Take \(M=D\max_i\|W_i\|^2\ge1\), \(N=D^k\). For \(\Re z>0\) the matrix \(H_k(z)\) is holomorphic and \(\|H_k(z)\|\le M^k\). We first show that one fixed positive real \(z_*\) sufficiently large has \(\|H_k(z_*)^{-1}\|\le2^k\) for **all** \(k\).

Write \(K_{z_*}=\Pi+R\) with \(\Pi\) the projection onto the unit. Pick \(z_*\) so large that \(\|R\|\le1/(8M^2)\) and \(z_*>\max\operatorname{supp}\sigma\). Denote by \(H_{l,k}\) the matrix for \(k\) consecutive pairs starting with position \(l\), keeping the indicated parity. The zero-length matrix is the scalar one. Let \(J_{l,h}\) be the corresponding \(h\)-pair matrix with every intervening gap replaced by \(R\). Then
\[
  J_{l,1}=I_D,\qquad \|J_{l,h}\|\le M^h\|R\|^{h-1},\qquad
  H_{l,k}=\sum_{h=1}^k J_{l,h}\otimes H_{l+h,k-h}.               \tag{AC7}
\]
The identity classifies terms by the position of their first projection \(\Pi\), or by its absence. By induction the ratios
\[
           H_{l,k}(I_D\otimes H_{l+1,k-1})^{-1}
\]
have inverse norm at most two. The assertion for \(k=1\) is immediate. In (AC7) right multiply by the indicated inverse. The first term gives the identity. For \(h\ge2\) the factor
\[
    (I_{D^{h-1}}\otimes H_{l+h,k-h})H_{l+1,k-1}^{-1}
\]
has norm at most \(2^{h-1}\) by telescoping the preceding inverse ratios with the proper identity factors. Thus the total error from the identity is at most
\(\sum_{h\ge2}M^h(2\|R\|)^{h-1}\le1/2\).
This proves the induction and the desired inverse bound by another telescoping product.

Apply scalar holomorphic propagation to \(F(z)=\det H_k(z)\). We have \(|F|\le M^{kN}\) and \(|F(z_*)|\ge2^{-kN}\). For completeness the potential
\[
        u(z)=c\int\log\left|\frac{z+x}{z-x}\right|d\sigma(x)
\]
is positive harmonic in the right half-plane off the compact support, continuous up to that support, zero on the imaginary axis and tending to zero at infinity. Indeed the singular logarithm on distances below \(r\) has uniformly vanishing integral by (AC1) and summing dyadic annuli. Take \(c>0\) sufficiently small that \(u\le1\). The subharmonic maximum principle applied off the support to
\[
      \log(|F(z)|/M^{kN})+
           u(z)\log\big(M^{kN}/\sup_{\operatorname{supp}\sigma}|F|\big)
\]
gives \(\sup_{\operatorname{supp}\sigma}|F|\ge e^{-C_2 kN}\), since \(u(z_*)>0\). The supremum cannot vanish by the identity theorem. At a maximizing \(z_k\) at least \(N/2\) singular values are \(\ge e^{-C_1 k}\) for \(C_1>2C_2+\log M\), by bounding every other singular value by \(M^k\).

If \(D>V(2m+1)\), choose \(F_k\) with \(\pi(F_k^c)\le e^{-C_3k}\) for \(C_3>C_1+\log C_0\), and \(|F_k|=e^{o(k)}\) by (AC2). Then (AC6) at \(z_k\) gives rank less than \(N/2\) for large \(k\) with error less than \(e^{-C_1k}\), a contradiction. This proves (AC3), also when arbitrarily large \(D\) could initially have been chosen. The only continued functions in this proof are those of the prescribed continuum.

## 4. A single measured step with exact local selectors

Suppose at one step there are \(D=D_m\) pairs of operator polynomials with
\[
                     T_i W_j 1=\delta_{ij}\mathbf1                \tag{AC8}
\]
pointwise, each of length at most \(L_m\). All compositions \(T_i W_j\) and their concatenations with one extra blank step between pairs are required to be valid positive-gap words after expansion. Use \(T_i\) instead of \(W_i^*\) in §2. With this replacement \(H_k\) is the identity matrix **for every \(k\)**, by applying (AC8) starting on the right. Thus §3 is unnecessary and (AC2) implies
\[
                             D_m\le V(2L_m+1).                     \tag{AC9}
\]
The [homogeneous selector](../dcet-fractals-chaos/general-selector.md), §6, supplies \(D_m=\binom{m+d}{d}\), \(L_m=O(m)\), with absolute coefficient costs \(e^{O(m^3)}\) on the homogeneous separating quotients considered there. Only the continuum part of that proof is used. In particular \(n\ge d\) follows from a **single** observed heat step and the concentration (AC2) in these cases.

Here is a direct torus construction, also for an oblique metric. Use a lattice basis for the subgroup generated by the available character frequencies, of rank \(d\). Its step multiplies characters by \(e^{-Q(p)}\) with \(Q\) a positive definite quadratic form and \(B_Q\) its polar form, \(B_Q(p,p)=Q(p)\). For \(p\in[-m,m]^d\cap\mathbb Z^d\) use \(O(m)\) available shifts from zero to \(p\), each followed by one heat step. Divide by the accumulated positive heat factor to get \(W_p1=e_p\), at coefficient cost \(e^{O(m^3)}\). The first part applied by \(T_q\) shifts back by \(-q\) with the corresponding normalization at \(q\). The remaining input has frequency \(v=p-q\).

For each \(a\in[-2m,2m]^d\cap\mathbb Z^d\) use a zero-net-shift loop of common length \(L=O(m)\) whose partial sums have sum \(-a\). Indeed write \(-a\) as a sum of \(O(m)\) available shifts. Each individual shift followed by its opposite contributes just the first shift to the sum of partial sums. Pad with blanks. If the partial sums are \(v_j\), the loop multiplier after division by \(e^{-\sum_j Q(v_j)}\) is
\[
                      e^{-L Q(v)} e^{2B_Q(v,a)}.
\]
Linear combination gives multiplier \(\mathbf1_{v=0}\) on the specified difference box. To verify this, the matrix with entries \(e^{2B_Q(v,a)}\) is the product of positive diagonals \(e^{Q(v)},e^{Q(a)}\) and the Gaussian matrix \(G_{va}=e^{-Q(v-a)}\). The latter has a uniform positive lower bound as a quadratic form. Integrate the squared trigonometric polynomial against the positive Gaussian density whose Fourier transform gives these entries, restricting to one fundamental cube and using its positive minimum. Thus the inverse column at zero has bounded one-norm by Cauchy–Schwarz and the outer Gaussian factors. All loops are valid positive-gap operators. The normalization of the backward shift, the loop and expansions of the available letters together cost at most \(e^{C m^3}\). This gives (AC8) for \((2m+1)^d\) labels.

The torus rank here is the visible lattice rank. An incomplete observation that ignores a subtorus does not give the ambient dimension from this argument.

## 5. What persists without concentration

There is a severe cost for violating (AC3) or (AC9), even without any stationary tail hypothesis. Use separated Euclidean placement. In the mixed case fix \(m,D\) with \(D>V(2m+1)=V_*\). In the single-step case fix (AC8) with \(D>V(2L_m+1)=V_*\). Whenever \(n<d\) such fixed choices exist in the respective settings. Write
\[
 {\cal J}_s(F^c)=\sum_{x\notin F,y}
                  |\pi_x P_s(x,y)-\pi_y P_s(y,x)|.
\]
Then for some \(c,\beta>0\), **every finite set** \(F\) satisfies
\[
        2\pi(F^c)\ \ge\ \sup_s{\cal J}_s(F^c)
                     \ \ge\ c(1+|F|)^{-\beta}.                   \tag{AC10}
\]
The supremum needs only times in the tests, one prescribed step for §4. In particular no rearrangement of the stationary masses has superpolynomial tail. For one step (AC10) strengthens the stretched-exponential circulation bound of [D0a](../dcet-fractals-chaos/directed.md).

**Proof.** Let the distance unit be the prescribed spacing and \(A\ge1\) a jump cap. For the matrices of §§2–4 the continuum singular-value estimate is valid for each \(k\) at some measured joining time \(s_k\). In the single-step case use \(s_k=s\). Keep the entries now as word columns before taking stationary expectations. In **both** hidden orientations use the same forward lists, once with \(P_s\) and once with \(P_s^*\). Their supports have the same undirected ball cap.

Prepend \(q=\lceil C_4 k\rceil\) copies of one fixed measured step to each list. On the continuum this does not alter the matrix of stationary expectations. The extra propagation damps every centered part in \(L^2\) by \(e^{-c_0 q}\), where \(c_0>0\) is fixed. After pairing the matrix against arbitrary unit vectors \(u,v\) on the left and right, the column before this extra propagation has sup norm at most \(C_5^k\) on both sides of the comparison, by the bounded lists and \(\|u\|_1,\|v\|_1\le D^{k/2}\). Choose \(C_4\) so that \(2 C_5^k e^{-c_0 q}\le e^{-C_1k}/4\), where \(C_1\) is the singular-value cost of §3, taken to be zero for §4. Let \(L\le C_6 k\) bound the resulting total length.

For starting sites in \(B_L(F)\), all first cuts in the augmented lists lie in \(B_{2L}(F)\). The **column-index factors** of the outer products in §2 are independent of the starting site once the tuple of cut sites is fixed. Indeed the first block, which carries the starting site and the new prefix, has a row index only. Thus one vector \(v\) killing all these column factors makes the resulting matrix times \(v\) vanish at every such starting site. The two orientations together require at most
\[
        2|B_{2L}(F)| V_*^{\,k-1}
                    \le C_7 |F|(1+k)^n V_*^{\,k-1}
\]
linear constraints. Take \(k=\lceil C_8\log(2+|F|)\rceil\) with \(C_8\) large. Since \(V_*<D\), this is strictly below \(D^k/2\). There is consequently a unit \(v\) satisfying them in the large right singular subspace of the continuum matrix \(H_k(s_k)\). Choose \(u=H_k(s_k)v/\|H_k(s_k)v\|\), and put \(b=u^*H_k(s_k)v\ge e^{-C_1 k}\).

Contract the augmented word columns with \(u,v\), divide by \(b\) and subtract one. Write \(Z^+,Z^-\) for the two hidden columns and \(Z\) for the continuum column. Both hidden columns equal \(-1\) on \(B_L(F)\), they are bounded by \(C_9^k\), and \(\|Z\|_2\le1/4\) by choice of the prefix. Their pairing is an observed word combination,
\[
                     \langle Z^-,Z^+\rangle_\pi=\|Z\|_2^2 ,
\]
because the two halves look into opposite time directions and the extra initial steps ensure a positive central gap. Complex conjugation on the left uses the conjugate letters.

Outside \(B_L(F)\) the named paths cannot visit \(F\). Replacing steps one at a time, bounding the suffix in sup norm, and integrating the prefix against the common stationary law gives
\[
            \|Z^+-Z^-\|_1\le C_{10}^k\sup_s{\cal J}_s(F^c).
\]
In detail, after absolute values each prefix is dominated by an ordinary stationary path kernel times its mark bounds. The replaced row difference integrated on the exterior then costs at most the indicated circulation. All coefficients, the normalization and the number of replacements are absorbed in \(C_{10}^k\). Inside the neighborhood the difference is zero. Hence
\[
    \pi(F)\le\|Z^+\|_2^2\le 1/16+C_{11}^k\sup_s{\cal J}_s(F^c).
\]
For \(\pi(F)\ge1/2\) this proves (AC10). Otherwise enlarge \(F\) by one fixed finite set of mass at least half and use monotonicity, changing the constant. The other inequality follows by stationarity.

**Entropy production.** Let \(a_{xy}=\pi_xP_s(x,y)\). On unordered edges meeting \(F^c\) let
\[
   {\cal E}_s(F^c)=
   \sum_{\{x,y\}:\,\{x,y\}\cap F^c\ne\varnothing}
       (a_{xy}-a_{yx})\log(a_{xy}/a_{yx})
\]
with the usual zero or infinite conventions. Since \((u-v)\log(u/v)\ge2(u-v)^2/(u+v)\), Cauchy–Schwarz and \(\sum_{\{x,y\},x\ne y}(a_{xy}+a_{yx})\le1\) give \({\cal E}_s(F^c)\ge {\cal J}_s(F^c)^2/2\). Therefore a placement deficit forces a polynomial exterior cost in stationary entropy production as well. No entropy production of the observed reversible heat process is implied.

## 6. A quantitative finite-record consequence

Assume the homogeneous tests of §4 with \(D_m\ge c m^d\), \(L_m\le C m\), and the stated \(e^{C m^3}\) costs. Suppose ordinary finite-alphabet word errors through length \(N\) are at most \(\delta\) individually. Use fixed expansions of the marks in that alphabet. Assume a uniform centered norm bound \(\theta<1\) at the observed step and a jump ratio \(A\ge1\). If a separate transition supplies this norm bound on the same stationary masses, use the larger jump ratio of the two transitions. Set
\[
        U=\log(1/\delta),\qquad H=\min\{N,U^{1/3}\},
\]
with infinity allowed. For \(n<d\) and large finite \(H\),
\[
       A\ \gtrsim\
        \left(\min\left\{\frac{N}{\log(2+H)},
                    \left(\frac{U}{\log(2+H)}\right)^{1/3}\right\}
         \right)^{d/n-1}.                                         \tag{AC11}
\]
This estimate requires neither a finite preparation nor any conditional continuation. The constants depend on the norm bound. In (C12) for one fixed time the complete nonconstant band gives a common such bound.

To see uniform concentration even if the largest atom varies, use the reversible kernel \((P+P^*)/2\) of the step supplying the bound. Every set of mass at most half has exterior \(A\)-neighborhood of mass at least \((1-\theta)/2\) times its mass by the indicator Dirichlet form. About an atom of maximal mass \(p\), successive radius-\(A\) enlargements therefore grow by \(1+c\) up to the first crossing of mass \(1/2\). Packing bounds the mass after \(j\) enlargements by \(p(1+2Aj)^n\), so the crossing occurs by \(C\log(2+A)\) enlargements. Thereafter complementary masses decrease geometrically by applying the same estimate to the complement of the enlarged ball. Thus mass \(1-e^{-u}\) is carried by at most \(C[A(\log(2+A)+u)]^n\) sites for \(u\ge1\).

Choose \(k=\lceil\log(2+H)\rceil\) and \(m\) the integer part of a sufficiently small constant times the minimum in (AC11). The expanded alternating matrix uses at most \(Ckm\) ticks. Its deviation from the identity in operator norm is at most \(e^{Ckm^3}\delta\), by the coefficient costs and the matrix size. Restricting the first cut to a set of mass \(1-e^{-C'km^3}\) costs at most \(1/4\) more for \(C'\) large. Choosing the constant in \(m\) small keeps the first error below \(1/4\) and the length below \(N\). Thus the cut matrix has full rank. Equation (AC6) gives
\[
     (c m^d)^k\le C[A(\log(2+A)+C'km^3)]^n
                               (C A m)^{n(k-1)} .
\]
We may assume \(A\le H^{d/n}\), since otherwise (AC11) already holds. All remaining polynomial factors in \(H\) have bounded \(k\)-th roots. This proves (AC11). When both bounds are infinite one instead takes arbitrarily large finite horizons.

## 7. Check of the probability-recovery argument

I found no gap in [common.md, §§6–8](common.md). The following points justify the uses of stationarity and noninvertibility that matter there.

* In (18) the conditional numerator fixes the \(Z\)-prefix and the \(U\)-suffix, because \(U\) refines \(Z\). The mutual information of these pieces is bounded by \(H(U^k)+H(U^{N-k})-H(U^N)=o(N)\) uniformly in \(k\). The grid proof therefore gives the full prefix needed there. In the conditional Jensen bound, use weights \(\Pr(w)s_w/s\) on the positive good masses to estimate the term \(-\sum_w\Pr(w)s_w\log q_w\).
* In (21) an upper tower level cannot be entered from outside the preceding level. For the preimage tower, the full preimage of level \(j+1\) is level \(j\). Hence bottom indicators locate all complete traversals even for an endomorphism. The preceding block receives only information from its future. Exact mass correction uses nonatomicity and leaves the stated conditional entropy bound valid.
* In §8 the forward hitting saturation \(\bigcup_{j\ge0}T^{-j}D\) is invariant modulo null sets since its preimage is included in it with the same measure. Restricting the Pinsker algebra to this saturation still gives only zero-entropy events. For equivalent finite invariant measures, the conditional-expectation identity for their Radon–Nikodym derivative and strict convexity of \(e^{-s}\) indeed force that derivative to be invariant, including for noninvertible maps. Thus the numerical weights recover the unnormalized visible measure.
