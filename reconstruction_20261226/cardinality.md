# When the large-scale data force the number of sites

## 1. A geometric class identified from the low band

Let \(M\) be a smooth closed connected Riemannian manifold of dimension \(d\ge2\), normalized volume \(\mu\) and positive Laplacian \(H\). Let \(V\) be a complete spectral space through \(\Lambda\). Suppose that a tuple \(p=(p_1,\ldots,p_b)\) from \(V\) is a smooth embedding into \(\mathbb R^b\) and satisfies the two structural hypotheses below.

1. In every model allowed in the comparison, the recovered values of a basis of \(V\) lie on the joint evaluation image of \(M\). In particular \(p(x)\in p(M)\), and the whole band evaluation is determined by this point. A sufficient intrinsic test is that the measured quadratic identities on \(V\) force this inclusion, for example when the whole band evaluation image is cut out by quadratic equations and the static fourth moment is observed. Higher polynomial relations can be used if corresponding squared norms are available.
2. Each \(p_i p_j\) is in \(V\). The coordinates \(p_i\) may be taken from a smaller band. This assumption is about the products of a generating tuple only.

No condition is placed on the metric rank of the discrete sites, their adjacency, or whether they give distinct evaluations. These will enter only the construction of an upper bound. Given an abstract band equivalence, the embedding coordinates are transported by that equivalence. If a different basis or geometric symmetry gives another equivalence, the same estimates apply. One sufficient mechanism for identifying the tuple and its geometric target is the partial-product criterion G1 from the December 16 results.

**Theorem N.** Assume the two conditions and compare the constant, the full second and fourth norms, and invariant action on \(V\) of \(H_t=e^{-tH}\) at any one specified \(t>0\). Among finite reversible stochastic models, the least number of distinct evaluations and the least number of sites both satisfy
\[
               c(1+t^{-d/2})\ \le\ N_{\min}(t)\
                    \le C(1+t^{-d/2}).
\]
Constants can depend on the fixed metric, band and tuple. Under scaling of the metric to \(R^2g\) with cutoff divided by \(R^2\), replace \(t\) by \(t/R^2\). In particular the cost in dimension four is of order \(1+R^4/t^2\). The upper bound permits bounded degree and jumps comparable in upper bound to the site spacing. The lower bound needs no locality, no entrywise lower bound and no prescribed correspondence of sites.

Here and below the notation \(N_{\min}\) refers to each minimum separately. For example, the assumptions hold for sufficiently many spherical or projective polynomial modes, but also for a collection of coordinate eigenfunctions with mixed quadratic products on a general embedded manifold. The estimate cannot follow from static moment data alone, since the time step does not enter such data.

## 2. Two conditional moments and one integrated fourth moment

Let \(P\) be a finite reversible comparison operator. Let \(X,Y\) be two consecutive sites in stationarity. Use the embedding to regard the recovered tuple as points of \(M\) and write \(\nu\) for the pushforward of the probability weights, \(x\) for the point of \(X\), \(y\) for the point of \(Y\), and \(\xi=p(y)-p(x)\). There may be repetitions. We will need only the following inequalities, uniform for \(0<t\le t_0\), in Euclidean coordinates:
\[
 \begin{split}
 \mathbb E[\xi_i\mid X]&=-t Hp_i(x)+O(t^2),\\
 \mathbb E[\xi_i\xi_j\mid X]&=2t\langle dp_i,dp_j\rangle(x)+O(t^2),\\
 \mathbb E|\xi|^4&\le C t^2 .                                  \tag{N1}
 \end{split}
\]
The first two assertions require a qualification. One must know that the values of every function used on the right, and of the heat images of \(p_i,p_i p_j\), agree with their continuous counterparts at the recovered point. Hypothesis 1 supplies this condition on every evaluation of the **whole** \(V\). Equivalently, apply hypothesis 1 to a basis of \(V\), with \(p\) a subtuple satisfying hypothesis 2. It suffices to apply it to the invariant span of the coordinates and their pair products. This extra condition is automatic if the identities determine the full evaluation locus as in G1, with no other points, or if every component used has a retained polynomial expression in the coordinates detected by the product Gram tensor.

Indeed use the restricted transition on \(p_i,p_i p_j\) and the finite spectral expansion \(H_t f=f-t Hf+O(t^2)\). The second line is the positive Laplacian product rule. For the last line use reversibility. For any one coordinate \(f=p_i\),
\[
 \mathbb E(f(y)-f(x))^4
   =2\langle f^4,1\rangle-8\langle f^3,Pf\rangle
                              +6\langle f^2,P f^2\rangle .
\]
Every integral on the right is known from \(V\), since \(f^2\) is retained, \(P\) acts there, and polarization gives the fourth form. The constant term cancels, and the coefficient of \(t\) is
\[
      8\langle f^3,Hf\rangle-6\langle f^2,H f^2\rangle=0
\]
by smooth integration by parts. Higher terms have a bound \(Ct^2\) for positive \(t\le t_0\). Sum over coordinates using \(|\xi|^4\le b\sum_i \xi_i^4\). This uses no pointwise fourth-moment identity at a site.

## 3. Reversibility upgrades the accuracy of weak tests

For a smooth function \(u\) on \(M\) use a smooth extension \(U\) to \(\mathbb R^b\) with \(C^4\) norm bounded by \(C\|u\|_{C^4}\). A tubular neighborhood projection and a fixed cutoff give such an extension. Write \(x',y'\) for the two embedded points. Taylor's formula reads
\[
 U(y')-U(x')=DU(x')\xi+\tfrac12 D^2U(x')[\xi,\xi]
       +\tfrac16 D^3U(x')[\xi,\xi,\xi]
       + O(\|U\|_{C^4}|\xi|^4).
\]
The left side has zero expectation. The cubic term has expectation equal to that obtained by replacing \(D^3U(x')\) by \((D^3U(x')-D^3U(y'))/2\), because the joint law is invariant under interchanging \(X,Y\). It is consequently bounded by \(C\|U\|_{C^4}\mathbb E|\xi|^4\). By (N1), the first two terms together have expectation
\[
 -t\int_M H u\,d\nu+O(t^2\|U\|_{C^2}),
\]
using the chain rule for the positive Laplacian of \(U\circ p\). We have proved a uniform weak defect estimate
\[
                \left|\int H u\,d\nu\right|
                       \le C t\|u\|_{C^4}.                     \tag{N2}
\]

**A consequence for volumes at a prescribed length.** For any bounded measurable \(F\) on \(M\) with \(|F|\le1\) and any \(0<s<1\), solve \(Hu=H_s F-\int F\,d\mu\) by
\[
               u=\int_s^\infty \left(H_v F-\int F\,d\mu\right)\,dv .
\]
Then \(\|u\|_{C^4}\le C/s\). For \(s\le v\le1\), the integrated absolute kernel derivative of order \(j\le4\) is at most \(C v^{-j/2}\) by the Gaussian local expansion and off-diagonal estimate used in [Theorem L](local_realization.md). For \(v\ge1\), split off a fixed smoothing interval and use exponential \(L^2\) decay on centered functions by the first positive eigenvalue. This proves the bound, including the identity for \(Hu\). Combining with (N2),
\[
             \left|\int H_s F\,d\nu-\int F\,d\mu\right|
                      \le C t/s .                              \tag{N3}
\]
The use of an integral representation on the **given** manifold is a proof of the weak estimate, not an extra measurement or a limit of the discrete system.

Choose \(s=A t\) with a fixed sufficiently large constant \(A\) so that the error is at most \(1/4\) for the stated range \(s<1\). The heat kernel bound implies that the union \(U_s\) of the balls of radius \(B\sqrt s\) centered at the evaluated sites satisfies \(H_s1_{U_s}(x)\ge3/4\) at all these sites, for a sufficiently large fixed \(B\). Indeed the kernel integral outside the individual ball has a uniform Gaussian tail, bounded by summing dyadic annuli with volume bounded by a constant times radius to the power \(d\). Equation (N3) gives \(\mu(U_s)\ge1/2\). On the other hand each ball has normalized volume at most \(C s^{d/2}\). Thus there must be at least \(c t^{-d/2}\) distinct sites **in the recovered coordinates**. For the remaining steps use \(N\ge1\) and adjust the constant. The matching upper bound follows from [Theorem U](bounded_degree.md) with all fourth products on its static list, proving Theorem N.

This argument controls the mass of a union of balls. It does not claim that every hole in every realizing set of sites is of order \(\sqrt t\). The separated construction of the upper bound has that stronger property. In special homogeneous examples the supporting-direction argument in [the sphere proof](atomic_spheres.md) does give a uniform hole bound for every model.
