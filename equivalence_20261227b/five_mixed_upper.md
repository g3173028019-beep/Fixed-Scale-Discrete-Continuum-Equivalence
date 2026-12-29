# Common mixed times by parallel orthogonal changes on products of paths

## 1. Main theorem

Let \(Y\) be a closed connected smooth manifold of dimension \(d\ge1\) with probability volume. Take a complete finite Laplace band through \(\Lambda\) containing nonconstants. Let \(\mathcal T\) be any nonempty finite list of strictly positive times, of rational rank \(r\). Put
\[
                   h=\lceil d/2\rceil,\qquad \gamma=1/h .
\]

**Theorem FMU.** On the full lattice \(a\mathbb Z^n\), for each prescribed \(a>0\), a single common system realizes the complete band and all mixed positive-gap words through the indicated order in the following dimensions.
\[
       \begin{array}{c|c}
            \text{order}&\text{sufficient dimension}\\ \hline
               4& n\ge r h\\
               5& n\ge (r+1)h
       \end{array}                                               \tag{U1}
\]

The common system uses a fixed set of positive stationary masses and one common identification of the band. The steps commute on the entire atomic space. They are reversible, stochastic, positive semidefinite, and have bounded jumps, all loops and nearest-neighbor pairs positive, and a common positive floor on nonzero transition probabilities. Each step gives the entire required cutoff. A gap may be any nonempty composition of the allowed steps. No semigroup identities between coincident total times are required on the hidden space.

For surfaces this is **sharp generically**, by [FM](five_mixed_lower.md): the minima through four and five are respectively \(r,r+1\), simultaneously over finite lists, including within a fixed conformal class. The same bounds are sharp in every dimension \(d\ge2\) when \(r=1\) after replacing (U1) by the stronger one-step constructions [CF](../dimensions_20261227/curvature_four.md) and [FP](five_max_plane.md), followed by integer powering. For dimension four and general \(r>1\) the generic intervals obtained here are \([r,2r]\) through four and \([r+1,2r+2]\) through five. The exact below-rank test for four holds without genericity by [FTS](five_mixed_four.md).

The proof uses no spectral simplicity and no estimates on separations between different heat eigenvalues. It uses infinite orthogonal matrices with columns of finite support, a common profile on paths of different lengths, and one set of commuting finite-propagation motions. The fourth-order case saves one Cartesian factor by retaining a heat motion in band form in every successive basis.

### A positive independent generating list

It suffices to treat \(r\) positive times \(\tau_1,\ldots,\tau_r\) such that every time in \(\mathcal T\) is a sum with nonnegative integer coefficients of these times. Such a list always exists. In coordinates for a rational basis of the original span, the given times are rational vectors \(x_t\in\mathbb Q^r\). The real linear functional \(L\) assigning their time satisfies \(L(x_t)>0\). In the affine hyperplane \(L=1\) take an \((r-1)\)-simplex containing all \(x_t/L(x_t)\) in its relative interior. Perturb its vertices to normalized positive rational directions \(v_j/L(v_j)\), \(v_j\in\mathbb Q^r\), retaining this containment. The \(v_j\) are a basis, and the coefficients of each \(x_t\) are strictly positive rationals by linear algebra. Divide the \(v_j\) by a common denominator to obtain nonnegative integral coefficients, then apply \(L\). For \(r=1\) this is just the common positive time divisor.

Use the commuting microscopic steps at these generators. A step at a listed time is the corresponding product. The band and its complement are invariant, and on the complement each generator has norm strictly below \(e^{-\tau_j\Lambda}\). The product therefore has the strict cutoff bound required at the sum of the times, is positive semidefinite by commutation, and all desired mixed words follow by substitution. The finite list preserves the jump bound and probability floor, and every product retains the nearest-neighbor pairs by using holds.

## 2. A common array of scalar paths

We give an auxiliary construction with \(s\ge1\) **path directions**, for times \(\sigma_1,\ldots,\sigma_s\) selected from the generators. The inputs are an orthonormal list of high-energy coordinates numbered \(i\ge1\) in increasing energy with multiplicities, all with shifted energies \(1+\lambda_i\ge R\) for large \(R\). They can be the whole high space. We use only
\[
                  \lambda_i\ge c_0(R+i^\gamma)
                       \quad\text{for large }R,                 \tag{U2}
\]
with a constant independent of \(R\), by Weyl's counting estimate and \(\gamma\le2/d\). We also allow a nonnegative integer \(q\le C R^{d/2}\) measuring the size of a finite family of prescribed inputs. Take
\[
             l_i=C_1 i+C_2(q+1)
\]
with fixed positive integers \(C_1,C_2\), chosen before \(R\). All directions use this same length for a given input. It will be useful to choose the two constants sufficiently large for the row operations in Sections 4 and 5.

Put \(\tau_*=\min_j\tau_j>0,\ \eta=e^{-\tau_* R/4}\), and \(\vartheta_{a,i}=e^{-\sigma_a\lambda_i}/\eta\). By (U2) we have \(\vartheta_{a,i}\le e^{-c_2(R+i^\gamma)}\) for some \(c_2>0\), since \(\lambda_i\ge R-1\). Choose a small fixed \(\alpha>0\) and \(0<\epsilon_0<1\), and let
\[
       p_0=1,\qquad p_v=\epsilon_0 e^{-\alpha v^\gamma}\ (v\ge1),
                    \qquad b_v=p_v/p_{v-1}.
\]
Here and below \(p_0\) denotes the scalar path profile at zero. It is unrelated to the stationary root mass. For a direction \(a\) and input \(i\) use the form
\[
              \sum_{v=1}^{l_i}(x_v-b_v x_{v-1})^2+d_{a,i}x_{l_i}^2 .
                                                                  \tag{U3}
\]
There is a choice \(0\le d_{a,i}\le1\) giving eigenvalue \(\vartheta=\vartheta_{a,i}\) and a positive eigenvector \(x_v=p_v y_v\), \(y_0=1\), with
\[
                    \sup_{0\le v\le l_i}|y_v-1|
                            \le C e^{-c_3(R+i^\gamma)}.          \tag{U4}
\]
These constants are uniform in \(i,a,R\).

To see this, the equation at zero and then at successive interior sites reads
\[
 p_{v+1}^2(y_v-y_{v+1})
                  =\vartheta\sum_{k=0}^v p_k^2 y_k
                       \quad (0\le v<l_i).
\]
As long as \(0\le y_k\le1\), the cumulative drop is bounded by
\[
              \vartheta\Big(\sum_{k\ge0}p_k^2\Big)
                     \epsilon_0^{-2} l_i e^{2\alpha l_i^\gamma}.
\]
Since \(l_i^\gamma\le C'(R+i^\gamma)\) by \(q\le C R^{d/2}\), one may choose \(\alpha\) small enough that this is \(O(e^{-c_3(R+i^\gamma)})\). This uses \(d\gamma/2\le1\). The estimate gives the assumption inductively. The endpoint determines \(d_{a,i}=\vartheta+y_{l_i-1}/y_{l_i}-1\in[0,1]\) for large \(R\). The norm of (U3) is at most 5 by row sums, and its sign is nonnegative. Denote the normalized eigenvector by \(F_{a,i}p_v y_v\), so
\[
              1\ge F_{a,i}\ge (1+\epsilon_0^2
                                      \sum_{v\ge1} e^{-2\alpha v^\gamma})^{-1/2}.
\]
By choosing \(\epsilon_0\) small after \(\alpha\), the products \(F_i=\prod_{a=1}^sF_{a,i}\) can be required uniformly as close to one as desired. The subsequent choice of large \(R\) may depend on \(\epsilon_0\).

### The product and its moving row coordinates

For each input \(i\) take one cube \(0\le v_a\le l_i\), \(1\le a\le s\). On its counting coordinates put the commuting motions \(\eta\) times (U3), each acting in its corresponding coordinate. Send the \(i\)-th unit input to the tensor product of the normalized eigenvectors on this cube. This is an isometry intertwining the corresponding diagonal heat matrices, and each motion has norm at most \(5\eta\).

We need a simultaneous change of row coordinates. Let \(O:\ell^2(\mathbb N)\to\ell^2(\mathbb N)\) be a real isometry, possibly nonsurjective. Assume we have orthogonal layers \(G_v\), \(v\ge1\), on the output coordinates, each coupling only equal or adjacent indices. Put \(R_0=O,\ R_v=G_v R_{v-1}\). Require that for all \(v\ge l_i\) the \(i\)-th column of \(R_v\) is a signed coordinate vector at \(i\), with the sign fixed, and later layers fix that row. At lattice depth \({\bf v}\) put \(v=\max_a v_a\). Use \(R_v\) on the active inputs \(l_i\ge v\), retaining only the row slots \(u\) with \(l_u\ge v\). The inactive columns are already isolated.

For nonsurjective \(O\), this description has a precise unitary extension. Let \(\mathcal D=(\operatorname{ran} O)^\perp\). Add one copy of \(\mathcal D\) at every \({\bf v}\in\mathbb N_0^s\), with no active inputs on it. On these copies use the same commuting path operators, now on infinite half-lines with no final term in (U3), tensored with \(I_{\mathcal D}\). They are positive semidefinite and bounded by \(5\eta\), by the same quadratic forms. At depth \({\bf v}\) the coordinate map is
\[
                (z,w)\longmapsto (G_v\cdots G_1)(O z+w),
                          \qquad w\in\mathcal D,
\]
with \(z\) supported on the active coordinates. Its range is exactly the active row slots since its orthogonal complement before restriction consists precisely of the isolated inactive columns. Thus it is unitary onto those slots. In particular the conjugated motions \(S_a\) still commute. Denote the transformed input isometry by \(Q\).

The motions \(S_a\) are local in \((u,{\bf v})\). For the diagonal at depth \(v_a\), the coefficient in (U3) is scalar on the continuing paths, except when \(v_a=l_i\), in which case \(v=l_i\) and that endpoint column has already been isolated. Between depths \({\bf v}\) and \({\bf v}+e_a\) the coupling is a scalar on the continuing coordinates. The maximum depth either stays fixed or increases by one. In the first case both frames coincide and the block is scalar. In the second the frame change is just one \(G_{v+1}\) on the surviving slots, with any lost coordinate already isolated at depth \(v\). This gives row displacement at most one and depth displacement one. It is important here that all paths use the same coefficients \(b_v\) until their separate termination points.

## 3. Placement and exponential localization

Suppose
\[
 \begin{split}
     &O_{u i}=0\quad\text{for }u>C_3(i+q+1),\\
     &O\,\operatorname{diag}(F_i)z
                 \text{ is supported in the first }C_3(q+1)
                 \text{ rows for each prescribed }z .
 \end{split}                                                       \tag{U5}
\]
All \(C_j\) in the proof are constants independent of the final cutoff. The finite family may depend on \(R\). After the coordinate change, the pointwise estimate
\[
    |(Qz)_{u,{\bf v}}|
          \le C\|z\|\exp\big[-c_4\big((u-C_4(q+1))_+^\gamma+
                                                v^\gamma\big)\big]
                                                                  \tag{U6}
\]
holds at all active slots, with \(v=\max_a v_a\).

Indeed divide the depth slice by \(\prod_a p_{v_a}\). Its leading vector equals \(R_v\operatorname{diag}(F_i)z\) restricted to active rows, since inactive columns contribute only on inactive rows. This vector has norm at most \(\|z\|\) and support through \(C_3(q+1)+v\) by (U5). Its remainder comes from multiplying by \(\prod_a y_{v_a}-1\) on the active input columns. By (U4) this multiplier is \(O(e^{-c_3(R+i^\gamma)})\). Each column at that layer is supported in \(u\le C_3(i+q+1)+v\), and each row has norm at most one. Thus for \(u>C_3(q+1)+v\) one can restrict to inputs \(i\ge (u-v)/C_3-q-1\), obtaining the corresponding exponential in that positive part. Finally \(\prod_a p_{v_a}\le e^{-\alpha v^\gamma}\), and \(x^\gamma+y^\gamma\ge(x+y)^\gamma\) for \(x,y\ge0\). Reducing the exponent constant gives (U6).

Use cells \(\mathbb Z^n\), \(n\ge (s+1)h\), with the mean motion of [FE Section 2](five_max.md) chosen to have complementary norm below \(\min_j e^{-\tau_j\Lambda}\). Apply the nested nearest-neighbor traversal \(\gamma_h\) of FE Section 6 separately to each of the \(s+1\) nonnegative integers
\[
         \lfloor(u-1)/L_R\rfloor,\qquad
                         \lfloor v_a/L_R\rfloor\quad(1\le a\le s).
\]
Here \(L_R=\lceil C_5(q+1)\rceil\) for a sufficiently large fixed \(C_5\). Translate by one positive unit in the first coordinate to avoid the root. The remaining coordinates are zero. Original row jumps of any fixed bound below \(L_R\) and single depth jumps become cell jumps of sup length at most one. Each cell holds at most \(L_R^{s+1}\) slots, polynomial in \(R\), and can be padded by zero. The mass bound (FE5) and traversal radius imply
\[
                 \pi_x^{-1/2}\le C\exp\left[C'
                             \left((u/L_R)^\gamma+(v/L_R)^\gamma\right)\right].
\]
Consequently (U6) gives
\[
        \sup_x\|(Qz)_x\|/\sqrt{\pi_x}\le C L_R^{(s+1)/2}\|z\|     \tag{U7}
\]
by choosing \(C_5\) sufficiently large. The potentially large prefix \(C_4(q+1)\) costs only a fixed constant here. The choice of \(C_5\) occurs after the profile parameters and before fixing \(R\). A family of rapid tails in \(R\) remains such after this polynomial loss.

## 4. The five-insertion construction

Use \(s=r\) and \(\sigma_a=\tau_a\) in Section 2. Retain the low and primary cutoffs and angles, the matrices \(A^p,B^p,U_0,V_0\) and the vectors \(z_{pi}\) in [FE Sections 2–3](five_max.md), with dyadic energy blocks. In choosing FE's \(\epsilon\), use the minimum of all generator heat densities and the absolute heat estimate at \(\tau_*\). The spatial mean motion is chosen with \(9t<\min_j e^{-\tau_j\Lambda}\) for its small parameter \(t\). All generators share the same eigenbasis and triple products. Thus the entire low construction, including (FE4) and the specified \(z_{pi}\), is independent of the generator. The parameter \(q=m|I|=O(R^{d/2})\) is the number bound for the prescribed family \(\mathcal Z=\{z_{pi}\}\). By (FE8) their full high norms decrease faster than every inverse power of \(R\), uniformly in this family.

We need a diagonal tuple of bounded conditional moments with compression by \(Q\) equal to \(B^p\) on the high space. The key simplification here is a finite alphabet for the **whole** high space. We need no finite frequency grouping of its measured tuple. Write \(\mathcal C=\operatorname{conv} f(Y)\), where \(f\) is the observed tuple, and retain the constants \(\delta,\kappa\) of FE with \(\pm\kappa e_p\in\mathcal C\).

### 4.1. A positive matrix decomposition

For each \(p\), the operator \(B^p\) from (FE6) can be made arbitrarily close in norm to the high compression \(A^p\). Indeed their single-block differences vanish, and the neighboring blocks have norm bounded by
\[
                       M_p(\pi/(2W))^2/(2\sin^2\theta_0).
\]
The norm of the two off-diagonal block strips together is at most twice that bound. The remaining difference has Hilbert–Schmidt norm tending to zero with \(R\), by the separated-energy decay (FE2), the uniformly bounded factors in (FE6), and polynomial counting. Choose \(W\) large, independently of \(R\).

Take FE's finite alphabet \(g_\alpha\in(1+\delta/4)\mathcal C\) with convex hull containing \(\mathcal C\). Express \(f(y)\) measurably as a convex combination of these points. For example, enumerate the finitely many affinely independent subsets and use the first simplex containing each \(f(y)\), taking its unique barycentric coefficients on that subset. The high compressions \(G_\alpha\) of multiplication by these coefficient functions are nonnegative operators with sum \(I\) and
\[
                           \sum_\alpha (g_\alpha)_p G_\alpha=A^p .
\]

We fix an alphabet of \(B\) tuples, consisting of \(g_\alpha/(1-\delta/2)\) and the \(2m\) signed coordinate values \(\pm\kappa e_p\). They lie in \((1+2\delta)\mathcal C\). Choose the path-length constants \(C_1,C_2\) in Section 2 sufficiently large in terms of \(B\), as specified below. Now choose its profile parameter \(\alpha\) sufficiently small for (U4), and then \(\epsilon_0\) sufficiently small that \(F=\operatorname{diag}(F_i)\) has inverse norm as close to one as needed uniformly in \(R\). Together with the earlier choice of \(W\), this ensures
\[
                  \|E_p\|=\|F^{-1}B^p F^{-1}-A^p\|
                              \le \delta\kappa/(2m)
\]
for sufficiently large \(R\). The following effects are positive semidefinite and sum to \(I\):
\[
       (1-\delta/2)G_\alpha,\qquad
              \frac{\delta}{4m}I\ \pm\frac{E_p}{2\kappa}
                       \quad(1\le p\le m).
\]
The sum against the \(p\)-th alphabet entries is exactly \(F^{-1}B^p F^{-1}\). Here all quantities can first be evaluated for every sufficiently large tentative cutoff. The choices preceding the final cutoff are independent of it.

### 4.2. The terminal isometry and adjacent eliminations

For each of these \(B\) effects \(H_b\), take the closed span of the range of its square root. Choose an orthonormal coordinate system adapted to the successive spans of the following list, skipping dependencies:
\[
           H_b^{1/2}Fz\quad (z\in\mathcal Z),\qquad
                  H_b^{1/2}e_1,\ H_b^{1/2}e_2,\ldots .
\]
The second part alone has dense span there. If the coordinate system is finite, pad it by zero rows. Write \(O_b\) for \(H_b^{1/2}\) in these output coordinates. Interleave the rows of the \(B\) matrices \(O_b\), taking row one of each, then row two of each, and so on. This gives an isometry \(O\) with \(O e_i\) supported in the first \(B(q+i)\) positions and \(O F z\) in the first \(Bq\) positions for all prescribed \(z\). The tuple on each interleaved row is the corresponding alphabet value. The terminal compression is exactly \(B^p\), since at depth zero the input map is \(O F\). Use value zero on all nonterminal rows. This proves the required compression once the adjacent layers have been supplied.

Carry out ordinary QR elimination of the successive columns of \(O\) by adjacent row rotations, from the bottom nonzero index up to the diagonal. Every column involves only finitely many rotations, since earlier columns never use indices larger than its initial support bound. After eliminating column \(i\) it is a signed coordinate vector at \(i\), by orthonormality of the columns. Schedule the recorded rotation of rows \(u-1,u\) in column \(i\) at time
\[
                       v=Bq+(B+2)i-u+1 .
\]
These times are positive for \(u\le B(q+i)\). Within each column the order is preserved. Across columns a tie or reversal requires \(u'-u\ge(B+2)(i'-i)\) for \(i'>i\), so only disjoint rotations are interchanged. Each time uses finitely many rotations since \(v\ge2i+1\). Hence each layer is a product of disjoint adjacent rotations and the schedule has the claimed action, as can also be seen on each finite initial column list. All steps in columns through \(i\) have occurred by \(v=Bq+(B+1)i\), and no later column can touch row \(i\). At that point column \(i\) is isolated. More explicitly, in any finite schedule after the last rotation of column \(i\), the result on that column is the same as after the entire schedule: later-column rotations leave its completed coordinate fixed, and the reordered and serial products agree. This proves isolation also in the infinite schedule. Take \(C_1,C_2\ge B+3\) in (U3). The lengths \(l_i\) are then sufficiently long. The possible nonsurjectivity of \(O\) is handled by Section 2.

### 4.3. Common probabilities and fifth moments

We have (FE10) simultaneously with a common \(Q\) and tuple, \(S_a Q=Q K_{\tau_a}|_H\), \(\|S_a\|\le5\eta\), and (FE14) by (U7). All nonroot slot counts are polynomial in \(R\), and the primary set below \(2^W R\) has the same property. Apply [FE Sections 7–8](five_max.md) with exactly the same conditional laws for all times. At the root the primary channel matrix for generator \(a\) is \(\operatorname{diag}(e^{-\tau_a\lambda_i}:i\in I_*)\). On secondary slots use \(S_a\), on means use the single motion of FE, and on each low mode use that motion multiplied by its heat eigenvalue for this generator. Set all remaining channel actions to zero. The high inputs are embedded by \((U_0,QV_0)\) as there.

This gives commuting self-adjoint positive semidefinite steps, since the channel splitting is common and their secondary motions commute. The stochastic entry estimates of FE are uniform over the finitely many generators. The common positive heat minimum dominates the low perturbation and the primary and secondary terms of size polynomial in \(R\) times \(e^{-\tau_* R/4}\). The complement of the observed cutoff is strictly below threshold for every generator. The low third moments and the root and nonroot cross identities are independent of time, as is the matrix decomposition establishing the measured high-high compression. Thus one common isometry \(U\) satisfies
\[
   P_{\tau_a} U=U K_{\tau_a},\qquad
   (Uu)(Uv)-U(uv)\in\bigcap_a\ker P_{\tau_a}\quad(u,v\in V),
                       \qquad U^* M_{Uf} U=M_f\quad(f\in V).
\]
Every nonempty mixed inward gap annihilates the pair defect. Pairing the propagated products across the middle insertion therefore gives all the asserted fifth words. Positive nearest-neighbor transitions and the full lattice follow by the same equal-size finite conditional lists and first-coordinate placement as in FE. This proves the five-insertion assertion of (U1).

## 5. One ordinary banded direction in place of one path

For four insertions assume \(r\ge2\). With one generator [CF](../dimensions_20261227/curvature_four.md) suffices. Use \(s=r-1\) path directions at \(\tau_2,\ldots,\tau_r\). The first heat will be carried by the row coordinate, with no increase of the number of independent spatial coordinates. Denote by \(D_1=\operatorname{diag}(e^{-\tau_1\lambda_i})\) the first heat in the input eigenbasis. Only the fixed list of residuals
\[
                   z_{pq}=\Pi_H(f_p f_q),\qquad 1\le p\le q\le m
\]
needs localization. No compression on high inputs is needed. To avoid overloading the pair index \(q\), write \(q_0=m(m+1)/2\) for the family size, used in place of \(q\) in the path construction.

### 5.1. A basis with two finite-support properties

Work first on the entire spectral list, before removing the modes below shifted energy \(R\). In the vector-space quotient of \(L^2(Y)\) by the subspace of finite spectral support, let the polynomial variable \(X\) act by \(K_{\tau_1}\). This is an algebraic quotient, without any norm assertion. Every nonzero real polynomial in \(K_{\tau_1}\) is injective on the quotient. If its value on a vector has finite spectral support, the original vector can only have additional support among finitely many real roots, each giving at most one energy. Thus the submodule generated by the \(q_0\) products \(f_p f_q\) is torsion-free over the principal ideal domain \(\mathbb R[X]\). Being finitely generated, it is free of rank \(a\le q_0\).

Choose lifts \(w_1,\ldots,w_a\) of a module basis. Each is a finite sum of heat polynomials times the smooth products, hence smooth if chosen via those sums. Every original product is a polynomial combination of the \(w_b\)'s up to a vector of finite spectral support. For all sufficiently large \(R\) the remainders are below cutoff, so \(z_{pq}\) are exactly the corresponding polynomial combinations of \(\Pi_H w_b\), with fixed degrees independent of \(R\). No nonzero polynomial combination of these projected lifts can have finite spectral support. If \(a=0\) the high residuals all vanish for sufficiently large \(R\), so the finite low construction alone suffices.

For \(a>0\), fix the lengths \(l_i=C_1 i+C_2(q_0+1)\) with \(C_1,C_2\ge q_0+3\), and use the diagonal \(F\) of the normalized terminal coefficients from Section 2. It is invertible and commutes with \(D_1\). In the high space form the following list, ordered by blocks \(i=1,2,\ldots\):
\[
   D_1^{i-1}F\Pi_H w_1,\ldots,D_1^{i-1}F\Pi_H w_a,\quad e_i .
                                                                  \tag{U8}
\]
Here \(e_i\) is the high eigenbasis vector at the \(i\)-th high index. This list is linearly independent. Any finite dependence would make a polynomial combination of the projected lifts finitely supported after applying \(F^{-1}\), contrary to the module independence unless all polynomial coefficients vanish. It has dense span because it includes every \(e_i\). Its Gram–Schmidt vectors therefore form an orthonormal basis. Let \(O\) give the coordinates in this basis. It is unitary, with \(O e_i\) supported in the first \((a+1)i\) rows and every \(O Fz_{pq}\) supported in a fixed initial segment by the polynomial representations. Thus (U5) holds, increasing the constant there if necessary independently of \(R\).

### 5.2. Moving the eigenbasis to the front

Call the \(a\) polynomial vectors in each block of (U8) ordinary items, and \(e_i\) its marked item. At each integer layer simultaneously exchange each adjacent pair consisting of an ordinary item followed by a marked one. The pairs are disjoint. Within either class the relative order stays fixed. At layer \(v\) the position of \(e_i\) is exactly
\[
                      \max(i,(a+1)i-v).
\]
Indeed its initial position is \((a+1)i\). Until it reaches position \(i\), the preceding position is unmarked by the same formula for \(i-1\). Once it arrives it belongs to a permanent initial segment of marked items. This proves the formula by induction in \(v\).

Compute the orthonormal coordinates after each layer by Gram–Schmidt in the new order. Exchanging two adjacent independent items changes only their two orthonormal coordinates, by a real orthogonal two-by-two matrix. All later orthogonalizations see the same preceding span. Consequently even a layer with infinitely many disjoint exchanges gives a bounded orthogonal operator \(G_v\) of row displacement at most one, since each finite prefix is affected by only finitely many of them. This realizes the layers of Section 2. After \(v\ge ai\) the first \(i\) items are the first \(i\) eigenbasis vectors, already orthonormal, so \(R_v e_i=e_i\) and this slot is fixed permanently. In particular isolation holds before the prescribed path length.

In every such ordered list, the span of the first \(j\) items is carried by \(D_1\) into the first \(j+a+1\) span. Each marked item is an eigenvector. Each ordinary item maps to the item exactly \(a\) places later in the ordinary subsequence. In the part of the list after the initial block of marked items the marked positions have successive spacing \(a+1\), so these two ordinary items are at most \(a+1\) positions apart. The statement about spans follows, hence \(R_v D_1 R_v^*\) has bandwidth at most \(a+1\) by symmetry.

Before the coordinate changes on the product of paths, introduce a further motion that on the entire \(i\)-th cube is the scalar \(e^{-\tau_1\lambda_i}\). This commutes with all the path directions and intertwines \(D_1\) on the inputs. After the coordinate changes, it is the compression of \(R_v D_1 R_v^*\) to the active rows at each fixed depth tuple. Since the removed rows are the corresponding isolated eigenvectors this representation is exact. Its bandwidth is bounded by \(a+1\), independently of the scale or the layer. Its norm is at most \(e^{-\tau_1(R-1)}\). Thus all \(r\) heat motions now have uniformly bounded propagation in only \(r\) indices, the row and the \(r-1\) path depths.

### 5.3. Completion of the four-insertion family

Apply Section 3 to all \(s+1=r\) indices, increasing \(C_5\) beyond \(a+1\) as well. The norms of \(z_{pq}\) decrease faster than every inverse power of \(R\) by smoothness. The high isometry and all high motions have the bounds of (U7) and Section 2, with that same isometry also intertwining \(D_1\).

Use the common low-mode cubature, auxiliary signs and conditional tilt of [FTS Sections 2–4](five_mixed_four.md), but now with the active coefficients in the tilt equal to
\[
                         d_{pq,x}=(Qz_{pq})_x/\sqrt{\pi_x}.
\]
The number of slots per cell is uniformly bounded in \(R\) here since \(q_0\) is fixed. Hence the tilt lies in \([1/2,3/2]\) for large \(R\) by (U7). On the high coefficient channels use the commuting high motions just constructed instead of the diagonal entries in FTS. Their contribution to the entry quotient is at most \(5\eta\) times the number of slots divided by the positive lower bound of the symmetric mean matrix on allowed edges, for large \(R\). The heat minimum therefore gives positivity and the uniform floor at one chosen finite cutoff. The same argument as in Section 4.3 proves exact cutoff, intertwining and pair defects killed by every generator. No high-input multiplication is needed at order four. Passing to the originally prescribed steps by Section 1 completes FMU. \(\square\)

### Scope

The infinite products used here are direct sums of finite cubes and, where necessary, a complement with scalar half-line factors. Their dimension as a Hilbert space is countably infinite. The placement dimension in (U1) counts integer lattice coordinates only. The Markov motions outside the common measured image were selected to commute but need not be a single time-scaled semigroup. In particular the argument introduces no continuum limit, additional observation times on a given model, or assignment of continuum points to discrete sites.

## 6. Refinement and checks

[Theorem FMA](five_mixed_active.md) uses only the counting exponent of the measured pair directions, with a rescaled scalar path when the full low band is larger. It gives point-separating four-dimensional examples with sharp minima \(r,r+1\) and impossibility at six.

The [finite checks](five_mixed_checks.py) test 38 stable-swap layers with three different values of the number of seeds. The worst off-band residual was \(9.1\cdot10^{-13}\). Two finite 2,744-slot arrays at profile exponents 1 and \(1/2\) use unequal path lengths, two independent generator times, a rectangular terminal isometry, a common extra complement truncated at the last depth, and simultaneous conjugation in the maximum-depth layers. The largest residual in the tested isometry, commutation, intertwining and terminal compression equations was below \(1.2\cdot10^{-15}\). The geometric estimates and the infinite-complement argument use the proof above, independently of these finite synthetic matrices.
