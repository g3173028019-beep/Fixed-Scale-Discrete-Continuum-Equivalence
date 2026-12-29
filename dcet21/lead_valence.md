# A one-step test from measured spectral blocks

## 1. Hypotheses and conclusions

Use the [all-order protocol](../dcet2/lead_frame.md) on a closed connected smooth Riemannian manifold \(M\) of positive dimension \(d\) with probability volume. The complete finite band has centered real eigenletters \(F=(f_p)\) and the unit. The reached space \(\mathcal H\) is generated from \(1\) by positive-gap half words. It reduces the nonnegative Laplacian \(L\) and the multiplications \(M_p\). Write \(H_\lambda\) for its energy spaces and \(\Pi_\lambda\) for their projections. They are recovered up to simultaneous isometry. Put
\[
    \mathcal A=\operatorname{alg}_{1,\Gamma}(F),\qquad
    \Gamma(u,v)=\langle du,dv\rangle_g,\qquad
    e=\max_{x\in M}\dim\operatorname{span}\{du(x):u\in\mathcal A\}.
\]
Products, sums and applications of \(\Gamma\) use finite expressions. Assume \(e=d\) at just one point or more. Neither an immersion everywhere nor full reach is required.

Count distinct output energies, including the diagonal:
\[
 B=\sup_\lambda\#\{\mu:\mu=\lambda\ \text{or}\
           \Pi_\mu M_p|_{H_\lambda}\ne0\text{ for some }p\}.       \tag{V1}
\]

**Theorem V.** If \(B<\infty\), the following statements hold.

1. The reached space is \(L^2(\sigma(\mathcal A))\) in the ambient \(L^2(M)\), completing the sigma field for probability volume. The reached heat kernel has a strictly positive minimum on every compact positive time interval.
2. Each \(u\in\mathcal A\) has a uniformly finite trigonometric expansion along every complete affinely parametrized geodesic, with the term bound allowed to depend on \(u\). The algebraic independence rank of \(\mathcal A\) is \(d\). On a dense open set of full measure its functions and cometric in gradient coordinates are locally algebraic and analytic.
3. From any fixed starting energy \(\lambda\), form the span of **operators on \(H_\lambda\)** from all composable products through length \(k\) of the blocks in (V1), including the empty product. Keep the final energy as output subspace in \(\mathcal H\). Uniformly in \(\lambda\) the dimension of this span is at most
\[
                             C(1+k)^{2d-1}.                     \tag{V2}
\]
This bounds the number of distinct endpoints of nonzero products, with no multiplicity factor. The span of values from the unit through length \(k\) has dimension comparable to \((1+k)^d\).

For conclusions 1 and 2 it suffices that in each \(H_\lambda\) there is a Parseval frame such that for each \(u\in\mathcal A\) multiplication by \(u\) sends each frame vector into at most \(K_u\) different energies, uniformly over all frames and levels. We mean a chosen frame per level and uniformity over this family. This weaker condition follows from (V1) and the commutator identity below. [DR](../dcet2/duality_record.md) supplies precisely this property, on reached eigenspaces, for every separated all-order comparison in dimension \(n\) at infinitely many common times with bounded jumps or a finite list of rational rank \(r>n\).

## 2. Local coordinates determine the reached sigma field

In the weak hypothesis each energy space is finite dimensional, so a finite subset of its frame spans it. Multiplication by a letter takes finite spectral sums in \(\mathcal H\) to finite spectral sums. The same holds for every member of \(\mathcal A\), either directly or via
\[
                M_{\Gamma(f,h)}=-\tfrac12[[L,M_f],M_h].
\]
Thus the span of words in \(L,M_p\) on \(1\) is exactly the algebraic direct sum of all reached energy spaces. Indeed the span is closed under spectral projection on each individual vector by polynomial interpolation. Its closure contains all half words by invariance under heats and letters. Its projection onto each energy is dense and hence everything at that energy. The converse containment uses heat reduction and smoothness.

A nonzero finite spectral sum cannot vanish on a set of positive volume. At a density point of such a set every derivative vanishes, by the first nonzero Taylor term on a cone if any. The same holds for each spectral component by polynomial isolation. The [strong unique continuation theorem of Aronszajn](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf#page=2) applied to the smooth elliptic eigen-equation gives a contradiction. In particular every open patch detects linear independence of any finite collection of finite spectral sums.

Choose \(u_1,\ldots,u_d\in\mathcal A\) with independent differentials somewhere. Set \(A_{ij}=\Gamma(u_i,u_j)\), \(a=\det A\). This determinant is a finite spectral sum, hence nonzero almost everywhere. On \(O=\{a>0\}\), the tuple \(u\) is a system of local coordinates and
\[
 \partial_i v=\sum_j(A^{-1})_{ij}\Gamma(u_j,v),\qquad
 L=-A_{ij}\partial_i\partial_j+
          \left(-\partial_i A_{ij}+\frac{A_{ij}}{2a}\partial_i a\right)\partial_j .
                                                                    \tag{V3}
\]
Repeated indices in the second formula are summed. The algebra given on \(O\) by elements of \(\mathcal A\) divided by powers of \(a\) is stable under every \(\partial_i\) and \(L\). The formulas use the same functions on all sheets. Thus every reached finite spectral sum is measurable with respect to \(\sigma(\mathcal A)\) modulo null sets. Conversely \(\mathcal A\subset\mathcal H\), and its closure in \(L^2\) contains all bounded measurable functions of any finite tuple of its members by polynomial approximation and density for finite measures on compact sets. The monotone class theorem gives the assertion. The orthogonal projection is conditional expectation. Composing the ambient heat with it gives the claimed positive lower bound, as in [SG §4](../dimensions_20261227/spectral_graph.md), by the uniformly convergent smooth expansion.


## 3. Testing the symbol on a proper reached space

Fix \(f\in\mathcal A\), and let \(K\) bound the output energy count of \(fv\) on the given frames. With \(D_j=\operatorname{ad}_L^j M_f\), form the differential operator
\[
   P=\sum_{\sigma\in S_{\{0,\ldots,K\}}}\operatorname{sgn}(\sigma)
                   D_{\sigma(0)}D_{1+\sigma(1)}\cdots D_{K+\sigma(K)} .
\]
Its order is at most \(m=K(K+1)\). The proof of [DR, Section 3](../dcet2/duality_record.md) up to its Hilbert–Schmidt bound applies on reached frames. Take \(h=(1+\lambda)^{-1/2}\) and \(E_j=h^jD_j\). On a frame vector at \(\lambda\), the matrix \(E_{i+j}\) has a column combination annihilating that vector in each row, by the polynomial vanishing on its scaled output differences \(h(\mu-\lambda)\). Normalize the largest coefficient to one and replace that column in the determinant. Repeated columns cancel in fixed row order. Moving each dependent entry to act first costs \(O(h)\) on the vector relative to its norm by the order loss in commutators and elliptic estimates. Summing squares by Parseval and the ambient Weyl upper bound gives
\[
    \|P\mathbf1_{[0,R^2]}(L)\Pi_{\mathcal H}\|_{\rm HS}^2
                                 \le C R^{d+2m-2}.               \tag{V4}
\]

The point requiring care is testing this estimate when \(\mathcal H\ne L^2(M)\). If the order-\(m\) symbol were nonzero anywhere, choose a point in \(O\) and a coordinate patch in which it is nonzero over a frequency box, shrinking both sets. Rescale the coordinates \(u\) affinely into \((-\pi,\pi)^d\) on the entire compact manifold. Take a smooth nonzero function \(\chi\) of \(u,a\), supported where \(a\ge\epsilon>0\), nonzero at the chosen point. The functions
\[
                v_j=\chi(u,a)e^{ij\cdot u},\qquad j\in\mathbb Z^d,
\]
belong to the reached space by Section 2. They form a Bessel family. The compact support of the amplitude is covered by finitely many sheets where \(u\) is a diffeomorphism with bounded volume density. Apply ordinary Fourier Parseval after a partition of unity. No separation of different sheets is necessary, since the norm of \(Pv_j\) can be bounded below on just one patch. For \(j\) in the box dilated by \(R\), this gives \(\|Pv_j\|\ge cR^m\). Cutting each input to energies at most \(A_0 R^2\) costs at most \(C A_0^{-1}R^m\) in that estimate, by the elliptic bound using \((1+L)^{m/2+1}\) on \(v_j\). For large fixed \(A_0\) the Bessel bound contradicts (V4), since there are order \(R^d\) such indices. Therefore the top symbol vanishes everywhere.

The rest of DR, Sections 3–4, uses only the symbol identity on the manifold. The geodesic Hankel determinant vanishes. The largest nonsingular leading minor gives constant recurrence coefficients on its interval of nonvanishing, and its Wronskian cannot reach zero at a finite endpoint. Bounded solutions on the entire real line have only real frequencies and constant amplitudes. At a fixed origin the initial derivatives are polynomial in the velocity. On a regular velocity patch frequencies and amplitudes are algebraic functions by the recurrence and Vandermonde inversion. Closing generic phase rotations fills a torus. Its joint image together with the velocity patch lies in the smooth image of \(M\), by compactness and continuity. The algebraic Jacobian argument in DR gives a polynomial relation among any \(d+1\) members of \(\mathcal A\). Geodesic initial jets extend the relation to every velocity and then to the whole manifold. The chosen \(d\) coordinates are independent. On \(O\) every member of \(\mathcal A\) is therefore locally algebraic in them. Smooth algebraic functions are Nash as recalled in [UD2a](../dcet2/duality_dimension.md).


## 4. Counting differential operators modulo one eigen-equation

On a connected coordinate ball in \(O\), the letters and cometric entries are real analytic and algebraic over \(\mathbb R(u_1,\ldots,u_d)\). They generate a finite field extension \(K\) of that rational field inside the field of fractions of local analytic functions. The derivations \(\partial_i\) preserve \(K\) by differentiating minimal polynomials in characteristic zero. The coefficients of \(L\), including the reciprocal of the coefficient of \(\partial_d^2\), are in \(K\).

There is a filtration \(E_j\) of finite-dimensional real spaces of coefficients in \(K\) with these properties for the fixed finite list of functions just mentioned:
\[
    1\in E_0,\qquad \dim E_j=O((1+j)^d),\qquad
    c E_j\subset E_{j+C},\qquad \partial_i E_j\subset E_{j+C}.
\]
Indeed choose a basis \(b_\nu\) of the finite extension including \(1\), clear all denominators of the relevant multiplication matrices and of the derivatives of the basis by one polynomial \(P\), and take
\[
            E_j=P^{-j}\sum_\nu b_\nu\mathbb R[u]_{\le c_0 j}
\]
with \(c_0\) large. These spaces are nested. The quotient rule gives the assertions as in [UD2, equation (6)](../dcet2/duality_dimension.md). Work on a smaller nonempty ball where each fixed denominator and the basis elements are regular.

Fix any \(\lambda\). On solutions \(v\) of \(Lv=\lambda v\) solve for \(\partial_d^2v\) using derivatives of order at most two having \(\partial_d\)-exponent at most one. The coefficients are a fixed list from \(K\), or such coefficients times \(\lambda\). Include this list when clearing denominators. For every multi-index \(\alpha\), the expression \(\partial^\alpha v\) is a combination of normal derivatives \(\partial^\beta v\), \(|\beta|\le|\alpha|\), \(\beta_d\le1\), with coefficients of filtration index at most \(C'(1+|\alpha|)\). To see the linear bound, apply \(\partial^{\alpha-2e_d}\) to the solved equation. A term in which \(j\) derivatives hit a coefficient lowers total order by at least \(j\), and lowers the last derivative exponent by at least one. Multiplication by a coefficient differentiated \(j\) times raises the filtration by at most \(C(2j+1)\), since the iterated commutator of derivations with its multiplication is multiplication by that derivative. Along each substitution branch the sum of all \(j\)'s is at most \(|\alpha|\) and the number of substitutions is at most \(\alpha_d\). Sums do not increase the maximal filtration index. This proves the assertion uniformly in \(\lambda\).

An arbitrary word of length at most \(t\) in \(L,M_p\) can first be written with derivatives on the right of order at most \(2t\) and coefficients of filtration at most \(C_1 t\), by the product rule one letter at a time. Normal reduction as above then leaves \(O((1+t)^{d-1})\) derivative indices with coefficients in \(E_{C_2(1+t)}\). Thus restrictions of these words to \(H_\lambda\), evaluated on the chosen patch, span at most \(C_3(1+t)^{2d-1}\) dimensions. Their outputs are finite spectral sums, so restriction to this patch loses no rank by Section 2. For the unit all positive derivative orders vanish, leaving \(O((1+t)^d)\) dimensions.


## 5. Consequences of a finite one-step count

Under (V1), to specify one outgoing energy after multiplying a vector at a prescribed energy, interpolate its indicator by a polynomial in \(L\) of degree at most \(B-1\) on the finitely many possible output energies. The polynomial depends on the edge, not on the vector in the input space. Thus a path of length \(k\) has the same action on its starting space as a linear combination of differential words of length at most \(Bk\). The preceding normal estimate proves (V2). Maps with different final energies have orthogonal ranges, so any choice of one nonzero map for each such energy gives a linearly independent family. This counts actual path products, without a claim about arbitrary formal walks through nonzero blocks.

For the rooted lower bound, each \(u_j\) of Section 2 acts by multiplication expressed as a fixed sum of differential words. On a finite spectral input every \(L\) can be expanded as a finite sum of spectral projections with scalar weights. Insert projections also after each letter. Thus all monomials of degree at most \(l\) on these \(d\) coordinates applied to \(1\) lie in the rooted projected span through length \(Cl\). They are independent by local coordinates and continuity. This proves the matching lower bound.

**Corollary VB.** Suppose the reached energy dimensions are bounded by \(m\). For any fixed infinite subset of a compact positive time interval with uniform jumps, finite Euclidean dimension is equivalent simply to \(B<\infty\). The same holds for existence at some finite list with rational rank exceeding the proposed dimension. When finite,
\[
                   d+1\le n_{\min}\le 2d .
\]
More precisely for the upper uniform growth exponent \(\delta\) of the actual projected orbit dimensions of [AM](../dcet2/audit_multiplicity.md),
\[
 \max(d+1,\lceil\delta\rceil)\le n_{\min}\le\lfloor\delta\rfloor+1,
                    \qquad d\le\delta\le2d-1 .
\]
Necessity follows from the one-step orbit bound of AM (or by projecting \(m\) rows at each starting energy and counting energies in their neighborhoods). Sufficiency follows because the spans of values have dimension at most \(m\) times the path-operator dimension. Apply AM and reached positivity. For \(d+1\) use [C](../dcet2/lead_cost.md) with the independent gradient expressions. This reduces an asymptotic polynomial criterion to a uniform test of adjacent energy blocks, without any smooth-kernel positivity assumption in the input.
