# Aspherical rigidity from a single point of full differential rank

## 1. Singular observations

**Theorem AT.** Let \(M\) be closed, connected and smooth, with \(d=\dim M>0\). For the all-order heat record at a nonconstant complete cutoff, suppose only that the gradients of the observed algebra \(\mathcal A\) span at one point, in the sense of [V](lead_valence.md). The term high-rank means infinitely many common times with a uniform finite jump cap, or a prescribed finite list of rank \(r>n\) in the proposed placement dimension \(n\). If an exact separated comparison exists in that regime then:

* The fundamental group has a free abelian subgroup of finite index and rank \(b\le d\).
* If \(b=d\) the metric is flat. Every aspherical \(M\) in this class is flat.

Consequently for a closed aspherical source under the one-point hypothesis, in any fixed infinite subset of a compact positive interval the minimum is \(d+1\) for flat metrics and infinity otherwise. The same holds for the least dimension admitting some list of rational rank greater than that dimension, with times free. For a prescribed finite list a nonflat aspherical metric is excluded by this argument only in \(n<r\).

The proof uses [AQ](lead_analytic.md) and the phase motion of [RF](../dcet2/review_frequency.md). It bypasses the need for any immersive tuple at the singular points. In particular the last immersion hypothesis of DCET 2.0 is relaxed to a single rank test.

## 2. A finite set of observations with regular-sheet separation

Work on the finite cover \(X=\widehat M\) and group \(G\) of AQ. All functions below are lifted functions. Fix the \(d\) coordinates \(u_i\) used in V, their cometric \(A_{ij}\) and \(a=\det A\). For each entry \(h\) of \(A\) and each original eigenletter choose an irreducible real polynomial relation
\[
                    P_h(u,h)=0
\]
of positive degree in the last variable with \(\partial_h P_h(u,h)\) not identically zero. These exist by V, algebraic independence of \(u\) and characteristic zero. Functions on connected analytic \(X\) that are analytic generate a domain, so one may take the minimal polynomial over \(\mathbb R(u)\) and clear denominators. Put
\[
      b_0=a\prod_h (\partial_h P_h(u,h))^2,\qquad W=(u,A,F,b_0).
\]
All components belong to \(\mathcal A\), and \(b_0>0\) on an open dense set \(O\). If two points agree on \(W\) with \(b_0>0\), their coordinate germs of \(A,F\) agree by the implicit function theorem. This identifies the points by an element of \(G\) by continuation on the universal cover as in AQ. They have trivial stabilizer since \(u\) supplies coordinates. Thus on \(O\) the tuple \(W\) gives an embedding of \(O/G\). It is proper relative to the ambient open half-space specified by \(b_0>0\), by compactness of \(X\).


## 3. Phase tori lift on the regular state space

Fix \(x\in O\). By V each \(W(\exp_x(tv))\) is a finite vector sum of exponentials. Choose a scalar combination detecting the maximum number \(k\) of distinct vector frequencies at this origin, and let \(D(v)\) be its size-\(k\) leading Hankel determinant. It is a nonzero homogeneous polynomial on \(T_x X\). On each connected component \(U\) of \(D\ne0\) the numerically ordered frequencies \(\omega_j(v)\) are distinct, and all vector amplitudes \(A_j(v)\) are nonzero. Frequencies and amplitudes are real analytic in the real sense and semialgebraic on \(U\), by the rational recurrence and Vandermonde inversion. There are finitely many such components.

Let \(T\subseteq(S^1)^k\) be the torus cut out by all integer relations on the frequency functions that hold identically on \(U\). For generic \(v\in U\), outside a countable union of proper analytic zero sets, the rotation \(z\mapsto ze^{it\omega(v)}\) has a dense orbit. Write
\[
                    Y(v,z,t)=\sum_j A_j(v)z_j e^{it\omega_j(v)}.
\]
Every pair \((v,z)\) describes the entire observation trajectory of some geodesic on \(X\). For generic \(v\) take limits of the translated initial states along a sequence of phases tending to \(z\), using compactness at fixed speed and continuity of the flow at every fixed time. Then use density for other \(v\). The same limiting state works for all times by the explicit formula and continuous dependence. The speed is \(|v|\).

Every one of these trajectories passes through \(O\) at some time. The component of \(Y\) for \(b_0\) has some nonzero coefficient since its value at phase \(1\) and time zero is \(b_0(x)>0\). Distinct frequencies and nonzero phase factors keep that component from vanishing identically. At any such regular time the position is determined up to \(G\), with trivial stabilizer. Its velocity is determined on the same sheet by \(\partial_t u\). Thus the compatible initial states form exactly one free \(G\)-orbit throughout \(U\times T\).

These states constitute a smooth finite covering of \(U\times T\). Locally choose one regular time, recover the position and velocity there by the regular tuple and its derivatives, then flow backwards by the same time. The formulas are smooth and give exactly \(|G|\) distinct sheets. At \(z=1\) the states have a distinguished smooth choice \((x,v)\) throughout \(U\). If \(p=|G|!\), pulling back by \((v,z)\mapsto(v,z^p)\) admits a smooth section \(\Phi_v(z)\) with \(\Phi_v(1)=(x,v)\). Indeed loops in \(U\) at phase \(1\) fix that sheet, while loops in \(T\) lift closed after applying the power map. They generate the product fundamental group. By unique continuation of paths,
\[
                    G^t\Phi_v(z)=\Phi_v(ze^{it\omega(v)/p}).
                                                                    \tag{AT1}
\]
Both sides agree at \(t=0\), remaining on the same lifted trajectory.

For generic \(v\) this smooth map is an immersion by differentiating the observed frequency formula at every time. A derivative in its kernel would annihilate the trajectory of observed functions for all times, impossible by distinct frequencies and nonzero amplitudes. The same test on two identical states shows their phases differ by a \(p\)-torsion element. For each such element, equality at one point implies equality everywhere by the dense translation in (AT1). Thus after dividing by a finite subgroup one has an embedded torus \(T_v\) in \(T^*X\), using the metric identification. The restricted symplectic form is constant by translation invariance, and exact. Integrating on the coordinate two-tori proves it vanishes. In particular \(\dim T\le d\).


## 4. Finite index without a uniform inverse derivative

For each regular component \(U\), the based projection \(P_v:T\to X\) of \(\Phi_v\) induces a fixed subgroup \(H_U\subseteq\pi_1(X,x)\), since \(U\) is path connected. It is abelian of rank at most \(d\). It suffices to show that at least one of these subgroups has finite index. Components may have different subgroups. We do not need to lift a homotopy of phase maps through collisions.

Choose a small ambient ball about \(W(x)\) whose preimage in \(X\) is contained in the union of disjoint contractible metric balls around the points in \(Gx\), by compactness and Section 2. On each \(U\) the set
\[
          \mathcal B_U=\{(v,z)\in U\times T:
                           \sum_j A_j(v) z_j^p
                      \text{ belongs to the chosen ambient ball}\}
\]
is semialgebraic, hence has finitely many path components. On each such component the continuous map \(P_v(z)\) stays in one of the disjoint metric balls. Consider just the components mapping to the ball of \(x\). The based homotopy class of the path \(P_v\) along any arc from \(1\) to \(z\), closed by a short arc to \(x\), lies in a single right coset \(H_U g\) per component. Indeed along a parameter path one can choose the arcs continuously by lifting the phase path to its Euclidean universal cover. Changing the arc multiplies the class on the left by an element of \(H_U\).

Any based class is represented by a segment of a geodesic between deck translates on the universal cover. Perturb its initial velocity at \(x\) slightly to a generic one, keeping the endpoint close to \(x\) and the tuple in the chosen ball. Closing by the short arc gives the same class by continuous dependence. The perturbed path is a phase projection by (AT1). Thus finitely many right cosets of the \(H_U\)'s cover the entire group. At least one \(H_U\) has finite index by the coset covering lemma. For completeness one can argue by induction on the number of distinct subgroups in such a finite covering. If all have infinite index, choose a right coset of the last subgroup disjoint from its listed cosets. It is covered by the cosets of the other subgroups. By right translation, replace each originally listed coset of the last subgroup by finitely many cosets of the others. Iteration yields a contradiction. This proves virtual abelianness and \(b\le d\).


## 5. Maximal-rank flatness

For this step we can use [AS, Sections 5–6](audit_singular.md). Indeed AQ supplies an analytic atlas, and V gives the trigonometric hypothesis on the tuple \((u,a)\). Here is the argument, with the role of the lifting construction made explicit.

At \(b=d\) take a finite orientable connected cover \(X'\) of \(X\) with fundamental group \(\mathbb Z^d\). The proof of Sections 2–4 applies there by lifting phases first to \(X\) and then to \(X'\) after one further fixed torus power, divisible by the exponent of the finite monodromy group. The section along the identity lifts at the fixed origin. For a component of full rank the embedded phase torus then has dimension \(d\) and is Lagrangian. Its base projection is an isomorphism on real first cohomology. Its Liouville class is the pullback of some smooth closed one-form on the base. Translate by the negative of that form. The resulting exact Lagrangian is invariant under the translated kinetic Hamiltonian, which is Tonelli. By [Amorim, Oh and Oliveira dos Santos, Theorem 1.5](https://arxiv.org/pdf/1603.06966#page=4), it is a Lipschitz graph. Thus the original invariant torus projects diffeomorphically, since a smooth embedded Lipschitz graph has no vertical tangent. This exhibits \(X'\) as a torus.

To exclude geodesics with conjugate points one must deal with all directions. As in AS, for each regular origin there is a continuous drift map on its unit sphere. In lifted angular coordinates \(a_t\) its values satisfy
\[
                         |a_t(v)-tD(v)|\le C .
\]
One needs only uniformity at that origin. Uniform lengths of the closing arcs follow from restricted analytic cell decomposition for the finite-jet equations defining the covering. For these equations one takes twice the common term bound many jets starting at order zero, which suffice by Vandermonde inversion. The phase maps after the fixed power have definable graphs by the distinguished connected component. Project straight lifts of arcs in a bounded phase period box. One-variable monotonicity applied in a finite chart cover bounds the coordinate variations uniformly. Subtracting the induced linear map leaves a periodic displacement with bounded oscillation. The estimate then extends by continuity from generic velocities as in AS.

For each unit direction of the stable norm of deck translations, minimizing segments to increasingly remote deck translates give by compactness a velocity with that drift. For a supporting functional the corresponding equivariant 1-Lipschitz function calibrates this orbit, by recurrence and bounded total loss. Every state starting at a regular origin is recurrent by the actual phase lift of Section 3, using its own nonzero frequencies. The two supporting distance functions at the ends of a short calibrated segment force a unique initial velocity. Thus the stable unit sphere injects continuously into the unit sphere of velocities by uniqueness and compactness. Invariance of domain makes this onto at \(b=d\) for \(d\ge2\). The circle is immediate. All geodesics from regular origins therefore minimize on the universal cover. Density gives this for every geodesic. Absence of conjugate points and [Burago–Ivanov](https://doi.org/10.1007/BF01896241) give flatness.

For an aspherical source, a finite cover with free abelian fundamental group is homotopy equivalent to the torus of that rank. Nonzero top homology over \(\mathbb F_2\) forces \(b=d\). Finally [C](../dcet2/lead_cost.md) and the [closed-flat construction](../dimensions_20261227/duality_max.md) give the dimension assertion. This proves AT.
