# LEA. Trace, separation and exact propagation cost on a meromorphic circle

**Audit.** [DE](dual_ends.md) passes for the full scalar or finite-block operator comparison on a closed connected manifold, with the multiplication tuple a smooth embedding, finite propagation also for its Laplacian and the unit supported at one root. The Hilbert space is complex for the two-ended existence statement. Sections 1–3 check the necessity, the meromorphic projections and the rooted construction. The later sections identify the exact linear coefficient of root-word dimension and the least possible scalar jump on a full half-line. We count jumps in units of the prescribed positive spacing.

## 1. The cut, the normalization and the formal trace

A set of sites separated from its infinite complement by a finite vertex cut has only finitely many incident crossing edges of the joint graph, by bounded degree. Each of these site spaces has finite dimension. Its orthogonal cut projection therefore commutes with every specified operator modulo matrices of finite support, even if dimensions grow without bound away from the cut. Every individual site vector is smooth, by iteration of \(L\) and smooth elliptic regularity. The finite vectors contain the coordinate polynomial orbit of the unit and are a core for \(L\) by approximation through two derivatives in an ambient embedding. Thus the commutator calculated on finite supports extends as required and the projection preserves the smooth domain by induction. The same calculation for a finite word uses only finitely many further neighbors of the cut.

The smooth-kernel division in dimension at least two is valid in coordinates \(u,v\) on both copies of a patch. The product \((v_1-u_1)p\) extends smoothly by the finite commutator. Its restriction to \(v_1=u_1\) vanishes off the diagonal, a dense subset there. Division by \(v_1-u_1\) therefore gives a smooth extension of the off-diagonal kernel over that patch. After subtracting it, all coordinate differences annihilate the distributional remainder, by smoothness of their products and vanishing off the diagonal. The remainder is a smooth multiplier by commutation and its value on the unit. Compactness modulo a projection forces that multiplier to be zero or one. This excludes a two-sided infinite separation for \(d\ge2\).

On the arclength circle the commutator of the nonnegative Fourier projection \(P_+\) with \(M_z\), \(z=e^{i\theta}\), takes \(z^{-1}\) to \(1\) and kills all other modes. Relative to normalized arclength its kernel is \(z(v)\), with the positive sign for the convention \([P,M_z]=P M_z-M_z P\). This verifies the diagonal normalization of DE1. The smooth remainder term in the trace is zero by cyclicity, and the commutator with a smooth multiplier is smoothing since only indices of opposite signs contribute. On Fourier input \(f=z^j,g=z^{-j}\), the trace in DE2 is \(j\), including negative integers, giving precisely the stated integral. The two unequal constant Fourier symbols exclude a real cut and permit at most two mutually orthogonal infinite sides. No uniform site multiplicity was used.

For the tensor argument at \(q>1\), the restriction of \(R_f\) to the diagonal is nowhere zero on the chosen regular interval. It is invertible already in the smooth function ring there. Separated finite sums determine actual algebraic tensors by choosing independent factors and enough evaluation points. The map to the tensor product over \(\mathbb C(f)\) then preserves the nonzero diagonal under multiplication. The contraction space of the tensor is finite-dimensional and invariant under every \(h\) by DE3. Cayley–Hamilton followed by multiplication of the tensor factors gives a polynomial relation on the interval after clearing denominators. Polynomial expressions in the local coordinate have no nonzero smooth annihilator there. Covering by finitely many intervals gives the global dependence bound.

At \(q=1\), the field interpretation can equivalently use the [function-field correspondence for smooth projective curves](https://stacks.math.columbia.edu/tag/0BXX) over \(\mathbb C\). This is an alternative reference for DE §4. Each real coordinate neighborhood on the circle yields a discrete valuation by the order of analytic germs. The value of a regular local coordinate minus its central value has order one, so that the value group is all of \(\mathbb Z\). The corresponding point of the normalization depends analytically on the parameter and is unramified in that parameter. Indeed choose a projective embedding of the normalization and a homogeneous coordinate nonzero at that point. The coordinate ratios then have nonnegative valuations, hence analytic germs giving the local lift, and the original coordinate with derivative nonzero shows immersion. The valuations are fixed by conjugation and the lifts agree on overlaps. Injectivity follows from the original embedding. Thus the image is one full oval. This does not by itself imply that the oval separates.

For regular \(h=b/c\) along this oval, the commutator identity with \(M_c\) is valid even if \(c\) vanishes at finitely many real points. Only injectivity on \(L^2\) is used. Smooth rank-finite outputs follow since the image of a dense smooth subspace under a bounded operator is dense in its range, and every linear subspace of a finite-dimensional space is closed. The adjoint argument uses \(\bar h=h^*\) on the oval. These facts suffice for the field-level trace identity.

### Formal trace verification

Fix the pair \(f,g\) and a generic \(t\) of DE §4. All finite poles of \(f,g\) lie above infinity of \(t\) by the leading-term choice at their pole set, so the symmetric polynomial construction of an integral equation over \(\mathbb C[t]\) applies. The polynomial module \(W=A E\) with \(E\) including the commutator ranges and their \(P\)-images is preserved by \(P\). This follows by expanding \(P a v\) one generator at a time and using \(P^2=P\). Over the PID \(\mathbb C[t]\) it is finite and torsion free. The finite-rank trace computed on it equals the Hilbert-space trace by restricting both calculations to the finite-dimensional range of the operator in question.

Choose a free polynomial basis. For sufficiently large row degree \(i\), the commutator with the shift gives \(P_{i,j+1}=P_{i-1,j}\) for every \(j\ge0\). The tails are constant along each diagonal and all sufficiently high positive offsets are zero by the finite polynomial degree of the column at degree zero. Thus the finite-row correction to the formal Toeplitz form has finite-dimensional range as an algebraic operator. No Hilbert norm estimate on this particular free basis is required. Multiplication of the symbols is legitimate since an omitted negative tail can affect only finitely many nonnegative output powers under a second series bounded above. The symbol \(D\) is idempotent and commutes with the two multiplication symbols \(F_1,G_1\).

Writing \(F_1=\sum F_j t^j\) and \(G_1=\sum G_k t^k\), the diagonal term on an input power \(t^l\) from the discarded tail in the commutator is \(\operatorname{tr}(G_k F_j D_{-j-k})\) exactly when \(k\le l<k+j\). The negative sign of the discarded tail is reversed when forming \([T(D),F_1]\). This gives the sum
\[
           \sum_{j,k} j\operatorname{tr}(G_k F_jD_{-j-k})
                  =[t^{-1}]\operatorname{tr}(D G_1 F_1').
\]
This checks the sign, ordering and derivative in DE5, including a constant \(F_1\) term contributing zero. A finite-rank perturbation changes the trace by zero since the two polynomial multiplication matrices commute.

After adjoining \(\mathbb C(t)\), the finite-dimensional module becomes a vector space over \(\mathbb C(t,f,g)\) by injectivity of every nonzero multiplier. Extending to a common Puiseux field at infinity splits it into scalar blocks. The extra commutator term from differentiating the moving basis cancels in the trace because \(DG_1\) commutes with \(F_1\). Each blockwise trace of the idempotent is a constant integer, independent of \(t\). Every local branch in the smaller field lifts to a place of the normalization \(X\). The differential \(g\,df\) is holomorphic there by hypothesis. In a local parameter with \(t=\tau^{-l}\) the coefficient of \(t^{-1}\) in \(g f'\) would contribute \(-l\) times that coefficient to the residue, which vanishes. This proves the asserted trace vanishing. Finally, the generic complex linear combination defining \(f\) can avoid all zero derivatives on the oval since the local kernel bundle has real dimension at most \(2m-1\) in its total space over the circle. Holomorphic differentials divided by \(df\) are regular there. The cohomological implication uses the [Hodge decomposition for closed Riemann surfaces](https://math.leidenuniv.nl/scripties/Raynor.pdf#page=47), followed by the elementary transverse-intersection test for a separating curve.


## 2. The orthogonal projection and the gauge

When \(C\) separates the normalized curve \(X\), reflection interchanges the two components of \(X\setminus C\). Thus the oval is the whole real locus. A meromorphic positive real one-form \(\omega\) on the oval can be made by uniform polynomial approximation of the smooth tangent coefficients in DE. Compactness preserves a strictly positive lower bound there. If \(\mu=r\omega\) is Riemannian probability volume, \(r^2\) is the meromorphic metric tensor divided by the square of the differential and by the constant squared total Riemannian length. In a regular coordinate with \(A=\Gamma(u,u)\) the expression for \(L\) is
\[
                    L=-A\partial_u^2-\tfrac12 A'\partial_u .
\]
Consequently \(h=\sqrt r\) need not be meromorphic on the full curve, but \(dh/h=\tfrac14 d(r^2)/r^2\) is meromorphic with no real poles. Thus conjugating \(L\) by \(h\) preserves meromorphic differential coefficients and formal self-adjointness for the new measure. This is the reason that the eventual root restoration in DE §6 cannot simply assume the gauged root is meromorphic.

For the separating morphism, see [Coppens, Introduction, pp. 1–2](https://arxiv.org/pdf/1109.2337#page=1) for Ahlfors's theorem and Gabard's sharpened degree bound. After changing the target real circle to \(|z|=1\), every point over that circle is real. The morphism cannot ramify there: a local power map of degree \(>1\) has nonreal preimages of some nearby real values. Compactness now supplies an unramified annulus about \(|z|=1\). Choose the orientation of the angular variable so that the fiber substitution for \(\omega\) is positive.

The ring of meromorphic functions with poles restricted to \(z^{-1}(\infty)\) is finite over \(\mathbb C[z]\), by stabilization of the successive jet quotients for the pole divisor of \(z\). Each quotient eventually has dimension \(\deg z\) by [Riemann–Roch, p. 15](https://rob-bocchino.net/Professional/riemann-roch.pdf#page=15). Multiplication by \(z\) is injective from each such quotient to the next since it raises all pole orders by the prescribed divisor. Thus the ring is free of rank \(\deg z\) and a basis gives independent evaluations on each real fiber. At a finite branch point its vector representation detects regularity just as at an unramified value: if one coefficient has a pole of maximal order \(k>0\), multiplication by \((z-z_0)^k\) and clearing other poles would give a ring element with all local vanishing orders at least those of \(z-z_0\). Division in the ring contradicts the nondivisibility of its coefficient of highest pole order. This verifies the vector rational representation with no omitted branch constraints.

The \(L^2\) norm is a positive definite rational Hermitian weight \(G\) by summing over the unramified fibers. Both \(G\) and \(G^{-1}\) are smooth bounded on the circle since the evaluation matrix is invertible. Thus the ordinary Hardy topology and the weighted topology agree. The finitely many zero conditions in DE §5 give continuous evaluations of interior jets. They have rational representing vectors in the ordinary Hardy inner product. For \(u=P F\), the ordinary nonnegative modes of \(G(F-u)\) belong to the span of these vectors. The negative modes of \(G u\) are precisely the finitely many rational principal parts from inside the disk, since a Taylor remainder of a Hardy function divided by the appropriate power of \(z-z_0\) stays in Hardy space. For instance its radial circle norms are uniformly bounded on circles near the unit boundary and the other radii are compactly interior after removal of the pole. It follows that \(P\) sends meromorphic vectors regular on the oval to such vectors, and also acts continuously on smooth vectors. Applying the same argument with \(1/z\) gives the opposite projection. Orthogonality of the two sectors is by residue cancellation on the closed side, including removal of the poles of \(\omega\). The finite algebraic codimension gives finite Hilbert codimension by density. Projecting the dense meromorphic space onto that finite orthogonal remainder now gives meromorphic vectors spanning it.

Each fixed meromorphic multiplication regular at the oval, and the gauged differential operator, preserve the two meromorphic sides modulo finitely many complex principal parts and jet conditions. Consequently the commutators have finite-dimensional meromorphic range on the meromorphic space. Smooth continuity extends this to all smooth inputs. The formal adjoint commutators have the same property, so taking their values on an orthonormal basis of the finite-dimensional smooth range gives a finite smooth-kernel representation on \(L^2\). These are exact commutators of the original gauged differential action.

## 3. Root restoration and the two tails

The finite meromorphic coefficients in \([T,M_{x_j}]\) act regularly on \(1\), on \(h\) by \([T,M_{x_j}]h=h\,Lx_j\), and on \(Ph\) by a multiple of \(Ph\) plus a meromorphic function regular on the oval. To check the last assertion expand the commutator with \(P\) on smooth vectors and commute the multiplier \(Lx_j\) past \(P\). All errors have meromorphic range by Section 2. The operator \(\sum_j [T,M_{x_j}]^2\) has nonzero principal coefficient everywhere on the oval by the embedding differential. Its ratio to the second-order part of \(T\) is a meromorphic function with neither zeros nor poles there. Matching the remaining order-one symbol by the \([T,M_{x_j}]\)'s uses the same nonvanishing gradient sum, so all coefficient and vector-field poles needed for the resulting expression of \(T\) are disjoint from the oval.

Retaining all three generators \(1,h,Ph\) avoids introducing real poles by a field-basis reduction. Multiplication of their coefficients by fixed meromorphic functions and differentiation by the finitely many meromorphic vector fields increase orders at each of finitely many poles by fixed amounts. Taking a divisor containing them and the commutator range poles gives the claimed raising bound for \(E_k\), then for \(E_k+PE_k\). The increment estimate follows by the map from the direct sum of three consecutive principal-part quotients, doubled after adjoining \(P\). Algebraic dependence among the three generators can only decrease this bound.

In the \(P\)-stable shells the self-adjointness relations give bounded lowering as well. The range of each commutator lies in a single finite initial block, so the two tails have no cross entries outside it. Each side is infinite by meromorphic functions of growing pole order in the corresponding component. Deleting empty shells from a side decreases the number of intervening states. A fixed finite initial block can therefore be based at the transported root \(h\), without changing bounded jumps of the remaining two-ended scalar basis. The domain is preserved since the smooth coordinate polynomials times \(h\) already give a core. This verifies the converse and the interpretation in terms of graph ends.


## 4. Exact linear word growth in every \(q=1\) system

Assume \(d=q=1\) and use the normalization and notations of DE. The following results do **not** assume that the oval separates. Write \(W_R\) for the algebraic span of words through length \(R\) in \(L\) and multiplication by the original coordinates \(x_i\), applied to \(1\). In any local parameter \(t\) at a complex point \(P\) let \(A(t)\) denote the coefficient of the meromorphic cometric, so
\[
                      L=-A(t)\partial_t^2-\tfrac12 A'(t)\partial_t.
                                                                    \tag{LEA1}
\]
This is a global meromorphic differential operator on the normalized curve since the cometric transforms by the square of the coordinate Jacobian. Formula (LEA1) follows by the chain rule from a real regular meromorphic coordinate, and so is valid also under local complex coordinate changes. In particular the order \(\operatorname{ord}_P A\) is independent of the choice of a local uniformizer.

Let \(S\) be the finite set of poles of the \(x_i\)'s or of the cometric. These are the only places where a pole can first be created by a word on the constant. For \(P\in S\) put
\[
      k_P=\max\big\{0,\ \max_i(-\operatorname{ord}_P x_i),\
                              2-\operatorname{ord}_P A\big\},
                   \qquad K=\sum_{P\in S} k_P .                    \tag{LEA2}
\]
Absent or zero functions contribute no pole. Every \(k_P\) is positive. A regular point of all the generators and of \(A\) contributes **nothing**, even when \(2-\operatorname{ord}_P A>0\), because ordinary differentiation creates no pole of a holomorphic function there. There are no points of \(S\) on the observed oval. Conjugation can have other fixed ovals, so parity of \(K\) is guaranteed in the separating case but not needed below.

**Theorem LEA1.** The exact asymptotic dimension and the optimal jump bound on the full half-line are
\[
           \dim_{\mathbb C} W_R= K R+O(1),\qquad
      \min_{\text{scalar duals on }a\mathbb N_0}\frac{J}{a}=K .   \tag{LEA3}
\]
The root may be prescribed at the origin in the optimal half-line construction. Neither the coefficients of the Laplacian nor the jump cap are required to be small in any asymptotic sense.

**Upper word bound.** Formula (LEA1) gives
\[
               W_R\subseteq L\left(R\sum_{P\in S} k_P P\right).
\]
Here \(L(D)\) in divisor notation means meromorphic functions with divisor at least \(-D\), with the zero function included. The bound applies also when the input is holomorphic and \(A\) has a pole. The elementary principal-parts dimension bound is \(1+KR\). Restriction of meromorphic functions to the real oval is injective by analytic continuation.

**Producing a pole at every active point.** Put \(W=\bigcup_R W_R\). It contains the complex gradient algebra \(\mathcal A_{\mathbb C}\) and is stable under its multipliers, since each gradient multiplication has a fixed finite expression by the double commutator. Its elements are meromorphic on \(X\). For a pole of \(x_i\) there is already a pole in \(W\). Suppose \(P\) is a pole only of \(A\), with \(k=2-\operatorname{ord}_P A\ge3\). Unless some member of \(\mathcal A_{\mathbb C}\) already has a pole there, take its semigroup of nonnegative valuations at \(P\). The group generated by these valuations is \(\mathbb Z\), since the fraction field is precisely \(F\) and \(P\) is a point on its normalization with normalized discrete valuation. Thus every residue class modulo \(k\) occurs in the semigroup. Indeed a submonoid of the finite additive group \(\mathbb Z/k\) is a subgroup. Pick a germ from that algebra of positive order \(m\equiv1\bmod k\).

In the local expansion \(A(t)=a_0 t^{2-k}+\cdots\) with \(a_0\ne0\), (LEA1) on a leading monomial \(t^m\) gives
\[
                       -a_0 m(m-k/2)t^{m-k}.
\]
Its only cancellations are at \(m=0,k/2\). No integer congruent to one modulo \(k\ge3\) is one of these two. Repeated applications thus reach a negative order without cancellation. This proves existence of an element of \(W\) with a pole at \(P\). A finite linear combination avoiding vanishing leading coefficients then gives one \(v\in W\) with pole orders \(n_P>0\) simultaneously at all \(P\in S\).

**A common raising operator.** Choose
\[
                     T=c_0 L+\sum_i c_iM_{x_i}
\]
such that on any input with a pole of positive order \(n\) at \(P\), the output has pole order exactly \(n+k_P\). To see this, if the derivative term realizes the maximum in (LEA2), its coefficient at the top new pole is \(-a_0 n(n+k_P/2)\) times the input leading coefficient and is nonzero. If a multiplier realizes the maximum its pole coefficient is nonzero. Thus for each \(P,n\) it suffices to avoid one proper hyperplane of coefficient tuples. Countably many hyperplanes cannot cover the complex coefficient space. The same \(T\) works for all later iterations. This choice has word cost one.

**Independent families in all principal parts.** Choose meromorphic functions \(g_{P,r}\), \(P\in S,\ 0\le r<k_P\), regular at \(S\), with
\[
     \operatorname{ord}_P g_{P,r}=r,\qquad
     \operatorname{ord}_Q g_{P,r}\ge k_Q\quad(Q\in S,\ Q\ne P).
\]
They exist by prescribing jets via Riemann–Roch with a sufficiently large allowed pole divisor away from \(S\). Explicitly the dimension difference after subtracting \(\sum k_P P\) from that large divisor is \(K\), exactly the number of required jet coordinates. Use **one common nonzero denominator** \(D\in\mathcal A_{\mathbb C}\) so all \(Dg_{P,r}\) belong to that algebra, by taking a product of finitely many denominators. No meromorphic multiplier outside the given algebra is added to the word list.

Take a fixed sufficiently large \(N\). The words or linear combinations
\[
           v_{P,r}=(Dg_{P,r})\, T^N v
\]
then have positive pole orders at all \(Q\in S\), since each individual order of \(Dg_{P,r}\) is fixed and there are finitely many of them. Put \(m_Q=n_Q+Nk_Q-\operatorname{ord}_Q D\). At \(P\) the order of the pole of \(v_{P,r}\) is \(m_P-r\), and at any other \(Q\) it is at most \(m_Q-k_Q\). Let \(C\) be a common bound on their word costs. For \(0\le l\le R-C\) use the \(K\) vectors \(T^l v_{P,r}\). At their own point \(P\) their pole orders are
\[
                  m_P+lk_P,\ldots,m_P+(l-1)k_P+1.
\]
All other starting-point families at this same \(l\), and every family at lower \(l\), have orders at most \(m_P+(l-1)k_P\) at \(P\). The greatest \(l\) in any relation therefore separates the families, and the distinct consecutive pole orders separate their entries. These \(K(R-C+1)\) vectors are independent in \(W_R\), proving the first assertion.

**Upper and lower propagation.** In any scalar dual on \(a\mathbb N_0\), a root located at \(a n_0\) sees at most \(1+n_0+R\lfloor J/a\rfloor\) sites through \(R\) jumps. Thus \(\lfloor J/a\rfloor\ge K\). For the converse, take an infinite periodic list \(P_j\) of period \(K\) consisting of each \(P\in S\) repeated \(k_P\) times. Let \(D_0=0\), \(D_j=P_1+\cdots+P_j\), and take \(L(D_j)\) restricted to \(C\). The first space consists of constants. Every increment has dimension at most one since only a single new principal-part coefficient is allowed. The flag contains all coordinate polynomials eventually, hence is dense and a core. Every generator takes \(L(D_j)\) to \(L(D_{j+K})\) by (LEA2), since \(D_{j+K}-D_j=\sum k_P P\) exactly. Order the resulting nonempty one-dimensional orthogonal increments starting with the constant and omit any zero increments. Self-adjointness gives the lowering bound, so no scalar jump exceeds \(K\) in this ordering. This proves LEA1. \(\square\)


## 5. A rank-two obstruction and the cost of real volume on a full line

Retain \(d=q=1\), and put \(\mathcal V\) equal to the algebraic span of all the sites in any complex scalar full local dual on \(a\mathbb Z\). Let \(p=\lfloor J/a\rfloor\) and let \(K\) be (LEA2).

**Theorem LEA2.** Always \(2p\ge K\). If any site vector is not meromorphic on \(X\) along the oval, then \(p\ge K\). Consequently \(p<K\) requires that the actual normalized arclength form extend meromorphically to \(X\), or equivalently that the meromorphic metric quadratic differential be the square of a meromorphic one-form up to a nonzero constant.

The stronger rank bound uses the ordinary formal classification of linear differential equations only for a rank-one quotient after ramification. We include the details because applying a differential word to an arbitrary site vector need not be the same as multiplying the vector by that word applied to the unit.

**Proof.** The first inequality follows from (LEA3) by the full-line count \(1+2pR\). The \(F\)-span \(\mathcal E\) of the sites in measurable functions on the oval has finite dimension. Indeed multiplication by a fixed nonconstant coordinate \(u\) costs one jump. Any \(r\) site vectors independent over \(F\) give \(r(R+1)\) independent vectors on multiplying them by the first \(R+1\) powers of \(u\). The starting vectors occupy a fixed finite set, so \(r\le2p\). The field acts because nonzero analytic denominators have only finitely many zeros. By the unit, \(F\subseteq\mathcal E\). Each \([L,M_u]\) acts on site vectors by
\[
                 [L,M_u]=(Lu)-2\Gamma(u,u)\partial_u ,
\]
so \(\mathcal E\) is a finite differential module over \(F\). For clarity the derivative is taken on arcs where \(u\) has nonzero differential and meromorphic coefficients are regular. These arcs have full measure after each finite list of exclusions. Equality of smooth expressions almost everywhere on an arc gives equality of their derivatives, so the derivative action is well-defined. It preserves the subspace \(F\) and gives a connection on \(\mathcal E/F\). Both the original multiplications and \(L\) have the indicated action on the quotient.

Suppose \(\mathcal E/F\ne0\). At each \(P\in S\) extend this differential module to the formal Laurent field of a local uniformizer \(t\). The formal scalar extension is an algebraic operation; no continuation of site functions off the oval is postulated. By the [Hukuhara–Levelt–Turrittin theorem, in the one-variable form recalled by Kedlaya, p. 1 and Theorem 2.3.3](https://arxiv.org/pdf/0811.0190#page=1), after adjoining \(t^{1/e_P}\) for some finite integer \(e_P\), a nonzero such differential module has a one-dimensional differential quotient. Use one of these quotient maps at each \(P\). For a vector \(v\in\mathcal E/F\) let \(v_P\) denote its scalar coordinate in that local quotient, in a chosen basis. At each point separately these coordinates are nonzero for some site vector, since the original site vectors span after extension. Put \(\nu=\operatorname{ord}_t\), now taking values in \((1/e_P)\mathbb Z\). In this trivialization the covariant Euler derivative is \(D=t\partial_t+B\) for a fixed formal series \(B\) with fractional exponents, possibly zero. The action in (LEA1) becomes
\[
       -t^{-2}A\left(D^2+
                    \left(\frac{tA'}{2A}-1\right)D\right).
\]
Set \(k_A=2-\nu(A)\), \(l=\max(0,-\nu(B))\), using \(l=0\) if \(B=0\). The possible pole increase of \(L\) is \(k_A+2l\). If \(l>0\), its leading coefficient on every nonzero input is the nonzero factor \(-a_0 B_{-l}^2\) times the input leading coefficient. If \(l=0\), on an input of valuation \(m\) the leading factor at the expected order is
\[
                  -a_0(m+B_0)(m+B_0-k_A/2).
\]
Here \(a_0\) denotes the nonzero leading coefficient of \(A\). Thus on the local quotient at \(P\) the generic raising operator \(T=c_0L+\sum_i c_iM_{x_i}\) has shift
\[
             k'_P=\max\left(k_A+2l,\max_i(-\nu(x_i))\right)
                            \ge k_P>0.
\]
Choose its coefficients avoiding cancellation simultaneously in the finitely many formal quotients, for each of the countably many possible input valuations wherever the leading coefficient is not forced to vanish. In particular at all sufficiently negative valuations the shift is exact. The only forced exceptions occur if the derivative shift strictly dominates all multipliers, \(l=0\), and one of the two displayed indicial roots is hit.

We claim there are site-linear combinations with arbitrarily negative valuation at each individual \(P\). Choose one site with nonzero local quotient. If \(\mathcal A_{\mathbb C}\) has a pole there, multiply by powers of that element, which preserves \(\mathcal V\). Otherwise \(k_A\ge3\), and the nonnegative valuation semigroup of \(\mathcal A_{\mathbb C}\) realizes every integer residue class modulo \(k_A\) as in Section 4. In the case \(l>0\) there is no indicial exception. For \(l=0\) choose a multiplier in that algebra shifting the starting valuation to avoid both exceptional residues modulo \(k_A\). At most two integer shifts modulo \(k_A\) can be excluded, even when the starting valuation is fractional. Iterating \(T\) now produces arbitrarily negative valuations. Thus a generic finite linear combination \(\hat v\in\mathcal V\) can be chosen past all indicial exceptions simultaneously at the finitely many points.

Use the same functions \(g_{P,r}\) and common clearing denominator as in Section 4. Taking \(N\) sufficiently large, the projected vectors \((D_{\rm clr}g_{P,r})T^N\hat v\) have arbitrarily deep local poles at all of the chosen quotients. Their orders at their own point \(P\) are \(m'_P-r\) for one common \(m'_P\), and at every other \(Q\) they are at most \(m'_Q-k_Q\). Iterating \(T\) then raises orders by exactly \(k'_P\) at each \(P\). The \(k_P\) distinguished orders at length \(j\) remain strictly above all orders at the same place from shorter lengths and the other families at that length, since \(k'_P\ge k_P\). The same greatest-length proof now yields \(KR-O(1)\) independent images in the quotient \(\mathcal E/F\) from vectors in the span of the sites within index radius \(p R+O(1)\) of the root. The fixed initial support may be larger than the root but is finite. The \(KR-O(1)\) independent scalar word vectors of Section 4 lie in \(F\), so the total rank in that radius is at least \(2KR-O(1)\). This proves \(p\ge K\).

Finally suppose \(p<K\). All site vectors then lie in \(F\) on the oval, and are regular there by smoothness. The diagonal of the finite-support cut commutator \([P,M_f]\) for any real nonconstant coordinate \(f\) is a finite sum of products of meromorphic site vectors with conjugates, and so is meromorphic on \(X\). Write this diagonal as \(D_f\). By (DE1) the smooth remainder makes no diagonal contribution and
\[
                     D_f\,d\mu=\frac{df}{2\pi i}
\]
for the chosen oriented Fourier tail. Since \(df\ne0\) on an open arc, \(df/(2\pi i D_f)\) is a meromorphic differential agreeing with normalized arclength there and hence on the real oval, by analyticity, with no real pole. This proves the last conclusion. \(\square\)
