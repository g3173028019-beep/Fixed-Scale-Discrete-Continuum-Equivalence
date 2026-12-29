# All dimensions for the scalar interval, and a divisibility obstruction

In the [interval problem](intrinsic_scalar.md), let the two positive integer endpoint codimensions in increasing order be \(p\le r\). Write \(D\) for the dimension of the requested closed connected smooth unweighted target. The elementary scale and comparison time remain fixed. We give a topological necessary and sufficient condition for every \(D\ge3\), with a spectral test for the remaining surface case. For unequal \(2\le p<r\) this yields the lower bound
\[
                     D\ \ge\ p+r-\gcd(p,r).                    \tag{1}
\]
It is sharp whenever the gcd is \(1,2\) or \(4\). For odd \(p\ge3\) the exact minimum is \(p+r-1\), including pairs with a larger odd common divisor. Thus rank one on the regular part can force an arbitrarily large minimum smooth dimension, even along families of fixed bounded-degree microscopic realizations in the sense of existence of one such chain for each record.

## The topological and density conditions

**Theorem B (common regular level).** Keep the hypotheses and complete cutoff of Theorem I. For \(D\ge3\) a realization exists if and only if

1. \(1\le p\le r\le D\).
2. A single connected closed smooth \((D-1)\)-manifold \(N\) is diffeomorphic both to the unit sphere bundle of a real rank-\(p\) vector bundle on a closed connected \((D-p)\)-manifold and to that of a real rank-\(r\) vector bundle on a closed connected \((D-r)\)-manifold.
3. When \(p=r=D\), the two endpoint coefficients \(c_-,c_+\) of (3) in Theorem I agree.

Rank one in condition 2 means a two-sheeted sphere bundle. Smoothness is required of the bundles. No bundle identifications or level metrics are included in the observed data. In particular the criterion for \(D\ge3\) has no additional spectral inequality beyond the given complete radial cutoff.

**Necessity.** The proof of Theorem I gives the normal bundles and the point coefficient condition when \(p,r\ge2\). The common regular level is then connected by the codimension argument there. If \(p=1\), condition 2 always has a witness, independently of the existence of a realization. For \(r>1\) take \(S^{r-1}\times\mathbb T^{D-r}\), with free antipodal involution on the sphere and the obvious rank-\(r\) bundle. For \(r=1\) use \(\mathbb T^{D-1}\) with a free translation of order two. In each case the double cover is the unit sphere bundle of its associated real line bundle. A torus of dimension zero means a point.

**Sufficiency, endpoint geometry.** Use the arc coordinate \(s\), interval length \(L\), and probability density \(w(s)\) of Theorem I. We construct on \((0,L)\times N\) a smooth metric
\[
        ds^2+h_s,\qquad d\operatorname{vol}_{h_s}=Cw(s)\,\sigma, \tag{2}
\]
where \(\sigma\) is one fixed smooth probability density on \(N\). The constant \(C>0\) is arbitrary unless an end is a point, in which case set \(C=|S^{D-1}|/c_{\rm point}\). Condition 3 gives precisely consistency.

At an end of codimension \(k<D\) let \(F\) be its base and choose a metric on \(F\) with total volume \(C c_{\rm end}/|S^{k-1}|\). Use a fiber inner product and compatible connection on the rank-\(k\) bundle. At normal distance \(t\) take vertical sphere radius \(t\), and the horizontal pullback of the base metric scaled by \(W_{\rm end}(t^2)^{2/(D-k)}\) in the notation of Theorem I. With the \(dt^2\) term this is smooth on the disk bundle at zero. In orthonormal bundle coordinates the vertical Euclidean term is the squared norm of \(dv+\omega v\), for the connection matrix \(\omega\). The horizontal term is a smooth even coefficient times the base metric. The sphere density at fixed \(t\) is the product of the fiber and base densities times \(t^{k-1}W_{\rm end}(t^2)\), with total \(Cw(s)\). This includes a line bundle with two radial directions. At a point use the ordinary polar metric with angular radius \(tW_{\rm end}(t^2)^{1/(D-1)}\). It also gives the required volume and a smooth filling.

The two cap densities divided by \(Cw\) are independent of distance. Adjust the two identifications with \(N\) by fixed diffeomorphisms so that both normalized densities are \(\sigma\). This uses [Moser's theorem for densities, including nonorientable manifolds](https://arxiv.org/abs/1604.07787). Directly, interpolate the two positive densities linearly, solve a divergence equation against a fixed volume using the Poisson equation for the zero-integral difference, and divide the resulting vector field by the varying density relative to that volume. The time-dependent flow then pulls the varying density back to its initial value. All uses here are on closed connected \(N\).

**The radial part.** For any smooth choice satisfying (2), angular averaging with respect to \(\sigma\) preserves smooth functions up to both caps. In bundle coordinates it is integration over the base and unit normal directions of the function at normal vector \(t\xi\). This gives a smooth even function of \(t\), by invariance of spherical integration under \(\xi\mapsto-\xi\), and therefore a smooth function of \(t^2\). On the regular cylinder angular averaging commutes with the Laplacian by (2), since the integral of the slice Laplacian vanishes. This gives a reducing projection by smooth core approximation. Thus the radial operator and all polynomial and word arguments of Theorem I continue to hold. It remains to realize the nonradial spectral gap.

## Forcing a gap with prescribed slice density

The following argument works also when \(\dim N=2\), where first eigenvalues at fixed area on a fixed surface cannot in general be enlarged arbitrarily. We use the radial derivative cost together with variation of the slice metrics.

**Lemma B1.** Let \(N\) be a closed connected manifold of dimension \(m\ge2\), let \(\sigma\) be a smooth probability density, and let \(I\) be a compact interval of positive length. Given a positive smooth function \(a(s)\) on \(I\) and a finite \(M>0\), there is a smooth family \(h_s\) of metrics with volume \(a(s)\sigma\) such that every smooth \(u\) of zero \(\sigma\)-mean on each slice satisfies
\[
   \int_{I\times N} (|\partial_s u|^2+|d_Nu|_{h_s^{-1}}^2)\,a\,ds\,d\sigma
                      \ \ge\ M\int_{I\times N}|u|^2a\,ds\,d\sigma. \tag{3}
\]
No endpoint condition on \(u\) is required. The family may equal \(a(s)^{2/m}g_0\) near both ends, for any fixed \(g_0\) of volume \(\sigma\).

**Proof.** Construct a smooth one-periodic family \(g_\theta\) of metrics of volume \(\sigma\), equal to \(g_0\) near integral \(\theta\), for which the averaged cometric satisfies
\[
                    \int_0^1g_\theta^{-1}\,d\theta
                             \ \ge\ K g_0^{-1}                 \tag{4}
\]
with \(K\) as large as prescribed. Cover \(N\) by finitely many smaller patches inside orthonormal frame patches. For each frame direction in each patch choose a separate time plateau of positive length, all disjoint in one period. On its smaller patch multiply that inverse-metric eigenvalue by \(R\) and all other eigenvalues by \(R^{-1/(m-1)}\). Localize by smooth spatial cutoffs and time cutoffs equal to one on the smaller patch and the plateau, multiplying the logarithms by the cutoffs. These changes preserve the determinant and agree with the reference outside the larger patches and plateau neighborhoods. Every point lies in a smaller patch, whose \(m\) plateaus give (4) with \(K\) at least the minimum plateau length times \(R\).

Write \(I=[s_0,s_1]\). Consider
\[
              h_s^{(j)}=a(s)^{2/m}\,g_{j(s-s_0)/|I|},\qquad
                    j=1,2,\ldots.
\]
For the fixed choice (4), these metrics and inverse metrics are uniformly comparable with the reference on \(I\times N\), with constants that can depend on \(R\). If (3) fails along arbitrarily large \(j\), take counterexamples \(u_j\) of weighted norm one and energy below \(M\). They are bounded in the ordinary \(H^1(I\times N)\). Rellich compactness gives a subsequence converging strongly in \(L^2\) to a function \(u\) of the same weighted norm and zero slice means almost everywhere.

Put \(A_j=a^{1-2/m}g_{j(s-s_0)/|I|}^{-1}\), viewed as a bilinear form on angular covectors, and \(\bar A=a^{1-2/m}\int_0^1g_\theta^{-1}d\theta\). For any smooth angular one-form \(\xi(s,z)\), completing the square gives
\[
          \int A_j(d_Nu_j,d_Nu_j)
              \ge 2\int A_j(d_Nu_j,\xi)-\int A_j(\xi,\xi),
\]
where the measures are \(ds\,d\sigma\). Integrate the middle term by parts **only on \(N\)**. The resulting divergences are uniformly bounded in \(j\), since angular derivatives of the family are bounded. Hence \(u_j\) can be replaced by \(u\) there with error tending to zero. Periodic averaging in \(s\) gives convergence of the right side to the same expression with \(\bar A,u\). For the needed averaging identity, integrate first against continuous test functions using a partition into the \(j\) periods and uniform continuity in the slow variables, then approximate integrable tests in \(L^1\). Integrating back by parts and taking the supremum over smooth \(\xi\) proves
\[
             \liminf_j\int A_j(d_Nu_j,d_Nu_j)
                         \ge \int\bar A(d_Nu,d_Nu).
\]
By (4) and the slice Poincaré inequality for \(g_0\), the right side is at least \(K(\max_I a)^{-2/m}\lambda_1(g_0)\). Choosing \(K\) to make this strictly larger than \(M\) is a contradiction. Some finite integer \(j\) therefore gives (3) with the claimed endpoint behavior. The proof chooses a single smooth metric. It takes no spacing or observation time to zero.

**Finishing the proof of Theorem B.** For either endpoint exponent \(k-1\) in Theorem I, the estimate
\[
   \int_0^\delta w\|u\|^2
       \le C_0\int_\delta^{2\delta} w\|u\|^2+
                       C_0\delta^2\int_0^{2\delta} w\|u'\|^2   \tag{5}
\]
holds in \(L^2(N,\sigma)\), with \(C_0\) independent of sufficiently small \(\delta\). In its proof by comparison with \(u(z)\), \(\delta\le z\le2\delta\), the only new integral is
\[
            \int_0^\delta t^{k-1}\int_t^{2\delta}v^{1-k}\,dv\,dt
                             \le \frac1k\int_0^{2\delta}v\,dv.
\]
First choose \(\delta\) small for the two collar errors in (5). Apply Lemma B1 to \(I=[\delta,L-\delta]\), \(a=Cw\), with \(M\) large. Extend the metrics to the collars using their smooth cap formulas very near the ends and smooth interpolation to the central metric elsewhere. The latter matches a fixed rescaled \(g_0\) near the junctions. A positive convex interpolation followed by pointwise conformal normalization to the given volume preserves (2). Applying (5) at both ends and (3) in the middle bounds the total squared norm of a nonradial function by
\[
                    \big[(1+2C_0)/M+2C_0\delta^2\big]\mathcal E(u,u),
\]
with consistent volume normalization. Choose the parameters to make the coefficient smaller than \(1/\Lambda\). This proves the cutoff condition and Theorem B.

## Integer dimension restrictions from the two fibrations

**Theorem B2.** For \(2\le p<r\), let \(D_{\min}\) be the least dimension admitted by Theorem B. Write \(g=\gcd(p,r)\). Then
\[
 \begin{aligned}
       &D_{\min}\ge p+r-g,\\
       &D_{\min}=p+r-1 &&\text{if }p\text{ is odd},\\
       &D_{\min}=p+r-g &&\text{if }g\in\{1,2,4\}.
 \end{aligned}
\]
More generally \(D_{\min}\le p+r-c\) for every \(c\in\{1,2,4\}\) dividing both integers. Every larger dimension is available by adding a small flat torus. The lower bound in the first line need not be sharp for other common divisors.

**Proof of the lower bounds.** Suppose \(D=r+j\) with \(0\le j<p-1\). Denote the two bases by \(A\) and \(B\), with dimensions \(r+j-p\) and \(j\), respectively. We may assume the manifolds and sphere bundles oriented by passing to compatible finite covers. Here is the detail since the small fiber can be a circle. First pass to a connected finite cover of \(A\) orienting \(A\) and its vector bundle, and pull back the entire small-rank sphere bundle. Its connected total space covers \(N\). The high-rank sphere has dimension \(r-1\ge2\), so every connected finite cover of \(N\) is a pullback from a connected cover of \(B\), by the homotopy exact sequence and covering classification. If \(p\ge3\) both fibers are simply connected, so we can further orient \(B\) and its bundle by the same method without losing the first structure. If \(p=2\), then \(j=0\), \(B\) is a point and \(N=S^{r-1}\) already simply connected, so no further step is required.

Work over \(\mathbb Q\). The larger sphere fibration gives \(H^i(N)=H^i(B)\) for \(0\le i\le r-2\), by the sphere bundle exact sequence. In particular \(H^{p-1}(N)=0\). In the smaller sphere bundle the Gysin sequence contains
\[
          H^{p-1}(N)\ \longrightarrow\ H^0(A)\
                 \xrightarrow{\ \smile e\ }\ H^p(A).
\]
Thus \(e\), the Euler class of the oriented rank-\(p\) bundle, is nonzero rationally. In particular \(m=\dim A\ge p\). For odd \(p\), the automorphism \(-I\) reverses fiber orientation, forcing \(e=-e\) integrally. This rules out all such \(j\) and proves the odd lower bound.

For the general bound put \(b_i=\dim H^i(B)\) for \(0\le i<p\), extending by zero for \(j<i<p\) and then periodically with period \(p\). The smaller sphere sequence gives
\[
                     \dim H^i(A)=b_i,\qquad 0\le i\le m.
\]
Indeed this follows up to \(p-2\) by comparison with \(N\), and \(H^{p-1}(A)\) injects into the zero \(H^{p-1}(N)\). For \(p\le i\le m\le r-2\), both \(H^{i-1}(N)\) and \(H^i(N)\) vanish. Multiplication by \(e\) is then an isomorphism \(H^{i-p}(A)\to H^i(A)\). This proves the asserted periodic dimensions by induction.

Poincaré duality on \(B\) gives \(b_i=b_{j-i}\) on residues modulo \(p\), including the zero extension. Duality on \(A\) gives \(b_i=b_{m-i}\) on every residue because \(m\ge p\). Composing the two reflections makes \(m-j=r-p\) a period. Consequently \(g=\gcd(p,r)\) is a period and \(b_{p-g}=b_0=1\). Hence \(j\ge p-g\), proving (1). When \(j\ge p-1\) that inequality already holds.

**Upper bounds.** For \(c=1\), the regular level \(S^{p-1}\times S^{r-1}\) gives the two trivial bundles. For \(c=2,4\) use the complex or quaternionic vector spaces of real dimensions \(p,r\), respectively, and the unit scalar group \(G=S^1\) or \(S^3\) acting by simultaneous right scalar multiplication. The free quotient
\[
                       N=(S^{p-1}\times S^{r-1})/G
\]
projects onto either projective base, with the other unit sphere as fiber of an associated real orthogonal vector bundle. Its dimension is \(p+r-c-1\). Theorem B proves the bound \(D_{\min}\le p+r-c\). These constructions complete the exact cases.

For instance \((p,r)=(4,6)\) gives minimum dimension eight, \((4,8)\) gives eight again, and \((5,10)\) gives fourteen even though the larger endpoint codimension is ten. All these pairs are available in the unperturbed beta family, hence on the microscopic models constructed at the end of Theorem I. Each has maximum scalar differential rank one and a reached counting exponent \(N_H(E)\asymp E^{1/2}\).

## Equal codimensions, surfaces and circles

For \(p=r=k\ge3\) the minimum is \(k\) when \(c_-=c_+\), and \(k+1\) otherwise. At dimension \(k\) both ends are points with common sphere \(S^{k-1}\). At dimension \(k+1\) the product \(S^{k-1}\times S^1\) gives a common bundle. For \(p=1<r\) and \(r\ge3\) the minimum is \(r\) by the free involution construction. For \(p=r=1\), two free reflection caps on a small circle give dimension two. Dimension one never gives the complete two-dimensional band in this problem, since every positive eigenvalue on a closed connected circle has multiplicity two.

When \(r=2\), dimension three always works. The following test decides dimension two. If both ends are points the coefficients \(c_\pm\) must agree. With one or two point ends put
\[
                          R(s)=w(s)/c_{\rm point}.
\]
On the regular region the only possible metric up to choice of angular origin and orientation is \(ds^2+R(s)^2d\theta^2\), with \(\theta\) of period \(2\pi\). At any point end use the smooth polar filling. At a rank-one end use the free reflection cap with \(\theta\mapsto\theta+\pi\).

To prove the necessity here, the full cutoff makes \(f\) a simple first positive eigenfunction. Both sign sets are connected by the first-eigenfunction nodal domain bound. A codimension-two end is therefore one point, since each point has its own connected component of its sign set, by the regular flow product. Thus \(N\) is a circle. Flow coordinates have no cross terms, and the scalar Laplacian equation forces the logarithmic derivative of the slice length density to be \(w'/w\) pointwise. Reparametrize the angle once by its fixed normalized length density. The point coefficient fixes the scale in \(R\). A rank-one end identifies the two unit normal directions of its normal line bundle by a free involution of the circle preserving its limiting metric, necessarily the antipodal translation. This proves the claim. The converse construction is smooth by the even endpoint expansions.

It remains to test the lowest angular energies on that explicit metric. For integer \(l\ge1\) let \(\gamma_l\) be the infimum of
\[
             \frac{\int_0^L (|u'|^2+l^2 |u|^2/R^2)\,w\,ds}
                  {\int_0^L |u|^2 w\,ds}
\]
over nonzero smooth coefficients of \(u(s)e^{il\theta}\) extending smoothly over the caps. At a point they are \(t^l\) times a smooth function of \(t^2\). At a reflection cap they extend evenly for even \(l\), oddly for odd \(l\). Fourier decomposition and compactness give the necessary and sufficient gap condition \(\min(\gamma_1,\gamma_2)>\Lambda\). Indeed for \(l\ge3\) one can lower \(l\) by two, retaining every admissible test function and decreasing the energy. This settles the remaining dimensions for the complete cutoff.
