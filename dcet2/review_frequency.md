# Frequency continuation, virtual abelianness and the aspherical case

**Finding.** The phase continuation and nonzero-degree arguments in [DT](audit_torus_geometry.md) are valid. The metric recovery and orbit estimates in [DG](audit_geodesic.md) also pass. There is a simpler way to transfer the topology of the phase projections. Fix one origin, move the initial velocity along a line, and continue a real-rooted polynomial across its finitely many collisions. The phase maps then extend as a based homotopy. This avoids the global analytic function field, the polynomial volume form and the need to count the components of the regular set in the flatness proof.

In fact this gives a stronger classification.

**Theorem RF.** Let \(M\) be a closed connected smooth Riemannian \(d\)-manifold, \(d>0\), and let \(F:M\to\mathbb R^m\) be a smooth embedding. Assume that along each complete unit geodesic \(F\) is a finite vector-valued trigonometric sum with real frequencies. A bound on the number of terms common to different geodesics is unnecessary.

1. The fundamental group of \(M\) has a finite-index subgroup isomorphic to \(\mathbb Z^b\), where \(0\le b\le d\).
2. If \(b=d\), the metric is flat. In particular if \(M\) is aspherical, the metric is flat.
3. Consequently on **any closed connected aspherical manifold** at a complete embedding cutoff, a finite all-order comparison in the high-time-rank class of [DR](duality_record.md) exists exactly for flat metrics. The least Euclidean placement dimension is then \(d+1\). In particular it is five in smooth dimension four. This classification refers to a prescribed infinite set inside a compact positive interval with uniform jumps, or to existence for some list of rational rank greater than the proposed dimension. For a single prescribed finite list, a nonflat aspherical metric is excluded in \(n<r\), where \(r\) is its rational rank. No exclusion in \(n\ge r\) follows on that basis.

The geometric proof uses only smoothness, the geodesic expansions, the exact-Lagrangian Maslov theorem used by DT and the Burago–Ivanov theorem. It works also for nonorientable \(M\). The phase construction and the spectral application are detailed separately.

## 1. Fixed origin and local frequency branches

Fix \(x\in M\) and use linear coordinates on \(T_xM\). Write \(\gamma_v(t)=\exp_x(tv)\). The hypothesis holds also for all nonzero speeds by rescaling time, and for the zero velocity by constancy. Every order-\(j\) initial time derivative of \(F(\gamma_v(t))\) is a homogeneous polynomial of degree \(j\) in \(v\), by covariant differentiation at \(x\).

For one scalar component write \(a_j(v)\) for those derivatives and
\[
                   H_l(v)=\det(a_{i+j}(v))_{0\le i,j<l}.
\]
A finite sum of exactly \(k\) distinct real frequencies with nonzero coefficients satisfies \(H_k\ne0\), by factoring its matrix into a Vandermonde, the diagonal of the amplitudes and the transposed Vandermonde. All \(H_l\) for \(l>k\) vanish. The zero function is allowed as a sum with no terms. The sets
\[
                \bigcap_{l>K}\{v:H_l(v)=0\},\qquad K=0,1,\ldots
\]
are closed and cover the tangent space. One has interior by Baire. Each polynomial in that intersection then vanishes identically. This proves a finite bound on the number of terms for this component over **all velocities at this one origin**. Adding the bounds for the components gives a bound for the vector-valued sum. No uniformity over origins is needed.

Let \(k\) be the attained maximal number of vector terms at \(x\). At a maximizing velocity choose a real linear combination of the coordinates that kills none of its nonzero complex amplitude vectors. A finite union of proper real subspaces cannot fill the coefficient space. Use the scalar Hankel determinant \(D=H_k\) for this combination. On the dense open set \(D\ne0\) the scalar expansion has exactly \(k\) terms and detects every vector frequency. Order the real frequencies increasingly on each connected component. They are real analytic there by the scalar recurrence with simple roots. The vector amplitudes are analytic there by Vandermonde inversion.

For a regular velocity \(v\) write the expansion as
\[
        F(\gamma_v(t))=\sum_{j=1}^k A_j(v)e^{it\omega_j(v)}.
\]
On each connected regular component let \(\mathcal L\subset\mathbb Z^k\) be the lattice of integral frequency relations holding identically. Outside a countable union of proper analytic zero sets these are **all** relations. Call those nonzero velocities generic. Their union is dense in \(T_xM\). The phase closure is the connected torus
\[
                   T=\{z\in(S^1)^k:z^m=1,\ m\in\mathcal L\}.
\]
The lattice is saturated, and the continuous trajectory with velocity \(\omega(v)\) is dense on this torus at a generic velocity, for instance by averaging each character. The dimension \(s\) is the rational rank of the numerical frequencies there.

As in DG2, for each generic velocity there is an embedding \(\iota_v:T\to T^*M\) described in the velocity embedding by
\[
             z\longmapsto\left(
                   \sum_j A_j(v)z_j,\ 
                   \sum_j i\omega_j(v) A_j(v) z_j\right).
\]
Indeed the image lies in the velocity embedding by density and compactness. Geodesic flow agrees with the translated phase action on the dense orbit and therefore on the whole torus. Equal states force agreement of all later positions, so independence of distinct exponentials makes the phases identical. The same argument applied to a tangent vector in the derivative kernel proves immersion. The pullback symplectic form is invariant under a dense rotation, hence constant on the torus in angular coordinates. It is exact, so all its coefficients vanish by integration on coordinate two-tori. Thus \(s\le d\). Write \(P_v=\pi\iota_v:T\to M\) for the base projection. It takes the identity phase to \(x\).

## 2. Continuation across collisions by a based homotopy

**Lemma RF1.** At this fixed origin all generic phase tori are identified by permutations of the frequency coordinates, and after such identification any two maps \(P_v\) are homotopic keeping the identity phase at \(x\).

Take two generic velocities \(v_0,v_1\), and interpolate by \(v(u)=(1-u)v_0+uv_1\), \(0\le u\le1\). The restriction \(D(u)\) is a polynomial nonzero at both ends and therefore has only finitely many zeros. On the regular parameters the scalar recurrence gives a monic polynomial
\[
          p_u(X)=X^k+c_1(u)X^{k-1}+\cdots+c_k(u)
\]
with roots the numerical real frequencies. This is the recurrence characteristic polynomial after the substitution \(iX\) and division by its leading coefficient. The coefficients have common denominator \(D(u)\) by Cramer's rule. Their apparent complex coefficients give real rational functions, since they are real on intervals of regular parameters. The polynomial
\[
                D(u)^k p_u(X/D(u))
              =X^k+\sum_{j=1}^k D(u)^j c_j(u)X^{k-j}              \tag{RF1}
\]
has real analytic coefficients through every exceptional parameter and all roots real on the real interval by continuity.

Here is a proof of the analytic root assertion used for (RF1). Locally separate distinct root clusters into monic analytic factors by the implicit function theorem applied to polynomial multiplication. Its derivative on coprime monic factors of fixed degrees is invertible, as one sees by reduction modulo each factor. If a factor has all its roots equal at the center, subtract their analytic mean. The sum of their squares is analytic, nonnegative on the real interval, and zero at the center. If it vanishes identically the roots are already known. Otherwise its zero has even order \(2a\) and all the centered real roots are \(O(|u-u_0|^a)\). The elementary symmetric coefficient of order \(j\) is divisible analytically by \((u-u_0)^{aj}\). Divide the centered roots by \((u-u_0)^a\). The new monic polynomial is analytic, has real roots, and at the center they sum to zero while their sum of squares is positive. It therefore splits into smaller clusters there. Induction on degree gives local real analytic roots. Since the roots are distinct off finitely many parameters in (RF1), the local choices glue along the interval after permutations on overlapping regular pieces.

Dividing these roots by \(D\) gives meromorphic labels \(\omega_j(u)\) on the interval. The Vandermonde formulas express the amplitudes \(A_j(u)\) meromorphically using those labels and the polynomial initial vector jets. On regular parameters
\[
             \|A_j(u)\|\le \sup_M\|F\|
\]
by extracting a single coefficient by the long-time Fourier mean. Bounded meromorphic amplitudes have removable singularities. In fact the frequencies also have removable singularities: all \(\|\omega_j^l A_j\|\) are uniformly bounded for fixed \(l\) by the Fourier mean of the corresponding time derivative on the compact bounded-speed set. An amplitude vector is not identically zero along the segment and cannot vanish to infinite order. Hence a pole of its frequency would contradict these bounds for large \(l\). For the homotopy only the amplitude continuation is needed.

Any integral frequency relation valid at \(v_0\) holds on the whole regular component of \(v_0\), by genericity. Hence it holds identically along the line by meromorphic continuation. The converse follows by reversing the endpoints. The relabeled phase tori at the endpoints therefore coincide. For a dense set of regular parameters on the segment these are again exactly the numerical relations, since each additional relation gives a nonzero meromorphic function of the line parameter. This last assertion uses the endpoint genericity. An arbitrary segment between exceptional states would not justify it.

For each such parameter and every \(z\in T\), density puts \(\sum_j A_j(u)z_j\) in \(F(M)\). By amplitude continuity and closedness the same holds for **every** parameter, including zeros of \(D\). Consequently
\[
            (u,z)\longmapsto F^{-1}\left(\sum_j A_j(u)z_j\right)
                                                                  \tag{RF2}
\]
is a continuous homotopy into \(M\). At \(z=1\) its value is always \(x\), by the initial value at regular parameters and continuity. This proves the lemma. At a collision the homotopy may use more phase variables than the actual orbit closure at that parameter. No assertion that this intermediate map embeds the torus is needed.

## 3. A finite-index abelian subgroup from the phase maps

Fix one of the phase tori and identify all the generic ones at \(x\) with it by the preceding permutations. In particular
\[
                H_x=(P_v)_*\pi_1(T,1)\ \le\ \pi_1(M,x)
\]
is the **same subgroup** for every generic \(v\), because the homotopies are based. It is finitely generated abelian of rank at most \(s\le d\).

The maps \(P_v\) have a uniform Lipschitz bound on the fixed torus. Indeed the amplitudes are uniformly bounded, the \(k\) phase coordinates are the same characters after permutation, and \(dF\) has uniformly bounded inverse on its tangent images by compactness. Hence every phase can be joined back to the identity by a path whose image under \(P_v\) has length at most a common constant \(C_x\).

Take any class \(\gamma\in\pi_1(M,x)\). A minimizing segment on the complete universal Riemannian cover between the corresponding lifts of \(x\) projects to a geodesic loop based at \(x\). Take its parameter interval to be \([0,1]\), allowing arbitrary speed. Perturb its initial velocity to a sufficiently close generic one. The perturbed segment followed by a short geodesic closing arc represents the same class: use the straight homotopy of initial velocities in a small neighborhood and the unique short closing arcs. The perturbed segment also has a closing path of length at most \(C_x\) supplied by its phase torus. With this second closing path the resulting loop represents some \(h\in H_x\). The element \(h^{-1}\gamma\) is represented by the inverse second closure followed by the short closure, of uniformly bounded length. There are only finitely many such based classes by properness of the universal cover and discreteness of the deck orbit. Thus \(\pi_1(M,x)\) is a union of finitely many right cosets of \(H_x\).

Passing to a finite-index free abelian subgroup of \(H_x\) proves part 1 of RF. Its rank \(b\) does not depend on the origin since any two finite-index subgroups have an intersection of finite index in both. In particular the fundamental group conclusion sharpens the word-growth bound of DG4 and does not require a growth classification theorem.

If \(b=d\), then \(s=d\) at every origin. The map \(\mathbb Z^d=\pi_1(T)\to H_x\) is surjective with image of rank \(d\), so its kernel is zero. In particular \(H_x\) itself is free abelian. On a topological torus the induced matrix has full rank and nonzero determinant, proving the nonzero-degree conclusion of DT for every generic velocity directly. In the general case lift the phase projection to the finite connected Riemannian cover \(M_x\) corresponding to \(H_x\). The lifted projection induces an isomorphism on fundamental groups, hence an isomorphism on first real cohomology.

## 4. Full rank gives flatness

Assume \(b=d\) and fix any generic velocity at \(x\). Its phase torus in \(T^*M\) is embedded Lagrangian by dimension and isotropy. By the previous section it lifts to an embedded Lagrangian
\(\iota:T^d\to T^*M_x\) over the lifted projection \(P:T^d\to M_x\). Here cotangent spaces are identified by the local isometry. The lift remains embedded since the original map is embedded. The lifted flow on this torus is still the phase translation by uniqueness of lifting each orbit.

Write \(\lambda\) for the canonical form. The closed form \(\iota^*\lambda\) has cohomology class in the image of \(P^*\), so choose a smooth closed one-form \(c\) on \(M_x\) representing the preimage. Translation by \(-c\) in the fibers makes the torus exact Lagrangian. This is a symplectic isotopy through translations by \(-u c\), \(0\le u\le1\). A small positive fiber dilation puts it in the interior of the disk cotangent bundle, preserving exactness. Both isotopies carry Lagrangian planes through Lagrangian planes and preserve the vertical Maslov class. The hypotheses of [Husin and Kragh, Theorem 1.1, p. 2](https://arxiv.org/pdf/2410.01586#page=2) hold for the disk cotangent bundle of a closed connected manifold without attached handles, in every relevant dimension. The vertical Maslov class therefore vanishes. Only the Maslov conclusion is needed here.

### Crossing calculation without global angular coordinates

For precision in the passage from DT to an arbitrary cover, split the tangent space of \(T^*M_x\) into horizontal and vertical parts by the Levi-Civita connection, and identify the latter with tangent vectors by the metric. Along a geodesic choose a parallel orthonormal frame. A real Lagrangian frame then has position and velocity blocks \((A;B)\) with \(A^\top B=B^\top A\). The matrix
\[
                  S=(A+iB)(A-iB)^{-1}
\]
is unitary since \(A\pm iB\) have the same positive definite Gram matrix. It is unchanged by changing the Lagrangian frame. Changing the orthonormal frame of the base conjugates \(S\) by a real orthogonal matrix. Thus \(\det S\) is globally defined, even without an orientation, and measures the squared phase for the standard cotangent quadratic complex volume form, up to the irrelevant choice of overall symplectic sign. Its winding is zero on every loop of the torus.

The vertical intersections are the \(-1\)-eigenspaces of \(S\). Transport the Lagrangian frame by the linearized geodesic flow. In the parallel frame the base variation is a Jacobi field with covariant derivative equal to its velocity variation, so \(A'=B\). For \(v=(A-iB)\xi\) with \(A\xi=0\), differentiation of \(S(A-iB)=A+iB\) gives
\[
                   v^*(-iS^* S')v=-2\|B\xi\|^2<0
                                      \qquad(v\ne0).               \tag{RF3}
\]
In the original angular cotangent coordinates of DT the corresponding formula has \(B^\top H_{pp}B\) in place of \(B^\top B\), with \(H_{pp}\) positive definite. Thus the sign and multiplicity there agree. In a smooth trivialization of the spectral subspace near a crossing, the local matrix has the form \(-\exp(iD(t))\) with \(D\) Hermitian, \(D(t_0)=0\) and \(D'(t_0)<0\). Changes of this trivialization do not affect the restricted derivative at the scalar matrix \(-I\). The crossing is isolated and all phases cross the cut in one direction.

If any vertical intersection existed, start a little before it on the same orbit and use recurrence of the phase translation to return near that transverse starting point after the crossing. Close the arc inside the open transverse set. There are only finitely many crossings on the compact arc by isolation and closedness. The sum of the arguments of the eigenvalues with cut at \(-1\) is single valued off the crossings. The jumps of this sum all have the same sign and positive multiplicity, so the closed loop has nonzero determinant winding. This contradicts the vanishing Maslov class. Consequently \(P\) is a local diffeomorphism. It is a finite covering by compactness and connectedness, and in fact a diffeomorphism since it induces a surjection on fundamental groups.

### Calibration and the aspherical consequence

Let the speed of the chosen generic orbit be \(a>0\). The original lifted torus, before its exactness adjustment, is a graph over \(M_x\). Its canonical one-form divided by \(a\) is closed of norm one and evaluates to \(a\) on its projected geodesic velocity. On the universal cover it is exact. Integrating along a lifted orbit segment gives precisely the length of that segment, while its integral along any competitor with those endpoints is at most the competitor's length. Thus every such segment minimizes on the universal cover of \(M_x\), which is also the universal Riemannian cover of \(M\).

At each origin the generic velocities are dense. Continuous dependence and continuity of distance preserve the length-equals-distance identity on every fixed segment as the initial velocity tends to an arbitrary one. Since the origin was arbitrary, every lifted geodesic minimizes every segment. In particular there are no conjugate points. Taking one of the finite covers \(M_x\) now known to be diffeomorphic to \(T^d\), the [Burago–Ivanov flatness theorem](https://pure.psu.edu/en/publications/riemannian-tori-without-conjugate-points-are-flat/) gives flatness, which descends to \(M\). Dimension one is automatic.

If \(M\) is aspherical, take a finite cover with fundamental group \(\mathbb Z^b\) from Section 3. It remains aspherical and is homotopy equivalent to \(T^b\). For instance, the \(b\) integral first cohomology generators give a map to the product of \(b\) circles inducing an isomorphism of fundamental groups. Both spaces have zero higher homotopy groups, so this is a homotopy equivalence by the CW criterion. The closed \(d\)-dimensional cover has nonzero top homology over \(\mathbb F_2\). Hence \(b\ge d\), and Section 3 gives equality. This proves part 2 of RF. Conversely closed flat manifolds have the ordinary finite Fourier description after passage to a flat torus cover for any finite eigenband. For part 3 use [DR](duality_record.md) for necessity and \(n\ge d+1\), and [D, Section 7.1](../dimensions_20261227/duality_max.md) for the full-lattice construction on any closed flat manifold, including nontrivial finite holonomy.

## 5. Independent checks of DT and DG as written

**DT, full degree.** The original displacement proof is sound. There are finitely many connected regular components by the Nash statement of DG1 and semialgebraic decomposition. A fixed integer basis of the phase torus on each such component gives the uniform derivative bound from Fourier means and compactness of the embedded inverse differential. A lifted base map is its linear integral action plus a periodic function of bounded oscillation. This controls every displacement at every time with no estimate on the frequency magnitudes themselves. Continuity for each fixed time extends the uniform finite-union bound to every state. A ray outside all the proper candidate subspaces rules out their bounded neighborhoods covering every displacement. The stronger based homotopy in Section 2 gives the equivalent topological conclusion without using the analytic structure of the whole state space.

**DT, field transfer.** The ring of complex-valued real analytic functions on connected \(SM\) is a domain and restricts injectively to each nonempty open connected chart. The same holds for its fraction field, even if individual denominators vanish somewhere in the chart. The scalar recurrence is over this one common field. Its simple real frequencies after substitution of \(i\omega\) give a splitting field on each component. Isomorphism over the common field permutes the roots, and the Vandermonde equations transport the vector amplitudes with the same permutation. Every identical integral relation is transported in both directions. One should use the relabeled torus orientation consistently. A change of that orientation could affect the sign of degree, but never its nonvanishing.

For a polynomial ambient \(d\)-form with nonzero integral, existence follows by uniform approximation of a smooth tubular extension of a volume form. Its restriction to the manifold is automatically closed in top degree. After pullback to phase coordinates the integral is the constant Laurent coefficient times the angular volume. This is a polynomial in the amplitudes over the common field, since differentiation is in the phase variables alone and the real vector map is already given by a complex Laurent polynomial on that torus. There is no need for a conjugation operation on the splitting field. The nonzero constant on one component must therefore have the same value on every relabeled component. This verifies the transfer, including possible losses of numerical rank at exceptional states.

**DG1.** For velocities at a fixed origin the jets are polynomial, the leading determinant is nonzero on a dense semialgebraic open set, and the ordered roots and amplitudes there are Nash. The exact Gauss identity \(g(V,W_b+tZ_b)=t v_b\) follows by variation of the constant-speed energy, even across conjugate times. Along large recurrent times first divide by \(t\), recovering tangency of \(Z_b\) and \(g(V,Z_b)=v_b\). Subtract and use recurrence again to recover \(W_b\). Where \(D=(W_b+Z_b)_b\) has rank \(d\), the tangent representative of \(g(V,\cdot)\) is \(D(D^\top D)^{-1}v\). The metric Gram matrix of independent terminal velocities is \(C^\top B\), giving the ambient cometric matrix \(B(C^\top B)^{-1}B^\top\). The argument using \(d\) nearby origins legitimately restricts to dense open sets in a common small neighborhood. The unrestricted phase parametrizations already supply semialgebraic subsets of the true graph, so those local neighborhoods themselves need no semialgebraic description. Taking closure of a finite union gives the whole graph.

**DG2–DG4.** The torus injection and derivative argument are verified in Section 1. In DG3 the canonical one-form is invariant on the unit shell. After differentiating the phase identity in the initial state, divide by time and use returns of the translation. This puts the frequency derivative image in the kernel of a functional that takes value one on the frequency vector. The rank bound \(s-1\) holds also where the actual phase closure drops, since the smooth identity on the enlarged torus continues by density. In DG4 the position, velocity and acceleration Fourier means bound the amplitudes, their products with frequency and their products with squared frequency. Hence the cutoff of large frequencies has uniformly small position and velocity error. On each retained-index set the bounded frequency vectors form a semialgebraic image of dimension at most \(d-1\). The first-derivative case of the [Yomdin–Gromov parametrization lemma](https://arxiv.org/pdf/2009.02082#page=1) supplies the asserted grid size. Initial amplitude nets can stay fixed at the prescribed accuracy. Taking closures of the finite trajectory cover is justified on each fixed time interval by continuous dependence. The deck-loop coding uses the extra factor \(O(1+T)\) for lengths and an injectivity-radius choice of closeness, as claimed.

The common term bound can also be removed in DG1–DG4. For DG1, the fixed-origin argument of Section 1 supplies every local bound needed at the finitely many chosen origins. Once DG1 gives Nash structure, the scalar leading determinants on the unit tangent bundle are real analytic. Applying the same countable closed-cover argument on each connected component and using the identity theorem gives a uniform term bound there. The unit tangent bundle has finitely many components. This restores exactly the hypothesis used for the remaining DG arguments.
