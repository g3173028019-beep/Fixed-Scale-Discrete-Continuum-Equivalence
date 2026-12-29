# The Lorentz endpoint for independent observed coordinates

26 December 2026

## 1. Result

The [simpler compact construction](audit_compact.md) gives multiplier errors in every Schatten class \(S_p\) with \(p>d\). We now replace its hard truncation weights by smoothly overlapping weights, and compensate each pair of scales separately. This reaches **every Lorentz ideal \(S_{d,q}\), \(q>1\), simultaneously**. The first index \(d\) is the number of observed independent real coordinates. The dimension \(m\) of the manifold can be larger than \(d\).

**Theorem 2.** Suppose \(f_1,\ldots,f_d\) are smooth real functions of rank \(d\) almost everywhere on a closed connected Riemannian manifold \(X^m\), \(1\le d\le m\). Fix any positive heat step \(K=e^{-\tau H}\) on probability volume. There is a countably atomic, strictly entrywise-positive reversible stochastic transition \(P=UKU^*\) for a unital isometry \(U\), with bounded \(g_i=Uf_i\), satisfying
\[
       U^* M_{g_i} U=M_{f_i},\qquad
       L_i=M_{g_i}U-UM_{f_i}\in\bigcap_{q>1} S_{d,q}.
\]
The same spectrum, complete-band and positive-gap word conclusions as in Theorem 1 hold. In particular \(L_i\in S_d\) when \(d>1\). For a single nonconstant Laplace eigenfunction one obtains \(L\in S_{1,q}\) for every \(q>1\), even on a four-manifold. Throughout \(S_{1,q}\) for \(q>1\) means the singular-value Lorentz class, with no assumption that the displayed functional is a Banach ideal norm.

For a compact operator \(L\) define \(N_L(t)=\#\{j:s_j(L)>t\}\). We use
\[
   [L]_{d,q}^q=\int_0^\infty \left(t\,N_L(t)^{1/d}\right)^q\frac{dt}{t}.
 \tag{1}
\]
This agrees up to constants with \(\sum_{j\ge1} j^{q/d-1}s_j(L)^q\), by expanding \(N^{q/d}\) as a sum of differences \(j^{q/d}-(j-1)^{q/d}\) and integrating each term.

## 2. A weighted family of truncations

Use a free integer \(A\ge1\) that will be chosen separately on each coordinate patch. Define vectors \(v_k\) on the nonnegative integers by setting \(v_k(n)=0\) for \(n<k\). For \(n\ge k\), let \(a=n+A,\ b=k+A\) and set
\[
     v_k(n)=\frac{1-b/a+b^{-1/2}}{\sqrt a\,[1+\log(a/b)]},\qquad
     u_k=v_k/\|v_k\|_2 .
 \tag{2}
\]
These positive tails have four properties with absolute constants independent of \(A\):
\[
\begin{aligned}
 &c\le\|v_k\|_2\le C,\qquad
       u_k(n)\ge c/(n+A) \quad(n\ge k),\\
 &\|u_k-u_j\|_2\le C(s+1)^2/(k+A)\quad(j<k,\ s=k-j),\\
 &u_k(k+r)\le C(1+r)/(k+A)\qquad(r\ge0),\\
 &t_{n,k}:=u_k(n)/u_0(n)\le C[1+\log(k+1)] .
\end{aligned}
\tag{3}
\]
For the first bounds, the decreasing function \(1/[a(1+\log(a/b))^2]\) has integral 1 on \([b,\infty)\) and a fixed positive integral on \([2b,\infty)\). On the latter interval the numerator in (2) is at least \(1/2\). For the pointwise lower bound use \(b^{-1/2}\) and boundedness of \((1+\log z)/\sqrt z\) for \(z\ge1\).

For the adjacent-column difference, on the common tail differentiate (2) in the real variable \(b\) while keeping \(a\) fixed. The absolute derivative is bounded by \(C/[b\sqrt a(1+\log(a/b))]\) since \(1/a\le1/b\). Its squared sum over \(a\ge b\) is bounded by \(C/b^2\). The one lost boundary value at \(a=b\) is \(1/b\). Normalization preserves this adjacent \(O(1/b)\) bound by the lower norm bound. Summing differences gives \(Cs/(j+A)\le C(s+1)^2/(k+A)\). The third line follows directly from \(1-b/a=r/a\). For the last line the numerator \(1-b/a+b^{-1/2}\) is decreasing in \(b\); the ratio of the two logarithmic factors is at most \(1+\log(b/A)\).

Take \(\Pr(N=n)=w_n'=u_0(n)^2\). Then \(t_{n,0}=1\) and each column \(t_{\cdot,k}\) has unit weighted squared norm. The overlap defect of columns \(j<k\) is
\[
     D_{kj}=1-\langle u_k,u_j\rangle
            =\tfrac12\|u_k-u_j\|_2^2.
 \tag{4}
\]
For each \(N\), independently choose a positive integer gap \(s\) with probability \(\beta_s=7\cdot 8^{-s}\). If \(s>N\), no correction will be used. These unused choices may be combined. The coefficient correcting the \(k,j\) pair at \(N=k,\ s=k-j\) is
\[
       c_{kj}=\frac{D_{kj}}{\beta_s\,u_k(k)u_j(k)}
         \le C(s+1)^4\,8^s .
 \tag{5}
\]
The first two bounds in (3) give this inequality. The boundary value in (2) is important. It keeps (5) bounded for every fixed separation, even as \(k+A\) grows.

## 3. Spatial spaces and the compensated matrices

Use a normalized coordinate box \((x,y)\in[0,1]^d\times[0,1]^h\), \(h=m-d\), with product measure \(\rho(x)\,dx\,dy\). Here \(\rho\) is bounded above and below by positive constants. In Section 7 we give the reduction to this form. The probes are the \(x_i\) up to componentwise affine transformations.

Choose \(r=m+5\). In the \(x\)-cube let \(A_k\) be the space of piecewise tensor polynomials of fixed coordinatewise degree at most \(r\) on level \(k\) dyadic cubes. In the transverse cube use \(B_j\), tensor polynomials of coordinatewise degree at most \(j\). Set
\[
    b_k=\lfloor\log_2(k+1)\rfloor,\qquad V_k=A_k\otimes B_{b_k}.
\]
For no transverse variables the second space is always the constants. Write \(\Pi_k\) for projection onto \(V_k\), \(E_k=\Pi_k-\Pi_{k-1}\) with \(\Pi_{-1}=0\), and \(M_i=M_{x_i}\). The union is dense, and
\[
   \dim V_k=2^{kd}(r+1)^d(1+b_k)^h.
\]
For \(k>j,\ s=k-j\), we have
\[
         \|E_k M_i E_j\|\le C\,2^{-j}2^{-(r+1)s}.
 \tag{6}
\]
Indeed multiplication by \(x_i\) never changes transverse degree. On \(M_i V_j\) the new transverse modes in \(E_k\) therefore vanish. It suffices to approximate \(x_i u\) for \(u\in A_j\) by \(A_{k-1}\). On any level \(j\) cube, after subtracting the contribution of its coordinate center and rescaling, this is \(2^{-j}\) times a polynomial of degree at most \(r+1\) in \(x_i\) and at most \(r\) in all other coordinates. On the finer cubes discard the term above degree \(r\) in the one-variable Taylor expansion in \(x_i\). Its local uniform error is bounded by \(C2^{-j}2^{-(r+1)(s-1)}\) times the original polynomial's conditional \(L^2\) norm on the coarse cube. The fixed degree and the density bounds give that coefficient bound by finite-dimensional norm equivalence. Summing the squared errors gives (6), absorbing the fixed \(2^{r+1}\) in the constant. Tensoring with the identity on \(B_{b_j}\) leaves the operator norm unchanged.

For \(T_n=\sum_k t_{n,k} E_k\), form on \(V_n\)
\[
    B_{i,n,s}=\Pi_n M_i\Pi_n+
        c_{nj}\big(E_n M_i E_j+E_j M_i E_n\big),\qquad j=n-s\ge0 ,
 \tag{7}
\]
omitting the correction if \(s>n\). As quadratic forms,
\[
   \sum_n w_n' T_n^2=I,\qquad
   \sum_{n,s}w_n'\beta_s T_n B_{i,n,s}T_n=M_i .
 \tag{8}
\]
The first identity follows from column normalization. For the second, on the \(k,j\) block with \(k>j\) the baseline coefficient is \(\langle u_k,u_j\rangle\). The sole correction, weighted by \(\beta_{k-j}u_k(k)u_j(k)\), adds \(D_{kj}\). Diagonal blocks need no correction. The calculation on finite block vectors extends by the first identity and the uniform operator bound below.

For \(s\le n\), split (7) over the spatial \(x\)-boxes of level \(\max(0,j-1)\) with the whole \(y\)-cube. For \(s>n\), use level \(n\). These splits are valid since the projections in (7) involve only levels at least as fine as the chosen boxes. Write \(\ell\) for the side length in \(x\), and \(x_B\) for the center of such a box. In all cases \(\ell\le 2^{1+s-n}\). By (5)–(6),
\[
      \|B_{i,n,s}|_B-(x_B)_i I\|\le C\ell .
 \tag{9}
\]
Indeed \((1+s)^48^s2^{-(r+1)s}\) is bounded, so the correction has size at most a constant times \(2^{-j}\).

On the box \(B\) the corrected matrices send \(1\) to \(x_i\), and \(B_{i,n,s}x_l=B_{l,n,s}x_i\). To verify this, if \(j\ge1\), both \(1,x_l\), restricted to \(B\) and extended by zero, lie in \(V_{j-1}\), so the correction kills them. If \(j=0\), the whole normalized cube is used and all \(1,x_l,x_ix_l\) belong to \(V_0\), again giving zero correction on these inputs. Without correction the assertions follow by projection.

As in [Theorem 1, Section 2](audit_compact.md), center and orthonormalize the coordinates on each box after dividing their variations by \(\ell\). Use the simultaneous finite dilation of [audit.md, Section 5.2](audit.md) and undo this affine transformation. We obtain a unital isometry \(S_{n,s}\) onto a subspace of a finite atomic space with the conditional box masses included. Its outputs \(g_{i,n,s}=S_{n,s}x_i\) satisfy
\[
\begin{aligned}
 S_{n,s}^*M_{g_{i,n,s}}S_{n,s}&=B_{i,n,s},\\
 |g_{i,n,s}-(x_B)_i|&\le C\ell\quad\text{on the outputs from }B,\\
 \|M_{g_{i,n,s}}S_{n,s}-S_{n,s}\Pi_n M_i\Pi_n\|&\le C2^{s-n}.
\end{aligned}
\tag{10}
\]
Only the first two rows require the dilation. The last follows by subtracting centers on each box. As in the simpler construction the dilated coordinates in any allowed ordered basis are bounded by \(C\sqrt{j+1}\) for local basis index \(j\), uniformly in the matrix size.

Use all \(n,s\) with weights \(w_n'\beta_s\) and let \((Uu)_{n,s}=S_{n,s}T_nu\). By (8), \(U\) is a unital isometry, sends \(x_i\) to the functions just constructed and compresses multiplication by them exactly to \(M_i\).

## 4. The improved singular-value estimate

On the input block \(E_j\), split \(L_i\) in output component \(n,s\) into
\[
 \big(M_{g_{i,n,s}}S_{n,s}-S_{n,s}\Pi_n M_i\Pi_n\big)T_n E_j
            +S_{n,s}\Pi_n [M_i,T_n] E_j.
\]
For the first term the squared norm of the output on a unit vector in \(E_j\), summed over \(n,s\), is bounded by
\[
 C\sum_{s\ge1}\beta_s4^s\sum_{n\ge j}4^{-n}u_j(n)^2
   \ \le\ C'\frac{4^{-j}}{(j+A)^2}.
 \tag{11}
\]
The first sum is finite and the third line of (3) bounds the second sum by a geometric series with a quadratic factor.

For the second term omit the contractive projections and use orthogonality of the output levels \(l\). The squared norm is bounded by
\[
      \sum_{l\ne j}\|u_l-u_j\|_2^2\,\|E_lM_iE_j\|^2
        \ \le\ C\frac{4^{-j}}{(j+A)^2}.
 \tag{12}
\]
For \(l>j\), (6) gives \(C2^{-j}2^{-(r+1)|l-j|}\). For \(l<j\), transpose (6) to get \(C2^{-j}2^{-r|l-j|}\). Both absorb the polynomial factor \((1+|l-j|)^2\) in (3), where the denominator \(\max(j,l)+A\) is at least \(j+A\). Consequently
\[
      \|L_i E_j\|\le C\frac{2^{-j}}{j+A},\qquad
      \|L_i(I-\Pi_{k-1})\|\le C'\frac{2^{-k}}{k+A}
 \tag{13}
\]
by summing over \(j\ge k\). These bounds are uniform in \(A\).

In particular the operators are compact. For \(C'2^{-(k+1)}/(k+1+A)\le t<C'2^{-k}/(k+A)\), approximation by \(L_i\Pi_k\) gives \(N_{L_i}(t)\le\dim V_k\). The range above \(C'/A\) contributes nothing. Integrating (1) over these intervals gives
\[
   [L_i]_{d,q}^q
    \le C_{d,q}\sum_{k\ge0}
       \frac{(1+\log(k+1))^{hq/d}}{(k+A)^q}.
 \tag{14}
\]
For every \(q>1\) this is finite and tends to zero as \(A\) increases, by domination by the series with \(A=1\). The constants depend on the local density bounds but not on \(A\). An affine change of each observed coordinate multiplies the corresponding leakage by its slope.

## 5. Smooth test rows despite the long truncation tails

For positivity of the final heat transition we require a uniform smooth test bound, again independent of \(A\). Denote by \(R_l\) the difference of consecutive \(x\)-projections onto \(A_l\) and by \(D_b\) the analogous difference in \(y\) for \(B_b\), with preceding projections zero at index 0. On the product space write \(W_{l,b}=R_l\otimes D_b\). These are orthogonal and their ranges first enter the filtration \(V_k\) at
\[
                k(l,b)=\max(l,2^b-1).
\]
Thus \(T_n\) acts on such a range by \(t_{n,k(l,b)}\), bounded by \(C(1+l+b)\) by (3). If \(h=0\) only \(b=0\) occurs.

On each dilation box \(B\) in (10), after the initial \(1\) and normalized probes, order the orthonormal basis by successively adjoining the restricted spaces \(W_{l,b}|_B\) present in \(V_n|_B\) in order of nondecreasing \(H_{l,b}=2^l(b+1)\). This means orthonormalizing each new subspace modulo those already included. At threshold \(H\) at most \(2H\) pairs have been used, since \(\sum_{l\ge0}H2^{-l}=2H\). Each restricted space has dimension at most \(C2^{ld}(b+1)^h\le C H^m\), even if \(B\) is the entire box. Thus each such range lies among at most \(C H_{l,b}^{m+1}\) initial coordinates. By the triangular coordinate bound from (10) and Cauchy–Schwarz, each output row satisfies
\[
    |S_{n,s}(W_{l,b}u)(z)|\le C H_{l,b}^{m+1}\|W_{l,b}u\|_\infty
    \quad\text{when } k(l,b)\le n .
\tag{15}
\]
Here the notation for the row means using the restricted vector in the corresponding conditional box. No factor from the inverse mass of a small box enters because its conditional \(L^2\) norm is bounded by its supremum.

For a smooth input one has
\[
   \|W_{l,b}u\|_\infty
      \le C\,2^{-l(r+1)}(b+1)^{2h-S}\,
                  \|u\|_{C^{r+1,S}} ,
\tag{16}
\]
where \(S>2h+m+4\), and the mixed norm controls all \(x\)-derivatives through \(r+1\) and \(y\)-derivatives through \(S\). In the \(x\)-variables the degree is fixed. The projections on every dyadic piece have bounded uniform norm by density comparison and rescaling. Subtracting the degree-\(r\) Taylor approximation on level \(l-1\) gives the first factor in (16). In the \(y\)-variables the polynomial approximation and tensor Legendre bound of [Theorem 1, Section 4](audit_compact.md) give the second factor for the difference \(D_b\). Apply this also to each \(x\)-derivative, which commutes with the \(y\)-projection. The product measure ensures these estimates multiply. Index zero uses the direct bounded projection in place of a difference.

Combining (15) and (16) with the bound \(C(1+l+b)\) for the scalar multiplier gives a convergent double sum since \(r=m+5\) and \(S>2h+m+4\). In particular, with a fixed integer \(a_0\ge r+1+S\),
\[
         |(Uu)(z)|\le C\|u\|_{C^{a_0}},\qquad U1=1
 \tag{17}
\]
uniformly in all the rows, all truncations and all \(A\). The slow growth of the transverse degree is compatible with this bound because the ratios in (3) grow only logarithmically.

## 6. Arbitrarily small ideal sizes on countably many boxes

For a direct sum \(\mathcal L=\bigoplus_j L_j\) of compact operators, the counting functions add at each \(t>0\), provided only finitely many terms contribute there. If \(1<q\le d\), then (1) and subadditivity of the \(q/d\) power give
\[
         [\mathcal L]_{d,q}^q\le \sum_j [L_j]_{d,q}^q.
\]
For \(q>d\), Minkowski's inequality for the \(L^{q/d}(dt/t)\) norm of \(t^d N_\mathcal L(t)\) gives
\[
         [\mathcal L]_{d,q}^d\le \sum_j [L_j]_{d,q}^d .
\]
Finiteness of either respective right-hand side ensures the needed compactness and counting property, since \(\|L_j\|\le q^{1/q}[L_j]_{d,q}\) follows directly from (1).

For copy \(j\) choose \(A_j\) so large that the local quantities (1) for every observed coordinate are below \(2^{-j}\) for \(q=1+1/l,\ 1\le l\le j\). This is possible by (14), also after any fixed affine change of the observed coordinates. The assembled operator then belongs to all those classes. It belongs to every \(S_{d,q}\) with \(q>1\): for a smaller \(q_0>1\) in the list, \(tN(t)^{1/d}\) is uniformly bounded by a constant times \([L]_{d,q_0}\) by integrating (1) from \(t/2\) to \(t\). Thus its larger powers are integrable as well.

## 7. Coordinate charts and the strictly positive transition

Cover the regular open set by countably many coordinate boxes whose coordinates begin with \(f_1,\ldots,f_d\), each compactly contained in a valid chart. To get disjoint boxes up to null sets, order this cover and from each box remove the closures of the finitely many earlier ones. The only discarded new points are on their boundaries, a countable union of null sets. Each resulting open subset of a chart is covered up to null sets by disjoint dyadic cubes with closure inside it, taking maximal such cubes in the original coordinate box. All cells have positive conditional density smooth up to their closures.

On each cube keep \(x=(f_1,\ldots,f_d)\) and make the transverse variables conditionally uniform, after affine rescaling of the cube. Explicitly, successively replace each transverse coordinate by its conditional cumulative distribution given \(x\) and the preceding transverse coordinates, integrating the remaining coordinates out of the smooth density. Each conditional derivative with respect to its own coordinate is strictly positive and bounded below on the compact cube. The triangular change has a smooth inverse, and its Jacobian is the conditional transverse density. This yields the required product measure \(\rho(x)\,dx\,dy\) with smooth strictly positive \(\rho\). For \(m=d\) no transverse change is required.

Subdivide each such box finitely in the resulting coordinates. Product form persists, as do the local density ratio bounds under conditional normalization. By (17), the difference of every atomic row from evaluation at its subbox center is bounded by \(\epsilon\|u\|_{C^{a_0}(X)}\) for an arbitrarily specified \(\epsilon>0\), by first choosing sufficiently small subboxes separately in each chart. Indeed the scaled smooth norm of the difference from the central value is \(O(\operatorname{diameter})\) by the smooth coordinate inverse on the compact closure. Uniformity in \(A\) permits the subsequent choices in Section 6 on the resulting countable family. We also choose the subdivisions sufficiently fine that all the atomic probe values are bounded, using (10) after the affine rescaling.

Take the direct sum using the actual subbox masses. It is a unital isometry on the full source, and all claimed ideal memberships follow by Section 6. For the fixed heat kernel \(k_\tau\), apply the smooth row estimate in the two variables separately to bound
\[
 \left|\frac{P_{zz'}}{w_{z'}}-k_\tau(p_z,p_{z'})\right|
      \le (2\epsilon+\epsilon^2)\|k_\tau\|_{C^{a_0,a_0}},
\]
where \(p_z,p_{z'}\) are the respective subbox centers. This follows from \(P=UKU^*\) as in [Theorem 1, Section 5](audit_compact.md). Fix \(\epsilon\) making the right side less than half the strictly positive minimum of the heat kernel. This proves entrywise positivity. Stochasticity follows from \(U1=1\), reversibility from self-adjointness, and the spectral and word identities follow from the isometry and the exact multiplier compressions. This proves Theorem 2. \(\square\)

The choices of \(A_j\), probabilities and boxes describe one fixed countable transition. The summability estimates concern singular values of that operator's multiplier errors. They are not convergence of a family of microscopic systems to the manifold. The construction allows unrestricted jumps. A countable indexing grid by itself supplies no reconstructed lattice dimension.

## 8. Redundant probe coordinates and arbitrary smooth heat bands

The rank hypothesis of Theorem 2 involves exactly \(d\) probes. It excludes a typical embedding of a closed \(d\)-manifold into a higher-dimensional vector space. The following extension covers such embeddings and uses no real analyticity.

**Theorem 3.** Let \(V\) be an arbitrary nonconstant finite-dimensional subspace of a finite Laplace band on \(X^m\), containing \(1\). For any prescribed \(\tau>0\), the conclusions of Theorem 2 hold simultaneously for a basis of \(V\), with first Lorentz index \(m\). If the joint evaluation map of \(V\) has rank \(d\) almost everywhere, the first index can be taken to be \(d\) even when \(\dim V-1>d\). In particular the result with \(d=m\) applies to the whole finite band of any smooth spectral embedding. The full-cutoff statement still requires \(V\) to be the whole cutoff for that assertion.

**Proof.** Choose a real basis \(1,f_1,\ldots,f_b\) of \(V\). At every point no nonconstant combination of the \(f_i\) has all positive-order jets zero. Indeed subtract its value there and apply polynomials in \(H\) isolating its individual positive-eigenvalue components. They would each be flat at that point, impossible by strong unique continuation. This is the same argument as in [audit.md, Section 5.1](audit.md).

For the assertion with index \(m\), use any initial local \(m\)-coordinates \(z\), with no transverse variables. For the index \(d<m\) assertion the set of rank exactly \(d\) is open of full measure, since higher rank would hold on an open set of positive measure. On a rank-\(d\) box use \(d\) independent probes as initial coordinates \(z\) with transverse coordinates \(y\). By the rank bound, on a product box all the other probes are smooth functions of \(z\) alone. Their positive-order jets in \(z\) still separate nonconstant linear combinations. Write \(d\) for the number of active coordinates in either case.

### A choice of coordinates with uniformly independent finite jets

Fix \(r=m+5\) as in Section 3. At the center \(z=0\) take \(M>1\) so large that the jets through order \(M-1\) of \(1,f_1,\ldots,f_b\) are independent. This is possible by finite-dimensionality and the absence of flat combinations. Change only the active coordinates by
\[
                     x_i=z_i+t z_i^M,\qquad 1\le i\le d .
\]
For sufficiently large fixed \(t>0\), the functions
\[
      1,\ f_1,\ldots,f_b,\quad x^\alpha
        \quad(0<|\alpha|,\ 0\le\alpha_i\le r)
\tag{18}
\]
have independent jets of order at most \(Mdr\) at the center. Indeed divide the jet column for \(x^\alpha\) by \(t^{|\alpha|}\). Its limit as \(t\) grows is the monomial \(z^{M\alpha}\), with distinct columns, all of whose Taylor orders exceed \(M-1\). The preceding lower-order independent jets separate the other columns. A finite nonzero minor then persists at some finite \(t\). The coordinate derivative at zero is the identity, so shrink to a box on which the coordinates are valid and the jet minor stays nonzero on its compact closure. This is a local chart choice, not a transformation prescribed in a comparison of two models.

Denote by \(G\) the fixed finite-dimensional span of (18) on this box. For each subcube \(B\) in the \(x\)-coordinates and each \(u\in G\) one has a scale-independent inverse estimate
\[
          \|u\|_{C^a(\text{scaled }B)}\le C_a
                 \|u\|_{L^2(\text{conditional }B)}
 \tag{19}
\]
for each fixed \(a\), with the left side computed after scaling to a unit cube. To prove it, fix a norm \(|u|_G\) of the coefficient vector and write \(J=Mdr\). The finite jet lower bound gives \(\sum_{|\alpha|\le J}|\partial^\alpha u(x)|\ge c|u|_G\) uniformly on this patch. For a cube of side \(l\le1\) centered at \(x\), let \(B_u=\sum_{|\alpha|\le J} l^{|\alpha|}|\partial^\alpha u(x)|\ge c l^J |u|_G\). Its scaled Taylor polynomial through degree \(J\) has \(L^2\) norm comparable to \(B_u\) by finite-dimensionality and the density comparison. The remainder has scaled \(C^a\) norm at most \(C_a l^{J+1}|u|_G\), by Taylor estimates for derivatives up to order \(J\) and direct scaled bounds for higher derivatives. For all small enough cubes this proves (19). For larger cubes, compactness of their possible centers and lengths and the same jet nonvanishing give the lower bound on the conditional norm. Bounded density changes with a fixed comparison ratio do not affect the conclusion. The argument also applies to a subbox after a common affine rescaling of the original coordinates.

### Transferring the construction

Take coordinate cubes as in Section 7, and make the conditional transverse volume uniform leaving the new \(x\) unchanged. Use \(A_k\) consisting of arbitrary restrictions of \(G\) on each active dyadic cube, instead of plain tensor polynomials. The dimension bound of Section 3 changes only by a fixed constant. The spaces contain all tensor polynomials used for approximation, all the probes, and the constant. Every \(f_i\) depends only on \(x\). Equation (19) gives uniform boundedness of the conditional \(L^\infty\) projections in the active variables. Therefore the smooth approximation and row estimates of Section 5 apply unchanged, using Taylor polynomials in \(G\).

For the off-diagonal estimate (6), on a level \(j\) active cube subtract the central value of \(f_i\). The resulting factor has scaled \(C^{r+1}\) norm \(O(2^{-j})\). Multiply it by a vector in \(G\) and use (19). The degree-\(r\) Taylor approximation of this product on the finer cubes has uniform error at most \(C 2^{-j}2^{-(r+1)(k-1-j)}\) times the conditional \(L^2\) norm of the input. As before the transverse variables are unaffected by multiplication. Thus (6) holds for every \(M_{f_i}\) and the exact compensation (7)–(8) remains valid.

There is a further conditioning issue when the probes have more components than their differential rank. The conditional covariance of all \(f_i\) on a small active cube need not be bounded below by a constant times the squared side length. The correct estimate is directional. For **any** combination \(F=\sum_i a_i f_i\), let \(\bar F_B,\sigma_B(F)\) be its conditional mean and standard deviation on a dilation box \(B\) of Section 3. The matrix \(B_{F,n,s}=\sum_i a_i B_{i,n,s}\) satisfies
\[
           \|B_{F,n,s}|_B-\bar F_B I\|\le C\,\sigma_B(F).
 \tag{20}
\]
Indeed (19) bounds the full scaled \(C^{r+1}\) norm of \(F-\bar F_B\) by \(C\sigma_B(F)\). This handles the uncorrected compression. On \(B\), the level \(j=n-s\) cubes in the correction are either \(B\) itself or its immediate children. The same derivative bound on these cubes and the preceding Taylor argument give
\[
       \|E_n M_F E_j|_B\|\le C\,\sigma_B(F)\,2^{-(r+1)s}.
\]
This absorbs the coefficient (5), proving (20). In the case without correction only the uncorrected estimate is needed.

All \(1,f_1,\ldots,f_b\) remain independent on each box by the jet property. The matrices (7) send \(1\) to \(f_i\) there and \(B_{i,n,s}f_l=B_{l,n,s}f_i\). If \(j\ge1\) the correction kills all these starting vectors because their extensions by zero on the box belong to \(V_{j-1}\). If \(j=0\) the extra part on \(f_l\) is proportional to \(E_n(f_if_l)\), symmetric in the two indices, and the part on 1 is zero. No polynomial identity for \(f_if_l\) is needed.

Now center and orthonormalize all \(b\) probes on each dilation box in their true conditional covariance. Equation (20) gives uniformly bounded matrices for every resulting unit direction. The initial-column and symmetry identities are preserved by affine linear recombination because multiplication is commutative on the initial columns. The simultaneous finite dilation applies in these normalized coordinates with uniform bounds. Undoing the change, each atomic \(g_i\) differs from \(\bar f_{i,B}\) by at most \(C\,\sigma_B(f_i)\le C'\ell\), where \(\ell\) is the active side length. The uncorrected compression differs from the same scalar by \(O(\ell)\) as well. This proves the final bound in (10), and (11)–(17) now follow in the same spaces.

The patchwise size choices of Sections 6–7 apply since all comparison constants are uniform over subcubes of the fixed chart. This verifies the statement for every smooth finite heat band, including the lower first index under constant rank almost everywhere. \(\square\)

In combination with [the local obstruction in countable_boundary.md, Theorem H3](countable_boundary.md), when the source observation space is total and the rank is \(d\) almost everywhere, the first Lorentz index and the second-index endpoint are sharp. Every \(q>1\) is attained by one model. Membership of all errors in \(S_{d,1}\) is impossible. For a nonconstant scalar the obstruction is trace class, and it applies to the prescribed isometry even without a word-based totality assertion.

## 9. An elementary proof of the scalar lower endpoint

The direct trace argument in [countable_boundary.md, Section 4](countable_boundary.md) has a one-dimensional counterpart. Let \(A=M_f\), \(B=M_g\), \(U\) any isometric embedding with \(U^*BU=A\) into an atomic space, and \(L=BU-UA\). A regular patch of \(f\) gives a reducing copy of \(M_x\) on \(L^2(I,dx)\) for a bounded nondegenerate interval \(I\), with inclusion \(J\). In local coordinates \(f=x\), multiply a function of \(x\) alone by the inverse square root of the marginal density on a product box and extend by zero. This gives an isometry and the intertwining is immediate.

On \(I\) put
\[
        D_\epsilon(x,y)=\frac{x-y}{(x-y)^2+\epsilon^2}
              =\int_0^\infty e^{-\epsilon t}\sin((x-y)t)\,dt .
\]
Then \(\|D_\epsilon\|\le\pi\) uniformly. Indeed extending a test function by zero to the line gives the restriction of a Fourier multiplier with symbol \(-i\pi\,\operatorname{sgn}(\xi)e^{-\epsilon|\xi|}\) in the convention with forward kernel \(e^{-ix\xi}\). This follows by writing the displayed sine as two exponentials and applying Plancherel. The commutator \([M_x,D_\epsilon]\) has kernel \((x-y)^2/((x-y)^2+\epsilon^2)\), tending in Hilbert–Schmidt norm to the constant kernel 1 by dominated convergence.

For finite diagonal projections \(Q_n\) increasing to the identity on the sites, set \(T_n=J^*U^*Q_n UJ\). The trace identity and the uniform bound give
\[
     \langle T_n1,1\rangle
      =\lim_{\epsilon\downarrow0}\operatorname{Tr}([T_n,M_x]D_\epsilon)
      \le \pi\|[T_n,M_x]\|_1 .
\]
On the other hand \(U^*L=0\) and \(Q_n B=BQ_n\) imply
\[
       [M_x,T_n]=J^*\big(-U^*(I-Q_n)L+L^*(I-Q_n)U\big)J.
\]
If \(L\) were trace class the right-hand trace norm would tend to zero by approximation by finite-rank operators. The left-hand side of the preceding trace inequality tends to \(|I|>0\). This contradiction excludes trace class. More quantitatively, if \(\operatorname{rank}Q_n=n\), the commutator has rank at most \(2n\) and operator norm at most \(2\|(I-Q_n)L\|\). Hence \(\|(I-Q_n)L\|\ge |I|/(8\pi n)\) for large \(n\). This is a lower bound for exhaustion by actual sites, not for the best unrestricted rank-\(n\) approximation. The auxiliary \(\epsilon\) here regularizes the proof kernel only.

## 10. Distinct atomic values and the range of the probes

The upper theorems allow more control than a finite set of values replicated across hidden atoms. In Theorems 2–3 the finite dilations can be chosen so **each individual nonconstant basis probe is injective on the countable sites**, and likewise for any fixed countable list of nonconstant linear combinations. In Theorem 2 the joint values can further be chosen inside the actual regular image \(f(X_{\rm reg})\). There is no corresponding joint-image claim for redundant coordinates in Theorem 3.

Here is a finite argument preserving the exact compression. In each local simultaneous dilation the coordinate column \(A=(1,Y,Z)^t\) satisfies \(EAA^t=I\) and \(E[Y_i AA^t]=B_i\) for the centered normalized probes. Let \(\Phi\) collect all the scalar polynomial entries in these matrices. Their degree in \((Y,Z)\) is at most three. The constructed support lies in the interior of an open bounded convex box \(\Omega\) obtained by increasing the uniform coordinate bounds by a factor of two. Its first probe coordinates remain bounded independently of the block size, and every remaining coordinate \(j\) still has a bound \(C\sqrt{j+1}\).

The moment vector \(E\Phi\) is in the relative interior of the convex hull of \(\Phi(\Omega)\). Otherwise a nontrivial supporting affine functional yields a polynomial of degree at most three, nonnegative on \(\Omega\) and zero at every support point. The zero set of such a polynomial inside this box is convex. Indeed every segment between two distinct zeros lies on a univariate restriction with two distinct interior double roots, forcing that restriction to vanish identically. The support affinely spans the whole \((Y,Z)\)-space by \(EAA^t=I\). Its convex hull has interior, so the polynomial vanishes identically, a contradiction.

Consequently there is a finite list of points in \(\Omega\) whose moment polytope contains \(E\Phi\) in its relative interior with full relative dimension. For instance express a small coordinate cross-polytope about \(E\Phi\) in the affine hull by finite convex combinations. This property persists under small perturbations of those finitely many points, since the support function of the convex hull changes by at most the largest change of a vertex. Perturb them successively, avoiding equality of the prescribed linear observables with any previously chosen value. In normalized local coordinates each excluded equality removes a proper affine hyperplane because the local probe transformation is nonsingular. A countable union of these can be avoided in every open ball. Use new positive convex weights representing the same moment vector, discarding any zero masses. This changes neither matrix identity, and the enlarged coordinate bounds are fixed before the positivity estimates. Apply the construction over the countable family of dilation blocks in sequence. It proves the injectivity assertion without identifying any atom with a prescribed point.

For Theorem 2 the active coordinates of the original chart are the probe values themselves. Before the final chart subdivisions take compact subboxes inside the regular coordinate domains. Adjust their sizes further so the known uniform excursion bound in (10), after the factor of two, is strictly smaller than the available coordinate margin to the boundary of the larger chart. Then every joint output belongs to its regular chart image. One may use the same perturbation argument there. In contrast, a redundant tuple with a definite quadratic constraint can be forced to leave its image, by [Theorem H2](countable_boundary.md).

Thus a single scalar probe with a distinct value at every site is fully compatible with the sharp Lorentz construction. Distinct recorded values do not supply the right to insert arbitrary nonlinear functions of the value at one instant when only linear positive-gap words are compared.

## 11. Scalar coincidence data of any fixed static order

In Theorem 2 with \(d=1\), one can also impose any fixed finite list of static moments together with the Lorentz bounds. Distinctness of the atomic values can be retained by a modification of Section 10.

Fix \(a\ge1\) and increase the polynomial degree \(r\) of the active variable to at least \(\max(m+5,a+1)\). In each dilation box \(B\) let \(F\) be the centered, conditionally normalized scalar coordinate. The conditional powers of \(F\) through any fixed order have Gram matrices bounded uniformly above and below away from degeneracy. After scaling, the active interval is a fixed unit interval with density comparable to uniform, and its mean and standard deviation stay in a compact set with the latter bounded below. Thus ordinary polynomial norm equivalence gives the assertion.

Use the normalized version of (7) corresponding to \(F\). On every polynomial in \(F\) of degree \(<a\) this matrix acts by actual multiplication by \(F\). For \(j=n-s\ge1\) the correction kills all polynomial vectors through degree \(a\) by support on \(B\) and membership in level \(j-1\). For \(j=0\), powers through \(a+1\) already lie in \(V_0\). Without correction the same conclusions follow by projection. In particular the leading block in the first \(a+1\) orthonormal polynomials has the entries \(\int F p_i(F)p_j(F)\), \(0\le i,j\le a\). The remaining matrix norm is uniformly bounded by the normalized estimate (9).

The [polynomial dilation of audit.md, Section 7](audit.md) therefore applies on each box with uniform bounds. It gives the true first \(2a+1\) static moments and maps every power through degree \(a\) to the corresponding atomic power. It can force the next even moment to be strictly larger. The local coordinate ordering in (15) can start with these finitely many additional vectors without changing the bounds. The uniform supports and triangular factors again yield (10) and (17). After undoing the local affine change, conditional static equality through \(2a+1\) and strict increase at \(2a+2\) hold throughout the union. Moreover \(T_n\) fixes the global powers through \(a\) in the chart since they belong to \(V_0\). Thus \(Uf^j=(Uf)^j\) for \(j\le a\) on the assembled space. This permits up to \(a\) coincident factors at either endpoint of a word, with each internal instant carrying just one factor and positive gaps between distinct instants.

To arrange distinct atomic values simultaneously, include the moment \(E Y^{2a+2}\) in the finite list \(\Phi\) together with \(E AA^t\) and \(E YAA^t\) for \(A=(p_0(Y),\ldots,p_a(Y),Z)^t\). A supporting polynomial on the open box in \((y,z)\) would have the form
\[
     Q(y,z)=q(y)+b(y)^t z+z^t(D+yE)z
\]
with \(q\) of degree at most \(2a+2\), each entry of \(b\) of degree at most \(a+1\), and \(D,E\) symmetric. At each exceptional value \(y=\pm R\), the conditional \(Z\) has strictly positive definite covariance, so its support affinely spans the whole remaining space. Nonnegativity and vanishing on that support force the quadratic polynomial in \(z\) to vanish identically there by the double-root argument. Thus \(D+RE=D-RE=0\). With no remaining coordinates this part is vacuous. At every supported \(y\) the remaining affine function of \(z\) has an interior minimum zero, hence \(b(y)=0\) and \(q(y)=0\). There are at least \(a+2\) supported values of \(y\). Indeed the moment matrix of \(1,Y,\ldots,Y^{a+1}\) is positive definite, being the continuum one plus a positive increment in its last diagonal entry. Therefore \(b\) vanishes identically. The nonnegative polynomial \(q\) has at least \(a+2\) interior double roots, forcing it too to be zero. This proves the required relative-interior property. Section 10's finite perturbation and reweighting now give distinct values while preserving the stated moments and the multiplier matrices. The first polynomial coordinates are always evaluated at the new \(Y\), so the endpoint power equalities persist. The range guarantee follows by choosing subboxes sufficiently small for the enlarged uniform support.

The obstruction to equality of all orders at a repeated interior time remains. For a cyclic scalar square, the repeated-middle test in [audit.md, Section 7](audit.md) detects the nonzero leakage even in these compact examples.

## 12. Verification

The [independent finite check](audit_compact_checks.py) assembles piecewise Legendre spaces through five dyadic refinements for the two probes \(x,x^2\) and computes the full compensated matrices in the finest basis. It uses normalized columns with a common finite cap of 24000, for which the algebraic compensation is exact regardless of the cap. At shifts \(A=1,9,97\) the maximum matrix errors were at most \(5\times10^{-14}\), the off-box blocks were zero, and all normalized local matrix norms were below \(3.06\). The script also checks the regularized scalar commutator numerically on 256 points. The cap is a test of the matrix identities only. The slow infinite tails, the smooth estimates and Lorentz summability are handled by the proofs above.

## 13. Recovering a dimension from the positive-gap observations

Consider the intrinsic half-word Hilbert space \(\mathcal H\) from [Theorem H1](countable_boundary.md). The data are the retained inner product, unit, restricted transition and all stationary words with strictly positive integer gaps. As in H1 the band is invariant and the competing probes are bounded. Join propagated half words for their Gram matrix, and insert one factor \(f_i\) at the junction without merging the two positive outer waits to obtain the matrix elements of a multiplier \(M_i^{\rm obs}\) on this space. The resulting form is bounded whenever the data admit the stipulated smooth source. On the source the closed reached space is invariant under the observed multipliers because the heat step is self-adjoint and injective, as in H1. The same construction in any matching countable reversible realization gives a forced isometry \(J\) into its weighted site space. Define its observed errors \(L_i=M_{g_i}J-JM_i^{\rm obs}\). This definition needs no labelling of the continuum points and no choice of an extension on the unobserved complement.

**Corollary.** Assume the word data have a smooth finite-band realization whose joint evaluation has rank \(d\) almost everywhere. Then
\[
  d=\inf\{p\ge1:\ \text{some matching countable reversible realization has }
                      L_i\in S_p\text{ for every }i\}.
\]
For \(d>1\) the infimum is attained. For \(d=1\) it is not. In the finer Lorentz scale the corresponding feasibility test at first index \(d\) succeeds for every \(q>1\) and fails for \(q=1\). In these statements one may require a complete matching cutoff if the smooth observation band was itself complete.

**Proof.** Theorem 3 gives the upper bounds by restricting its isometry and error operators to the reached space. For the lower bound choose \(d\) linear combinations with independent differentials in a patch. If the reached space is total, use [Theorem H3](countable_boundary.md) and Section 9 directly. Even without totality the reached space contains every polynomial in the probes and their \(L^2\) closure, since it contains 1 and is invariant under their multipliers. In particular it contains the pullbacks of \(L^2(\nu)\) for the law \(\nu\) of the chosen \(d\) probes. The pushforward of the source volume on a small product chart has strictly positive density on a box \(B\subset\mathbb R^d\). Thus on that box the absolutely continuous part of \(\nu\) has density \(w>0\) almost everywhere. Removing a Lebesgue-null support of its singular part and dividing by \(\sqrt w\) gives a reducing copy of \(L^2(B,dx)\) inside \(L^2(\nu)\). The same direct local trace proofs now apply there. All the observed errors cannot lie in \(S_{d,1}\). For \(1\le p<d\), \(S_p\subseteq S_{d,1}\) by Hölder. Finite changes of the probe basis leave these conditions unchanged by linearity and the ideal property. This proves the assertions. \(\square\)

In particular, when the observed coordinates have rank four almost everywhere on a four-manifold, this variational criterion determines a lower bound of four on **every** smooth finite-band realization of the data, whether or not the competing one is minimal. A lower-dimensional competitor would supply a countable realization in a forbidden ideal via Theorem 3 restricted to the same reached space. Extra invisible compact factors can raise the actual dimension. The criterion measures the rank visible to these probes. It gives no universal dimension of a lattice assigned to the sites. If the source rank varies on sets of positive volume, the established lower bound uses the maximum rank and the general upper bound uses the ambient dimension. No general equality between those two bounds is asserted here.
