# Subgroup-chain assembly, commuting trees and homogeneous quotients

I find no obstruction in [LC](Lie2.md) or its use of [PB1](review-Lie.md). The checks below give the explicit recursion through a tensor product, clarify how numerical energy collisions are handled, and verify the positive implementation. Two further applications give the sharp ambient dimension for the whole commuting-tree family of PB5 and the sharp quotient dimension for a chain ending in a regular spherical pair. The latter includes spaces with unbounded multiplicities as representations of the top group.

## 1. The branching calculation

Use \(G\supset K\) and the mixed ordered basis of [LC §§2–3](Lie2.md). The following choices can be made simultaneously along a finite chain.

* Extend a maximal torus of the smaller group into one of the larger group. An arbitrarily small regular perturbation of the smaller chamber element in the larger Cartan preserves all strict signs from the smaller roots. Every \(K\)-negative root vector is a sum of negative \(G\)-root vectors. A zero restriction of a large root causes no difficulty for this assertion.
* The lower central series of \(\mathfrak n_G^-\) is stable under \(T_K\). Its intersections with \(\mathfrak n_K^-\) are sums of the individual negative \(K\)-root lines since these have distinct nonzero weights there. Extend the lines inside each weight space through this filtration. Ordering all \(K\)-letters first does not change the depth of any element. The bracket of letters of depths \(a,b\ge1\) is a combination of letters of depth at least \(a+b\).
* Inserting a moving letter into an ordered word can reverse its direction after a bracket. The remaining letters stay ordered. Each uninterrupted run of swaps has at most the original word length many possible bracket locations. A branch has at most the fixed nilpotency class many brackets because the moving depth increases strictly. This proves polynomial coefficient cost per insertion and bounded exponent change. Commuting an arbitrary generator through an entire power block uses adjoint nilpotence on the full complexified Lie algebra, since the block letter belongs to \(\mathfrak n_G^-\). Iterating for a bounded number of generators retains these estimates.

The positive Casimir used in the raising recursion is auxiliary. Its coefficients need not match those in the actual Laplacian. On a nonhighest weight \(\mu\) the positive scalar for the sum of lowering times raising has a fixed lower bound: \(\|\lambda\|\ge\|\mu\|\) in the chosen invariant metric, and \((\rho,\lambda-\mu)\) is bounded below by the smallest positive simple-root pairing with \(\rho\). Central weights cancel. The recursion costs at most \(CR\) in summed norms per stage with \(R=2+|\lambda|\), and runs for \(O(R)\) stages. Reordering then projecting the highest space gives a **linear coefficient choice** with norm \(\exp(O(R\log R))\). It need not invert any one selected basis of the multiplicity space.

For (LC5) the initial vector has \(K\)-weight \(\alpha\) and a nonzero highest projection has already been required. Every other possible type \(\gamma\) therefore strictly dominates \(\alpha\), with the same central part. A bounded word in \(K\)-lowerings preserves each such type. After tensoring with the fixed \(K\)-type \(\beta\), a surviving summand must hit \(\delta\), both before and after applying \(J^*\) since that map is an intertwiner. Tensor reciprocity bounds \(\gamma-\delta\) as well as \(\delta-\alpha\). The positive auxiliary Casimir separates just these competing types from \(\alpha\) with a uniform gap; collisions among competitors themselves do not matter. Replacing the input highest projection inside (LC4) is consequently valid. The final output projection is essential in this argument.

Here is an explicit form of the transfer past \(J^*\). For a negative basis letter \(Z\), a first-leg vector \(v\), and a small-leg vector \(w\),
\[
  J^*((Z^j v)\otimes w)=
       \sum_{l=0}^j(-1)^l\binom jl Z_\nu^{j-l}
                             J^*(v\otimes Z_\tau^l w).
                                                               \tag{LCa}
\]
It follows by writing \(Z\otimes I\) as the total action minus \(I\otimes Z\), two commuting terms for this one letter. Apply (LCa) from the left of the ordered word, keeping the unprocessed suffix in \(v\). This never interchanges total actions of different letters. At most a bounded number of letters can go to the small representation because each strictly lowers a fixed dominant functional there. The new small-leg vector remains in the same fixed representation, so the last coupling on the top highest vector has only bounded depth below the new highest weight. The preceding PBW bookkeeping proves bounded displacement and polynomial cost, without using the large right inverse in a local matrix entry.

## 2. Assembly and energy labels

Normalize the evaluation identification \(C\otimes u\mapsto Cu\) by
\[
          \langle C,D\rangle
             =\operatorname{tr}(C^*D)/\dim V_\alpha
\]
on the intertwining space for type \(\alpha\). Schur's lemma gives \(C^*D=\langle C,D\rangle I\), so the evaluation is an isometry after the orthogonal decomposition by child types. With a fixed chain of types, the corresponding multiplicity spaces tensor; different chain types are orthogonal in the first direct-sum decomposition where they differ. The right inverse is the direct sum of tensor products of the individual linear coefficient choices. Its norm is bounded by the maximum of these products, and every intermediate highest weight is \(O(R)\) by restriction. This proves the required subexponential cost even with arbitrarily high branching multiplicities.

For the product of two matrix coefficients, resolve the small tensor factor with the same top summand embedding on both representation legs, dualizing on the covector side. On the acting side, inserting \(\sum K'K'^*=I\) between the two child spaces gives exactly the coupling in (LC3) and a child coefficient with \(K'^*\). Repeat with this embedding on the next level. Every small child vector comes from a fixed finite list. Every large child has a bounded shift relative to its source child by tensor reciprocity. The number of terms is polynomial in \(R\): the chain length is fixed and each tensor decomposition has at most the dimension of its tensor space many irreducible copies. The Peter–Weyl normalization gives only ratios of square roots of polynomially bounded dimensions. The dual highest-weight shift is bounded since duality acts by a fixed linear map on the weight lattice.

For the grid, the top integral weight coordinates and all acting-side exponents determine every child label downward by (LC1). The opposite exponents give the remaining \(b_G\) variables, with no basis index for an additional unresolved multiplicity. Folding the signed coordinates multiplies fiber sizes by at most a fixed power of two. Passing to the real synthesis \(\operatorname{Re}S\) on the underlying real label space doubles slots once. For real multipliers the complex matrices realify to sparse real matrices intertwining this synthesis. The vector obtained by applying the complex right inverse to a real vector is a valid real-coordinate lift, even if conjugation on the long monomials is not sparse.

An invariant quadratic at one level acts as a scalar on its type, and a central infinitesimal generator acts by its weight. Thus the total energy is assigned on the original orthogonal chain summands, before synthesis. Orthogonal summands of coincident numerical energy can stay separate. Positive definiteness of the total cometric gives the lower form bound by a positive multiple of the full group Casimir. On each top type this yields \(E\ge c|\lambda|^2-C\), independently of any negative coefficients in the chain formula. Polynomial label counts and \(\exp(O(R\log R))\) costs give (PB1) on energy blocks, including all coincident labels at that energy.

## 3. Positive implementation of one-sided synthesis

I checked [PB1](review-Lie.md) against the actual [mixed carrier formulas (C14)–(C18)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md). The distinction between \(SR=I\) and \(RS=I\) is important. Write \(S_E,R_E\) for the finite maps at an energy, \(P\) for the true downstairs low projection, \(P_+\) for the upstairs high projection, and \(Q_+\) for the high labels. The hybrid multiplier in (PB2) gives the two identities
\[
 \begin{aligned}
    \mathcal S\mathcal T_i (f,0)
            &=(P+P_+)M_i f,\\
    \mathcal S\mathcal T_i (0,w)
            &=(P+P_+)M_i S w .
 \end{aligned}
\]
For the first use \(SQ_+=P_+S,\ ST_i=M_i S,\ SRf=f\). The second uses no right inverse. Both hold on algebraic sums. The low part is the complete low space **downstairs**. The compressed action preserves every downstairs vector, and the blank matrix is the identity also on the high label kernel. Starting from the low unit, the synthesized products thus evaluate every word correctly. Finite spectral support at each fixed product follows from the grid bandwidth and the finite fibers, since the image of any finite support under \(R\) is finite. The scalar carrier sums in (C15) contract each replicated low excursion by \(b_0 B^j a_0=1\), including \(j=0\); their external factors are \(\rho a_0=b_0 1=1\). The argument never reverses the order of the nonsymmetric label matrices.

For a low energy \(E\) and high energy \(F\), a nonzero top-right block \(PM_iS_F\) requires some original transition between labels at those two energies by \(M_iS_F=ST_i|_F\). The same assertion in the other direction uses the support of \(R_E\) on labels of energy \(E\). Consequently the minimum participating energy on either side tends to infinity with the threshold, even when many low vectors are delocalized linear combinations within a shell. Grouping the grid into cubes larger than the displacement and all low addresses gives interaction radius at most two after shifting the high cells. All affected scalar edges have a fixed positive lower bound for the fixed radius-two carrier of [§10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md).

In (C16) the factor \(\zeta_j=e^{-aE_j/2}\) is attached to the same sender label in both kernels. Use the orthogonal grid functions for low labels and signs for high labels. The first perturbation has vanishing uniform size by summing these sender factors times the low sup norms or one. The second, after division by \(\zeta_j\), is bounded before terminal probability weights by a constant times
\[
      \exp[-a E_j/2-a E_k+\epsilon(E_j+E_k)]
\]
per pair. Choose \(\epsilon<a/4\), using smaller exponents for the factors in (PB1) and the low eigenfunction bounds. Both sums converge by the assumed heat summability and their moving tails vanish. There is no factor from the number of auxiliary sign states, since they are averaged with probability weights. The perturbations vanish relative to the strictly positive baseline on every affected edge. Exact grid quadrature and sign orthogonality give (C17). The omitted low boundary frequencies have no measured label for a large threshold, which gives both band actions and the stationarity identities in (C18).

For commutation, \(Q_s\) has a right factor \(e^{-(s-a)E_k}\) on local receiving frequency \(k\); on that same frequency \(\mathsf L Q_t\) acts by \(e^{-tE_k}\) times either the scalar carrier or the identity. All other local directions are annihilated by \(\mathsf L Q_t\). The factors multiply symmetrically in \(s,t\) without an adjoint relation for the nonblank multipliers. Finally, the two positive rectangular baselines are contractions between the appropriate stationary \(L^2\) spaces by Jensen. Pointwise relative \(o(1)\) errors therefore give operator-norm \(o(1)\) errors uniformly in the prescribed interval. The centered carrier norm and the first omitted true low-band multiplier have a uniform strict margin below \(e^{-s\Lambda}\). This proves the complementary norm cutoff along with positivity and irreducibility. No global bounded inverse of \(S\) is needed.

The torus constraint in LC §6.1 has full row rank in the top weights alone before imposing dominance inequalities, since restriction of weights to a subtorus has full real rank. Restricting to the lattice kernel then folding leaves bounded displacement and fibers. In §6.2 the inactive negative root operators can be put last in an ordinary root basis, with common annihilation of the occurring highest vectors. Their omission is compatible with the coefficient estimates. The Weyl comparison for the sum of independent occurring weights uses an additive monoid of occurring weights, which follows by the nonvanishing of products of nonzero analytic highest functions on a connected group. These two quotient arguments check out.

## 4. The full commuting-tree family has the sharp upper dimension

Use the tree and the normalizing abelian algebra \(\mathfrak t\) of [PB5](review-Lie.md). In fact the extra sum in (PB7) can be dropped. The upper dimension is \(\dim G\) for any such tree, with the matching minimum when the observed gradient algebra has full rank somewhere. The same result holds for finite free isometric quotients. No assumption of disjoint simple ideals or of a multiplicity-free restriction is needed.

Let \(T=\overline{\exp\mathfrak t}\), a torus. It normalizes every node by closedness. Start with a frontier consisting of the root. Replace one node at a time by all its children, removing leaves when they are processed. At each stage take the product of the current node groups together with \(T\). Distinct frontier nodes commute elementwise by taking their first distinct ancestors. Each product is a compact connected subgroup: the node product is a subgroup by commutation and \(T\) normalizes it. The sequence descends by inclusion from \(G\) to \(T\). Repeated groups are harmless.

A node at the stage just before its replacement is normal in that stage's product. Its Casimir for the restricted common invariant form is therefore an invariant quadratic of that whole group. This remains true for any node-invariant symmetric quadratic, since the connected torus acts by inner automorphisms on the node. In detail, for a normalizing infinitesimal generator \(Z\) and the orthogonal projection \(P_j\) to the node algebra, \([Z-P_j Z,\mathfrak k_j]=0\) by invariance and normalization. Thus the action is infinitesimally inner and the torus is connected. The terminal abelian quadratic of PB5 belongs to the center of the final group \(T\). Add contributions assigned to the same stage. The entire operator is now of the form in LC, with the original positive total cometric. This proves the improvement.

## 5. Spherical fibers at the bottom of a general chain

Take a chain \(G=G_0\supset\cdots\supset G_s=K\) as in LC. Let \(H\subset K\) be closed and suppose
\[
                \dim V_\alpha^H\le1
                     \qquad(\alpha\text{ an irreducible of }K).
\]
Write \(\Lambda_H\) for the set of \(K\)-highest weights with nonzero \(H\)-fixed vectors, \(r'\) for the rank of its integer span and \(b'\) for the number of positive \(K\)-roots pairing nontrivially with some member of \(\Lambda_H\). Call the pair regular here if \(b'=b_K\), equivalently if \(\Lambda_H\) contains a strictly dominant weight on the semisimple part. The equivalence follows from the additive monoid argument in LC §6.2.

On \(G/H\) take the operator induced on right \(H\)-invariants by the chain expression through \(K\), allowing also any invariant symmetric quadratic under \(H\) in generators of \(\mathfrak k\). Require only that the induced cometric **on \(G/H\)** be positive definite. The operator preserves the right \(H\)-invariants and is symmetric for the quotient Haar probability, which is the invariant metric's normalized volume. Its principal symbol is the stated cometric, and it kills constants. Its difference from the nonnegative Laplacian is a real formally self-adjoint operator of order at most one killing constants, hence zero by formal adjunction. In particular the metric is an ordinary Riemannian metric on the quotient. No ellipticity is needed on the discarded directions.

**Theorem LQ.** For every complete finite band the full directed construction holds in
\[
                      \dim(G/H)+b_K-b'                             \tag{LQ1}
\]
coordinates. Thus a regular terminal pair gives \(\dim(G/H)\), the sharp minimum under the full gradient-rank condition. Both assertions persist on finite free isometric quotients. The upper steps above \(K\) may have arbitrary branching multiplicities.

**Proof.** In the acting-side decomposition of LC §4 terminate at \(V_\alpha\) for \(K\). Retain precisely \(\alpha\in\Lambda_H\), and at each such type replace the last ordinary monomials by the single unit \(H\)-fixed vector \(u_\alpha\). Indeed the higher multiplicity spaces tensor with \(V_\alpha^H\) after taking right invariants. The extra \(H\)-invariant quadratic in \(\mathfrak k\) acts by a scalar on that line, preserving every earlier multiplicity factor. Ellipticity downstairs compares the energy with the full positive Casimir of \(G\) on the quotient, whose symbol is the positive normal quotient cometric. Thus \(E\ge c|\lambda|^2-C\) on each occurring top type exactly as in LC.

The synthesis and right inverse are the same direct sums of tensor products as before, with unit norm for each terminal line. In the multiplication recursion the last small fixed vector is \(u_\beta\). For any terminal isometric summand embedding \(J:V_\delta\to V_\alpha\otimes V_\beta\),
\[
           J^*(u_\alpha\otimes u_\beta)\in V_\delta^H .
\]
It vanishes on absent terminal types and otherwise has one scalar coefficient of modulus at most one. All other couplings have the displacement and cost of (LC3). Thus this final choice creates no new transition cost.

The opposite leg of the top block uses \(b_G\) exponent coordinates. The acting-side transitions above \(K\) cost \(\sum_{j<s}(b_{G_j}-b_{G_{j+1}})=b_G-b_K\). Before restricting terminal weights this gives \(r_G+2b_G-b_K\) coordinates. The terminal weight from (LC1) is linear in the acting-side exponent lists and the top weight. Its dependence on the top weight alone is the restriction to \(T_K\) in compatible tori, surjective over the reals. Membership in the real span of \(\Lambda_H\) therefore imposes \(r_K-r'\) independent rational linear constraints on the original lattice. Choose coordinates on the kernel lattice and then fold signs, preserving bounded fibers and bounded edge displacement. No assertion that all lattice points satisfy dominance or occurrence is needed.

By the multiplicity-free count of LC §6.2, \(\dim(K/H)=r'+b'\), with the same formula when the quotient is a point. Thus
\[
       r_G+2b_G-b_K-r_K+r'
                  =\dim G-\dim H+b_K-b' .
\]
This proves (LQ1) by PB1. For a further finite free isometric quotient use the true downstairs low space in that argument. The lower bound follows from the independent gradient-coordinate monomials and [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). \(\square\)

### Examples beyond either endpoint case

1. Let \(G=SU(4)\), \(K=SU(2)\times SU(2)\) embedded in two diagonal blocks, and \(H\) the diagonal \(SU(2)\) inside \(K\). By self-duality of \(SU(2)\) representations and Schur's lemma, the highest weights with fixed line are exactly \((l,l)\), \(l\ge0\). Thus \(r'=1\) and both positive roots are active. There is one genuine terminal rank constraint. The resulting sharp upper dimension for \(G/H\) is twelve. In contrast \(G/H\) cannot be multiplicity-free for \(G\), since then LC §6.2 would bound its dimension by \(r_G+b_G=9\).

2. Take \(G=SU(k+1)\), \(K=SU(k)\), \(H=SO(k)\) in the standard block, \(k\ge3\). To see the terminal multiplicity bound directly, write
\[
     \mathfrak{sl}(k,\mathbb C)=\mathfrak b\oplus\mathfrak{so}(k,\mathbb C)
\]
as vector spaces, with \(\mathfrak b\) the upper triangular traceless subalgebra. In any irreducible take a nonzero highest covector \(\ell\) for this Borel. Evaluation by \(\ell\) is injective on the \(H\)-fixed space. In fact if an invariant \(u\) is killed by \(\ell\), every ordered Lie word applied to \(u\) is killed by \(\ell\), by PBW with the Borel letters first. The orthogonal Lie algebra letters kill \(u\) and the Borel acts by scalars on the covector line. Irreducibility forces \(u=0\). Now \(\dim(K/H)=(k^2+k-2)/2=r_K+b_K\), so the multiplicity-free count forces \(b'=b_K\). Theorem LQ gives the upper dimension \((k^2+5k)/2\), sharp for full-rank bands. It is strictly greater than \(r_G+b_G\), again excluding top-group multiplicity freeness.

For nonregular terminal pairs (LQ1) retains the explicit excess \(b_K-b'\). This proof does not show that the excess is necessary. In particular applying LC §6.2 directly when the **whole** quotient is multiplicity-free can do better.
