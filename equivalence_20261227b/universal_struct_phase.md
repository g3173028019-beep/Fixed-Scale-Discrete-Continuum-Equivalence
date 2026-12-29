# One cyclic unitary, one-step moments and the exact Euclidean dimension

27 December 2026. This criterion uses an extension of the uncolored operator data by **one auxiliary unitary**. The extension is unknown. There is no stipulated map between the points of two spaces. Its spatial test uses only a single sequence of adjacent-time correlations. An equivalent test for *some finite dimension* uses polynomial growth of ordinary word spans on a total set of starting functionals with a fixed finite alphabet.

Use the real observations, complete cutoff \([\beta,1]\), eigenvalues \(1=b_0,b_1,\ldots,b_m\) and separated Euclidean comparison of [the conditional-rank chapter](universal_struct.md). Complexify for this test. Assume \(0<\beta<1\) and \(\beta\le b_i<1\) for \(i>0\). Inner products conjugate the first argument. The observable \(f_0\) is the unit. Only positive integer gaps and one common isometry of the observed band enter the given data.

## 1. Which extension is tested

Seek a complex Hilbert space \(\mathcal K\), a unit vector \(\Omega\), a self-adjoint contraction \(P\), bounded self-adjoint \(G_1,\ldots,G_m\) with \(G_0=I\), and a unitary \(Z\). Require the following.

1. \(P\Omega=\Omega\); the \(G_i\Omega\) are orthonormal eigenvectors with eigenvalues \(b_i\) and span the entire spectral subspace on \([\beta,1]\). All prescribed path numbers equal
   \[
       \left\langle\Omega,G_{i_0}P^{k_1}G_{i_1}\cdots
                                               P^{k_l}G_{i_l}\Omega\right\rangle .
   \]
   Impose \(P\ge0\) in addition only if positive semidefiniteness is required.
2. Each \(G_i\) commutes with \(Z\). The vector \(\Omega\) is cyclic for \(Z\) alone, meaning the Laurent powers \(Z^j\Omega,\ j\in\mathbb Z\), have dense linear span.
3. For all complex Laurent polynomials \(f,g\) require
   \[
            \big\langle |f(Z)|^2\Omega,\ P |g(Z)|^2\Omega\big\rangle
                                  \ \ge\ 0 .                     \tag{P1}
   \]
   Here \(|f(Z)|^2=f(Z)^*f(Z)\), and the inequality requires a real value.

These conditions alone allow nonatomic probability laws. They can be stated entirely using unknown scalar word moments, as in Section 5. The unitary is an auxiliary generator in the extension. Its moments are not extra given observations or a coordinate on the smooth source.

## 2. The one-step criterion

Define
\[
         c_j=\langle Z^j\Omega,P Z^j\Omega\rangle,\qquad
         T_d=(c_{j-i})_{0\le i,j\le d},\qquad
         D=\sup_{d\ge0}\operatorname{rank}T_d .                    \tag{P2}
\]
If \(D<\infty\), the kernel of \(T_D\) is one-dimensional and contains a unique coefficient vector of a monic polynomial of degree \(D\). Let \(F\) be its root set. All roots are distinct points of the unit circle. Write
\[
         r(F)=\operatorname{rank}_{\mathbb Z}\langle F\rangle
\]
for the free rank of the subgroup generated under multiplication, ignoring finite torsion.

**Theorem P.** A reversible bounded-jump comparison at any prescribed positive separation exists in \(\mathbb R^n,\ n\ge1\), exactly when an extension as above has \(D<\infty\) and \(r(F)\le n\). In particular the least dimension is
\[
                   \min_{D<\infty}\max(1,r(F)),                   \tag{P3}
\]
where the empty minimum is infinity. For a given extension the finite-rank condition is equivalent to
\[
           \dim\operatorname{span}\{Z^{-j}P Z^j:j\in\mathbb Z\}
                                        <\infty .                \tag{P4}
\]
The dimension in (P4) is exactly \(D\). The eigenvalues of conjugation \(B\mapsto Z^{-1}BZ\) on that span are precisely \(F\).

**Probability law of a cyclic extension.** By the cyclic spectral theorem use \(\mathcal K=L^2(\mathbb T,\mu)\) for a probability \(\mu\) on the unit circle, with \(\Omega=1\) and \(Z\) multiplication by the coordinate \(x\). The commuting \(G_i\) are multiplication by bounded real functions. Indeed they also commute with the spectral projections of \(Z\), so their values on \(1\) determine their actions on indicators, and the operator norms bound their essential suprema.

The squares of absolute values of Laurent polynomials approximate nonnegative continuous functions uniformly by approximating their square roots. By density and (P1), \(P\) preserves the nonnegative cone in \(L^2\). It fixes \(1\) and hence is contractive in the supremum norm on bounded real functions. It has a stochastic kernel \(P_x(dy)\). One direct construction evaluates \(P\) on a countable rational dense algebra of real trigonometric polynomials on one common full-measure set. The pointwise functionals are unital and bounded by the supremum norm there. They extend by continuity to positive functionals on \(C(\mathbb T)\), giving the kernel by Riesz representation. It represents the operator on \(L^2\) by stationarity and density. The joint law \(\nu(dx,dy)=\mu(dx)P_x(dy)\) is symmetric by self-adjointness.

**The adjacent moments.** Push \(\nu\) forward by \((x,y)\mapsto y/x\) to a probability \(\sigma\). Then \(c_j=\int t^j d\sigma(t)\), and \(T_d\) is the Gram matrix of \(1,t,\ldots,t^d\). If \(\sigma\) has infinite support no nonzero polynomial can vanish on that support. If the support has size \(D\), ordinary interpolation proves invertibility of \(T_{D-1}\) and the kernel claim for \(T_D\), with monic polynomial \(\prod_{\zeta\in F}(t-\zeta)\). Thus finite rank is exactly finite support of the ratio law. It is the rank of the generated **group** in (P3) that measures dimension; the number of ratios alone can be much larger.

For (P4), a finite linear combination with Laurent polynomial \(p(t)=\sum_j p_j t^j\) satisfies
\[
   \left\langle f,\left(\sum_j p_j Z^{-j}PZ^j\right)g\right\rangle
                 =\int \overline{f(x)}g(y)p(y/x)\,d\nu(x,y).
\]
This operator vanishes if and only if \(p\) vanishes \(\sigma\)-almost everywhere, since products of continuous functions separate measures on the product circle. Thus the conjugation span is linearly the Laurent polynomial quotient by the vanishing ideal of \(\operatorname{supp}\sigma\), and conjugation corresponds to multiplication by \(t\). This proves all of (P4).

**Why finite rank forces actual sites.** For almost every \(x\), the row \(P_x\) is supported on \(xF\). By stationarity, rows reached from almost every \(x\) satisfy the same property at every finite depth. Thus the cumulative support through \(k\) steps has size at most \(C_F(1+k)^{r(F)}\), since the finitely generated group \(\langle F\rangle\) splits into a free abelian group and a finite group. The upper bound on the spectrum off constants is \(r=\max(\{\beta\}\cup\{b_i:i>0\})<1\). By [Lemma R1](universal_struct.md) the law is purely atomic. For clarity a short version of that argument suffices here. Put \(Q=(I+P)/2\). For any finite measurable partition \(\mathcal B\), Cauchy–Schwarz for each probability row of \(Q^k\) and the spectral bound give
\[
     \frac{1}{C_F(1+k)^{r(F)}}
          \ \le\ \sum_{A\in\mathcal B}\|Q^k\mathbf1_A\|^2
          \ \le\ \sum_A\mu(A)^2+\left(\frac{1+r}{2}\right)^{2k}.
\]
Refining the partition to separate points makes the sum of squares converge to the sum of squared atom masses. For some finite \(k\) the left side exceeds the exponential term. Thus an atom exists. Its finite set of positive destinations consists entirely of atoms by stationarity. The set of all atoms is invariant, so it has full measure by simplicity of the stationary eigenvalue. The support graph is connected for the same reason.

Choose one atom \(x_0\). Every atom \(x\) has \(x/x_0\in\langle F\rangle\) by connectedness. This assignment is injective. Under a splitting \(\mathbb Z^{r(F)}\times H\) with finite \(H\), each edge changes its free coordinate by a member of a finite set. Encode the finite coordinate by distinct residues after a fixed scaling of the free coordinates, or use a line when the entire group is finite. Padding and multiplying by the prescribed separation give the desired placement. The full operator has been kept throughout, including all hidden spectral directions.

**Converse.** Start from a separated comparison and round to an injective integer placement \(\iota\) with bounded edge displacement as in [Section 1 of the rank criterion](universal_struct.md). Choose a homomorphism \(\chi:\mathbb Z^n\to\mathbb T\) with trivial kernel. One explicit choice appears below. Use the unitary \(Z\) of multiplication by \(\chi(\iota(x))\). These values are distinct, so the Laurent powers of \(Z\) applied to \(1\) span densely by trigonometric polynomial density in the pushed-forward probability space. The other extension conditions hold with the original observables and transition. The ratios lie in the image of finitely many integer displacements, generating a subgroup of free rank at most \(n\). This proves the theorem. \(\square\)

## 3. A fixed-dimensional scalar equation with rational coefficients

For a given \(n\) one can avoid any multiplicative-independence decision on roots of a fitted polynomial. Define integers \(a_1=2\), \(a_j=2\prod_{i<j}(1+a_i^2)\) for \(j\ge2\), and use
\[
               \xi_i=\frac{a_i+i_{\mathbb C}}{a_i-i_{\mathbb C}},
          \qquad \chi(m)=\prod_{i=1}^n\xi_i^{m_i},
                       \qquad i_{\mathbb C}^2=-1 .
\]
These rational complex phases are multiplicatively independent. The odd norms \(1+a_i^2\) are pairwise coprime. The conjugate factors \(a_i\pm i_{\mathbb C}\) in the Gaussian integers are coprime since any common divisor divides \(2i_{\mathbb C}\) and their norm is odd. Thus each numerator has a Gaussian prime divisor occurring in no denominator and no other numerator. Unique factorization, from the Euclidean norm on Gaussian integers, proves the assertion.

For \(J\ge1\) put
\[
    p_{n,J}(z)=\prod_{\|m\|_\infty\le J}(z-\chi(m))
                         =\sum_j a'_j z^j .
\]
The coefficients are rational because the phases are in \(\mathbb Q(i_{\mathbb C})\) and the set is closed under conjugation. The only spatial equation needed for dimension \(n\) is
\[
                          \sum_{i,j} a'_i a'_j c_{j-i}=0          \tag{P5}
\]
for some integer \(J\). This is exactly the integrated square \(\int |p_{n,J}|^2\,d\sigma=0\). It suffices by Theorem P, and necessity uses this particular \(\chi\) in its converse. The roots of this test encode finitely many possible displacements. They do not specify any actual site, mass, point map, or probability. The coordinate-free version (P3) makes no such choice of phases.

## 4. Ordinary word spans on a total set

For an extension from Section 1, take the cyclic spectral representation above. For an integer \(D_0\ge1\), the finite letter list is
\[
                         B_j=P Z^j,\qquad 0\le j\le D_0 .
\]
For every \(k\ge1\) form the local rectangular array
\[
       \mathcal L_{k,x}(W,t)=(W Z^{-t}\Omega)(x),
       \quad W\text{ a word of length }\le k\text{ in the }B_j,
                          \qquad t=0,1,\ldots .                  \tag{P6}
\]
Include the empty word. The functions in (P6) are determined in \(L^2(\mu)\) by their inner products with the Laurent powers of \(Z\) on \(\Omega\), so the ranks are intrinsic almost everywhere. They are ranks of linear word spans on the evaluation functionals restricted to the Laurent tests. Use a common set of full measure for the countably many entries. Evaluations can initially be unbounded on \(L^2\), but they separate the dense algebraic span of the word functions and are bounded by one on the individual functions in (P6), by the Markov property. After the proof of atomicity they are genuine \(L^2\) rows.

**Theorem L.** The data admit a comparison in some finite Euclidean dimension if and only if there is an extension of Section 1 and a \(D_0\) for which
\[
      \operatorname{rank}\mathcal L_{1,x}\le D_0,\qquad
      \operatorname{rank}\mathcal L_{k,x}\le C(1+k)^s
               \quad(k\ge1)\qquad\text{for almost every }x         \tag{P7}
\]
with common finite \(C,s\). The first bound uses \(D_0+1\) single letters. Once that bound holds, the rank at each \(k\) equals the size of the support ball through \(k\) at almost every start.

**Proof.** In \(\mathcal L_{1,x}\) the rows \(B_j\) and columns \(0,\ldots,D_0\) give the moment matrix with entries \(\int y^{j-t}\,dP_x(y)\). Rank at most \(D_0\) forces its support to have at most \(D_0\) elements by the same Vandermonde argument as in Section 2. By stationarity this holds at every finite successor of almost every starting point. A finite path of length \(l\le k\) of positive probability can now be isolated one step at a time. At each of its vertices choose a polynomial in \(y\) of degree at most \(D_0-1\) that takes value one at the desired next point and zero at all the other destinations from that vertex. Apply the product of the resulting \(P\,p(Z)\) operators from that start. As a row functional it equals evaluation at the endpoint times the positive path probability. The coefficient choices can depend on the path because this is a rank calculation at a fixed starting point.

Consequently the row span in (P6) contains all the endpoint evaluations up to radius \(k\). These are independent on the nonpositive powers by finite interpolation on distinct circle points. Conversely every row is a linear combination of those evaluations. This proves the equality of counts. The gap now gives atomicity as in Section 2. The connected support graph has uniform polynomial growth, giving a finite-dimensional placement by [Bernshteyn and Yu, Corollary 1.9](https://arxiv.org/pdf/2302.04727#page=7). Conversely on an actual placed graph choose any distinct phases for the sites and let \(D_0\) bound the cardinalities of the radius-one balls, including their centers. The same argument gives equality of the ranks and ball sizes. Packing proves (P7). \(\square\)

This answer to the local growth question uses the extra cyclic symbol. Growth on an arbitrary dense set of vectors in the original reached Hilbert space, without the separating and positive extension hypotheses, has not been proved sufficient here. The symbols \(B_j\) are linear tests in the extension. They are not additional assumed experimental letters.

## 5. Scalar word formulation

To express the extension without an operator representation, take a normalized Hermitian functional \(\varphi\) on the free complex star algebra generated by \(P=P^*\), \(G_i=G_i^*\) and a unitary \(Z\) commuting with the \(G_i\). Use the algebraic unitary and commutation relations as quotient relations. Require \(\varphi(d^*d)\ge0\), left-multiplication norm bounds by 1 for \(P\) and by a common integer \(M\) for all \(G_i\), the band and tensor equations of Section 1, the spectral inequalities [W2–W3](universal_struct_words.md) with absolute squares, and (P1). The single additional cyclicity condition is
\[
                   \inf_f \varphi((W-f(Z))^*(W-f(Z)))=0
                                     \quad\text{for every word }W, \tag{P8}
\]
where \(f\) ranges over Laurent polynomials with rational real and imaginary coefficients. Necessity follows by testing the vector state of \(\Omega\). Conversely the cyclic word construction gives bounded operators with the required relations. Condition (P8) makes the Laurent powers total, as requested. Equation (P5) uses only \(c_j=\varphi(Z^{-j}P Z^j)\), a finite list for each \(n,J\).

For fixed \(n,J,M\), a common schedule of indices for the closed endpoint test and of Laurent approximants for (P8) gives polynomial constraints on bounded scalar moments. Their real and imaginary parts admit the finite linear tests of [Theorem F](universal_struct.md). The schedules are existential sequences, and this is an infinite criterion. The [graded word version](universal_struct_words.md) avoids the cyclicity schedule entirely, at the cost of finitely many extra transition symbols.

## 6. Deriving cyclicity from the operator orbit

There is an alternative to (P8). It uses only one auxiliary unitary \(Z\) and derives its cyclicity. The key rigidity is that isolation of the stationary eigenvalue puts every compact operator in the generated algebra.

Keep item 1 of Section 1 and commutation of \(Z\) with each \(G_i\). Assume only that the *whole* word representation is cyclic on \(\Omega\), automatic in the scalar word construction. In place of cyclicity for \(Z\) and (P1), require (P4) and the following two operator tests. Write \(\alpha(B)=Z^{-1}BZ\). On the finite-dimensional span (P4), \(\alpha\) is an invertible isometry for the operator norm. It is diagonalizable with unimodular eigenvalues since its positive and negative powers are uniformly bounded, ruling out nontrivial Jordan blocks. Let \(F\) denote its spectrum there. It gives a unique decomposition
\[
             P=\sum_{\zeta\in F} P_\zeta,\qquad
             \alpha(P_\zeta)=\zeta P_\zeta,\qquad
             P_\zeta^*=P_{\bar\zeta}.
\]
Every summand is given by polynomial interpolation in \(\alpha\) applied to \(P\). Give the \(P_\zeta\) degree \(\zeta\) and give \(Z,Z^*,G_i\) degree one. Degrees multiply. A word of degree one is called neutral.

* Require the neutral words to commute with each other.
* Require every neutral word using only the \(P_\zeta\) to be a positive semidefinite operator.

**Theorem O.** With these replacements, Theorem P still holds with the same dimension formula (P3). Every qualifying representation necessarily has a simple pure point \(Z\), \(\Omega\) cyclic for \(Z\), and (P1). For a given \(n\) one may replace (P4) and \(r(F)\le n\) by the single operator identity
\[
                              p_{n,J}(\alpha)P=0                 \tag{P9}
\]
for some \(J\), using the polynomial of Section 3. In that version use its entire root list when interpolating the \(P_\zeta\). Unused summands are zero. With a prescribed upper complementary gap, no existential schedules at all are needed for this version.

**Proof.** Necessity uses the distinct phases of Section 2. The operator \(P_\zeta\) consists of precisely the entries from \(x\) to \(y=\zeta x\). Thus neutral words are diagonal, and pure neutral transition words have nonnegative real diagonal entries.

For sufficiency let \(\mathcal B\) be the unital norm-closed star algebra generated by \(P,Z,G_i\). The spectral bound (W7) in [the graded word proof](universal_struct_words.md) gives
\[
                      ((I+P)/2)^k\ \longrightarrow\
                         \Pi=|\Omega\rangle\langle\Omega|
                           \quad\text{in operator norm}.          \tag{P10}
\]
This use of powers concerns spectral calculus in a fixed representation. The observation time and spacing stay fixed. By cyclicity, the operators \(B\Pi C^*\), \(B,C\in\mathcal B\), approximate all rank-one operators. Thus \(\mathcal B\) contains every compact operator and has no nontrivial reducing subspace.

By (P4) the orbit \(\{\alpha^j(P):j\in\mathbb Z\}\) is relatively norm compact, since it is bounded in a finite-dimensional space. The same holds for each polynomial in \(P\), and uniform norm approximation gives it for \(\Pi\). Consequently \(\{Z^j\Omega:j\in\mathbb Z\}\) is relatively compact in Hilbert norm. Indeed convergence of unit-vector projections in norm implies convergence of the unit vectors after adjustment by phases, and the circle is compact.

The spectral distribution \(\mu\) of \(Z\) at \(\Omega\) must have an atom. Otherwise, for every fixed integer \(m\),
\[
     \frac1N\sum_{j=1}^N|\langle Z^m\Omega,Z^j\Omega\rangle|^2
       =\int_{\mathbb T^2}\frac1N\sum_{j=1}^N
                          (y/x)^{j-m}\,d\mu(x)d\mu(y)
                              \longrightarrow 0.
\]
This is bounded convergence off the diagonal of zero product mass. A finite \(1/2\)-net of orbit vectors contradicts it, since each \(Z^j\Omega\) has inner product of modulus at least \(1/2\) with some net vector. Fix an atom \(x_0\). For an eigenvalue \(x\) let \(\mathcal K_x\) be its eigenspace, with projection \(E_x\). The relation \(\alpha(P_\zeta)=\zeta P_\zeta\) sends \(\mathcal K_x\) into \(\mathcal K_{x/\zeta}\) under \(P_\zeta\). The direct sum of eigenspaces over the countable set \(x_0\langle F\rangle\) is nonzero and reducing for \(\mathcal B\). Hence it is the whole space.

Compress now to any nonzero \(\mathcal K_x\). A word of nonneutral degree has zero compression. The restrictions of neutral words commute by assumption and preserve the eigenspace. Consequently all \(E_x B|_{\mathcal K_x}\), \(B\in\mathcal B\), commute by norm approximation by finite sums of homogeneous words. But \(\mathcal B\) contains every rank-one operator supported on \(\mathcal K_x\). Those can all commute only for \(\dim\mathcal K_x=1\). This proves simplicity without assuming the atom is visible to \(\Omega\) at every point.

Choose normalized basis vectors of the eigenspaces. In counting coordinates a row \(x\) of \(P_\zeta\) has at most the single entry to \(y=\zeta x\). The support graph of the Hermitian matrix \(P\) is connected, since any component gives a reducing subspace for the generators. Along a closed path of nonzero entries, the ordered product of the corresponding entries is exactly one diagonal entry of a neutral pure transition word. It is therefore strictly positive. Adjust phases of basis vectors along paths from \(x_0\) so that each nonzero matrix entry is positive real. This is consistent because each cycle has product of phases one and reversed edges have conjugate phases. Diagonal entries are nonnegative by the same test.

After this choice, \(\langle|\Omega|,P|\Omega|\rangle\ge1\). Contractivity and simplicity imply that \(\Omega\) is a constant phase times a nonnegative eigenvector. It is nonzero at every vertex by connectedness and the eigenvector equation. Thus \(\Omega\) is cyclic for \(Z\) by the distinct phases and density of Laurent polynomials, and the matrix satisfies (P1). Theorem P applies.

Finally (P9) with simple nonzero roots gives a finite-dimensional orbit because both forward and backward powers reduce by the polynomial. Its eigenvalues belong to the prescribed finite palette. The converse was the explicit placement of Section 3. All commutation and positivity conditions can be tested on finitely supported word polynomials in the scalar formulation. For example a required operator equality \(B=0\) is \(\varphi(d^*B^*Bd)=0\) for every such \(d\); positivity is tested by \(\varphi(d^*Bd)\ge0\) for every \(d\). This proves the last assertion as well. \(\square\)

**Several steps.** This proof also works for a family of prescribed steps on the same space with all mixed words, provided there is one \(Z\) and one finite common list \(F\) of conjugation eigenvalues for all \(P_t\). Require the two neutral-word tests jointly for every \(P_{t,\zeta}\). The rank-one projection argument (P10) needs only one step with simple stationary eigenvalue and an upper gap. The compact-operator argument uses the full cyclic algebra. The same orbit of \(x_0\) reduces every generator, and mixed neutral transition words make the phase choice consistent across the entire union of supports, including parallel edges. The converse uses the same coordinate phases for a common bounded-jump placement. For an infinite list the common finite spectrum condition does not require that all matrices for all times together have finite-dimensional linear span.

The [finite diagnostic](universal_struct_checks.py) uses an irregular five-vertex weighted graph and the rational complex phases of Section 3. It checks the exact Toeplitz rank five, both annihilating polynomials, the decomposition into conjugation eigenmatrices and all 80 neutral transition words through length four. A modular calculation certifies the local ranks against the support-ball counts for all 20 center-depth pairs through depth four. The example checks the identities for a fixed labeling. Its finite underlying support also admits other labelings, including a placement on a line.
