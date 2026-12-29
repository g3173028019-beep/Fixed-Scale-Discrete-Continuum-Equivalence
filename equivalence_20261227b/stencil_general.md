# A common displacement set on a smooth target with finite energy rows

## 1. A lower bound independent of harmonic coordinates

Fix a closed connected smooth Riemannian manifold \(Y\) with probability volume, \(K=e^{-\tau\Delta}\) at any fixed \(\tau>0\), and a finite observed heat band \(V\) containing the unit. Match all lengths of stationary words at strictly positive integer gaps with one unital identification on a reversible countable probability chain \(P\) with positive masses and bounded probes. Let \(U\) be the induced isometry of the smooth reached subspace into \(L^2(\pi)\), with rows \(h_x=U^*(\mathbf1_x/\pi_x)\). Assume the band contains \(r\ge1\) algebraically independent real functions. One may take \(r=d=\dim Y\) whenever the band has differential rank \(d\) somewhere, in particular for an immersive or separating smooth band. Write \(B_R(x)\) for support graph balls.

**Theorem GS.** Suppose
\[
              \sup_x |B_R(x)|\le C(1+R)^{r+1}.
 \tag{GS1}
\]
For every positive integer \(D\) there is \(R_D<\infty\) such that **each** ball \(B_{R_D}(x)\) either supports a nonzero finitely supported vector in \(\ker P\), or contains a row \(h_y\) with more than \(D\) distinct nonzero energy projections. The radius can be chosen uniformly over models with the stated smooth data and bound \(C\). A row's occupied projections include its nonzero constant part. No bound on eigenspace multiplicities is assumed.

Consequently if all rows have a common finite energy count and \(\ker P\cap c_{00}=\{0\}\), a positively separated Euclidean placement with bounded jumps requires
\[
                                  n\ge r+2.
 \tag{GS2}
\]
In particular this applies to a full lattice with the same finite displacement set at every site, or even with a common exposed displacement. For \(r=d=4\) the required dimension is at least six. The conclusion concerns all-length words at a single specified positive time. It is a lower bound under a finite energy support condition, independent of any imposed correspondence or harmonic labels.

The proof first recovers a fixed nonvanishing multiple of each spectrally sparse row using derivatives of a null function. It then uses a counting argument that allows unbounded dimensions within individual eigenspaces.

## 2. Differential elimination of a site value

Choose one nonconstant real \(f\in V\) and its representative \(g\). As in [CG](../dimensions_20261227/curvature_growth.md), the reached space reduces \(K\) and is invariant under all observed multipliers. For every observed \(u\) the row identities give
\[
      Kh_x=\sum_yP(x,y)h_y,\qquad
      M_uKh_x=\sum_yP(x,y)g_u(y)h_y,\qquad
                   \langle 1,h_x\rangle=1 .
 \tag{GS3}
\]
The \(L^2(Y)\)-valued sequence
\[
                         d_x=(f-g(x))h_x
\]
satisfies \(P d=0\), coefficientwise. These assertions use injectivity of the smooth heat, with no inverse discrete motion.

If \(h_x\) has at most \(D\) occupied energies there is a monic real polynomial \(p_x\) of degree \(D\) with \(p_x(\Delta)h_x=0\). Use the product over the occupied energies and pad with extra powers of the variable. Such a row is smooth. For \(F_x=M_{f-g(x)}\) and \(\operatorname{ad}_{F_x}L=[L,F_x]\), the iterated commutator is
\[
       \operatorname{ad}_{F_x}^{2D}p_x(\Delta)
           =(2D)!\,M_{(-|\nabla f|^2)^D}.
 \tag{GS4}
\]
Indeed \([\Delta,F_x]\) has order one, the double commutator is multiplication by \(-2|\nabla f|^2\), and the third vanishes. Distributing the \(2D\) commutators among \(D\) Laplacians puts exactly two on each, with coefficient \((2D)!/(2!)^D\). All lower powers vanish. These are differential identities on smooth functions only.

Put \(\kappa=|\nabla f|^{2D}\). In the expansion of (GS4) on \(h_x\), the term with no right factor \(F_x\) vanishes by \(p_x(\Delta)h_x=0\). All other terms have \(F_x h_x=d_x\) on the right. Expanding the remaining powers of \(F_x\) and the polynomial gives
\[
     \kappa h_x\in
       \operatorname{span}_{\mathbb R}
       \{A d_x:A\in\mathcal A_D\},\qquad
       \mathcal A_D=\{ M_f^i\Delta^j M_f^l:
                  i+l\le 2D-1,\ 0\le j\le D,\ i,l\ge0\}.
 \tag{GS5}
\]
All exponents here are integers. The coefficients can depend on the site, the probe value and the energies, while the list of operators is fixed. No upper bound on those coefficients is needed.

For an energy \(\lambda\) let \(\Pi_\lambda\) project onto the full smooth eigenspace. For arbitrary rows, including nonsmooth ones, define
\[
                 a_{x,A,\lambda}=\Pi_\lambda A d_x
 \tag{GS6}
\]
by testing against the smooth eigenfunctions with the formal adjoint \(A^*\). This requires only \(d_x\in L^2\). Each such vector-valued sequence in \(x\) is \(P\)-null by (GS3). In particular all scalar linear tests of it are null functions, even if considered solely as pointwise solutions.

## 3. Uniform cost per site

For a set of sites \(S\) put \(E_S=\operatorname{span}\{h_y:y\in S\}\) and denote by \(B_t(S)\) its \(t\)-neighborhood. Whenever the rows in \(S\) have at most \(D\) energies, each of the following operations costs at most \(D\) steps on \(E_S\):
\[
                    M_f,\qquad \Delta^j\ (j\ge0).
 \tag{GS7}
\]
Indeed, on a row \(h_y\) with \(D_y\le D\) distinct positive multipliers, polynomials in \(K\) through degree \(D_y-1\) interpolate both \(\lambda^j\) and the reciprocal heat multipliers on that row. Thus \(\Delta^j h_y\) is obtained in \(D_y-1\) steps by (GS3). To obtain \(M_f h_y\), interpolate the reciprocal, then apply \(M_f K\) once. The coefficients may be chosen separately per row, and the conclusion is membership in \(E_{B_D(S)}\). This interpolation is only on finite supports.

Put \(L_D=(2D+1)D\). If all rows of \(B_{L_D}(x)\) have at most \(D\) energies, then
\[
          A d_x\in E_{B_{L_D}(x)} \qquad(A\in\mathcal A_D).
\]
In fact multiplication in \(d_x\) and the \(i+l+1\) operations in \(A\) use at most \(2D+1\) applications of (GS7). The union of occupied energies of (GS6) at such a site therefore has cardinality at most
\[
                      T_D=D\,C(1+L_D)^{r+1}.
 \tag{GS8}
\]
This bound works for the whole list of \(A\)'s at once. It does not involve the angular dimensions of the energy levels.

## 4. A common family of tests with unbounded total cost

Let \(W_R\) be the span of all words of length \(R\) in \(M_u K\), \(u\in V\), applied to \(1\). These spaces are nested since \(K1=1\). They depend only on the continuum data. If even the center row \(h_x\) is spectrally sparse with bound \(D\), interpolation in (GS3) extracts \(1\) from \(h_x\) in at most \(D-1\) steps. Consequently
\[
                       W_R\subset E_{B_{R+D}(x)} .
 \tag{GS9}
\]
By [CG](../dimensions_20261227/curvature_growth.md), \(\dim W_R\ge\binom{R+r}{r}\). Multiplication by \(\kappa\) is injective on \(W_R\) whenever (GS9) holds with sparse rows throughout its ball. Indeed every member is then a finite spectral sum. The open set \(\{|\nabla f|>0\}\) is nonempty. A finite spectral sum vanishing on it has each eigencomponent vanishing there, by applying successive Laplacians and inverting the finite Vandermonde matrix. Weak unique continuation of Laplace eigenfunctions makes the sum zero. Equivalently for an immersion one can sum the identities (GS5) for a basis of probes to obtain an everywhere positive weight.

Suppose towards contradiction that arbitrarily large balls exist which are clean, meaning that they support no nonzero finitely supported null vector, and on which every row has at most \(D\) energies. The models can vary with the ball. Then the preceding observations apply for each fixed \(R\), and \(\kappa W_R\) consists of finite spectral sums by (GS5)–(GS9) on a sufficiently large such ball. Define
\[
              d_\lambda(R)=\dim\Pi_\lambda(\kappa W_R),\qquad
              b_\lambda=\sup_{R\ge D+1}d_\lambda(R)/R^r
 \tag{GS10}
\]
over integer radii. At each \(R\), \(\sum_\lambda d_\lambda(R)\ge\dim W_R\). For each fixed \(\lambda\), its eigenspace is finite-dimensional, so \(d_\lambda(R)/R^r\to0\). If \(\sum_\lambda b_\lambda\) were finite, dominated convergence would force \(\sum_\lambda d_\lambda(R)/R^r\to0\), a contradiction. Thus
\[
                                 \sum_\lambda b_\lambda=\infty .
 \tag{GS11}
\]
This use of separate optimizing radii avoids imposing any uniform bound on spectral multiplicities. All the quantities of (GS10) are common across the compared models.

## 5. Two-layer restriction with rank

Fix a sufficiently large clean sparse ball and a site \(x\) in its interior. Take \(R\ge D+1\) and require \(B_{5R+L_D}(x)\) inside the given ball. By (GS5) and (GS9) the vectors
\[
               a_{y,A,\lambda},\qquad
                   y\in B_{2R}(x),\quad A\in\mathcal A_D
\]
span a space containing the \(d_\lambda(R)\)-dimensional image of \(\kappa W_R\) at energy \(\lambda\). For every pair of consecutive distance layers \(l,l+1\) about \(x\), \(2R+1\le l<4R\), the span from those two layers also contains this image. To verify this, take any linear functional on the eigenspace vanishing on every displayed vector from the two layers. For each \(A\) the resulting scalar null function vanishes on those layers. Its truncation to \(B_{l-1}(x)\) is still null, since no row of \(P\) jumps beyond one graph step. Cleanliness forces the truncation to vanish. The functional therefore vanishes on the interior span, giving the claimed inclusion by duality.

Call a site incident to \(\lambda\) if at least one of its vectors (GS6) there is nonzero. With \(H_D=|\mathcal A_D|\), each pair of layers contains at least \(d_\lambda(R)/H_D\) incident sites. Counting the \(R\) disjoint pairs between radii \(2R+1\) and \(4R\) gives at least \(R d_\lambda(R)/H_D\) distinct incidences within \(B_{4R}(x)\).

Choose any finite set of energies with \(b_\lambda>0\), and for each choose \(R_\lambda\ge D+1\) with \(d_\lambda(R_\lambda)/R_\lambda^r\ge b_\lambda/2\). Write \(M=\max_\lambda R_\lambda\). Whenever \(l\ge4M\) and \(B_{2l+L_D+M}(o)\) is clean and sparse, apply the previous count to all \(x\in B_l(o)\) at each of these radii. Each list site for a fixed energy can serve at most \(C(1+4R_\lambda)^{r+1}\) starting sites. All counted sites lie in \(B_{2l}(o)\) and have the bound (GS8). Thus
\[
          T_D\,\frac{|B_{2l}(o)|}{|B_l(o)|}
             \ \ge\ \frac{1}{2H_D C\,5^{r+1}}
                          \sum_{\lambda\ {\rm selected}} b_\lambda .
 \tag{GS12}
\]
By (GS11) fix a finite selection so the implied ratio exceeds \(2^{r+2}\). Iterating on \(l=4M,8M,\ldots\) inside an arbitrarily large clean sparse ball violates the universal upper bound (GS1). A fixed finite number of iterations suffices, independent of the model. This proves GS.

Finally a separated placement with bounded jumps gives the polynomial upper bound at \(n\le r+1\) by packing. On the full lattice a common exposed move excludes a nonzero compact null vector. Indeed if \(z\) uniquely maximizes a functional on the finite displacement list and is present everywhere, at a minimizing site \(y\) of a nonempty finite support the row at \(y-z\) reaches only \(y\) in this support. Thus (GS2) follows. \(\square\)

## 6. The sharp excess-growth obstruction at differential rank \(r\)

**Theorem GSE.** Suppose \(r\) observed functions have independent differentials at some point. Replace (GS1) by
\[
           |B_t(x)|\le C(1+t)^{r+1} L(1+t),\qquad
                 \sum_{j\ge0}\frac1{L(2^j)}=\infty ,
 \tag{GS13}
\]
where \(L\ge1\) is finite and nondecreasing. The same local alternative in GS holds. In particular, a bounded-energy-count model with no finitely supported null vector requires convergence of the reciprocal sum. The exponent in the denominator is the actual differential rank used, even when it is less than the smooth dimension.

We give an annular rank proof which does not need unique continuation. Choose real observed functions \(f_1,\ldots,f_r\) as above and use \(f=f_1\) in §2. Write \(F=(f_1,\ldots,f_r)\). In a coordinate patch with first \(r\) coordinates \(F\), take a nonnegative nonzero smooth cutoff \(\psi\) supported compactly inside. We can restrict the patch so that \(\kappa=|\nabla f|^{2D}\) is bounded below by a positive constant there and the first \(r\) coordinates lie inside a single cube of side \(2\pi\). Use complexification in the following test.

For integers \(R\ge1\), \(m\in\mathbb Z^r\) with \(R\le\|m\|_\infty\le2R\), put
\[
                      w_m=\psi\,e^{\mathrm i m\cdot F}.
\]
They have a uniform Bessel bound, including over the full frequency lattice. Indeed integrate \(h\overline{\psi}\) times the volume density first over the remaining chart coordinates, which gives an \(L^2\) function of the first \(r\) variables with norm at most \(C\|h\|_2\) by Cauchy–Schwarz. Extend by zero on the \(2\pi\)-cube and use Fourier orthogonality.

Let \(\mathcal P_R\) be the polynomials in \(F\) of total degree at most \(C_0 R\) for a sufficiently large fixed integer \(C_0\). Taylor expansion of \(e^{\mathrm i x}\) through that degree with \(x=m\cdot F\) gives an element \(p_m\in\mathcal P_R\) with \(\|p_m-e^{\mathrm i m\cdot F}\|_\infty\le e^{-cR}\), since \(|x|\le C'R\) and the real-axis Taylor remainder is bounded by \(|x|^{C_0 R+1}/(C_0R+1)!\). Thus the vectors \(v_m=\kappa p_m\) have bounded norm and
\[
                  \langle w_m,v_m\rangle
                       =\int\psi\kappa\,d\mu+O(e^{-cR}).
\]
The integral is strictly positive. Here \(\mu\) is normalized volume.

For the projection below energy \(\epsilon R^2\), integrate by parts in a coordinate where \(|m_i|\ge R\). Testing against an arbitrary unit vector \(h\) of that low-energy span gives
\[
    |\langle w_m,h\rangle|
       \le C R^{-1}(\|h\|_2+\|\nabla h\|_2)
       \le C(R^{-1}+\sqrt\epsilon).
\]
This uses the smooth chart density, the compact support of \(\psi\) and the spectral energy identity. Above energy \(A R^2\), the \(L^2\) norm of the projection of \(w_m\) is at most \(C/\sqrt A\) by \(\|\nabla w_m\|_2\le CR\). Choose \(\epsilon>0\) small and \(A\) large before \(R\). For the projection \(\mathsf P_R\) onto \([\epsilon R^2,A R^2]\), it follows that \(|\langle w_m,\mathsf P_R v_m\rangle|\ge c_1>0\) uniformly at large \(R\).

Each \(w_m\) therefore has projection of norm at least \(c_2>0\) on \(\mathsf P_R(\kappa\mathcal P_R)\). Applying the Bessel bound to an orthonormal basis of this image and summing over the indicated \(m\) gives
\[
       \sum_{\epsilon R^2\le\lambda\le A R^2}
                 \dim\Pi_\lambda(\kappa\mathcal P_R)
           \ \ge\ \dim\mathsf P_R(\kappa\mathcal P_R)
           \ \ge\ c_3 R^r .
 \tag{GS14}
\]
This works in arbitrary multiplicity and only uses the chart for the testing vectors. The polynomials approximating the exponentials are global.

In a sufficiently large sparse region, (GS7) applied to all \(f_i\), together with initial extraction of 1, gives \(\mathcal P_R\subset E_{B_{C_4R}(x)}\) for \(C_4=D(1+C_0)\). Repeat the two-layer argument between radii \(C_4R+1\) and \((C_4+2)R\) at \(x\). Summing over the annulus of (GS14) yields at least \(c_5 R^{r+1}\) incidences with those energies. Condition (GS8) now has the additional fixed factor \(L(1+L_D)\).

Choose \(b\in\mathbb N\) with \(2^{2b}\epsilon>A\) and radii \(R_j=2^{bj}\) starting sufficiently late. Their spectral annuli are disjoint. With any finite initial list of these radii and \(l\ge(C_4+2)\max R_j\), count the incidences for every \(x\in B_l(o)\) inside a clean sparse ball \(B_{2l+L_D+1}(o)\). One incidence at radius \(R_j\) serves at most \(C_6 R_j^{r+1} L(C_7R_j)\) starting sites. Each counted site has only the fixed total list bound over the disjoint annuli. Thus
\[
                 \frac{|B_{2l}(o)|}{|B_l(o)|}
                     \ge c_8\sum_{j\ {\rm selected}} \frac1{L(C_7R_j)} .
\]
By monotonicity the infinite sum diverges under (GS13). Choose the finite list so that this ratio exceeds \(2^{r+3}\). Since \(L(2^a)\le a^2\) for arbitrarily large \(a\), iteration from the first eligible \(l\) to the largest dyadic multiple at most \(2^{a-1}\) contradicts (GS13) on a fixed sufficiently large clean sparse ball. This proves GSE. \(\square\)

## 7. Consequences and boundaries

1. In a common comparison at infinitely many distinct heat times on a bounded-degree union graph the row energy count is automatically bounded by [DT, §2](degree_times.md). Full mixed words give one common \(U\). At each site the heat translates of its row belong to one finite neighbor span. The exponential interpolation matrix at distinct times and distinct energies is nonsingular by Rolle's theorem. Thus a common jump bound in separated Euclidean dimension and even one step without a compact null vector imply (GS2). This holds also for more distinct times than the maximum closed one-step union neighborhood count. No commutation on hidden directions is needed.
2. At a single fixed time [CTS](compact_time_shells.md) supplies the energy count at \(n\le d+1\) for the stated products of round spheres, projective spaces and flat tori. Their coordinate band has differential rank \(d\). Thus a common stencil requires at least \(d+2\) dimensions there. [CTF](compact_time_flat.md) supplies the analogous count for effective flat rank, where the sharper threshold and converse were already proved in [SQ](stencil_quotient.md).
3. In any class admitting the abstract upper envelope \(R^r L(R)\) at the specified half-time with a positive semidefinite full-cutoff step whenever the reciprocal sum converges, the lifted construction in [GK, §5](../dimensions_20261227/growth_max_stencil_kernel.md) gives the matching existence part for the \(r+1\) envelope with convergence and no compact null vector. Use the input bound with \(\widetilde L(t)=L(\max(1,t/4))\) to absorb the doubling of horizontal graph radius after squaring. The construction preserves a uniform bound on row energies whenever present in the half-time input, since the isometry is copied along the added line. A common stencil is a further condition.

An independent test applies without any energy bound. On a graph of uniform growth \(O(R^n)\) with no compact null vector, the span of the defects \(d_x\) on \(B_R(o)\) has rank \(O(R^{n-1})\) by choosing two consecutive layers between \(R+1\) and \(2R+2\) of that cardinality by averaging and using the restriction argument in §5. On a patch where \(\nabla f\ne0\), each \(f-v\) is nonzero almost everywhere. Hence the restricted rows with \(g=v\) have span of dimension at most that of the defects. The restriction of the radius-\(R\) row span has dimension at least \(\binom{R-1+r}{r}\), by applying \(K\) to the length-\((R-1)\) word space on \(h_o\) and using the dense-open property of [CG, §3](../dimensions_20261227/curvature_growth.md). Consequently every such ball at \(n=r\) has at least \(cR\) distinct values of **each** nonconstant observed probe. A finite-image probe therefore forces \(n\ge r+1\). This applies in particular to any common exposed move.

The step from a finite energy count to (GS2) uses only smooth differential operators and locality. The argument does not show that every comparison at \(n=d+1\) on an arbitrary smooth target has that count. A counterexample to the resulting lower bound would have to exhibit the large-row alternative of GS in every sufficiently large ball for each fixed \(D\).
