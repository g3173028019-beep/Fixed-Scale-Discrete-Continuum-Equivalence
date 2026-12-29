# EC. Escaping symmetries force congestion at a single label

## 1. Main result

Keep the critical signed incidence problem of [PF](../dcet21/power_final.md). Thus \(d\ge3\), \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\) in a word metric, its growth degree is \(Q=d+1\), and \(A\) is a connected graph with a regular location map \(f:A\to Y\). A label map \(\pi:A\to\mathbb Z^d\) sends edges to coordinate steps and admits lifts of all lattice paths at unit cost. Over each finite connected component above any finite label cube assume positive vertex weights with signed edge transports giving these margins in both directions. The weights may depend on the component. This is the weaker finite-component hypothesis of PF4, preserved under pointed limits of marked graphs by stabilization. It holds for every ordinary signed lift in [NI](../dcet21/nil_incidence.md), including components with arbitrarily small or nonuniform positive weights. One can pull back orthant labels under the coordinatewise absolute value map.

Say that the projection has **bounded endpoint congestion** if for some fixed \(B\ge1\), for each label pair \(p,q\) and each finite set \(S\subset\pi^{-1}(p)\), one can choose \(x'\in\pi^{-1}(q)\) for each \(x\in S\) with
\[
              d_A(x,x')\le B\|q-p\|_1,\qquad
              \#\{x\in S:x'=z\}\le B\quad(z\in A).
\]
The choices may depend on the whole test. This includes all coverings of the lattice one-skeleton. It does not require consistent choices across pairs or a bound on congestion at intermediate times. The class of marked graphs satisfying a fixed such bound is closed under pointed limits, by testing finite lists and fixed displacements.

**Theorem EC.** Under these assumptions, if a label-preserving automorphism \(g\) of \(A\) has even one infinite orbit then the projection has no bounded endpoint congestion. More precisely:

1. For some \(c>0\) independent of \(g\), every vertex \(a\) and every integer \(n\) satisfy
\[
                     d_A(a,g^n a)\ge c |n|.                    \tag{EC1}
\]
The number of \(\langle g\rangle\)-orbits meeting \(B_A(a,R)\) is \(O_{g,a}(R^d)\), whereas \(|B_A(a,R)|\asymp_{g,a} R^{d+1}\).
2. For every \(N\) there is a label \(p\) such that
\[
           \liminf_{R\to\infty} R^{-1}
            |B_A(a,R)\cap\pi^{-1}(p)|\ge N.                    \tag{EC2}
\]
3. For every fixed \(K\ge1\) and \(\eta>0\), there is a label \(p\) as in part 2 and \(R_0\) such that, for every \(R\ge R_0\), for all but at most an \(\eta\) fraction of \(q\) in the lattice radius-\(R\) ball about \(p\), the set \(S_R=B_A(a,R)\cap\pi^{-1}(p)\) cannot be carried within distance \(KR\) into \(\pi^{-1}(q)\) with endpoint multiplicity \(\le K\).

No finiteness of the vertex stabilizers, orbit count per label, or comparability of relative indices is imposed. In (EC2) the label may depend on \(N\). A single fiber with superlinear growth would be a stronger assertion.

**Proof.** Since an automorphism is an isometry and balls are finite, a finite orbit would bound every other orbit, hence make it finite. Thus the powers of \(g\) act freely on vertices. Put \(L(n)=d_A(a,g^n a)\). For each of the \(\gtrsim R^d\) labels within distance \(R\) of \(\pi(a)\) choose a state within \(R\) of \(a\), by lifting a shortest path. All its translates with \(L(n)\le R\) lie within \(2R\) of \(a\). Different combinations of label and exponent give distinct vertices. Regularity and group growth therefore give
\[
                   \#\{n:L(n)\le R\}\le C R
\]
with \(C\) independent of the basepoint and automorphism. For fixed \(n\ge1\) use the distinct integers \(jn+i\) with \(0\le j<t,\ 0\le i<n\). Their lengths are at most \(tL(n)+nL(1)\). Divide the count by \(t\) and let \(t\to\infty\). This proves (EC1). Taking the powers \(0\le n\le R/L(1)\) in the original counting argument gives the lower bound of order \(R^{d+1}\) centered at \(a\). Taking one representative of each orbit meeting \(B_A(a,R)\) and applying these same powers proves the orbit count.

Fix any large integer \(l\). By [NC](../dcet21/nil_collapse.md) with label radius \(dl+d\) there is a finite component \(U\) over a label cube of half-side \(l\). It has a state over each label of that cube, by path lifting, and admits the local balance condition above. By PF1 there is a label \(p\) for which
\[
               |U\cap\pi^{-1}(p)|\ge c_0 l^{1/E},
      \qquad E=Q(1+Q(2d+2)).
\]
At \(d=4\) this uses \(E=255\). All the translates \(g^i U\) are disjoint. Indeed any meeting forces equality, because they are connected components of the same induced subgraph above the same cube. A nonzero power preserving \(U\) would have a finite orbit. Thus for \(R>2\max_{x\in U}d_A(a,x)\), the \(\lfloor R/(2L(1))\rfloor+1\) translates of nonnegative exponent through that bound supply at least \(c_0 R l^{1/E}/(2L(1))\) distinct vertices in \(S_R\). This proves (EC2) on choosing \(l\) sufficiently large.

Each successful target label in part 3 requires at least \(|S_R|/K\) distinct vertices in \(B_A(a,(1+K)R)\). The sets for different target labels are disjoint, while this latter ball has at most \(C'(1+K)^{d+1}R^{d+1}\) vertices. Choosing \(l\) still larger proves part 3 and the exclusion. \(\square\)

## 2. All symmetries with bounded displacements at a basepoint

When endpoint congestion is bounded the linear counting improvement is surprisingly strong.

**Theorem EC2.** Assume bounded endpoint congestion with fixed \(B\). For any basepoint \(a\), any label-preserving automorphism group \(G\), and any fixed \(L\ge1\), the subgroup
\[
                H=\langle h\in G:d_A(a,ha)\le L\rangle
\]
has **only finite vertex orbits**. The size of the orbit of \(a\) is bounded by a uniform function of \(d,B,L\) and the fixed regular placement constants. The same uniform bound applies to any connected component of the distance-\(L\) graph on any single label-preserving orbit, even if the orbit itself is infinite.

Indeed the points of \(Ha\), joined at ambient distance \(\le L\), form a connected locally finite transitive graph. If infinite it has polynomial growth by regular placement and the Lipschitz inclusion into \(A\). Apply [Trofimov's theorem in Tessera and Tointon, Theorem 2.1](https://arxiv.org/pdf/1908.06044#page=5) to the subgroup induced by \(H\). It yields an infinite finitely generated virtually nilpotent quotient acting with finite stabilizers on an infinite quotient graph with finite blocks. This group contains an infinite-order element, since finitely generated torsion nilpotent groups are finite. A lift has an infinite orbit in \(A\), contradicting EC. If \(Ha\) is finite all other orbits are within bounded distance of it for each vertex and thus finite.

To see uniformity, suppose there are larger and larger such finite orbits for the same constants. Recenter the marked graphs at \(a\), translating labels and locations to their origins. Stabilize all finite balls, keeping both increments on the edges. Full location and label maps in the limit follow by integration along paths since every finite cycle obeys the increment identities. The regularity, label lifts, finite-component solvability and endpoint congestion persist. For each fixed integer \(r\), stabilize the set of all restrictions to the radius-\(r\) ball of elements of \(G\) moving \(a\) by at most \(r\), together with inverse restrictions. These are finite lists of possible pairs of maps between fixed finite balls, ignoring repetitions. Extract diagonally as in [PF5](../dcet21/power_final.md). Every sequence with bounded root displacements has a subsequential limit on all balls, together with its inverse, acting as a label-preserving automorphism. The simultaneous limiting collection is a group by diagonal approximation of products and inverses.

The finite orbit graphs have uniformly bounded degree, hence contain arbitrarily long simple paths from their roots. Each such path can be written \(a,g_1a,g_1g_2a,\ldots\) with all factors moving \(a\) by at most \(L\). For every fixed length take convergent subsequences of these finitely many factors. Distinct path vertices remain distinct in the stabilized balls. Thus the limit group generated by elements of displacement at most \(L\) has an infinite orbit, already excluded. The description of a component on an arbitrary single orbit is identical with its own starting point as \(a\). \(\square\)

**Corollary EC3.** Suppose also that for every label, the number of orbits under some common label-preserving action is uniformly bounded by \(b\). Then the incidence problem is impossible, independently of relative stabilizer indices.

To prove this, [RL2](../dcet21/regular_lifts.md) forces arbitrarily large connected components over unit cubes. Such a component \(C\) has at most \(2^d b\) orbits under its setwise stabilizer, because any state-equivalence within \(C\) maps the entire component to itself. In the intrinsic metric of \(C\), the orbit of any one of its vertices is a \((2^db-1)\)-net. Indeed a path in the orbit quotient lifts from any representative by successively applying automorphisms. The orbit therefore becomes connected at ambient threshold \(2^{d+1}b+1\). By EC2 its size is uniformly bounded. The ambient ball bound and the net property then bound \(|C|\) uniformly, a contradiction. The same argument shows that any large unit-cube component must itself contain arbitrarily many rooted marked isomorphism types over one of its labels, where the marks retain only the directed label increments.

**Scope.** The additional congestion hypothesis of EC2 and EC3 cannot be inferred from positive margins of signed couplings by discarding negative entries. Theorems EC1–EC3 are geometric consequences of the finite-component balance hypothesis and the stated congestion assumption where imposed. They do not use a prescribed correspondence between microscopic sites and smooth points.
