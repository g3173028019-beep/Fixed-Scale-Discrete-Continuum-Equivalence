# Four insertions at fixed time: sharp horizon growth and countable realizations

26 December 2026. For a general smooth compact source, the least finite site count through four insertions differs from the truncated half-word rank by a **bounded additive constant** as the waiting horizon varies. One countable model handles the entire infinite wait list through this order. The proof allows the transported low probes to take only finitely many distinct joint values, independently of the horizon. Hidden propagation and the number of distinct evaluations can therefore have very different costs. This note concerns transition and tensor equivalence. It does not impose a microscopic distance rule or finite degree.

## 1. The statement

Fix a smooth closed connected Riemannian manifold \(M\) with probability volume, a whole finite real Laplace band \(B\) through \(\Lambda\) including 1, and one positive step \(t\). Put \(K=e^{-tH}\), \(\beta=e^{-t\Lambda}\) for the positive Laplacian \(H\). Set
\[
        W=\operatorname{span}\{fg:f,g\in B\},\qquad
        h_r=\dim\operatorname{span}\{K^j W:0\le j\le r\}.
\]
Let \(N_D\) be the least number of sites for the complete band, its exact action and all stationary tensors through four insertions with gaps from 0 to \(D\) inclusive. The scalar products defining \(h_r\) for \(r=\lfloor D/2\rfloor\) are precisely central-gap pair-product observations.

**Theorem RH.** There is a finite \(C\), depending on the fixed data including \(t\), independently of \(D\), such that
\[
             h_{\lfloor D/2\rfloor}
                    \ \le\ N_D\ \le\ h_{\lfloor D/2\rfloor}+C .
\tag{RH1}
\]
In the upper construction all matrix entries can be strictly positive, with positive definite operator and positive site masses. The number of distinct joint \(B\)-evaluations can be bounded by a constant independent of \(D\). Moreover there exists one finite or countably infinite reversible realization with all entries strictly positive, positive definite quadratic form, complete band, and the entire four-insertion family for **all** integer waits, again with only finitely many distinct joint \(B\)-evaluations.

The integers \(h_r-h_{r-1}\), \(r\ge1\), are nonincreasing because \(K\) maps each successive quotient onto the next one. They are eventually a constant \(s\), so (RH1) gives \(N_D=sD/2+O(1)\). The eventual slope vanishes exactly when \(W\) has finite spectral support, as in [Theorem B](time_moments.md). A transition with countably many states may therefore realize the whole four-insertion family when no *finite* transition can do so.

For **five** insertions suppose there is a measure-preserving isometric involution acting by minus the identity on \(B\ominus\mathbb R1\). The countable assertion still holds. Write \(N_D^{(5)}\) for the finite minimum through this order. Then
\[
                  h_D\le N_D^{(5)}\le 2h_D+C .
\tag{RH5}
\]
There are two cases with a sharp additive estimate:

* If the centered probes have a common zero on \(M\), then \(N_D^{(5)}=h_D+O(1)=sD+O(1)\).
* If their common zero is excluded already by the static fourth tensor, then \(N_D^{(5)}=2h_D+O(1)=2sD+O(1)\).

The two hypotheses need not exhaust the possibilities. The doubled waiting horizon in (RH5) arises because placing a constant between two pairs allows all waits up to \(2D\). Every odd number of centered factors gives zero by symmetry, and the remaining tensors reduce to at most four centered factors with the inserted units absorbed into waits.

## 2. Two issues for a positive realization

The lower bound follows by joining halves, independently of every site choice. For the upper bound it suffices to reproduce the matrix of pair correlations
\(\langle u,K^n v\rangle\) for \(u,v\in W,\ 0\le n\le D\), keeping the band multiplication into \(W\) exact. In fact the first and last propagations of a four-insertion word transfer by reversibility onto the outer singletons, which belong to the invariant band. A compression of \(K\) to \(\sum_{j=0}^r K^jW\) gives the correct linear dynamics through \(2r+1\) central steps. Two other requirements need work. The pair functions have to be **actual pointwise products** on the sites, and the transition kernel must be nonnegative.

We use that \(K\) is an injective positive trace-class operator with continuous kernel of positive minimum \(m_*>0\). Its low spectral truncations converge uniformly as kernels, by the diagonal spectral expansion and Cauchy–Schwarz. Every fixed smooth finite-dimensional space has low spectral projections converging to the identity in uniform norm uniformly on its unit sphere, by elliptic regularity. These facts hold at the fixed time with no finite-support assumption on \(W\).

## 3. A bounded representation of the initial residual directions

Choose a large finite complete spectral space \(E\supset B\). Eventually \(W_0=W\cap E\) is fixed as the increasing cutoffs exhaust the eigenbasis, since the nested intersections have bounded dimension. Work beyond that point. Put \(W_1=W\ominus W_0\), of dimension \(p\). If \(p=0\), ordinary finite positive spectral cubature with a sufficiently large cutoff already gives the result, with the optional positive-definite refinement in Section 6. Assume \(p>0\).

Choose an orthonormal basis \(w_1,\ldots,w_p\) of \(W_1\) diagonalizing the Gram of their projections to \(E\). For all sufficiently large cutoffs,
\[
        w_i=c_i e_i+s_i r_i,\quad
        c_i,s_i>0,\quad c_i^2+s_i^2=1 ,
\]
with orthonormal \(e_i\in E\ominus W_0\), and orthonormal \(r_i\in E^\perp\). Positivity of \(s_i\) follows from \(W_1\cap E=0\); all \(c_i\) approach one. The normalized residuals \(r_i\) need not have bounded supremum norms as the cutoff increases. In contrast
\[
    \max_i\big(\|e_i-w_i\|_\infty+|1-c_i|+s_i\big)
                  \longrightarrow 0
\tag{RH2}
\]
by uniform approximation on the unit sphere of \(W\).

Take a positive finite base cubature integrating products of all functions in \(E+W\), with masses \(\pi_x\). It exists by the elementary convex hull argument of [Lemma B](time_moments.md). It gives an isometry \(J_0\) by evaluation. We allow a site \(x\) to be split into copies of total mass \(\pi_x\), keeping every base function constant across the copies. The copy spaces and number of copies are chosen below. Suppose \(\psi_i\), \(1\le i\le p\), are mutually orthonormal functions with zero conditional mean over each base site and \(\|\psi_i\|_\infty\le2\). Define a new isometric representation \(J\) on \(E+\operatorname{span}\{r_i\}\) by
\[
 \begin{split}
       J f &= J_0f\qquad (f\in E\ominus\operatorname{span}\{e_i\}),\\
       J e_i&=c_i J_0 w_i+s_i\psi_i,\\
       J r_i&=s_i J_0 w_i-c_i\psi_i .
 \end{split}
\tag{RH3}
\]
The first subspace is orthogonal to the \(w_i\) because their projections to \(E\) are \(c_i e_i\). This proves isometry by the orthogonal two-by-two changes. Also \(Jw_i=J_0w_i\). In particular \(J\) equals actual evaluation on **all** of \(W\) and on \(B\subset W_0\), preserving every required pointwise pair product exactly. The \(Jr_i\) are now uniformly bounded independently of the cutoff and the cubature, since the \(w_i\) are unit vectors of the fixed space \(W\). This rotation is important when the high spectral remainder is very uneven across different products.

The transferred low operator \(J(K|_E)J^*\) has kernel uniformly close to the original low spectral truncation, evaluated at the base sites. To see this explicitly, view evaluation at a site \(y\) as a vector \(a_y\) in \(E\) before the change and \(a_y+d_y\) after it. By (RH2)–(RH3), \(\|d_y\|_2=o(1)\) uniformly, since only \(p\) coordinates change. Moreover \(\|(K|_E)^{1/2}a_y\|_2^2\le K(y,y)\) with \(y\) interpreted as its base point. Cauchy–Schwarz in the \(K|_E\) form bounds the difference of the two kernel entries by
\[
       2\sup_x\sqrt{K(x,x)}\,\sup_y\|d_y\|_2+
                                     \sup_y\|d_y\|_2^2 .
\]
Hence for a sufficiently large fixed \(E\) the low kernel is everywhere at least \(3m_*/4\). The bound is independent of the later number and masses of copies.

## 4. The high propagation matrix and its kernel bound

In \(E^\perp\) take \(R_0=\operatorname{span}\{r_1,\ldots,r_p\}\) and \(R_j=\sum_{a=0}^j K^aR_0\). Use the orthogonal blocks \(R_0,\ R_1\ominus R_0,\ldots\), omitting empty blocks, and an orthonormal basis \(v_i\) block by block beginning with the \(r_i\). Every block has at most \(p\) elements. The closed span \(R_\infty\) reduces \(K\), and its matrix
\[
                        T_{ij}=\langle v_i,Kv_j\rangle
\]
is block tridiagonal, since \(K R_j\subset R_{j+1}\) and \(K\) is self-adjoint. Put \(d_i=T_{ii}>0\), so \(\sum_i d_i\le\operatorname{tr}(K|_{E^\perp})\). For finite horizon use the principal compression through block \(r=\lfloor D/2\rfloor\). For all waits use the entire matrix. In either case each row has at most \(3p\) potentially nonzero entries.

Extend the isometric representation by assigning \(Jv_i\) for \(i>p\) to additional orthonormal copy functions with conditional mean zero, orthogonal to the \(\psi_i\). Denote \(M_i=\|Jv_i\|_\infty\). The high kernel is bounded in absolute value uniformly by
\[
 \sum_{i,j}|T_{ij}|M_i M_j
  \ \le\ 3p\sum_i d_i M_i^2 .
\tag{RH4}
\]
Indeed positivity gives \(|T_{ij}|\le\sqrt{d_i d_j}\), and each product is at most \((d_i M_i^2+d_j M_j^2)/2\). The estimate applies to the infinite series as well. We next arrange \(3p\sum_i d_i M_i^2<m_*/4\). The cutoff \(E\) can be chosen once large enough to ensure this estimate for any initial segment of vectors with a uniform bound
\[
                  M_i\le C_0=2+\sup_{w\in W,\ \|w\|_2=1}\|w\|_\infty
\]
using, for example, half the allowed budget. The remaining part is handled after the base quadrature is fixed.

## 5. The copy spaces and the additive site bound

The elementary finite fact used here is that a uniform probability space on \(n\) points has \(n-1\) real orthonormal mean-zero functions with supremum at most \(\sqrt2\), by the sine and cosine basis on the cyclic group, using the real alternating function in the even case. A function supported on a block of probability \(a\) is normalized by multiplying by \(a^{-1/2}\).

**Finite horizons.** Choose one base site \(x_*\) of mass \(\pi_*>0\). At every base site split half its mass into the same number \(m_0+1\) of equal copies and retain half in reserve. On the first halves at all sites use the same \(m_0\) mean-zero functions, scaled by \(\sqrt2\), zero elsewhere. These functions have supremum at most 2 and are orthonormal with zero conditional means given each base site. Use the first \(p\) for the \(\psi_i\), and the others for the next \(Jv_i\) as far as needed. The integer \(m_0\ge p\) can be taken large, independently of \(D\), so that
\[
              3p(4/\pi_*)\sum_{i>m_0}d_i < m_*/8.
\]
For a principal compression with \(k_r=\dim R_r\), realize the remaining \((k_r-m_0)_+\) vectors on the reserve half of \(x_*\) alone, splitting it into \(1+(k_r-m_0)_+\) equal copies. The suprema are at most \(2/\sqrt{\pi_*}\); this part is orthogonal to everything previously assigned. Thus (RH4) has the claimed bound. If the high space is finite, use enough first-half copies to include all its vectors.

With \(n_0\) base sites, the total count is
\[
          n_0(m_0+2)+(k_r-m_0)_+ \ \le\ h_r+n_0(m_0+2).
\]
The inequality \(k_r\le h_r\) follows by projecting \(\sum_{j=0}^r K^jW\) onto \(E^\perp\); that projection has image exactly \(R_r\). No factor growing with \(D\) multiplies the leading rank. Such a factor would occur if the entire extra copy space were replicated over every site.

**Countable version.** In the infinite-rank case keep the initial first-half construction and divide the reserve of \(x_*\) into countably many blocks of masses \(\pi_*2^{-j-1}\), \(j\ge1\). Choose \(m_0\) and then increasing integers \(m_j\to\infty\) so large that for every \(j\ge1\),
\[
            \sum_{i>m_{j-1}} d_i
                \le \frac{m_*\pi_*}{1000p}\, 2^{-3j}.
\]
For \(m_{j-1}<i\le m_j\) use the corresponding block, split uniformly into \(m_j-m_{j-1}+1\) sites. The squared suprema are at most \(2^{j+2}/\pi_*\). The resulting contribution to (RH4) is at most \(12m_*\sum_{j\ge1}2^{-2j}/1000<m_*/8\). Every mass is positive and the total is one. Absolute convergence in (RH4) proves the same uniform kernel bound as in finite dimension. No non-atomic hidden space has been introduced.

## 6. Finishing the proof

Let \(P_0\) be the transferred direct sum of \(K|_E\) and the indicated high compression, zero on the unused orthogonal complement of the site space. Its kernel relative to site masses is at least \(m_*/2\), hence all transition entries are positive. It fixes the constant, so is stochastic and reversible. It is positive as a quadratic form, and strictly so on the represented space by injectivity and positivity of \(K\). Its retained band is exactly \(JB\) because the high operator has norm at most \(\|K|_{E^\perp}\|<\beta\), and the retained levels of \(K|_E\) are exactly \(B\).

For an initial vector in \(R_0\), a principal compression through block \(r\) agrees with \(K\) under powers through \(r\). Pairing two such vectors after propagation gives the correct central powers through \(2r\), and inserting one compressed step between them gives \(2r+1\) since both outside vectors lie in \(R_r\). On the infinite reducing span every power agrees. The low contribution is exact by construction, hence all matrix elements for \(W\) in the required range agree. As \(JB\) multiplies to the evaluated \(W\) pointwise, this gives the full four-insertion assertion.

To obtain a strictly positive quadratic form on the whole site space, fill the unused complement by an arbitrarily small strictly positive diagonal operator in a bounded-function orthonormal basis there. In the finite case this is immediate. In the countable case the complement has such a basis: the normalized mean-zero directions on each of the infinite sequence of reserve blocks of \(x_*\) were used **in full**. Thus any unused vector is constant on each such block. On the remaining finite part all vectors are bounded. Inside this space of block-constant functions the only remaining orthogonality constraints come from finitely many bounded vectors (the low space and initial copy directions). Project a countable dense family of bounded vectors off those finitely many constraints and apply Gram–Schmidt, discarding zero residuals. This gives the asserted bounded basis \(\zeta_j\). Choose coefficients \(\epsilon_j>0\) with \(\sup_j\epsilon_j<\beta\) and \(\sum_j\epsilon_j\|\zeta_j\|_\infty^2<m_*/4\). Adding that kernel maintains strict entries, the constant, all pair correlations and the whole spectral cutoff. In infinite dimension “positive definite” means a positive quadratic form on every nonzero vector, without claiming a uniform inverse bound.

For the five-insertion assertion symmetrize the base cubature by taking tagged pairs related by the involution, with equal masses. The low space and \(W\) are invariant under it. Since the odd part of \(W\) is contained in the band, \(W_1\) and all residuals are even. Make the core copy functions invariant by the identical assignment on both members of a pair. For the extra reserve space one can use a single **fixed base orbit** by splitting the reserves of its two members in parallel and duplicating the extra functions evenly. This reproduces the sign symmetry on the reached space, gives the countable existence and doubles the main rank contribution for finite models. In the countable version the unused complement now also contains the antisymmetric differences of the paired reserve modes. They themselves form a bounded-function orthonormal family with the usual normalization. On the rest of the complement the block-constant argument applies unchanged. The final small positive-definite perturbation need only vanish on the represented space, since it changes no half-word propagation.

### When doubling is forced

Let \(B_c=B\ominus\mathbb R1\), \(b=\dim B\). In any realizing finite model consider the space
\[
       Z_D=\mathbb R1+\operatorname{span}\{P^j(fg):
                         f,g\in B_c,\ 0\le j\le D\}.
\]
The static and delayed four-point Gram entries through lag \(2D\) imply \(\dim Z_D=h_D-(b-1)\), by the corresponding orthogonal splitting into even products and \(B_c\) on the source. For every \(u\in B_c\), the bilinear form \(\langle v,u w\rangle\) vanishes on \(Z_D\times Z_D\). The required tests with a middle \(u\) are precisely fifth-order tensors with both adjoining waits at most \(D\), or lower moments when a half is constant.

If no site can have all centered values zero, a generic linear combination \(u\in B_c\) is nonzero on every site, by avoiding finitely many proper hyperplanes. The resulting diagonal form is nondegenerate and \(Z_D\) is totally isotropic. Equivalently \(M_u Z_D\) has the same dimension as \(Z_D\) and is orthogonal to it. Hence
\[
                  N_D^{(5)}\ge 2(h_D-b+1).
\]
One sufficient static condition is a quadratic relation on the probes which fails at the centered zero, since its squared norm is observed. This proves the second sharp case of (RH5).

### Keeping the additive bound at five insertions

Full equivariance of every hidden vector is unnecessary. The five-point criterion only requires that every centered multiplier have zero pairing between the represented **even** directions, and that its pairing between any reached odd and even direction be correct. Duplication on an orbit works for countable existence. For the additive finite bound, the general involution alone need not provide a base site at which every centered probe vanishes. Impose the additional condition that a base point \(x_*\) with all these values zero is available. Under that condition include it with a positive mass in the exact finite base rule. Indeed the mean of a finite list of continuous functions on a full-support compact probability space is in the relative interior of the convex hull of their values: every nonconstant linear functional has strictly larger maximum than its mean. Reserve a sufficiently small positive mass at \(x_*\) and represent the remaining mean by a finite positive rule, then symmetrize. If the involution moves \(x_*\), keep a symmetric pair in the base rule but split only the one chosen site for the high reserve.

For clarity, the low input pairs are unaffected by the change of basis (RH3). With a single centered probe \(f\), every even band product is in \(\operatorname{span}\{1,f^2\}\), every odd product in \(\mathbb R f\). For several centered probes the odd products are in \(B\ominus\mathbb R1\) and every product of two such probes is in the evaluated \(W\). Therefore the required pairing of any reached even vector against an odd vector times a centered probe is already a pair correlation in \(W\). Pairing two odd vectors against one centered probe vanishes by the static cubic. For two even vectors the ordinary symmetric part of the construction vanishes by parity. Every occurrence of a new reserve vector contributes zero because all centered probes vanish on its supporting site. This proves the additive bound at five insertions **under the common-zero condition**. For a single centered probe it is automatic on a connected manifold. Without this condition the doubled finite construction still gives \(N_D^{(5)}=O(1+h_D)\), and countable existence holds. The optional unused-space perturbation changes no pairing since it leaves the reached subspace unchanged.

## 7. Consequences for the warped example and scope

For [the warped four-torus](atomic_rank_warped.md), \(h_r=r+3\) by the independent centered-square translates and the two retained modes. The sign involution is \(x\mapsto x+\pi\), and \(f\) vanishes at \(x=\pi/2\). Thus at **every** fixed \(t>0\), including below the three-value threshold, the exact finite minimum satisfies
\[
                \lfloor (m-3)D/2\rfloor+3
         \ \le\ N_D\ \le\ \lfloor(m-3)D/2\rfloor+C_t
                   \qquad(m=4,5).
\]
Above the threshold the lower bound is attained by the explicit split-state chain of RW3. At any fixed positive step, a single countably infinite positive definite model matches all waits through five insertions. All these models can carry a positive elementary separation by assigning a fixed positive distance to distinct states. The existence argument supplies neither bounded degree nor an independently specified local geometry in the growing-horizon regime.

For general smooth manifolds the four-insertion result does not invoke a symmetry. The unrestricted fifth tensor contains compressed multiplication by a middle factor on the full reached space; the four-point construction does not generally preserve that extra action. No claim of a single model for arbitrary insertion lengths follows.

### Uniformity over positive steps bounded away from zero

For every fixed \(t_0>0\) the additive constants in (RH1) and (RH5) can be chosen uniformly for \(t\ge t_0\), using the ranks \(h_r(t)\) at that time. In the countable construction even the sites, masses and the finite list of distinct band evaluations may be held fixed throughout this interval. The transition still depends on \(t\). No semigroup law among these different matrices is claimed.

Indeed the common positive kernel lower bound is the minimum at \(t_0\), by the semigroup property. The diagonal and trace tails at all \(t\ge t_0\) are bounded by those at \(t_0\). Thus \(E\), the base cubature and the initial directions in (RH3) may be fixed. For the copy count we need a uniform bound on the trace beyond finitely many high blocks. The closed span \(R_\infty(t)\) is independent of \(t>0\), since it is the closed span of all spectral projections of the initial \(R_0\). To see this, the closed power span is reducing by self-adjointness and so contains those projections, and their own closed span is invariant. Distinct generator eigenvalues have distinct multipliers at every such step.

On each compact time interval inside \((0,\infty)\), the quantities
\[
         u_j(t)=\operatorname{tr}(\Pi_{R_\infty}K_t)
                        -\operatorname{tr}(\Pi_{R_j(t)}K_t),
           \qquad K_t=e^{-tH},
\]
are upper semicontinuous. The first term is continuous by trace-norm convergence on positive intervals. For lower semicontinuity of the second, select any independent generating sublist spanning \(R_j(t)\) at a specified time. It stays independent nearby, and its projection and trace vary continuously there. The full span nearby can only have larger trace than that sublist. Now \(u_j\) decreases pointwise to zero. For each positive tolerance the increasing open sets on which \(u_j\) lies below that tolerance cover the compact interval, so one \(j\) suffices. On the unbounded tail use \(u_j(t)\le\operatorname{tr}(K_t|_{E^\perp})\), which decreases to zero as \(t\) grows. Since a prefix through \(j\) blocks uses at most \((j+1)p\) coordinates, the copy thresholds in Section 5 can therefore be chosen uniformly. If necessary pad an unused block by additional bounded orthonormal directions, which are treated in the unused complement. This proves the claim.

### A four-dimensional example where the second factor of two is necessary

In the warped metric change just the \(z\)-circle to radius one,
\[
            g=A^{-1}dx^2+\epsilon^2 A^{-2}dy^2+dz^2+\epsilon^2 dw^2,
               \quad A=1+c\sin^2x,\quad 0<c\le1/4,\quad 0<\epsilon\le1/2.
\]
By the same separation of variables as in Proposition C, the complete band through 1 is
\(B=\operatorname{span}\{1,f=\cos x,\cos z,\sin z\}\).
The involution translating both \(x,z\) by \(\pi\) flips all three centered probes, and \(\cos^2z+\sin^2z=1\) excludes their common zero in every model using the static fourth tensor. The nine-dimensional pair-product space is spanned by these four functions, \(f^2\), the two second harmonics of \(z\), and the two mixed products of \(f\) with the first \(z\)-harmonics. Everything except \(f^2\) is already an eigenfunction. Its centered translates are independent of the other eight vectors and of one another by the same infinite-support argument as for the original warped metric. Therefore \(h_r=9+r\), and at each fixed \(t>0\),
\[
                  N_D^{(4)}=\lfloor D/2\rfloor+O_t(1),
                  \qquad N_D^{(5)}=2D+O_t(1).
\]
Half of this increase comes from the extra central wait supplied by a unit insertion. The other factor of two comes from the nondegenerate middle multiplication test. Even if the four-insertion list is extended to the same effective central horizon \(2D\), it needs \(D+O_t(1)\) sites, while the five-insertion list still needs \(2D+O_t(1)\).

At each fixed horizon \(D\ge1\) and order four or five, the small-step cost for this second example is instead \(\asymp 1+t^{-1}\). For the three centered probes the nonzero eigenvalues of the differential Gram are \(1\) and \(g=A\sin^2x\) where \(g>0\). The criterion (R4) of [the site lower bound](atomic_rank.md) for \(q=2\) holds since
\[
      (1+\mathbb E g)^2-(1+\mathbb E g^2)
      \ \ge\ (2-5/4)\mathbb E g>0 .
\]
For the upper bound use the analytic weighted two-torus on \((x,z)\) with generator \(-A\partial_x^2+\tfrac12 A'\partial_x-\partial_z^2\) and density proportional to \(A^{-3/2}\). It carries every word exactly and has the required complete cutoff. The weighted version of UA follows by the same argument detailed for the circle in [RW](atomic_rank_warped.md), now in dimension two. These are separate one-parameter results. Neither is a claim of a bound uniform when \(t\) and \(D\) vary together.
