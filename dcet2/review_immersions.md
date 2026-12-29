# IC. Constant rank, drift and the canonical immersed quotient

The [immersive theorem I](lead_immersions.md) passes the audit, including arbitrary-dimensional competitors and uniqueness at each fixed identification. The local coefficients in its formula (I2) are in fact constant even on the larger competitor. A global sum of their squares proves this without unique continuation. This also allows immersive tuples constructed from measured gradient products, even when the new entries are not eigenfunctions.

For an everywhere rank-\(r\) tuple \(F\) of eigenfunctions, the connected components of its fibers always define a smooth \(r\)-dimensional manifold. The exact additional condition for a weighted representative of dimension \(r\) is
\[
               \operatorname{rank}d\big(F,(\Gamma(f_i,f_j))_{ij}\big)=r
                                  \quad\text{everywhere}.             \tag{IC1}
\]
If this holds, the ordinary smooth minimum is \(r\) or \(r+1\), according to a computable drift test. If it fails, every smooth competitor has dimension at least \(r+1\). In the given class of constant-rank sources, whether the ordinary minimum equals \(r\) is decided already through \(4r+2\) observations with unrestricted positive integer waits. Section 6 gives a four-dimensional example whose measured tuple has rank two, whose entire gradient-product algebra has rank three, and whose ordinary smooth minimum is four, forced already by twelve observations.

## 1. A stronger local intertwiner lemma

Use a smooth positive probability density \(\rho\) relative to Riemannian volume and
\[
            L=-\rho^{-1}\operatorname{div}(\rho\nabla),\qquad
            \Gamma(u,v)=\tfrac12(uLv+vLu-L(uv)).
\]
Constant \(\rho\) means the ordinary Laplacian. All manifolds are closed and connected unless a cover is explicitly allowed to be disconnected. The original complete cutoff, when required, is kept as in I. The following local argument does not require eigenfunctions.

Let \(Y'\) have a smooth immersive tuple \(U\), \(Z\) a smooth tuple \(V\) with \(V(Z)\subset U(Y')\). Suppose a bounded real operator \(T:L^2(Y')\to L^2(Z)\) is unital, intertwines the weighted Laplacians and intertwines the marked multipliers. As in (I2), near each \(z_0\) there are disjoint output patches and smooth sections \(q_i\) into them such that
\[
                (Tu)(z)=\sum_i a_i(z)u(q_i(z)),\qquad
                a_i(V-U\circ q_i)=0,\qquad L_Za_i=0.              \tag{IC2}
\]
Here is a check of the localization. Intertwining and elliptic regularity send smooth inputs to smooth outputs. The \(U\)-fiber over \(V(z_0)\) is finite, since \(U\) is locally injective and the fiber is compact. A common linear projection to \(\dim Y'\) coordinates is invertible on the finitely many image tangent spaces, by avoiding the zeros of a finite product of nonzero determinant polynomials. Use inverse branches of these projected coordinates and a cutoff about the full tuple value. Compactness ensures all preimages near that value are in the selected smaller patches. The individual cutoff \(\zeta_i\) is identically one near the corresponding outputs and zero near the others. An input localized on that sheet is a smooth function of the projected coordinates times its cutoff, near all relevant preimages. Uniform approximation extends the multiplication relation to continuous functions of the tuple. This gives (IC2) with \(a_i=T\zeta_i\), pointwise by smoothness. Testing the letters on the cutoff gives the second assertion, and applying (IC2) to \(L_{Y'}\zeta_i\) gives the last.

**Lemma IC2.** All the \(a_i\) are locally constant on each such chart. Wherever a coefficient is nonzero, the corresponding branch is a Riemannian submersion intertwining the weighted Laplacians on all local smooth functions.

**Proof.** The point functional \(u\mapsto Tu(z)\) on smooth inputs is represented by a finite signed sum of atoms. The distinct nonzero atoms and their masses are unique because smooth functions separate any finite set by interpolation. In (IC2) the candidate points are distinct by the disjoint patches. Therefore
\[
                             s(z)=\sum_i a_i(z)^2
\]
is intrinsic and smooth, including across changes of charts and any zero coefficients. The product rule gives \(L_Zs=-2\sum_i|da_i|^2\le0\). Integration against the invariant probability gives zero. Full support forces this smooth nonpositive function to vanish everywhere. Every \(da_i\) is zero. For a nonzero coefficient, apply the Laplacian identity to inputs supported in its output patch, and cancel that constant coefficient. This yields
\[
        L_Z(u\circ q_i)=(L_{Y'}u)\circ q_i,\qquad
        dq_i\,g_Z^{-1}dq_i^*=g_{Y'}^{-1}\circ q_i ,                \tag{IC3}
\]
the second statement by the product rule or the second-order symbol. \(\square\)

In particular the nonzero support pairs form a compact finite covering of \(Z\). In each chart they are exactly the disjoint graphs of the branches with nonzero constant coefficients. The set is closed there and exhausts the pairs by uniqueness of the signed atoms. On overlaps the branches agree near a common value by local injectivity of \(U\). Thus active germs are determined even at tangential self-intersections of the tuple. The argument addresses all nonzero branches at once.

## 2. Coverings, densities and arbitrary smooth competitors

Use the reached space of the original finite observed tuple \(F\) and all positive-integer-gap words of a fixed heat step. It reduces the step and then every letter multiplier by injectivity on the orthogonal complement. It reduces their gradient products as well. Indeed on the common smooth domain
\[
                   M_{\Gamma(u,v)}=-\tfrac12[[L,M_u],M_v],
\]
and the resulting multiplication is bounded. The reached projection commutes with the Laplacian and preserves the smooth domain by spectral calculus. Consequently it commutes with every multiplier in the algebra \(\mathcal G(F)\) generated by real linear combinations, products, constants and gradient products. The half-word Gram isometry between smooth realizations intertwines these same multipliers, by heat injectivity and the identical commutator argument. Thus an immersive tuple \(U\) from this algebra containing \(F\) may be used in (IC2) in place of the original letters. It does not require observations beyond the original all-order record.

Suppose first that such a \(U\) is immersive on the given weighted manifold \(B\). Apply Lemma IC2 with \(T\) the orthogonal projection onto its reached space. Each nonzero branch is a local isometry. The nonzero support relation \(R\subset B\times B\) projects onto \(B\) by a finite covering in the first variable. Each component projects to \(B\) by a proper local isometry in the second variable too, hence a finite covering. There is a density detail in the weighted case. Write \(p_1,p_2\) for the projections of one connected component, using the common lifted metric. Since the ordinary Laplacians agree under local isometries, (IC3) gives
\[
                       d\log(\rho_B\circ p_1)=d\log(\rho_B\circ p_2).
\]
Their ratio is constant. The normalized Riemannian volume on the component pushes forward by either finite covering to the same normalized volume on \(B\), so integrating both functions makes the ratio one.

Adjoin the diagonal, inverses and composites. Every chain stays in one \(U\)-fiber, whose cardinality is uniformly bounded by a finite cover of \(B\) by injectivity patches. Removing repetitions gives a uniform bound on the required chain lengths. Finite fiber products of the compact covering relations give compact lists of composites. Two resulting graphs meeting at one pair agree locally by the same output injectivity. This proves that the equivalence relation is closed and locally consists of finitely many disjoint sheet graphs. Small input patches with disjoint sheet images give smooth quotient charts. Saturations of open sets are open, so the charts have the quotient topology. The quotient \(Y\) is closed, connected and Hausdorff, and \(p:B\to Y\) is a finite Riemannian covering. The metric and tuple descend. If the covering degree is \(k\), the normalized density satisfies
\[
                          \rho_Y\circ p=k\rho_B ,
\]
since the density on \(B\) is invariant under the sheet relations. In particular weighted generators intertwine. The orthogonal projection to the fiber-constant functions is uniform averaging, also for these normalized densities.

Fiber-constant functions reduce the step and letter multipliers and contain the unit, so contain the reached space. Conversely (IC2) fixes every smooth fiber-constant function because the coefficients sum to one and all supporting sheets are equivalent. By density the two spaces agree. Thus \(Y\) is fully reached by the **original** letters. The cutoff is complete on \(Y\) whenever it was complete on \(B\), since each additional low eigenfunction would lift.

For any smooth weighted competitor \(Z\), take now \(T\) the Gram isometry from \(L^2(Y)\) onto its reached subspace on \(Z\). The tuple \(U\) has the same joint law in both realizations by its multiplier construction, hence the same image by compactness and full support. The covering of support pairs from IC2 gives \(\widehat Z\to Z\) with a global evaluation map \(\widehat q:\widehat Z\to Y\) satisfying (IC3) locally with the pulled-back density. Each connected component maps onto \(Y\) by openness and compactness. It pushes normalized weighted volume to the base probability. Indeed integration of (IC3) annihilates every \(L_Yu\), and the smooth Poisson equation on the connected base gives all smooth zero-mean tests this way.

On a connected component of \(\widehat Z\times_Z\widehat Z\), the two evaluations are therefore isometric pullbacks on functions, intertwining the heat by the spectral theorem and agreeing on every original letter. By iteration they agree on all half words, and hence on \(L^2(Y)\) by total reach. Smooth functions give pointwise equality by continuity and full support. They separate points, proving the evaluations coincide. Thus the covering of nonzero support pairs has exactly one sheet, and \(T\) is ordinary pullback by a smooth onto Riemannian submersion \(q:Z\to Y\) satisfying (IC3). Two candidate maps would agree by the same half-word argument on \(Z\). Between two fully reached weighted bases their induced maps are inverse marked isometries preserving the normalized densities.

Conversely any such \(q\) with the prescribed tuple realizes all the words, and for complete bands one imposes the complementary low-spectrum exclusion. When both densities are constant, (IC3) says exactly that the fibers are minimal. This follows by tracing the Hessian of a pulled-back function horizontally and vertically. The horizontal trace is the base trace, and the vertical trace is minus its differential applied to the sum of horizontal components of vertical accelerations. This verifies the general-competitor and uniqueness clauses of I. The finite-cover comparison is with the same minimal base. Arbitrary larger covers need not cover one another.

## 3. Constant rank and the connected-fiber quotient

Let \(X\) be a closed connected smooth weighted manifold. Suppose \(U=(u_i)\) is a finite tuple from \(\mathcal G(F)\) containing the given eigenletters, with constant differential rank \(r>0\) on \(X\). An ordinary source means constant density. A function will be called basic for \(U\) if it is constant on every connected component of each \(U\)-fiber. Its values may differ on distinct components of one fiber.

**Theorem IC.** The following conditions are equivalent.

1. A smooth weighted representative of the original all-order record exists in dimension \(r\).
2. All the functions \(\Gamma_X(u_i,u_j)\) and \(L_Xu_i\) are basic for \(U\).
3. The quotient \(p:X\to B\) by the connected components of the \(U\)-fibers is a Riemannian submersion for a smooth metric on \(B\) and intertwines \(L_X\) on pullbacks with the weighted Laplacian on \(B\) for its pushed-forward probability.

The quotient is a closed connected smooth \(r\)-manifold with immersed tuple \(U_B\) even before any metric condition. When the conditions hold, the canonical fully reached base \(Y\) is a finite Riemannian quotient of \(B\) as in Section 2. Every other weighted or ordinary smooth competitor maps onto \(Y\) by exactly the Laplace-intertwining submersion there. For complete bands include the low-spectrum exclusion. The possible ordinary dimensions are exactly the integer upper ray starting at \(r\) for constant density on \(Y\), and at \(r+1\) otherwise. When condition 2 fails, all smooth competitors, even weighted ones, have dimension at least \(r+1\).

**The smooth quotient.** A fiber over \(v\) is a compact smooth submanifold by constant rank and has finitely many connected components. Along each component the image of \(dU\) is locally constant by the constant rank charts, hence constant. Choose a linear projection \(A\) onto \(\mathbb R^r\) invertible on each of those finitely many tangent images. Then \(P=AU\) is a submersion near \(U^{-1}(v)\). Near each point of that fiber the level \(P=Av\) coincides with \(U=v\), by the constant rank image chart and invertibility of the projection on its tangent.

Take disjoint open neighborhoods \(O_j\) of the components with compact closures inside this region so that \(P^{-1}(Av)\cap\overline O_j\) is precisely the chosen component. Shrink a ball \(D\) about \(Av\) to avoid the compact sets \(P(\partial O_j)\). Then \(P:O_j\cap P^{-1}(D)\to D\) is a proper submersion, onto by openness and properness. It is trivial over a smaller ball by lifting radial segments horizontally, with inverse along reversed paths. Properness keeps the lifts in a compact set for compact families of segments. Every fiber there is connected. Since \(\ker dP=\ker dU\), the tuple is constant on those fibers and \(U=h_j(P)\) with \(h_j\) smooth and \(Ah_j=\mathrm{id}\).

These neighborhoods are saturated for the connected-component equivalence, since a component at a value of \(P\) in \(D\) cannot cross the boundary. Their quotient charts have transition maps of the form \(A'h_j\) on overlaps. Distinct tuple values separate distinct quotient points by continuity. Distinct components over one value have disjoint charts as above. The quotient is Hausdorff, compact and covered by finitely many charts, and the descended \(U_B\) is an immersion. This proves the smooth factorization without assuming a globally embedded image.

**Proof of the equivalences.** Suppose condition 2 holds. A smooth basic function descends smoothly by the local sections of \(p\). In each chart the cometric of the projected coordinates \(P=AU\) is \(A\Gamma_X(U,U)A^\top\), positive definite and basic. These matrices transform by the cometric rule on overlaps and make \(p\) a Riemannian submersion. The first-order coefficients \(L_XP_i\) are also basic, so the chain rule gives an operator \(\bar L\) on \(B\) lifting to \(L_X\) on basic functions. The pushforward probability has a smooth positive density relative to the recovered Riemannian volume by integration in the compact fiber charts. For smooth \(a,b\) on \(B\),
\[
         \langle a,\bar L b\rangle_{p_*\mu_X}
               =\int_B\langle da,db\rangle_{g_B}\,d(p_*\mu_X).
\]
This identifies \(\bar L\) with the weighted Laplacian. Its smooth eigenbasis lifts to eigenfunctions of \(L_X\), giving heat intertwining and equality of all records. Completeness of any observed cutoff descends by the same lifting. This proves \(2\Rightarrow3\Rightarrow1\).

Conversely in every smooth realization the whole matrix \(\Gamma(U,U)\) has the same joint law, by the observed multiplier and commutator construction in Section 2. Its image is exactly the support of this law. Thus it has the same constant rank \(r\) in every realization. In particular no competitor has smaller dimension, and at dimension \(r\) the tuple \(U\) is immersive. Apply Section 2 to such a weighted representative, obtaining its fully reached \(Y\). Every competitor, including the original \(X\), now maps onto \(Y\) by a Riemannian submersion \(q\) intertwining the weighted generators. The map satisfies \(U_X=U_Y\circ q\), since gradients of pullbacks obey the cometric identity. The fibers of the immersed \(U_Y\) are finite. Hence \(q\) is constant on each connected \(U_X\)-fiber component. The functions in condition 2 pull back from \(Y\), proving \(1\Rightarrow2\).

**Ordinary dimensions.** The fully reached \(Y\) is unique by Section 2. In dimension \(r\) any ordinary competitor maps to it by a finite local isometry. The intertwining equation then forces its logarithmic density gradient to vanish. Conversely constant density makes \(Y\) itself an ordinary competitor. For density \(\rho_Y\) nonconstant, on \(Y\times S^1\) use
\[
                      g_Y+\epsilon^2\rho_Y^2\,d\theta^2.
\]
The divergence formula gives the base weighted Laplacian. The energy quotient off functions constant on the circle is at least \(1/(\epsilon^2\max\rho_Y^2)\). Choose one positive \(\epsilon\) making this exceed the cutoff. High-gap product circles add any further dimensions. This proves the dimension claim. \(\square\)

For \(U=F\) the eigenfunction equation gives the first-order condition in 2 automatically. Basicness of a smooth function \(h\) is equivalent to \(dh\) annihilating \(\ker dF\), by connectedness on each fiber component. Thus (IC1) is exactly condition 2 for the original tuple. In this case the base density can also be tested without first constructing the quotient, as shown next.

## 4. Finite observation order detects the exact rank-dimensional case

The following order counts allow **all positive integer waits at the single specified step**. The number of distinct wait lengths is not bounded. The tests use no additional comparison step or refinement of microscopic spacing.

Give an observed letter cost one and a constant cost zero. Take maximum under addition, and sum the costs under multiplication and \(\Gamma\). A smooth multiplier constructed this way can be expressed on smooth inputs as a finite sum of operator words in \(L\) and the original multipliers, using at most the indicated number of letters by the double commutator. A vector \(L u\) is obtained by applying \(L M_u\) to 1. One need not have \(M_{Lu}\) available. Inner products of two such words on the unit have cost at most the sum of their costs.

To see observability, move adjoints to put a scalar word between two units. For each occurrence of \(L^a\), including the identity \(a=0\) in an empty gap, approximate it on smooth inputs by polynomials in \(K_s\) without constant term. In the spectral variable \(z=e^{-s\lambda}\), cut off \((-s^{-1}\log z)^a\) near zero, with the cutoff tending to one for \(z>0\), approximate uniformly and subtract the small constant term. These polynomials have a common bound \(C(1+\lambda)^a\) and converge at each finite energy. Spectral dominated convergence gives strong convergence in every smooth domain norm on smooth inputs, with uniform bounds from the domain of \((1+L)^{j+a}\) to that of \((1+L)^j\). Multiplication by a smooth function preserves these spaces by elliptic regularity. Thus finite products converge on smooth inputs by telescoping with the necessary spare derivatives. All resulting scalar polynomial words use only positive integer waits between consecutive letters. This argument is for comparing smooth models.

For a tuple \(U\) define \(\gamma_{ij}=\Gamma(u_i,u_j)\) and
\[
 H^j_{ab}=\tfrac12\big(\Gamma(u_a,\gamma_{bj})+
                \Gamma(u_b,\gamma_{aj})-\Gamma(u_j,\gamma_{ab})\big).
\]
This is the Hessian of \(u_j\) on \((\nabla u_a,\nabla u_b)\) by the metric product rule. For any index set \(I\) of size \(r\) let \(A_I=(\gamma_{ab})_{a,b\in I}\) and put
\[
 R_{I,j}=(\det A_I) Lu_j+
                      \operatorname{tr}\big(\operatorname{adj}(A_I)H_I^j\big).
                                                                     \tag{IC4}
\]
On **every ordinary manifold of dimension at most \(r\)** this is identically zero. In dimension \(r\), write \(V\) for the square matrix of the selected gradients in an orthonormal tangent frame. The polynomial identity
\[
          V\operatorname{adj}(V^\top V)V^\top
                                  =\det(V^\top V) I_r
\]
holds also for singular \(V\) by continuity. Taking the Hessian trace gives (IC4) equal to zero with the positive Laplace convention. For lower dimension pad the frame components with zeros, and extend the Hessian by zero in those directions. The same identity applies. On a weighted \(r\)-manifold (IC4) equals \(-(\det A_I)\langle d\log\rho,du_j\rangle\).

Let \(w_i\) be the costs of the entries of \(U\). The vector (IC4) has cost at most \(2\sum_{i\in I}w_i+w_j\). In the first term use the determinant multiplier on the vector \(Lu_j\). In the trace each cofactor omits the weights of one row and one column, exactly replaced by the Hessian factor. For the original \(F\), all \(w_i=1\).

**Corollary IC4.** Suppose the given source has everywhere rank-\(r\) observed eigenletters. In the following tests \(I\) runs over \(r\)-subsets of the original tuple.

* A positive sum of the integrals of \(\det A_I\) detects dimension at least \(r\) through \(2r\) letters.
* For every \(i,j\) integrate the gradient Gram determinant of \((F_I,\Gamma(f_i,f_j))\), summed over \(I\). These nonnegative numbers cost at most \(2r+4\). Their simultaneous vanishing is equivalent to (IC1), since every point admits a spanning \(r\)-subset and a positive minor persists on an open neighborhood.
* The sum of the squared norms of (IC4) over \(I,j\) costs at most \(4r+2\). Under (IC1), its vanishing is equivalent to constant density of the recovered base. Indeed on that weighted immersive base some \(A_I\) is invertible at every point, and the differentials of the tuple span. All terms pull back to the original model.

Since \(4r+2\ge2r+4\), the minimum ordinary dimension equals \(r\) exactly when the last two tests vanish, both for the full law and already through \(4r+2\) observations. If the second test vanishes and the last is positive, the minimum is exactly \(r+1\) for both protocols. In either failure case every ordinary candidate through that order has dimension at least \(r+1\) by the determinant obstruction or (IC4), without any constant-rank assumption on that candidate. The upper realizations in the successful cases are those of Theorem IC and have the complete cutoff when required. If the second test fails we have no general upper formula from these tests.

## 5. Automatic projectability in rank one

On the connected-fiber quotient for \(F\), write its immersed image locally as \(h(z)\). Take the nonconstant letters only, with \(\Lambda_0\) the diagonal matrix of their positive energies. For local coordinates \(z_a\) on the quotient and their pullbacks to \(X\), put \(B^{ab}=\Gamma_X(z_a,z_b)\). The eigenfunction equation gives
\[
              \Lambda_0 h=\sum_a h_a L_X z_a-\sum_{ab}B^{ab}h_{ab}.
\]
The normal component determines \(B\) wherever the second fundamental form of the immersed image, acting on symmetric contravariant two-tensors by contraction, is injective. If such points are dense on the quotient, \(B\) is basic everywhere by continuity in the local fiber trivializations. The first-order coefficients then descend by the tangent equation. This is a sufficient geometric criterion for (IC1).

In rank one it always applies. Parametrize the immersed image by local Euclidean arclength \(z\). If \(h''=0\) throughout an arc, \(h=az+b\) there. The displayed equation forces both \(\Lambda_0 a\) and \(\Lambda_0 b\) into \(\mathbb R a\). Invertibility then gives \(b\in\mathbb R a\) and \(\Lambda_0\) preserves this line. On any coordinate arc choose a local section of the submersion from \(X\). Evaluating the equation on that section gives an ordinary linear second-order system for \(h\), with smooth scalar coefficients on \(h''\) and \(h'\) and the fixed matrix \(\Lambda_0\) on \(h\). The coefficient of \(h''\) is nonzero by rank. Uniqueness preserves the line whenever \(h,h'\) belong to it at one point. This property continues through overlapping arcs, so the entire compact immersed curve lies on a line, impossible by an extremum of its line coordinate. Thus \(h''\ne0\) on a dense open set. The minimum ordinary dimension is one or two and the order-six test above decides between them.

## 6. A complete rank-two band whose gradient products have rank three and smooth minimum four

The first-order condition in Theorem IC cannot be dropped for a tuple enlarged by gradient products. Here even the **entire** gradient-product algebra agrees between two smooth sources of different minimum dimensions.

Take angles \(x,y,t\) of period \(2\pi\) on \(Y=\mathbb T^3\), numbers \(0<\epsilon,\delta\le1/100\) and the cometric
\[
     b=\epsilon\sin(x+t),\qquad
     A=g_Y^{-1}=
                \begin{pmatrix}
                   1&b&0\\ b&1&-b\\0&-b&(3+b^2)/(1-b^2)
                \end{pmatrix}.                                    \tag{IC5}
\]
It has determinant three and satisfies \(A\ge(1-2\epsilon)\operatorname{diag}(1,1,3)\) by the quadratic cross-term bound. The first two columns have zero divergence, since \(b_x=b_t\) and \(b_y=0\). The ordinary normalized volume is Haar and the tuple
\[
                 F=\sqrt2\,(\cos x,\sin x,\cos y,\sin y)
\]
has energy one, rank two everywhere. On the orthogonal complement of the constant and these four functions the flat diagonal form with coefficients \(1,1,3\) has energy at least two by Fourier expansion. Thus \(1,F\) form the complete cutoff through one.

In the gradient-product algebra one can pair \(dx=\cos x\,d\sin x-\sin x\,d\cos x\) and the corresponding form for \(y\) and obtain \(b\), using only the measured periodic functions. Pairing \(dx\) with \(db\) then gives \(\epsilon\cos(x+t)\). Therefore \(\sin t,\cos t\) also belong by angle subtraction. The tuple enlarged by these two functions embeds \(Y\). Its record has minimum three by Theorem IC. The original rank-two tuple alone fails (IC1).

Now let \(X=Y\times S^1\) with additional angle \(\theta\), put \(\omega=g_Y(\partial_t,\cdot)\), and use the ordinary metric
\[
                     g_X=g_Y+\tfrac13(d\theta-\delta\sin\theta\,\omega)^2.
                                                                     \tag{IC6}
\]
Normalized volume is again Haar and \(X\to Y\) is a Riemannian submersion. Its horizontal lift of \(\partial_i\) is \(\partial_i+\delta\sin\theta\,\omega_i\partial_\theta\). Since \(A\omega=e_t\), for base functions \(h,k\)
\[
              \Gamma_X(h,k)=\Gamma_Y(h,k),\qquad
              L_X h=L_Y h-\delta\cos\theta\,\partial_t h .           \tag{IC7}
\]
The second identity follows by taking divergence with respect to the product volume. On a covector \((p,\nu)\) the inverse metric is
\[
        p^\top A p+2\delta\sin\theta\,p_t\nu+
                (3+\delta^2\sin^2\theta\,g_Y(\partial_t,\partial_t))\nu^2 .
\]
This is at least \(1-2\epsilon-\delta\) times the diagonal form of coefficients \(1,1,3,3\). Hence the same first tuple \(F\) still forms the complete nonconstant cutoff through one. The Euclidean rank of \(F\) remains two, and every gradient-product expression is the pullback of the identical expression on \(Y\), with the same joint law. Their maximum differential rank is three everywhere. Yet \(L_X\sin t\) varies with \(\theta\) at points with \(\cos t\ne0\). The augmented embedding tuple of \(Y\), pulled back to \(X\), fails the first-order condition in IC. Thus even a weighted three-dimensional realization is impossible for this all-order record.

**Twelve observations already exclude every ordinary competitor through dimension three.** Use \(u_1=\sin x,\ u_2=\sin y\) and \(u_3=\Gamma(u_1,u_2)=b\cos x\cos y\). With \(I=\{1,2,3\}\) these costs are \(1,1,2\). The three differentials are independent where \(\cos x\cos y\cos(x+t)\ne0\). The determinant and Hessian terms of (IC4) pull back unchanged from \(Y\). Since the residual vanishes on the ordinary three-manifold \(Y\), (IC7) gives
\[
       R_{I,3}=-\delta\cos\theta\,(\det A_I)\partial_t u_3,\qquad
       \langle R_{I,3},L_Xu_3\rangle
          =\frac{\delta^2}{2}\int_Y(\det A_I)(\partial_t u_3)^2\,d\mu_Y
          =\frac{225}{4096}\delta^2\epsilon^4>0 .
\]
Indeed \(\det A_I=3\epsilon^2\cos^4x\cos^4y\cos^2(x+t)\). Averaging first in \(t\) gives the factor \(3/8\) for the fourth power, and the two sixth powers average to \(5/16\) each. The residual costs ten letters and the other vector costs two. The scalar must be zero on every ordinary manifold of dimension at most three by (IC4). Thus the smooth minimum is exactly four already at order twelve, with the same six periodic sine and cosine functions of \(x,y,t\) in the gradient-generated algebra as on the three-dimensional source. This is an upper bound on the observation order needed to exclude smaller dimension. It does not assert that twelve is the first distinguishing order.

In fact the particular two sources differ already at order four. For the same \(u_3\), the difference \(\|L_Xu_3\|^2-\|L_Yu_3\|^2\) equals \((\delta^2/2)\int_Y(\partial_t u_3)^2\,d\mu_Y=\delta^2\epsilon^2/16>0\) by (IC7), and these two norms are determined at cost four. Thus the missing drift can be measured even though every joint law built from gradient products and no Laplace action agrees.
