# Essential support, topology and the metric quotient

This note checks [QW through Q4 and the radial construction](quotient.md), extends the wave step from open to measurable sets, and gives the sharp smooth dimension for products of teardrops of **different** orders.

**Results.** WE–WQ give measurable controls and the exact mark-descent test. WP–WT give a smooth excess equal to the largest number of cone orders sharing any one prime factor. WL and W4 extend the placement and short-certificate arguments. WR recovers that arithmetic from a rough angular response modulo Lipschitz errors. WH shows that equality of one resolvent restricted to any positive-measure patch detects full heat invariance, including at singular quotients.

**Audit of the original proof.** I found no invalid inference in the wave projection, topological obstruction, or four-reading closure. The time normalization in §1 below should be explicit if a numerical tick other than one is used. The general placement theorems are inputs here. I checked the changed harmonic labels and selector rather than re-proving those theorems.

* For the signed support argument (Q2)–(Q4), the coordinate differences annihilating the kernel exclude normal derivatives of its graph delta. Testing with a local cutoff gives smooth tangential amplitude. The conormals at points where this amplitude vanishes but remains in its support follow by closure from nonzero points. The joint Hamiltonian has the minus sign in the second covector block, canceled by the minus in the conormal, so both geodesics advance. This is distinct from the approximate controllability used for (Q11).
* For QD the discrete-fiber assertion uses completeness and the dimension assertion for submetries in [Lange, Theorem 1.2 and §3](https://arxiv.org/pdf/1801.03472). The positive-measure step is valid because symmetry of (Q14) permits using the original isolated fiber to compute the distance from a nearby point. If the next point on the fiber is farther than \(2/k\), the chosen representative is the unique nearest one inside radius \(1/k\). The positive-volume isometric patch then has full Hausdorff dimension. The finite normal cover supplies the heat reduction and normalized volume. At a singular lift in the lens-space pair of §8.2 each sheet orbit contributes five regular sheets, and the two nontrivial rotation spectra indeed have two versus four distinct complex values. This ambiguity is unmarked too.
* For (Q15), heat smoothing combined with saturation of the supports of almost-everywhere basic events gives continuous descended representatives. Lipschitz descent follows from the ball identity. Sections 2 and 6 below give the needed measure argument and a stronger criterion.

## 1. Waves controlled from a measurable set

Use common sample units. If \(K=e^{\tau\Delta}\) with the original metric and a specified tick \(\tau\), use \(L=-\tau^{-1}\log K\) throughout. With \(L=-\log K\) as in QW, the recovered metric has lengths in units of \(\sqrt\tau\), so is \(d_g/\sqrt\tau\). Nothing below requires a small tick.

**Lemma WE.** On a closed connected smooth Riemannian manifold let \(S_s=\sin(s\sqrt{-\Delta})/\sqrt{-\Delta}\), with value \(s\) on constants. For any measurable set \(E\), let \(E^*=\operatorname{supp}(\mathbf 1_E\,d\mathrm{vol})\). For every \(t>0\),
\[
 \overline{\operatorname{span}}\{S_s\mathbf1_E w:
          w\in L^2(M),\ 0<s<t,\ s\in\mathbb Q\}
                = L^2\{x:d(x,E^*)<t\}.
 \tag{W1}
\]
For a null set the right side is zero. The statement also holds on any reducing subspace for the heat and \(\mathbf 1_E\), with the right side intersected with that subspace. The enlarged-set projection automatically reduces the subspace.

**Proof.** Finite propagation speed proves the inclusion from left to right. For open \(E\), the reverse follows from the zero-order case of [Lassas, Liu, Saksala, Shedlock and Zhao, Proposition 3.1](https://arxiv.org/pdf/2509.19008#page=10). A wave produced by a smooth source compactly supported in time and space in \((0,t)\times E\) is a strong integral of the indicated vectors, using density of rational times. The open set \(d(x,E)<t\) is contained in the interior of the cited closed domain of influence. One may equally use the union over strictly smaller times.

For arbitrary measurable \(E\), take \(u\) orthogonal to the left side of (W1). By continuity in time and oddness, \(v(s)=S_su\) vanishes on \(E\) in \(L^2\) for all \(|s|<t\). Convolve in time with an even smooth approximate identity supported in \((-\epsilon,\epsilon)\). The resulting odd wave \(v_\epsilon\) is smooth jointly by rapid spectral decay of the convolution multiplier. It vanishes pointwise at every point of \(E^*\) for \(|s|<t-\epsilon\). At each Lebesgue density point \(a\) of \(E\), **all** spatial derivatives of \(v_\epsilon\) vanish for each such time. A first nonzero Taylor polynomial would give a cone of nonvanishing with positive relative volume on small scales. Consequently the wave is spatially flat there to every order, uniformly on compact subintervals of those times.

Apply [Vessella, Theorem 2.1 and Remark 2.2](https://arxiv.org/pdf/1406.7798#page=5). In a coordinate ball the coefficients in his divergence equation are \(q=\sqrt{\det g}\) and \(A=q(g^{ij})\), smooth and uniformly elliptic there. Flatness on a time segment gives vanishing spatially in a neighborhood of \(a\) at its central time. The radius can be chosen uniformly when the time center ranges over a compact subinterval, by taking fixed smaller cylinders in the theorem. In dimension one the same conclusion follows directly from the two traveling waves in arclength, since both the value and spatial derivative vanish along the segment. Thus for any \(0<T<t-\epsilon\) there is an open \(U\ni a\) on which \(v_\epsilon\) vanishes for all \(|s|<T\). By oddness its displacement at zero vanishes. Apply the open-set result to its initial velocity. This velocity vanishes on \(d(x,U)<T\), in particular on \(B(a,T)\).

The density points of \(E\) are dense in \(E^*\) by Lebesgue differentiation. Taking their ball union, with a countable subcover, removes the initial velocity on \(d(x,E^*)<T\). Let \(\epsilon\) decrease to zero at fixed \(T<t\). The initial velocities converge to \(u\) in \(L^2\) by the spectral theorem, so \(u\) vanishes on that set. Increasing \(T\) proves (W1).

Finally the orthogonal projection \(P\) to the reducing subspace commutes with every \(S_s\) by spectral calculus. Since it also commutes with \(\mathbf1_E\), it preserves the full closed span and hence commutes with its orthogonal projection. The product of the commuting projections has closed range precisely the intersection in question. Applying \(P\) to the generating vectors gives the restricted span. This verifies the compression step of (Q11) without an assumption that the original observation space contains all functions on the source region. \(\square\)

## 2. The essential metric quotient

**Theorem WQ.** Allow bounded measurable likelihoods, identified almost everywhere. From their stationary words at a single tick one obtains a compact measured metric space \(Z_*\) with a canonical submetry \(p:M\to Z_*\) on each smooth realization. In any fixed realization it is the coarsest submetry making all
\[
                  E_C^*=\operatorname{supp}
                  (\mathbf1_{\{F\in C\}}\,d\mathrm{vol})
 \tag{W2}
\]
unions of fibers, for Borel sets \(C\) in the likelihood range. In particular it is a factor of **every** submetry through which \(F\) factors almost everywhere by a measurable mark. The following is an intrinsic test for \(Z_*\) itself to carry the marks measurably:
\[
             M_{F_i}1\in \overline{\mathcal C1}
                              \quad\text{for every }i ,
 \tag{W3}
\]
where \(\mathcal C\) is the continuous distance algebra below. When this holds, \(Z_*\) is the coarsest marked metric submetry in the almost-everywhere sense. The test always passes if one realization has a representative continuous almost everywhere. In this case all smooth competitors satisfy it as well.

**Construction.** Coalescence and spectral calculus for bounded likelihoods give all their Borel spectral projections on the word space. In detail the positive integer waits determine arbitrary positive fractional powers of heat by polynomial approximation with zero constant term. The powers tend strongly to the identity as the waiting time decreases to zero. This gives products at equal times and their inner products by reversal, and the resulting closed span reduces the bounded marks. No continuity of the marks is necessary.

Begin with continuous multipliers \(d(\cdot,E_C^*)\) for all nonnull events, recovered by (W1) from their rational sublevel projections. Include constants. Iterate the distance construction of QW §7.2 on the resulting continuous algebras, taking the uniform closure \(\mathcal C\) of their union. For continuous marks the initial distances to open-value events also recover the marks, as proved below. Faithfulness of each continuous multiplier on the word space follows by applying its powers to \(1\) and using full support. In any smooth realization the algebra is a separable subalgebra of \(C(M)\), even though the initial event list was unrestricted.

Take the character space \(Z_*\) and its evaluation map \(p\). The supremum of differences of the distance generators gives a metric. Indeed for any \(c\in Z_*\), nested finite-level neighborhoods with closures shrinking to \(c\) yield distances increasing to \(d(x,p^{-1}c)\) by compactness. Each such distance is zero on that fiber. All distance generators are one-Lipschitz upstairs. Thus \(D(p(x),c)=d(x,p^{-1}c)\), proving separation, the ball identity and the quotient topology. The zero sets of the initial distances give (W2). Conversely, if a submetry makes all (W2) saturated, the distances to these sets descend by the ball identity. So do the successive distances to preimages of open sets, which proves the coarsest assertion. This step also checks the metric argument (Q12)–(Q14).

The pushforward probability is the vector state at \(1\). Its pullback \(L^2\) space is exactly \(\overline{\mathcal C1}\). Thus (W3) is necessary and sufficient for the marks to be measurable on this quotient up to null sets, and is independent of the realization.

**Why almost-everywhere descent implies saturation.** Let \(b:M\to Y\) be any submetry. For every open \(U\subset M\), the measures \(b_*(\mathbf1_U\,d\mathrm{vol})\) and \(b_*d\mathrm{vol}\) restricted to \(b(U)\) are equivalent there. On the open regular stratum this follows from the \(C^{1,1}\) submersion charts of [Kapovitch–Lytchak, Theorem 1.2](https://arxiv.org/pdf/2007.01325#page=2), using countably many boxes. The preimage of the singular strata has zero volume. Indeed [their Theorems 1.6–1.7](https://arxiv.org/pdf/2007.01325#page=3) give finitely many lower-dimensional strata whose preimages are locally closed of positive reach. They have empty interior by openness of a submetry and density of the regular stratum.

Here is a local justification of the null-set step. A locally closed positive-reach set with empty interior has no density points. Around each of its points choose a small neighborhood of unique nearest-point projection, working inside the injectivity radius. At an exterior point there the distance is continuously differentiable with gradient of norm one by the first variation and continuity of the unique nearest point. Following the gradient from exterior points approaching the given point for a fixed sufficiently small positive length increases that distance at speed one. Existence up to this length follows by the unit-speed bound and remaining in the exterior. The limiting endpoint therefore gives an exterior ball of that radius tangent at the given point. This precludes density one. Localize the distance to a slightly larger closed chart portion if needed. Lebesgue differentiation finishes the argument.

Now if \(F=f\circ b\) almost everywhere and \(x\in E_C^*\), then every neighborhood of \(b(x)\) meets \(f^{-1}C\) in positive pushforward measure. For any \(x'\) in the same fiber and open \(U\ni x'\), \(b(U)\) is such a neighborhood. Equivalence there gives positive volume of \(U\cap\{F\in C\}\). Thus \(x'\in E_C^*\), as claimed.

**When the construction carries the likelihoods.** Let \(\Gamma_F\subset M\times[0,1]^a\) be the closed support of \((\operatorname{id},F)_*\mu_M\), with \(a\) the number of likelihoods. Its nonempty compact sections satisfy
\[
        v\in\Gamma_F(x)\quad\Longleftrightarrow\quad
        x\in E_C^*\text{ for every open }C\ni v .
\]
Hence \(\Gamma_F(x)\) is constant on \(p\)-fibers. Project the compact graph by \(p\) in its first coordinate. The resulting sections on \(Z_*\) are upper semicontinuous as a compact-valued map. At any continuity point of a representative the original section is a singleton. If this happens almost everywhere, the same is true downstairs. The coordinate maxima of the sections define measurable representatives, with arbitrary adjustment to an admissible likelihood on the null exceptional set. This proves (W3), since the original joint measure is supported on \(\Gamma_F\). In the continuous case all sections are singletons and the descended likelihoods are continuous, so QW and WQ coincide. \(\square\)

**A limitation and an example.** On a circle choose a measurable set \(E\) such that it and its complement have positive length in every open arc. For example inside each rational arc in turn place two disjoint nowhere dense compacta of positive length, avoiding all earlier ones, and take \(E\) to be the union of the first compacta. For the binary mark \(\mathbf1_E\) both essential supports are the entire circle. The distance algebra is constant and (W3) fails. In contrast a finite partition into regions with null boundaries automatically passes (W3), without requiring smoothing of the mark across boundaries.

If (W3) holds, the criterion \(\overline{\mathcal C1}=\mathcal H\) in QW §9 still characterizes exactly when the quotient carries the whole heat-word law. In fact heat invariance of the basic space still suffices since the likelihoods are basic multipliers. The Dirichlet-energy proof (Q15) is unchanged. The support construction and this extra cyclicity test play different roles.

## 3. The topological obstruction at all primes

The Čech argument of [QT §10.1](quotient.md) is valid over \(\mathbb F_2\). Its two filtrations have different roles. The one by cellular degree computes finite-dimensional total cohomology, and after transfer the descending argument concerns the original cohomology degree under a differential which strictly lowers it. For different cone orders one needs the odd primes too.

**Lemma WP.** If an elementary abelian group \(A=(\mathbb Z/p)^b\) acts smoothly and freely on a nonempty closed \(m\)-manifold \(F\), possibly disconnected, and acts trivially on \(H^*(F;\mathbb F_p)\), then \(m\ge b\).

**Proof.** We give a common version for all primes. Write \(D\) for finite cellular cochains over \(\mathbb F_p\) from lifting a finite triangulation of \(F/A\). Each \(D^j\) is free over the group algebra \(\bigotimes_i\mathbb F_p[x_i]/(x_i^p)\), where \(x_i=g_i-1\). Put
\[
 R=\mathbb F_p[t_1,\ldots,t_b],\quad |t_i|=2,\qquad
 E=\Lambda(e_1,\ldots,e_b),\quad |e_i|=1 .
\]
On \(R\otimes E\otimes D\) use the cellular differential \(d\) with sign \((-1)^{\deg_E}\), and
\[
       \delta=\sum_i\big(e_i\wedge x_i+
                        t_i\,\iota_i x_i^{p-1}\big),
\]
where \(\iota_i\) is contraction by the dual basis vector. Both have total degree one and anticommute. The exterior relations give \(\delta^2=\sum_i t_i x_i^p=0\). In the filtration by cellular degree the first differential is \(\delta\). On a free summand this is the tensor product of one-variable complexes alternating multiplication by \(x_i\) and \(x_i^{p-1}\), starting with \(x_i\). Each has one-dimensional cohomology in degree zero and is exact above, by the truncated polynomial basis. The finite filtration gives finite-dimensional cohomology of \(d+\delta\), nonzero since the constant cochain is a degree-zero cocycle.

Split \(D\) over the field into its cohomology \(H\) and contractible pairs, with inclusion \(i\), projection \(\pi\) and homotopy \(s\) satisfying \(ds+sd=1-i\pi\), \(\pi s=0\), \(\pi i=1\); extend \(s\) with the sign used for \(d\). Use
\[
 T=(1+s\delta)^{-1} i,\qquad d'=\pi\delta T
                 \quad\text{on }R\otimes E\otimes H .
\]
The inverse is finite since \(s\delta\) lowers cellular degree. From \(T=i-s\delta T\) one gets
\((d+\delta)T=i d'-s\delta(d+\delta)T\), hence \((d+\delta)T=T d'\). As \(\pi T=1\), \(d'^2=0\). Filtering by total \(R,E\) degree, finite in each total degree, shows \(T\) gives a cohomology isomorphism by the first page of cellular cohomology. The term \(\pi\delta i\) vanishes because \(x_i\) acts trivially on \(H\). All remaining terms strictly lower \(H\)-degree.

Tensor over \(R\) with the augmented Čech complex of the variables, starting at \(R\) in Čech degree zero and ending at the full localization in degree \(b\), with the usual sign on the Čech differential from internal degree. This complex is exact below degree \(b\) on a free module, by tensoring the one-variable localization inclusions over the field. Projection of the total complex to Čech degree zero is a cohomology isomorphism. All nonempty localizations are acyclic in \(d'\), since finite-dimensional graded cohomology is killed by powers of each \(t_i\); filter the projection kernel by its finitely many Čech degrees.

In a total cocycle, descend through \(H\)-degrees \(j=m,\ldots,0\), clearing terms in Čech degrees below \(b-(m-j)\) by total boundaries. Such terms are Čech closed: any cancellation by \(d'\) would come from higher \(H\)-degree in a Čech degree already cleared. Čech exactness below \(b\) supplies the required primitives, which through \(d'\) affect only lower \(H\)-degrees. In Čech degree zero closed terms below the bound are already zero. If \(m<b\), every class now projects to zero, contradicting the isomorphism and nonzero cohomology. \(\square\)

### 3.1. Smooth dimension for different cone orders

For \(n\ge2\) put \(T_n=S^3/S^1_{(1,n)}\) with the round horizontal metric, from the action \((z,w)\mapsto(e^{it}z,e^{int}w)\). Let
\[
 Z=\prod_{i=1}^k T_{n_i}\times\mathbb T^s,\qquad
 r=2k+s,\qquad b=\max_{p\ {\rm prime}}\#\{i:p\mid n_i\},
 \qquad k\ge1 .
 \tag{W4}
\]
Use the product metric and any smooth strictly positive orbifold probability density \(\rho\) relative to orbifold volume. Observe a continuous finite probability tuple separating \(Z\). In particular one may affinely encode \(h_i=2|z_i|^2-1,\ v_i=z_i^{n_i}\bar w_i\) by real coordinates and use the first sine and cosine on each ordinary circle.

**Theorem WT.** For the stationary weighted orbifold heat law on \(Z\), the intrinsic quotient is \(Z\) and the possible dimensions of closed connected unweighted smooth heat realizations are exactly
\[
                            d\ge r+b .
 \tag{W5}
\]
In particular the smooth excess of two teardrops of orders \(2,3\) is one, while orders \(2,4\) require two. If the marks separate points, this distinction persists for ordinary unweighted orbifold heat.

**Upper bound.** The action of \(G=\mathbb T^k\) on \(P=(S^3)^k\times\mathbb T^s\) has all stabilizers contained in the finite group \(H=\prod_i\mu_{n_i}\), where \(\mu_n\) denotes the \(n\)-th roots of unity. Their common maximal stabilizer is \(H\). Construct a surjective torus homomorphism \(G\to\mathbb T^b\) injective on \(H\). For each prime dividing some \(n_i\), prescribe a \(b\)-by-\(k\) integer matrix modulo \(p\) whose columns indexed by \(p\mid n_i\) are independent modulo \(p\). Choose the entries by the Chinese remainder theorem. The matrix has full real row rank at a maximizing prime and induces a surjective torus homomorphism. Its restriction to each \(H[p]\) is injective. A nontrivial finite kernel on \(H\) would contain a prime-order element, impossible.

The kernel \(K\) of this torus homomorphism acts freely on \(P\), even if disconnected. The smooth connected manifold \(M=P/K\) has dimension \(3k+s-(k-b)=r+b\). The residual \(\mathbb T^b\) acts locally freely with quotient \(Z\). The original round horizontal distribution descends to an invariant complement on \(M\), with its given metric. Give the residual orbit fields from a fixed Lie algebra basis the metric \(\rho^{2/b}I\), perpendicular to this complement. The pullback of the smooth invariant density is smooth, and the orbit fields are pointwise independent since stabilizers are finite. The quotient metric remains the original horizontal metric. Equivalently, in each slice the transverse cometric is unchanged, and lengths downstairs are attained by horizontal lifts. On the regular locus the orbit volumes are proportional to \(\rho\). Exceptional sets have zero smooth volume. Thus normalized volume pushes to the prescribed probability and the gradient form on invariant functions is exactly the weighted orbifold form. The action preserves the metric, so this subspace reduces the heat. Density of smooth invariant functions in the form domain follows by averaging in the finite orbifold charts. The separating marks generate the whole invariant space by uniform approximation on \(Z\). Their level fibers are the orbits, so QW recovers precisely the stated quotient.

**Lower bound.** The same word table gives any competitor its map \(q:N\to Z\) by QW. By the preceding realization the word space is all of \(L^2(Z,\rho\,d\mathrm{vol})\), and the pullback by \(q\) intertwines heat. Local smooth orbifold functions with invariant cutoffs lift smoothly on the constructed \(M\), hence also on \(N\) by intertwining every generator power. The gradient identities follow by the product rule. Thus the local lifting lemma of [RQ §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/rigidity.md) applies, with density \(\rho\). Its Hessian rank uses only the second-order term at a critical point, and the lowest normal-degree identities used to construct local lifts are unaffected by the smooth drift.

Near the point where all factors are cone points use a chart \(V/H\), with \(V\) a product of invariant disks and a torus-coordinate ball. On \(q^{-1}(V/H)\) the space of germs of smooth lifts to \(V\) is a principal finite \(H\)-cover by that lemma. Its evaluation to \(V\) is a proper submersion: the preimage of a compact set is closed in the finite cover over the compact preimage of its projection. It is onto since the chart map is onto after projection and the lifts differ by all of \(H\). The lifted metric gives equivariant transport along radii, producing a smooth equivariant trivialization \(V\times F\), with \(F\) a closed \((\dim N-r)\)-manifold. The action on \(F\) is free, even for disconnected \(F\), since the germ action is free and the origin fixed.

Every \(h\in H\) can be realized by a path in the regular part of \(V\) from \(v\) to \(hv\) with torus coordinate fixed. Its projected loop is contractible in the global regular part: on every teardrop remove the single exceptional orbit \(z=0\), then fix \(z>0\) real to identify the regular part with an open disk. Over the regular locus the map \(q\) is a proper smooth submersion and thus a fiber bundle. Its cohomological monodromy along this loop is trivial. In the equivariant trivialization the same monodromy acts by \(h\) or its inverse. Hence \(H\) acts trivially on the cohomology of \(F\) at every prime. Restrict to \(H[p]\) at a maximizing prime and apply WP. This gives \(\dim N-r\ge b\). Adding arbitrary closed connected factors supplies all larger dimensions. This proves WT. \(\square\)

The two separate inputs are essential. The local germ action alone gives a free action on the competing fiber. The global regular locus is what makes its cohomology action trivial. This verifies the lower-bound step of QT for \(n_i=2\), including when the extra torus is nontrivial. The argument for an arbitrary local orbifold stabilizer without the contractible projected loops would require a different hypothesis.

## 4. Round laws, fixed-tick selectors and the four-reading certificate

Use the product of the unit round sphere models and ordinary circles with the actions of (W4). Let \(n=n_i\) on one sphere and take \(u=|z|^2\), \(h=2u-1\), \(v=z^n\bar w\). Use the paired probability encoding of [QP](quotient.md). The quotient density is proportional to \(\prod_i\sqrt{u_i+n_i^2(1-u_i)}\) by orbit length on the regular locus. Thus WT applies to this same law, regardless of how many circle directions were used to construct the original round product.

### 4.1. Placement hypotheses

**Corollary WL.** Under the placement conventions and constructions invoked in QP, the least directed separated dimension with (AC2) is \(r\) and the least reversible separated dimension with unrestricted tails is \(r+1\) for all the orders in (W4). Thus the smooth excess relative to the directed minimum is \(b\).

For signed angular label \(a\), the minimal invariant angular monomial is \(v^a\) if \(a\ge0\) and \(\bar v^{-a}\) otherwise. Multiply it by the degree-\(j\) orthogonal polynomial in \(u\) with weight \(u^{n|a|}(1-u)^{|a|}\). The degree and energy are
\[
              l=(n+1)|a|+2j,\qquad E=l(l+2).
\]
This follows by the phase decomposition of polynomials and eliminating lower spherical degrees by orthogonality. Conversely all invariant polynomials lie in these angular spaces by averaging over the acting circle. In the real basis the grid \((l,|a|)\) has bounded multiplicity. Multiplication by \(v,\bar v\) shifts \(a\) by one and \(l\) by at most \(n+1\), by degree and adjunction. Height multiplication has its three-term recurrence at fixed \(a\) with nonzero upward coefficient. The estimates for the real grid, compact quotient heat kernel, basis sup norms and band multipliers required by [RZ §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md) and [S §§3–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) are thus unchanged, with constants allowed to depend on the fixed orders. This verifies the inputs for the same upper bounds.

For the lower bounds the initial angular monomial of order \(|a|\) is reached by \(|a|\) multiplications with intervening waits, without lower terms because it is a minimal-degree harmonic for that angular frequency. A further \(j\) height multiplications reach a nonzero leading term in degree \(l\) with the rest lower in that same frequency. This gives the same \(\asymp m^r\) count for columns with cost at most \(m\).

The selector (Q16) is independent of \(n\). In fact \(x=(l+1)/2\), \(q=e^{-8\tau}\) give the step \(q^{(x^2-1/4)/2}\). The first factors delete every stationary height move. After a first sign \(\sigma\), the exponent in the \(i\)-th comparison factor, before subtracting one from the power of \(q\), is zero for a first incorrect move and \(2d_i(\sigma x+s_{i-1})\) for a correct move. Thus only returned labels survive and the upward-first path from the constant survives with nonzero coefficients. Multiplying by the indicated clearing monomial leaves at least one wait at each slot. The ratios are homogeneous of degree zero, so all elapsed lengths agree. Extra waits at prescribed heights sum to any integer between zero and \(p^2\); the quadratic parts of the exponent from those extra waits are removed by scalar coefficients. The resulting polynomial test cancels all \(1\le l\le M\) and leaves \(l=0\). Its length is \(O(\sqrt M)\) since \(p=\lceil\sqrt{2M}\rceil\). Signed angular multiplicities do not survive at \(l=0\). This confirms the new selector step in QP. The alternating cut and multiscale rank arguments of [chain-cut §§5,7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md) now give WL, using the same padded positive waits, window \(M=Cm\), and nested bases. The general placement machinery is used here as stated.

### 4.2. Four readings suffice even at arbitrarily large cone order

**Theorem W4.** For every order list in (W4), the same short certificate as in [Q4](quotient.md) forces the complete stationary law against any closed connected smooth ordinary heat competitor with continuous likelihoods. At most four readings suffice, with gaps among \(1,2,3\) ticks and only \((1,j,1)\) needed for four readings. No additional spherical coordinates or higher moments are required.

**Proof.** The elementary eigenvalue test is \(\langle w,K(K-e^{-\tau\lambda})^2w\rangle=0\) with \(K=e^{\tau\Delta}\), using \(K>0\) injective. It transfers all eigenfunctions in the observed linear span. Products of two such coordinates can now be expressed with an intervening one-tick wait after rescaling. Consequently all tests \(\langle b_1,K^j b_2\rangle\) for degree-at-most-two polynomials and \(j=1,2,3\) transfer. This includes their eigenvalue tests and linear identities by the positive norm test. Use the Hermitian inner product for these tests and complex bilinear extension for gradient pairings.

On one sphere \(\lambda_h=8,\ \lambda_v=(n+1)(n+3)\). The centered quadratic \(h^2-\int h^2\) has energy 24. Removing the multiple of \(v\) in \(hv\) leaves energy \((n+3)(n+5)\). Finally \(v^2\) has energy \((2n+2)(2n+4)\). These assertions follow from §4.1 and transfer in that order, as do their conjugates. Thus
\[
 \Delta u=4-8u,\qquad
 \Gamma(u,u)=4u(1-u),\qquad
 \Gamma(u,v)=2(n-(n+1)u)v,\qquad
 \Gamma(v,v)=-(n+1)^2 v^2 .
 \tag{W6}
\]
The identities follow by ambient gradients projected to the sphere and the product formula using the transferred residuals. Importantly, the energy of \(v^2\) also recovers its **unweighted** squared norm from \(\langle v^2,Kv^2\rangle\). This gives the simultaneous fourth moment \(\int |v|^4\).

For general \(n\), the missing relation \(|v|^2=u^n(1-u)\) has high polynomial degree. It is forced by the same data. The stationarity identities on powers of \(u\) determine every \(\int u^j=1/(j+1)\) recursively by (W6). Put \(A_j=\int u^j|v|^2\). Using \(\int\Gamma(u,u^j|v|^2)=-\int(\Delta u)u^j|v|^2\) gives
\[
                         (j+n+1)A_j=(j+n+3)A_{j+1}.
 \tag{W7}
\]
The initial \(A_0\) is fixed by the two-reading eigenfunction test. Hence for \(g(u)=u^n(1-u)\) the three terms of
\[
       \int (|v|^2-g(u))^2
          =\int |v|^4-2(A_n-A_{n+1})+\int g(u)^2
\]
are identical to the reference values. The expression vanishes, giving the smooth identity everywhere. Applying \(\Delta\) to the relation recovers \(\Gamma(v,\bar v)\) as well. In polynomial form it is
\[
       2n^2 u^{n-1}(1-u)+2u^n-(n+1)^2 v\bar v .
\]
Indeed on expanding \(\Delta g\) via (W6) the top-degree term reduces using the just proved relation.

Products between factors transfer their sum energies and hence zero cross-gradient pairings. The ordinary circle coordinates transfer their inverse relations and product energies as in Q4. Assign weight two to \(h\) and \(n+1\) to \(v,\bar v\). The top weighted term of each sphere pairing is minus the product of the two weights times the monomial; all other terms have strictly lower weight, including the two radial terms just displayed. Thus for a monomial of component weights \(l_i\) and signed circle frequencies \(b_j\), the nonnegative generator is triangular with diagonal \(\sum_i l_i(l_i+2)+\sum_j b_j^2\). After circle cancellations this is positive except for the constant. Stationarity recursively determines every monomial mean. Finite bounded weight and frequency windows are invariant, so the matrix exponential and those means determine every word at arbitrary positive waits. This proves W4. \(\square\)

**Failure of three readings for the original order and for order three.** On a flat two-torus take the nonpositive generator \(2\partial_x^2+((n+1)(n+3)-2)\partial_y^2\). Put
\[
     \widetilde h=\alpha\cos(2x),\quad
     \widetilde v=e^{iy}(A e^{ix}+B e^{-ix}),\quad
     \alpha=\sqrt{2/3},\quad
     A^2+B^2=C=\frac1{(n+1)(n+2)},\quad
     AB=\frac{C(n-1)}{\alpha(n+3)} .
\]
For \(n=2,3\) positive real \(A,B\) exist since \(2(n-1)/(n+3)<\alpha\). Their sum is below one. Energies and centered moments through degree three match: \(\int h^2=1/3,\ \int |v|^2=C,\ \int h|v|^2=C(n-1)/(n+3)\), with other combinations zero by angular balance and symmetry. On the sphere these values follow by integrating \(u^n(1-u)\) and \((2u-1)u^n(1-u)\) on the uniform interval. On the torus the third value is \(\alpha AB\). Three-time tests of eigenfunctions reduce by self-adjointness to equal-time moments times the two outer heat factors. Thus for lists using only orders two and three we may replace every sphere this way and keep all marginals through three readings at arbitrary gaps, in dimension \(r<r+b\). This verifies the original Q4 counterexample and sharpness also for mixtures of these two orders. The two-frequency construction above does not give that sharpness for larger orders.

## 5. Recovering all cone orders from a rough response

The entropy of the doubled radial map counts the number of teardrops. That count no longer determines the smooth excess in (W5). The angular response retains the missing arithmetic, even after an unknown Lipschitz perturbation.

For \(n=n_i\), write \(z=\cos(\theta/2)e^{i\alpha}\), \(w=\sin(\theta/2)e^{i\beta}\), \(\psi=n\alpha-\beta\). Keep the same phase \(U=\tfrac18\sum_i \theta_i^2\) and the operation (Q8) from [§13](quotient.md). In units of the original metric, time-one geodesic transport along \(\nabla U\) doubles the arclength \(\theta/2\). A crossing of \(\theta=\pi\) changes \(\alpha\) by \(\pi\) and hence \(\psi\) by \(n\pi\). Thus the continuous factor map on each quotient cylinder is
\[
 D(\theta,\psi)=
 \begin{cases}
 (2\theta,\psi),&0\le\theta\le\pi/2,\\
 (2\pi-2\theta,\psi+n\pi),&\pi/2\le\theta\le\pi .
 \end{cases}
 \tag{W8}
\]
At the seam the two descriptions name the same collapsed endpoint. At both original endpoints the image is the collapsed north pole. Keep the ordinary torus fixed. The phase is Lipschitz. For the Sobolev extension of (Q8), the local difference quotients converge in \(L^2\) as stated in §13. Composition with the unit complex exponential preserves convergence, and the rapidly decaying Fourier kernel controls the integral over local displacements. For momentum cutoffs the conjugation identity for each fixed cutoff gives convergence on the original side, and unitarity gives the same error norm on the propagated side. Letting the cutoff radius increase then removes its tail. This checks why cut-locus nonsmoothness of the phase does not alter (W8).

For each factor the continuous map from a doubled parameter cylinder \((\vartheta,\psi)\in\mathbb T^2\) equal to \((\vartheta,\psi)\) for \(0\le\vartheta\le\pi\) and \((2\pi-\vartheta,\psi+n\pi)\) for \(\pi\le\vartheta\le2\pi\) semiconjugates \((\vartheta,\psi)\mapsto(2\vartheta,\psi)\) to (W8). This follows by checking the two halves and \(2n\pi=0\bmod 2\pi\). Radial projection gives the tent factor in the other direction. Consequently \(h_{\rm top}(D)=k\log 2\). The height response and dimension calculation (Q17) still give
\[
             \dim_{\rm box}\operatorname{graph} W
                     =r+k(1-\sigma),\qquad
          W=H+aW\circ D,\quad H=(h_i),\quad
          \sigma=-\log_2 a,\quad 1/2<a<1 .
\]
The map from parameter cylinders to the quotient is Lipschitz using representatives \(\alpha=0,\beta=-\psi\), and bi-Lipschitz on compact interior patches. The cosine coefficient at frequency \(2^m\) is \(a^m\). Since the cosine integrates to zero on each interval of length \(\pi/2^m\), the sum of height oscillations is bounded below by \((\pi/2)a^m/(\pi/2^m)\). The Hölder bound makes the omitted endpoint strips contribute an arbitrarily small proportion. This confirms both the interior lower estimate and the count of \(k+s\) passive angles in (Q17).

**Theorem WR.** In addition to \(W\), take the continuous response
\[
                  V=(v_i)+aV\circ D.
 \tag{W9}
\]
The uniform contraction gives a unique solution. From \(W\) and \(V\) restricted to one designated meridian \(\psi_i=0\) per coordinate, each up to addition of an arbitrary Lipschitz function, one recovers \(a\) and every \(n_i\). In particular one recovers \(b\) in (W4), the excess of the smooth dimension over the directed (AC2) dimension, for this prescribed experiment. No dilation dependent on \(n_i\) is inserted in the radial phase.

**Proof.** The height coefficient at \(2^d\) becomes \(a^d+O(2^{-d})\) by integration by parts on the meridian. Its absolute \(d\)-th root tends to \(a\).

Fix one angular response, take its real part on the indicated meridian, and let
\[
  f_n(\vartheta)=\cos^n(\vartheta/2)\sin(\vartheta/2),
           \qquad 0\le\vartheta\le 2\pi ,
\]
extended continuously and periodically. The second half of the doubled cylinder contributes exactly the sign \((-1)^n\) from (W8), so the unperturbed response on \([0,\pi]\) is
\[
                       \sum_{j\ge0}a^j f_n(2^j\theta).
\]
For each positive odd integer \(m\) take **both** limits
\[
 \begin{split}
  C_m&=\lim_{d\to\infty}a^{-d}\frac2\pi
            \int_0^\pi \Re V_i(\theta,0)\cos(2^d m\theta)\,d\theta,\\
  S_m&=\lim_{d\to\infty}a^{-d}\frac2\pi
            \int_0^\pi \Re V_i(\theta,0)\sin(2^d m\theta)\,d\theta.
 \end{split}                                                     \tag{W10}
\]
A Lipschitz addition contributes zero to each limit because \(2a>1\). Write \(c_j,s_j\) for the ordinary cosine and sine coefficients of \(f_n\) on its full period, normalized by \(1/\pi\).

If \(n\) is even, \(f_n\) has only cosine coefficients and a constant; if \(n\) is odd it has only sine coefficients. These series are absolutely convergent, by the explicit estimates below. For the matching parity of trigonometric test, orthogonality on \([0,\pi]\) gives
\[
          C_m=\sum_{j\ge0}a^{-j} c_{2^j m}\quad(n\ {\rm even}),
 \qquad   S_m=\sum_{j\ge0}a^{-j} s_{2^j m}\quad(n\ {\rm odd}).
 \tag{W11}
\]
In fact before taking a limit the sum is truncated at \(d\), since \(m\) is odd. For the other test all terms with dilation \(2^j\), \(j\ge1\), vanish identically when \(d\ge1\): a sine and cosine of even integer frequencies are orthogonal on this half period, including the constant case. The undilated term vanishes in the limit by the Lipschitz estimate. Thus the opposite family of limits is zero.

For **even** \(n\), integrate by parts on the smooth closed interval before periodic extension. The endpoint differences of the first and third derivatives are \(-1\) and \(-(3n+1)/4\), from
\(f_n(\vartheta)=\vartheta/2-(3n+1)\vartheta^3/48+O(\vartheta^5)\) at zero and reflection at \(2\pi\). Consequently
\[
 c_j=-\frac1{\pi j^2}-\frac{3n+1}{4\pi j^4}+O_n(j^{-6}),
\]
and summing (W11) gives along odd \(m\to\infty\)
\[
 C_m=-\frac{m^{-2}}{\pi(1-1/(4a))}
          -\frac{(3n+1)m^{-4}}{4\pi(1-1/(16a))}+O_{n,a}(m^{-6}).
 \tag{W12}
\]
The second coefficient recovers \(n\).

For **odd** \(n\) put \(N=(n+1)/2\ge2\). Since \(f_n=-(1/N)\,\partial_\vartheta\cos^{2N}(\vartheta/2)\), its nonzero coefficients are
\[
                  s_j=\frac{2j}{N}4^{-N}\binom{2N}{N-j},
                        \qquad 1\le j\le N.
\]
All are positive. Thus the largest odd \(L\) with \(S_L\ne0\) is the largest odd integer at most \(N\). If \(L=1\) then \(N=2\). If \(L\ge3\), the next multiple \(2L\) exceeds \(N\) so \(S_L=s_L\). Its possible values are \(2\,4^{-L}\) for \(N=L\) and \(L\,4^{-L}\) for \(N=L+1\), which distinguish the cases. Exactly one family in (W10) is nonzero, so parity need not be supplied. This proves WR. \(\square\)

The height graph alone distinguishes none of the order lists at fixed \(k,s,a\). In particular \((2,3)\) and \((2,4)\) give identical entropy and height graph dimension but different smooth minima, five and six. The stable angular coefficients distinguish them. The conclusion uses the stated heights, angular seed normalization, and meridian parameter. It does not infer a unique dynamical system from a bare graph dimension.

## 6. One local resolvent detects all hidden heat leakage

The measured quotient alone does not always give the heat law, as the warped example in [§9](quotient.md) shows. The following test uses the compression of **one** resolvent to a set of arbitrarily small positive measure. It applies to arbitrary compact submetry quotients of smooth closed connected manifolds. In particular it does not assume constant fiber dimension everywhere.

Let \(p:M\to Z\) be such a submetry, \(\mu=p_*\mu_M\), \(Bf=f\circ p\) the isometric embedding and \(L_M=-\Delta_M\). Define \(L_Z\) by the lower semicontinuous quadratic form of (Q15), without assuming basic heat invariance. This is the closure of the form on Lipschitz functions. Indeed the ball property identifies that form isometrically with ordinary Dirichlet energy of the pullbacks, by almost-everywhere differentiability. Closure of the graph in the form norm is the relaxation: a sequence with bounded energy and strong \(L^2\) convergence has a weakly convergent subsequence in the upstairs form space, and the closed linear graph there is weakly closed. Thus \(B\) maps its closed form domain isometrically into \(H^1(M)\).

**Theorem WH.** For every \(\lambda>0\),
\[
        G_\lambda=B^*(L_M+\lambda)^{-1}B-(L_Z+\lambda)^{-1}
                           \ \ge\ 0.
 \tag{W13}
\]
For any one such \(\lambda\) and **any** measurable \(E\subset Z\) of positive \(\mu\)-measure, the following conditions are equivalent.

1. \(\mathbf1_E G_\lambda\mathbf1_E=0\).
2. The entire heat semigroup preserves \(B L^2(Z,\mu)\).
3. Heat on this space is exactly the lift of \(e^{-t L_Z}\) at all positive times.

Thus in QW, or WQ when (W3) holds, a single local operator equality decides whether the metric quotient carries the full law. This is a test on the word Hilbert space: \(B\) here takes values in that space, the heat step restricts to it, and all ingredients of (W13) are determined by spectral calculus and the measured metric quotient. Testing an infinite family of functions supported in \(E\) is allowed. One scalar entry of a resolvent is not asserted to suffice.

**Variational identity.** For \(f\in L^2(Z)\), put \(u=(L_Z+\lambda)^{-1}f\), \(v=(L_M+\lambda)^{-1}B f\). The variational identity on the closed lifted form space gives
\[
        \langle f,G_\lambda f\rangle
                    =\|\nabla(v-Bu)\|_2^2+\lambda\|v-Bu\|_2^2 .
 \tag{W14}
\]
Indeed \(Bu\) is the orthogonal projection of \(v\) in the inner product on the right. So condition 1 implies **exact lifting** \(Bu=v\) for all \(f\) supported in \(E\). Condition 3 plainly implies 1.

### 6.1. Accessible gradients throughout the regular set

Write \(Z_0\) for the open dense convex regular stratum of [Kapovitch–Lytchak](https://arxiv.org/pdf/2007.01325#page=2). Its preimage has full volume by §2. In regular coordinates the metric \(g\) is Lipschitz and \(\mu=\rho(z)\,dz\) for a locally Lipschitz strictly positive \(\rho\). Indeed \(p\) is a \(C^{1,1}\) submersion there. On a smaller base chart use finitely many such product boxes covering the preimage of its compact closure, with compactly supported partitions of unity. The local volume Jacobians are Lipschitz and integration in the fiber variables preserves this regularity. On these charts the closed form is locally the usual weighted gradient form: approximation in form norm gives local weak derivatives, and compactly supported smooth chart tests extended by zero are Lipschitz. The equation \((L_Z+\lambda)u=f\) therefore reads locally
\[
            -\partial_i(\rho g^{ij}\partial_j u)+\lambda\rho u
                         =\rho f .
 \tag{W15}
\]
Summed indices are used here and below.

We claim that at every \(z\in Z_0\) the covectors \(du(z)\) span \(T_z^*Z_0\) as \(f\) ranges over bounded functions supported in \(E\) away from a neighborhood of \(z\). If \(Z\) is a point the theorem is immediate. First suppose \(Z_0\setminus\{z\}\) is connected, as it always is in dimension at least two.

Let \(P>\max(2,\dim Z_0)\) be finite. On compact regular chart interiors, \(f\mapsto u\) is bounded from \(L^P(\mu)\) into \(W^{2,P}\), hence \(C^1\). To see the interior estimate, the \(L^2\) resolvent bound and local difference quotients first give \(H^2\) for the divergence equation with Lipschitz coefficients. In nondivergence form the differentiated coefficients are bounded and multiply first derivatives. Interior \(W^{2,q}\) estimates for continuous leading coefficients and Sobolev embedding then bootstrap to \(q=P\) on smaller charts. For a homogeneous equation the local estimate uses only an \(L^2\) bound on a slightly larger regular chart.

Suppose a nonzero tangent vector \(V\) at \(z\) annihilates all the claimed differentials. The functional
\[
                  f\mapsto d((L_Z+\lambda)^{-1}f)(z)V
\]
is represented by a function \(w\in L^{P/(P-1)}(\mu)\). It vanishes almost everywhere on \(E\) away from \(z\). On \(Z_0\setminus\{z\}\) it is a weak solution of the homogeneous equation (W15). For detail take smooth vector fields supported in a small coordinate chart with value \(V\) at \(z\), and integrate the corresponding directional derivative of \(u\) against approximate point masses supported there shrinking to \(z\). By integration by parts each functional is represented by \((L_Z+\lambda)^{-1}f_j\) for \(f_j\in L^2\) supported in the shrinking chart (the negative weighted divergences). On every relatively compact open region separated from \(z\), these representatives are uniformly bounded in \(L^2\) by duality with data in that region, using the homogeneous \(C^1\) estimate near \(z\). Local Caccioppoli estimates then bound them in \(H^1\) on smaller regions. Their distributional limit \(w\) is the asserted weak solution.

Unique continuation from positive measure now gives \(w=0\) throughout the punctured regular set. In local coordinates lift the solution to \(e^{\sqrt\lambda\,s}w(z')\) in one additional variable \(s\). The new equation is divergence form with no zeroth-order term and Lipschitz positive definite coefficient matrix \(\operatorname{diag}(\rho g^{ij},\rho)\). Apply the positive-measure propagation estimate of [Logunov and Malinnikova](https://arxiv.org/pdf/1711.10076), then continue through overlapping charts. Since the singular set and the point \(z\) are null, \(w=0\) in its representing space. This is impossible: take \(f=(L_Z+\lambda)\phi\) for a smooth compactly supported chart function with \(d\phi(z)V\ne0\). Such data are bounded by (W15) and the chart test belongs to the operator domain by integration by parts.

It remains to consider a one-dimensional regular interval, with arclength \(s\in(\alpha,\beta)\). Convexity of the stratum makes its metric the interval metric, with \(Z\) its compact completion. Choose nonnegative nonzero bounded \(f\) supported in \(E\) strictly to one side of \(z\), say the left, with a positive gap. Such a choice exists on at least one side. The resolvent \(u\) is nonnegative by testing the form with the negative part, and strictly positive inside by the one-dimensional strong minimum principle on regular subintervals. Equivalently, a zero would have zero derivative there and \((\rho u')'\le\lambda\rho u\); integrating this inequality twice in either direction forces vanishing on a smaller interval, hence everywhere by connectedness. Test the equation against a Lipschitz cutoff tending to the indicator of the interval from \(z\) to \(\beta\), rising linearly from zero to one immediately to the right of \(z\). This gives
\[
                 \rho(z)u'(z)=-\lambda\int_z^\beta \rho(s)u(s)\,ds<0 .
\]
The other side is identical with signs reversed. Thus the spanning claim holds also for interval quotients, with no boundary condition imposed by hand.

### 6.2. From the accessible gradients to full heat invariance

On a regular chart let \(H_i\) be the horizontal lift of \(\partial_i\). It is locally Lipschitz by the \(C^{1,1}\) submersion and Lipschitz regular metric. Put \(D_i=\operatorname{div}_M H_i\in L^\infty_{\rm loc}\). For data in the spanning claim, the lifted solution identity \(Bu=v\) from (W14) and the two divergence equations imply
\[
              \big((g^{ij}\partial_j u)\circ p\big)
                         \big(D_i-(\partial_i\log\rho)\circ p\big)=0
                  \qquad\text{almost everywhere.}
 \tag{W16}
\]
Indeed the gradients of \(Bu\) have the indicated horizontal coefficients. Taking their divergence differentiates these coefficients once, giving the pullback of \(\partial_i(g^{ij}\partial_j u)\) on both sides. These local formulas are valid weakly by the chart regularity and \(W^{2,P}\) bounds. No equality at a critical or singular fiber is used.

At each regular point finitely many accessible gradients span on a neighborhood by continuity. Take a countable such cover. Equation (W16) yields \(D_i=(\partial_i\log\rho)\circ p\) almost everywhere on the regular preimage. This identifies the horizontal divergence in every fiber direction up to null sets.

To pass the singular strata, let \(\bar h=B^*h\) for smooth \(h\) on \(M\). Integrate by parts against compact regular chart tests to obtain
\[
                \partial_i(\rho\bar h)
                        =\rho\,B^*(H_i h+D_i h),
       \qquad   \partial_i\bar h=B^*(H_i h).
 \tag{W17}
\]
In particular \(|d\bar h|_g\le\|\nabla h\|_\infty\) almost everywhere in the regular set, by conditional averaging of horizontal covectors in a common metric. It has a representative with this Lipschitz bound along regular paths, by local mollification and continuity of \(g\). Convexity and density give a Lipschitz representative on all of \(Z\). Also Jensen gives
\(\mathcal E_Z(\bar h)\le\int_M|\nabla h|^2\).
For Lipschitz \(a\) downstairs, (W17) now gives the mixed form identity
\[
                  \mathcal E_M(Ba,h)=\mathcal E_Z(a,B^*h).
\]
By closure this holds for every form input \(a\) downstairs and every \(h\in H^1(M)\). Hence \(B(L_Z+\lambda')^{-1}f\) solves the full upstairs resolvent equation with input \(Bf\) for **every** \(\lambda'>0\) and \(f\in L^2(Z)\). This gives 3. Conversely, if heat preserves the basic space, smoothing a basic finite-energy function by the heat gives smooth basic functions in the form norm. A continuous almost-everywhere basic function is constant on every fiber by the open-set measure equivalence proved in §2; its smooth instances descend to Lipschitz functions by the ball identity. This proves 2 implies 3 and completes WH. \(\square\)

### 6.3. What coarea and even drift statistics miss

For a smooth Riemannian submersion onto a smooth base with \(\mu=\rho\,dz\), define \(R_t=B^*e^{-tL_M}B\) and let \(M_c\) be a continuous base multiplier. For smooth \(f,g\) the following measured mixed-time expression is intrinsic:
\[
 \lim_{t\downarrow0}\frac1{t^2}\left\langle f,
 \left(B^*e^{-tL_M} M_{c\circ p}e^{-tL_M}B
                               -R_t M_c R_t\right)g\right\rangle
    =\big\langle (I-BB^*)L_M Bf,\,
                  M_{c\circ p}(I-BB^*)L_M Bg\big\rangle .
 \tag{W18}
\]
It follows from the first strong derivative, since \(BB^*\) commutes with the base multipliers. In local coordinates the two residuals are minus the pairing of \(df,dg\) with the fluctuating horizontal drift with components
\(g^{ij}(D_i-(\partial_i\log\rho)\circ p)\).
Varying \(c,f,g\) therefore determines the conditional covariance tensor of this drift. For \(c=1\) the left difference is \(R_{2t}-R_t^2\). This second-order datum tests the failure of the compressed kernels to form a heat semigroup.

Even **every conditional one-point drift moment** can miss the remaining dynamics. On a two-torus take
\[
             g_n=dx^2+\exp(2\epsilon\sin x\cos(ny))\,dy^2,
             \qquad \epsilon\ne0,\quad n=1,2,\ldots
\]
and observe the first circle pair in \(x\). All quotient metrics and pushforward probabilities agree. At any \(x\) the conditional law of \(\cos(ny)\) under the weighted arclength is independent of \(n\). Thus the drift \(\epsilon\cos x\cos(ny)\), including all its horizontal \(x\)-derivatives, has identical joint one-point statistics. But for smooth \(f(x)\) with \(f'\cos x\not\equiv0\) the word law determines
\[
   \langle Bf,L_M^3 Bf\rangle
      =\int_M|\nabla \Delta_M Bf|^2\,d\mu_M
      =A(f,\epsilon)+ n^2 C(f,\epsilon),\qquad C(f,\epsilon)>0 .
\]
Indeed \(\Delta_M Bf=f''+\epsilon\cos x\cos(ny) f'\); its horizontal derivative contributes a common integral and its vertical derivative contributes the positive multiple of \(n^2\), since the remaining factors are periodic functions of \(ny\). The spectral moment is determined at one common positive tick by functional calculus. Hence these laws are pairwise different even though all of the stated quotient and drift data agree.
