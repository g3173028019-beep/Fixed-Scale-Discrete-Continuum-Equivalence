# N22. Exact propagation cost of removing signs from torus transports

## 1. The sharp signed-to-positive conversion

The critical problem concerns the ordinary integral Heisenberg group times a line at visible rank four. The following theorem quantifies precisely one way to remove signs from [NI](../dcet21/nil_incidence.md). It works without amenability, bounded lower mass, a global stationary law on incidence states or consistency of choices on different edges.

Let \(S,T\) be countable sets carrying positive unit vectors \(a,b\) in counting \(\ell^2\), with probabilities \(a^2,b^2\). Suppose a bounded real operator \(R:\ell^2(S)\to\ell^2(T)\) satisfies
\[
                    Ra=b,\qquad R^*b=a,\qquad \|R\|\le A .
\]
Then \(A\ge1\). Let \(G\) be the bipartite nonzero graph of \(R\) on the disjoint union, assumed locally finite. For \(A\ge1\) define
\[
  N(A)=\min\{n\ge1:\ n\text{ odd},\quad A\sin(\pi/(2n))\le1\}.
\]
Equivalently \(N(A)\) is the smallest positive odd integer at least \(\pi/(2\arcsin(1/A))\), with \(N(1)=1\).

**Theorem N22.** There exists a nonnegative probability coupling between \(a^2\) and \(b^2\) supported at graph distance at most \(N(A)\) in \(G\). This is the best possible universal radius, for every real \(A\ge1\). For \(N(A)>1\), equality is attained by a matrix whose bipartite nonzero graph is just an interval of \(N(A)\) edges. Both marginals are everywhere strictly positive there. In particular the leading linear cost \(\pi A/2\) for large \(A\) cannot be replaced by a smaller constant or a sublinear function.

This is a statement about individual transfers. A marginal can sometimes be coupled much more economically using other physical edges, different marginals or additional structure across labels. The lower example does not rule out any of those alternatives.

### Proof of the upper bound

Set \(n=N(A)\) and
\[
       H=\begin{pmatrix}0&R^*\\R&0\end{pmatrix},\qquad
       q(t)=\sin\!\left(n\arcsin(t\sin(\pi/(2n)))\right).
\]
The odd multiple-angle identity makes \(q\) an odd real polynomial of degree \(n\). It fixes \(1,-1\) and has magnitude at most one throughout \([-A,A]\). The block operator \(q(H)\) is a self-adjoint contraction, has zero diagonal blocks and vanishes off the \(n\)-neighborhood of its input. Moreover \((a,\pm b)\) are eigenvectors of \(H\) for eigenvalues \(\pm1\), respectively. Thus the off-diagonal block \(C\) of \(q(H)\) has \(Ca=b,\ C^*b=a,\ \|C\|\le1\).

For \(E\subseteq S\), letting \(E_n\subseteq T\) be its opposite-side neighborhood of radius \(n\), we have
\[
       \|a\mathbf1_E\|_2
       =\|\mathbf1_E C^*(b\mathbf1_{E_n})\|_2
       \le\|b\mathbf1_{E_n}\|_2 .
\]
The analogous estimate holds for every right-side subset by reversing the roles. The resulting Hall inequalities for the two probabilities give a nonnegative coupling. Here is a finite-to-countable verification. For a finite \(E\), capacities \(a_x^2\) from a source to \(E\), capacity 1 along every allowed edge to \(E_n\), and right capacities \(b_y^2\) to a sink have minimum cut at least \(\sum_{x\in E}a_x^2\) by the displayed Hall inequality. Thus there is a flow with each required left sum and upper bounds on all right sums. Increase \(E\) through the finite subsets and pass to a diagonal pointwise limit, preserving every left sum by local finiteness. All right sums remain upper bounded by their prescribed values and agree in total since the left sums add to one. This proves the coupling statement.

There is an equivalent norm-minimization formulation on the original support. The minimum operator norm of a supported map carrying the two unit vectors to each other by the map and its adjoint is one precisely when the two probabilities have a nonnegative supported coupling. For the extra implication normalize each entry \(\xi_{yx}\) of the coupling by \(b_y a_x\). Conditional Cauchy–Schwarz gives a contraction. Infima of finite feasible operator norms are attained by pointwise extraction of bounded entries, since the two vector identities are local. The contraction reduction above therefore measures a genuine relaxation of a geometric matching problem.



## 2. Path examples attaining the bound

For \(n=1\) use one edge. Otherwise \(n=2m+1\ge3\), and by minimality
\[
        \lambda=A^{-1}<\sin(\pi/(2(n-2))).
\]
Put \(l=n-2\). Make a symmetric list of \(n+1\) distinct decreasing real nodes \(x_0,\ldots,x_n\) by adjoining \(\lambda,-\lambda\) to the \(l+1\) extrema \(\cos(j\pi/l)\), \(0\le j\le l\), of the Chebyshev polynomial \(T_l\). Both added nodes lie between the central two extrema. With \(P(X)=\prod_{i=0}^n(X-x_i)\), give the nodes weights
\[
                  w_i=\frac{1/|P'(x_i)|}{\sum_j1/|P'(x_j)|}.
\]
They are symmetric under negation. For every polynomial \(p\) of degree at most \(n-1\),
\[
                     \sum_{i=0}^n(-1)^i w_i p(x_i)=0,             \tag{N22a}
\]
since the leading coefficient in degree \(n\) of its Lagrange interpolant is zero and \(P'(x_i)\) has sign \((-1)^i\).

Orthogonalize the monomials \(1,X,\ldots,X^n\) in this probability, with positive leading coefficients, obtaining \(p_0,\ldots,p_n\). Multiplication by \(X\) has a real symmetric tridiagonal matrix \(J\). The diagonal vanishes by parity, the entries next to it are strictly positive by the leading-coefficient ratios, and the further entries vanish by orthogonality. Its norm is one. By (N22a) the last polynomial has values \(p_n(x_i)=\pm(-1)^i\), with one common sign. These values give a norm-one vector orthogonal to the previous polynomials. The normalized eigenvector at \(x_i\) has coordinates \(\sqrt{w_i}p_j(x_i)\) and hence both endpoint squares \(w_i\).

On the old extrema the products \((-1)^i T_l(x_i)\) all equal one, since the two inserted nodes shift the index on the negative half by two. At the inserted nodes the two products agree by symmetry. Applying (N22a) to \(T_l\) and writing \(w\) for the weight at \(\lambda\) gives
\[
              1-2w=2w |T_l(\lambda)|,\qquad
              w=\frac{1}{2(1+|T_l(\lambda)|)}>\frac14 .           \tag{N22b}
\]
Indeed \(\lambda\) is strictly inside the central interval of extrema, so \(|T_l(\lambda)|<1\).

To see that none of the \(\lambda\)-eigenvector entries vanishes, separate the even and odd coordinates. The off-diagonal block of \(J\) is, up to transposition, a square lower bidiagonal matrix \(B\) with strictly positive diagonal and first subdiagonal. Its smallest singular value is \(\lambda\). The entries of \(B^{-1}\) below and on the diagonal are nonzero of signs \((-1)^{i-j}\). Conjugating by the alternating diagonal sign matrix makes them all positive. Both Gram matrices of the resulting triangular inverse have strictly positive entries. Their top eigenvectors have no zero entries, by the elementary Rayleigh argument replacing a maximizer by its absolute value and using the eigen-equation, with equality forcing one common sign. These eigenvectors give the two singular directions in question up to coordinate signs.

Conjugate \(J\) by a diagonal sign matrix to make the \(\lambda\)-eigenvector strictly positive. Its even and odd parts have norm \(1/\sqrt2\), since a nonzero eigenvector of an off-diagonal self-adjoint matrix has equal squared norms on the two parts. Scale those parts by \(\sqrt2\), obtaining \(a,b\), and divide the off-diagonal block by \(\lambda\) to obtain \(R\). All the hypotheses hold with norm \(A\). The left endpoint and right endpoint, in opposite classes, each have probability \(2w\). By (N22b) their sum is greater than one, so every coupling must assign positive mass directly between them. Their distance is \(n\), as required. \(\square\)
