# Five insertions force a coupling of the geodesic flows

The one-sided compression of [the December 26 scalar result](../reconstruction_20261226/curved_scalar.md) forces a relation between entire unit-speed geodesic signals. This gives a dimension obstruction against diffuse higher-dimensional competitors and, in [the geometric continuation](smooth_rigidity.md), an integer volume law and a class of rigidity results beyond minimum volume. Nothing here changes the elementary scale, the observation times or the number of insertions.

## The induced joining

Let \(X,Y\) be closed connected smooth Riemannian manifolds of dimensions \(d,D\). Write \(\mu_Z\) for probability volume, \(S_Z=S^*Z\) for the unit cosphere identified with the unit tangent bundle, \(m_Z\) for Liouville probability, \(\Phi_Z^t\) for unit geodesic flow, and \(\pi_Z\) for the bundle projection. For an observable \(h\) on \(Z\), write \(h_t=h\circ\pi_Z\circ\Phi_Z^t\). Use positive Laplacians. Suppose \(f,g\) are real normalized eigenfunctions at a common energy \(\lambda>0\), and an isometry \(U:L^2(X,\mu_X)\to L^2(Y,\mu_Y)\) satisfies
\[
        \Delta_Y U=U\Delta_X,\qquad U^*M_g U=M_f .             \tag{J1}
\]
Intertwining is on the operator domain, so the range reduces the target Laplacian. The isometry need not be onto. It is produced by five insertions, without being supplied in advance, whenever the source square is cyclic and the fourth and fifth data are known at all strictly positive integer gaps of a fixed heat step. For eigenprobes the fourth data are the Gram matrix of the translates of \(f^2\), the fifth data the matrix elements of multiplication between those translates, after removing known outer factors. Injective heat and cyclicity make the positive translates total on the source. [Lemma 3 of the scalar result](../reconstruction_20261226/curved_scalar.md) gives (J1) even for equal-gap fourth and fifth data on an unbounded set, assuming unique source pair sums and the stated normalization of an initially arbitrary bounded target probe. In the data applications \(U1=1,\ Uf=g,\ Uf^2=g^2\) as well.

**Theorem J.** Under (J1) there is a probability \(\rho\) on \(S_X\times S_Y\), invariant under the simultaneous geodesic flows, with marginals \(m_X,\nu\), such that
\[
     \mathbf E_\rho[g_t(w)\mid z]=f_t(z)\qquad(t\in\mathbb R).
                                                               \tag{J2}
\]
Here \(z\in S_X,\ w\in S_Y\). The second marginal is a high-frequency average of the **visible** target eigenstates, defined precisely below. Every subsequential limit of these averages works. Necessarily \(D\ge d\), and in equal dimensions
\[
        \nu\le s\,m_Y,\qquad
        s=\frac{\operatorname{vol}Y}{\operatorname{vol}X}\ge1.   \tag{J3}
\]
If the geodesic flow of \(Y\) is ergodic for \(m_Y\) and \(D=d\), then \(\nu=m_Y\) for every such limit, whatever the volume ratio.

**Proof.** Complexify. Set \(\Pi_Z(R)={\bf1}_{[0,R]}(\sqrt{\Delta_Z})\), \(N_Z(R)=\operatorname{rank}\Pi_Z(R)\), and abbreviate \(\Pi=\Pi_X(R), N=N_X(R)\). The spectral count and ordinary Weyl law give \(N_Y(R)\ge N\), \(D\ge d\) and the lower volume bound in equal dimensions. For classical order-zero pseudodifferential operators \(A,B\) on \(X,Y\) with principal symbols \(a,b\), take
\[
  \omega_R(A,B)
       =N^{-1}\operatorname{Tr}_X(\Pi U^* B U\Pi A).
                                                               \tag{J4}
\]
The visible averages are \(\omega_R(I,B)=N^{-1}\sum_{j\le N}
\langle U\varphi_j,B U\varphi_j\rangle\) for an energy-ordered source eigenbasis, using the inner product linear in the second variable.

For clarity the microlocal inputs are the order-zero calculus modulo compact operators, Egorov's theorem for the half-wave group, and the averaged local Weyl law. See [Zelditch, equations (16), (43) and the proof of Proposition 3.3](https://sites.math.northwestern.edu/~zelditch/CDMNov22.pdf). In particular the operator-norm closure of the order-zero algebra modulo the compacts is \(C(S_Z)\) via the principal symbol, since the essential norm is the sup norm and smooth symbols are dense.

To see positivity of the **joint** limit, use the unit vector \(U\Pi/\sqrt N\) of the Hilbert space of Hilbert–Schmidt maps from source to target. The left action of \(B\) and the right action of \(A\) commute. The latter represents the opposite algebra. Equation (J4) is their product vector state. Take a weak-star limit along any sequence of cutoffs tending to infinity, passing to a subsequence if needed. The algebras are separable by the preceding symbol description. A compact on either side sends these unit vectors to norm \(o(1)\), first by the finite-rank estimate and then by norm approximation. The same holds on products of left and right actions applied to the vectors, since multiplication on either side of a compact preserves compactness. In the cyclic representation of the limit state, both actions thus factor through their commutative symbol algebras. Their joint spectral measure in the cyclic vector is the required probability \(\rho\), with
\[
         \lim\omega_R(A,B)=\int a(z)b(w)\,d\rho .
\]
One can start with a specified converging sequence of visible averages and refine it here.

The source marginal is \(m_X\) by the averaged local Weyl law. For a positive operator \(B\), \(U\Pi U^*\le\Pi_Y(R)\) implies
\[
   \omega_R(I,B)\le N^{-1}\operatorname{Tr}_Y(\Pi_Y(R)B).
\]
Apply this to \(B=C^*C\) and approximate continuous square roots on \(S_Y\) by smooth symbols. In equal dimensions \(N_Y(R)/N\to s\), giving (J3). The unit vector used above is fixed under \(S\mapsto e^{it\sqrt{\Delta_Y}} S e^{-it\sqrt{\Delta_X}}\). Egorov's theorem therefore gives simultaneous flow invariance, with the same time sign on both symbols. Ergodicity and (J3) force the invariant Radon–Nikodym derivative to be constant.

For \(B=M_g\), (J1) makes (J4) equal to \(N^{-1}\operatorname{Tr}(\Pi M_f\Pi A)\). Replacing the inner \(\Pi\) by the identity costs \(o(1)\). Indeed
\[
       N^{-1}\|(I-\Pi)M_f\Pi\|_{\rm HS}^2\longrightarrow0.
\]
For frequencies at most \((1-\epsilon)R\), the eigenvalue gap to the outside is at least \((2\epsilon-\epsilon^2)R^2\), while \(\|[\Delta_X,M_f]\varphi_j\|_2=O(1+R)\) by the product rule. This proves decay for the interior columns. The remaining fraction tends to \(1-(1-\epsilon)^d\) by Weyl, and the squared norm of each column is bounded by \(\|f\|_\infty^2\). Let \(\epsilon\) decrease to zero and use Hilbert–Schmidt Cauchy–Schwarz against \(A\Pi\). The local Weyl law now identifies
\[
       \int a(z)g_0(w)\,d\rho
         =\int a(z)f_0(z)\,dm_X .
\]
Flow invariance gives (J2). For a regular conditional law of \(w\) given \(z\), impose it first at rational times and use continuity for all times on a single conull set. This proves the theorem. \(\square\)

## Directional concentration and a precise equality case

Define \(L=M_g U-U M_f\). For a subsequence yielding \(\rho\),
\[
 \ell:=\lim_R N^{-1}\|L\Pi\|_{\rm HS}^2
      =\int g_0^2\,d\nu-1
      =\int (g_0-f_0)^2\,d\rho\ \ge0.                         \tag{J5}
\]
The first identity uses \(L^*L=U^* M_{g^2} U-M_{f^2}\), (J4) and the local Weyl law. The second uses (J2). In equal dimensions \(0\le\ell\le s-1\). If \(\ell=0\), invariance, countability and continuity give \(g_t(w)=f_t(z)\) for every real \(t\) throughout \(\operatorname{supp}\rho\). Vanishing of a normalized high-frequency average alone does not imply \(L=0\).

Every finite collection of times and time derivatives in (J2) satisfies the corresponding convex-order inequalities by conditional Jensen. Derivatives pass under the integral because the manifolds are compact and the flow is smooth. In particular put \(b_g(y,v)=|dg_y(v)|^2\). Then
\[
              \int b_g\,d\nu\ \ge\ \lambda/d,\qquad
              \int b_g\,dm_Y=\lambda/D .                      \tag{J6}
\]
Indeed the average of a squared linear form on a unit sphere is its squared norm divided by the ambient dimension, and the integrated gradient energy is \(\lambda\). Consequently if \(D>d\), every visible limit satisfies
\[
 \sup_{E\ {\rm Borel}}|\nu(E)-m_Y(E)|
       \ \ge\ \frac{\lambda}{\|\nabla g\|_\infty^2}
                            \left(\frac1d-\frac1D\right)>0.    \tag{J7}
\]
This uses \(0\le b_g\le\|\nabla g\|_\infty^2\) and the layer-cake identity. For \(d=4,D=5\) the numerator before division by the gradient bound is \(\lambda/20\). In particular a competitor for which every normalized Laplace eigenfunction sequence with energies tending to infinity equidistributes in phase space cannot have \(D>d\). Ordinary geodesic ergodicity by itself does not justify this assertion for a zero-density subsequence.

The inequalities are sharp in a relevant sense. For \(Y=X\times F\) with the product metric and \(F\) any closed connected positive-dimensional manifold, \(Uu=u\circ\pi_X,\ g=Uf\), all words agree. Here \(\ell=0\) and the visible covectors are horizontal. To see support directly, test the visible averages on \(\Delta_F(1+\Delta_Y)^{-1}\), which kills the visible space and has nonnegative principal symbol \(|\xi_F|^2\) on \(S_Y\). Thus a genuine higher-dimensional smooth realization can have zero leakage and a singular visible limit. A sufficiently small fixed fiber preserves completeness through a specified low band.

Theorem J uses high-energy spectral asymptotics of fixed smooth models as a proof device. Its hypotheses came from a single positive time step. It requests no shorter time gaps, geodesic measurements or varying discrete grids. The result imposes a necessary condition on smooth completions of the five-insertion data. It does not assign a geodesic flow to a discrete chain.
