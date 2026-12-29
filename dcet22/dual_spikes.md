# Finite intrinsic state cost with arbitrarily fast generator growth

## 1. Result

Use the full operator problem of [UD1](../dcet2/duality.md), with local multiplication generators from a smooth embedding \(x\), the exact nonnegative Laplacian \(L\) also of finite propagation, and the unit represented at a root. Write \(q(x)\) for the independence rank of its generated gradient algebra and \(q_*(g)\) for the minimum over all smooth embeddings as in [UD2](../dcet2/duality_dimension.md). In any such dual on a separated set with spacing \(a\) and arbitrary finite site dimensions write
\[
             E(R)=\|P_R L P_R\|,\qquad
         P_R=\mathbf1_{\{|s-o|\le aR\}}
\]
in the discrete presentation. This is the largest Rayleigh quotient among unit states supported within the root ball. It measures coefficient growth, in the sense of [LD](../dcet21/localdual.md).

**Theorem DS.** Given an arbitrary finite-valued function \(\Phi:[1,\infty)\to[1,\infty)\) bounded on compact intervals, and any integer \(d\ge4\), there is a smooth closed metric \(g\) on the \(d\)-torus with the following properties.

1. Its normalized volume and its complete first band through energy one, including the restricted action and every simultaneous moment of that band, agree with the square flat torus.
2. For the angular first-band embedding \(x_0\),
\[
                         q(x_0)=q_*(g)=d+2 .
\]
The optimum \(n+\beta=d+2\) for state dimensions \(O((1+|s-o|/a)^\beta)\) holds with that band at each integer \(1\le n\le d\).
3. For **every** smooth embedding \(x\) and **every** fully local operator dual of its generators with this metric, even with arbitrary unbounded finite site dimensions and any finite jump length,
\[
                         E(R)>\Phi(R)
                    \qquad\text{for all sufficiently large }R.    \tag{DS1}
\]
The starting radius can depend on the embedding and the dual. Section 7 strengthens this to order \(R^{d+2}\) eigenvalues above the threshold, even on individual diagonal blocks considered together. In particular selecting a different representation or a different finite embedding cannot restore any common polynomial growth bound if \(\Phi(R)=e^R\).

The same conclusion at a fixed embedding, with no minimization over embeddings, holds on one flat torus in every dimension \(d\ge1\) at \(q=d+2\). In contrast, analytic shears of the same intrinsic cost \(d+2\), on the same complete first band in dimensions \(d\ge4\), attain \(E(R)\asymp R^6\) by [LD](../dcet21/localdual.md). Thus even allowing all embedding coordinates to vary, the intrinsic state cost does not control the generator growth. The theorem imposes no bound on individual entries of the unbounded Laplacian in the definition of locality.

## 2. A family of disjoint arcs and a common finite algebraic rank

Replace \(\Phi\) by its nondecreasing majorant \(\sup_{1\le t\le R}\Phi(t)\). Choose positive reals \(b_1<1/8\) and \(b_{j+1}<b_j/4\), tending to zero sufficiently fast that
\[
                       b_j^{-2} \ >\ j\Phi(j^2)
                              \qquad(j\ge1).                      \tag{DS2}
\]
For the last angle variable used in the construction put \(t=\theta_4\) and \(z=\cos t\). Write \(P(z,b)=(z-b)(2b-z)\). Define a scalar function by the disjoint pieces
\[
              y(z)=
               \begin{cases}
                \exp(-1/P(z,b_j)),&b_j<z<2b_j,\\
                0,&\text{elsewhere}.
               \end{cases}
\]
On each positive piece, all derivatives of order \(\le m\) are bounded by \(C_m(1+P^{-2m})e^{-1/P}\) using the fixed bounds of the derivatives of \(P\). The positive supremum of \(P\) is \(b_j^2/4\), so all these derivatives tend to zero faster than any power of \(b_j\). The function is \(C^\infty\) across endpoints and at zero, with zero jets there.

Use the cometric of [UD3](../dcet2/duality_curvature.md)
\[
   A=I+\rho(e_1v^\top+ve_1^\top),\quad
   v=e_2\frac{1-y^2}{1+y^2}+e_3\frac{2y}{1+y^2},\qquad
                         0<\rho<1/2 .
\]
It has determinant \(1-\rho^2\), its columns have zero divergence and its eigenvalues lie between \(1-\rho\) and \(1+\rho\). Hence normalized volume is Haar, each first harmonic has energy one, and on the flat complement the Rayleigh quotient is at least \(2(1-\rho)>1\). This proves the complete first-band statement.

On all positive pieces simultaneously, formal rational expressions in \(z,b,y\) can be evaluated with \(b=b_j\), \(y=\exp(-1/P(z,b_j))\), ignoring points where a denominator vanishes. A polynomial vanishing on any tail of the pieces is zero formally. Indeed at each fixed \(b_j\) the exponential is transcendental over \(\mathbb R(z)\) on that open interval. A relation could be divided by its lowest exponential power. At the endpoint the remaining terms would force a nonzero polynomial coefficient of this power to vanish faster than every power of \(z-b_j\), impossible. Thus the coefficient polynomials vanish at infinitely many \(b_j\)'s, giving the asserted identity. In particular this algebraic independence is present on every neighborhood of \(z=0\) containing a one-sided interval of positive \(z\).

The formal derivation
\[
              \partial=\partial_z+q(z,b)y\partial_y,\qquad
                         q=P_z/P^2
\]
agrees with ordinary differentiation along each positive piece. With the additional sine function of \(t\) algebraic over \(z\), and the other \(d-1\) angles contributing at most \(d-1\) independent functions, the angular derivatives preserve a field of transcendence degree at most \(d+2\). All first-band gradient expressions restrict to this same collection of formal functions on the positive pieces. On the remaining open region \(y=0\) use just trigonometric functions. For any \(d+3\) algebra elements take a nontrivial polynomial relation on each region and multiply these two relation polynomials. The product works globally by continuity. This proves \(q(x_0)\le d+2\). For the algebraic field estimate one can work directly with abstract angular variables satisfying the circle equations and independent formal \(b,y\), so a relation in this formal field holds simultaneously on every piece, including at exceptional parameter choices by continuity or clearing the known nonvanishing denominators \(P,1+y^2\).

## 3. Three intrinsic invariants on the arcs

Write \(I_l=L^l\operatorname{Scal}_g\), \(l=0,1,2\). In this family formula (2) of UD3 gives
\[
     I_l=-4 C_\rho T^l\left((1-z^2)q^2 y^2/(1+y^2)^2\right),
           \qquad T=-(1-z^2)\partial^2+z\partial,\qquad
           C_\rho=\rho^2/(2(1-\rho^2)).
\]
These identities follow equally from the tangential slice calculation of UD3, with the angle \(\psi=2\arctan y\) and \(L\) on functions of \(t\) just \(-\partial_t^2\). In particular the \(I_l\) vanish identically where \(y\) is identically zero and vanish to every order at the endpoints.

They are algebraically independent rational functions of the three formal variables. For one explicit verification put \(A_0=(1-z^2)q^2\) and use
\[
         T_0 B=-(1-z^2)\big(B''+4qB'+(2q'+4q^2)B\big)
                           +z(B'+2qB)
\]
where the primes are ordinary \(z\)-derivatives at fixed \(b\). After removing the common nonzero factor, the three functions have leading \(y\)-terms \(y^2 A_l\), \(A_l=T_0^l A_0\), \(l=0,1,2\). The coefficient of \(y^5\) in their Jacobian in the columns \(z,b,y\) is the determinant of the three rows \((\partial_z A_l,\partial_b A_l,2A_l)\). At \((z,b)=(5/16,1/4)\) it equals
\[
                   \frac{247471075298817704468515660635995842665670246400}
                        {1162261467}\ne0 .
\]
This rational identity is reproduced by [the exact arithmetic check](dual_spikes_checks.py). The evaluation is in the formal variables before substitution, so the value \(b=1/4\) need not be among the chosen parameters. The Jacobian proves formal independence by the inverse function theorem. Section 2 then shows independence of the actual smooth invariants on any tail of the pieces.

For any smooth embedding \(x\), choose a coordinate projection chart of \(x\) around one point at \(t=\pi/2\), where the pieces accumulate. On this patch \(I_l\) belong to the localization of the gradient algebra by the determinant of the cometric of the selected coordinates, by [UD2, Section 3](../dcet2/duality_dimension.md). Choose \(d-1\) components of \(x\) with independent differentials on the tangential slice there and shrink to a product patch where their images contain an open set on every slice. Any dependence of these components with the three invariants would imply by slicing a polynomial dependence of the invariants on that tail, impossible. Thus \(q(x)\ge d+2\). Explicitly, localization does not increase the maximal finite independence rank. Clear common denominators of monomials of degree \(k\) in the fractions and use the monomial reduction argument of UD2b, bounding their span by \(O((1+k)^{q(x)})\) for any fixed finite list from the localized algebra. The case of infinite \(q(x)\) needs no such argument.

## 4. Eliminating many arcs by short differential words

The field of \(I_0,I_1,I_2\) has transcendence degree three, hence \(b\) is algebraic over it. Choose one fixed nonzero polynomial
\[
                    H(B,Y_0,Y_1,Y_2)
\]
with \(H(b,I_0,I_1,I_2)=0\) formally. We may choose it irreducible, or simply use that for each fixed real \(b_i\) the substitution \(B=b_i\) fails to give a nonzero polynomial in \(Y\) for at most finitely many choices of \(b_i\). Removing any real constant factors of the form \(B-b_i\) leaves the formal identity intact and gives nonzero specializations for all the parameters.

For the arbitrary embedding \(x\) fixed above write \(a_x\) for the determinant of the gradient matrix of the selected coordinate subtuple. Choose global expressions \(G_l\in\mathcal A_x\) and fixed positive integers \(N_l\) such that
\[
                       G_l=a_x^{N_l} I_l
                            \qquad\text{where }a_x\ne0 .
\]
Here the coordinate formulas used to compute the scalar curvature and Laplacian are universal and valid on every region where these same coordinates are regular. Their denominators are powers of the same determinant. Extra factors of the determinant can make both sides zero at the remaining points by continuity from the regular set and direct vanishing on the open singular set. Similarly, for some fixed \(N\) all the expressions
\[
                       B_i=a_x^N H(b_i,I_0,I_1,I_2)
\]
belong to \(\mathcal A_x\) globally. Their word costs as multiplication operators are bounded independently of \(i\) by the finite double commutator expressions of UD2, since \(b_i\) changes only scalar coefficients.

Consider the smooth vector
\[
                        v_j=G_0\prod_{i<j} B_i .
\]
Its support is contained in the closures of the pieces with index at least \(j\), by the individual formal identities and the vanishing of \(I_0\) off the pieces. It is nonzero on some open set arbitrarily far along this tail. On the chosen chart \(a_x>0\), and the nonzero polynomial \(Y_0\prod_{i<j}H(b_i,Y_0,Y_1,Y_2)\) cannot vanish identically on any tail by independence. It therefore has nonzero \(L^2\) norm. Its word length from the unit is \(O_x(j)\), with no condition on coefficients relative to that norm.

All the remaining arcs in the \(t\)-coordinate lie in two disjoint intervals, each of length at most \(C b_j\) around a zero of cosine. The vector has zero endpoint values in these enclosing intervals. The one-variable Dirichlet inequality on each interval, followed by integration in the other angles, gives
\[
                 \langle v_j,Lv_j\rangle/\|v_j\|_2^2
                                    \ge c_\rho b_j^{-2} .
\]
It suffices here to use uniform ellipticity and the volume identity. A full local dual transports every word vector of length \(k\) into a root ball of radius \(O(k)\) in units of spacing. Consequently \(E(C_{x,S}j)\ge c_\rho b_j^{-2}\). For arbitrary large \(R\), choose \(j=\lfloor R/C_{x,S}\rfloor\), enlarging the constant to at least one. Then \(j^2\ge R\) eventually. Equation (DS2) proves (DS1) at every sufficiently large radius.

For the matching state count through dimension \(d\), use the finite-field filtration of UD2 in the single \(t\)-variable with coefficients \(z,\sin t,C,S\) of this cometric and their angular derivatives. The field ranks on the positive and zero regions are at most three and one. More explicitly restrict the differential algebra generated by those four functions to its common formal field on the positive pieces and the trigonometric field on the zero region. These restriction maps together are injective by continuity and Section 2. The positive-field identities use denominators only in \(P,1+y^2\) and ordinary circle coordinates, so clearing in ambient field coordinates raises the formal degree by bounded amounts for each derivative. Applying [UD2, Section 4](../dcet2/duality_dimension.md) to the two fields gives one sequence of orthogonal layers with size \(O((1+R)^2)\) at level \(R\), containing the trigonometric polynomials and supporting all the required one-variable operations with bounded displacement. Combine with the remaining \(d-1\) Fourier coordinates as in UD3, merging surplus indices by summing their absolute values with the last layer to obtain each \(1\le n\le d\) and \(\beta=d+2-n\). This proves DS. \(\square\)

## 5. Fixed-embedding version on an ordinary flat torus

Use any \(d\ge1\), ordinary coordinate phases and just the additional smooth function \(y(z)\), \(z=\cos\theta_1\), as the specified embedding of the square flat torus. The formal derivative field again gives \(q\le d+2\). On the arcs
\[
            \frac{\partial_z y}{y}=\frac{P_z(z,b)}{P(z,b)^2}.
\]
In addition to \(z,y\), this last rational function is algebraically independent of them, since it is nonconstant in the independent variable \(b\). The corresponding actual derivative is \(-(\sin\theta_1)^{-1}\partial_{\theta_1} y\) and can be formed locally in the fraction field of the gradient expressions by the angular pairing formula. This proves equality of the rank on a tail and hence globally, including the remaining \(d-1\) independent angles. To eliminate piece \(i\) use the smooth factor
\[
       P(z,b_i)^2\partial_{\theta_1} y+
                  \sin\theta_1\,P_z(z,b_i)y .
\]
It costs a fixed number of words and vanishes on piece \(i\) and off all pieces. On any later piece it is not identically zero, since the rational functions \(P_z(z,b_i)/P(z,b_i)^2\) have different pole sets for these distinct disjoint arcs. Multiplying the first \(j-1\) factors by \(y\) gives the same lower bound as in Section 4. This example keeps the metric flat but uses an extra embedding coordinate outside the original first band.


## 6. Just one excess state exponent allows every prescribed power obstruction

The very fast construction above uses two independent variables beyond the smooth dimension. A different obstruction already starts with just one additional variable.

**Theorem DS1.** Let \(d\ge4\), \(m\ge1\) an integer. There is a smooth torus metric with the complete first band of DS and
\[
          q(x_0)=q_*(g)=d+1,\qquad
          E(R)\ \ge\ c_{x,S} R^{2m+2}\quad(R\ \text{large})        \tag{DS3}
\]
for every smooth embedding and every fully local finite-dimensional-site dual. At the angular first band the critical capacity is attained for all \(1\le n\le d\). In particular **no polynomial exponent depending only on \(d,q\)** bounds the required generator intensity at \(q=d+1\), even after varying the embedding. This assertion prescribes a power before choosing the metric. The stronger one-metric conclusion exceeding every prescribed function in DS uses \(q=d+2\).

For a fixed embedding with one added coordinate the same power obstructions occur in all smooth dimensions \(d\ge1\) with \(q=d+1\), on a single flat metric.

**Proof.** Use the same shear cometric as above, this time with just
\[
              y(z)=\begin{cases}
                         e^{-z^{-1/m}},&z>0,\\
                         0,&z\le0 .
                         \end{cases}
\]
The metric is smooth, has the same Haar volume, and gives the same complete first band by the same calculation. On the positive half the angular derivatives preserve the degree-two transcendence field in \(z,y\) enlarged by the algebraic functions \(z^{1/m},\sin t\). On the other half use trigonometric polynomials. Thus \(q(x_0)\le d+1\).

To check the intrinsic lower bound put \(w=z^{-1/m}\) and \(\partial_z=-w^{m+1}\partial_w/m\) on functions of \(w\), with \(y=e^{-w}\) and total derivative \(\partial_w y=-y\). Then
\[
              I_0=-\frac{4 C_\rho}{m^2}
                      (1-w^{-2m})w^{2m+2}\frac{y^2}{(1+y^2)^2}.
\]
The two formal variables \(w,y\) are independent on every positive arc, by the lowest exponential argument of Section 2. Remove the nonzero scalar and write \(A(w)=(1-w^{-2m})w^{2m+2}\). The leading \(y\)-terms of the resulting \(I_0,I_1\) are \(y^2A,\ y^2 B\), where \(B\) is obtained from \((-(1-z^2)\partial_z^2+z\partial_z)\) by applying it to \(A e^{-2w}\) and dividing by \(e^{-2w}\). At large \(w\),
\[
                        B/A\sim -4 w^{2m+2}/m^2 .
\]
Indeed derivatives of \(A\) and of \(w^{m+1}\) lose one power of \(w\) compared with differentiating the exponential. Thus \(B/A\) is nonconstant and the formal Jacobian in \(w,y\) has nonzero coefficient \(2(A' B-A B')\) at \(y^3\). This proves independence. The transverse-slice argument of Section 3 gives \(q_*(g)\ge d+1\). The same single-angle filtration with maximum field rank two, combined with the other Fourier coordinates, proves critical capacity for \(1\le n\le d\).

Fix an arbitrary smooth embedding \(x\). Choose \(a_x\) and \(N\ge1\) as in Section 4 at a point over \(t_*=\pi/2\). There is an actual global multiplier in its gradient algebra
\[
                         G=a_x^N I_0 .
\]
Since \(I_0\le0\) and \(a_x\ge0\), there is no cancellation in the tangential average \(\bar G(t)\) over the other \(d-1\) angles. On a fixed nonempty tangential box, \(a_x\) has a strictly positive lower bound for \(t\) close to \(t_*\). For each sufficiently large integer \(l\), let \(t_l<t_*\) be given by \(\cos t_l=l^{-m}\). Then
\[
              |\bar G(t_l)|\ge c\,e^{-2l},
                 \qquad t_*-t_l\le 2 l^{-m}.
\]
All derivatives of \(\bar G\) vanish at \(t_*\), as \(I_0\) is flat there. Taylor's integral remainder and Cauchy–Schwarz therefore imply
\[
       \|\bar G^{(2l)}\|_2
          \ge c\, e^{-2l} (2l-1)! (2 l^{-m})^{-2l+1/2}
          \ge c_1^{\,2l} l^{(m+1)2l}.
\]
Here the last constant may be decreased to absorb fixed powers of \(l\). The tangential average commutes with the shear Laplacian, whose restriction to such averages is \(-\partial_t^2\). Consequently \(\|L^l G\|_2\) is at least the displayed bound.

Set \(b_j=\|L^{j/2}G\|_2\). By the spectral theorem and Cauchy–Schwarz, \(b_j^2\le b_{j-1}b_{j+1}\) for \(j\ge1\). The Rayleigh quotient of \(L^lG\) equals \((b_{2l+1}/b_{2l})^2\), at least \((b_{2l}/b_0)^{1/l}\), hence at least \(c_2 l^{2m+2}\). The initial vector \(G\) has fixed finite word cost and each further \(L\) costs one. Thus \(L^lG\) fits in a root ball of radius \(O(l+1)\) under every proposed dual. Monotonicity yields (DS3) for every large radius.

For the fixed embedding on a flat torus include all angle phases and \(y(\cos\theta_1)\) as an extra embedding generator. The same derivative field gives the upper algebraic rank and the independence of \(y,z\) gives the lower. Use \(G=y\) in the Taylor argument, without requiring any curvature calculation. \(\square\)

The log-convexity step gives a general test. A single word vector with very high spectral moments forces high possible energies in balls of proportionate radii. An upper bound on \(E(R)\) is a regularity restriction on every vector obtainable by a finite word. State counting alone does not encode it.


## 7. Many high-energy states are forced simultaneously

The superpolynomial example of DS admits a stronger statement than (DS1). In **every** fully local dual of the metric just constructed, for any chosen smooth embedding, the finite compression \(P_R L P_R\) has at least
\[
                                  c R^{d+2}                        \tag{DS4}
\]
eigenvalues greater than \(\Phi(R)\) for all sufficiently large \(R\), for some \(c>0\) depending on the embedding and the presentation. In every presentation with \(n+\beta=d+2\), this is a positive proportion of all states in the ball. The same count, after changing \(c\), holds among the eigenvalues of **individual diagonal blocks** in the ball. In particular at optimal total cost it holds in annuli \(\{\eta R\le |s-o|/a\le R\}\) for some fixed \(\eta>0\).

**Proof.** In Section 4 use the \(d-1\) fixed tangential coordinates \(x'_1,\ldots,x'_{d-1}\) chosen from \(x\). Multiply \(v_j\) by every monomial through total degree \(j\) in these coordinates and in \(I_0,I_1,I_2\), with one common additional factor \(a_x^{N'j}\) clearing the invariant denominators. They are all word vectors of length \(O_x(j)\), by the same determinant localization as in that section. They are independent. Indeed a polynomial combination vanishing globally, restricted to the indicated product chart, gives
\[
         I_0\prod_{i<j}H(b_i,I_0,I_1,I_2)\,
                 Q(x'_1,\ldots,x'_{d-1},I_0,I_1,I_2)=0
\]
after division by a nowhere-zero determinant power there. At each fixed angle in the tail the first \(d-1\) variables range over an open set, so every coefficient in their formal expansion vanishes on that tail. Independence of the three invariants forces each polynomial coefficient, including the common nonzero multiplier, to vanish formally as a product. Hence \(Q=0\). This gives \(\binom{j+d+2}{d+2}\) independent vectors.

Every combination is supported on the same short arcs. The uniform Dirichlet lower bound \(c_\rho b_j^{-2}\) for the Rayleigh quotient thus holds on the whole span. The finite-dimensional variational principle, containment in balls of radius \(Cj\) and (DS2) give (DS4). The bound can even be multiplied by an arbitrarily large **fixed** factor in the threshold, since \(j^2\ge R\) eventually and the ratio \(c_\rho b_j^{-2}/\Phi(R)\) tends to infinity.

To pass to diagonal blocks, let \(D\) be one plus the uniform degree of the site graph, finite by packing independently of the state counts. For a positive block matrix \(T\) on any finite collection of sites, with at most \(D\) nonzero blocks in each row, block Cauchy–Schwarz gives
\[
                T\ \preceq\ D\,\bigoplus_{s} T_{ss}.
\]
Indeed the modulus of each cross term is at most the geometric mean of the corresponding two diagonal quadratic terms. Use the arithmetic mean and sum. Apply the bound to \(T=P_RLP_R\) at threshold \(D\Phi(R)\). At optimal total cost, the root ball contains at most \(C(1+R)^{d+2}\) states. Taking \(\eta\) sufficiently small removes at most half the lower count by discarding the smaller concentric ball, proving the annular version. \(\square\)

The conclusion is not a bound on a single pathological basis vector. For scalar sites at \(n=d+2\), if such a presentation exists, order \(R^{d+2}\) distinct diagonal coefficients in every sufficiently large annulus as above are forced to exceed the prescribed function at the outer radius. At finite block sizes the basis-independent version counts eigenvalues of the individual blocks.
