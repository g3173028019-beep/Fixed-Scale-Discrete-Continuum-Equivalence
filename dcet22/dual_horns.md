# Bottlenecks and the exact transverse width at fixed state capacity

## 1. A local volume inequality

Continue [DB](dual_balance.md), with the complete operator dual at separation \(a>0\), and let \(X\) denote the joint site graph. For a set \(A\) of sites write
\[
                 m(A)=\sum_{s\in A}\dim H_s,\qquad
                 N_j(A)=\{s:d_X(s,A)\le j\}.
\]
For a positive integer \(l\), put \(H_l(t)=\binom{l+t}{l}\) for real \(t\ge0\). In this chapter \(H_s\) for a site denotes the site space and \(H_l(t)\) with an argument denotes this scalar function.

**Theorem DH.** Let \(t_1,\ldots,t_l\) be members of the generated gradient algebra such that no nonzero polynomial in them vanishes on a nonempty open patch. Choose \(J\) an integer bounding the graph propagation of their multiplications, using their fixed expressions in the original multipliers and \(L\). Then for every nonempty finite \(A\) and every integer \(k\ge0\),
\[
              m(N_{kJ}(A))\ \ge H_l\big(H_l^{-1}(m(A))+k\big).
                                                                   \tag{DH1}
\]
For real analytic data one may take \(l=q\) if finite or any \(l\) if \(q=\infty\). For arbitrary smooth data one can take \(l=d\), using generic real linear combinations of the original coordinates. The inequality for \(m(A)=1\) holds also at the root with \(l=q<\infty\) in every smooth system if its root space is one-dimensional.

**Proof.** In the smooth representation all finite vectors are smooth by finite propagation of \(L\). The stipulated polynomials are non-zero-divisors on smooth vectors. Localize the module of smooth functions by the nonzero polynomials in the \(t_i\), so it injects into a vector space over the rational function field. For the \(m(A)\)-dimensional space of functions at \(A\), choose a field basis of its finite field span, clear a common denominator on a complex basis, and row reduce to distinct leading monomials with component indices. Multiplying by \(1,t_1,\ldots,t_l\) gives at least one dimension for every member of the one-step monomial shadow. The [simplex shadow inequality, CG §2](../dimensions_20261227/curvature_growth.md) gives at least \(H_l(H_l^{-1}(m(A))+1)\) distinct such monomials. They lie in the indicated graph neighborhood by the double commutator identity of UD2. Iteration proves (DH1). At the root one can use ordinary monomial independence directly.

For arbitrary smooth data choose \(d\) linear combinations whose differentials have rank \(d\) at every point of a fixed countable dense subset. At each such point the forbidden coefficient matrices lie in a proper algebraic hypersurface by immersion, so the choice is possible simultaneously. Every open patch then has an open image subpatch, ruling out a nonzero polynomial identity there. In the analytic case each nonzero polynomial function is analytic on the connected manifold and the same follows by continuation. \(\square\)

For example, for \(l>1\) the exterior boundary of width \(J\) satisfies
\[
          m(N_J(A)\setminus A)\ge c_l\,m(A)^{1-1/l}.
\]
If \(A\) is a finite component cut off by a vertex set \(B\), then its exterior boundary of width \(J\) lies in \(N_J(B)\). The same holds for any union of finite components. Thus their total capacity is \(O_l(m(N_J(B))^{l/(l-1)})\) for finite \(B\), by applying the bound to finite unions. This concerns a finite island on one side of a bottleneck. Infinite components are governed separately by [DE](dual_ends.md). In critical scalar dimension \(n=q\) for analytic data, every ball of radius \(R\ge1\), at every site, contains at least \(cR^q\) states and at most \(CR^q\), by (DH1) and Euclidean packing. The graph is necessarily Ahlfors regular in its own metric.

## 2. A sharp width theorem

Fix integers \(1\le k<n\), a real \(0\le\alpha\le1\) and \(\beta\ge0\). Use positions \(z=(z',z'')\in\mathbb R^k\oplus\mathbb R^{n-k}\) relative to the root, and require the additional constraints
\[
          |z''|/a\le C(1+|z'|/a)^\alpha,\qquad
                      m(z)\le C(1+|z|/a)^\beta .                 \tag{DH2}
\]
An upper bound on the permitted thickness means the occupied sites may be a subset of this region. No change in the microscopic separation is made.

**Theorem DH2.** The necessary inequality on every smooth full dual is
\[
                         q\le k+\alpha(n-k)+\beta.               \tag{DH3}
\]
For every operator system having a scalar placement in dimension \(q<\infty\), this is also sufficient, including equality. In particular it gives the exact possible triples \((n,\alpha,\beta)\) for every fixed projection rank \(k\) for all systems in [DBQ](dual_balance.md). At \(\beta=0\) one may require exactly one state at each occupied site. At \(\alpha=0\) the characterization reduces to the ordinary dimension and capacity constraint in \(k\) dimensions. For \(q=4,k=2,n=5\), the sharp width exponent at scalar sites is \(2/3\).

**Necessity.** Packing sites of separation \(a\) in the root ball of radius \(aR\) under the width bound gives \(O((1+R)^{k+\alpha(n-k)})\) sites by a rectangular box count. The prescribed multiplicities then give a total upper count of exponent \(k+\alpha(n-k)+\beta\). Compare the lower bound from root words in [UD2](../dcet2/duality_dimension.md). In particular \(q=\infty\) is impossible under any fixed parameters.

**Construction.** Round the scalar placement after a fixed dilation to distinct integer lattice points in \(\mathbb Z^q\), with bounded jumps still, translating its root to zero. We will map these points, or any subset of the whole lattice, with bounded jumps into the prescribed region. If \(q\le k\) use inclusion in the first \(k\) coordinates. Otherwise put
\[
                      l=q-k,\qquad m=n-k.
\]
Use lattice input \((u_1,\ldots,u_k,w)\), \(w\in\mathbb Z^l\). There is a bounded-jump map \(\psi:\mathbb Z^l\to\mathbb Z^m\) with
\[
       |\psi(w)|\le C(1+|w|)^\alpha,\qquad
       \#\{w:|w|\le R,\ \psi(w)=v\}
                         \le C(1+R)^{\max(0,l-\alpha m)} .        \tag{DH4}
\]
For \(\alpha=0\) take the constant map. For \(\alpha>0,l\ge\alpha m\), take DB3 with source dimension \(l\), target dimension \(m\), and capacity exponent \(l/\alpha-m\), including a ray inside the line when \(m=1\). The radius comparison and multiplicity estimate give (DH4). For \(l<\alpha m\) take the radial lattice bijection [LA2](../dcet21/localdual_radial.md) with exponent \(l/m<\alpha\). All maps take zero to zero.

Use the output
\[
            (|u_1|+|w|_\infty,\ u_2,\ldots,u_k,\ \psi(w)).
\]
Its longitudinal size is comparable up to fixed constants to that of the input. It is Lipschitz on lattice edges. For each fixed \(w\) and output there are at most two possible \(u_1\)'s. Since \(|w|_\infty\) is bounded by the first output coordinate, (DH4) gives the required capacity estimate by (DH3). Group all states with the same output. At \(\beta=0\) separate the bounded multiplicities by using distinct residues in the first coordinate after a fixed dilation. Move the root state to the zero residue. This preserves (DH2), bounded jumps and the radius comparison. Restore the spacing by multiplying all final lattice coordinates by \(a\). The finite-support subspace is unchanged algebraically because fibers are finite. No infinite block or extra state has been introduced. This proves DH2. \(\square\)

If the initial scalar realization has quadratic root-ball Laplace bound, the same quadratic bound persists under this construction because the output norm retains the original radius up to constants. This differs from prescribing every point of the entire target lattice to be occupied, for which [DB2](dual_balance.md) can force higher powers.

## 3. Location-sensitive obstruction in critical capacity

In the hypotheses of DH, write \(B_R^X(s)\) for a graph ball and take the physical root at zero. At each \(s\), (DH1) gives
\[
              m(B_{J R}^X(s))\ge
                 c_l\big(m(s)^{1/l}+R\big)^l \quad(R\ge1).
\]
Its physical image lies in a radius \(C a R\) ball about \(s\). At a center of normalized radius \(r=|s|/a\), the width condition and packing give the upper bound
\[
              m(B_{J R}^X(s))\le
       C'(1+R)^k\big(1+\min(R,(1+r+R)^\alpha)\big)^{n-k}
                                               (1+r+R)^\beta .
\]
One may replace the last factor by the supremum of the actual capacities in the physical ball and the transverse width by the actual local width. Thus even when the root exponent passes (DH3), arbitrarily long thin local patches with uniformly small site capacities can be excluded. For example, for scalar analytic data of rank \(q>k\), no sequence of radii \(R\to\infty\) and centers has its entire radius-\(R\) physical patch contained in width \(o(R^{(q-k)/(n-k)})\) around any affine \(k\)-plane, with that plane allowed to depend on the patch. The previous construction is sharp in the root exponent with precisely this uniform local lower restriction.
