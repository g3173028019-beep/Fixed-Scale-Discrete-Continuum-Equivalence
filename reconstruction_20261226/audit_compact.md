# Countable positive-gap realizations with compact multiplier errors

26 December 2026

## 1. Statement

Let \(X\) be a closed connected smooth Riemannian manifold of dimension \(m\), equipped with probability volume and \(K=e^{-\tau H}\), where \(H\) is the positive Laplacian and \(\tau>0\) is fixed. Let \(f=(f_1,\ldots,f_d)\) be smooth real probes with differentials of rank \(d\) almost everywhere. Put \(V=\operatorname{span}\{1,f_1,\ldots,f_d\}\). In particular the scalar case includes every nonconstant Laplace eigenfunction. Throughout, \(d\) is the number of independent observed coordinates. It need not equal \(m\).

**Theorem 1.** There exist a countable probability space with positive masses \(w_z\), a real isometry \(U:L^2(X)\to\ell^2(w)\), and bounded real functions \(g_i=Uf_i\) with
\[
 U1=1,\qquad U^*M_{g_i}U=M_{f_i},\qquad
 L_i=M_{g_i}U-UM_{f_i}=(I-UU^*)M_{g_i}U\in\bigcap_{p>d} S_p .
\]
Here \(S_p\) consists of compact operators whose singular values are \(p\)-summable. The transition \(P=UKU^*\) has all entries strictly positive, is reversible and positive semidefinite, and has precisely the nonzero spectrum of \(K\), with multiplicities. Every stationary word in the probes and the unit agrees for all lengths and all strictly positive integer gaps. When \(V\) is the entire heat cutoff, \(UV\) is precisely the corresponding entire cutoff. No information about the pointwise products at coincident instants is presumed.

The scalar rank hypothesis is automatic for a nonconstant eigenfunction. Indeed no point has all positive-order derivatives zero. Otherwise \(f-f(x)\) is flat there, so applying \(H\) makes the nonzero-eigenvalue function flat there, contradicting strong unique continuation as in [Donnelly and Fefferman, Theorem 1.1](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=1). At any critical point of first nonzero derivative order \(j\ge2\), a partial derivative of order \(j-1\) vanishes with nonzero differential. The critical points of that order lie locally in smooth hypersurfaces by the implicit function theorem. Countably many coordinate patches and derivative orders suffice.

The construction refines the finite dilations of [audit.md, Sections 3–5](audit.md). The main change is to put the correction only at the final spectral block of each finite random truncation. In local polynomial spaces multiplication couples adjacent blocks only. Consequently each corrected matrix splits into spatial pieces of shrinking diameter in the observed coordinates. These two facts are what give compactness.

## 2. One normalized coordinate box

Work first on a box with scaled coordinates \((x,y)\in[0,1]^d\times[0,1]^{m-d}\), with a probability density between two fixed positive constants. It may be merely measurable. The probes on this box are the coordinates \(x_i\), allowing an affine change of each at the end. All constants in this local argument depend only on \(m,d\) and the two density bounds, except for the explicitly chosen smooth norm.

Split only the \(x\)-coordinates into level \(k\) dyadic cubes of side \(2^{-k}\), keeping the entire transverse \(y\)-cube. Let \(V_k\) consist of functions polynomial of coordinatewise degree at most \(k+1\) in all \(m\) variables on each such piece. The spaces are nested and exhaust a dense subspace by polynomial approximation. Write \(\Pi_k\) for their projections, \(E_0=\Pi_0,\ E_k=\Pi_k-\Pi_{k-1}\) for \(k\ge1\), and \(M_i=M_{x_i}\). Then
\[
 \dim V_k=2^{kd}(k+2)^m,\qquad M_i V_k\subseteq V_{k+1}.
\]
Self-adjointness gives \(E_jM_i E_k=0\) for \(|j-k|>1\). Moreover
\[
 \|E_{k+1}M_i E_k\|\le 2^{-k}.
 \tag{1}
\]
Subtract the multiplier by the level \(k\) piecewise coordinate center, which sends \(V_k\) to itself. The remaining multiplication has operator norm at most \(2^{-k}\).

### Exactly compensated adjacent blocks

Let \(t_k=k+1,\ q_k=t_k^{-2}\), take \(\Pr(N=n)=w_n'=q_n-q_{n+1}\), and set
\[
  T_n=\sum_{k\le n} t_k E_k,\qquad
  c_n=\left(\frac{t_n}{t_{n-1}}-1\right)\frac{q_n}{w_n'}
     =\frac{(n+2)^2}{n(2n+3)}\quad(n\ge1).
\]
Thus \(\Pr(N\ge k)=q_k\) and \(0<c_n<2\). Define on \(V_n\)
\[
 B_{i,n}=\Pi_n M_i\Pi_n+
     c_n\big(E_n M_i E_{n-1}+E_{n-1} M_i E_n\big)
 \tag{2}
\]
with correction absent at \(n=0\). The identities
\[
       \sum_n w_n'T_n^2=I,\qquad
       \sum_n w_n' T_n B_{i,n}T_n=M_i
 \tag{3}
\]
hold on finite block vectors, extending by boundedness of the bilinear forms. Indeed each diagonal block gets coefficient \(q_k t_k^2=1\). The adjacent pair \(k-1,k\) receives coefficient \(t_{k-1}t_k(q_k+w_k'c_k)=1\). There are no other blocks. Positive compensation never exceeds a constant.

### Local finite isometries

At truncation \(n\) partition into the dyadic boxes \(B\) of level \(a_n=\max(0,n-2)\) in the observed directions. The matrices (2) split over these boxes. This follows since every projection present in them is local on boxes of level at least \(a_n\). In particular the \(E_{n-1}\) term uses \(\Pi_{n-2}\) when \(n\ge2\). Use the conditional probability on a box \(B\). Write \(\ell=2^{-a_n}\), \(x_B\) for the observed center, and \(G_i=(x_i-(x_B)_i)/\ell\). Then \(\|B_{i,n}-(x_B)_i I\|\le C\ell\) on that box by (2), since the constant part of the correction vanishes.

On each \(B\), the operators \(B_{i,n}\) have \(B_{i,n}1=x_i\) and \(B_{i,n}x_j=B_{j,n}x_i\). For \(n\ge2\), the restrictions of \(1,x_j\), extended by zero off the box, belong to \(V_{n-2}\), so the correcting blocks kill them. For \(n=1\) the only new contribution on \(x_j\) is \(c_1 E_1(x_i x_j)\), symmetric in the two indices, and on 1 it is zero. For \(n=0\) these properties follow by projection.

Center and orthonormalize \(G_1,\ldots,G_d\) in conditional probability, yielding \(F_1,\ldots,F_d\). Their covariance before orthonormalizing has eigenvalues bounded above and bounded below away from zero by the density comparison with the uniform cube. The corresponding linear transformation of \(B_{i,n}-(x_B)_i I\), after dividing by \(\ell\) and centering, has uniformly bounded matrix norms. These transformed matrices send \(1\) to the respective \(F_i\) and satisfy the same symmetry on \(F_j\).

Use the simultaneous finite dilation of [audit.md, Section 5.2](audit.md), in an ordered orthonormal basis starting with \(1,F_1,\ldots,F_d\). On a finite probability space it gives a unital isometry \(S_{n,B}\) and outputs \(g_{i,n,B}=S_{n,B}x_i\) with
\[
 S_{n,B}^* M_{g_{i,n,B}} S_{n,B}=B_{i,n}|_B,\qquad
 |g_{i,n,B}-(x_B)_i|\le C\ell .
 \tag{4}
\]
The image of basis vector \(j\) is bounded pointwise by \(C\sqrt{j+1}\), independent of the matrix dimension. These estimates follow from bounded support in the normalized variables and the lower triangular choice of conditional covariance factors in that dilation. The coordinate labels \(j\) are local to the box. Direct sum over \(B\), with their probability masses, gives \(S_n\) and \(g_{i,n}\) on a finite probability space. In particular
\[
     \|M_{g_{i,n}}S_n-S_n\Pi_n M_i\Pi_n\|\le C2^{-n}
     \quad\text{on }V_n ,
 \tag{5}
\]
by subtracting the blockwise centers in both terms.

Give the disjoint union over \(n\) masses \(w_n'\), and define \((Uu)_n=S_n T_nu\). Equations (3)–(4) give the required isometry and exact compressed multipliers on the box. Also \(U1=1\) and \(Ux_i=g_i\) since \(1,x_i\) belong to \(V_0\).

## 3. Singular values on a box

For \(h\perp V_{k-1}\) (with \(V_{-1}=0\)), write the error in the \(n\)-th component as
\[
  (M_{g_{i,n}}S_n-S_n\Pi_n M_i\Pi_n)T_n h
       + S_n\Pi_n[M_i,T_n]h .
\]
The first term has total squared norm at most \(C4^{-k}\|h\|^2\) by (5), since \(T_n h=0\) for \(n<k\) and (3) gives \(\sum_n w_n'\|T_n h\|^2=\|h\|^2\).

For the commutator write \(t_{n,j}=t_j\mathbf 1_{j\le n}\). Its \(l,j\) block is \((t_{n,j}-t_{n,l})E_lM_iE_j\), with only \(|l-j|=1\) contributing. For each pair \(\sum_n w_n'|t_{n,j}-t_{n,l}|^2\le4\), by the first identity of (3) and the squared triangle bound. For each output level there are at most two input levels. Squaring, summing first over \(n\), and applying (1) bound the total squared norm of the second term by
\[
      C\sum_{j\ge k}4^{-j}\|E_j h\|^2\le C4^{-k}\|h\|^2.
\]
Thus \(L_i\) has norm at most \(C2^{-k}\) on the complement of a subspace of dimension \(2^{(k-1)d}(k+1)^m\) for \(k\ge1\). This proves compactness and
\[
      \|L_i\|_{S_p}^p\le C^p\sum_{k\ge0}2^{k(d-p)}(k+2)^m
      \qquad(p>d)
 \tag{6}
\]
by the singular-value approximation characterization. In particular no gap in the Schatten exponent above \(d\) is needed. Rescaling the observed coordinates to side lengths bounded by \(a\) multiplies the right side by at most \(a^p\).

## 4. Smooth test rows and positivity

We need uniform bounds over all atoms for the action on smooth inputs. In the finite dilation for \(B\), after the required initial vectors, order the orthonormal basis to respect the nested restrictions \(V_k|_B\) for \(0\le k\le n\). These restricted spaces have dimension at most \(4^d(k+2)^m\). Indeed \(B\) meets only one level \(k\) box in its interior for \(k\le n-2\), and at most \(4^d\) such boxes for the two final levels. The coordinate bound after (4) and Cauchy–Schwarz then give
\[
   |(S_{n,B}(E_k h|_B))(z)|\le C(k+2)^m\|E_k h\|_\infty .
 \tag{7}
\]
The restriction is an actual element of the finite-dimensional local space, and its conditional \(L^2\) norm is bounded by its essential supremum.

For a smooth \(h\) on the entire normalized cube, and \(s>m\) an integer, there is a tensor polynomial of degree at most \(k\) in each variable with uniform error at most \(C_s(k+1)^{m-s}\|h\|_{C^s}\). To see this, substitute \((1+\cos\theta_j)/2\) in each variable. Integrating the periodic Fourier coefficients by parts \(s\) times in a highest-frequency coordinate bounds them by \(C_s(1+|\nu|)^{-s}\|h\|_{C^s}\). The rectangular Fourier truncation becomes a polynomial by evenness in each coordinate and the cosine recurrence. The tail bound follows by summing the coefficients.

On any dyadic piece with its conditional measure the uniform norm of a coordinatewise degree-\(k+1\) polynomial is bounded by \(C(k+2)^m\) times its \(L^2\) norm. Indeed after affine rescaling one can use the orthonormal tensor Legendre polynomials for uniform probability, since each degree \(j\) one-variable member has squared supremum at most \(2j+1\) and the conditional density is comparable to uniform. Cauchy–Schwarz and \(\sum_{j=0}^{k+1}(2j+1)=(k+2)^2\) give the bound. The same estimate bounds \(\Pi_k\) from \(L^\infty\) to \(L^\infty\) by the piecewise orthogonal projection property. Subtract the preceding approximating polynomial, killed by \(E_k\) for \(k\ge1\), to get
\[
             \|E_k h\|_\infty\le C_s (k+2)^{2m-s}\|h\|_{C^s}.
\]
Increase the constant for \(k=0\). By (7) and \(t_k=k+1\), choosing \(s>3m+2\) yields
\[
       |(Uh)(z)|\le C_s\|h\|_{C^s},\qquad (U1)(z)=1
 \tag{8}
\]
uniformly in all output atoms. This estimate uses only the original density bounds, with no dependence on its derivatives.

## 5. Patching, the transition, and exact words

On the full-measure open set of rank \(d\), use coordinate charts beginning with the \(f_i\). Cover this set by a countable locally finite family of open coordinate boxes \(D_j\) with compact closure in such charts. One construction takes a compact exhaustion with each compact set in the interior of the next and covers each successive compact layer by finitely many boxes in a slightly enlarged layer avoiding earlier ones. In particular each \(\overline{D_j}\) meets finitely many boxes. Give \(D_j\) the measure \(\mu/m(x)\) restricted there, where \(m(x)\) counts covering boxes. These measures sum to \(\mu\). On each chart they have density bounded above and below by positive constants, possibly depending on \(j\). Edges of subsequent subdivisions have zero measure. Normalizing the measure of any subbox and rescaling to the unit cube leaves density bounds uniform within that chart.

First subdivide each \(D_j\) finitely in every variable into sufficiently small boxes. The sizes are chosen for the following purpose. On any such box or any smaller coordinate subbox, a smooth global test \(h\) written in scaled coordinates differs from its value at the subbox center by at most \(C_j a\|h\|_{C^s(X)}\) in scaled \(C^s\) norm when all unscaled coordinate side lengths are at most \(a\le1\). This follows by differentiating the affine rescaling followed by the chart inverse on the compact closure. Thus (8) gives, for the atom row \(\lambda_z\) and its box center \(p_z\),
\[
       |\lambda_z(h)-h(p_z)|\le \epsilon\|h\|_{C^s(X)}
 \tag{9}
\]
for any specified common \(\epsilon>0\), by making initial boxes small enough in each chart. This estimate is preserved by further subdivisions. We may also ensure that the deviations of the atomic coordinate values from the coordinates at the box centers are at most one using (4), so all the assembled \(g_i\) are bounded.

Now enumerate the initial subboxes by \(j\ge1\), using fresh indices. The bound on \(\|L_i\|_{S_p}\) in a single copy is \(C_j a_j B_p\) with
\[
      B_p=\left(\sum_{k\ge0}2^{k(d-p)}(k+2)^m\right)^{1/p}
\]
and \(a_j\) the largest side in the observed coordinates. Further subdivide this box into \(M_j^d\) equal boxes in those coordinates only. Then the sum of the \(p\)-th powers of the norms over these boxes is at most
\[
                  B_p^p (C_j a_j)^p M_j^{d-p}.
\]
Choose \(M_j\) finite with \(M_j\ge \max(1,C_j a_j)\) and \((C_j a_j)^{d+1/j}M_j^{-1/j}\le2^{-j}\). For every fixed \(p>d\), the part after \(B_p^p\) is bounded by \(2^{-j}\) for all sufficiently large \(j\). This gives simultaneous summability for every such \(p\) with one choice of boxes.

Take each local atomic output with total mass the measure of its subbox. The restriction operator \(J\) from the global space to the direct sum of the input subbox spaces with these masses is an isometry, since the overlapping measures sum to the original volume. It intertwines the true coordinate multiplications on the nose. Compose \(J\) with the direct sum of the box isometries to get \(U\). It is unital, and the compressions remain exact. Each final leakage is the direct sum of local leakages composed with \(J\). Their singular values in the direct sum are the union with multiplicities of the local ones, since multiplying domain and target norms by the same square root of mass leaves local singular values unchanged. Thus (6) and the preceding summability yield the claimed ideal membership. This argument does not require \(J\) to be onto.

Let \(k_\tau(x,y)>0\) be the smooth heat kernel against probability volume. Every row \(\lambda_z\) is a bounded \(L^2\) functional for that individual atom, since it uses only one finite truncation. The matrix of \(P=UKU^*\) therefore has entries
\[
              P_{zz'}=w_{z'}\lambda_z^x\lambda_{z'}^y k_\tau(x,y).
\]
Using (9) separately in the two variables and also on derivatives in the other variable gives
\[
  |\lambda_z^x\lambda_{z'}^y k_\tau-k_\tau(p_z,p_{z'})|
    \le (2\epsilon+\epsilon^2)\|k_\tau\|_{C^{s,s}}.
\]
Use a mixed norm controlling the separate derivatives through order \(s\) in each variable. Choose \(\epsilon\) so this bound is below \(\min k_\tau/2\), possible at the prescribed time on the compact square. Therefore all entries are strictly positive. The operator is reversible by self-adjointness, stochastic by \(P1=1\), and has precisely the nonzero spectrum of \(K\) because \(U\) is an isometry. Each positive transition power is \(UK^nU^*\). Between consecutive powers multiplication compresses exactly, and the first and last factors are carried by \(U\). This proves all the word identities and Theorem 1. \(\square\)

All subdivisions are used to define a single atomic space and to obtain inequalities. No limit of a heat time, microscopic spacing or operator identity enters the comparison. As in [audit.md](audit.md), the chain has unrestricted jumps and its nontrivial zero eigenspace absorbs the leakage. The construction gives no pointwise equivalence of the full algebras and assigns no canonical microscopic dimension.
