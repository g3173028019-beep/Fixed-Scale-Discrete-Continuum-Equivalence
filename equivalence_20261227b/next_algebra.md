# An intrinsic obstruction to decomposing the exact null space into small pieces

At the critical growth exponent, the exact null vectors forced by [GAN](focus_torus_algebra_null.md) cannot all be assigned to disjoint bounded clusters. There is a quantitative obstruction for **every partition**, including nongeometric ones. Its final form involves only ranks of the actual transition matrix on sets of columns. It needs neither phase values nor an alphabet or arithmetic bound on the transition coefficients.

The argument uses one heat factor. Changing the positions of the shifts on its two sides gives a Gaussian times a geometric progression in the Fourier frequency. A moving linear recurrence can eliminate the physical coefficients, even when their values differ completely between blocks. The remaining geometric factors separate by a Vandermonde matrix. This avoids having to bound the rank of rational functions of a large, ill-conditioned compression.

## 1. A test on the transition matrix

Use the flat \(d\)-torus comparison of [KF](../dimensions_20261227/kernel_freedom.md) at one fixed positive heat time, with all signed basis phases and compact multiplication errors. Write \(m=3d+1\), so \(m=13\) on the square four-torus. Let \(P\) be the reversible probability step, \(\Delta\) a bound on its degree including loops, and suppose the graph balls satisfy the uniform bound \(C(1+R)^m\). For a finite \(A\) write
\[
  \mathcal N_A=\{\psi:\operatorname{supp}\psi\subseteq A,\ P\psi=0\},
          \qquad \rho(A)=\operatorname{rank}P_{\cdot,A}
                                  =|A|-\dim\mathcal N_A .
\]
This is the full outgoing map on inputs supported in \(A\), with only finitely many nonzero rows. For any partition \(\mathcal Q\) of \(S\) into nonempty sets let
\[
   \mathcal N_{\mathcal Q}=\bigoplus_{A\in\mathcal Q}\mathcal N_A,\qquad
   r(\mathcal Q)=\dim\mathcal N_S-\dim\mathcal N_{\mathcal Q}
                          =\sum_{A\in\mathcal Q}\rho(A)-\rho(S).
\]
The equality holds in either probability or symmetric counting coordinates.

**Theorem NA.** There are \(c,c'>0\) such that for every large integer \(R\) some root \(x\) off any prescribed finite set and some \(s\in[R,2R]\) have the following property. For \(S=B_s(x)\), simultaneously for all \(1\le b\le c'R^{1/6}\) and all partitions into pieces of cardinality at most \(b\),
\[
                        r(\mathcal Q)\ \ge\ c R^m/b^6.          \tag{NA1}
\]
In fact for **each** prescribed signed basis phase \(g\), the image of
\[
                 \mathcal N_S\ominus\mathcal N_{\mathcal Q}
                 \ \xrightarrow{\ \ J^*M_g\ \ }\ L^2(\mathbb T^d)
                                                               \tag{NA2}
\]
has at least that rank. The reached isometry is \(J\) and the orthogonal complement is in the stationary Hilbert space. There is no lower bound on the norms of the images. In view of compactness their operator norm can simultaneously be made smaller than any prescribed strictly positive tolerance depending on \(R\), by moving the root sufficiently far out.

For example take the orthogonal projection onto \(\mathcal N_S\) in counting coordinates. Join two different vertices when the corresponding entry of this projection is nonzero. If every component had size at most \(b\), taking those components as a partition would give \(r(\mathcal Q)=0\). Thus some component has size greater than \(c'R^{1/6}\) up to integer rounding. More generally the number of vertices belonging to components of size greater than \(b\) is at least \(cR^m/b^6\) throughout the range of (NA1). Keep each smaller component and split each larger one into singletons. The null-space loss in this partition is bounded by the total size of the split components. These statements concern the exact linear dependencies among **columns of \(P\)** without any assumption about how formal frequency labels are placed.

## 2. One heat and a block recurrence

We first give a finite rank estimate independent of any compactness assumption. Use counting coordinates and put \(h_y=J^*\delta_y\), with \(\delta_y\) the counting unit vector. Write \(\mathbf h_S\) for the column of these smooth vectors, and use \(\operatorname{rk}\mathbf v\) for the dimension of the complex span of the entries of a finite vector-valued column \(\mathbf v\). On the Fourier sequences use
\[
 K(p)=e^{-Q(p)},\qquad (Tu)(p)=u(p-\nu),\qquad
                  X(p)=e^{2D(p,\nu)},\qquad \eta=e^{-Q(\nu)} ,
\]
where \(Q\) includes the heat time and \(D\) is its symmetric form. Fix one sign \(\nu\), so \(0<\eta<1\). Let \(B=P_{SS}\) in these symmetric coordinates, and let \(A\) be **any** scalar block diagonal matrix on the partition \(\mathcal Q\), with each block size at most the integer \(b\). No normality or norm control on \(A\) is needed. Put
\[
 \mathbf d=T\mathbf h_S-A\mathbf h_S,\qquad
 \mathbf f=K\mathbf h_S-B\mathbf h_S,\quad
                  r=\operatorname{rk}\mathbf d,\quad
                  e'=\operatorname{rk}\mathbf f .
\]

**Lemma.** For \(D_S=\operatorname{rk}\mathbf h_S\),
\[
                      D_S\le C_\Delta b^6(r+e').              \tag{NA3}
\]

**Proof.** Write \(L=\Delta b^3\), \(H=2b+2L\). For \(k=b,\ldots,b+2L\), the smooth operation and its physical approximation in the row convention are
\[
         T^k K T^{H-k}=\eta^{k^2}X^k K T^H,\qquad
                          A^{H-k} B A^k .                     \tag{NA4}
\]
The reversed order of the scalar matrices follows by applying the operators to a column of smooth vectors. Work on unrestricted sequences when using powers of \(X\). For \(k=b+i+j\), \(0\le i,j\le L\), multiply the discrepancy in (NA4) on the smooth side by \(X^{-b-j}\). All its entries, for all \(i,j\), belong to a single space \(\mathcal E\) with
\[
                        \dim\mathcal E\le C L^2(r+e').          \tag{NA5}
\]
Indeed the expansion \(T^a\mathbf h_S=A^a\mathbf h_S+\sum_{l<a} A^{a-1-l}T^l\mathbf d\) gives three kinds of errors before this multiplication. Their entries lie in the spans of
\[
    T^l\mathbf d\ (0\le l<k),\qquad T^k\mathbf f,\qquad
                     T^k K T^l\mathbf d\ (0\le l<H-k).
\]
Scalar site matrices on the left do not enlarge these spans. The first two families after multiplication use at most \(O(L^2)\) pairs of indices. For the third family the identity
\[
               X^{-b-j} T^k K T^l
                             =\eta^{k^2}X^i K T^{k+l}
\]
leaves just \(0\le i\le L\) and \(0\le k+l\le H\). This proves (NA5), since \(b\le L\).

Fix one site \(y\), whose block is \(C\). Let \(A_C\) be its block matrix. The \(y\)-th row of \(A^{H-k} B A^k\) uses only the blocks \(C'\) for which \(B_{C,C'}\ne0\). There are at most \(\Delta b\) of them. In each such block the relevant rectangular factor has the form
\[
             A_C^{\,b+2L-i-j}\,B_{C,C'}\, A_{C'}^{\,b+i+j}.
                                                               \tag{NA6}
\]
We need a scalar linear combination in \(i\) annihilating these rows simultaneously for all \(j\), with nonzero coefficient at \(i=0\). For each \(C'\) use the array of matrix tensors
\[
                          A_C^{b+L-i}\otimes A_{C'}^{b+i}
                              \qquad(0\le i\le L).
\]
On each block the matrix restricted to its stabilized range \(\operatorname{ran} A_C^b\) is invertible. The subspace \(\ker A_C^b\) is complementary to that range because \(\ker A_C^{2b}=\ker A_C^b\). The displayed powers vanish on the transient kernels. On the stable ranges the successive tensors are the orbit of an invertible linear map given by multiplication by \(A_C^{-1}\) in the first factor and \(A_{C'}\) in the second, using inverses only on the stable ranges. The tensor product of the two power algebras has dimension at most \(|C||C'|\) by Cayley–Hamilton and is invariant under this map and its inverse. Take the direct sum over the relevant blocks. Its dimension is at most \(\Delta b^3=L\). The characteristic polynomial of the invertible map has nonzero constant term. Its coefficients, padded by zeros to length \(L+1\), give a list \(c_i\) annihilating the direct-sum array with \(c_0\ne0\). A zero space permits simply \(c_0=1\). For fixed \(j\) the linear operation
\[
              U_1\otimes U_2\longmapsto
                  A_C^{L-j} U_1 B_{C,C'} U_2 A_{C'}^j
\]
gives exactly (NA6). Hence the same coefficients annihilate the full physical row for every \(j\).

It follows from (NA4)–(NA5), since \(X^{-b-j}\) is common to the \(i\)-sum, that
\[
       \sum_{i=0}^L c_i\,\eta^{(b+i+j)^2}\,X^i K T^H h_y
                                 \in \mathcal E
                                         \qquad(0\le j\le L).
\]
The matrix \((\eta^{(b+i+j)^2})_{j,i}\) is an invertible diagonal scaling of the Vandermonde matrix \(((\eta^{2i})^j)_{j,i}\). Thus \(X^i K T^H h_y\in\mathcal E\) whenever \(c_i\ne0\). In particular \(K T^H h_y\in\mathcal E\) for every \(y\), with the same \(H\). Injectivity of \(K T^H\) proves (NA3). \(\square\)

## 3. From the centered defect to an observable on the exact kernel

Use the isometry \(J\) on the full reached space and the actual phase diagonal \(M=M_g\). With the unitary shift \(T\) as above one has
\[
      PJ=JK,\qquad PMJ=JKT,\qquad J^*MJ=T .
\]
Both signs are available. The centered multiplier defect \(L_g=MJ-JT\) has range in \(\ker P\) and satisfies
\[
       L_g^*L_g=J^*(M_{|g|^2}-I)J,\qquad
       J^*M_g|_{\ker P}=L_{\bar g}^*|_{\ker P} .               \tag{NA7}
\]
Here \(J^*\ker P=0\) follows from heat injectivity. Hence the exact rank in (NA2) concerns a restriction of the compact adjoint defect. The covariance is positive even though the diagonal \(|g|^2-1\) need not be.

Write \(\mathbf d^{\,0}=T\mathbf h-M\mathbf h\) on the entire graph. The opposite signed observed identity, on taking adjoints, gives \(T K\mathbf h=P M\mathbf h\). Thus \(P\mathbf d^{\,0}=0\) coordinatewise. These identities are pointwise finite sums, even if the column of smooth vectors is not square summable in the site index.

For a finite \(S\) let \(e\) be its inner boundary size. Let \(N_S,N_{\mathcal Q}\) be orthogonal projections in the counting space on \(S\) onto \(\mathcal N_S,\mathcal N_{\mathcal Q}\), respectively. Both matrices are real symmetric. Then
\[
   \operatorname{rk}\big((I-N_S)\mathbf d^{\,0}_S\big)
                                   \le (1+\Delta)e .           \tag{NA8}
\]
Indeed \(P_{\cdot,S}\mathbf d^{\,0}_S\) is supported on the inner and outer endpoints of cut edges, at most \((1+\Delta)e\) sites. The full outgoing matrix is injective on \(\mathcal N_S^\perp\), so its application there preserves row-span dimension. Also \(N_S\mathbf h_S=N_{\mathcal Q}\mathbf h_S=0\) by \(J^*\ker P=0\).

Choose in (NA3) the block matrix \(A=(I-N_{\mathcal Q})M|_S\). Then
\[
 \begin{split}
      T\mathbf h_S-A\mathbf h_S
          &=(I-N_S)\mathbf d^{\,0}_S
                  +(N_S-N_{\mathcal Q})\mathbf d^{\,0}_S ,\\
 \operatorname{rk}\big((N_S-N_{\mathcal Q})\mathbf d^{\,0}_S\big)
          &=\dim J^*M(\mathcal N_S\ominus\mathcal N_{\mathcal Q}).
 \end{split}                                                   \tag{NA9}
\]
For the second equality the term with \(T\) is zero, and the rows of the real projection \(N_S-N_{\mathcal Q}\) span its range. Each remaining row is the negative of \(J^*M\) on that row's coefficient vector. The heat error \(\mathbf f\) of (NA3) is supported on the inner boundary, so \(e'\le e\). We obtain the finite estimate
\[
         \dim J^*M(\mathcal N_S\ominus\mathcal N_{\mathcal Q})
                           \ge \frac{c_\Delta D_S}{b^6}
                                      -(2+\Delta)e .           \tag{NA10}
\]
This holds on every finite set and every indicated partition. No coefficient of the transition has been estimated or specialized.

By KF, there is an escaping root \(x\) with \(D_{B_R(x)}\ge c_0 R^m\) for every prescribed sufficiently large \(R\). Choose \(s\in[R,2R]\) so the inner boundary of \(B_s(x)\) has cardinality \(O(R^{m-1})\), by summing the disjoint shells. Then \(D_S\ge c_0 R^m\). Equation (NA10) gives (NA1) and the image statement after taking \(c'\) sufficiently small. The root and the ball work for all the partitions and all the signed phases. For the norm statement in Section 1, approximate the finitely many compact adjoint defects in (NA7) in norm by their restrictions to a common finite set of input sites. Exclude its \(2R\)-neighborhood when choosing \(x\). This is a finite exclusion by the degree bound. The required norm estimate follows simultaneously on every subspace in (NA2). \(\square\)

## 4. A quantitative consequence for partitioning the column dependencies

For clarity, define the column-dependence cost of a partition by \(\sum_A\rho(A)-\rho(S)\). This is zero exactly when all subspaces spanned by the respective column blocks form a direct sum. Equation (NA10) shows that even a decomposition into quite large blocks with a small rank error is obstructed.

For example on the balls of NA, suppose some partition has maximum block size \(b_R\) and cost \(r_R\). Then
\[
                 b_R^6\big(r_R+C R^{m-1}\big)\ge cR^m .
\]
In particular a decomposition at cost \(O(R^{m-1})\) needs a block of cardinality at least \(c'R^{1/6}\). The blocks need not consist of adjacent sites or lie in any prescribed metric neighborhoods. The same conclusion holds if \(P_{\cdot,S}\) can be changed by a matrix of rank at most \(O(R^{m-1})\) **whose restrictions to the blocks have total rank \(O(R^{m-1})\)** to obtain independent column blocks. This follows by the rank inequality on the entire matrix and on each block. Small global perturbation rank alone would not justify the sum of the block bounds.

This distinguishes a supply of disjoint local null vectors from a decomposition of the exact kernel into disjoint local null spaces. Large numbers of disjointly supported visible vectors, as in GAN, are compatible with (NA1). A proposed construction still needs many independent directions that are lost on every bounded partition. The lower bound decays with block size and does not exclude kernels with dependencies persisting over large connected sets. It leaves the unrestricted minimum on the square four-torus open.
