# Independent audit of the joint radial construction in dimension four

**Verdict.** The sparse conjugation, radial corrections, moving-row cancellation, quantitative placement and common conditional laws in [MD](mixed_device.md), [radial device](mixed_device_radial.md) and [DF](mixed_device_fold.md) support the claimed \(r+2\) bound, with the corrected convention on generator times, verified in Section 7. I checked the formulas, including the transfer of estimates to the common cell motion, rather than inferring the result from polynomial ball growth. The proof does not require global commutation of the hidden operators.

## 1. Matching the two squarings

In the version first read, MD called the generating times \(\sigma_a\), requested half-time steps, and also used \(x_{a,i}=\eta^{-1}\exp(-\sigma_a\lambda_i/2)\) from (D2). Squaring the radial action then gives \(\exp(-\sigma_a\lambda_i)\), a factor of two in the time compared with the requested half-time action. This must be settled before composing the final steps. The following convention preserves (D2), (D12), the approximation scales in MD Section 5 and the stated norm bound as written.

* Choose positive generator durations **\(2\sigma_a\)** such that every listed time is \(\sum_a n_a\,2\sigma_a\), \(n_a\) nonnegative integers. The rational-simplex argument supplies these durations, and dividing them by two defines \(\sigma_a\).
* Use the positive numbers \(\sigma_a\) in the radial construction and in the common heat-density and cutoff tests of FE. The radial scale is \(\eta=e^{-\sigma_*R/64}\), \(\sigma_*=\min_a\sigma_a\). Thus
\[
       S_a Q=\eta^2(J'_a)^2 Q=Q\operatorname{diag}_i(e^{-\sigma_a\lambda_i}),
               \qquad \|S_a\|\le4e^{-\sigma_*R/32}.
\]
The common stochastic steps have \(P_a U=U K_{\sigma_a}\).
* If \(D\) contains \(n_a\) copies of each \(P_a\) in any fixed order, then \(D^*D\) restricts on the transported smooth space to heat for \(\sum_a 2n_a\sigma_a\). Each half-generator step is self-adjoint and reduces that space. No hidden commutator is used.

Equivalently one can pass the literal half-generators into every radial formula and change the quantitative constants consistently. The first convention is used throughout this audit.

## 2. Radial estimates and the last shell

The Jacobi form is nonnegative of norm at most one by the norm of the weighted shift with weights \(0<b_j\le1\). Its kernel is exactly the span of \(p\), and the off-diagonal entries are nonzero, giving cyclicity of the initial coordinate. The atom at zero has mass \(\|p\|^{-2}\). The recurrence with signs positive at zero gives \(P_k^0(0)=p_k\). Infinite support persists after any finite positive power weight.

For support through \(m\), write \(z_{m+1}=0\). Telescoping \(z_j/p_j\) toward \(m+1\) gives
\[
 \sum_{j=0}^m |z_j|^2
 \le (m+1)^2 p_{m+1}^{-2}\sum_{a=1}^{m+1}|z_a-b_a z_{a-1}|^2 .
\]
This proves the factor 4 in \(\delta_m\). The moment quotients for \(P^2d\mu\) increase by Cauchy–Schwarz, proving (D3) in all the weighted systems. Since zeros are eigenvalues of compression to lower polynomial degrees, they belong to \([\delta_m,1]\) through degree \(m+1\). For evaluation in degree at most \(k\le m\), (D3) gives (D4) by the extremal norm definition. The diagonal Christoffel–Darboux identity and root bounds give
\[
       K_{k-1}^\ell\le(2m/\delta_m)
                  P_k^\ell(0)\sqrt{K_{k-1}^\ell}.
\]
Combining with the added squared term proves (D5). At \(0\le t\le\delta_m/(2(m+1))\), the product of the factors \(1-t/\xi\) lies between \(1/2\) and 1. These facts give (D6) both for equal radial polynomial degree and for the degree lowered by one.

In (D8) the total geometric index is \(m=k+\ell\), not the ordinary polynomial degree \(2k+\ell\). The two upward angular terms have radial polynomial degrees \(k,k-1\), by orthogonality in the measure with one additional power of \(t\). By transposition the two downward terms have degrees \(k,k+1\). Only the first upward term exits at the last geometric level. The angular labels change by at most one in each coordinate by the sphere recursion. The branch \(r=2\) uses the real sine and cosine pair, with just the constant at degree zero.

At \(L_i\) both ratios in (D9) use (D6) times \(\rho_i\). Since \(L_i=O_B(R^2+i)\) and \(\log\delta_m^{-1}\le2\alpha\sqrt{m+1}+O_\epsilon(\log(m+2))\), choose \(\alpha\) small before \(\epsilon\) and then \(R\). The root range is valid at every \(m\le L_i\). Insert (D10) in the degree-\(\ell\) row. The added diagonal and lower angular block contribute
\[
      D_\ell\big(\omega_a Y_\ell-C_{a,\ell-1}Y_{\ell-1}\big)
                     =D_\ell C_{a,\ell}^*Y_{\ell+1}.
\]
The transpose of the block above contributes \(h_{\ell+1}A_{\ell+1} C_{a,\ell}^*Y_{\ell+1}\), restoring exactly \(b_{L_i-\ell,\ell} U_\ell C_{a,\ell}^*Y_{\ell+1}\). This also covers \(\ell=0,L_i\) with absent terms omitted. The negative sign in \(h_\ell\) is essential. Downward induction gives \(|D_\ell|\le2\varepsilon_i A_\ell\), since the upper term is bounded by \(2\varepsilon_i^3 A_\ell\). The resulting norm bound on both off-diagonal strips and the diagonal gives \(\|J_{a,i}\|\le2\).

The \(k=\ell=0\) entry is 1. For \(\ell=0\) the squared mass is bounded by \(\|p\|^2\). For positive \(\ell\), (D4) and the polynomial harmonic dimension bound give the geometric ratio \(\rho_i^2/\delta_{L_i}\). Its exponential smallness absorbs all \(L_i+1\) levels uniformly. Thus \(F_i^{-1}\) can be made uniformly close to 1. The absolute coefficient bound in (D11) follows from the root factorization, \(b=\ell+2j\), and polarization of the solid harmonic. The residual exponential in (D12) is sufficient because
\[
  \sigma_*\lambda_i/8-\sigma_* R/64\ge 3\sigma_*\lambda_i/32
\]
for \(\lambda_i\ge R/2\), and the cost per degree is at most \(2\alpha\sqrt{L_i+1}+O_\epsilon(\log(2+L_i))\). The choices above leave one positive constant uniform in \(R,i,m,\ell\).

## 3. Alphabet, ordering and the moving rows

Measurable barycentric weights of the smooth tuple give the positive effects by compression. The dyadic neighbor part of \(B^p-A^p\) costs at most twice the supremum of the neighboring block norms, by separating the two forward and backward shifts. The farther blocks tend to zero in Hilbert–Schmidt norm by (FE2) and Weyl counting. The uniform \(\|F^{-1}\|\) estimate then controls \(F^{-1} B^p F^{-1}-A^p\). The coordinate correction effects are positive when \(\|Z_p\|\le\delta\kappa/(2m_0)\). Their sum restores \(\delta I/2\), while the signed coordinate values restore \(Z_p\). The alphabet size is fixed before choosing the radial integer \(B\), so the order of choices is consistent.

At score \(T\ge1\) the packet count is bounded by \(q T\sum_{j\ge0}2^{-j/2}\), besides at most \(qT\) coordinate entries and \(q\) prescribed vectors. Below score 1 only coordinate entries occur. Applying each square root and taking orthogonal differences of the successive spans bounds row support by the list index, regardless of dependencies. The interleaved operator \(O\) is isometric since the effects sum to identity. Its terminal map \(OF\) compresses the alphabet exactly to \(B^p\).

### Elimination and recentering

In column \(i\) the bottom and top rotations occur at \(2i+1\) and \(L_i=Bq+(B+1)i\). Earlier columns cannot enlarge the support beyond \(B(q+i)\). Within a column the order is preserved. For \(i'>i\), a tie or reversal requires \(u'-u\ge(B+2)(i'-i)\), so the affected row pairs are disjoint. At a fixed time truncate to a finite column prefix large enough to include all operations through that time. The ordinary finite elimination isolates column \(i\) as a signed coordinate since earlier columns are orthonormal and isolated. At time \(L_i\) all remaining operations have column index greater than \(i\), and fix the first \(i\) rows. Inverting that suffix gives the claimed isolation at \(L_i\) for the reordered prefix. No limiting infinite product of unitaries is required.

For \(W_m y\) with input supported through \(p\), any nonzero component at \(u>p\) requires first crossings of all cuts \(j-1,j\) for \(p<j\le u\) in increasing time order. By the time formula \(Bq+(B+2)i-j+1\) their column indices strictly increase. The final crossing has label at least \(u-p\), hence
\[
              m\ge Bq+(B+1)u-(B+2)p+1 .
\]
Since \(d(m)=\max(0,\lfloor(m-Bq-1)/(B+1)\rfloor)\), this actually gives \(u-d(m)\le1+(B+2)p/(B+1)\). For \(u\le p\) this coarser bound holds immediately. This verifies (MD4) even if a vector had components on ended rows before restriction.

At fixed radial and angular labels the map \((x,w)\mapsto W_m(Ox+w)\) is unitary before deletion because \(w\) ranges over the entire perpendicular of \(\operatorname{ran}O\). The ended column span maps precisely onto the deleted rows. Its orthogonal complement maps onto exactly the remaining rows. The common uncorrected recurrence on the deficiency space is essential here. For a radial bond, \(W_{m+1}W_m^*=G_{m+1}\) transfers the continuing rows, since any extra index lost in going from \(m\) to \(m+1\) is already an isolated row at \(m\) and remains fixed. At fixed radial level the interior angular coefficient is scalar on the row factor and unaffected by the rotation. The terminal correction is on the signed coordinate just isolated. Thus each unsquared displacement is at most one in the original row and all radial and angular labels, and at most two in the recentered row. Squaring gives twice these bounds.

## 4. Moving-row analytic estimate

An active row of \(W_m O\) has norm at most one. It vanishes on ended columns and retains all packet cancellations. For a contributing index \(i\), (MD3)–(MD4) give \(u'\le C_B(i+q)\), and \(m\le L_i\). Thus \(q\le C_0 R^2\) and \(y=u'/q\) give
\[
              \sqrt{1+m+y}\le C(R+\sqrt i).
\]
This is a lower energy bound pointwise on the support of that row. Dropping the support restriction before using it would lose the needed decay in \(m\).

The constant contribution occurs only at \(\ell=0\). It is supported in \(u'\le C'_B q\) by (MD3)–(MD4), so \(p_m\) gives the needed decay there. For every positive degree \(b\ge\ell\), the monomial time \(s=\sum_j a_j\sigma_j/2\) lies between fixed positive multiples of \(b\). On its scale \(s_j\le s<2s_j\) the Taylor bound is valid since
\[
 e^{-(3/2)s_j\lambda+2|s-(3/2)s_j|\lambda}
                  \le e^{-s_j\lambda/2}\le e^{-s\lambda/4}.
\]
The retained terms all vanish against the row, since their support is bounded by \(C_B q(1+2^{j/2}K_j)\), strictly below \(u'\) for sufficiently small \(c_2\) and large fixed lower bound on \(y\). The zero-truncation case is included by \(2^{-K_j}\le2e^{-c y/\sqrt b}\). For bounded \(y\) use (D12) directly.

Sum the absolute errors in a fixed degree **before** taking the input norm. At every contributing index (D12) bounds that sum times \(|F_i z_i|\) by
\[
                2 |z_i|\exp[-c(y/\sqrt b+b\sqrt{1+m+y})].
\]
Row norm and Cauchy–Schwarz cost only \(\|z\|\), without any loss from the number of columns. For \(H=\sqrt{1+m+y}\ge1\), the minimum of \(y/\sqrt b+bH\) over \(b>0\) is a positive constant times \(y^{2/3}H^{1/3}\) when \(y>0\). Spend half the exponent there, and sum the other half over \(b\ge\max(1,\ell)\) for the bound \(C\exp[-c'(H+\ell)]\). This proves (MD5) uniformly.

## 5. Fold and spatial placement

In [DF](mixed_device_fold.md), put \(s=\sqrt p,\ w=\lfloor s\rfloor\). In a branch \(j\le t\le j+1\) the absolute slope of \(X\) is the square of its odd endpoint. Hence \(|X'|\asymp(1+t)^2\) and \(0\le X\le|X'|\). For \(t>1\), the coordinate derivatives at fixed \(u\) are
\[
       \partial_p(sX(t))=\frac{X(t)-tX'(t)/3}{2s},
                    \qquad \partial_p(st)=\frac{t}{3s}.
\]
They are bounded since \(t\le s^{1/3}\). At fixed \(p\), the absolute slope of \(sX(t)\) in \(u\) is bounded above and below on each branch. The two functions agree at the splice \(t=1\) and have bounded differences across branch changes. Integer changes of \(p\) also give bounded changes in \(Z(p)\) and \(w\). This proves the required Lipschitz estimate on the original grid.

For two preimages of one output, \(s_1,s_2\in[w,w+1)\). The third coordinate and the bound \(0\le Z(p)\le2w+1\) confine \(t\) to an interval of bounded length, meeting only boundedly many branches. On one branch the first output fixes \(|t_1-t_2|\le(1+|s_1-s_2|)/w\), using the slope and \(X/|X'|\le1\). Therefore
\[
         |s_1t_1-s_2t_2|\le
             2+\frac{2+(w+1)^{1/3}}{2w}|p_1-p_2|.
\]
The equal second outputs put the two \(p\)'s on the same branch of \(Z\), where its differences have magnitude \(|p_1-p_2|\). Equal third outputs bound this by \(1+|s_1t_1-s_2t_2|\). For large \(w\) the displayed coefficient is below \(1/2\), giving at most six units of variation in \(p\). For each remaining integer \(p\), the first-coordinate lower slope bounds the number of integer \(u\)'s per branch. Small \(w\) allow only boundedly many pairs by \(p<(w+1)^2\). This proves the uniform fibre bound, not just a count near the origin.

Grouping \(\lfloor(u'-1)/q\rfloor\) costs at most \(q\) preimages. Appending the \(r-1\) angular labels costs at most one more factor two from their last multiplicity. The total number of coordinates is \(3+(r-1)\). Dividing by fixed \(M\) and flooring costs at most \(M^{r+2}\) in the fibre bound, without losing injectivity of the stored slots because collisions receive different slots. The translated first coordinate is positive. The upper radius (D13) is controlled by the exponent in (MD5), including the factor \(y^{2/3}(1+m+y)^{1/6}\), and the angular radius is \(\ell\). Thus a fixed \(M\) pays both displacement and inverse stationary mass in (FE5), giving the claimed \(O(\sqrt q)\|z\|\) after taking the Euclidean slot norm. The growth of \(q\) is polynomial in \(R\). The uniform rapid decay (FE8), summed over its dyadic blocks, proves (MD2).

## 6. Conditional probability and mixed comparison

Use the finite common set of half-generator times. Their minimum heat density is positive and the smallest time controls the absolute heat sum for every member. The mean motion uses a norm bound off constants below the smallest cutoff. These choices and the low-label alphabet precede the large spectral truncation. In the secondary law of [FE, Section 7](five_max.md), \(\|F\|\) for the conditional tilt tends to zero faster than any inverse polynomial, by (MD2) and the polynomial number of prescribed pairs. The matrix slack \(\delta I-G\) is therefore positive. The stated convex decomposition corrects cross-slot covariance even when many different raw slots have been placed in one cell. The low and primary laws are the same for every time.

The high contribution to a normalized kernel entry is bounded by a polynomial in \(R\) times the common exponentially small action norm divided by the fixed positive edge floor. This includes the root, where the finitely many primary levels have shifted energy between \(R\) and \(2^W R\). Thus positivity and the strict hidden norm bounds hold for one common \(R\). The low-to-high vector of two observed factors is the full isometric image by (FE7). On a general low input one needs only its pullback identity. These two statements suffice for the pair error in every kernel and the common multiplier compression, respectively.

For a listed time \(t=2\sum_a k_a\sigma_a\), the nonempty product \(D\) has norm on the unobserved complement strictly below \(e^{-t\Lambda/2}\), since each factor reduces the observed space and has its own strict complementary bound. Therefore \(D^*D\) has the correct entire cutoff. The first factor applied to an observed pair defect kills it. A finite product of the common stochastic steps and its adjoint preserve common stationary masses. The loops let one insert one nearest-neighbor move and stay put on all other factors. Since all lists of products are fixed and finite, the support radius and positive probability floor persist. The two outer pairs of a mixed five-letter word can now be propagated to the center and paired using the compression, with no unobserved joint commutation.

The matching lower conclusion from [J](five_joint.md) is for the universal dimension in dimension four, \(r\ge4\), with the time lists and band hypotheses in J. It is not a lower bound for every metric or band. The case \(r=1\) uses positive integer powers of one step from FP. The upper construction MD itself applies for \(r\ge2\).

## 7. Finite check and review status

I independently tested adjacent QR scheduling on real rectangular isometries with the triangular support envelope at \((n,q,B)=(12,2,4),(18,5,5),(36,3,6)\). The examples used 330, 1134 and 3978 rotations. In each case the prefix columns were isolated by their scheduled final depths, including their signs. Completing the orthogonal map by the whole deficiency space, deleting ended rows and columns, and comparing consecutive recentered frames gave maximum entry residual below \(2.7\cdot10^{-15}\) in the isolation, unitarity and displacement checks. I also checked support propagation on the first \(1,4,7,12,28\) rows when available. These finite tests treat the moving row and the changing active projections. They do not certify the infinite estimates.

I reread the corrected MD Sections 2, 4 and 7. They now use generator durations \(2\sigma_a\), radial eigenvalues squared at time \(\sigma_a\), and the final \(D^*D\) at the prescribed listed time, exactly as in Section 1 above. With that correction I found no remaining blocking defect in the analyzed proof.
