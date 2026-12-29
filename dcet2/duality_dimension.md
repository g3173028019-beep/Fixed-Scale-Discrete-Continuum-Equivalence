# The exact growth cost of local multiplication and a local Laplacian

This chapter uses [the operator duality and notation of UD1](duality.md). All manifolds here are smooth, connected, compact without boundary, and of dimension \(d>0\). No analyticity is assumed. Both the multiplication generators and the positive Laplacian now have to act by finite-propagation matrices. We call this the fully local case. Matrix entries of the Laplacian can grow. The jump bound concerns their locations.

## 1. Two separate dimensions and one sharp cost

For a smooth embedding \(x=(x_1,\ldots,x_m)\) of \(M\) define \(\mathcal A_x\) to be the smallest unital real subalgebra of \(C^\infty(M)\) containing the \(x_i\) and closed under
\[
              \Gamma(f,h)=g^{-1}(df,dh).
\]
Let \(q(x)\) be the supremum of sizes of algebraically independent families in \(\mathcal A_x\) over \(\mathbb R\). This is **ordinary** algebraic independence of functions. A polynomial relation must hold on all of \(M\). The algebra can have zero divisors. At least \(d\) coordinates are independent because an immersion has a coordinate projection onto an open set near each point. The definition is intrinsic to the recovered space of generating functions and metric. Any change of basis modulo constants gives the same algebra.

Write \(W_R\) for the real span of \(w1\) over all words of length at most \(R\) in \(M_{x_1},\ldots,M_{x_m},\Delta_g\), including the empty word. These are differential and multiplication operators, with unrestricted products on smooth functions. Define the capacity of a discrete array within a root ball by
\[
   C_S(R)=\sum_{|s-o|\le aR}\dim H_s .
\]
If \(\dim H_s\le C(1+|s-o|/a)^\beta\) for \(\beta\ge0\), elementary packing gives \(C_S(R)=O((1+R)^{n+\beta})\). The placement dimension \(n\) and the growth exponent \(\beta\) of the number of states at a site are separate costs.

**Theorem UD2.** For every such metric and embedding the following statements hold.

1. When \(q=q(x)<\infty\),
   \[
                        \dim W_R\asymp R^q .                          \tag{1}
   \]
   When \(q=\infty\), the ratio \(\dim W_R/R^p\) tends to infinity for every fixed \(p\).
2. Every fully local dual satisfies \(C_S(cR)\ge\dim W_R\) for a constant \(c\). In particular \(n+\beta\ge q\). Scalar sites or uniformly bounded site dimensions force \(n\ge q\).
3. If \(q<\infty\), a fully local dual exists on the half-line \(a\mathbb N_0\) with at most \(C(1+k)^{q-1}\) states at site \(ak\). The root is one-dimensional. Thus \(q\) is the exact minimum of \(n+\beta\) when both may vary. It is also the least polynomial exponent of \(C_S(R)\). With unrestricted finite site dimensions a half-line always suffices, even if \(q=\infty\).

For a manifold with no specified embedding, minimize \(q(x)\) over all smooth embeddings into finite-dimensional real spaces. The resulting integer or infinity, written \(q_*(g)\), has exactly the same minimum-cost interpretation. The minimum is attained whenever finite because the possible finite values are positive integers. The embedding is allowed to vary across models. For a given model with UD1 the recovered \(x\) is forced by the input observables. Thus the two versions distinguish matching a specific observable space from asking whether any finite space can work.

The cost theorem is exact for \(n+\beta\). It does not infer a scalar realization in \(q\) Euclidean coordinates by unfolding a block of growing dimension. A dense matrix inside such a block can make that operation impossible with bounded jumps. [UD3 and UD4](duality_curvature.md) include sharp scalar examples and embedding-independent obstructions.

## 2. Necessity and the word lower bound

On smooth functions,
\[
                 M_{\Gamma(f,h)}
                 =-\tfrac12[[\Delta_g,M_f],M_h].                    \tag{2}
\]
Consequently every multiplier from \(\mathcal A_x\) is the action of a finite linear combination of words. In a fully local array the words act on the finite-support vectors, which remain finite-support after each factor. On the root these actions agree with the smooth words by the unitary, including at each intermediate stage. The multiplier identity also yields finite propagation of the resulting bounded multiplier on the whole array. Indeed \(M_f\) for smooth \(f\) preserves \(\operatorname{Dom}\Delta_g=H^2(M)\) and (2) extends there by smooth approximation. Induct on the construction of \(f,h\) from the generators.

For \(k\) algebraically independent elements choose a finite common length bound \(b\ge1\) on their word expressions as multipliers. All their monomials of total degree at most \(r\) applied to \(1\) are independent in \(L^2(M)\), by full support and continuity. Hence
\[
                         \dim W_{br}\ge {r+k\choose k}.              \tag{3}
\]
This proves the lower bounds including the infinite case. All length-\(R\) words from the root fit within distance \(JR\) for a common propagation bound \(J\). Real independent smooth functions remain complex independent after complexification, so the site count also holds for complex spaces.

With unrestricted finite blocks, place \(W_R\ominus W_{R-1}\) at \(aR\), complexifying if necessary. Each operator raises length by at most one, so symmetry gives a block matrix of width one. The union contains all coordinate polynomials and is dense. Transport the actual self-adjoint Laplacian with its domain to this decomposition. Finite sums of blocks are a core, since they contain all polynomials and ambient polynomial approximation through two derivatives approximates every smooth function in graph norm. This construction already gives an exact unrestricted comparison. The bound on individual blocks in UD2 needs an additional argument.

## 3. Smooth functions and their finitely many differential fields

Assume \(q<\infty\). Take a finite cover by coordinate charts \(U\) in which \(u_1,\ldots,u_d\) are a subtuple of \(x\). On such a chart put
\[
       a^{ij}=\Gamma(u_i,u_j),\qquad D=\det(a^{ij})>0,
       \qquad B_U=(\mathcal A_x|_U)[D^{-1}].
\]
The algebra \(B_U\) is stable under the commuting partial derivatives \(\partial_i=\partial/\partial u_i\), since
\[
                 \partial_i f=\sum_j(a^{-1})_{ij}\Gamma(u_j,f)
                         \quad(f\in\mathcal A_x|_U),                 \tag{4}
\]
and derivatives of \(D^{-1}\) are in the localization. Conversely \(B_U\) is generated as a differential algebra over \(\mathbb R\) by just the restrictions of the \(x_i\), the \(a^{ij}\) and \(D^{-1}\). This follows inductively from \(\Gamma(f,h)=a^{ij}\partial_i f\,\partial_j h\). The local Laplacian
\[
          \Delta_g f
          =-a^{ij}\partial_i\partial_j f
             +\left(-\partial_i a^{ij}
                +\frac{a^{ij}}{2D}\partial_iD\right)\partial_j f      \tag{5}
\]
preserves \(B_U\). All the local scalar curvature invariants \(\Delta_g^\ell\operatorname{Scal}_g\) belong to \(B_U\) as well, by the coordinate formulas for the Levi-Civita connection and curvature.

We use the [partial Ritt–Raudenbush theorem, Theorem 2.36](https://math.berkeley.edu/~reiddale/differential_algebra_notes.pdf#page=18) and [finite prime differential decomposition, Proposition 2.40](https://math.berkeley.edu/~reiddale/differential_algebra_notes.pdf#page=20). Equivalently see [Hubert, Theorem 1 and Corollary 1](https://algo.inria.fr/seminars/sem97-98/hubert.html). The differential polynomial ring in finitely many differential generators over the characteristic-zero constant field, with finitely many commuting derivations, has the ascending chain condition on radical differential ideals. Its evaluation kernel in \(C^\infty(U)\) is a radical differential ideal because a function with a vanishing positive power is zero. It is an intersection of finitely many prime differential ideals. Thus \(B_U\) injects, respecting all the derivatives, into a finite product of differential fields \(F_\alpha\), the fraction fields of its prime differential quotients. This step handles the possible zero divisors of smooth functions.

Each \(F_\alpha\) has transcendence degree \(h_\alpha\le q\). Indeed the field is generated as an ordinary field by the image of \(\mathcal A_x\), since \(D\) becomes invertible. Independent elements chosen among those generators lift to independent elements on \(M\). The \(d\) coordinates in (4) stay independent in every field since their derivatives are the identity matrix, so \(h_\alpha\ge d\).

Here is a useful elementary finiteness point. A field \(F=F_\alpha\) with finite ordinary transcendence degree \(h\), generated as a differential field by a finite tuple \(y\), is a finite extension of \(\mathbb R(t_1,\ldots,t_h)\) for a transcendence basis \(t\). In fact, adjoin \(y\) and all \(\partial_i t_j\) to \(\mathbb R(t)\), obtaining a finite algebraic extension \(E\) inside \(F\). For every \(v\in E\), differentiate its minimal polynomial over \(\mathbb R(t)\). Its derivative with respect to the polynomial variable does not vanish at \(v\), by characteristic zero. Solving the resulting equation gives \(\partial_i v\in E\), because derivatives of the coefficients are already in \(E\). Hence \(E\) is a differential field containing \(y\), and \(F=E\).

## 4. A filtration with the sharp shell bound

Work in one field \(F\). Choose a basis \(e_1=1,\ldots,e_s\) over \(\mathbb R(t)\). In this basis each required multiplication by a coordinate or by a coefficient of (5) has a matrix of rational functions of \(t\). A derivation \(\partial_i\) on coefficient vectors has the form
\[
                    B_i(t)+\sum_{\ell=1}^h C_{i\ell}(t)
                                  \frac{\partial}{\partial t_\ell}.
\]
The columns of \(B_i\) come from \(\partial_i e_j\), and \(C_{i\ell}\) represents multiplication by \(\partial_i t_\ell\). Choose one nonzero polynomial \(P(t)\) clearing all denominators of these finitely many matrices. Let \(p=\deg P\), and let \(b\) bound the degrees of all numerator polynomials after this choice.

For a sufficiently large integer \(c\), define
\[
       V_R=P^{-R}\sum_{j=1}^s e_j\mathbb R[t]_{\le cR},
                       \qquad R\ge0 .
\]
The spaces are nested when \(c\ge p\). Every listed multiplication sends \(V_R\) to \(V_{R+1}\) when \(c\ge b\). A derivative of \(N/P^R\) has denominator \(P^{R+1}\) and numerator of degree at most \(cR+p\). After multiplying by any matrix entry the common denominator \(P^{R+2}\) and numerator degree at most \(cR+p+b\) suffice. Thus \(c\ge p+b+1\) gives \(\partial_i V_R\subset V_{R+2}\) and \(\Delta_g V_R\subset V_{R+5}\) via (5). In this notation \(\Delta_g\) on a field means the differential expression induced by that chart. The ordinary dimension and its increment are
\[
             \dim V_R=s{h+cR\choose h},\qquad
             \dim(V_R/V_{R-1})=O((1+R)^{h-1}).                      \tag{6}
\]

Take the finite product of all these filtrations across the charts and fields. To pass back to the manifold take
\[
    \mathcal C=\{f\in C^\infty(M,\mathbb R): f|_U\in B_U
                                 \text{ for every chosen chart}\}.
\]
Restriction followed by the field maps gives an injective linear map \(\iota\) on \(\mathcal C\). It intertwines all the listed global multiplications and \(\Delta_g\) with their componentwise formulas. Let \(E_R\) be the preimage of \(\prod_\alpha V_{\alpha,R}\) in \(\mathcal C\). Consequently \(W_R\subset E_{5R}\), since \(1\in E_0\), and
\[
        \dim E_R=O((1+R)^q),\qquad
        \dim(E_R/E_{R-1})=O((1+R)^{q-1}).
\]
For the last inequality the quotient injects into the product of the ambient quotients. No rational expression with a pole is used as an \(L^2\) function. Only actual globally smooth functions enter \(E_R\). This is important even for an analytic metric.

Replace \(E_0\) by \(\mathbb R1\), leaving \(E_R\) for \(R\ge1\) unchanged. Place \(E_R\ominus E_{R-1}\) at \(aR\), omitting zero layers. The raising bound of five and symmetry give a common propagation bound \(5a\). Density and the operator core follow just as for \(W_R\). If one wants every site on the half-line occupied, deleting empty layers and shifting down later layers only decreases jumps. In fact, there cannot be five consecutive empty layers, since the space before them would be invariant under the generators and contain the dense cyclic orbit. Thus reindexing changes the growth estimates by at most a constant. This proves the upper bounds and UD2.

## 5. The critical value and the role of locality

**Corollary UD2a.** The equality \(q(x)=d\) holds exactly when the embedded manifold and the metric in the coordinate-projection charts are Nash. Concretely, take a finite cover by small coordinate balls as above. All the remaining coordinate functions and all the entries \(a^{ij}\) must be algebraic functions of \(u\) on each ball. For smooth functions here, this is equivalent to being real analytic and satisfying nontrivial polynomial equations in \((u,f)\).

Indeed, if \(q=d\), the global \(u\)'s are independent and each additional function in \(\mathcal A_x\) is algebraic over them. Smooth solutions of a nontrivial polynomial equation on a ball are Nash, by the analytic regularity statement recalled in [Campesato, Fukui, Kurdyka and Parusiński, p. 4](https://arxiv.org/pdf/1807.05160#page=4). Conversely, algebraic analytic functions on such a ball have algebraic derivatives by differentiating minimal polynomials in their function field. Thus all entries in \(\mathcal A_x\) are algebraic over the \(d\) coordinates on each ball. Every \(d+1\) functions satisfy a polynomial relation there. Multiply the nonzero relation polynomials from the finitely many balls to obtain one global relation. This proves the criterion. In particular \(q_*(g)=d\) exactly when some smooth embedding makes the metric and image Nash. A metric with a flat open set and nonzero curvature elsewhere cannot have this property, since a connected analytic metric has analytic curvature.

**Corollary UD2b.** If the Laplacian is allowed arbitrary propagation and the embedding may be chosen, every smooth metric has minimum total exponent \(d\). The lower bound already follows from the independent \(d\) coordinates. By [Nash–Tognoli](https://arxiv.org/abs/2302.04673) choose a smooth identification with a compact nonsingular real algebraic set, carrying the given metric along it. Its coordinate polynomials have algebraic dimension \(d\), by the local algebraic implicit functions and the finite-cover argument. Orthogonalize by polynomial degree. Multiplication has width one, and the Laplacian is transported with its exact domain. The sites at degree \(R\) have dimension \(O((1+R)^{d-1})\), as follows directly.

For a finite generating list of algebraic dimension \(d\), choose a nonzero relation on every sublist of size \(d+1\). Use graded lexicographic leading monomials. Let \(B\) exceed every exponent in all these leading monomials. A monomial with \(d+1\) exponents at least \(B\) is divisible by one of the leading monomials and reduces to smaller monomials without increasing degree. Modulo degree \(R-1\) the degree-\(R\) survivors have at most \(d\) exponents at least \(B\). Their number is \(O((1+R)^{d-1})\) by fixing the bounded exponents and distributing the remaining degree. The same argument applies to an arbitrary fixed embedding with the algebraic dimension of the coordinates alone in place of \(d\).

The two corollaries isolate a genuine effect of spatial locality for the generator. They concern an exact duality preserving the entire represented algebra. They impose no obstruction on a protocol that only compares finitely many compressed products or selected heat observations.
