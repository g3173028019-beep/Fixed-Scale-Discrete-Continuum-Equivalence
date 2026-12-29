# Countably many sites and the information erased in one step

## 1. A criterion with no assumed correspondence

Fix a finite-dimensional real unital band \(V\) of bounded functions on a closed connected smooth manifold \(Y\) with normalized volume and heat step \(K=e^{-\tau\Delta}\), \(\tau>0\). Suppose \(V\) is invariant. A competing reversible probability chain has transition \(P\) and a unital isometric identification \(f\mapsto f'\) of the retained spaces intertwining their transition. All probes on both sides are bounded. No map between sites and points is given. Compare all stationary words in the two bands, with **strictly positive** integer waits between successive factors. Include every length. Define \(R\) as the closed span in \(L^2(Y)\) of all half words with a positive propagation at the free end. By convention 1 belongs to \(R\). If \(V\) separates points then \(R=L^2(Y)\). This also holds under square cyclicity of one probe as in [Theorem P](generic_probe.md).

Indeed \(R\) reduces the self-adjoint \(K\). If \(K u\in R\) then \(u\in R\) by orthogonal decomposition and injectivity of \(K\). Since \(K M_f R\subset R\), all \(M_f\) preserve \(R\). The coordinate algebra of a separating \(V\) is uniformly dense by Stone–Weierstrass. It suffices to assume totality of \(R\), which holds under either of the above hypotheses.

**Theorem H1.** Under this totality assumption all positive-gap words agree exactly if and only if there is a unital isometry \(U:L^2(Y)\to L^2(w)\), \(Uf=f'\) on \(V\), satisfying
\[
 PU=UK,\qquad M_{f'}U=U M_f+L_f,\qquad
        \operatorname{ran}L_f\subset\ker P \quad(f\in V).
\]
This isometry is uniquely forced by the words and the band identification. In particular \(U^* M_{f'}U=M_f\). The condition with \(\ker P\) replaced by \(\{0\}\) is necessary and sufficient for agreement when zero gaps are also allowed.

**Proof.** Pair two propagated half words. Reversibility turns their scalar product into a stationary word, with the two outer gaps added. This gives a well-defined isometry by sending each formal half word to its counterpart. It is unital, intertwines the transitions by adding a final step and matches \(V\) because the heat operator on this finite invariant space is invertible. Prepending an observed multiplier and a positive propagation gives \(P M_{f'}U=UKM_f\). Since \(P\) is self-adjoint, \(U L^2(Y)\) is reducing and \(P\) is injective on it. Thus \(\ker P\) is orthogonal to the embedded space. Conversely propagate from the right, so that every internal defect is annihilated by a positive wait, and the endpoints are identified. Density of the half words forces uniqueness. If zero waits are allowed, compare the squared norm of each linear combination \(M_{f'}Uu\) of multiplied half words to \(\|M_f u\|^2\), by joining the words without a middle propagation. Orthogonality gives \(\|L_f u\|=0\) on a dense space. The converse is immediate. \(\square\)

The [audit construction, Sections 3–5](audit.md) proves existence of a countably atomic reversible model with strictly positive entries matching **all** positive-gap words for each complete finite heat band and each prescribed positive step. It enlarges the Hilbert space by a nullspace of the transition. The observations are linear in the single factor allowed at each distinct instant. They do not include arbitrary nonlinear postprocessing at an instant. A finite set of discrete **values** can therefore suffice even when infinitely many sites are required. The construction has unrestricted jumps.

## 2. Quadratic relations and repeated instants

For \(f_1,\ldots,f_b\in V\), write \(M_i=M_{f_i}\), \(L_i=L_{f_i}\). For every real symmetric matrix \(C\),
\[
 U^* \left(\sum_{ij}C_{ij}M_{f_i'}M_{f_j'}\right)U-
                      \sum_{ij}C_{ij}M_i M_j
       =\sum_{ij}C_{ij}L_i^*L_j .                            \tag{H1}
\]
This follows by taking pairwise inner products in H1. Linear and constant terms in a quadratic polynomial cancel exactly.

**Theorem H2.** Suppose the observed tuple satisfies a pointwise relation
\[
              p^T C p + b^T p + c=0,\qquad C\succeq0
\]
on the continuum and the discrete tuple lies in the corresponding closed sublevel set. Every combination in the range of \(C\) then has zero defect. If any one such combination has a law with nonzero nonatomic component, no countable probability chain can supply all the positive-gap words. In particular a unit-sphere-valued tuple on the source cannot be represented by a tuple in the closed unit ball on the countable side if a recovered component has nonatomic law. This applies also when static fourth agreement forces the relation by the zero norm of its square. It requires no injectivity of \(P\).

**Proof.** The left side of (H1) including the affine terms is nonpositive by the target inequality and source equality. The right side is a sum of positive squares after factoring \(C\). It must vanish. For a combination \(f\) with zero defect, \(M_{f'}U=U M_f\) and \(U1=1\) identify the laws by polynomial approximation on the common bounded range. A countable probability distribution is purely atomic. \(\square\)

Every smooth nonconstant real function on a connected manifold has a non-atomic component of positive mass: in any regular patch it is a coordinate and the local volume has a density. Thus whenever the range of the quadratic part of such an identity contains a nonconstant smooth direction, the atomic model must violate the associated sublevel constraint somewhere. A lone real-valued function with interval range has no nontrivial scalar quadratic identity.

**A test with one repeated interior time.** In the cyclic case \(u_n=K^n f^2\), and \(f\) has eigenmultiplier \(\eta>0\). The excess in the six-factor word with gaps \((1,n,0,n,1)\) is \(\eta^2\|L_f u_n\|^2\). Vanishing on any unbounded set of positive integers \(n\) forces \(L_f=0\). In fact the translates on such a set are total: a vector orthogonal to them has a summable expansion in distinct positive multipliers and its largest nonzero term could not cancel along an unbounded subsequence. See [the scalar calculation](audit.md). In the opposite direction the countable construction there can additionally match all static orders up to any prescribed finite order for a single scalar probe. Purely static and repeated-interior measurements therefore impose genuinely different conditions.

## 3. A lower bound on the size of the lost information

For a compact operator \(L\) let \(s_j(L)\) be the singular values in decreasing order, starting at 1. Define the Lorentz ideal \(\mathcal C_d^-\), also denoted \(S_{d,1}\), by
\[
             \sum_{j\ge1} j^{1/d-1}s_j(L)<\infty.
\]
For \(d=1\) this is trace class. We work with complexified Hilbert spaces for the ideal argument.

**Theorem H3.** Suppose \(f_1,\ldots,f_d\in V\) have independent differentials at one point of a smooth source of dimension at least \(d\), and H1 holds with a countably atomic target. At least one \(L_{f_j}\) lies outside \(\mathcal C_d^-\). In particular it is impossible for the transition to have finite-dimensional kernel. For four locally independent functions this precludes all four defects being in any Schatten class \(S_p\) with \(p<4\). For a single nonconstant function the defect cannot be trace class.

**Proof by the quasicentral modulus.** Write \(A_i=M_{f_i}\), \(B_i=M_{f_i'}\). Let \(Q_n\) be increasing finite diagonal projections exhausting the atomic space, commuting with the \(B_i\). Then \(T_n=U^*Q_nU\) are increasing positive finite-rank contractions tending strongly to the identity. If all \(L_i\) belonged to \(\mathcal C_d^-\), the commutator identity
\[
 [A_i,T_n]=U^*Q_n L_i-L_i^*Q_n U
\]
would give convergence to zero in that ideal norm. Indeed \(U^*L_i=0\) and tails of a compact operator in this ideal converge in norm by finite-rank approximation and the ideal inequality. This would make the tuple's quasicentral modulus \(k_d^-\) zero. But a submersion chart gives a nonzero Lebesgue absolutely continuous component for the pushed measure of \((f_i)\) on \(\mathbb R^d\). The commuting self-adjoint tuple has positive multiplicity on a set of positive Lebesgue measure. [Voiculescu's formula, Section 6](https://arxiv.org/pdf/2503.23248#page=6) states that the \(d\)-th power of the modulus equals a positive dimensional constant times the integral of this multiplicity. The contradiction proves the claim. If some defect is noncompact it is already outside the ideal. For \(1\le p<d\) the inclusion \(S_p\subset \mathcal C_d^-\) follows by Hölder, including the evident trace-class case. \(\square\)

The external theorem concerns a commuting tuple on the source only. The proof does not assume that an arbitrary completion of the diagonal target blocks commutes.

## 4. Direct local trace proof for \(d\ge2\)

Here is an alternative derivation requiring only the elementary singular-value trace inequality. It also gives a lower bound on cumulative residual norms after removing finitely many site values. Work in a regular chart in which the \(f_i\) are the first \(d\) coordinates. A small rectangular box of their values, rescaled if needed, carries a reducing copy of the coordinate multiplications on \(L^2(B,dx)\). For example integrate the other coordinates out on a product chart, and divide functions of \(x\) supported there by the square root of the marginal density. These functions form the indicated copy, with the orthogonal complement reducing because multiplication is self-adjoint. Write \(J\) for this isometric inclusion. Put \(T=J^* T_n J\).

On \(B\subset\mathbb R^d\) construct operators with kernels
\[
                   D_i(x,y)=\frac{x_i-y_i}{|x-y|^2}.
\]
The singularity \(O(|x-y|^{-1})\) is integrable. The identity
\[
                   \sum_i [M_{x_i},D_i]=|1\rangle\langle1|
\]
holds since the summed kernel equals 1 off the diagonal. The estimate
\(s_j(D_i)\le C j^{1/d-1}\) follows by extending this to a convolution on a larger periodic box. Multiply the homogeneous kernel \(z_i/|z|^2\) by a smooth cutoff equal to 1 on \(B-B\), supported away from the edges of that larger box. A dyadic annulus of radius \(r\le1\) contributes at most \(C_N r^{d-1}(1+r|k|)^{-N}\) to its Fourier coefficient at \(k\), by rescaling and \(N\) integrations by parts on the smooth annulus. Sum annuli smaller and larger than \(1/|k|\) separately with \(N>d-1\). This gives \(C(1+|k|)^{1-d}\). Counting frequencies gives the singular-value estimate for convolution and therefore for its compression. This argument works also at \(d=2\).

Since \(T\) has finite rank, cyclicity of the trace gives
\[
 \langle T1,1\rangle
  =\sum_i\operatorname{Tr}([T,M_{x_i}]D_i)
  \le C\sum_i\sum_{j\le2n}j^{1/d-1}s_j([T,M_{x_i}])
\]
when \(Q_n\) selects \(n\) atoms. By the commutator formula, \(U^*L_i=0\), the ideal inequality and the triangle inequality for partial weighted singular-value sums, the right side is bounded by
\[
                 2C\sum_i\sum_{j\le2n}j^{1/d-1}
                      s_j((I-Q_n)L_i).
\]
Here the partial sums are norms because their decreasing weights make them nonnegative combinations of Ky Fan norms. Singular values of noncompact operators in the finite inequality can be read as approximation numbers. The left side tends to the positive volume of \(B\). If every \(L_i\) belongs to the Lorentz ideal the right side tends to zero, proving H3 again for \(d\ge2\).

**Quantitative site truncation.** Even without summability, for every sufficiently large \(n\) in any enumeration of the atoms,
\[
                    \max_i\|(I-Q_n)L_i\|_{\rm op}\ \ge\ c_B n^{-1/d}
\]
for some positive \(c_B\) depending on the chart and the functions. This follows by bounding the partial sums by a constant times \(n^{1/d}\) times the indicated operator norm. The bound concerns exhaustion by atomic sites. It does not automatically give a termwise lower bound on singular values in their best rank approximations.

**Dimension interpretation.** The integer \(d\) used here is the differential rank of visible functions on the source. If a countable diagonal realization has all defects in \(S_p\), then \(p\ge d\) whenever \(p\ge1\). This does not equate a Schatten exponent with a spatial lattice dimension. A countable graph supplied with a fixed nonzero edge length can have many growth exponents. The rank estimate is about the unavoidable discrepancy between two multiplication structures.
