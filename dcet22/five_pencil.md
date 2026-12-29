# FPn. Exact reduction of operator norms by a single extra coordinate

## 1. Statement and scope

Let \(A_i\) be a finite family of bounded real self-adjoint finite-propagation operators on a graph, possibly with uniformly many real coordinates per vertex. Their simultaneous action on a designated subspace is diagonalizable with real eigenvalue vectors \(x\in\mathbb R^k\). We do not suppose that the operators commute off this subspace. The auxiliary step in a signed construction can be too large to combine directly with a positive transition density. This chapter gives an exact norm reduction by one half-line that works simultaneously for every member of the family.

Take
\[
           C^2>\Big\|\sum_i A_i^2\Big\|,\quad
           T=C^{-2}\sum_i A_i^2,\qquad
           F=2(I-T)^N,\quad N\in\mathbb N,\quad N\ge1 .
\]
Let \(E_N\) be the closed span of all common eigenvectors whose joint eigenvalues satisfy \(\|x\|^2\le C^2/(32N)\). This includes the common kernel. It reduces all \(A_i\). Functions of the diagonal \(T|_{E_N}\) are well-defined on its whole space by continuity.

**Theorem FPn.** There is one real isometry \(W:E_N\to\ell^2(\mathbb N_0)\otimes\mathcal H\), where \(\mathcal H\) is the full graph Hilbert space, with the following properties.

1. Its zeroth layer is \(I/\sqrt2\). Hence the compression of a prescribed bounded local measurement on \(E_N\) extends using twice its original matrix on the zeroth layer alone.
2. There are real symmetric operators \(L_i\) of norm at most \(K C/\sqrt N\) for an absolute \(K\), with exact action \(L_iWv=WA_i v\) for \(v\in E_N\). Their half-line propagation is at most two. Their original graph propagation is at most \((4N+1)\) times the maximum propagation of the given family.
3. For a separated Euclidean deployment in \(n\) coordinates, bounded jumps of the original family and a fixed \(N\), \(W\) maps exponentially localized vectors of \(E_N\) to exponentially localized vectors in \(n+1\) coordinates. The new decay exponent may depend on \(N\). A finite family can be treated with one exponent.

## 2. An exact scalar identity

For \(s\ge3/2\) set \(r=1/s\). On the half-line take
\[
              q(r)=\frac1{\sqrt2}\big(1,\ r,\ 1-r^2,\
                                  (1-r^2)r,\ (1-r^2)r^2,\ldots\big).
\]
Its squared norm is \((1+r^2+(1-r^2)^2/(1-r^2))/2=1\). Let \(J(s)\) have diagonal \(-s^2\), symmetric entries
\[
         J_{01}=2s,\quad J_{02}=s^2,\quad J_{12}=-s,\qquad
                           J_{j,j+1}=s\quad(j\ge2)
\]
and no other nonzero entries. Then
\[
                               J(s)q(1/s)=q(1/s).                 \tag{FPn1}
\]
Indeed the zeroth equation before division by \(\sqrt2\) is
\(-s^2+2sr+s^2(1-r^2)=1\). The first gives \(2s-s^2r-s(1-r^2)=r\), the second follows from \(s^2-sr=s^2(1-r^2)\), and thereafter the recurrence uses \(s(r+r^{-1})-s^2=1\). Both coefficients \(s,s^2\) vanish at zero, yet the eigenvector has a fixed first coordinate on the entire interval.

On the designated spectrum \(F\) has scalar value \(s=2(1-\|x\|^2/C^2)^N\ge2(1-1/32)>3/2\). Define \(W\) by \(q(F^{-1})\) on that subspace. In the matrix \(x_i J(s)\) replace every factor \(x_i s\) and \(x_i s^2\) by
\[
                      G_i=\tfrac12(A_iF+F A_i),\qquad
                      H_i=F A_i F ,
\]
respectively. These are symmetric, and the replacements have the exact designated action. Formula (FPn1) proves the intertwining for all high vectors and gives zero action on the embedded common kernel.

Since \(A_i^2\preceq C^2 T\), we have
\[
                \|A_i F\|\le2C\sup_{0\le y\le1}\sqrt y(1-y)^N
                                       \le 2 C/\sqrt{2N}.
\]
Adjunction gives the same bound on \(F A_i\), so the norms of \(G_i,H_i\) are \(O(C/\sqrt N)\). The block row and column sums of operator norms therefore have that bound, proving the full operator estimate by Cauchy–Schwarz. Polynomial degree in the original entries gives the stated jump bound. These estimates do not use global commutation.

## 3. Localization of the isometry

Let \(v\in E_N\) have an exponentially small norm tail in the original Euclidean coordinates, at a fixed origin. Suppose the common propagation of the \(A_i\) is at most \(L\). In the scalar variable \(y\) for \(T\) write
\[
                     r(y)=\tfrac12(1-y)^{-N}.
\]
On the complex disk of radius \(1/(8N)\) one has \(|r(y)|\le4/7<1\) by Bernoulli's inequality. Thus the sequence \(q(r(y))\) is a bounded analytic \(\ell^2\)-valued function there with Taylor coefficients bounded by \(C_0(8N)^j\). On \([0,1/(32N)]\) the norm tail after degree \(l\) is \(O(4^{-l})\). The first \(l\) Taylor terms applied to \(v\) have original propagation at most \(2Ll\), and their full operator norm on arbitrary inputs is at most \(C_N e^{C_N l}\), since \(\|T\|\le1\). For a radius \(R'\) take \(l=\lfloor\epsilon_N R'\rfloor\) with \(\epsilon_N\) so small that the growth factor times the tail of \(v\) beyond \(R'-2Ll\) decays exponentially. The Taylor remainder applied to \(v\) itself also decays exponentially. This proves the original spatial tail for the entire vector \(Wv\). Its half-line tail is geometric by the same bound \(|r|<1\), proving the full assertion. \(\square\)

## 4. Why a finite number of fixed polynomial layers would differ

For a single scalar variable, let a real symmetric finite matrix \(M(x)\) have polynomial entries and the eigenvalue \(x\) at infinitely many distinct \(x\). Then \(\det(M(x)-xI)\) vanishes everywhere and \(\|M(x)\|\ge |x|\) for every real \(x\). The same conclusion holds for a polynomial matrix in a pair of variables at joint points \(x=(e^{-t_1\lambda},e^{-t_2\lambda})\) on infinitely many distinct levels, for rationally independent \(t_1,t_2\). A polynomial vanishing there is an exponential sum in \(\lambda\) with distinct exponents, so its leading nonzero term cannot vanish at unbounded levels. An eigenvalue identity for \(x_i\) therefore extends to the whole plane. This rules out a finite polynomial substitute with a universal small norm on arbitrary hidden scalar values. It does not rule out a different reduction adapted to a particular placement, or a nonuniform number of layers where a separate argument controls growth.
