# Checking the rank gap and extending the homogeneous rescue to six

This note reviews [RH1 and RHL](review-horizontal-actions.md). The rank-five example and the proof through rank four check out, with the distinction between horizontal and reached phase points kept intact. There is a stronger conclusion. **Under the full reached-phase hypothesis PH, the drift test holds for every complete band of gradient rank at most six on a compact connected homogeneous space.** A finite moment certificate below tests the drift without PH. In the displayed rank-five example four readings already detect it.

## 1. The six-dimensional example

Use \(M=SO(4)/\langle h\rangle\), \(h=\operatorname{diag}(1,-1,-1,1)\), and the fields and parameters of (RH1). The chosen fields are orthonormal for \(-\operatorname{tr}(UV)/2\) before the perturbation. In the quaternion covering the squared norm of \(L_u-R_v\) is \(2(|u|^2+|v|^2)\), since the left and right imaginary multiplications have zero trace pairing. The bidegree \((1,1)\) has energy three, and every nonconstant mode outside it that descends to \(SO(4)\) has energy at least four. Right \(h\)-invariance retains the first and fourth columns. On those columns the mixed operator vanishes. The additional energies are respectively \(\tau\) and \(\kappa\), with
\[
         3+\kappa<3+\tau<4(1-\delta)
\]
at the stated parameters. The lower bound on the other blocks follows by the mixed-term inequality and commutation with the reference Casimir. This verifies that the four coordinates \(r=r_4\) alone are a complete first positive band, with measured differential rank three.

The gradient pairing yields
\[
               \kappa Q_{ij}=\Gamma(r_i,r_j)-\delta_{ij}+r_i r_j,
                 \qquad Q=r_3r_3^\top ,
\]
where \(r_i\) here means the \(i\)-th scalar entry of \(r\). The cometric mixed term makes no contribution between any two functions invariant under right rotations of columns one and two. The remaining horizontal pairings preserve that invariance and right \(h\)-invariance. The unit fourth column and the line of the third have dimensions three and two and give an immersed quotient, proving \(e=5\) everywhere.

On the annihilator \(p_{12}=0\) the Hamiltonian correction to the reference \(H_0\) acts by \(\delta p_{13}X_{p_{12}}\). This is a vertical rotation in the phase bundle, commuting with the unperturbed flow as an action, though its coefficient can vary. One may integrate that coefficient along the perturbed orbit to undo the vertical rotation. The projected motion is the \(H_0\) motion. Matrix entries along it are finite sums of real-frequency exponentials by the commuting Casimir and \(34\)-rotation formulas. Products of these entries retain that property. Thus every gradient expression satisfies the horizontal finite-frequency test.

With the stated field signs \([X_{12},X_{13}]=X_{23}\), \(X_{23}r_3=-r_2\), and \(X_{34}^2 Q=2(rr^\top-Q)\). Direct differentiation gives \(CQ=8Q-2I\), so
\[
           R=(L-8-2\kappa)Q+2I+2\kappa rr^\top
                 =\delta(r_2r_3^\top+r_3r_2^\top),             \tag{RG1}
\]
where \(r_2,r_3\) on the right denote the original columns. Averaging the right side on the hidden circle gives zero. Its squared Frobenius norm is the positive constant \(2\delta^2=1/512\). Thus the drift failure is genuine. The pair \(Q,R\) determines the second and third columns with simultaneous sign ambiguity only, and orientation then determines the first. This is the prescribed quotient by \(h\), with smooth local reconstruction. In the heat-word representation \(Q\) costs two readings by the double commutator and \(LQ\) still costs two as a vector. Consequently
\[
                       \sum_{i,j}\langle R_{ij},R_{ij}\rangle
\]
is a four-reading test, with only finitely many positive gaps needed by §4 below. Within the family with the same \(\kappa,\tau\) it distinguishes zero from nonzero \(\delta\) independently of the sign.

The full-reach step in the original proof is also needed. On a sign chart the first harmonics of \(X_{13}b\) are obtained by the two independent horizontal differentials tilting the third column into the first two. The mixed commutator acting on mode \(n\) gives the raising coefficient \(-i\delta(2n+1)\) times that first harmonic. The block-diagonal commutator preserves the local mode, and the lower mode has already been reached. Compact basic cutoffs allow the induction on smaller boxes, with the two first modes initialized independently and their conjugates present. This proves Hilbert-space density, not just separation. On the \(SO(3)\) subgroup the given cross-product identification has \(\dot p=p\times Dp\). The constraint \(\tau p_3=2\delta p_2\) is invariant and gives \(\dot p_1=\delta(1-p_1^2)\), \(\dot p_3=-\delta p_1p_3\). Hence \(p_3^2\) decays to zero forward from a positive value. The conserved spatial vector \(v=gp\) gives \(v^\top Qv=p_3^2\) along the trajectory. This cannot be a finite real-frequency sum by its mean square. Thus the example fails full PH and cannot contradict the rescue theorem.


## 2. The rank-four argument

Keep the notation of RHL. Use an adjoint-invariant scalar product on \(\mathfrak g\), and \(\mathfrak h=\operatorname{Lie}\Xi\subset\mathfrak k=\operatorname{Lie}K\subset\mathfrak k_0=\operatorname{Lie}K_0\). Here \(K_0\) stabilizes all original measured functions on the right and \(K\) stabilizes the whole gradient algebra. Write \(\mathfrak p=\mathfrak k^\perp\), \(\mathfrak v=\mathfrak k_0\ominus\mathfrak k\), \(e_0=\dim G/K_0,\ e=\dim G/K\). As in RHL require the measured span stable by left translations and \(L\). With mixed block \(W:\mathfrak k\to\mathfrak p\), zero on \(\mathfrak h\), put \(Z=\sum_a[A_a,W A_a]\) for an orthonormal basis of \(\mathfrak k\). The two conclusions used here are
\[
      Z\in\mathfrak v,\qquad
      Z\perp\mathfrak p_{\rm ab},\qquad
      \mathfrak p_{\rm ab}=\mathfrak p^{[\mathfrak k,\mathfrak k]} .
                                                        \tag{RG2}
\]

For the first, the horizontal compression is right \(K\)-invariant. Hence \(X_Z f=L_0 f-Lf\) is basic for every measured \(f\). Its right \(K^0\)-average is zero since averaging replaces \(Z\) by its invariant projection, and each bracket in \(Z\) is orthogonal to all invariant vectors. Thus \(X_Z f=0\). This argument uses the full measured-span stability and not just the measurement of some vectors in a band. It is independent of PH.

For the second I checked the extension of the character argument to nonabelian \(K^0\). Its scope is exactly the character summands, which exhaust \(\mathfrak p_{\rm ab}\). In the projection of \(Z\), brackets from the derived algebra are orthogonal to every such summand by skewness. The character covector \(\alpha^\sharp\) is central. The mixed commutator on a projected character \(n\alpha\) gives \(-i(2n+1)c_j\) on \((n+1)\alpha\), since differentiation of the coefficient contributes \(i\alpha\) and differentiation of the input contributes \(2in\alpha\). Projection by fiberwise left translations is legitimate by the reached basic module. In the diagonal block it is the **commutator on basic functions** that preserves a one-dimensional character, by equivariant horizontal transport. A right-invariant vertical metric on every component is unnecessary. On a component carrying a nonzero coefficient, the conjugate character annihilates \(\mathfrak h\), and choosing a component of maximal modulus gives positive packet mass without a reached angular cutoff. Weight projection in the abelianized representation commutes with the horizontal metric block \(B\).

For the equilibrium \(p_0=J_\alpha V\) of §6.2 there, \(\alpha(W^\top p_0)=0\) by orthogonal eigenspace splitting. Hence \(W^\top p_0\) commutes with \(p_0\). In the linearized vertical equation the additional bracket term \(\langle[A,U],W^\top p_0\rangle\) vanishes on the central line \(U\in\mathbb R\alpha^\sharp\), leaving \(U(t)=e^{-t|V|^2}\alpha^\sharp\). Pair the differentiated spatial momentum with \(\alpha^\sharp\). The displacement it forces is horizontal since \([p_0,\alpha^\sharp]\in\mathfrak p\). A finite family of translated gradient expressions controls this horizontal norm by compactness and full base rank. Under PH the uniform finite frequency counts along the reached variation force polynomially bounded first variations by the bounded-degree annihilator argument of §4.3 there. This excludes the exponential growth backwards. These steps verify the second part of (RG2) under the stated **full** PH premise. The original rescue for \(e-e_0\le2\) follows because a connected orthogonal action in at most two dimensions kills the derived algebra.

## 3. Removing an ineffective ideal

**Proposition.** Under the assumptions of RHL, (PAH4) holds whenever \(e_0\le3\), independently of \(e-e_0\). In combination with RHL it therefore holds whenever \(e\le6\). More generally any failure requires \(e_0\ge4\), \(e-e_0\ge3\), and a nonabelian subalgebra acting nontrivially on a complementary space of dimension at least three inside the effective measured isotropy.

**Proof.** Put \(\mathfrak p_0=\mathfrak k_0^\perp\) and
\[
        \mathfrak n=\ker\big(\mathfrak k_0
                          \xrightarrow{\operatorname{ad}|_{\mathfrak p_0}}
                                   \mathfrak{so}(\mathfrak p_0)\big).
\]
The kernel is an ideal of \(\mathfrak k_0\) and centralizes \(\mathfrak p_0\), so it is an ideal of \(\mathfrak g\). Its connected subgroup is normal in the connected transitive group \(G\). Since it acts trivially on the measured quotient on the right, normality makes all measured functions invariant under its **left** action. The metric is left invariant, so every gradient expression remains invariant under the same left action. Normality again implies right invariance. Hence
\[
              \mathfrak n\subseteq\mathfrak k,\qquad
              \mathfrak k/\mathfrak n
                  \subseteq\mathfrak k_0/\mathfrak n
                  \subseteq\mathfrak{so}(e_0).
\]
No closed-subgroup assumption on the connected subgroup of the ideal is needed. Moreover \(\mathfrak n\) centralizes \(\mathfrak v\), since \([\mathfrak n,\mathfrak v]\subseteq\mathfrak n\) by the ideal property and \([\mathfrak k,\mathfrak v]\subseteq\mathfrak v\) by invariance of the orthogonal complement. Thus if \(\mathfrak k/\mathfrak n\) is abelian then \(\mathfrak v\subseteq\mathfrak p_{\rm ab}\). The two parts of (RG2) force \(Z=0\).

For \(e_0\le3\) every proper subalgebra of \(\mathfrak{so}(e_0)\) is abelian, since two independent vectors of \(\mathfrak{so}(3)\) generate the third by the cross product. If the effective measured isotropy is the whole of \(\mathfrak{so}(3)\) and its subalgebra is nonabelian, then the two must agree, giving \(\mathfrak v=0\). This proves the proposition. For \(e\le6\) either \(e_0\le3\) or \(e-e_0\le2\), as claimed.

**First remaining case.** If \(e=7\) and the argument has not already forced \(Z=0\), then \(e_0=4\), \(\dim\mathfrak v=3\), and the effective measured isotropy must have dimension at least \(3+3=6\). It is therefore \(\mathfrak{so}(4)\), and \(\mathfrak k/\mathfrak n\) is a three-dimensional nonabelian compact algebra, hence \(\mathfrak{so}(3)\). Indeed its invariant bracket three-form is a nonzero multiple of volume. In the two-factor decomposition \(\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)\), each projection of that subalgebra is zero or an isomorphism by simplicity. A single factor centralizes its complementary ideal, which would again give the rescue. The only remaining embedding is a graph of an isomorphism, up to conjugation the diagonal \(\mathfrak{so}(3)\). This is a necessary configuration, with no claim of a counterexample.


## 4. Finite test for the drift, without PH

On the same compact homogeneous spaces assume a finite measured family of finite spectral sums with left-translation-stable span. The following certificate is independent of the character argument. It uses the sampled positive heat time as metric unit and normalized Riemannian volume. Suppose the gradient rank \(e>0\) is known. Choose a list of gradient expressions \(u_1,\ldots,u_e\) independent on one patch, and put
\[
     A_{ij}=\Gamma(u_i,u_j),\qquad
     D=\det A,\qquad C=\operatorname{adj} A .
\]
Write \(w_i\) for the cost of \(u_i\), counting each mark once and adding costs under products or gradient pairings. Define the smooth **vectors**
\[
       T_j=D Lu_j+\sum_{a,b} C_{ab}\Gamma(u_b,A_{aj})
                           -\tfrac12\Gamma(u_j,D).              \tag{RG3}
\]
Then
\[
          \sum_{j=1}^e\|T_j\|_2^2=0
             \quad\Longleftrightarrow\quad Z=0
             \quad\Longleftrightarrow\quad\text{(PAH4)} .
\]
Indeed the metric on \(G/K\) is the homogeneous metric from the horizontal compression. Its Riemannian probability volume equals the projected volume by uniqueness of invariant probability. The omitted mixed part of \(L\) on basic functions is \(-X_Z\), while the diagonal part restricts to the base Laplacian by the compressed Dirichlet form and right invariance on basics. On a chart with coordinates \(u_i\), the base inverse metric is \(A\) and its volume density is proportional to \(D^{-1/2}\). Thus
\[
         L_0 u_j=-\sum_a\partial_a A_{aj}
                     +\frac1{2D}\Gamma(u_j,D),\qquad
         D\partial_a f=\sum_b C_{ab}\Gamma(u_b,f)
\]
where the final rule applies to any smooth base function on the patch. It follows that \(T_j=-D X_Zu_j\) wherever \(D>0\). If all \(T_j\) vanish, then \(X_Z\) is annihilated by a full coframe at a point and \(Z\in\mathfrak p\), giving \(Z=0\). Conversely for \(Z=0\) all residuals vanish on the chart and globally by analytic continuation. Indeed every expression involved is a finite spectral sum and real analytic in the homogeneous analytic structure. Finally (PAH4) is equivalent to vanishing drift here. If all the \(Lu_j\) are basic, then \(X_Zu_j\) are basic and average to zero along \(K^0\) by the same bracket calculation as in §2. The converse follows from \(L=L_0\) on basics.

The total scalar observation order needed is at most
\[
                          4\sum_i w_i+2\max_i w_i .
\]
Each vector in (RG3) costs \(2\sum_i w_i+w_j\) by counting cofactor entries. The multiplier of a generated expression is implemented using \(M_{\Gamma(f,g)}=[M_f,[L,M_g]]/2\). In particular \(D Lu_j\) uses \(Lu_j\) only as a vector, with no assumption that its multiplier is already identified. Positive-gap mixed moments give the squared norms by reversal and spectral calculus. The finite rectangle argument [F1 and F4](finiteband.md) applies to the finite alphabet without change. Through depth \(s=2\sum_i w_i+\max_i w_i\), let \(m_s\) count **distinct positive energies** in the reference word span. Gaps through \(2m_s+1\) suffice. Compact homogeneity gives the finite spectral closure by finite-dimensional translation modules. The test is reference-dependent. It does not need an input pairing of points, and it does not claim a metric-independent gap bound.

A chart-cost bound when only the ranks are specified follows by starting with \(e_0\) independent measured coordinates. If a current list has rank \(r<e\) on a box and all its gradient pairings factor locally through that list, then every originally measured function must also factor through it provided the list contains the full original local rank tuple. The chain rule would then factor the whole gradient algebra, contradicting rank \(e\). Thus one new pairing increases rank on a smaller box. Induction gives \(e_0\) costs one and further costs at most \(2,4,\ldots,2^{e-e_0}\). When \(e=e_0\) the drift is already zero by (RG2)'s first statement. At rank zero only constant marks occur on the connected homogeneous manifold.
