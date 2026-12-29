# HSP. Symplectic flags with three-row highest weights

## 1. Dimension-sized reversible branching

Suppose a normal homogeneous quotient \(Y=G/J\) is the separated quotient of the band as in [H2A](hom_a2.md). Consider an acting factor \(Sp(n)\) in the compact convention, i.e. preserving the standard Hermitian and complex symplectic forms in dimension \(2n\). A dominant weight is \(\lambda=(\lambda_1\ge\cdots\ge\lambda_n\ge0)\) in the integer partition convention. Its length is the number of positive rows.

**Theorem HSP.** Suppose every occurring weight of this factor has length at most three. On the left the factor admits a full system of orthogonal lines with additive labels of linear growth and bounded changes under every fixed tensor coupling. On the right it can be restricted through successive block steps \(Sp(j)\downarrow Sp(j-1)\times Sp(1)\), with all the same properties, retaining arbitrary lower connected stabilizer conditions at any stop already admitting controlled right restrictions. In particular if the actual right fixed-vector multiplicities are \(O(1+|\lambda|)\) on the permitted top weights for a single such factor acting transitively, the common reversible minimum is precisely \(e+1\) for \(e=\dim Y\), including the compact-interval and support-growth assertions of H2A. The same conclusion holds for products with compatible left and right chains. It suffices to have the hypotheses on a connected finite homogeneous cover of \(Y\).

Here is a somewhat broader version of the one-step rule. Use the nonincreasing rearrangement
\[
 x_1\ge y_1\ge x_2\ge y_2\ge\cdots\ge x_n\ge y_n
\]
of \(\lambda_1,\ldots,\lambda_n,\mu_1,\ldots,\mu_{n-1},0\), where \(\mu\) is the lower \(Sp(n-1)\) weight. Set \(r_i=x_i-y_i\). On any additive family of permitted branching pairs for which at most three \(r_i\) are nonzero, the step to \(Sp(n-1)\times Sp(1)\) admits the asserted orthogonal resolution, regardless of the length of \(\lambda\). Use this alternative whenever it holds at every successive step of a compatible array system.

**Proof.** By the [Wallach–Yacobi branching rule, restated in Yacobi, Corollary 3.3](https://arxiv.org/pdf/0907.3247#page=8), the \(Sp(1)\)-module of \(Sp(n-1)\)-multiplicity at \((\lambda,\mu)\) is the tensor product of the \(n\) irreducible \(SU(2)\)-modules of highest weights \(r_i\). This is only a count of multiplicities. No choice of a unitary basis respecting an auxiliary tensor-product symmetry is needed. Occurrence requires double interlacing, in particular \(\mu_i\le\lambda_i\). If \(\lambda\) has at most three positive rows then the combined list has at most six positive entries, so at most three of the \(r_i\) are nonzero. The same holds inductively for the lower partition.

In a tensor product of at most three \(SU(2)\)-modules with highest weights bounded by \(T\), each irreducible has multiplicity at most \(2T+1\), by coupling the first two and then using the multiplicity-free two-factor rule again. Thus each relevant \(Sp(n-1)\times Sp(1)\) branching multiplicity is at most linear in the initial weight. The admissible set for length at most three is additive by the Cartan-product rule and the equality of trailing zeros. Apply [DGV](depth_grading.md) to this branching step: its divisor order gives orthogonal lines in the space of intertwiners, with additive label set, linear size and bounded change in the actual tensor coefficients. This avoids any assumption that an abstract module identification of the preceding paragraph automatically respects couplings across different highest weights.

On the left repeat with \(\mu\) and send the \(Sp(1)\)-modules to weight lines. On the right stop at the indicated stage or use DGV directly on the fixed-vector spaces when their dimensions grow at most linearly. The compatibility of orders with successive restriction, the rank bound from counting additive arrays and the real frame construction are precisely as in [H2A, Section 4](hom_a2.md). This proves HSP. \(\square\)


## 2. A wall at rank four and the limit of the argument

For \(Sp(4)\) one may replace the three-row hypothesis by support on any **one fixed wall** of the dominant chamber. For the wall \(\lambda_4=0\) this is the original statement. For \(\lambda_j=\lambda_{j+1}=a\), \(1\le j<4\), double interlacing gives \(\mu_{j-1}\ge a\) if that index exists, and \(\mu_j\le a\). Thus the \(j-1\) earlier upper entries and \(j-1\) earlier lower entries can all precede the pair \(a,a\) in the sorted list. Every remaining entry can follow it. This gives \(x_j=y_j=a\), so at most three \(r_i\) are positive. The single-wall condition defines an additive family. The next step starts at \(Sp(3)\) and is automatic on the left. The hypotheses on the right remain those of HSP.

For \(Sp(n)\), \(n\ge5\), a single wall in the upper weight need not suffice. For instance in rank five the double-interlacing pair
\[
     \lambda=(10,10,6,4,2),\qquad \mu=(9,8,3,1)
\]
has combined list \(10,10,9,8,6,4,3,2,1,0\), hence four positive differences. Scaling the pair by \(T\) makes the nontrivial \(Sp(1)\) tensor product have weights \(T,2T,T,T\). Couple the first and third and the second and fourth. For a prescribed final weight \(T\), each intermediate pair \(a,b\) with \(a\in[T,5T/4]\), \(b\in[5T/4,3T/2]\) of the required parities is allowed when \(T\) is even. There are \(\Omega(T^2)\) such choices, exceeding the linear hypothesis. This example concerns the branching step. It gives no lower obstruction to different sparse resolutions. HSP does not establish the sharp minimum for arbitrary symplectic quotients.
