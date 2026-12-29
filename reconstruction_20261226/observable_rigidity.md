# Recovery without exact closure of the first products

## 1. A criterion in terms of the reached subspaces

Use the real heat-band observations and half words of [the repeated-observation note](time_moments.md). Put \(R_j=\overline{\mathcal R_j}^{\,L^2}\). A subspace of probes \(V\) is called separating here if the simultaneous map \(x\mapsto(f(x))_{f\in V}\) is injective. Use a basis to give this map finite coordinates. No labelling of these coordinates is required in testing equivalence. Only an orthogonal equivalence of the abstract observed spaces preserving 1 and the recorded tensors is allowed.

**Proposition R1.** The space \(R_j\) is the closed span of the spectral projections of \(fu\), \(f\in V,\ u\in R_{j-1}\). In particular
\[
 R_2=L^2(Y)\quad\Longleftrightarrow\quad
 \operatorname{span}\{\Pi_\lambda(fg):f,g\in V\}=\ker(\Delta-\lambda)
 \text{ for every eigenvalue }\lambda.
\]
The right side is a rank condition on the matrix of triple products against each eigenspace, stronger than one product having infinitely many nonzero coefficients. A necessary condition is that each eigenspace have dimension at most \(\dim\operatorname{Sym}^2 V\). For eigenspaces above the cutoff one can replace this by \(\dim\operatorname{Sym}^2(V\ominus\mathbb R1)\).

**Proof.** Each \(R_j\) is invariant under \(K=e^{-\tau\Delta}\) and, by self-adjointness, reducing. Therefore all its spectral projections preserve \(R_j\). The multiplication operators are bounded, so one can replace the algebraic preceding stage by its closure. Conversely the closed sum of the projected images is invariant and contains every generating product, proving equality. Since \(V\) is invariant and contains 1 we have \(R_1=V\). The sharper count follows since products with 1 have no projection above the cutoff. \(\square\)

**Theorem R2.** Let two closed connected Riemannian manifolds have equivalent data with a common known heat step \(\tau>0\). Assume that on each manifold the observed functions separate points and \(R_r=L^2\) for some common finite \(r\). Then correlations through \(2r+1\) insertions at arbitrary integer waits determine the manifold up to isometry, with the supplied equivalence induced by that isometry. For \(r=2\) the test needs at most five low-function insertions. It uses an unbounded list of waiting times. There is no requirement that the pointwise pair products be retained or even be spectral polynomials.

**Proof.** On algebraic half words of length at most \(r\), send each word to the word with its factors transported by the given identification. The Gram argument from Theorem B in the repeated-observation note makes this well defined and isometric. The reachability assumption on both sides gives a unitary \(U\) on the two full real \(L^2\) spaces. It sends 1 to 1 and intertwines \(K\), by shifting the outermost gap of any half word. For two such words \(a,b\) and \(f\in V\), the data of order \(2r+1\) give
\[
 \langle a,M_f b\rangle=\langle Ua,M_{Uf}Ub\rangle .
\]
Thus \(UM_fU^{-1}=M_{Uf}\) as bounded operators. The same holds for their polynomials. By point separation and the real Stone–Weierstrass theorem these polynomials are uniformly dense in all continuous functions on each side. Operator norm of a continuous multiplier equals the uniform norm by full support. Conjugation therefore identifies the continuous function algebras. Applying both sides to 1 shows the algebra map agrees with \(U\) there. Equivalently, the common law of the coordinate tuple has support equal to each compact image, so matching equal coordinate tuples gives the homeomorphism directly.

Functional calculus gives \(U\Delta_Y=\Delta_{Y'}U\), with domains, by the injective known exponential even though 0 is an accumulation point of the heat spectrum. The smooth functions are the intersection of all Laplacian power domains by elliptic regularity and Sobolev embedding. Consequently the homeomorphism and its inverse pull back smooth functions to smooth functions, hence are smooth by using cutoff local coordinates. Finally,
\[
 2\langle df,dg\rangle=f\Delta g+g\Delta f-\Delta(fg)
\]
recovers the pointwise cometric. This proves isometry. \(\square\)

**Important asymmetry.** Matching the Gram matrices identifies reached spaces only. A continuum with an extra fast compact factor can supply invisible orthogonal functions, so the density hypothesis must either be established on both sides or explicitly imposed on the class. An independent dimension or simplicity argument may remove it in particular cases. An intrinsically observable rank on a finite state space can of course be compared with the given number of states.

If all lengths are admitted and the probes separate points then the union of the half-word spaces is automatically dense by ordinary products. In this case the theorem gives isometry from the full word data. Indeed one can use only the joint law of the coordinate tuple at one and at two successive times: the first law identifies the compact image and measure, the two-point law determines all matrix elements of \(K\) on the dense coordinate polynomials. This last formulation uses infinitely many polynomial degrees even though only two sample times occur.

**Strictly positive waits.** One can use only gaps at least one in the fixed-order theorem. In a reducing span the closure of the range of \(K\) is the entire span by injectivity. Inductively the closed spaces reached with a final positive propagation and all inner gaps positive are the same \(R_j\), since the span of positive powers of \(K\) has the same closure as the span including power zero on each cyclic subspace. For the pairing through a middle factor take final positive gaps on both halves. To intertwine the originally supplied probes, use the unit and the invertibility of the action on \(V\). This argument requires no small positive times. It applies to the two continuum models here; for a singular finite transition an undetectable zero eigenspace can obstruct the conclusion.
