# Projective half-density rigidity in every real dimension

This note checks [T, TR, TD and TM](transplant.md) and extends the rigidity step. We use the convention that a closed manifold is compact without boundary. No restriction on a competitor's dimension or topology is needed.

**Theorem TRm.** In TR take \(Y=\mathbb{RP}^{m-1}\) with its round probability measure, for any \(m\ge3\). Let \(D_A=Y_A+\operatorname{div}(Y_A)/2\) for the projective field of a trace-free real \(m\times m\) matrix. Let \(U\) act by \((-1)^j\) on degree \(2j\) spherical harmonics. Suppose the real unital isometric embedding \(J:L^2(Y)\to L^2(L)\) maps smooth functions to smooth functions on a closed smooth manifold with smooth positive probability density. Assume
\[
   \mathcal D_{Z_A}Jv=JD_Av,\qquad
   \mathcal D_Z=Z+\operatorname{div}(Z)/2
\]
for smooth fields linear in \(A\) and every smooth \(v\). Then on each connected component \(Jv=v\circ p\) or \(Jv=(Uv)\circ p\), for a smooth submersion \(p\) onto \(Y\). The alternatives are disjoint. They exhaust the possibilities even if the fields on \(L\) obey the Lie brackets only on the image of \(J\). No positivity of \(J\) is assumed.

For \(m=3\) the original matrix argument works, as checked below. For \(m\ge4\) the maximum of a fourth moment replaces the final differential argument. We first give the common reduction and prove the needed sharp inequality.

## 1. Reduction to a constrained matrix

Write \(P(z)=zz^\top\) for a unit vector representing the projective point, \(Q=JP\), \(C=Q-I/m\), \(F=\operatorname{tr}(C^2)\) and \(\alpha=(m-1)/m\). Then \(\operatorname{tr}Q=1\) and \(\int F=\alpha\). For skew \(K\), one has \(Z_KQ=[K,Q]\) and \(\operatorname{div}Z_K=0\). For symmetric trace-free \(S\), one has \(\operatorname{div}Z_S=-m\langle S,Q\rangle\), and the self-adjoint operator
\[
 B(S)=Z_SQ=SQ+QS-\frac{m+4}{2}J(\langle S,P\rangle P)
                        +\frac m2\langle S,Q\rangle Q
\]
extends by this formula to all symmetric matrices, killing \(I\). All matrix inner products are Frobenius inner products.

For an orthonormal basis of trace-free symmetric matrices \(S_a\) and the coordinate skew generators \(K_j\) with nonzero entries \(1,-1\), the source identity is
\[
   \sum_a D_{S_a}^2-\tfrac12\sum_j D_{K_j}^2
                 =-\frac{m(m-1)}4 I.
\]
Indeed the principal symbols cancel by \(\sum_a(w^\top S_a z)^2=|w|^2/2\) for \(w\perp z\). Formal symmetry removes any remaining first-order term. Rotation invariance and integration on the constant give the scalar. Transferring to \(Jv\) and subtracting the order-zero term using \(J1=1\) gives
\[
 \mathcal L Jv=0,\qquad
 \mathcal L=\sum_a Z_{S_a}^2-m\sum_a\langle S_a,Q\rangle Z_{S_a}
                         -\tfrac12\sum_j Z_{K_j}^2 .
\]
At a maximum of \(F\), the skew fields kill \(F\) identically, hence \(\mathcal LF\le0\). The product rule applied to the entries of \(C\) gives
\[
  \|B\|_{\rm HS}^2\le\tfrac12\sum_j|[K_j,Q]|^2=m F,\qquad B(C)=0 .
  \tag{D1}
\]
The second assertion follows by differentiation of \(F\) and self-adjointness. At this point \(F\ge\alpha>0\).

In an eigenbasis of \(Q\), write \(q_i=1/m+\sqrt F\,x_i\), with \(\sum x_i=0\) and \(\sum x_i^2=1\). Let \(D\) be the compression of \(B\) to diagonal matrices. It is symmetric and kills both the vector of ones and \(x\). For each unit symmetric off-diagonal basis vector \(E_{ij}\), direct substitution yields
\[
 \langle E_{ij},B(E_{ij})\rangle
       =q_i+q_j-mq_iq_j+2D_{ij}=1/m-mF x_i x_j+2D_{ij}.
\]
The fourth moment \(J(z_i^2z_j^2)\) cancels in this identity. Discarding only squared entries therefore gives
\[
 \|B\|_{\rm HS}^2-mF\ \ge\
 \|D\|^2+\sum_{i<j}(1/m-mF x_i x_j+2D_{ij})^2-mF .
 \tag{D2}
\]

## 2. A fourth-moment estimate with the two kernel constraints

Put \(u=m^{-1/2}\mathbf 1\), \(H=I-uu^\top-xx^\top\), \(\beta=1/[m(m-1)]\), \(\kappa=1-2/m+\beta\), and set
\[
 c=\sum x_i^3,\quad s=\sum x_i^4,\quad e=\kappa-s,\quad
 A=H\operatorname{diag}(x_i^2-\beta)H .
\]
On symmetric \(D=HDH\) define the norm
\[
     \mathcal N(D)^2=3\|D\|^2-2\sum_i D_{ii}^2
                    =\|D\|^2+4\sum_{i<j}D_{ij}^2 .
\]
Write \(\mathcal N^*\) for its dual under the trace pairing. The estimate we need is
\[
          e\ge0,\qquad \mathcal N^*(A)^2\le e/2,
          \quad\text{strict in the second inequality if }e>0.
          \tag{D3}
\]

**The fourth moment.** Use \(X=\operatorname{diag}(x_i)\) in the orthogonal splitting \(u,x,\operatorname{ran} H\). Its blocks are
\[
 X=\begin{pmatrix}
  0&1/\sqrt m&0\\ 1/\sqrt m&c&h^\top\\0&h&Y
 \end{pmatrix},
 \qquad \operatorname{tr}Y=-c .
\]
With \(Y_0\) the trace-free part of \(Y\), comparison of \(\|X\|^2=1\) and \(\|Xx\|^2=s\) gives
\[
 e=\frac{m-2}{m-1}\|Y_0\|^2+\frac{m-3}{m-1}\|h\|^2,\qquad
 c_*^2-c^2=e+\|h\|^2,\quad c_*=(m-2)\sqrt\beta .
 \tag{D4}
\]
For \(m\ge4\), equality \(e=0\) forces \(h=0\). Thus \(x_i^2=1/m+cx_i\) for every \(i\). Since \(c=\pm c_*\), the roots and their multiplicities give, up to permutation and overall sign, \(x=(\sqrt\alpha,-\sqrt\beta,\ldots,-\sqrt\beta)\).

**First bound for the dual norm.** Direct expansion gives
\[
 \operatorname{tr}A=e,\qquad
 \|A\|^2=e(s-\beta)-2\|H(x_i^3)_i\|^2.
 \tag{D5}
\]
For the second formula, writing \(S=HX^2H\) gives
\(\operatorname{tr} S^2=(1-2/m)s-2\sum x_i^6+1/m^2+2c^2/m+s^2\).
Subtract \(\beta H\) and use \(\|H(x_i^3)_i\|^2=\sum x_i^6-s^2-c^2/m\).

On all symmetric matrices annihilating \(u\),
\[
  \sum_i D_{ii}^2\le (1-2/m)\|D\|^2+\frac{1}{m(m-1)}(\operatorname{tr}D)^2 .
  \tag{D6}
\]
To see this, split off the multiple of \(I-uu^\top\). For a trace-free remainder, test its diagonal against unit zero-sum vectors \(b\). The squared norm of \((I-uu^\top)\operatorname{diag}(b)(I-uu^\top)\) is \(1-2/m\). The scalar part gives equality in (D6). Hence \(\mathcal N(D)^2\ge (1+2/m)\|D\|^2\). On \(D=HDH\) we can retain the stronger bound \((1+4/m)\|D\|^2-2\beta(\operatorname{tr}D)^2\), whose two eigenvalues are \(a=1+4/m\) off \(H\) and \(a-2\beta(m-2)>1\) along \(H\). Dualizing this quadratic bound and using (D5) gives
\[
 \mathcal N^*(A)^2\le
 \frac1a\left(\|A\|^2+\frac{2\beta e^2}{a-2\beta(m-2)}\right)
 \le \frac ea\left(1-2/m-(1-2\beta)e\right).
 \tag{D7}
\]
This proves (D3) for \(3\le m\le8\). In every dimension it also suffices to have \(s<1/2+1/m+\beta\), by the simpler bound with \(1+2/m\) and (D5).

**Second bound for the dual norm.** Suppose \(m\ge9\), \(s\ge1/2+1/m+\beta\), and \(e>0\). Replace \(x\) by \(-x\) if needed so \(c\ge0\). Since \(D=DH\), the squared norm of row \(i\) is at least \(D_{ii}^2/(\alpha-x_i^2)\) by Cauchy–Schwarz. A vanishing denominator forces a zero row and can be omitted. Subtracting the two diagonal terms in \(\mathcal N^2\) gives
\[
 \mathcal N^*(A)^2\le \sum_i
   (x_i^2-\beta)^2\frac{\alpha-x_i^2}{1+2/m+2x_i^2}
 <\frac13\sum_i(x_i+\sqrt\beta)^2(\alpha-x_i^2)
 =\frac{e+2\sqrt\beta(c_*-c)}3 .
 \tag{D8}
\]
Indeed \(3(x_i-\sqrt\beta)^2<1+2/m+2x_i^2\). For \(x_i\ge0\) use \(x_i^2\le\alpha\). For \(x_i<0\), one must have \(x_i^2\le1/2\) since otherwise the other cubes cannot offset this one. Now use \(3\sqrt{2\beta}\le1/2\) and \(3\beta<2/m\). The last sum before multiplication by \(1/3\) is positive since \(e>0\).

By (D4),
\[
 \frac{2\sqrt\beta(c_*-c)}e
 \le \frac4{(m-3)(1+c/c_*)}.
\]
This is at most \(1/2\) for \(m\ge11\). For \(m=9,10\) our hypothesis on \(s\) gives \(e\le1/2-3/m\), so (D4) implies
\[
 (c/c_*)^2\ge 1-\frac{2(m-2)e}{(m-3)c_*^2}
            \ge\frac{2m}{(m-3)(m-2)}>\frac19 .
\]
The same bound \(1/2\) follows. This completes (D3).

## 3. Proof of TRm and check of the projective-plane exception

Put \(r=F/\alpha\ge1\) at the maximum. Expand the right side of (D2), using \(D=HDH\) for the linear term. The result is
\[
 \begin{split}
 &\alpha(r-1)\big((m-2)r+(r-1)/2\big)
       +\frac{(m-1)^2r^2}2 e\\
 &\qquad +\mathcal N(D)^2+2\langle (m-1)r A+(r-1)H/m,D\rangle .
 \end{split}
 \tag{D9}
\]
The last line is at least minus the squared dual norm of the matrix paired with \(D\). Since \(\mathcal N^*(H)\le\sqrt{m-2}\), (D3) bounds that squared norm by
\[
      \frac{(m-1)^2r^2}2 e
      +\alpha r(r-1)\sqrt{2(m-2)e}
      +(r-1)^2(m-2)/m^2.
\]
For \(m\ge4\), \(e<1\) gives \(\sqrt{2(m-2)e}\le m-2\). For \(m=3\), \(e=0\) by (D4) since \(Y\) is scalar. Also \((m-2)/m^2<\alpha/2\). Thus (D9) is strictly positive for \(r>1\), contradicting (D1).

The maximum equals the average, so \(F=\alpha\) everywhere. By (D3), (D9) and (D1), pointwise \(e=0\), then \(A=0\), \(D=0\) and every discarded square in (D2) vanishes. In an eigenbasis of \(Q\) this yields
\[
 B(S)=0\text{ on diagonals},\qquad
 B(E_{ij})=(1/m-m z_i z_j)E_{ij},\qquad z_i=q_i-1/m .
 \tag{D10}
\]
For \(m\ge4\) the equality case in (D4) gives \(Q=P_0\) or \(Q=2I/m-P_0\) with \(P_0\) a rank-one orthogonal projector.

**Check for \(m=3\).** The direct estimate (T16) also follows from (D2) without the general dual norm argument. In this case \(D\) is a scalar \(\delta\) times \(H\). Using \(\sum_{i<j}x_i x_j=-1/2\) and \(\sum_{i<j}x_i^2x_j^2=1/4\), the right side is
\[
   (F-2/3)(9F/4-1/2)+(F-2/3)\delta+2\delta^2 .
\]
Its minimum occurs at \(\delta=-(F-2/3)/4\), as in (T16). Unlike higher dimensions, \(e=0\) alone gives no spectral restriction here.

On a simple-spectrum neighborhood (D10) expresses \(B\) smoothly and equivariantly in \(Q\). At a diagonal point let \(S\) be diagonal and trace-free, \(E\) symmetric with only \(E_{ij}=E_{ji}=1\) nonzero, and \(K\) skew with only \(K_{ij}=a_{ij}/(q_j-q_i)\), \(K_{ji}=-K_{ij}\) nonzero, \(a_{ij}=1/3-3z_i z_j\). Then \(Z_EQ=[K,Q]\), and differentiation of \(B_{RQR^\top}(S)=R B_Q(R^\top S R)R^\top\) at \(R=\exp(tK)\) gives
\[
 Z_E(B(S))=B([S,K]),\qquad Z_S(B(E))=0 .
\]
On the image, \([\mathcal D_{Z_S},\mathcal D_{Z_E}]\) corresponds to \(D_{ES-SE}\). Applying this first to \(1\) cancels the divergence term, then applying it to \(P\) gives \([Z_S,Z_E]Q=[ES-SE,Q]\). With \(S_{ii}\ne S_{jj}\), comparison gives \(a_{ij}^2=(q_i-q_j)^2\). Thus \((1-9z_i^2)(1-9z_j^2)=0\) for each pair. In simple spectrum the only possibility is \(\{z_i\}=\{-1/3,0,1/3\}\), violating \(F=2/3\). Repeated spectrum with the specified trace and norm gives exactly the same projector alternatives.

**Completing the argument for every \(m\).** The alternatives are disjoint compact sets. On a component of the second type precompose \(J\) with \(U\) and negate the symmetric fields. This keeps the intertwining since \(D_S=[\Delta,M_{z^\top S z}]/4\) has only the degree changes \(\pm2\) and \(D_K\) preserves degree. Also \(UP=2I/m-P\), so after correction the projector \(P_0\) represents a smooth map \(p\) into \(Y\). Formula (D10) is exactly
\[
 Z_S P_0=SP_0+P_0 S-2\langle S,P_0\rangle P_0 .
\]
In an eigenbasis the off-diagonal coefficients are \(1\) between the eigenline and its complement and zero within the complement. These derivatives span the tangent space of \(Y\), so \(p\) is a submersion and is onto on each closed component. The divergence identity on \(1\) makes the corrected half-density action on pullbacks agree with \(D_S\). Starting at the constant, repeated application of all \(D_S\) spans the finite even harmonic sums. The raising component of degree \(l+2\) is a nonzero multiple of the harmonic projection of a quadratic times a harmonic of degree \(l\). Such projections span by factoring monomials and dropping multiples of \(|z|^2\). Hence the corrected \(J\) agrees with pullback on those sums. Smooth inputs follow by uniform and \(L^2\) convergence of their harmonic expansions, using boundedness of the restriction of \(J\) to the component. This proves TRm. \(\square\)

For \(m=2\) the dual action on the projective circle is rotation through \(\pi/2\), so the two branches already coincide up to a change of the map. The distinct geometries in this construction begin at \(m=3\).

## 4. Exact competitor argument and product check

**Proposition TDm.** Let \(M=X\times\prod_{j=1}^r Y_j\), \(Y_j=\mathbb{RP}^{m_j-1}\), \(m_j\ge3\), with \(X\) connected and closed. Suppose \(2^r\) smooth metrics give Riemannian submersions onto the same \(X\), with normalized volumes the product of one fixed smooth positive probability on \(X\) and the round probabilities in the fibers. A common smooth likelihood on \(X\) separates the points of \(X\) through its gradient algebra. The heat generators are conjugate to the reference one by the products of \(U_j\) indexed by subsets of factors.

On the reference space take horizontal lifts of all smooth base fields. Use brackets and linear combinations projecting to zero to obtain vertical fields. Also allow transporting those vertical fields by finite compositions of horizontal flows. Suppose that at **one** basepoint the restrictions of these fields linearly span all the individual projective fields \(Y_A^{(j)}\) as vector fields on the whole fiber. The hypothesis concerns the fields themselves, beyond mere tangent spanning.

Then every model is cyclic, with identical word law at every schedule. Every closed connected smooth ordinary heat competitor at even one common positive tick with continuous likelihood admits a unique Riemannian submersion with minimal fibers onto exactly one of these marked models, with the likelihood pulled back. Conversely every such submersion realizes the law. In particular the marked cyclic realizations are exactly those \(2^r\) models. Section 5 distinguishes the unmarked metrics in a construction.

**Proof.** Insert unobserved ticks by summing the letters. Holding the other gaps fixed, a word with \(k\) waiting ticks is a matrix element of \(P^k\) on spectrum in \([0,1]\). Powers with \(k\ge1\) approximate each positive fractional power by polynomials without constant term. Taking exponents down to zero gives strong convergence to the identity since the heat operator has trivial kernel. This justifies coalescing observations and computing all inner products by reversal and concatenation. It gives the continuation used in TD without requiring continuity of competitor marks at this step.

Let \(\Pi\) be the orthogonal projection to the reference closed word span. It commutes with heat and the likelihood multiplier, hence with all generator powers and maps smooth functions continuously to smooth functions by elliptic regularity. The double commutator \([M_v,[\Delta,M_w]]=-2M_{\Gamma(v,w)}\) gives commutation with the gradient algebra, then every continuous base multiplier by approximation. For a base gradient, \([\Delta,M_h]/2\) is the half-density derivative along its horizontal lift. All smooth base fields are sums of gradients with smooth coefficients by local coordinates and partitions of unity. The rule \(\mathcal D_{aW}=a\mathcal D_W+(Wa)/2\) gives commutation for every lift and its brackets.

Differentiate the conjugation of \(\Pi\) by half-density pullback along horizontal flows, on smooth inputs. Such pullback is composition with the flow times the square root of its volume Jacobian. This gives commutation for the flows too. Conjugating a vertical half-density derivative by a horizontal flow gives the half-density derivative of the transported vertical field by the chain rule for Jacobians.

For a smooth fiber function \(v\), restrict \(\Pi v\) to a fiber to obtain \(\Pi_xv\). The resulting operators are bounded by one on the fiber \(L^2\) spaces. Indeed apply the contraction inequality after localization by all smooth base multipliers and use continuity of fiber integrals. The restriction of \(\Pi f\) for any smooth \(f\) equals \(\Pi_x(f|_{M_x})\) by the same argument applied to \(f-f(x,\cdot)\). For vertical fields, total divergence restricts to fiber divergence by disintegration. Thus at the specified fiber \(\Pi_x\) commutes with all projective half-density derivatives and fixes \(1\). Raising in each factor as in §3 proves \(\Pi_x=I\). Commutation with horizontal flows propagates this to every fiber since the maps are diffeomorphisms with nowhere-zero weights, and two basepoints are related by finite compositions of flows. Thus \(\Pi=I\). The conjugations give cyclicity for all other choices and equality of every word.

For a competitor \(N\) the inner products give a unital isometric embedding \(J:L^2(M)\to L^2(N)\) intertwining generators and marks. It too is continuous on smooth functions and gives a smooth representative of the competitor likelihood. Double commutation intertwines all gradient multipliers. The common distributions of any countable separating family in this algebra identify the images of \(X\) and \(N\) in the coordinate product by compactness and full support. A countable family suffices by second countability of \(X^2\) off the diagonal. This gives a continuous map \(\pi:N\to X\) and \(J(hf)=(h\circ\pi)Jf\) for every continuous base multiplier. Smooth embedding coordinates and \(J1=1\) prove smoothness of \(\pi\). Double commutation on smooth base coordinates proves that it is a Riemannian submersion. Its probability pushforward is the common base probability.

Localization gives a unital isometry \(J_x\) on each fiber with target the conditional probability there. Coarea gives this probability by normalizing induced volume. Fiber integrals are smooth by compact submersion charts with a partition of unity, so the norm identities hold everywhere. As for \(\Pi\), the lift, bracket and transport identities hold between the two spaces. At the specified fiber one has the hypotheses of TRm separately for each factor, and the half-density identities on **all** smooth joint inputs. On any connected component of the competitor fiber correct each sign by its \(U_j\) and negate the corresponding symmetric fields. Write \(Q_i\) for the resulting rank-one projector in factor \(i\).

One must show that the other factors' symmetric fields kill \(Q_i\). With \(j\ne i\), the operator \(\mathcal L_j\) in §1 annihilates \(Q_i\) because the source scalar identity holds on joint functions. The skew fields of \(j\) kill \(Q_i\) since their divergence is zero and their action on the source projector of factor \(i\) vanishes. Thus
\[
   0=\mathcal L_j |Q_i|^2=2\sum_a |Z^{(j)}_{S_a}Q_i|^2 ,
\]
using \(|Q_i|^2=1\). The fields now have precisely the joint projective derivatives on pullbacks. Starting at \(1\), raising in each factor yields every product of finite even harmonic sums. Convergence as in §3 gives pullback on all smooth joint inputs.

For each sign choice the corrected global embedding intertwines the corresponding reference lifts and their half-density flows. Consequently pullback on a given fiber component propagates along any horizontal lift to the transported component. Indeed conjugating a pullback by two weighted composition operators of diffeomorphisms gives a weighted pullback. Its residual weight is one by unitality. Every component of every fiber is obtained this way from some component of the specified fiber. The uncorrected smooth matrices \(JP_i\) thus everywhere take one of two disjoint compact sets of values in each factor. Connectedness makes each choice global. This argument avoids an analyticity or dense-bracket assumption.

For the resulting sign pattern the corrected \(J\) is pullback by a smooth map \(q=(\pi,p_1,\ldots,p_r)\). The Laplacian product rule proves cometric equality on pulled-back covectors, so \(q\) is a Riemannian submersion. Compactness and connectedness give surjectivity. The vertical trace of the Hessian of each pullback is minus its gradient paired with the mean-curvature trace of the fibers. Hence Laplacian intertwining forces this trace to vanish, and conversely. The pushforward of normalized volume is the stationary heat probability on the target, uniquely normalized volume by connectedness. This proves the word-law converse. Cyclicity determines the pullback uniquely, and the disjoint projector alternatives exclude another sign pattern. A nontrivial submersion has a proper pullback space by local submersion charts and conditional volumes. Thus a cyclic competitor is a marked isometry. \(\square\)

The proof allows a smooth strictly positive density \(w\) on the competitor and generator \(\Delta+\nabla\log w\cdot\nabla\), with stationary probability proportional to \(w\,d\operatorname{vol}\). Use this density for divergences and conditional probabilities. The condition on the mean-curvature trace becomes equality to \((\nabla\log w)^{\rm hor}\), directly by the pullback formula. A cyclic weighted competitor must again be an isometry with constant density. For a measurable likelihood all statements apply to its smooth representative up to a volume-null set.

## 5. Sharing measured coordinates among arbitrarily many projective factors

**Theorem TS.** Given integers \(m_1,\ldots,m_r\ge3\) and \(b\ge1+\max_j m_j\), there is a **smooth** ordinary heat law with one real analytic binary likelihood for which all the conclusions of TDm hold in minimum dimension
\[
                 d=b+\sum_{j=1}^r(m_j-1).
\]
The \(2^r\) marked cyclic realizations are pairwise nonisometric even unmarked. Their volumes coincide, so they exhaust the minimum-volume realizations in minimum dimension. Their gradient rank is \(b\). In particular one can take **rank four and dimension \(4+2r\)**, with \(2^r\) alternatives. The proof uses smooth bumps in the metrics, so it does not imply this packing bound for analytic metrics.

**A smaller system of matrices.** For an individual factor let \(m=m_j\), and with \(v_a\) the standard vectors in \(\mathbb R^m\) take
\[
 S_a=\tfrac12(v_1v_a^\top+v_av_1^\top)-\delta_{a1}I/m,
       \qquad a=1,\ldots,m .
\]
This is a version in all dimensions of the three-direction construction in [small-dual](small-dual.md). For a unit \(z\), the quadratics are \(z_1 z_a-\delta_{a1}/m\), so
\[
 \sum q_{S_a}^2=(1-2/m)z_1^2+1/m^2,\qquad
 \sum |S_a z|^2=1/m^2+1/4+\tfrac{m+4}{4}(1-2/m)z_1^2 .
\]
Since \(D_S^2 1=-m |Sz|^2+m(m+4)q_S^2/4\), we have
\[
                     \sum_a D_{S_a}^2 1=-(m-1)/4 .
                     \tag{D11}
\]
This scalar condition suffices even though the principal symbols of the vertical sum need not give a round metric. The brackets of the \(S_a\)'s give all skew matrices, since pairs with \(S_1\) give the \(1a\) rotations and other pairs give the rest. One further bracket with \(S_1\) gives a nonzero symmetric trace-free matrix. Its brackets with the skew matrices span the symmetric trace-free space, including the starting matrix. Indeed the span is rotation invariant, and one can diagonalize, permute eigenvectors, take differences and rotate coordinate pairs.

**Cometrics.** The base \(X\) is a rectangular \(b\)-torus with all squared lengths distinct positive integers as in §2 of T. Write \(t\) for one angle and \(x_i\), \(1\le i\le b-1\), for the others. Write \(e_t,e_i\) for their parallel unit fields. Use the analytic scalar of §2 of T on **all** the angles, with distinct prime square roots. Its repeated gradient pairings separate base points by the argument checked below.

For each \(j\) take \(m_j+1\) open intervals in the \(t\)-circle. Take **all** intervals disjoint with disjoint closures and distinct lengths, within one arc of length less than \(\pi\). On each interval use a positive smooth bump flat at its ends, zero outside. Write \(f_j(t)\) for their sum within factor \(j\). On the first interval set \(R_j=I_{m_j}\). The other \(m_j\) intervals are indexed by \(k=1,\ldots,m_j\). In interval \(k\), pick two different row indices \(h,l\ne k\), and use a fixed orthogonal permutation with first column the \(h\)-th basis vector, followed on the left by rotation of rows \(h,l\) through
\[
 \theta(x_k)=\pi/4+\big(\cos x_k+\cos(2x_k+\pi/4)\big)/20 .
\]
In particular \(0<\theta<\pi/2\). Each row is independent of its own coordinate. Define
\[
     A_{ji}=f_j(t)\sum_{a=1}^{m_j}(R_j)_{ia}S_a^{(j)}
            \quad (1\le i\le m_j),
\]
extended by zero off the intervals and for \(i>m_j\). Only these smooth products are used.

Choose positive \(\rho_j\) with \((m_j-2)\rho_j\) pairwise distinct. For signs \(\sigma_j=\pm1\) and a common small \(\epsilon>0\), define the cometric
\[
   G_\sigma^{-1}= e_t^{\otimes2}
       +\sum_{i=1}^{b-1}\left(e_i+\epsilon\sum_j\sigma_j
                           Y_{A_{ji}}^{(j)}\right)^{\otimes2}
       +\sum_j \rho_j g_{Y_j}^{-1}.
       \tag{D12}
\]
This is positive and its volume is the same product volume for all \(\epsilon\) and signs by triangularity. The fields in parentheses are horizontal lifts. Let \(T_i=e_i+\epsilon\sum_j\sigma_j D_{A_{ji}}^{(j)}\). The ordinary Laplacian is
\[
       \Delta_\sigma=e_t^2+\sum_i T_i^2+\sum_j\rho_j\Delta_{Y_j}
                      +\frac{\epsilon^2}4\sum_j(m_j-1)f_j(t)^2 .
       \tag{D13}
\]
Indeed the first three terms are symmetric with the prescribed principal symbol. Their value on \(1\) is minus the last term by (D11), disjoint supports and \(e_i A_{ji}=0\). A real symmetric first-order difference with vanishing constant term is zero. Thus the \(U_j\)'s conjugate the signs independently. Since the base gradient pairings use precisely the flat torus cometric, their rank is \(b\).

In each factor's first interval the coefficients of the lifts are independent of all \(x_i\). Their brackets at any interior \(t\) give all the skew fields of that factor, then one nonzero symmetric field and hence all projective fields by further vertical bracketing. No \(t\)-derivatives enter these brackets. Transport in the \(t\)-direction fixes the fiber coordinates and moves all these identities to a single basepoint. This verifies the one-fiber hypothesis of TDm.

**Unmarked nonisometry.** The isometry-variation test (T5) applies to (D12) at \(\epsilon=0\). The distinct positive Ricci eigenvalues distinguish the round projective factors and zero distinguishes the base. A limiting product isometry acts by coordinate signs and translations on the rectangular torus and by orthogonal projective isometries \(B_j\) on the factors. For the latter description one can lift through the round sphere since \(m_j-1\ge2\).

Choose a factor \(j\) where two patterns differ. Projecting the mixed first variation onto gradients of trace-free quadratics on this factor, as in (T6), gives for each \(i\le m_j\)
\[
         A_{ji}(x,t)+s_i B_j^\top A_{ji}(s x+a,s_t t+a_t) B_j
                         =\text{constant in the base},
         \tag{D14}
\]
where \(s_i,s_t\) are coordinate signs. To see the projection, freeze the other vertical variables. The pure base and pure \(j\)-block variations vanish. The corresponding parts of the infinitesimal field are therefore parallel on the torus and Killing on the projective factor respectively. The former contributes only a base-independent term, the latter projects to zero by integration against gradients. The first variation of the metric is minus the cometric variation lowered by the product metric. Its mixed entries are the differentials of the quadratics up to a common nonzero constant, since \(\nabla q_S=2Y_S\). This map on trace-free matrices is injective.

The constant in (D14) is zero by choosing \(t\) outside both supports, possible by total length. Taking the sum of squared norms over \(i\) gives \(f_j(t)=f_j(s_t t+a_t)\). Every interval is fixed individually by its distinct length. Two centers are distinct and nonantipodal, so the circle isometry is the identity. In interval \(k\), row \(h\) has squared norm
\[
           f_j(t)^2\big(1/2+(1/2-1/m_j)\cos^2\theta(x_k)\big).
\]
The equality of this norm under the transformed coordinates forces equality of \(\theta\) since its values are within \((0,\pi/2)\). The first Fourier harmonic forces \(a_k=0\) and the second forces \(s_k=1\). This works for every \(k\le m_j\). In the first interval (D14) would then give \(S_1=-B_j^\top S_1 B_j\), impossible by its eigenvalues \(1-1/m_j,-1/m_j,\ldots,-1/m_j\). Finitely many pairs give a common choice of small \(\epsilon\).

TDm now proves the classification. Equal-dimensional submersions are finite Riemannian covers, so the common volume is the minimum and achieved precisely in degree one. This proves TS. \(\square\)

**Analytic variant.** If \(b\ge\sum_j m_j\), the same assertions hold with analytic metrics. For a single factor this gives analytic dimension \(2m-1\). Extend the asymmetric-base argument of [SD §§2–4](small-dual.md) to the entire \(b\)-torus. Put \(a=2/(b-1)\), \(w(u)=\cos u+\cos(2u+\pi/4)\), \(f_i=w(x_{i+1})\) with cyclic indices, and use
\[
 H_i=a\sum_k f_k-2f_i,\qquad
 g_X(\tau)=\sum_i l_i^2 e^{\tau H_i}\,dx_i^2,\qquad
 X_i=l_i^{-1}e^{-\tau H_i/2}\partial_{x_i}.
\]
All these fields are divergence-free since \(\sum_k H_k-H_i=2 f_i\). Use the analytic separating scalar for a general torus metric from SD §2. The Ricci variation at zero due to the \(f_i\) summand is
\[
   R_i=\tfrac12\big(a\,\operatorname{Hess}f_i
             -(\Delta f_i)(a I-2 e_i\otimes e_i)\big)
\]
in the original parallel frame. Indeed the variation has trace \(a f_i\) and divergence \(a\,df_i\). Each \(R_i\) is a nonzero constant diagonal tensor times \(w''(x_{i+1})\). The only rectangular isometry preserving their sum is identity by the first and second Fourier harmonics. No nonzero parallel field preserves that sum either. Thus for sufficiently small positive \(\tau\) the base isometry group is trivial. Otherwise a sequence of nonidentity isometries tending to a rectangular isometry would limit to the identity by dividing Ricci by \(\tau\). Dividing their coordinate displacements by the \(C^1\) norms then gives a subsequential nonzero parallel limit by the chart equation in (T5). Dividing the invariance of \(\operatorname{Ric}(g_X(\tau))/\tau\) by the same norms forces this parallel field to preserve the Ricci variation, a contradiction.

Assign \(m_j\) distinct horizontal indices to each factor with all assignments disjoint. In (D12) use the frame \(X_i\), no auxiliary \(t\)-direction and just the constant \(S_a^{(j)}\) in the assigned rows. The heat formula still holds with the scalar correction from (D11), since the fields are divergence-free and each row sees at most one factor. At a point where all \(w'\) vanish, the brackets of lifted fields minus the lifts of the base brackets give the skew fields in each factor separately. In fact if \(i,k\) are assigned to the same factor, the coefficients of \([X_i,X_k]\) have only indices \(i,k\), with \(i\)-th coefficient \((\tau/2)X_k H_i\). Differentiating this coefficient along \(X_k\) gives a nonzero value there, since each coefficient of \(w(x_k)\) is \(a\) or \(a-2\) and \(w',w''\) have no common zero. Thus bracketing the vertical difference with the lift of \(X_k\) gives a nonzero symmetric field for all sufficiently small \(\epsilon\), with nonzero order-\(\epsilon\) term and only order-\(\epsilon^3\) remaining. Further vertical brackets and TDm suffice.

Choose the positive vertical Ricci eigenvalues distinct and above all base Ricci eigenvalues. The limiting unmarked isometry at \(\epsilon=0\) splits and has identity base part. As the base has no Killing fields, the mixed first-variation projection onto gradients in a differing block forces \(S_1=-B_j^\top S_1 B_j\) directly, the same contradiction as before.

## 6. Checks on the original two-model proof

The checks cover T §§1–4 and 9–12. The positive cone asymptotics in §§5–8 are separate from this audit. The needed sum-of-squares identity is independently proved in §1 above.

* The Schur complement in (T2) follows from the squared Frobenius norm of \((wz^\top+zw^\top)/2\) for \(w\perp z\). Its determinant relative to the product is constant. The mixed divergence has exactly the correction giving \(2\epsilon X_aD_{S_a}\). The harmonic sign and the fact that \(U((v\cdot z)^2)=2/3-(v\cdot z)^2\) check the intertwining and nonpositivity.
* In the scalar argument the one-dimensional linearizing coordinate satisfies \(r=u+(f'''(0)/2)u^2+O(u^3)\). Substitution gives the stated cubic coefficient \(2f'''(0)/3\), which is nonzero and resolves the two branches. The prime square roots give distinct subset sums by independent sign changes and pairwise irrational ratios after division by any positive integer squared lengths. Equality of the analytic gradient-flow signals first distinguishes the trapped minima, then the locally finite exponential series recovers all other coordinates, including maxima where the coefficient is zero. The resulting family separates points, although its differentials need only have maximal rank somewhere. A smaller maximum rank would leave all functions constant on a positive-dimensional local plaque by the constant-rank theorem.
* In the first-variation test (T5), a closest background isometry can be chosen separately at each parameter. Its derivative in the parameter is never needed. Varying it inside the compact isometry group makes the logarithmic displacement orthogonal to Killing fields. Subtracting the chart isometry equations for the identity and the displaced map bounds second derivatives of the displacement by \(O(t+\|W_t\|_{C^1})\). Thus a normalized displacement with \(\|W_t\|_{C^1}/t\to\infty\) would converge in \(C^1\) to a unit-norm Killing field orthogonal to itself. The resulting \(O(t)\) bound justifies extracting the infinitesimal Lie derivative. The mixed projection is as in (D14). Distinct rectangular lengths force only signs and translations by induction on the shortest remaining lattice vector.
* For (T6), the centered rotation norm detects the cosine of the angle minus the phase of its nonzero average. Equality forces equality of angles up to a sign and additive constant by analyticity and the cosine difference identity. For each coordinate the first harmonic forces translation zero for the positive case and \(\pi\) for the negative case. In the second harmonic, translation by \(\pi\) is invisible, and reflection changes the phase \(\pi/4\) to \(-\pi/4\), neither equal nor opposite modulo \(2\pi\). Only the trivial transformation survives. The symmetric trace-free representation of a three-dimensional rotation has eigenvalues \(1,e^{\pm i\theta},e^{\pm2i\theta}\). It cannot act as minus identity on the four directions spanned by the centered rows.
* At the special point of §10 all first derivatives of the rotating frame vanish. The potentially problematic second-derivative terms of the triple bracket vanish because rows one and two are independent of coordinates one and two. The resulting skew and symmetric brackets meet the one-fiber hypothesis of TDm. This also applies block by block in TM. The mixed derivative check and the disconnected-fiber issue are accounted for in §4, and the exact signs in the \(m=3\) spectral argument are checked in §3.

No correction to TR, TD or TM is required by these checks. The submersion in TD is a marked one, and the conclusion on minimum volume is in minimum dimension. Neither the original proof nor this extension asserts that the same unmarked space cannot carry different choices of likelihood.
