# Singular full-rank bands recover a finite isometric quotient

## 1. A regular point suffices

Use [V](lead_valence.md) under its weaker frame hypothesis. In particular we assume that one finite tuple in the observed gradient algebra \(\mathcal A\) has differential rank \(d=\dim M\) somewhere. This holds also when a complete band embeds an open patch and becomes singular elsewhere. No transitivity is assumed.

**Theorem AQ.** The source admits an analytic atlas in which its metric and every member of \(\mathcal A\) are analytic. There is a closed connected finite Riemannian cover \(\widehat M\) of \(M\) and a finite isometric group \(G\) acting on \(\widehat M\), such that on lifting the functions to this cover
\[
               \mathcal H=L^2(\widehat M)^G .
\]
The group can have fixed points. Equality here is by pullback in probability volume. All recovered word operators and their full smooth domains agree with the restrictions to this invariant space. Its band is the complete invariant cutoff, and the equality of the recovered functions in \(\mathcal A\) distinguishes the \(G\)-orbits at least over the regular locus. The smooth reached functions distinguish the orbits everywhere. The last assertion allows the full recovered smooth domain, including Laplace operations.

Thus the problem with singular full-rank observations has a canonical finite quotient presentation in the sense of [RQ](../dcet2/rigidity.md), with ordinary invariant probability volume. This does not give the same assertion for arbitrary rank-deficient data. A finite cover of a smooth competitor need not itself pass the original cutoff, since the covering may add low directions.

## 2. Radial analyticity in normal charts

For a point \(p\) and \(f\in\mathcal A\), write \(P_j(v)\) for the homogeneous degree \(j\) Taylor term of \(v\mapsto f(\exp_p v)\) at zero. This is a polynomial on \(T_pM\). By V, for each \(v\), the entire real line function \(t\mapsto f(\exp_p(tv))\) has a finite trigonometric expansion. Thus \(\sum_j P_j(v)t^j\) has infinite radius and gives that function everywhere on the real line.

For completeness, the multivariate sum is analytic on a ball. The closed sets \(\bigcap_j\{|P_j(v)|\le m\}\) over positive integers \(m\) cover the tangent space. One contains a real box with interior. On identifying the box with \([-1,1]^d\) by affine change, the tensor Chebyshev coefficients have modulus at most \(2^d m\) by cosine orthogonality. They vanish when any individual degree exceeds \(j\). On any fixed bounded complex polydisk the recurrence \(T_{l+1}=2zT_l-T_{l-1}\) bounds the Chebyshev terms exponentially in \(l\). In original coordinates on the unit complex polydisk this gives \(\sup|P_j|\le C^{j+1}\) for one \(C\). Homogeneity now yields normal convergence on a small complex ball. The sum there on real inputs agrees with the original function by the radial formula. This argument does not presuppose an analytic metric.

Fix the tuple \(u=(u_1,\ldots,u_d)\) and cometric matrix \(A\) of V. In normal coordinates \(v\) about any \(p\), let \(J=D_v u\). On a common small ball \(J\) and \(A\) are analytic. The smooth cometric in these coordinates satisfies
\[
                 (\det J)^2 g_v^{-1}=\operatorname{adj}(J)
                                   A\operatorname{adj}(J)^\top .
\]
The determinant is nonzero on a dense set by V. A smooth quotient of analytic functions by a nonzero analytic germ is analytic. Indeed the product identity holds on formal Taylor series. Choose a regular last direction for the denominator and use [Weierstrass division](https://encyclopediaofmath.org/wiki/Weierstrass_theorem) for convergent series. The analytic remainder vanishes formally by uniqueness of formal division, hence vanishes. The analytic quotient agrees with the smooth function on a dense open set. Thus \(g_v\) is analytic throughout the small ball.

Transitions are local isometries of analytic metrics. They are analytic by expressing them in sufficiently small exponential charts with a linear map between the tangent spaces, since the geodesic equation now has analytic coefficients. The argument for any fixed \(f\) uses normal charts about all points, so \(f\) is analytic in the resulting atlas.


## 3. Continuing the regular sheets

Lift to the complete simply connected universal Riemannian cover \(\widetilde M\). Denote its deck group by \(\Gamma_0\), and let \(\Gamma_1\) be the group of all isometries preserving the lifts of the original letter tuple \(F\) pointwise as functions. These preserve all gradient expressions. They include \(\Gamma_0\).

If regular points \(x,y\) on the universal cover agree on all gradient expressions, choose \(d\) such expressions serving as local coordinates at \(x\). Their cometric determinant has the same nonzero value at \(y\). In these coordinates every partial derivative preserves the algebra localized at that determinant, by (V3). Hence all jets of the metric and the letters agree. By analyticity the coordinate identification is a local isometry preserving the letters. It extends to a global isometry of the universal cover by analytic continuation of isometries on complete simply connected analytic manifolds, as in [Theorem 2.22](https://metaphor.ethz.ch/x/2018/fs/401-3226-00L/symmetric_spaces_notes.pdf#page=12). The identity theorem extends preservation of the letters. Thus \(\Gamma_1\) is transitive on each such regular fiber.

Fix one regular lift \(x\). Its stabilizer in \(\Gamma_1\) is trivial by the local coordinates and uniqueness of an isometry with given germ. The fiber of the full gradient data at its projection in \(M\) is closed. Every point in the fiber has the same positive coordinate determinant, so every point is isolated in that fiber. Compactness makes it finite. Since points in each fiber of the universal covering differ by a deck transformation, evaluation at \(x\) gives an injection from \(\Gamma_0\backslash\Gamma_1\) into this finite set. Thus \(\Gamma_0\) has finite index. Its core \(K=\bigcap_{\gamma\in\Gamma_1}\gamma\Gamma_0\gamma^{-1}\) is normal and of finite index in both groups. The quotient \(\widehat M=\widetilde M/K\) is a finite Riemannian cover of \(M\), and \(G=\Gamma_1/K\) acts isometrically and effectively. Its subgroup \(\Gamma_0/K\) has quotient \(M\).

## 4. Recovering the invariant system

There is a countable generating family of gradient expressions. Start with the finitely many original letters, the unit, and close under products and \(\Gamma\). Take the real span of these countably many functions, using bilinearity. They distinguish the \(G\)-orbits on the open set where the fixed tuple of Section 2 has positive cometric determinant. On each compact subset defined by a lower bound \(1/l\) on that determinant the functions induce a continuous injection of the compact quotient into a countable product of real lines. This is a topological embedding. Their generated completed sigma field is therefore the invariant one modulo the null complement of the union. The pullback of the reached space is the full invariant space by Section 2 of V. Heat and multiplication commute with the pullback, as is seen first on smooth eigenfunctions, then by density. Spectral calculus also identifies every power domain. Smooth invariant functions separate all distinct finite orbits by averaging smooth cutoffs. Since these functions descend to \(M\), they belong to the pulled-back smooth reached domain. This proves AQ.

## 5. Sharp dimension costs and the limitation of rank alone

Assume one comparison in the high-rank regimes of V. The dimension of the smooth quotient can also be read from the reached eigenvalue count. It grows as \(\lambda^{d/2}\) up to constants. The upper bound is ordinary Weyl counting on \(M\). For a lower bound take a small coordinate ball on \(\widehat M\) about a regular point, disjoint from all its other translates. Place \(cR^d\) disjoint smooth test bumps there at scale \(1/R\), and average each over the group. The Rayleigh quotient of their entire span is at most \(C R^2\), by disjoint support and bounded metric coefficients. The min–max principle gives the lower bound. The least dimension of an ordinary smooth representative lies in \(\{d,d+1,d+2\}\) by RQ, and is exactly \(d\) in the present setting because \(M\) was such a representative.

This last observation does not force the discrete dimension to be \(d\). Its lower bound is \(d+1\) by [C](../dcet2/lead_cost.md). The finite quotient conclusion concerns the smooth completion, and does not prescribe any positions for the sites.
