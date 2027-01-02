# Simultaneous spectral paths without an orbit assumption

This note checks [quantized §§5–7](quantized.md) and weakens the arithmetic in the placement conclusions. In particular a **uniform bound on visible leading labels** suffices for the sharp one-time lower bounds, with **no extra hypotheses on the action matrix** by §6. Section 7 gives a separate exact placement result with potentially unbounded numerical multiplicity. There need be no group carrying the labels of one energy into one another. For the graph upper bounds an additional geometric identification of the labels can be used without requiring it to preserve the quadratic form.

## 1. Scope of the check

Use QL of [quantized](quantized.md). Write \(Q(m)=m^{\mathsf T}Sm-h^{\mathsf T}Sm/2\), and let \(\mathcal B\) be a smaller open ball with compact closure inside the leading-symbol ball. Only directions with rationally independent coordinates are used. At each such direction \(\xi\) the reached energy space \(E_\lambda\) has the leading-order filtration with one-dimensional complex graded pieces. Write
\[
   \mathcal M_\lambda=\bigcup_{\xi\in\mathcal B}
      \{N_\xi(v):v\in E_\lambda,\ v\ne0\}
\]
with the indicated direction convention. All these labels are integral and have value \(Q(m)=\lambda\). This uses only the reached space and the one fixed phase chart.

**The spectral-shift argument.** Use an orthonormal complex basis respecting the increasing filtration in each \(E_\lambda\), for one direction at a time. Applying a real mark \(f\) to a vector of label \(m\) and projecting to the output energy gives order at most \(\xi\cdot m+n_\xi(f)\). Any nonzero coefficient at label \(n\) in the adapted basis forces \(\xi\cdot n\) to be no larger than that order, since distinct adapted labels have distinct orders. The reverse matrix entry is its complex conjugate, so
\[
                          |\xi\cdot(m-n)|\le C                  \tag{V1}
\]
uniformly over the fixed finite real mark basis. This conclusion applies to individual entries **in that basis**. An arbitrary real eigenbasis need not have this property. Under (QL5) the strip argument indeed gives a bounded displacement pair for each nonzero block, and application of a common affine group element gives such a lift from any representative. The operator norm of the linear part, not invariance of the chosen Euclidean norm, is all that is required. The piecewise linear construction from an invariant polytope then gives an orbit-constant Lipschitz grid of bounded occupancy, so a real basis suffices for the placement.

**One time.** Monomials in independent leading labels retain their exponents under projection after each individual factor. The tested eigenenergy may have multiplicity; numerical interpolation is sufficient. The constant calculation for gradient expressions uses only finitely many intermediate energies with cardinality bounded per original factor, by the bounded degree of the spectral-block graph. Formal reversals on a directed realization are used only in scalar words. The pointwise reversible argument uses actual self-adjointness and finite support of the lists in jump distance. The more general construction below in particular proves the claimed one-time bounds under (QL5). The analytic and projection assumptions of QL continue to be continuum inputs, not inferences from one time.

**Flatness.** In §7 the integral angle convention is related to the permutation convention by a rational change of basis on the phase span, so [RA7](review-PA.md) acts by rational matrices. If the upper-triangular entries of \(S\) are rationally independent, comparing coefficients in \(A^{\mathsf T}SA=S\) fixes each symmetric matrix. Rank-one tests force \(A=\pm I\). Then all \(I_iI_j\) are globally polynomial in momenta. At a fixed base point of full momentum rank, a nonsquare quadratic \(I_i^2\) would have squarefree part of degree two; the identity \(I_i^2 I_j^2=(I_i I_j)^2\) forces every other nonzero \(I_j^2\) to be a scalar multiple of it. On an open momentum patch avoiding zeros this contradicts rank \(d>1\). For a quadratic which is a square up to a nonzero scalar the scalar can be taken positive by reality. The linear roots can be chosen locally analytically by differentiating at a fixed nonzero test momentum. They commute as linear Hamiltonians and are Killing, so the local metric is constant. Analytic continuation of curvature proves QF. The conclusion in dimension one is immediate.

## 2. Uniform label counts suffice for genuine paths

Replace (QL5) by
\[
                   \sup_\lambda |\mathcal M_\lambda|\le R<\infty .
                                                               \tag{V2}
\]
This bounds multiplicities by \(R\) but is not implied by merely bounding multiplicities. A **genuine path** of length \(l\) means a nonzero composite
\[
             P_{\lambda_l}M_{f_l}P_{\lambda_{l-1}}
                    \cdots M_{f_1}P_{\lambda_0}.
\]
For every good direction expand the nonzero composite in its adapted bases. Some entry path contributes a nonzero product. By (V1) the endpoints of this path satisfy \(|\xi\cdot(m_l-m_0)|\le Cl\).

For a bounded ball \(\mathcal B\), the volume of a strip
\(\{\xi\in\mathcal B:|\xi\cdot v|\le A\}\)
is at most \(C_{\mathcal B} A/|v|\) for \(v\ne0\), by slicing parallel to \(v\). Since there are at most \(R^2\) endpoint pairs, one such pair must satisfy
\[
                              |m_l-m_0|\le C_R l.                \tag{V3}
\]
For each fixed starting energy, the number of terminal energies of genuine paths of cost at most \(l\) is therefore \(O((1+l)^d)\). Count integral points in the balls around its at most \(R\) labels. Distinct ending energies cannot share a label. This is a uniform estimate even at arbitrarily high starting energies. In particular each energy has boundedly many mark neighbors.

By [the linear splitting theorem RS](review-realization.md) some real orthonormal eigenbasis has multiplication-graph balls of size \(O((1+l)^d)\), since a basis path gives a genuine composite of only linearly enlarged cost between the energy spaces. The uniform multiplicity bound converts the energy count to a basis count. The reversible upper construction [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) gives \(d+1\). For directed placement the general graph result of [realization](realization.md) gives a finite upper bound \(O(d)\). A dimension-\(d\) grid requires further information; the endpoint pair of (V3) may depend on the path.

### A pathwise lift with summable strip costs

The following refinement avoids multiplying the error in (V3) by the number of steps at the beginning of a long test. Start a nonzero projected path at the constant, and allow up to \(M\) original mark steps before the test, including a preparation of fixed length. At the testing positions let \(x\) be the label at the start of the test and \(u_j\) the cumulative shifts at its successive checkpoints. Suppose the number of genuine original marks in each checkpoint interval is at most a fixed \(C_0\). The number of heat powers is irrelevant. At every good direction the nonzero entry expansion gives
\[
           |\xi\cdot x|\le C M,\qquad
           |\xi\cdot(u_j-u_{j-1})|\le C C_0,\quad u_0=0 .
\]
For each test-start label with norm exceeding \(C' M\) discard the strip satisfying the first inequality, and at the \(j\)-th interval discard the strips for all possible endpoint pairs whose difference exceeds \(C'j^2\) and satisfies the second. The discarded volume is at most
\[
                C_{\mathcal B} C(R+C_0R^2\sum_{j\ge1}j^{-2})/C'.
\]
Choose \(C'\) large, independently of the test length. For \(M=0\) the initial label is already zero. A remaining good direction yields a single simultaneous lift of the path with
\[
                  |x|\le C'M,\qquad |u_j-u_{j-1}|\le C'j^2.       \tag{V4}
\]
The direction can depend on the entire nonzero path. Its first finitely many shift bounds are uniform in the eventual number of checkpoints. This suffices because the masks in an interpolated test are functions of numerical heat multipliers alone.

## 3. Sharp one-time lower bounds from (V2)

**Theorem V.** In the setting of QL, assume (V2) and that either \(S\) is nonsingular or \(v^{\mathsf T} S v\ne0\) for all nonzero \(v\in\mathbb Q^d\). Then the one-time directed lower bound under (AC2) is \(d\), the one-time reversible lower bound is \(d+1\) without concentration, and the latter is attained by the graph upper bound of §2. The mixed-time conclusions have the same lower bounds. The proof gives no uniform coefficient estimate.

### Cyclic windows

Let \(\mathcal V_m\) be the span of all genuinely projected paths starting from 1 with at most \(m\) original mark multiplications, allowing arbitrary numerical spectral projections. This is finite dimensional by (V3). It contains the results of all measured lists of at most \(m\) marks on 1, regardless of their waiting times, by expanding the finite intermediate spectra. It is stable under numerical projections and heat. Notice that a whole energy space touched by a path need not be in the window.

The projected monomial construction of QT still works. Take the \(d\) gradient expressions with independent leading labels \(\tau_i\), with a single angular direction on which they have these labels. Put \(a_i=\tau_1+\cdots+\tau_i\). From an input supported at one energy the number of numerical energies encountered within each fixed differential expression is bounded, uniformly in the initial energy, by (V3). Thus interpolation of the generator powers and identities, and of the projection after each factor, has bounded one-step cost. A numerical projection retaining the leading energy retains the whole leading term. Products with at most \(l\) factors supply \(\gtrsim(1+l)^d\) independent columns at length \(O(1+l)\), as claimed in QT. The operator span of all measured columns through length \(l\) is nested, so an orthonormal basis adapted to these spans has the required growth.

### Constructing the projection on \(\mathcal V_m\)

Repeat the fixed-\(b\) selector of [chain-cut §§3–4 and 6](chain-cut.md), with one initial pass through the \(d\) gradient expressions followed by \(b\) repetitions of a product of leading displacement \(a_i\) for each \(i\). Regard the repeated product as one checkpoint interval and take a common bound \(C_0\) for the number of original marks in each interval. This is independent of \(b\). The desired numerical test values are prescribed by adding those leading labels to a starting target \(p\). Positive combinations of the \(\tau_i\) are available as leading labels by multiplication. Starting from 1, the ideal preparation realizing \(p\) and each following energy projection uses only finite spectra, by the preceding column argument.

For this fixed \(b\), allow **all** integral cumulative shifts \(u=(u_j)\) starting at zero and satisfying (V4) at the indicated checkpoints. This finite list is independent of \(m,p\). In particular the possible first \(d\) shifts belong to one fixed finite set independent of \(b\). We shall choose \(p=p(b)\) and the corresponding preparation only after this list is fixed. The length of the preparation can depend on \(b\); it counts in the initial \(M\) of (V4), not as part of the later checkpoint budget.

Write \(a=(a_j)\) for the complete cumulative target sequence including repetitions, \(H_j\) for the path's numerical heat multiplier at position \(j\), and \(H_j^0\) for the target counterpart. At the beginning of the test the two labels are \(x,p\). Then
\[
 \log(H_j/H_0)=-t(2x^{\mathsf T}Su_j+Q(u_j)),\qquad
 \log(H_j^0/H_0^0)=-t(2p^{\mathsf T}Sa_j+Q(a_j)).
\]
There is no nonzero rational vector in the kernel of \(S\), since this would give a rational relation on the dense time line of every regular torus. For each allowed tuple take an integral basis over \(\mathbb Q\) of the relations on the \(u_j\). A relation not satisfied by \(a\) gives a nonconstant affine expression in \(p\) on the target side. Choose \(p\) in the positive semigroup to avoid the finite list of corresponding affine equalities. Eliminate a tuple whenever one of its constant relation values differs from its target value, using the corresponding Laurent monomial in \(H_j/H_0\) minus that constant. Each factor is nonzero on the target. The total cost here can depend on \(b\) but not on \(m\).

The remaining tuples have relation kernel contained in that of the target, hence equal to it since the target spans dimension \(d\). For every such tuple, normalized ratios \(Z_j=(H_j/H_0)/(H_j^0/H_0^0)\) have logarithms vanishing on all these relations. In particular, at a run starting at index \(k_i\) of \(b\) repetitions of the displacement \(a_i\) from the first pass,
\[
                          Z_{k_i+s}/Z_{k_i}=Z_i^s
                                   \quad (0\le s\le b).
\]
The first-pass shifts form a rational basis. By integral linear combinations of the corresponding ratios, after clearing fixed rational denominators, one can therefore read the coordinate exponentials of a fixed integral multiple of \(Sx\), up to fixed scalar factors for that tuple.

For a nonsingular \(S\), every \(h\)-dimensional translated subtorus in this coordinate system has lattice preimages in an affine subspace of real dimension at most \(h\), by independent character constraints on positive exponentials. For rational anisotropy, the minimal defect maximizer in [the torus count](review-selector.md) is totally isotropic and therefore zero, giving the same uniform \(h\)-fold count there. In both cases there is interpolation to the fixed target with degree \(O(m)\) on \(|x|\le 2C'm\), leaving at most one integer input per first-pass tuple, independently of \(m\). Here the degree constant is independent of \(b\): the first-pass list is fixed and the target in the interpolation theorem may vary arbitrarily with \(b\).

Multiply the interpolation polynomials for the possible first-pass tuples, and write every exponent \(z\in\mathbb Z,\ |z|\le C m\), as \(z=bq+s,\ 0\le s<b\). Replace the power of \(Z_i\) by \((Z_{k_i+b}/Z_{k_i})^q(Z_{k_i+s}/Z_{k_i})\) on surviving tuples. Clearing exponents in common over all summands costs \(O(m/b+1)\) at each of a fixed number of endpoints, with bounded additional exponents per interior position. Combining the fixed-\(b\) tests and normalizing on the numerical target gives length \(C m/b+C_b\) with \(C\) independent of \(b\).

### Why the change of direction is harmless

For a generator of \(\mathcal V_m\) and a particular expanded term of the preparation and test, insert numerical projections between every successive original mark. Before and after the test the extra waits are diagonal and their factors depend only on the numerical projection indices. Every nonzero projected composite beginning at 1 has, by §2, at least one simultaneous lift with \(|x|\le C'(m+C_b')\) and the allowed testing shifts. Thus for large \(m\) at fixed \(b\) the chosen interpolation box suffices. If any such lift is killed, the entire projected path coefficient is zero, because the test is a polynomial of **the numerical multipliers**, independent of how we justified its zero. There is no need to multiply projections belonging to different adapted eigenbases.

For surviving paths the test-start label \(x\) is in a fixed finite set at this \(b\). The corresponding energies are therefore finite in number. The original input energy, just before the preparation, lies a bounded number of mark edges from this finite set. By (V3) at length one and adjoint symmetry the set of those possible input energies is finite, independent of \(m\). An additional fixed heat polynomial at that position removes the nonconstant ones while preserving the unit. The result \(U_m\) kills \(\mathcal V_m\ominus1\) by projection stability. It does not kill 1 since the numerical target projections preserve the leading term and the inserted tests are normalized there. Inserting the extra powers adjacent to these projections leaves the ideal computation on 1 unchanged up to its prescribed scalar at each monomial.

At fixed \(b\) the number of genuine marks is bounded independently of \(m\). Thus \(U_m^*U_m1\in\mathcal V_m\) for large \(m\), and \(U_m^*U_m/\|U_m1\|^2\) acts as projection onto constants on that space. The limsup of minimum length divided by \(m\) is at most \(C/b\) for each \(b\), hence zero. The original measured columns of length \(m\) have all pair products on 1 in \(\mathcal V_{2m}\). The alternating-cut lower bound and the reversible nested packing proof of [chain-cut §§5 and 7](chain-cut.md) now apply. This proves Theorem V.

### A weakening to almost all angular orders

It suffices for Theorem V and (V3) that for every \(\epsilon>0\) there be an \(R(\epsilon)<\infty\) with the following property. At each reached energy one can select at most \(R(\epsilon)\) labels containing **all** adapted labels for directions outside a fraction \(\epsilon\) of the ball. Exceptional directions may depend on the energy. This still bounds multiplicity, using any one tolerance below one. For (V3) remove the two exceptional sets of the endpoints with tolerance \(1/8\) each. In (V4) assign the checkpoints positive tolerances \(\epsilon_j=c(1+j)^{-2}\), starting at \(j=0\), with sum below \(1/4\). Remove their exceptional sets. Then discard strips as there, now allowing
\[
           |u_j-u_{j-1}|\le C'j^2 R(\epsilon_{j-1})R(\epsilon_j).
\]
The enlarged bounds are still fixed at the first \(d\) positions and finite throughout every fixed-\(b\) test. The coefficient independent of \(b\) in the interpolation degree uses only those first positions. All proofs therefore remain valid. Uniform multiplicity alone is not the same as this concentration of leading labels.

## 4. A strictly weaker arithmetic hypothesis for both sharp placements

It suffices that all labels at each energy be identified by a **coarser** finite affine group action on \(\mathbb R^d\), without assuming that the group preserves \(Q\) or the whole integer lattice. Then (V2) holds. Apply the coned barycentric folding map of [QS](quantized.md) to the real action about its common fixed point. Only the integer inputs are counted for occupancy, so a bounded number of pieces of bounded Euclidean diameter still contains a bounded number of labels. By (V3) at length one, each nonzero block has some nearby pair, and their folded images are the same as those of any representatives at the two energies. Thus the grid has dimension \(d\), giving the sharp directed upper bound as well. Theorem V, rather than an equivariant path lift, supplies the one-step lower bound.

Here is a concrete sufficient matrix test. Write \(S=\sum_\alpha c_\alpha S_\alpha\) with rational symmetric matrices and rationally independent real numbers \(c_\alpha\). Suppose the rational span of the \(S_\alpha\)'s contains \(b_i b_i^{\mathsf T}\) for a basis of rational column vectors \(b_1,\ldots,b_d\). For \(M=m-h/4\), the energy determines every \(M^{\mathsf T}S_\alpha M\) by independence of the \(c_\alpha\)'s and the common shift constant. Hence it determines
\[
                      (|b_i^{\mathsf T}M|)_{i=1}^d .
\]
These coordinates themselves give a folded Lipschitz grid by taking floors. Every energy fiber has size at most \(2^d\). Also \(v^{\mathsf T}Sv\ne0\) for nonzero rational \(v\), since a vanishing would force every \(b_i^{\mathsf T}v=0\). Thus both sharp conclusions apply without any separate nonsingularity hypothesis.

For example take \(d=3,\ h=0\) and a positive definite tridiagonal \(S\) with its three diagonal and two neighboring off-diagonal entries rationally independent. The matrix test holds. Any lattice affine map preserving \(Q\) fixes zero by positivity and fixes each of the three coordinate squares by rational independence. The two nonzero cross terms force the three signs to agree. Yet \((1,0,1)\) and \((1,0,-1)\) have the same energy and are not related by \(\pm I\). Thus the old arithmetic condition fails even on the full spectrum for a flat torus with these quadratic energies and all frequencies reached. This example separates the sufficient tests, not the underlying flat-torus placement results.

## 5. Bounded multiplicity excludes rational skew symmetries, including singular drift

Here is the singular and shifted extension of the rational-isometry test in [lattice §1](lattice.md). It concerns only **actual** multiplicity and uses neither (V2) nor (QL5). Suppose the reached multiplicities are uniformly bounded. Then
\[
       D\in M_d(\mathbb Q),\quad D^{\mathsf T}S+SD=0
                           \quad\Longrightarrow\quad D=0 .      \tag{V5}
\]
In particular every rational isometry of \(S\) squares to the identity: use \(D=A-A^{-1}\) for \(A^{\mathsf T}SA=S\) with \(A\) invertible. The entire rational isometry group is then abelian of exponent two, simultaneously diagonalizable over \(\mathbb Q\) and of order at most \(2^d\).

**Proof.** Suppose \(D\ne0\) and clear its denominator. The Cayley matrices
\[
                         R(t)=(I+tD)(I-tD)^{-1}
\]
preserve \(S\) for all sufficiently small rational \(t\). Work in the cone generated by the \(d\) independent leading labels of QL §4.1. Let \(\mathcal L\) be their integer span and choose \(N\) with \(N\mathbb Z^d\subset 4\mathcal L\). Take an interior real vector \(v\) with \(Dv\ne0\). Arbitrarily many distinct small positive parameters \(t_j=N/l_j\) with \((l_j,N)=1\) give pairwise distinct \(R(t_j)v\) in the interior, by the nonzero derivative at zero. Each \(R(t_j)-I\) is \(N\) times a rational matrix with denominators coprime to \(N\): use \(\det(l_j I-ND)\equiv l_j^d\bmod N\).

For any such finite list take a common denominator \(B\) of the matrices \((R(t_j)-I)/N\), coprime to \(N\). By the Chinese remainder theorem there are arbitrarily large integer vectors \(w\) satisfying \(w\equiv-h\bmod N,\ w\equiv0\bmod B\) and approaching the direction of \(v\), by rounding a ray to this fixed coset of \(NB\mathbb Z^d\). All \(R(t_j)w\) are integral and congruent to \(-h\bmod N\). Thus
\[
                        m_j=\frac{R(t_j)w+h}{4}
\]
belong to \(\mathcal L\), lie in the positive cone for sufficiently large \(w\), and are distinct. They are nonnegative integer combinations of the given basis labels. All \(Q(m_j)\) agree by completing the square. The simultaneous leading semigroup of QL §4.1 realizes these labels by independent vectors of that single reached energy. The list length was arbitrary, proving (V5).

In the angular coordinates of [RA7](review-PA.md), the actual monodromy group is a subgroup of this rational group. Consequently under bounded reached multiplicity its rational character blocks are all sign characters. In every block of character multiplicity at least two, the products of any two components are invariant quadratics. The same rank and square-factor argument as in QF forces all these components to be locally linear in momenta. Components belonging to trivial characters are linear by RA7 as well. If no nontrivial character has multiplicity one, all components are locally linear and the metric is flat. This last criterion is conditional on the character decomposition; (V5) alone does not remove isolated nontrivial sign characters.

## 6. Removing both supplementary assumptions on the action matrix

**Strengthening of Theorem V and QT.** Neither nonsingularity nor rational anisotropy of \(S\) is needed in Theorem V, including the almost-all-orders version of §3. In particular (QL5) suffices for the earlier QT with either condition removed. The key difference from an abstract quadratic list is that the visible labels obey extra estimates from spatial Killing fields.

Use the elementary abelian group of §5, available since each of the hypotheses just stated bounds the actual multiplicities. Take rational action coordinates adapted to its sign-character decomposition, transforming the label vectors by the same basis change. Write \(V_L\) for the direct sum of all repeated sign blocks and the trivial block. The remaining blocks have one coordinate each. Cross terms of \(S\) between distinct characters vanish.

**Linear coordinate estimate.** For every coordinate on \(V_L\), expressed as \(b\cdot I\) in the original units, there is a uniform bound
\[
                 |b\cdot m|\le C\sqrt{\lambda},
                     \qquad m\in\mathcal M_\lambda .            \tag{V6}
\]
Indeed the quadratic \((b\cdot I)^2\) is a global analytic contravariant tensor \(T\) on the compact analytic cover by RA7. On a regular patch of full angular projection it is \(X\otimes X\) for the local Killing field of the linear action from §5. Take the scalar differential operator
\[
                              D=-\operatorname{div}(T\,d).
\]
On the patch it equals \(-X^2\) since \(X\) is divergence free. Thus its commutator with the Laplacian vanishes there, and everywhere by analyticity of the differential coefficients. On the whole energy-\(\lambda\) eigenspace of the cover it is self-adjoint, and its eigenvalues have absolute value at most \(C\lambda\) by integration by parts and the uniform norm of \(T\). It is unnecessary here that \(D\) preserve the smaller reached space.

At fixed action the operator is \(-(b\cdot\partial_\theta)^2\) in the regular projected angular patch: the linear Hamiltonian translates the angles by this constant vector. The identity holds near the fixed action of QL, since the local square-factor argument applies at every full-projection regular point. If the linear action vanishes at the particular covector, choose its local analytic square root first at a nearby nonvanishing momentum over the same base open set, then continue on the local chart. Apply the annihilating polynomial of \(D\) on the whole eigenenergy to a reached eigenfunction. On its rational angular pullback the leading coefficient is multiplied by this polynomial evaluated at \((b\cdot m)^2\), because angular differentiation never raises order. It vanishes, proving (V6).

**Where interpolation can fail.** Let \(W\) be the minimum-dimensional maximizer of the rational defect for \(S\) in [the interpolation proof](review-selector.md). Then \(W\) is totally isotropic and
\[
                              W\subset V_L .                     \tag{V7}
\]
For a singleton sign coordinate \(i\), the row \(S(e_i,\cdot)\) in the adapted rational basis is a nonzero real multiple of the rational coordinate functional. It is nonzero since the rational radical of \(S\) vanishes. If its restriction to \(W\) were nonzero, intersecting \(W\) with that coordinate kernel would drop dimension by one and decrease the rational rank of the restricted rows by at least one. The defect could not decrease, contrary to minimality. Apply this to each nontrivial singleton coordinate.

For the interpolation in §3 now use the basis of \(W^\perp\) in the rational lattice test rather than all coordinates. The spanning initial shifts still supply its character exponentials by fixed integral combinations. The defect argument and the same translated-subtorus count in [review-selector §1](review-selector.md) give the linear degree bound uniformly in the target. For a fixed \(b\) and initial tuple, the surviving labels lie in a fixed coset \(x_*+W\), if any. On this coset \(Q(x)=O(1+|x|)\) since \(S(W,W)=0\). But \(x\) is a **visible** label at the testing position. By (V7) its non-linear-block coordinates are fixed, and by (V6) its other coordinates are \(O(\sqrt{Q(x)})\). Consequently \(|x|\le C(1+\sqrt{|x|})\) there. Only finitely many such labels remain, just as needed in the fixed-\(b\) argument. This proves the strengthening.

## 7. Sharp placements with unbounded multiplicity by splitting the continuum energies

There is another case where the numerical multiplicities need not be bounded at all. Work with the monodromy group \(\Gamma\) of [RA7](review-PA.md), including the finite reached quotient as explained in [lattice §1](lattice.md). Thus its invariant quadratic tensors preserve that quotient. Suppose

1. \(\Gamma\) is elementary abelian of exponent at most two.
2. In a rational basis adapted to its characters, the diagonal entries of \(S\) on the **nontrivial singleton** characters are linearly independent over \(\mathbb Q\), with no requirement on the rest of \(S\).

Independence here is unchanged by rescaling individual character basis vectors by nonzero rational numbers. The second condition is vacuous for no such characters and automatic for one. Under **bounded reached multiplicity** it is automatic also for two: rational proportionality of their nonzero entries would give a nonzero rational skew matrix supported on the two coordinates, contrary to (V5).

**Theorem J.** Under these two conditions the directed and reversible dimensions in QS and QT are exactly \(d,d+1\), respectively, with the same concentration assumptions and even for singular \(S\). The one-time statement uses only the original heat step and the observed marks. The extra continuum projections below are bookkeeping devices.

### 7.1. Joint blocks and the grid

For each pair of coordinates **in a common block of \(V_L\)**, the quadratic \(I_i I_j\) is a global invariant tensor. Use the divergence operators of §6 for these symmetric products. On the regular patch they are \(-X_i X_j\), since the \(X_i\)'s are commuting local Killing fields. Their mutual commutators and commutators with \(L\) vanish globally by analyticity. They preserve the reached eigenspaces because the tensors are invariant under the finite quotient group and the reached system is its invariant subspace. Equivalently one may form the splitting group over the field invariant under the finite quotient: the frequency roots come from the measured jets and the actions from their amplitudes in the measured coordinates, so their invariant polynomials are invariant under its lifts. This is the convention of lattice §1. All operators are real and self-adjoint on each finite-dimensional eigenspace.

Split each reached energy into simultaneous blocks of these commuting operators. Write \(m_i\) for the label in adapted coordinates, a fixed rational linear transform of the integral labels in the original coordinates. The leading-term argument in (V6) shows that the eigenvalues of the joint operators are exactly \(m_i m_j\) there. Moreover **projection to a joint block cannot raise order**: first project to the numerical energy by QL, then interpolate the commuting operators on the finite joint spectrum there. Their restrictions to the patch are constant-coefficient angular derivatives and never raise the rational leading order. The argument is for the original continuum and requires no observation of these operators.

The drift \(h\) transforms as a label and its components on \(V_L\) vanish. Indeed in the projected angular coordinates the metric is invariant under every local translation from \(V_L\), since its generator is Killing. The directional derivative of the determinant of its inverse is zero. Its nonzero leading angular term therefore has zero corresponding frequency. Consequently \(Q\) on the \(V_L\) variables is determined by the measured-in-the-proof joint products \(m_i m_j\). There are no cross terms between characters. From the remaining scalar value of \(Q\), the rational independence assumption in condition 2 determines every singleton square \((m_i-h_i/4)^2\), since the arguments are rational and the drift constant is common.

Thus possible labels at any joint block lie in one orbit of the finite group of independent block sign changes about \(h/4\). These are rational affine maps preserving \(Q\), although they need not preserve the original integer lattice. Their orbits have bounded size. Complex filtration elimination within a block bounds its dimension by this same constant. Applying (V1) to joint projections and the two adjoint entries gives a pair at bounded distance for every nonzero block transition. All representatives of the first orbit admit a representative of the second at bounded distance by applying the same element of the finite group. The union of the transformed lattices is contained in a fixed denominator lattice \(\mathcal L'=N^{-1}\mathbb Z^d\). Its bounded sets are finite. The folded grid of §4 now gives dimension \(d\) and bounded displacement for any real orthonormal bases of the joint blocks. This proves both upper bounds by the constructions used in QS.

### 7.2. Why the one-time argument still uses only numerical multipliers

Given any nonzero composite with projections to numerical energies, expand those projections as sums of joint-block projections. Some joint composite is nonzero. Each such path can be lifted with uniformly bounded increments in \(\mathcal L'\), starting at any representative of its first joint orbit. In particular paths beginning at the constant can start at zero. Heat multipliers remain exactly \(e^{-tQ(x)}\) on the chosen lifted labels. This gives the finite shift set needed for [the algebraic selector](review-selector.md); the test variables are functions only of the numerical energies, so no auxiliary projection is inserted into the observed lists.

There is one issue in applying the selector at unbounded numerical multiplicity. A single numerical energy need not have only boundedly many numerical neighbors. Here are the required changes.

* Use cyclic windows \(\mathcal V_m\) as in §3. A projected path from 1 with \(m\) marks can use only joint labels in a box of size \(O(m)\) by lifting from zero. Each window is therefore finite. The masks of [review-selector §§3–4](review-selector.md) use only bounded individual increments in the denominator lattice, and the target energies supplied by the additive leading exponents of QL. The torus interpolation supplies a residual coset \(x_*+W\) as in §6. Its labels are now **representatives**, possibly finite-group translates of visible labels. The bound (V6) persists on these representatives since the block signs act by signs on the linear coordinates about zero. The proof of (V7) is unchanged. Thus the surviving representatives are bounded. Bounded reverse displacement through the fixed preparation gives finitely many possible original input energies. No numerical degree bound is used at this stage.
* For the implementation on 1, take the fixed initial template and subsequent steering blocks in [review-selector §3](review-selector.md). Choose the \(d\) independent gradient factors with leading labels \(\tau_i\) of QL. A bounded number of original marks gives a fixed finite possible displacement set for each factor and for its partial differential lists. On any joint path of the ideal calculation with the prescribed numerical projections, the linear identities (S1)–(S5) apply with \(D_i=\Delta=0\). In particular, after the fixed template, at the current target \(p'\) the actual energy of any possible intermediate displacement \(w\) is
\[
                  Q(p')+2(p')^{\mathsf T} S P\bar w
                                  + 2 k(\bar w)+Q(w)
\]
in the notation of that proof. Here \(\bar w\) is the class modulo the rational radical, which is zero as a subspace, and \(P,k\) range over fixed finite lists. Each partial joint path extends the previous lift by bounded displacements. Thus the intermediate energies to interpolate at each operation have uniformly bounded cardinality, including before the new target projection succeeds. This justifies bounded step cost for each gradient expression on 1. It is enough to expand nonzero ideal paths since each nonzero intermediate joint component is reached by such a path. The initial template has finite cost by finite propagation from 1. The same argument applies to every path of the expanded positive-step implementation when using masks, without requiring intermediate numerical test success off the constant.
* For independent columns use the same fixed template and follow it by arbitrary blocks of \(L_0\) copies of the word of leading label \(\rho\), then a chosen \(f_i\) of leading label \(\tau_i\), as in [chain-cut §8.3](chain-cut.md). The same numerical bound holds for every number of such blocks. The determinant of the \(d\) vectors \(L_0\rho+\tau_i\) is nonzero at \(L_0=0\), so choose \(L_0\) large as required by steering and outside the finitely many roots. Projection to the current leading energy preserves its leading exponent by QL. Fixed-order products indexed by the counts of these blocks therefore give \(\gtrsim m^d\) independent columns at linear cost, using only numerical interpolation.

The masks and the repeated blocks give selectors of length \(O(\sqrt m)\) by [review-selector §§3–4](review-selector.md), with support on the unit inside \(\mathcal V_m\) after the adjoint composition for large \(m\). The cut and packing arguments used in §3 prove the two lower bounds. This completes Theorem J.

## 8. One angular coverage tolerance suffices

In the almost-all-orders weakening in §3 it actually suffices to have the indicated finite label bound at **one fixed tolerance strictly below \(1/(2d+1)\)**. The two-energy proof of (V3) still works. For the lower proof one need only keep \(2d+1\) checkpoints including the starting label: the first \(d\) positions and just the final position of each of the \(d\) length-\(b\) runs. For any proposed path discard the corresponding exceptional angular sets, which together have relative volume strictly below one. Apply the strip argument on what remains, allowing a fixed step bound at the first \(d\) intervals and a bound \(O(b)\) at the last \(d\). The starting-label bound is unchanged up to constants. There is no demand on the labels at intermediate positions within a run.

The target relations on this reduced list still include
\[
                     Z_{k_i+b}/Z_{k_i}=Z_i^b .
\]
In compressing \(Z_i^{bq+s}\) use \((Z_{k_i+b}/Z_{k_i})^q Z_i^s\), \(0\le s<b\). The remainder now costs \(O(b)\) on the initial positions, which is absorbed into the fixed-\(b\) cost. The boundedness of surviving labels proved in §6 uses only bounded actual multiplicities and the linear-coordinate estimate, not the number of labels over the discarded directions. Hence the conclusions of Theorem V, with no further matrix hypotheses, persist under this single-tolerance condition.

## 9. A geometric alternative to the remaining arithmetic

Suppose \(\Gamma\) is elementary abelian, with the quotient convention of §7. For a nontrivial singleton coordinate \(I_i\), let \(T_i\) be the global tensor of \(I_i^2\) and \(D_i=-\operatorname{div}(T_i\,d)\). Declare such a coordinate resolved if \(D_i\) preserves the finite reached spectral sums \(\mathcal W\). Then **Theorem J needs rational independence only among the diagonal coefficients of the unresolved singleton coordinates**. In particular, no arithmetic condition on the entries of \(S\) is needed if at most one singleton coordinate remains unresolved.

Here is a direct geometric criterion for resolution. If the divergence of the skew part of \(T_i\operatorname{Ric}\) vanishes, where Ricci indices are raised or lowered by the metric, then \(D_i\) commutes with the scalar Laplacian by [Duval and Valent, (3.14)–(3.16)](https://arxiv.org/pdf/math-ph/0412059#page=22). The formula there acts on half-densities, identified with functions by the parallel Riemannian half-density; the kinetic energy differs by a fixed scalar from the Laplacian convention here. It suffices in particular for the two self-adjoint endomorphisms to commute pointwise. This includes the Einstein case. Commutation with \(L\), together with invariance under the finite quotient, implies preservation of \(\mathcal W\), since each reached eigenspace is the full invariant part at its energy. No pairwise quantum commutation hypothesis on different \(D_i\)'s is needed.

### Simultaneous diagonalization by the one angular order

Consider any invariant quadratic form \(I^{\mathsf T} B I\), with associated divergence operator \(D_B\), where \(B\) is its constant symmetric matrix in the original canonical angular basis. Exactly as in QL2–QL4, for the Hamiltonian \(I^{\mathsf T}BI/2\) the bracket on positional functions gives the corresponding gradient pairing. In the projected angles its contravariant tensor has rational entries with constant leading matrix \(B\) and only lower order corrections. Indeed the same fixed functions and invertible leading derivative matrix as in QL apply, replacing \(SI\) by \(BI\) in the velocity derivative. Use the **original** metric volume for divergence, so its logarithmic derivative still involves \(h\) from QL. Thus \(D_B\) cannot raise the order of a rational pullback and its leading multiplier is
\[
                        Q_B(m)=m^{\mathsf T}Bm-\tfrac12 h^{\mathsf T}Bm.
\]

Assume \(D_B\mathcal W\subset\mathcal W\). At any fixed good direction take the union of the complex orthonormal adapted bases in every numerical eigenspace. The leading exponents are all distinct by QL. Each image of an adapted vector under \(D_B\) is a **finite** sum in this basis; no entry of strictly larger order can occur. Self-adjointness on smooth test functions excludes entries of strictly smaller order too, by considering the transposed entry. The basis diagonalizes every such operator simultaneously, with the stated leading multiplier. No well-ordering of the union of leading exponents is required.

For a resolved singleton this multiplier is \(m_i^2-h_i m_i/2\) in adapted coordinates, hence determines \((m_i-h_i/4)^2\). Add these operators to the joint blocks in §7. Numerical interpolation of joint projections still cannot raise order. The remaining independent singleton coefficients determine their individual shifted squares by subtraction from \(Q\). The same finite sign group, grid and one-time lifts now prove the assertion. In (V7) every singleton row, resolved or not, still annihilates \(W\), so the earlier bound on the residual coset remains valid.

A useful converse for this criterion is that for an invariant quadratic tensor, preservation of the finite reached spectral sums implies commutation with \(L\) on those sums by this triangular argument. On a regular quotient patch the commutator then vanishes as a differential operator: invariant eigenfunctions span the smooth invariant functions in the smooth topology by elliptic spectral expansion, and arbitrary local jets are obtained by lifting a compactly supported test on the regular quotient. Analytic continuation extends the identity. Thus a nonzero scalar differential-operator commutator is an actual obstruction to this particular joint-operator argument, although it does not itself disprove a placement.

The unresolved cases include unrestricted arithmetic with large degenerate energies and non-elementary monodromy, or several arithmetically dependent singleton coordinates without compatible commuting divergence operators. The proofs do not infer finite spectral locality simply from the list in QL1.
