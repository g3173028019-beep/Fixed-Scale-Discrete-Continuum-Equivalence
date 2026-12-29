# DG. Audit of the differential Hankel obstruction and the geometry of finite geodesic frequencies

I find [Theorem DR](duality_record.md) valid, including unbounded spectral multiplicities. Sections 1–2 check its proof and scope. Sections 3–5 strengthen the geometric inference. For an embedding, finite trigonometric restrictions of the **letters alone** suffice to recover a semialgebraic metric graph. The normalized geodesic flow then has orbit covering numbers \(O_\epsilon((1+T)^{d-1})\), and word balls of the fundamental group have cardinality \(O((1+R)^d)\). These conclusions are independent of the observation time unit.

## 1. From the spatial rank hypothesis to every geodesic

The comparison must reproduce all orders with one identification, and either infinitely many distinct steps with a common jump bound or a finite list of rational rank \(r>n\), where \(n\) is the actual proposed Euclidean placement dimension. In the finite case one fixed large \(l\) gives \(\binom{l+r}{r}\) distinct times from the independent sublist, including the identity, exceeding the uniform size of an \(l\)-ball. Evaluation of exponential translates on distinct energies has full rank by Rolle induction. Therefore every evaluation row \(h_x\) has uniformly bounded spectral support. In the infinite case the one-step ball suffices. A row can have a different list of energies from each of its neighbors.

The positive powers of one heat step interpolate all prescribed spectral values on one such finite list, since its multipliers are nonzero. Thus each projection, \(L\) and multiplication by an observed letter have uniformly bounded propagation **on row spans**. The multiplier statement uses an interpolant with zero constant term, so the already available adjoint operation \(M_f K\) can be applied last. There is no bound needed on interpolation coefficients. The double commutator gives the same finite-radius property for any fixed gradient-algebra multiplier. The radius may now depend on that multiplier.

The scaled rows \(\sqrt{\pi_x}\Pi_\lambda h_x\) are a Parseval frame for each **whole** eigenspace by full reach. For a fixed multiplier \(M_f\) their images have a uniform bound \(K_f\) on the number of occupied energies. This does not give a uniform bound for arbitrary superpositions in an eigenspace of growing dimension. The use of the frame in DR is essential.

For clarity, the determinant in DR is ordered by rows. Replacing one column by a scalar combination is exactly multilinear, and two identical columns cancel without commuting any operators, since interchanging their chosen column labels in a term leaves every row factor unchanged. With \(h=(1+\lambda)^{-1/2}\), the normalized entries \(E_j=h^j\operatorname{ad}_L^j(M_f)\) satisfy one common recurrence on the frame vector \(v\), since
\[
                E_j v=h^j(L-\lambda)^j(fv).
\]
Normalize the annihilating polynomial to largest coefficient of absolute value one and replace that column. Moving its factor to the far right costs \(O(h)\|v\|\) in each term. Indeed each adjacent commutator saves one differential order while retaining the full original scalar power of \(h\). This remains true if the replacement changes that power in the term. The reordered expression vanishes on \(v\). Thus the order saving in (DR4) is uniform in the energy gaps and the choices of row.

The squared bounds sum by Parseval to \(O(R^{d+2m-2})\) for the squared Hilbert–Schmidt norm below \(R^2\), where \(m=K_f(K_f+1)\). If the top symbol were nonzero, a fixed nonzero cutoff times local plane waves with frequencies in one open scaled box would have output norms \(\gtrsim R^m\). The local volume correction in DR makes them a Bessel family. Cutting first at energy \(A R^2\) changes the output norm by at most \(C A^{-1}R^m\) by elliptic order \(m+2\), uniformly over these frequencies. Choosing fixed large \(A\) yields a lower bound of order \(R^{d+2m}\) from the \(\gtrsim R^d\) waves. This is incompatible with the upper bound. No equidistribution of individual eigenvectors is required.

With the real derivative symbol convention in DR, the degree-\(j\) symbol of the iterated commutator is \((-2)^j X^j f\) for the geodesic Hamiltonian vector field \(X\) of \(|\xi|^2/2\). The leading determinant is therefore the geodesic derivative Hankel determinant up to a fixed nonzero factor. The vanishing of its leading size \(K_f+1\) suffices. For a nonzero restriction choose the largest leading size \(k\) nonzero somewhere. On a connected nonvanishing interval, the next determinant vanishes, which adds row \(k\) to the solved recurrence on rows \(0,\ldots,k-1\) by the Schur complement. Differentiating and subtracting the shifted equations makes the coefficients constant. The leading determinant then satisfies a scalar first-order constant-coefficient equation and cannot go to zero at a finite endpoint. This proves the recurrence globally, avoiding any general claim about smooth Wronskians. Boundedness for all real times removes every growing exponential and nonconstant polynomial factor.

## 2. The algebraic rank argument and its limits

For a finite tuple \(U\) of such functions, every derivative at zero of \(U(\exp_p(tv))\) is a homogeneous polynomial in \(v\). On the nonvanishing locus of its maximal scalar Hankel determinants, the real frequencies are obtained from the characteristic roots by division by \(i\), and the complex amplitudes by Vandermonde inversion. The determinants can all be made nonzero on a common open ball because they are nonzero polynomials. This gives analytic algebraic branches there. The rational relations that hold identically among the frequency functions are valid on the whole ball. The others fail simultaneously on a dense set by Baire. Thus replacing the exponentials by the indicated torus phases has image in \(U(M)\), using density of the linear flow at generic velocities and continuity at the others. There is no assumption that every frequency list has the same arithmetic rank.

The constant-field issue in DR is resolved correctly. After rational parametrization of the circles, the analytic components lie in a finite algebraic extension of the rational field in the parameters. In characteristic zero, independent components could be completed to a transcendence basis. Differentiations in those elements extend uniquely through the algebraic extension and are field-linear combinations of parameter derivatives, contradicting the Jacobian rank bound. The resulting nonzero relation over \(\mathbb R\) extends to all velocities by polynomiality of its radial jets at the fixed origin and then to all points by the finite exponential expansions in \(t\). In fact algebraic independence of any finite such tuple is equivalent to full differential rank of that tuple somewhere. When rank is everywhere deficient its smooth image has empty interior by Sard, and the same reasoning applies. The reverse direction follows from an open coordinate projection. Thus \(q(F)\) equals the largest differential rank attained by a finite tuple in the gradient algebra under the hypotheses of DR.

For an embedding this proves \(q(F)=d\). The strict spatial lower bound \(n\ge d+1\) uses the common local accessibility of 1 and the [merger argument](../dimensions_20261227/curvature_general.md). The conclusion \(q(F)=d\) alone would not establish a stochastic construction. At a fixed finite list of rank \(r\), failure of the necessary geometric condition excludes \(n<r\). It gives no exclusion in \(n\ge r\) on that basis. A common infinite list with uniform jumps is different and excludes every finite placement when the geometry fails. The angular-character test in DR is valid when those phases really are in the observed span. A unit-modulus finite exponential sum has only one frequency, by the unique extreme difference in its squared modulus. This makes the angle Hessians zero in the given angular coordinates. A nonconstant expression for a flat metric in some unrelated coordinates would not by itself give that conclusion.

The shorter argument of DR Section 7 is also valid with the exact propagated input and output spaces there. In a record through \(2j\), a finite spectral vector in \(W_{j-2}\) multiplied by a letter belongs to \(W_{j-1}\) before projection. On the finite-dimensional input eigenlevels the projected rows span, so the adjoint row operation forces finite spectral support of this product, without a uniform cardinality bound for arbitrary vectors. At \(j=4\) it applies both to \(U_1 U_2\) and to \(\overline U_1 L(U_1U_2)\), giving the stated reduction to the one-dimensional Fourier calculation. At \(j=3\) only the first implication is needed for the pole or top-frequency examples. That calculation is special to the displayed shear.

## 3. A geometric strengthening using just an embedding

Let \(F:M^d\to\mathbb R^m\) be a smooth embedding of a closed connected positive-dimensional Riemannian manifold. Assume only that \(F(\gamma(t))\) is a finite sum of vector-valued exponentials with real frequencies on every affinely parametrized geodesic, with a common finite bound on the number of terms. In particular DR supplies this for the observed tuple. The argument below makes no such assumption about gradient products.

**Theorem DG1.** The image \(F(M)\) and the graph over it of the ambient matrix \(\Gamma(F,F)\) are compact semialgebraic sets. In particular the image and metric are Nash in their coordinate-projection charts.

We use the standard finite-component, projection, closure and dimension properties of semialgebraic sets, including their decomposition into Nash cells, as in [Coste, *An Introduction to Semialgebraic Geometry*](https://perso.univ-rennes1.fr/michel.coste/polyens/RASroot.pdf#page=6). Derivatives of smooth semialgebraic functions are semialgebraic by the definable difference-quotient criterion. A smooth semialgebraic function in a coordinate ball is Nash, as recalled by [Campesato et al., p. 4](https://arxiv.org/pdf/1807.05160#page=4).

**Phase domains at one origin.** Fix \(p\) and orthonormal coordinates on \(T_pM\). Write \(k\) for the maximum number of distinct frequencies in the vector expansion of \(F(\exp_p(tv))\) over these velocities, counting nonzero vector coefficients only. Choose a real linear combination of coordinates nonvanishing on each of the finitely many complex coefficients at a maximizing velocity. Its leading size-\(k\) scalar Hankel determinant at zero is a nonzero polynomial in \(v\). Off its zero set, the scalar recurrence displays every frequency of the vector tuple. There are finitely many connected open semialgebraic components, dense in union. On each component the frequencies \(\omega_j(v)\) sorted in increasing order are real analytic and semialgebraic, since they are distinct ordered roots of the recurrence polynomial after substitution of \(i\omega\). Vector amplitudes \(a_j(v)\) have the same regularity by Vandermonde inversion.

On one component let
\[
   \mathcal L=\{m\in\mathbb Z^k:m\cdot\omega(v)\equiv0\},\qquad
   T_{\mathcal L}=\{z\in(S^1)^k:z^m=1\text{ for all }m\in\mathcal L\}.
\]
This is a semialgebraic torus. The lattice is finitely generated and saturated, so extends from a basis of a primitive subgroup to integer coordinates in which the equations simply set some circle variables to one. On a dense set of velocities the whole phase trajectory \(e^{it\omega(v)}\) is dense in \(T_{\mathcal L}\), by the character-mean argument in DR. It returns arbitrarily close to each phase also as \(t\to+\infty\), by the same time averages. Put
\[
 \begin{split}
     Y(v,z)&=\sum_j a_j(v) z_j, \qquad
     V(v,z)=\sum_j i\omega_j(v)a_j(v)z_j,\\
     W_b(v,z)&=\sum_j(\partial_b a_j)(v)z_j,\qquad
     Z_b(v,z)=\sum_j i(\partial_b\omega_j)(v)a_j(v)z_j .
 \end{split}
\]
Along the orbit \(Y=F(\exp_p(tv))\), \(V=\partial_tY\), and the velocity derivative at fixed \(t\) is \(W_b+tZ_b\). These expressions are real on the phase domain, by complex conjugate pairing, or by the limiting argument below. In particular \(Y\) lies in \(F(M)\), and \(V\) is tangent there, by density and closedness.

**Recovering the metric as well as the image.** Regard the original metric as a smooth metric on the embedded image. Gauss's lemma for variable-speed initial velocities says
\[
                      g(V,W_b+tZ_b)=t v_b .
\]
This holds even beyond conjugate times, by the first variation of the constant-speed energy. For a generic \(v\), take arbitrarily large times approaching any chosen phase. After division by \(t\), the tangent vectors \((W_b+tZ_b)/t\) converge to \(Z_b\). Thus \(Z_b\) is tangent and \(g(V,Z_b)=v_b\) on the entire phase torus. Subtract on the actual orbit and pass to its closure again. This gives tangency of \(W_b\) and \(g(V,W_b)=0\). Continuity extends all identities to every velocity in the component.

Let \(D\) have columns \(W_b+Z_b\), and restrict to \(\operatorname{rank}D=d\). On this semialgebraic set the Euclidean tangent representative of the covector \(g(V,\cdot)\) is exactly
\[
                         c=D(D^\top D)^{-1}v .
\]
In particular it is semialgebraic in the parameters. For \(d\) fixed origins take the product of their parameter domains and impose equality of the outputs \(Y\), full rank for each \(D\), and independence of the \(d\) velocities. Write \(B\) for the matrix of these velocity columns and \(C\) for that of the corresponding \(c\)'s. The intrinsic ambient cometric at their common point is
\[
                            B(C^\top B)^{-1}B^\top.               \tag{DG1}
\]
Indeed \(C^\top B\) is their positive metric Gram matrix. The tuple \(F\) is an embedding, so equality of ambient points here identifies a single metric and tangent space. These formulas give a semialgebraic subset of the true metric graph.

Around any given point choose \(d\) close origins by going a common short distance backwards in independent terminal directions. Their exponential charts at time one are invertible and the terminal velocities independent on a common neighborhood. Each velocity as a function of the terminal point ranges diffeomorphically over an open subset. The simultaneous regular conditions for these finitely many origins hold on a dense open subset of the neighborhood. At time one the matrices \(D\) are exactly the chart differentials followed by \(dF\), hence have full rank. This puts the true metric graph there inside the constructed subset. A finite cover of \(M\) by such neighborhoods suffices. Taking the closure of the resulting finite union of semialgebraic subsets gives the entire compact graph. Projection gives the semialgebraic image. Smooth graph charts and the cometric in their coordinates are now Nash. This proves DG1. \(\square\)

## 4. Orbit tori and the frequency dimension

Identify the unit tangent bundle \(SM\) with the unit cotangent bundle by the metric. The embedding of velocities used below is
\[
                   (x,v)\longmapsto (F(x),dF_xv).
\]
It is an embedding by the chain rule and injectivity of \(dF\). Denote the geodesic flow by \(G^t\).

**Lemma DG2.** Each orbit closure in \(SM\) is a smoothly embedded isotropic torus in \(T^*M\), with dimension the rational rank of that orbit's frequencies, hence at most \(d\).

**Proof.** Use the distinct frequencies \(\omega_j\) with nonzero vector amplitudes \(a_j\) of the given trajectory. The closure of its phases is the torus \(T\) defined by the actual integral relations among its frequencies. The map
\[
              z\longmapsto\left(\sum_j a_j z_j,\ \sum_j i\omega_j a_j z_j\right)
                                                                    \tag{DG2}
\]
lands in the velocity embedding by density and compactness. Write \(\Phi:T\to SM\) for this map after inverting that embedding. It intertwines phase translation and geodesic flow, first on the orbit and then everywhere. If two phases gave the same velocity state their translates would agree at all times. Independence of exponentials with distinct frequencies in the first component of (DG2) forces all phases equal. A tangent kernel vector \(i(z_j b_j)_j\) would translate to a kernel vector everywhere along the corresponding trajectory. The same exponential test on the derivative yields \(a_j z_j b_j=0\) for every \(j\), so the kernel is zero. Compactness proves embedding.

The pullback of the canonical symplectic form is invariant under the dense translation and therefore constant in angular coordinates. It is exact since the ambient symplectic form is exact. Integrating on the coordinate two-tori forces all its constant coefficients to vanish. This proves isotropy and the dimension bound. The isotropy argument is the familiar one for invariant tori with minimal rotations, also discussed by [Allais and Arnaud, Section 6](https://ems.press/content/serial-article-files/37589#page=4). \(\square\)

For a global frequency description, take the maximum \(k\) of the number of vector frequencies on each connected component of \(SM\) and select a scalar combination nonvanishing on all coefficients at one maximal state. Initial jets of this function along geodesics are Nash on \(SM\) by DG1 and the formula for the geodesic vector field. The leading size-\(k\) determinant has nonzero locus dense by analyticity. This locus has finitely many connected semialgebraic components. On each of them the ordered frequency map \(w\mapsto\omega(w)\) and amplitudes are Nash by the same recurrence construction as at a fixed origin. As above there is a fixed phase torus \(T_{\mathcal L}\), generically attained as the whole closure. Its dimension \(s\) is at most \(d\) by DG2. The map \(\Phi(w,z)\) defined by (DG2) on this enlarged torus lands in \(SM\) for **all** \(w\) in the component, by continuity from the dense generic set. It satisfies
\[
                \Phi(w,z e^{it\omega(w)})=G^t\Phi(w,z)
\]
there, even though the actual closure at an exceptional point can be smaller.

**Lemma DG3.** On each regular component the frequency image has semialgebraic dimension at most \(s-1\).

**Proof.** Let \(\alpha\) be the canonical one-form on the unit cotangent bundle. It is invariant under the unit geodesic flow and evaluates to one on its generator. These identities follow directly from Hamilton's equations for the kinetic energy restricted to the level \(1/2\). Write phase derivatives in additive angular coordinates. Differentiating the preceding identity in a parameter direction \(b\) and applying \(\alpha\) gives, with \(z_t=z e^{it\omega(w)}\),
\[
    \alpha(d_w\Phi(w,z_t)b)
           +t\,\alpha(d_z\Phi(w,z_t)d\omega(w)b)
                        =\alpha(d_w\Phi(w,z)b).
\]
For fixed \(w,b\) the first and last terms are bounded uniformly over phases. A sequence of positive times tending to infinity returns the phase to \(z\). Dividing by time along it yields \(\alpha(d_z\Phi\,d\omega(w)b)=0\), while \(\alpha(d_z\Phi\,\omega(w))=1\) by differentiating in time. Both \(\omega(w)\) and the derivative image lie in the same \(s\)-dimensional phase Lie algebra. Thus the latter image has dimension at most \(s-1\). The image is semialgebraic, and if its dimension were larger some projection to \(s\) coordinates would have interior. Sard's theorem excludes this by the rank bound. \(\square\)

## 5. Geodesic orbit covering and fundamental group growth

**Corollary DG4.** For every \(\varepsilon>0\), the unit geodesic flow admits \(O_\varepsilon((1+T)^{d-1})\) sets of trajectory diameter at most \(\varepsilon\) on \(0\le t\le T\), for any fixed compatible metric on \(SM\). In particular it has zero topological entropy. For every finite generating set the word balls of \(\pi_1(M)\) have cardinality \(O((1+R)^d)\).

**Proof.** It suffices to work in the velocity embedding since its inverse is uniformly continuous. For \(\sum a_j e^{it\omega_j}\) along any unit-speed geodesic, the norms \(|a_j|,|\omega_j a_j|,|\omega_j^2a_j|\) are bounded by fixed constants. Each is bounded by the supremum of the corresponding derivative by taking a Fourier mean, and the first two derivatives of the observed tuple along unit geodesics are uniformly bounded by compactness. Discard frequencies larger than a fixed \(H_\varepsilon\) in absolute value. The discarded position and velocity are uniformly small, as there are only boundedly many terms. For each choice of retained indices the remaining frequency vectors belong to a bounded semialgebraic set of dimension at most \(d-1\) by DG3 and projection. Here we work first on the dense union of regular components.

Such a bounded semialgebraic set has a cover by \(O_\varepsilon((1+T)^{d-1})\) sets of diameter \(\varepsilon'/(1+T)\), for any fixed \(\varepsilon'>0\) chosen sufficiently small in terms of \(\varepsilon\). This follows after scaling into the unit cube from the first-derivative case of the [Yomdin–Gromov algebraic lemma, Theorem 1](https://arxiv.org/pdf/2009.02082#page=1), using grids on its finitely many Lipschitz parameter cubes. Dimension zero gives a finite set. Approximate the bounded coefficients \((a_j,i\omega_j a_j)\) to fixed small accuracy by a finite net. The inequality \(|e^{it\omega}-e^{it\omega'}|\le T|\omega-\omega'|\) now gives the required cover on regular initial data. Taking closures extends the finite cover to \(SM\) by continuity on the fixed compact time interval.

Fix a base point \(p\) and a lift \(\tilde p\) to the universal cover. For every nonidentity deck transformation \(g\) with \(d(\tilde p,g\tilde p)\le T\), choose a minimizing unit-speed geodesic from \(\tilde p\) to \(g\tilde p\) and extend its projection to time \(T\). Code this projection by one trajectory set and by a length interval of width \(\varepsilon\), where \(\varepsilon\) is small relative to the injectivity radius and the trajectory metric controls base distances. Two loops with the same code remain within \(2\varepsilon\) after reparametrization to the unit interval, so are based-homotopic by the unique short pointwise geodesics. They represent the same deck transformation. There are \(O_\varepsilon((1+T)^d)\) codes. Word length \(R\) gives displacement \(O(R)\) by the finite generating set, proving the result. The general connection between polynomial entropy and volume growth was studied by [Labrousse](https://arxiv.org/abs/1105.2477). Here the coding gives the uniform power bound directly. \(\square\)

These necessary conditions apply to the embedding version of DR. The lower bound obtained from a finite time list is conditional on \(r>n\) for that proposed placement. The arguments do not turn an arbitrary fixed finite list into an infinite list of times, or furnish a stochastic upper bound solely from Nash regularity.
