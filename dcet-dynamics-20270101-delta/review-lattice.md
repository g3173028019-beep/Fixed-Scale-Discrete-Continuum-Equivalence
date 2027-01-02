# Quantitative collisions and the full-twist flatness test

The proofs of [LR, LT1–LT3](lattice.md) hold with their stated hypotheses. There is a sharp strengthening of the arithmetic bound. A rational finite-order symmetry contributes a constant determined by all its distinct cyclotomic factors of order greater than two. In particular the universal constant in the logarithmic exponent is \(2\log 2\), attained already by a flat two-torus. The proof works directly on the attained cone and allows the drift of [QL1](quantized.md). A nilpotent rational infinitesimal symmetry instead forces polynomial growth. The results do not imply flatness from a large collision count.

## 1. Audit of the geometric and arithmetic steps

Use \(Q(n)=(n-h/4)^{\mathsf T}S(n-h/4)-(h/4)^{\mathsf T}S(h/4)\), with \(h\in\mathbb Z^d\). Write \(\mathcal C\) for the open positive span of the independent labels \(m_i\) of QL §4.1, \(\mathcal L=\sum_i\mathbb Z m_i\) and \(b=[\mathbb Z^d:\mathcal L]\). Every point of \(\mathcal C\cap\mathcal L\) occurs with the independence property of QL. A rational point of the cone need not be an attained label until denominators in this basis are cleared. The congruence \(C\equiv I\bmod 4b\) for an integral matrix ensures \(h/4+C(m-h/4)\in m+b\mathbb Z^d\) whenever \(m\in\mathcal L\).

* The Cayley formula in LR is valid for degenerate forms as an identity of matrices wherever the denominator is invertible. At nonzero drift the rescaling about the origin in LR should be replaced by the congruence argument of LT3, as in §§2–4 here. The compact family of commuting rational matrices in LT3 is bounded in a positive definite norm obtained by averaging over the finite cyclic action. For subset products, cancellation of the common later factors takes place in the field **before** reduction at the last differing prime. The inverse and the forward denominators have the same determinant by inversion symmetry. If the absolute product has the wrong sign modulo \(4b\), squaring does indeed give the required congruence.
* For a repeated sign character the squares are nonzero quadratic polynomials in a given full-rank cotangent fiber. A nonsquare of degree two has a squarefree part of degree two, including the case of two distinct linear factors. The other square must then be a constant multiple by unique factorization, contradicting rank after choosing continuous local signs. A rank-one root can be taken analytically in a smaller chart by using a nonzero diagonal entry of the quadratic tensor. Polarization of the Poisson identities gives commuting Killing fields. The descent convention in LR matters: when using the finite quotient, take the splitting field over the invariant meromorphic field. Otherwise an individual sign square has not been proved quotient-invariant. The resulting finite sign and orientation cover permits the simultaneous periodic Killing flows because rational angular directions close on the finite torus cover with one common multiple on a regular patch. The time map of an isometry equal to identity on that patch is global identity.
* In LT1 principal isotropy is trivial by commutativity and effectiveness. An isolated codimension-one exceptional orbit would have a nontrivial isotropy element with identity tangent action and negative normal sign, impossible for the connected torus on an oriented manifold. At higher codimension the slice sphere is a homogeneous free torus, hence a circle. The circle isotropy acts with primitive unit speed. In the circle-base case a nonconstant potential admits the stated asymptotic trajectory. The starting position can be chosen in the open accessible region and the full-rank separating locus simultaneously. Recurrence of finitely many trigonometric tests and their first derivatives there is enough: the quotient position and its velocity are fixed up to the same isometry by the full-rank tuple. The normal speed then cannot tend to zero.
* For the interval case the orbit volume \(w\) has simple zeros, with a positive analytic quotient by endpoint distance even in the distance. The small cone of momenta can be chosen avoiding both endpoint hyperplanes, even when these coincide. On the resulting open family the actual radial oval times the spatial torus is connected. The dense phase flow and equal dimensions give the asserted finite cover of this torus. The primitive actions are integrals of the tautological one-form on cycles. Their change matrix is constant locally with no additive translation, and the limit \(P\to0\) fixes the \(J^2\) coefficient. The QL leading calculation can be performed on this chart since its argument is local on the full-rank projection locus. Invariance of the rational quotient by the **whole** kernel of the radial character yields an integral multiple of it. Dropping the disconnected part could introduce an inadmissible fractional index.
* If \(u\) denotes the original radial function and \(b_0=\sqrt{w/w_*}\), the conjugated function is \(b_0 u\). Direct differentiation gives the extra potential \(b_0''/b_0+(w_*'/w_*)b_0'/b_0\). It is bounded by endpoint evenness. The comparison uses all radial levels before quotienting. Infinitely many quotient-invariant levels suffice since the distance of \(n(n+1)\) from integer squares tends to infinity. This argument requires the vanishing drift; the singular case cannot be inferred from it without a further step.
* For a nonreal reciprocal pair of multiplicity \(k\) the invariant symmetric form has at most \(k^2\) independent coefficients on the paired isotypic spaces. In the convexity bound of LT2 the endpoint \(k=\lfloor d/2\rfloor\) costs \(k^2\) when \(d=2k\) and \(k^2+1\) when \(d=2k+1\). Both satisfy the stated \(1+\binom{d-1}{2}\) upper bound. The rational rank of the attained energies equals that of the entries even with the drift: \(Q(m_i+m_j)-Q(m_i)-Q(m_j)=2m_i^{\mathsf T}S m_j\), with \(i=j\) permitted.

## 2. A sharp cyclotomic exponent

Let \(M(R)\) be the largest reached multiplicity in \(0<\lambda\le R^2\). If \(A\) is any rational matrix of finite order preserving \(S\), write
\[
  \mathcal K(A)=\{k>2:\text{some eigenvalue of }A
                                   \text{ has exact order }k\},
       \qquad D(A)=\sum_{k\in\mathcal K(A)}\varphi(k).
\]
Each cyclotomic factor is counted **once**, independently of the number of copies. All logarithms are natural.

**Theorem LC.** In the setting of QL,
\[
         \liminf_{R\to\infty}
              \frac{\log M(R)\,\log\log R}{\log R}
                          \ \ge\ D(A)\log 2 .                    \tag{LC1}
\]
In fact at each large radius the multiplicity occurs at a single reached energy between fixed positive multiples of \(R^2\) and not exceeding \(R^2\). No rationality of \(S\), prior lattice action of \(A\), nonsingularity of \(S\) or unshifted spectrum is needed. In particular every order greater than two gives at least \(2\log2\).

### 2.1. A packet of algebraic integers

We give the counting argument for a finite field extension \(K/\mathbb Q\) with a nonidentity involution \(\iota\), dimension \(d_0=[K:\mathbb Q]\), and an invariant full order \(\mathcal O\) in it. In the cyclotomic application use \(K=\mathbb Q(\zeta_k)\), \(\mathcal O=\mathbb Z[\zeta_k]\), \(\iota(\zeta_k)=\zeta_k^{-1}\). Fix a positive congruence modulus \(m\), a small relative tolerance \(\epsilon>0\) and a large parameter \(T\). The size norm below is the maximum over all complex embeddings; it is equivalent to a fixed coordinate norm on \(K\otimes_\mathbb Q\mathbb R\).

There is a set of at least
\[
          \exp\big((d_0\log2-o(1))\log T/\log\log T\big)           \tag{LC2}
\]
distinct \(a\in\mathcal O\) with
\[
  a\equiv1\bmod m\mathcal O,\qquad
  \|a-T\|<\epsilon T,\qquad
                         a\,\iota(a)\ \text{the same for all }a.
\]
The center \(T\) in this estimate means \(T\) times the unit in the real algebra. It need not be integral.

In the cyclotomic case use the increasing primes \(p_i\equiv1\bmod k\), removing those dividing \(m k\). Each admits two distinct homomorphisms \(\mathcal O\to\mathbb F_{p_i}\) interchanged by \(\iota\), by sending \(\zeta_k\) to an element of order \(k\) or its inverse. The [prime number theorem in a fixed progression](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2) gives \(p_i=O(i\log(i+1))\). For a general field the same assertion follows by taking rational primes splitting completely in a fixed normal closure, excluding the finitely many primes dividing the order index, the discriminant or \(m\). See [Milne, Algebraic Number Theory, Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=149). Indeed the split residue algebra is a product of copies of the prime field and the two reductions can be chosen distinct by avoiding the norm of a fixed nonzero \(x-\iota(x)\).

Put \(P=\prod_{i=1}^N p_i\) with \(N\) maximal subject to \(P\le(cT)^{d_0}\), for small fixed \(c>0\). Then
\[
          N\sim d_0\log T/\log\log T,\qquad
                   T^{d_0}/P=O_c(p_{N+1}) .
\]
Here \(\log P\sim N\log N\) follows from the displayed prime growth and \(p_i\ge i+1\). For each of the \(2^N\) choices of one of the two reductions at every prime, their simultaneous kernel \(I\) has index \(P\), by the Chinese remainder theorem using ordinary integers.

In a fixed integral basis, pigeonholing a box of more than \(P\) points produces \(0\ne z\in I\) with \(\|z\|\le C P^{1/d_0}\). Multiplying \(z\) by each basis element gives \(d_0\) independent vectors in \(I\) with the same upper bound up to constants; independence follows because \(K\) is a field. An ordinary multiple of \(P\) congruent to one modulo \(m\) is in \(I\). Starting there and rounding in the basis of the preceding vectors multiplied by \(m\) produces \(a\in I\), still congruent to one, with
\[
                          \|a-T\|\le C_m P^{1/d_0}.
\]
Choose \(c\) sufficiently small for the required tolerance. This supplies a point near the **same** positive scalar for every choice of reductions, without a prime-generator or unit-distribution hypothesis.

If an element vanishes at one of these reductions, its nonzero absolute field norm is divisible by that rational prime. Two distinct reductions at the same prime give divisibility by its square, since the two kernels map jointly onto two residue fields and a principal ideal in their intersection has index divisible by \(p_i^2\). For \(a\) just selected its norm is at most \(C T^{d_0}\). Thus a repeat of the same \(a\) in several choices must pay an extra product of primes dividing a number of size at most \(C T^{d_0}/P=O(p_{N+1})\). At worst \(O(\log p_{N+1})\) primes are ambiguous, a factor \(\exp(o(N))\) in the count.

All products \(a\iota(a)\) vanish at **both** reductions at every prime. A nonzero difference of two of these products therefore has absolute norm at least \(P^2\), hence size at least \(P^{2/d_0}\). The products lie in a fixed real \(d_0\)-dimensional box of size \(O(T^2)\). A packing estimate bounds their number by
\[
                      C(1+T^2/P^{2/d_0})^{d_0}=\exp(o(N)).
\]
Pigeonholing gives (LC2). This argument has used only the elementary integral norm as determinant of multiplication and the stated supply of split primes.

### 2.2. Returning to the attained cone

The rational cyclic algebra generated by \(A\) is the product of its distinct cyclotomic fields, including possible rational factors at \(1,-1\), by squarefreeness of its minimal polynomial. Its involution \(*\) sends \(A\) to \(A^{-1}\), and
\[
                        C^{\mathsf T}S=S C^*
\]
for every member \(C\) of the algebra, by invariance. Thus \(C^{\mathsf T}S C\) depends only on the algebra element \(C^* C\). This identity does not require an inverse of \(S\). Choose a fixed modulus \(m\) so that a tuple congruent to the unit modulo \(m\) in the product of the indicated orders has integral representing matrix congruent to \(I\bmod 4b\). Such an \(m\) exists by clearing the finitely many rational matrices of an integral basis of the product.

Choose \(m_0\in\mathcal L\) with \(x=m_0-h/4\) in the open cone, \(x^{\mathsf T}Sx>0\), having nonzero projection on every field summand. This is possible by dilation in an open subcone since \(S\) is nonnegative there and not identically zero. Nonzero projection makes the action on \(x\) faithful on each field summand, irrespective of multiplicities. Use (LC2) independently in every nonreal field and a single integer close to \(T\) congruent to one modulo \(m\) for each remaining rational factor. For small enough fixed tolerance all \(Cx/T\) are uniformly inside the cone and have positive quadratic value bounded above and below.

The points
\[
                            n=h/4+Cx
\]
are distinct and belong to \(\mathcal L\cap\mathcal C\) for large \(T\). Their common energy is
\[
                     x^{\mathsf T}S(C^* C)x-(h/4)^{\mathsf T}S(h/4).
\]
Take \(T\) a sufficiently small fixed multiple of \(R\). QL gives independent reached eigenvectors at this energy and the product of (LC2)'s gives (LC1). The matrices used here need not be isometries. Their common quadratic pullback, rather than a common denominator of many isometries, supplies the improved constant.

## 3. Matching upper bounds and examples

Let \(G\) be a finite **abelian** rational symmetry group for \(S\). A rational character type is a Galois orbit of complex characters, of order \(k\) if their cyclic image has size \(k\). Put
\[
               D(G)=\sum_{\text{distinct types of order }k>2}
                                      \varphi(k).
\]
Repeated copies of any one type count only once. The image of the rational group algebra is the product of one cyclotomic field per type, with involution conjugating each. Indeed simultaneously diagonalize the commuting finite-order matrices over a cyclotomic splitting field. The Fourier projectors for distinct characters separate their eigenspaces by character orthogonality. Summing over a Galois orbit gives rational projectors. On each orbit the values at a representative fill the field generated by its character values, and all other evaluations are Galois conjugates. Inversion of group elements is complex conjugation in each field. Thus the packet proof applies verbatim and gives (LC1) with \(D(G)\). For a nonabelian \(\Gamma\) one may maximize over its abelian subgroups.

**Theorem LU.** Assume \(S\) positive definite. Suppose the coefficients of \(S\) in a rational basis of the space of \(G\)-invariant symmetric matrices are rationally independent. Then
\[
                \lim_{R\to\infty}
                   \frac{\log M(R)\,\log\log R}{\log R}
                         = D(G)\log2 .                            \tag{LU1}
\]
If \(D(G)=0\) the multiplicities are uniformly bounded by \(2^a\), where \(a\) is the number of distinct real characters present. The independence condition holds off countably many proper linear sections of the positive cone.

**Proof.** Positive definiteness sets the drift to zero and bounds every possible spectral label through energy \(R^2\) in a ball of radius \(O(R)\). Equal-energy labels agree under every invariant quadratic form, by rationality of the labels and independence of the coefficients. The invariant forms over the reals are obtained by extending the rational space, since their defining equations are rational.

In a rational type \(K^r\) with \(K=\mathbb Q(\zeta_k)\), \(k>2\), the equality implies
\[
                        x_i\bar x_j=y_i\bar y_j
                                  \qquad(1\le i,j\le r).
\]
Indeed real and imaginary parts at every complex embedding are invariant real quadratic forms. In a nonzero block fix a nonzero coordinate \(x_i\). Each possible \(y_i\) determines the whole vector \(y\) by these equations. After a fixed denominator clearing independent of \(R\), the selected coordinates are algebraic integers of all embedding sizes \(O(R)\) satisfying \(y_i\bar y_i=x_i\bar x_i\). A zero block forces a zero block. On a real sign type the same outer-product argument leaves at most two choices for the entire vector.

Write \(x\) for the resulting nonzero integral coordinate and \(d_0=[K:\mathbb Q]\). By [unique prime-ideal factorization](https://math.mit.edu/classes/18.785/2021fa/LectureNotes3.pdf#page=4) and [the ideal norm formula](https://math.mit.edu/classes/18.785/2021fa/LectureNotes6.pdf#page=4), an ideal \((y)\) satisfying \((y)\overline{(y)}=(x)\overline{(x)}\) has predetermined exponent on every self-conjugate prime. On each distinct conjugate pair with total exponent \(a_j\) in \((x)\), it has \(a_j+1\) choices. If their common norm is \(Q_j\), then
\[
                   \prod_j Q_j^{a_j}\le |N_{K/\mathbb Q}(x)|
                                               \le C R^{d_0}=:X .
\]
Generators of the same ideal with the required relative norm differ by a unit of modulus one at every embedding, a finite set by discreteness of the embedded integer lattice in its real span.

Split at \(Q_j=(\log X)^{1-\epsilon}\). There are \(O_K((\log X)^{1-\epsilon})\) smaller norms counted with multiplicity, since at most \(d_0\) prime ideals lie over any rational prime by dimension of the residue algebra. Their total contribution to the log count is \(O_K((\log X)^{1-\epsilon}\log\log X)=o(\log X/\log\log X)\). On the other pairs use \(a_j+1\le2^{a_j}\) and \(\sum a_j\le\log X/((1-\epsilon)\log\log X)\). Let \(\epsilon\downarrow0\). This gives \(d_0\log2\) as an upper constant for the selected coordinate. Multiply over the distinct blocks and use the echelon upper bound of QL. The lower bound already proved establishes (LU1).

**Realizations.** Take a lattice basis in which the finite group has integral matrices, possible by summing the finitely many images of any rational lattice. Equip the corresponding flat torus with constant cometric \(S\) chosen generically in the invariant cone. The Fourier eigenvalues are the whole list \(n^{\mathsf T}S n\). The upper and lower counts apply also after taking invariants for the dual finite action on the position torus, since each frequency orbit gives one independent invariant orbit sum and has bounded size.

These examples fit QL with this finite quotient. Use the action \(x\mapsto A^{-\mathsf T}x\) for \(A\in G\), and take a finite family generating the invariant Laurent polynomial algebra, with real and imaginary parts as marks. Such a family exists directly: each of the coordinate characters and its inverse satisfies its monic orbit polynomial over the ring generated by the coefficients of the finitely many orbit polynomials. Reducing powers makes the full Laurent ring a finite module over that ring. Averaging the finite module generators gives generators for the invariant module. All differential words have finite Fourier support. The invariant polynomials give full gradient rank at a free point, since smooth invariant functions have arbitrary first jets there and can be approximated in \(C^1\) by averaged Fourier polynomials. The reached system is the full finite-group invariant subspace. On the angle torus the frequencies are the linear forms \(m^{\mathsf T} S p\). Include orbit sums at all basis vectors in the marks, ensuring the frequency forms span. Over the quotient-invariant coefficient field the action on the covectors permutes those roots faithfully. In particular the non-involution is present in the splitting action with the descent convention of LR.

Taking the order-four rotation on one plane gives \(D=2\). Adding any number of trivial directions with generic invariant residual form preserves this exponent, so \(2\log2\) is the best universal constant determined only by the presence of a non-involution, even at fixed ambient dimension \(d\ge2\). A single cyclotomic type repeated many times likewise gives the same logarithmic constant, whereas distinct character types of a noncyclic abelian group may add new contributions.

## 4. Every rational infinitesimal symmetry

Let \(Z\ne0\) be rational with \(Z^{\mathsf T}S+SZ=0\). This section does not assume a finite-order isometry and does not require \(S\) nonsingular. The action matrix of QL has no rational radical: an integral \(n\ne0\) with \(Sn=0\) would give \(n^{\mathsf T}SI=0\) identically, contradicting the dense time line. Thus conjugation of polynomials by the skew identity gives a well-defined involution \(Z\mapsto-Z\) on \(\mathbb Q[Z]\): if \(f(Z)=0\), then \(Sf(-Z)=0\) and the rational image of \(f(-Z)\) is zero.

**Theorem LI.** If \(Z\) is semisimple, (LC1) holds with \(D\) the number of distinct nonzero complex eigenvalues of \(Z\). If \(Z\) is not semisimple, one has the stronger \(M(R)\gtrsim R^{1/2}\), and \(M(R)\gtrsim R\) unless the largest Jordan block has size exactly three. In particular every rational infinitesimal symmetry as in LR already implies the universal lower constant \(2\log2\).

For the nonsemisimple case write \(Z=Z_s+N\) for the commuting semisimple and nilpotent parts. Both are rational polynomials in \(Z\). Indeed interpolate the constant eigenvalue modulo each power of its linear factor in the minimal polynomial, then use uniqueness of the polynomial remainder and Galois invariance. The involution sends the semisimple part to its negative by uniqueness and likewise for \(N\). Thus odd powers of \(N\) are skew. If the nilpotence index is \(r\ge2\), take the largest odd \(j<r\). Then \(W=N^j\ne0\), \(W^2=0\) except for \(r=3\), where \(W^3=0\). The isometries \(e^{tW}\) are polynomials in \(t\) of degree \(l=1\) or \(2\).

Choose \(x=m_0-h/4\) as in §2.2 with \(Wx\ne0\). For large integers \(n\equiv1\bmod4b\) the matrices \(n^l\exp((a/n)W)\) are integral and congruent to \(I\bmod4b\) whenever \(a\) is divisible by a fixed integer clearing all the coefficients and the modulus. Use \(0<a<\epsilon n\) for a fixed small \(\epsilon>0\). All these matrices have the same quadratic pullback \(n^{2l}S\) and are close after normalization to the identity. The images of \(x\) are distinct by a nonzero derivative at zero. Their translates by \(h/4\) are therefore attained at one positive energy. Taking \(n\asymp R^{1/l}\) with a sufficiently small factor proves the claim.

In the semisimple case the algebra \(\mathbb Q[Z]\) is a product of fields. On each factor preserved by the involution and arising from a nonzero eigenvalue, that involution is nonidentity. Section 2.1 applies: an invariant order is obtained by taking the ring of integers. The zero factor, if present, is rational. The remaining factors occur in exchanged pairs, each isomorphic to \(K\oplus K\) with swap involution under a suitable identification. We verify the contribution \(2r\log2\) for such a pair where \(r=[K:\mathbb Q]\).

Take rational primes splitting completely in the normal closure as in §2.1, one reduction per prime. Let \(P\) be the product of the first \(N\) such primes with \(N\) maximal subject to
\[
                 \log P\le 2r\log T-(\log T)^{3/4}.
\]
Write \(G=(\log T)^{3/4}\). Then \(N\sim2r\log T/\log\log T\) and \(2r\log T-\log P=G+O(\log\log T)=o(N)\). Assign each chosen reduction independently to the first or second factor with equal probabilities. The sum of the log primes assigned to either factor has mean \(\tfrac12\log P\) and variance \(O(\log T\log\log T)\). By Chebyshev all but a vanishing fraction of assignments have both assigned products \(\le T^r e^{-G/4}\). On each of these assignments carry out the rounding of §2.1 separately to obtain \(a,b'\in\mathcal O_K\) near \(T\) with the desired congruence. The product \(a b'\) vanishes at all the selected reductions. Two distinct such products are separated by at least \(P^{1/r}\) in embedding norm and have size \(O(T^2)\); hence there are only \(\exp(o(N))\) possible products. A repeated ordered pair requires both elements to vanish at each ambiguous reduction; these extra primes divide \(|N(a b')|/P\), which is \(e^{o(N)}\). Thus each ordered pair represents at most \(e^{o(N)}\) assignments. Pigeonhole at a common product and apply §2.2. The involution product is \((ab',ab')\) as required. Summing the dimensions of the nonzero simple factors gives exactly the number of distinct nonzero eigenvalues and proves LI.

The same proof works with a rational subspace \(U\) carrying one of these symmetries of the restricted quadratic form when the shifted lattice slice \((\mathcal L-h/4)\cap U\) contains a point in the open cone and the restricted form is positive somewhere there. For the skew argument assume the restricted rational radical vanishes, or first work on a rational invariant subspace with this property. Add large multiples of rational interior directions in \(U\) to obtain a suitable \(x\). The lattice congruences then use an integral basis of \(U\cap\mathcal L\) and a common denominator of the affine offset. This slice mechanism requires no global symmetry of the whole form.

## 5. A nonflat exception at corank one

The nonsingularity qualification of LT1 is essential. For every \(d\ge3\) there is a nonflat example meeting the QL hypotheses, with all of the following features:
\[
   s=d,\qquad \operatorname{rank}S=d-1,\qquad
   T^{d-1}\text{ effective},\qquad M(R)\le2,\qquad
                 q=1+\binom d2 .
                                                                    \tag{LX1}
\]
In particular the rational-rank restriction (LT2) fails for singular twists by \(d-2\) dimensions in this family. The spectral drift is exactly the integer-linear defect that avoids the radial square contradiction.

Let \(r=d-2\), \(Y=S^2\times\mathbb T^r\), with the unit round two-sphere and angle coordinates \(t_i\) of period \(2\pi\). Let \(Z\) be the axial rotation field on \(S^2\) and \(C\) a positive definite symmetric real \(r\)-by-\(r\) matrix. For \(\alpha\in\mathbb R^r\) take the cometric Hamiltonian
\[
         2H=|p_z|_{\rm rd}^2+(p_t-\alpha P)^{\mathsf T}
                          C(p_t-\alpha P),\qquad P=p_z(Z).
\]
Locally this is the product metric in the coordinates \((R_{\alpha\cdot t}z,t)\), where \(R\) is axial rotation. Indeed the spatial differential of this rotation contributes \(P\,\alpha\cdot dt\) to the tautological form. Thus the metric is analytic, has the product volume up to the constant flat-torus density, and is not flat. The axial circle together with the \(r\) translations acts with cohomogeneity one and has the two ordinary collapsing endpoints.

The scalar spectrum, including multiplicities before coincidences, is
\[
     l(l+1)+(k-m\alpha)^{\mathsf T}C(k-m\alpha),
       \qquad l=0,1,\ldots,\quad -l\le m\le l,\quad k\in\mathbb Z^r .
                                                                    \tag{LX2}
\]
Indeed the Laplacian is the round positive Laplacian minus the quadratic differential form in \(\partial_{t_i}-\alpha_i Z\); each such field is divergence free in the product volume. Use spherical harmonics of degree \(l\) and weight \(m\), multiplied by \(e^{ik\cdot t}\). Each triple contributes one complex basis vector, since the axial weights of the two-sphere harmonics have multiplicity one. This also follows by subtracting the multiplicities in homogeneous polynomial degrees \(l\) and \(l-2\).

Take the three ordinary spherical coordinates and both sine and cosine of every torus angle as marks, or take a complete finite spectral band containing them. These functions have full gradient rank, their products generate all the indicated harmonic modes, and the algebra of finite sums of polynomial restrictions times trigonometric polynomials is closed under multiplication and the Laplacian, hence under gradient pairing. The geodesic trajectories have form
\[
           z(t')=R_{-\alpha\cdot v\,t'}\gamma(\omega t'),
            \qquad t(t')=t(0)+v t',\qquad
           \omega=|p_z|,\quad v=C(p_t-\alpha P),
\]
with \(\gamma\) a unit-speed great circle. This follows from commutation of the two product Hamiltonians and the axial momentum. Consequently all the gradient expressions have finite trigonometric signals with bounded list size for each expression. The frequencies detected generically span
\[
                        \omega,\quad-\alpha\cdot v,\quad v_1,\ldots,v_r.
\]
The third spherical coordinate detects \(\omega\); the complex equatorial coordinate detects \(-\alpha\cdot v\pm\omega\) at generic great circles, and the remaining marks detect all \(v_i\). Choose \(1,\alpha_1,\ldots,\alpha_r\) rationally independent. Then there is no permanent integer relation among these frequencies as the momenta vary. The phase rank is \(d\).

The corresponding \(2\pi\)-periodic angular generators have tautological actions \((\omega,P,p_t)\): they are the round unit geodesic Hamiltonian, axial rotation, and the flat translations. They commute and are independent at generic points, and the first generator closes after a great circle. Thus the action form is
\[
       S=1\oplus
             \begin{pmatrix}\alpha^{\mathsf T}C\alpha&-\alpha^{\mathsf T}C\\
                              -C\alpha&C\end{pmatrix}.
\]
Its one-dimensional radical is spanned by \((0,1,\alpha)\) and is irrational. In the leading direction with positive first component, the exponent of the harmonic mode in (LX2) is \((l,m,k)\) for a generic reference torus: the restriction of a degree-\(l\) spherical harmonic to a generic great circle has nonzero highest coefficient of order \(l\). To see this, the degree-\(l\) coefficient is its homogeneous harmonic polynomial on a complex null vector made from two orthonormal real vectors. Such vectors, up to real scaling, fill the nonzero complex null cone. Identical vanishing there would make the polynomial divisible by the radial quadratic, impossible by harmonicity. Take a countable intersection over all modes. Formula (LX2) is (QL1) with \(h=(-2,0,\ldots,0)\). In particular the reached radial spectrum \(l(l+1)\) obeys the Legendre asymptotics exactly, instead of lying on squares.

Finally choose \(1\) and the distinct entries of the second displayed block of \(S\) rationally independent. This is possible jointly with the earlier condition. An identically vanishing linear combination, as a polynomial in \(\alpha\) and the entries of \(C\), would first have zero quadratic coefficient, then zero linear coefficients by invertibility of \(C\), then zero constant and pure \(C\)-coefficients on the open positive cone. Avoid the countably many proper sections so obtained. Equality in (LX2) now fixes \(l(l+1)\) and the outer product of \((m,k)\) with itself. This leaves at most two signs. The energy rank is \(1+\binom d2\) by the same calculation and polarization of the attained cone. This proves (LX1).

For \(d\ge5\) one may also take the product of this example in dimension \(d-2\) with an independent square two-torus. Multiply the latter's cometric by a positive number independent over the rational span of all earlier energy coefficients. Then collisions require equality of the first energy and equality of the sum of two squares separately. The first multiplicities stay bounded and the second have sharp logarithmic constant \(2\log2\) by LU. Taking the finite rotation quotient on the last factor gives a non-involution in the invariant splitting action as in §3 and loses at most a factor four. This yields sharp nonflat examples of the logarithmic bound at singular twist.

## 6. Classifying the interval case including singular twist

The radial argument can be strengthened without imposing nonsingularity. Keep the full-phase QL hypotheses and the orientable finite cover, effective \((d-1)\)-torus and normalizing finite quotient of LT1. The circle-base argument in LT1 uses no twist determinant, so still gives flatness. In the **interval** case use a unit normal section and write \(C(r)=G(r)^{-1}\) for the angular cometric, \(0<r<L_0\). Let \(v,w\) denote the two primitive collapsing generators in the common torus Lie algebra. Put \(a=(\pi/L_0)^2\), \(z=\cos(\sqrt a\,r)\).

**Theorem LIv.** There is a constant symmetric matrix \(D\) such that
\[
             C(r)=D+\frac{a\,vv^{\mathsf T}}{2(1-z)}
                     +\frac{a\,ww^{\mathsf T}}{2(1+z)},\qquad
                   (1-z^2)\det C(r)=\text{constant}>0.           \tag{LIv1}
\]
In particular the full twist is singular. If the collapsing circles coincide, the metric is locally a product of a round two-sphere and a flat factor. If they are independent, it is locally a product of a three-sphere with a constant Hopf cometric correction and a flat factor. Linear shears of the angles in the flat directions need not be integral, so no global product is asserted.

### 6.1. A radial algebra with finite signals

There are infinitely many linearly independent smooth radial functions with both finite spectral support and a uniformly finite angular Fourier description on the regular action patch of LT1 §2.2, with the bound allowed to depend on the function. Indeed the gradient algebra is dense in the reached invariant \(L^2\) space. To see this, [SE §2](singular-entropy.md) gives a clearing function \(A_0\) and a tuple \(A_0 h_i\) in that algebra, where \(h\) separates the finite quotient and \(A_0\ne0\) almost everywhere. The polynomial algebra of these bounded functions is dense on its compact image, hence in its image \(L^2\) measure. Its pullback contains in its closure every invariant function since \(h\) is recovered off the null set by division. The same assertion holds on the finite sign cover with the enlarged quotient. Averaging over the spatial torus is an orthogonal projection preserving the invariant subspace by normalization. Its range there is infinite dimensional, since the finite group acts on the orbit interval by at most a reflection. It commutes with the Laplacian. Thus the spatial averages of gradient expressions supply the claimed independent functions with finite spectral support.

On the open regular joint family of LT1, the original phase torus and the primitive joint torus are related by a finite cover and an affine angle change. This comparison needs full phase dimension and generic line density, not nonsingularity of the frequency derivative. In detail the global permutation description [RG](review-PA.md) propagates the rational phase rank to the generic locus. On a dense set of starts the time-line closure is an entire joint torus by equality of dimensions. Primitive and covered cycles then have locally constant integer winding numbers, and integration of the tautological form gives the action change. Consequently each fixed finite angular Fourier list for a gradient expression descends to a fixed finite list on the primitive tori: coefficients not trivial on the covering kernel must vanish. Spatial averaging retains only the primitive radial angle. Thus the radial functions just selected have finite radial-angle Fourier expressions on the patch.

Write \(E=2H\) and \(P\) for torus momenta. By PB and (LT1b)–(LT1d) the energy throughout the connected small-momentum sector is
\[
                E=a(J+c^{\mathsf T}P)^2+P^{\mathsf T}D P          \tag{LIv2}
\]
for constants \(c,D\), by completing the square. This extends from the action patch by analyticity of the radial action as in LT1. The radial frequency in Hamiltonian time is
\(\omega=\partial H/\partial J=\sqrt{a(E-P^{\mathsf T}D P)}\),
taking positive sign near \(P=0\). Measure the angle from the left turning point. A radial function is even in this angle. Hence its restriction has the form \(F(\cos(\omega t);E,P)\) with \(F\) a polynomial of bounded degree. Vanishing of higher coefficients extends over the sector by analytic dependence of the periodic radial signal on the parameters. At nonzero \(P\) the turning roots are simple and analytic; the equation in \(r\) is smooth there.

For a fixed such radial function \(f\), its radial square derivative \(f_r^2\) also has a uniformly finite radial-angle list. This does **not** presume that spatial averaging preserves the gradient algebra. In canonical primitive action angles the function depends only on the radial angle and the actions. The identity
\[
                     f_r^2=\{f,X_H f\}
\]
therefore preserves finite angular support by products and action differentiation, exactly as in (QL2). The radial angle measured from a turning point differs from the canonical radial angle only by a parameter-dependent translation. No spectral closure for this square derivative is required.

### 6.2. A polynomial radial coordinate

Fix any momentum direction \(P_0\) in the open sector. Use \(P=\sqrt\tau P_0\), \(E=1+\tau P_0^{\mathsf T}DP_0\), \(\tau>0\) small, so \(\omega=\sqrt a\). Write
\[
         B(z)=(1-z^2) P_0^{\mathsf T}(C(r)-D)P_0.
\]
The even analytic endpoint expansions in LT1 make \(B\) real analytic on a neighborhood of the closed interval, with \(B(1)=2a(v^{\mathsf T}P_0)^2\) and \(B(-1)=2a(w^{\mathsf T}P_0)^2\). Put \(\theta=\sqrt a\, t\). The radial motion \(Z_\tau(\theta)=\cos(\sqrt a\,r(t))\) satisfies
\[
  (\partial_\theta Z_\tau)^2=1-Z_\tau^2-\tau B(Z_\tau),\qquad
   \partial_\theta^2 Z_\tau=-Z_\tau-\tfrac12\tau B'(Z_\tau).
                                                                  \tag{LIv3}
\]
The initial value is the root near \(1\) of the first right-hand side, with initial velocity zero. That root is analytic at \(\tau=0\) by the implicit function theorem. The second equation therefore gives analytic dependence through zero over a whole period, with \(Z_0(\theta)=\cos\theta\). Write \(z_\tau(u)=Z_\tau(\arccos u)\) for \(-1<u<1\).

At \(\tau=0\) every radial function of §6.1 is a polynomial \(p(z)\), by the finite radial Fourier list and passage to the limit. Take one nonconstant \(p\). At small positive \(\tau\),
\[
                p(z_\tau(u)),\qquad
                p_1(z_\tau(u)),\quad p_1(z)=(1-z^2)p'(z)^2
                                                                  \tag{LIv4}
\]
are polynomials in \(u\) of uniformly bounded degrees by §6.1. The second is \(f_r^2/a\).

We justify extraction of the possibly folded radial coordinate. Write \(p(\cos t)=\sum_{j\ge0}a_j\cos jt\), and let \(k\) be the gcd of the positive occupied frequencies. Then
\[
                         \mathbb C(p,p_1)=\mathbb C(T_k(z)),
                                                                  \tag{LIv5}
\]
where \(T_k\) is the Chebyshev polynomial. Inclusion from left to right follows by using \(p(\cos t)\) as a polynomial in \(\cos kt\) and differentiating in \(t\). For the other direction take any generic analytic branch \(z'\) over the field of \(p,p_1\), and express \(z=\cos t,\ z'=\cos t'\) locally in complex coordinates. The values of \(p(\cos t)\) and \(p(\cos t')\) agree and so do the squares of their respective time derivatives. Differentiation makes \(dt'/dt=\pm1\) at generic points, hence \(t'=\pm t+c_0\). Independence of the exponential modes implies \(e^{ijc_0}=1\) for every occupied \(j\). Thus \(\cos kt'=\cos kt\). All embeddings have this property, which proves membership in the smaller field by separability of the finite extension.

By (LIv4)–(LIv5), \(T_k(z_\tau(u))\) is rational in \(u\). Since a nonconstant polynomial in it equals \(p(z_\tau(u))\), it is polynomial; any finite pole would persist in that composition. Its degree is bounded independently of \(\tau\). Its coefficients are analytic through \(\tau=0\), by evaluating at a fixed finite interpolation set in \((-1,1)\). Thus \(b_1(u)=\partial_\tau z_\tau(u)|_{\tau=0}\) is a polynomial divided by \(T_k'(u)\). All zeros of the denominator lie strictly in \((-1,1)\), where this derivative is analytic by (LIv3). Therefore \(b_1\) is polynomial. Differentiating the first equation of (LIv3) at zero now gives
\[
                     B(u)=-2(1-u^2)b_1'(u)-2u b_1(u).
\]
This proves polynomiality of \(B\) before taking any limit at infinity.

### 6.3. The energy equation allows only affine \(B\)

Fix small positive \(\tau\), let \(y=T_k(z_\tau(u))=P_\tau(u)\) with \(P_\tau\) polynomial of degree \(n\ge1\). Regard \(z_\tau\) as an algebraic germ over \(\mathbb C(u)\), using this very equation. The energy equation gives the algebraic identity
\[
     (1-u^2)\left(\frac{P_\tau'(u)}{P_\tau(u)}\right)^2
       =\left(\frac{T_k'(z_\tau)}{T_k(z_\tau)}\right)^2
                      \big(1-z_\tau^2-\tau B(z_\tau)\big).
\]
Continue toward infinity avoiding the finitely many branch values. All roots of \(T_k(z_\tau)=P_\tau(u)\) have modulus tending to infinity. The left side tends to \(-n^2\) while the first ratio on the right is asymptotic to \(k/z_\tau\) before squaring. Hence \(\deg B\le2\). Its quadratic coefficient \(B_2\) must satisfy
\[
                              n^2=k^2(1+\tau B_2).
\]
This holds at every sufficiently small positive \(\tau\). The right side is continuous with values in the integer squares, so \(B_2=0\). The affine polynomial is determined by its two endpoint values. Since the equality holds on an open set of \(P_0\), polarization proves the cometric formula of (LIv1).

### 6.4. The radial spectrum fixes the determinant

By rank-one determinant expansion,
\[
               D_2(z)=(1-z^2)\det C(r)
\]
is a polynomial of degree at most two with quadratic coefficient \(-\det D\). The endpoint law gives \(D_2>0\) on the entire closed interval. In the \(z\) variable the positive radial Laplacian is
\[
      -a\left((1-z^2)\partial_z^2+
          \left[-2z-\tfrac12(1-z^2)D_2'/D_2\right]\partial_z\right).
                                                                  \tag{LIv6}
\]
There are infinitely many independent polynomial radial functions with finite spectral support by §6.1. Projecting each to its spectral energies by polynomials in (LIv6) produces rational radial eigenfunctions spanning an infinite-dimensional subspace. These eigenfunctions are regular at \(\pm1\). No finite pole elsewhere is possible. At a zero of \(D_2\) of order \(m\ge1\), substitution of a leading power \((z-z_0)^j\) gives the indicial factor \(j(j-1-m/2)\), nonzero at any negative integer. At an ordinary finite point use the same computation with \(m=0\). Thus every one of these rational eigenfunctions is polynomial.

If \(p=\deg D_2\), the leading coefficient at infinity gives eigenvalue \(a n(n+1-p/2)\) at degree \(n\). The unrestricted radial eigenvalues in LT1 satisfy \(a l(l+1)+O(1)\). For \(p=1,2\), the distance from \(n(n+1-p/2)\) to every \(l(l+1)\), \(l\ge0\), tends to infinity: it lies between the levels \(l=n-1,n\) with gaps at least \(n/2\). This contradicts the infinite independent family. Consequently \(D_2\) is a positive constant, \(\det D=0\), and the twist in (LIv2) is singular.

### 6.5. The two local models

With coincident collapsing lines take angular momentum coordinates such that \(v^{\mathsf T}P=P_1\) and \(w^{\mathsf T}P=\pm P_1\). The restriction of \(D\) to \(P_1=0\) is positive definite by positivity of \(C(r)\). Completing the square in those remaining momenta subtracts a constant linear shear and leaves a single constant coefficient equal to zero by \(\det D=0\). The nonconstant part is \(a P_1^2/\sin^2(\sqrt a r)\), exactly the polar cometric of the round sphere of radius \(1/\sqrt a\). This proves the local product assertion, including the twist freedom in (LX2).

If the two collapsing lines are distinct take \(P_1=v^{\mathsf T}P\), \(P_2=w^{\mathsf T}P\). The restriction to their common kernel is positive definite. Complete the square there to leave a constant symmetric two-by-two block \(H\). Ignoring the constant positive factor from the remaining determinant, the determinant polynomial is
\[
       (1-z^2)\det H+\frac a2[(1+z)H_{22}+(1-z)H_{11}]+\frac{a^2}4 .
\]
Constancy forces \(\det H=0\) and \(H_{11}=H_{22}\). Thus the constant part contributes \(t(P_1\pm P_2)^2\) for \(t>-a/4\), including zero. The two varying entries are
\[
           \frac a4\csc^2(\sqrt a r/2),\qquad
           \frac a4\sec^2(\sqrt a r/2).
\]
These are exactly the angular cometric entries of a round three-sphere of radius \(2/\sqrt a\) in the two circle coordinates. The constant correction is the square of a Hopf rotation field, up to its scalar factor. All transformations here are constant real linear changes of torus angles on the regular set. The local model extends across the ends in local slice coordinates, since the collapsing generator is primitive and a noncollapsing linear shear can be treated on an ordinary local angle lift. Equivalently in a local chart about one end use a transverse disk for its own circle and lift the remaining torus angles; translation of its angular origin by a smooth function of the latter is a smooth rotation of the disk. This proves LIv.

In dimension three the independent-circle case has no flat directions, so the displayed null direction of \(H\) is rational in the angular lattice. In this case the cross coefficient \(c\) of (LIv2) is rational in that lattice as well, as verified next. The resulting rational radical contradicts dense phase dimension. Similarly the coincident-circle case is impossible in dimension two. Nonflat full-phase examples in dimension three of this cohomogeneity therefore have precisely the first local model.

### 6.6. Primitive radial action and rational rank

For \(E_0=E-P^{\mathsf T}DP\) and \(v_P=v^{\mathsf T}P,\ w_P=w^{\mathsf T}P\), the action on the original small sector is
\[
                  J=\sqrt{E_0/a}
                         -\tfrac12(|v_P|+|w_P|).                 \tag{LIv7}
\]
Indeed change to \(z\) in (LT1b). The polynomial under the new numerator square root is
\[
      E_0(1-z^2)-\tfrac a2[(1+z)v_P^2+(1-z)w_P^2]
                            =E_0(\beta-z)(z-\alpha)
\]
for its turning roots \(-1<\alpha<\beta<1\), and the denominator is \(\pi\sqrt a(1-z^2)\). Use \(1/(1-z^2)=(1/(1-z)+1/(1+z))/2\). For \(c>\beta\) the integral
\[
    \frac1\pi\int_\alpha^\beta
                 \frac{\sqrt{(\beta-z)(z-\alpha)}}{c-z}\,dz
          =c-\frac{\alpha+\beta}{2}-\sqrt{(c-\alpha)(c-\beta)}
\]
follows by the cosine substitution and the elementary integral of \(1/(A-B\cos t)\) on \([0,\pi]\). Use \(c=1\) and its reflected version, then the endpoint values of the numerator. This proves (LIv7).

Hence \(c\) in (LIv2) is a signed half-sum of the two integral vectors. A rational null vector of \(D\) would give one of the whole action form, impossible in the full-phase case. The rank over \(\mathbb Q\) of the action coefficients is at most \(1+\binom d2\), counting \(a\) and all entries of \(D\). Example (LX1) attains it. This count is unchanged by passing to a rationally related action cover.

## 7. A sharp singular-inclusive rank theorem

**Theorem LQ.** For any **nonflat** full-phase example, including singular twists, the rational rank \(q\) of the reached energies satisfies
\[
                        q\le 1+\binom d2 .                        \tag{LQ1}
\]
For \(d\ge3\), if
\[
                        q> 2+\binom{d-1}{2},
\]
the twist is singular and, on the finite cover of the sign argument, one of the two local models of LIv occurs. Equality in (LQ1) is attained in every \(d\ge3\), and at equality in those dimensions the reached multiplicities are at most **two**.

Indeed a non-involution gives the stronger \(1+\binom{d-1}{2}\) bound by the rational linear equations in LT2. For elementary signs with at least two distinct nontrivial singleton characters, the bound \(2+\binom{d-1}{2}\) is purely linear and uses no determinant. If there are none the full commuting frame forces flatness. With exactly one, \(d-1\) independent rational angular directions give the torus of LT1, and LIv and (LIv7) apply. The only inequality comparing the two bounds is \(2+\binom{d-1}{2}\le1+\binom d2\), strict for \(d>2\). In dimension one there is no nonflat case.

At equality for \(d\ge3\), in rationally changed coordinates the action form is the sum of \(a\) times one square and the form \(D\) on the other \(d-1\) variables. The number \(a\) and the distinct entries of \(D\) must all be rationally independent. Complete the square in QL before the rational change of basis. The resulting coordinates of every shifted integral label are rational. Equal energy therefore fixes the first coordinate up to sign and the entire remaining vector up to one more simultaneous sign, by equality of its outer product. The echelon bound alone gives at most four. The covering argument below improves this to two, attained by LX1.

### 7.1. The second realization

**Both interval models are possible.** For completeness the independent-circle model attains the same rank for every \(d\ge4\). Write \(r=d-3\ge1\). On the product of a round three-sphere of radius \(2/\sqrt a\) and a flat torus with \(r\) angles, use the cometric
\[
  2H=|p_z|_{\rm rd}^2+\tau(P_1+P_2)^2
             +(\eta-BP)^{\mathsf T}C(\eta-BP).
\]
Here \(P_1,P_2\) are the two coordinate-circle momenta on the sphere, \(\eta\) is the flat momentum, \(C>0\) is symmetric, and \(B\) is an \(r\)-by-two real matrix. Use \(\tau>-a/4\) near zero. The shear is removed locally by rotating the two complex coordinates by the phases of \(B^{\mathsf T}t\) for the flat angles \(t\). The remaining correction uses a constant-length Hopf field, so the volume ratio to the product is constant by the determinant lemma. Nonflatness holds for small \(\tau\) by continuity from the round factor.

The commuting Hamiltonians again give finite signals, and the positive Laplacian is the sum of the round operator and the displayed commuting quadratic corrections in the angular generators with the corresponding differential signs. Its spectrum is
\[
        \frac a4 l(l+2)+\tau(m_1+m_2)^2
                    +(k-Bm)^{\mathsf T}C(k-Bm),
\]
where \(m\in\mathbb Z^2,\ k\in\mathbb Z^r\) and \(l-|m_1|-|m_2|\) is a nonnegative even integer. Each such torus weight occurs once in the degree-\(l\) harmonic space by subtracting polynomial multiplicities two degrees apart. Coordinate harmonics and flat sine/cosine marks give full rank and finite algebraic spectral words as before. In angular units the spherical great-circle phase has speed \((\sqrt a/2)|p_z|_{\rm rd}\), the two remaining rotations have speeds \(\tau(P_1+P_2)(1,1)-B^{\mathsf T}v\), and the flat speeds are \(v=C(\eta-BP)\). Generic \(B\) excludes all permanent integer relations: a relation would require zero great-circle coefficient and an integral two-vector \(j\) with \(Bj\) integral, hence \(j=0\). The coordinate signals generically detect both signs of the great-circle frequency in each rotating coordinate. Thus the phase rank is \(d\). Finally the second quadratic block has entries from \(B^{\mathsf T}CB+\tau\mathbf1\mathbf1^{\mathsf T}\), \(-B^{\mathsf T}C\) and \(C\). They and \(a\) are generically rationally independent: compare quadratic, then linear, then constant terms in \(B\), allowing one row of \(B\) at a time. This proves the asserted maximal rank and again bounds the multiplicities by two.


### 7.2. Global finite cover and the optimal bound of two

In the coincident-circle case complete \(v\) to an integral basis of the period lattice. In the independent case complete \(v,w\) to an integral list spanning a **finite-index** sublattice. Use the corresponding torus isogeny in the product over the open orbit interval, with the same normal geodesic section as in LT1. At either endpoint the chosen collapsing generator maps primitively to the actual one. The kernel of the isogeny therefore intersects the lifted collapsing circle trivially. The angular covering extends over the endpoint tube as an ordinary unbranched finite covering. Explicitly in the slice description the model is
\[
              \widetilde T\times_{\widetilde K}D^2
                    \longrightarrow T\times_K D^2,
\]
using the torus covering on the first coordinate and the identity on the rotation disk, after matching the circle orientations. A radial section in the disk is exactly the chosen normal geodesic, so these two endpoint extensions agree with the same covering over the interior. No position-dependent gluing of angles remains.

In these integral angular coordinates the covering manifold is the product \(S^2\times T^{d-2}\) or \(S^3\times T^{d-3}\), respectively. In the second case the familiar two complex circle factors of the three-sphere collapse at opposite ends. In the first case the same circle collapses at both ends. Formulas (LIv1) and §6.5 give **globally** the cometrics of §5 and §7.1 in these product coordinates, retaining the constant shear inside the flat momentum square. Equality on the regular set extends by smoothness. This assertion does not remove a nonintegral shear by a global torus coordinate change.

The covering is obtained before any nonintegral square completion. Thus the constant angular matrix in these coordinates is rationally congruent to the \(D\) of (LIv2), and \(a\) and its entries remain rationally independent at maximal rank. On this cover the explicit separated spectra of §5 and §7.1 determine the spherical degree \(l\) uniquely, since its scalar term is strictly increasing in the nonnegative degree and its coefficient is independent of the angular form. The remaining Fourier labels are determined jointly up to one simultaneous sign. Each allowed set of labels occurs once before that ambiguity. Therefore the entire cover has multiplicities at most two, and so does the reached system, by pullback of eigenfunctions through the two finite covers and restriction to the quotient-invariant subspace. This proves the sharper assertion of LQ.
