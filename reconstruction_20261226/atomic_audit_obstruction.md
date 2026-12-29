# Four insertions can force a macroscopic jump on a smooth four-torus

26 December 2026. The distinction between the static realization in [Theorem U](bounded_degree.md) and arbitrary finite delay protocols in [Theorem UA](atomic_audit_protocols.md) is substantive. A closed smooth metric can require a jump of uniformly positive length at **every** positive step, even when the full retained band embeds the manifold. The obstruction has a formulation solely in terms of the band norm and the microscopic matrix. It does not assume a map of the sites into the manifold.

## 1. A metric with three controlled fiber amplitudes

Use coordinates \(x,y,z,s\) of period \(2\pi\). Choose nonzero nonnegative smooth functions \(a,b\) of \(x\) supported in two disjoint closed arcs of positive separation. Choose a smooth function \(c\) equal to 1 on a neighborhood of \(\operatorname{supp}a\) and 0 on a neighborhood of \(\operatorname{supp}b\), with \(0\le c\le1\). Fix a sufficiently small **positive** number \(\epsilon\), and put
\[
        u=1+\epsilon a,\qquad v=1+\epsilon b,\qquad w=1+\epsilon c .
\]
Smallness ensures that the three functions
\[
       A=1+u''/u,\qquad B=1+v''/v,\qquad C=1+w''/w
\]
all lie in \([3/4,5/4]\). Set \(D_0=1/4\) and take the inverse metric in the indicated coordinate order to be
\[
 g^{-1}=1\ \oplus\
 \begin{pmatrix}
        A&\sqrt{AB-D_0/C}&0\\
        \sqrt{AB-D_0/C}&B&0\\
        0&0&C
 \end{pmatrix}.
\]
The radicand is positive since \(ABC>D_0\). The upper two-by-two fiber block has determinant \(D_0/C>0\). Thus the metric is smooth positive definite with constant determinant \(1/D_0\), and normalized volume is the uniform coordinate measure. The positive Laplacian is
\[
  \Delta=-\partial_x^2-A\partial_y^2-B\partial_z^2-C\partial_s^2
                     -2\sqrt{AB-D_0/C}\,\partial_y\partial_z .
\]
No first-order terms occur: the \(x\)-row of the inverse metric is constant and its other rows depend only on \(x\).

Define the complex functions
\[
 U=u e^{iy},\quad V=v e^{iz},\quad W=w e^{is},\quad
 T=U W,\quad S=V W.
\]
Their real and imaginary parts are used as real probes. The functions \(U,V,W,e^{ix}\) have eigenvalue 1. Both \(T,S\) have eigenvalue 2. For instance the second derivative of \(uw\) has cross term \(2u'w'\), identically zero because \(w\) is constant wherever \(u'\ne0\). The only mixed derivative in the Laplacian vanishes on \(T\), so
\[
                \Delta T=(2uw-2u'w')e^{i(y+s)}=2T .
\]
The argument for \(S\) uses \(v'w'=0\). Retain the **entire** real spectral space \(\mathcal B\) through \(\Lambda=2\), including all additional modes and multiplicities. Its coordinate map embeds the torus, since \(e^{ix}\) determines \(x\) and the other three nonvanishing complex functions determine the remaining angles. This also gives immersion by differentiating the arguments locally.

## 2. The fourth-order obstruction

Let \(p=|U|^2-1,\ q=|V|^2-1,\ R=|W|^2\), and put \(\alpha=(1+\epsilon)^2,\ \beta=1\). Then \(p,q\) are nonnegative and nonzero, supported on separated sets. The static **quadratic** identities in the retained functions are
\[
 T-UW=0,\quad S-VW=0,\quad
 |T|^2-\alpha|U|^2-|W|^2+\alpha=0,\quad
 |S|^2-\beta|V|^2-|W|^2+\beta=0 .
\tag{O1}
\]
Together they enforce \(p(R-\alpha)=0\) and \(q(R-\beta)=0\). The extra eigenfunctions \(T,S\) make these implications accessible to the **fourth** tensor, despite the factored expressions having degree four. Each identity in (O1) has squared norm determined by moments through order four.

**Theorem UO.** Fix any \(\tau>0\). Suppose a positive-mass stochastic model has a unital real isometric identification of the retained band, preserving all the static moments through four and the four-factor tensor with a single central unit wait and zero outer gaps. Then some positive transition \(i\to j\) satisfies
\[
       \|\operatorname{ev}_i-\operatorname{ev}_j\|_{\mathcal B^*}
                   \ \ge\ \epsilon/\|W\|_{L^2(\mu)}  >0 .
\tag{O2}
\]
Here evaluation is that of the transported band, and the dual norm is the supremum over its real unit ball. It is intrinsic under every admissible identification. The lower bound is independent of \(\tau\), the number of sites, the masses and the omitted spectrum.

**Proof.** Extend the real identification complex linearly, preserving conjugation. Positive masses and the four squared norms force (O1) at every individual site. Thus \(p_i\ne0\) implies \(|W_i|=1+\epsilon\), and \(q_j\ne0\) implies \(|W_j|=1\). No positivity of the **transported** \(p,q\) is needed. The continuum heat kernel is strictly positive on the connected manifold. Consequently
\[
                 0<\langle p,H_\tau q\rangle
                        =\sum_{i,j}\pi_i P_{ij}p_i q_j ,
\]
where \(\pi_i\) are the site masses. The equality is a linear combination of the specified tensors, padding with constants as necessary. Some positive edge therefore joins \(p_i\ne0\) to \(q_j\ne0\), so \(|W_i-W_j|\ge\epsilon\). Applying the real dual norm bound to the two components of \(W\) gives (O2). \(\square\)

**Geometric consequence.** If band transport is evaluation on actual points of this manifold, such an edge must join the supports of \(a,b\), and its geodesic length is at least the distance of the two arcs on the \(x\)-circle since \(g_{xx}=1\) with no cross terms. More generally, if a family of microscopic metrics satisfies
\[
       \|\operatorname{ev}_i-\operatorname{ev}_j\|_{\mathcal B^*}
                           \le L\,d_{\rm micro}(i,j)
\]
along edges with a fixed \(L\), then some jump has length at least \(\epsilon/(L\|W\|_2)\). In particular no uniform \(C\sqrt\tau\) upper jump bound is possible at all sufficiently small positive steps in either class. A bare graph metric with no relation at all to the retained observables does not follow from (O2).

The same argument yields a general finite-data lower bound. In the abstract fourth-moment quadratic locus \(Z_2\subset\mathcal B^*\), let \(S_f=\{z\in Z_2:f(z)\ne0\}\) for any real polynomial \(f\) of degree at most two in the band functions. For an observed central gap \(n\ge1\),
\[
 \max_{P_{ij}>0}\|\operatorname{ev}_i-\operatorname{ev}_j\|_{\mathcal B^*}
 \ \ge\
 \sup_{\langle f,P^n g\rangle\ne0}\frac{\operatorname{dist}(S_f,S_g)}{n}.
\]
In this formula the pairing on the right is taken from the observed tensor, and the supremum ranges over the stated polynomials. Indeed there must exist a positive path of \(n\) jumps from one nonzero set to the other, and the triangle inequality applies. This bound does not require that the entire locus be a smooth manifold. In the example the two separated levels of \(|W|\) make it strictly positive. The two sets can have intersecting closures in other examples, in which case that pair supplies no positive bound.

The insertion count is sharp for this type of geometric obstruction. Through three insertions every wait pattern on a reversible system is determined by the band action, the inner product and the cubic tensor, by pairing the two outside factors after their propagations against the middle multiplier. Theorem U realizes these for all waits with bounded degree and jumps \(O(\sqrt\tau)\) on every smooth closed manifold. For the metric above the stronger exact finite protocol still has some finite model at each step by [Theorem A](time_moments.md). It is short-range locality that fails.

## 3. An intrinsic cost even without a microscopic distance

Add only the two-time moments needed for \(\mathbb E|W(X_\tau)-W(X_0)|^{2k}\) for an integer \(k\ge1\), with zero gaps at each time and one unit wait between times. These are observed tensors through order \(2k\). In the continuum,
\[
       \int\!\!\int |W(x)-W(y)|^{2k} p_\tau(x,y)\,d\mu(y)d\mu(x)
                                  \le C_k \tau^k
\tag{O3}
\]
for all sufficiently small positive \(\tau\). Indeed \(W\) has bounded gradient. Use the Gaussian upper estimate in [U](bounded_degree.md) inside a fixed normal ball and integrate \(r^{2k+d-1}e^{-r^2/(5\tau)}\tau^{-d/2}\) there. The complement is exponentially small. The integrand on the finite model is nonnegative, so the total stationary flow over **all** edges with \(|W_i-W_j|\ge\epsilon\) is at most \(C_k\tau^k/\epsilon^{2k}\). At least one such edge is necessary by UO.

In particular the six-insertion extension \(k=3\) precludes, simultaneously, comparable masses \(\pi_i\ge c/N\), a uniform positive lower bound on all nonzero transition probabilities, and \(N\le C\tau^{-2}\). More generally those mass and transition lower bounds alone force \(N\ge c_k\tau^{-k}\). If a model has \(N\le C\tau^{-2}\) and comparable masses, one of the required positive jump probabilities is at most \(C_k'\tau^{k-2}\). No assumptions about site locations, Lipschitz constants, microscopic dimension or a correspondence of underlying systems enter this tradeoff. It is conditional on the stated probability bounds, and bounded degree alone does not supply them.

For a fixed finite protocol this distinguishes the analytic-metric construction in [UA and UC](atomic_audit_clouds.md), where quasi-uniform samples at scale \(\sqrt\tau\) have masses comparable to \(\tau^{d/2}\) and the uncut half-step graph has every positive entry bounded below uniformly. Its square retains such a bound since each positive entry has at least one positive two-step path. The example also shows why one cannot automatically assume uniform jet independence for products on a smooth manifold: \(p\) and \(q\) are nonzero product polynomials vanishing on open sets.

## 4. Strictly positive waits and invertible local steps

For a reversible finite transition **injective on the span of products of two retained band functions**, no zero waits are needed for UO. It suffices to know the two four-insertion patterns \((1,2,1)\) and \((1,1,1)\), including all arguments from the retained band and the band action. Indeed each outer propagation can be undone by substituting the inverse band action in the outer argument, which is possible since the heat multipliers there are nonzero. This recovers
\[
                  \langle f_1f_2,P^j(f_3f_4)\rangle\quad(j=1,2).
\]
For any quadratic \(h\) in (O1), the pattern with central gap 2 gives \(\|Ph\|^2=0\) by reversibility. Injectivity on the product space gives \(h=0\). The central gap 1 gives the strictly positive pairing used in UO. Without injectivity, the inference from \(Ph=0\) to a sitewise identity would require a separate argument. In the geometric subclass that uses the actual evaluations on the torus, (O1) already holds everywhere. There the **single strictly positive pattern \((1,1,1)\)** suffices to force a long jump, even if the transition has a kernel.

This injectivity is compatible with the constructive results. In [U](bounded_degree.md), [UA](atomic_audit_protocols.md) and [UC](atomic_audit_clouds.md) one can require the final transition to be positive **definite** as an operator, retaining the same statements about locality, support and exactness. Here are details.

For small steps let \(Q\) be the symmetric-in-\(L^2(w)\) half-step after localization, and \(T\) the span of the prescribed input evaluations \(\Phi\) on the sites. The compression of \(Q\) to \(T\) is strictly positive definite: it has the continuous form \(\langle u,H_tu\rangle\) by the exact input-output action and global integration rule. Cover the manifold by vertex balls of radius \(l/4\) centered on a maximal \(l/16\)-separated set, \(l=\sqrt t\). Join centers at distances at most \(l/4\). This graph is connected and every joined pair of balls shares a ball of radius \(l/10\). The restriction of \(\Phi\) to each vertex ball and each of those intersections has full column rank by the local Gram estimate in U or UA.

On the sites inside a vertex ball form the weighted orthogonal projector onto the complement of the restricted input columns, extending by zero off the ball. Sum these operators to obtain \(R\). Then \(R\ge0\), \(R\Phi=0\), and \(\ker R=T\). Indeed any vector in the kernel is a linear combination of the inputs on each ball, and the coefficients agree on neighboring balls by the full-rank overlaps. Its entries vanish for site pairs farther apart than \(l/2\), where no modification is needed. The polynomial \(\det(Q+\eta R)\) is nonzero as a polynomial in \(\eta\), since its top coefficient at degree \(\dim T^\perp\) is the product of the determinants of \(R|_{T^\perp}\) and the compression of \(Q\) to \(T\). Take a sufficiently small positive \(\eta\) outside its finite zero set. All prescribed input actions, including the constant, are unchanged. All formerly positive entries stay positive and may be kept within a factor of two of their former values. Only pairs already positive were changed, and the strict omitted spectral bound persists. Squaring this invertible half-step gives the claimed positive definite transition. This perturbation can depend on the step and the cloud, with no uniform lower bound on the least eigenvalue asserted.

For larger times the dense transition in U or UA has positive semidefinite form and strictly positive compression to its prescribed full-step input space by the same exactness. Add a sufficiently small positive multiple of the weighted orthogonal projector onto the complement of the input space. This makes the form positive definite while preserving the input action, strict entries and omitted spectral exclusion. This completes the stated strengthening.

## 5. An arbitrary power penalty with only one delayed fourth tensor

Here is a variant keeping the highest delayed order at four and the static order at six, even when the desired power in the flow bound is arbitrarily large. It increases the complete cutoff in a controlled way. The same modified smooth metric works for every such cutoff.

Fix \(0<\delta<1/4\). Place the two bumps \(a,b\) in arcs where \(\cos x>2\delta\) and \(-\cos x>2\delta\), respectively. Keep \(u,v\) as before but now choose a positive smooth amplitude \(w\) with
\[
        w^2=\cos x-\delta\text{ near }\operatorname{supp}a,\qquad
        w^2=-\cos x-\delta\text{ near }\operatorname{supp}b .
\]
For example interpolate these positive expressions with 1 by disjoint smooth cutoffs before taking the positive square root. Keep \(A,B\) as before and take \(C=\lambda+w''/w\), with constant \(\lambda>1+\|w''/w\|_\infty\). Put
\[
        D_1=\frac{u'w'}{uw},\qquad D_2=\frac{v'w'}{vw},\qquad
        F=\frac{D_1D_2}{C}+
        \sqrt{(A-D_1^2/C)(B-D_2^2/C)-D_0/C},
\]
and replace the inverse fiber metric by
\[
     \begin{pmatrix}
              A&F&D_1\\ F&B&D_2\\D_1&D_2&C
     \end{pmatrix}.
\]
For sufficiently small positive bump size, \(A,B\) are near 1, \(D_1,D_2\) near 0 and \(C\ge1\), so the radicand is positive. The Schur complement of \(C\) is positive definite with determinant \(D_0/C\), hence the total determinant is still the positive constant \(D_0=1/4\). The two new mixed derivatives cancel exactly the cross terms in the eigenfunction equations for \(T,S\), because \(-2\partial_y\partial_s T=2T\) and \(-2\partial_z\partial_s S=2S\). Thus \(U,V\) have eigenvalue 1, \(W\) has eigenvalue \(\lambda\), and \(T,S\) have eigenvalue \(1+\lambda\). The base characters \(X_j=e^{ijx}\) have eigenvalues \(j^2\).

Choose any integer \(k\ge1\) and retain the entire band through \(\Lambda_k=\max(k^2,1+\lambda)\). Require the band action, static tensors through order six, and the single delayed fourth pattern \((1,1,1)\). As in Section 4 this supplies the positive central pairing of \(p,q\). The static identities
\[
 \begin{split}
 |T|^2-|W|^2-(\operatorname{Re}X_1-\delta)(|U|^2-1)&=0,\\
 |S|^2-|W|^2-(-\operatorname{Re}X_1-\delta)(|V|^2-1)&=0
 \end{split}
\]
are cubic in the observed functions. Their squared norms, together with \(T=UW,\ S=VW,\ |X_1|^2=1,\ X_j=X_1X_{j-1}\) for \(2\le j\le k\), enforce them pointwise on the sites. Therefore \(p_i\ne0\) implies \(\operatorname{Re}X_1(i)\ge\delta\), and \(q_j\ne0\) implies \(\operatorname{Re}X_1(j)\le-\delta\). A positive edge between those two sets is required. On it the distance of the two complex unit coordinates is at least \(2\delta\).

Write \(X_1(i)=e^{i\theta_i}\). The nonnegative trigonometric polynomial \((1-\cos(\theta_i-\theta_j))^k\) involves frequencies only through \(k\). Its stationary expectation is fixed by just the band action and the inner product, because each frequency pairing is
\[
                  \langle X_a,PX_a\rangle=e^{-a^2\tau}
                          \quad(0\le a\le k)
\]
with the Hermitian convention. By the scalar Gaussian characteristic function this expectation is
\[
         \mathbb E(1-\cos(\sqrt{2\tau}\,G))^k
                        \le (2k-1)!!\,\tau^k,\qquad G\sim N(0,1).
\]
On each required crossing edge the integrand is at least \((2\delta^2)^k\). Hence the combined stationary mass of all crossing edges is positive but at most
\[
                     \frac{(2k-1)!!}{(2\delta^2)^k}\,\tau^k.
\]
Under uniform lower bounds \(\pi_i\ge c/N\) and \(P_{ij}\ge c'\) on positive edges, one obtains \(N\ge cc'(2\delta^2)^k\tau^{-k}/(2k-1)!!\). The exponent can be prescribed before fixing the band. This is a conditional transition-probability obstruction, with no assumption of a microscopic metric or an evaluation dictionary.
