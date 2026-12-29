# One fixed source with a rank-plus-two law for all lists of rank at least three

Throughout this chapter a comparison is the separated Euclidean model of [NR](../equivalence_20261227b/next_ranks.md), with one complete band and five positive-gap mixed observations. The time list is finite, and every gap can be any nonempty composition. Its rational rank is \(r\). Bounds on a comparison only use bounded representatives, one common identification, reversibility with positive stationary masses, complete cutoffs and bounded jumps. The constructed models have the additional properties in Section 3.

**Theorem U.** In each smooth dimension \(d=6,7\) there is one closed connected smooth Riemannian manifold and one fixed complete band of dimension eight with the following properties.

* The count of distinct reached pair energies through \(E\) is \(\asymp E^{(d-1)/2}\), with simple spectrum on the reached space.
* For **every** finite positive list of rational rank \(r\ge3\), the least positive Euclidean placement dimension is \(r+2\). Every comparison has
\[
        \limsup_{D\to\infty}\frac{|B_D(o)|}{D^{r+1}}=\infty
                                \qquad\text{at every site }o.         \tag{U1}
\]
* If the sums of some sublist cover \([T,2T]\) with mesh \(O(T^{-1-\gamma})\) for some \(\gamma>0\) at every sufficiently large \(T\), the stronger bound
\[
                   |B_D(o)|\gtrsim D^{r+1}\log D                     \tag{U2}
\]
holds at every sufficiently large radius. This covers almost every positive independent tuple of length \(r\ge3\), by [VT §2](../equivalence_20261227b/mixed_volume_transfer.md). On this source the stable input rank used for (U2) has exact order \(D\log D\) under this mesh hypothesis.
* For a commensurable list the minimum is two. For any rank-two list it is between three and four, with \(\limsup |B_D(o)|/D^3>0\). No rank-two equality is claimed here.

One choice of source works before any choice of times, including all the lists with exceptional arithmetic in (U1). There is no claim of a single model implementing the union of those lists. The band does not embed the manifold. Its functions ignore a circle fibre. In dimension six its count of active directions already exceeds the quadratic upper count for any example obtained by keeping only a four-dimensional factor. The carrier is six- or seven-dimensional throughout.

The proof combines a uniform supply of separated energies, [Lemma US](upper_spacing.md), with a direct way of using the large high-frequency output of a third factor. The quantitative lower bound in (U2) has the full logarithm. In particular there is no loss in the conditioning from analytic transfer between metrics. The upper bound uses three moving orthogonal bases and \(r-1\) shared paths.

## 1. A weighted circle with one isolated low odd mode

For a real smooth even \(\pi\)-periodic function \(l\) on the \(2\pi\)-circle, use probability weight proportional to \(e^{2l}\) and the operator
\[
              L_l=-\partial_x^2-2l'\partial_x .
\]
There is a choice of \(l\) with a simple first positive eigenfunction \(f\), even in \(x\) and odd under \(x\mapsto x+\pi\). Its energy \(\mu_1\) and the next full-circle energy \(\lambda_2\) satisfy \(12\mu_1<\lambda_2\). The normalized Neumann eigenbasis on \([0,\pi]\), continued by evenness to the circle, has energies \(\mu_n=n^2+O(1)\) and eigenfunctions \(\phi_n\) with
\[
   c_{2j}=\langle f^2,\phi_{2j}\rangle,\qquad
        |c_{2j}|\ge\exp[-C\log^2(2+j)] \quad\text{for all large }j. \tag{U3}
\]
We choose the signs by positive values at zero. The modes \(\phi_{2j}\) are invariant under the half translation.

For the low gap start with \(l=A\cos(2x)\) for large \(A\). On each of the two arcs of length \(\pi\) about \(0,\pi\), the weight decreases on either side of the center. Cauchy–Schwarz and monotonicity give, with \(w=e^{2l}\),
\[
  \int_0^{\pi/2}|u(x)-u(0)|^2 w(x)\,dx
        \le \int_0^{\pi/2} x\int_0^x |u'(t)|^2 w(t)\,dt\,dx
        \le \frac{\pi^2}{8}\int_0^{\pi/2}|u'|^2 w\,dx .
\]
Use the same estimate on the three remaining half-arcs. The subspace vanishing at \(0,\pi\) has codimension two in the form domain, so \(\lambda_2\ge 8/\pi^2\). A smooth sign approximation to \(\operatorname{sgn}(\cos x)\) that changes only on small fixed neighborhoods of \(\pi/2,3\pi/2\) has exponentially small Rayleigh quotient. Choose it even and odd under the half translation. This proves the first positive line is simple with these symmetries, and permits any fixed gap ratio. The strict conditions persist in a small smooth neighborhood within the symmetries. Even-circle eigenfunctions are Neumann eigenfunctions on \([0,\pi]\). The half translation acts there as reflection about \(\pi/2\). The parity of the \(n\)-th mode is \((-1)^n\), by simplicity along the line from \(l=0\) to the desired \(l\).

We justify use of [JW (J8)](../equivalence_20261227b/five_joint_windows.md) away from its nearly flat neighborhood. In a small fixed \(C^{12}\) neighborhood of this particular \(l\) the same derivative estimate holds for all sufficiently large even \(n\),
\[
                 \partial_{\cos(nx)}\langle f^2,\phi_n\rangle
                                                       \ge c/n^2 .
\]
Indeed conjugation by \(\sqrt w\) yields the Neumann potential \(l''+(l')^2\), since \(l'\) vanishes at the endpoints. The bounded potential gives \(\mu_n=n^2+O(1)\) and gaps \(\gtrsim n\) at large \(n\). The individual finite gaps in the Neumann sector persist uniformly after shrinking the neighborhood. The Volterra estimate of (J3) and the integrations by parts in (J4)–(J7), with just the one fixed low eigenfunction and one varying cosine, therefore have uniform constants. In probability normalization on \([0,\pi]\) the resulting formula is
\[
  \partial_{\cos(nx)}\langle f^2,\phi_n\rangle
    =\frac{8}{\mu_n-2\mu_1}\langle \cos(nx)(f')^2,\phi_n\rangle
                                                        +O(n^{-3}).
\]
The last scalar tends uniformly to \(\tfrac12\sqrt{2/\pi}\int_0^\pi\sqrt{w_{\rm prob}}(f')^2\,dx\), bounded below by a positive number in the chosen neighborhood. Only the fixed low gap and uniform boundedness of the coefficients and their derivatives are used. The size of the constant may depend on the chosen \(A\).

Perturb \(l\) by a series of cosines at the even frequencies \(2j\) with independent coefficients uniform in \([-\epsilon e^{-\log^2(2+j)},\epsilon e^{-\log^2(2+j)}]\). The series and all derivatives converge uniformly, and small \(\epsilon>0\) keeps it in the chosen neighborhood. Condition on all coefficients except the one at \(2j\). The derivative lower bound gives probability at most \(C_\epsilon j^2e^{-\log^2(2+j)}\) that \(|c_{2j}|<e^{-2\log^2(2+j)}\). This is summable. Fix a realization satisfying (U3) by Borel–Cantelli. No randomness remains in the comparisons.

## 2. The metric and complete band

Put \(h=d-1\in\{5,6\}\). On the torus with horizontal variables \(x_1,\ldots,x_h\) and vertical variable \(\theta\), use the metric
\[
           \sum_{i=1}^h a_i^{-1}dx_i^2+
                      \epsilon_0^2 e^{4\sum_{i=1}^h l(x_i)}d\theta^2,
                  \qquad a_i\in[1,2].                            \tag{U4}
\]
Group the horizontal variables into \(B_1=\{1,2\}, B_2=\{3,4\}\), and \(B_3=\{5,\ldots,h\}\). In each two-variable group divide by simultaneous half translation of its two variables. These commuting isometries generate a free finite action. On the quotient, horizontal functions have product probability measure, interpreted on the cover for invariant functions, and the Laplacian there is \(\sum_i a_i L_l^{(i)}\). Every mode with nonzero vertical frequency has energy at least \(\epsilon_0^{-2}e^{-4h\sup l}\) by the vertical energy form.

Choose the cutoff \(12\mu_1<\Lambda<\lambda_2\), then take \(\epsilon_0>0\) so small that the vertical lower bound exceeds \(\Lambda\). Since \(2h\le12\), the complete band is
\[
     V=\bigotimes_{b=1}^3\operatorname{span}\{1,F_b\},\qquad
                      F_b=\prod_{i\in B_b}f(x_i).                 \tag{U5}
\]
To see this, a horizontal eigenfunction involving a single-coordinate mode beyond \(1,f\) has energy at least \(\lambda_2\). Among the remaining products, invariance requires using both or neither first modes of each paired group. The eight stated products are orthonormal.

Choose \(a_i\) so all sums of the individual Neumann energies on distinct multi-indices are distinct, off countably many proper hyperplanes. Impose also Lemma US on the first four weights, with \(\mu^{(i)}_j=\mu_{2j}\). These two full-measure conditions can be imposed at once. For every block write \(\mathcal K_b\) for the closed span of the spectral projections of \(F_b^2\) on that block and \(\mathcal H_b=\mathcal K_b\oplus\mathbb R F_b\). The pair space is exactly \(\bigotimes_b\mathcal H_b\). Indeed each product of block pairs is itself an observed pair. Positive heat powers of a single time extract each occupied energy projection by polynomial approximation on its compact multiplier spectrum, allowing only polynomials vanishing at zero. Distinct sums on the occupied Neumann modes give each of the corresponding product lines. Degeneracies outside that sector cause no ambiguity. Conversely every measured pair lies in the displayed tensor space.

The block counts through \(E\) are \(\asymp E^{|B_b|/2}\) by (U3) and \(\mu_j=j^2+O(1)\). The same reasoning on tensor products gives \(\asymp E^{h/2}\) distinct reached energies. On the block pair space the compressed multiplier is
\[
          T_b=|F_b^2\rangle\langle F_b|+|F_b\rangle\langle F_b^2|.
                                                                    \tag{U6}
\]
Half translation of the first variable of the block changes the sign of \(F_b\) and fixes \(\mathcal K_b\). This proves (U6), including the scalar factors from normalized functions. The nonconstant product multipliers on the full pair space have \(T_b\) or identity on each tensor factor. Some have infinite rank.

## 3. Upper construction

Here is the general version used in this example.

**Lemma UT.** Suppose the measured pair space of a smooth source is a tensor product of \(p\) block spaces with the ambient generator acting as a separated sum of nonnegative block generators. Each block has at most linear spectral count and an eigenbasis. Assume the full observed band and its unit are the tensor product of finite block bands and their units, and the compressed multiplier of every product letter on the measured space is the tensor product of the block compressions. Suppose each nonconstant block eigenletter's compression has finite rank with a range spanned by smooth vectors, meaning vectors in the domains of all powers of the block generator. For \(r\ge2\) the five-observation upper bound is \(p+r-1\). We use a finite-dimensional low space containing the ambient spectral cutoff \(1+\lambda<R\) and the measured rectangle with each \(1+\lambda_b<R\), for arbitrarily large \(R\). The spectral count of this low space and suprema of its normalized eigenbasis are polynomial in \(R\) on a closed smooth source.

For clarity this is the tensor extension of [NM §§5–6](../equivalence_20261227b/next_metric.md) and [NR §4](../equivalence_20261227b/next_ranks.md). The details that allow the ambient metric (U4) to have additional inactive modes are as follows. Use as low space the orthogonal sum of the measured rectangle and the part of the ambient cutoff perpendicular to the measured space. Every omitted ambient energy is at least \(R-1\), and every retained energy is \(O_p(R)\). Thus the low approximation to the heat kernel and its uniform positive margin still apply. On the rectangle use the tensor eigenbasis, and on the remaining low space an orthonormal eigenbasis. A high measured tensor index \(I=(i_1,\ldots,i_p)\), using nondecreasing block energies indexed from one, satisfies
\[
             \lambda_I\ge c\left(R+\sum_b i_b\right)
\]
for all sufficiently large \(R\), by the linear counts. Finite factors are allowed.

Choose \(r\) positive generator times whose nonnegative integral sums include the list as in [FMU §1](../equivalence_20261227b/five_mixed_upper.md). In each block use the moving orthogonal coordinates for the first heat, keeping the block low prefix unchanged. As in NM, take the finitely many smooth range vectors of the multipliers modulo finite spectral support, viewed as generators under first-heat polynomials. This module is torsion free since a nonzero polynomial kills only finitely many distinct heat multipliers, and hence it is finite free over the real one-variable polynomial ring. Choose lifts of a free basis. Above a sufficiently large cutoff, projection of each range vector is a fixed polynomial combination of the projected lifts. Interleave successively the translates of these lifts by each degree and one next high eigenvector. Orthogonalize, and at each next layer swap all adjacent ordinary items immediately before eigenvector items. Independence follows from freedom modulo finite support. The bandwidth of first heat stays bounded since each lift translate maps only one block later in the ordinary subsequence and there is at most one unisolated eigenvector item between ordinary blocks. Successive row changes have displacement at most one. By layer \(C i_b\) each eigenvector item \(i_b\) is isolated permanently. With zero module use the eigenbasis throughout. At layer zero the range vectors are supported through the low prefix plus a fixed number of rows. These are the moving bases of NM.

Use a tensor cube of \(r-1\) paths of length \(l_I=C_0(\lceil R\rceil+\sum_b i_b)\) on each high index, with \(C_0\) sufficiently large for isolation by \(l_I-1\). For each path take the last-edge correction of NM with common positive-depth profile \(\epsilon_1 e^{-\zeta v}\), profile value one at zero, and squared sum \(S\). The half-line calculation (NM8) applies since \(l_I\le C(1+\lambda_I)\). Choose \(\zeta>0\) sufficiently small, then \(\epsilon_1>0\) small for the desired positivity margin. The terminal coefficient on the cube is exactly \(S^{-(r-1)/2}\), independent of \(I\). At maximum depth \(v\) use the tensor of the \(p\) orthogonal changes of rows at layer \(v\). The first heat is banded in each of the \(p\) coordinates. The other motions have common coefficients except on final edges and the last two diagonals where the associated tensor input is already isolated. Removing ended indices and conjugating therefore preserve bounded jumps and commutation, as in NR.

For a measured low input \(u\) and observed product letter \(b\), the high cross vector \(z=\Pi_H M_b u\) has norm \(O_A(R^{-A})\) for every \(A>0\), uniformly in \(u\). Here and below high projection is to the measured high tensors. In each contributing term a factor beyond its own low cutoff has to come from a nonconstant multiplier and hence its fixed smooth range. All identity factors retain their low indices. Give inactive low inputs zero cross vectors. At depth zero each prescribed vector is supported in the product of the initial prefixes just described after the orthogonal change. For the leading part of the path profile its support at depth \(v\) therefore obeys \(u_j\le C R+v\) in each output row, with norm at most \(C e^{-\zeta v}\|z\|\). The error part has slot bound
\[
                  C e^{-c(R+\sum_j u_j+v)}\|z\|.
\]
Indeed away from the final edges (NM8) bounds each profile error by \(C e^{-c(R+\sum i_b)}\). At a final edge the profile itself has this bound. Any contributing column satisfies \(u_j\le C i_j+v\) and \(v\le C_0(\lceil R\rceil+\sum i_j)\). The row norm is at most one. The proof of the displayed bound uses no bound on the number of columns.

Tile the \(p+r-1\) integral coordinates in cubes of side \(\lceil C_1 R\rceil\) and translate one axis to avoid the root. The slot multiplicity is polynomial in \(R\), and taking \(C_1\) large yields (FE14) of [FE](../equivalence_20261227b/five_max.md) by the exponential estimates just proved. On the terminal slots put \(S^{r-1}\) times the transformed high compression of each measured letter, zero on the remaining slots. Each nonidentity factor acts only within the first prefix tile and each identity fixes its row. Removing the low rectangle retains the cell property. The terminal coefficient cancels the common factor exactly. The tuple has the positive representation of [RD §6](../equivalence_20261227b/focus_rank_dilation.md) by compressing barycentric multiplication effects first to the high space, then after the row change to each cell, increasing the alphabet by \(S^{r-1}\) within the fixed margin.

The low third moments and high covariance prescription of FE §§7–8 now apply with no primary slots, as in NM §6. The measured low pair terms are in the rectangle and their high terms are the prescribed ones, so the pair defect is killed by all the generators. The high norm is exponentially small in \(R\), absorbing all fixed polynomial losses in the conditional laws, while the common low heat approximation has its uniform positive margin. This gives one full lattice at any prescribed positive spacing with commuting reversible positive semidefinite transitions, all loops and nearest neighbors, a common positive floor on nonzero probabilities and finite-image labels. The entire cutoff is retained at each time, and composing the generators and testing the middle multiplication gives all the required words. This proves UT.

Apply UT with \(p=3\), using (U6). At \(r=1\) the universal [plane construction](../equivalence_20261227b/five_max_plane.md) and integer powers give two instead.

## 4. Stable interpolation on the first two groups

Let \(L_{12}\) denote the sum on the first two groups, \(K_s=e^{-sL_{12}}\), and \(z=F_1^2F_2^2\). By (U3) and US there are constants \(a,b,c,c'>0\) such that every sufficiently large \(E=4^j\) and \(R\le c E^2\) supply \(R\) orthonormal tensor modes with
\[
  aE\le\lambda_i\le bE,\qquad
  |\lambda_i-\lambda_j|\ge c'E/R\ (i\ne j),\qquad
  |\langle z,\phi_i\rangle|\ge e^{-C\log^2 E}.                  \tag{U7}
\]
In particular no lower bound on every gap in the full spectrum is needed.

Select scales \(E\) of ratio at least \(B\) in the interval \([C_0\sqrt R,R]\), with \(C_0\) fixed large for (U7). Suppose at each chosen scale the actual nonnegative sums of the listed times contain \(R\) distinct samples in \([T_E,2T_E]\), where \(T_E=R/E\), with gaps at least \(c_1 T_E/R\) for a fixed \(c_1>0\). Write \(b_R\) for the number of chosen scales. For \(B\) a sufficiently large fixed power of four depending on \(c_1\) and the constants of (U7), there is then a subspace \(W\) of dimension at least \(R b_R/2\) such that
\[
    v\in W,\quad\|v\|_2=1
       \quad\Longrightarrow\quad
       v=\sum_\nu u_\nu K_{s_\nu} z,\quad
         \sum_\nu |u_\nu|\le e^{C_2 R},\qquad
       \|\mathbf1_{(R^2,\infty)}(L_{12})v\|_2\le e^{-R^2+C_3 R}. \tag{U8}
\]
All \(s_\nu\) are the chosen nonempty samples. The number of scales is \(O(\log R)\).

Here are the estimates, after [JI §§1, 4](../equivalence_20261227b/five_joint_filters.md). At each scale impose vanishing of the first \(\lfloor R/2\rfloor\) moments of the sample coefficients, starting with degree zero. The interpolation matrix \(e^{-s_\nu\lambda_i}\) at that scale has least singular value at least \(e^{-C_4R}\) by JI. For unit coefficient norm, the unweighted values on a smaller scale satisfy
\[
       |p_E(\lambda)|\le \sqrt R(2bR/B)^{\lfloor R/2\rfloor}/
                                                   \lfloor R/2\rfloor!,
\]
by real Taylor remainder, and on a larger scale the bound is \(\sqrt R e^{-aBR}\). Take \(B\) so large that the off-diagonal values are at most \(e^{-(C_4+3)R}\). The combined unweighted lower singular bound on the direct sum of the moment-zero coefficient spaces is therefore at least \(e^{-C_4 R}/2\), by the polynomial number of entries. Multiplying the output rows by the coefficients in (U7) and using orthonormality gives the first part of (U8) on the range of those coefficient spaces. The conversion to the coefficient one-norm costs a polynomial. Since \(s_\nu\ge1\), the second bound follows directly. This proof controls the inverse on the whole range.

### Selecting the scales for arbitrary lists

For \(r\ge3\) take any three independent listed times \(t_0,t_1,t_2\) and put
\[
  \delta(H)=\min_{1\le j\le H}\max(\|jt_1/t_0\|_{\mathbb T},
                                     \|jt_2/t_0\|_{\mathbb T}).
\]
By [ML §§2–3](../equivalence_20261227b/lead_lists.md), along an unbounded sequence \(Z=H\delta(H)\to\infty\). Moreover nonnegative sums cover the interior of \([T,2T]\) to mesh \(O(1/H)\) whenever \(T\delta(H)\) exceeds a list-dependent constant. Write \(w=Z^{1/5}\) and use
\[
          R=\lfloor H^2/w^4\rfloor,\qquad
          \sqrt R\,w^{1/4}\le E\le\sqrt R\,w .                 \tag{U9}
\]
These scales lie in the range for (U7) since \(w\le H^{1/5}\). We have \(T_E\delta(H)\gtrsim w^2\) and \(E/H\lesssim1/w\), so the mesh is \(o(T_E/R)\). Choosing \(R\) approximately equidistant points inside a fixed middle half of the interval gives the required samples with an absolute \(c_1>0\). Select scales among powers of the fixed \(B\), yielding \(b_R\gtrsim\log w\to\infty\). The available energy packets hold at every sufficiently large octave, independently of the possibly very slow growth of \(w\). This is the reason no exceptional clock set is needed.

Under the mesh hypothesis of (U2) one can instead take every sufficiently large integer \(R\), and all scales in \([R^{\beta_-},R^{\beta_+}]\) that are powers of \(B\), with
\[
           \frac12<\beta_-<\beta_+<\frac{1+\gamma}{2+\gamma}.
\]
The mesh is \(o(T_E/R)\) since \(R T_E^{-2-\gamma}\to0\) uniformly. This time \(b_R\gtrsim\log R\).

For \(r=2\), use two independent times \(t_0,t_1\) and unbounded denominators \(q\) of approximants \(p/q\) to \(t_1/t_0\) of error at most \(q^{-2}\). Take \(E=4^j\asymp \sigma q\) with a fixed small \(\sigma>0\), and \(R=\lfloor c_2 E^2\rfloor\) for a small fixed \(c_2>0\) allowed by (U7). Then \(T_E=R/E\asymp q\). By decreasing \(\sigma\), nonnegative sums with coefficients in
\[
                  [T_E/(2t_i),\, 3T_E/(4t_i)]\quad(i=0,1)
\]
have second coefficient at most \(q/4\). There are \(\gtrsim T_E^2\gtrsim R\) of them, with a possibly small constant. To obtain at least \(R\) samples when this constant is below one, keep \(R\) as the scale parameter \(T_E E\) and take \(R'=\lfloor c_3 R\rfloor\) of the sums and of the modes in (U7), for fixed sufficiently small \(c_3>0\). Distinct sums are \(c/q\)-separated by the rational residue bound and the error of the approximation. This is \(\gtrsim T_E/R'\). The proof of JI with \(T_E E\asymp R'\) is unchanged, because the minor estimate only uses an upper and a positive lower bound on \(T_E E/R'\). Thus a single packet yields a version of (U8) with \(\dim W\gtrsim R\) on an unbounded sequence. The off-diagonal estimates are unnecessary here.

For one commensurability class take \(E=4^j\), \(k=\lfloor c E^2\rfloor\), \(T=k\max(1,2t_0)\) and \(R=\lceil TE\rceil\), where \(t_0\) is a listed step. Choose \(k\) equally spaced multiples of \(t_0\) with spacing \(t_0\) inside \([T,2T]\) and \(k\) modes from (U7) with its parameter \(k\). The same deleted-minor estimate gives inverse bound \(e^{C R}\). Indeed the normalized determinant ratio costs \(e^{C TE}\) while restoring the factorial and Vandermonde factors costs at most \(e^{C k}\), since \(TE\ge k\). This gives (U8) for \(\dim W\gtrsim R^{2/3}\) at scales \(R\) of bounded successive ratios.

### A matching upper bound for the input rank

At accuracy \(e^{-D}\), every family \(\{e^{-sL}z:s\ge\tau\}\) for a nonnegative self-adjoint operator with a positive gap above zero and fixed \(\tau>0\) is within \(e^{-D}\|z\|\) of a subspace of dimension \(O(D\log(2+D))\). Indeed project the very long times \(s>C D\) onto the kernel, taking \(C\) sufficiently large. In each dyadic interval \([t,2t]\) covering the remaining times take the vectors \(L^j e^{-3tL/2}z\) for \(0\le j<J\), with \(J=\lceil 2D\rceil+1\). The exponential Taylor tail is bounded by
\[
               2^{-J} e^{-3t\lambda/2+2|s-3t/2|\lambda}
                                                         \le 2^{-J}.
\]
Replacing \(D\) by a sufficiently large constant multiple and applying Bessel's inequality bounds the dimension of any subspace satisfying the first inverse bound in (U8) by \(O(R\log(2+R))\). This proves the sharp input-rank statement under (U2). In the first two ranks the spectral count \(O(E^2)\) of the two passive groups and [ER](../equivalence_20261227b/mixed_endpoint_rank.md) give the corresponding upper powers \(2/3\) and \(1\). These upper bounds concern this family of input vectors only.

## 5. Turning the stable inputs into a placement obstruction

Let \(U\) be the pair isometry supplied by [FM §2](../equivalence_20261227b/five_mixed_lower.md). On the pair space it intertwines each heat and compresses each identified multiplication. Write \(g\) for the bounded representative of \(F_3\). For \(v\in W\) of norm one the vector \(U(v\otimes F_3)\) has supremum at most \(e^{C_5 R}\). Indeed \(z\otimes F_3\) is the product of the two genuine band letters \(F_1F_2\) and \(F_1F_2F_3\). Propagate their representative product by each nonempty sum in (U8), undo the scalar \(e^{-s_\nu\lambda(F_3)}\), and use stochasticity and (U8). All the times are \(O(R)\). The compression identity is exactly
\[
                 U^* M_g U(v\otimes F_3)=v\otimes F_3^2.
\]
Choose \(D=\lceil A R\rceil\) with \(A\) large enough, depending on the comparison and the fixed list. The map \(Y_D:W\to\bigotimes_b\mathcal H_b\) given by
\[
             Y_D v=U^*\mathbf1_{B_D(o)} M_g U(v\otimes F_3)
\]
has error at most \(e^{-cD}\) in operator norm relative to \(v\mapsto v\otimes F_3^2\). This follows from the exponential stationary tail of the lazy version of one gapped step, using the uniform supremum bound on unit inputs. The gap follows from the complete cutoff and connected smooth source. Finite balls suffice, and infinite balls already give the desired counts.

In \(B_3\) take the even mode \(\phi_{2j}(x_5)\), times the constant in the sixth horizontal variable if present. Use every \(j\) between \(\lceil R^{r+3}\rceil\) and twice that integer. By (U3) its square coefficient has modulus
\[
                         h_j\ge e^{-C_r\log^2 R}.
\]
Project the output onto this single line in the third group and frequencies at most \(R^2\) in the first two groups. These projections \(Q_j\) have disjoint ordered total-energy intervals, since the gaps \(a_5(\mu_{2j+2}-\mu_{2j})\gtrsim j\) exceed \(R^2\). Commutation with the full spectral projections is immediate on the tensor space. By (U8) and the truncation estimate, all singular values of \(Q_j Y_D\) lie in \([h_j/2,2h_j]\) for large \(R\).

For completeness, put \(J=\binom{D+r}{r}\). The \(J\) translates of the columns of \(Y_D\) by words of total degree at most \(D\) in an independent sublist lie in the image under \(U^*\) of the sites in \(B_{2D}(o)\). If \(|B_{2D}(o)|<J\dim W\), a dependence gives a nonzero \(W\)-valued exponential polynomial \(p(\lambda)\) with at most \(J\) distinct exponents and \(\Pi_\lambda Y_D p(\lambda)=0\) at every energy. It has at most \(J-1\) zeros. Its unit directions away from zeros have total angular variation at most \(\pi(J-1)\) on ordered samples, since a standard Gaussian functional changes sign at most \(J-1\) times by Rolle's theorem and the expected number of sign changes equals total angle divided by \(\pi\). One of the \(\gtrsim R^{r+3}\) tests therefore avoids zeros and has variation \(o(1)\). Telescope the successive directions from the first one within that test. Each increment is acted on by a terminal spectral subset of \(Q_jY_D\), of norm at most \(2h_j\). The zero identities give a norm \(o(h_j)\) on the first unit direction, contradicting the lower bound. Thus
\[
                  |B_{2D}(o)|\ge \binom{D+r}{r}\dim W .           \tag{U10}
\]
Equations (U8)–(U10) prove (U1) and (U2), using monotonicity to fill in intermediate radii where the parameters \(R\) have bounded successive ratios. They also give at least \(cD^3\) along an unbounded sequence at rank two and \(cD^{5/3}\) at every large radius at rank one. A separated placement in \(n\) Euclidean coordinates with bounded jumps has \(|B_D(o)|=O((1+D)^n)\). The upper bounds from Section 3 finish the proof of U. \(\square\)

### Scope and possible extension

The active count grows faster than quadratically for both sources, yet its extra growth comes from a low-complexity factor of the measured multiplication. The proof uses the first four axes as input and the last one or two as an independent output. That separation is why it does not imply an obstruction at rank two in dimension four. The general upper construction UT applies to any number of such direct factors. The denominator-free selection of the usable scales and the sharp logarithmic input rank in this chapter concern the fixed source, not a limit of the lattice scale or an assumed identification of its sites.
