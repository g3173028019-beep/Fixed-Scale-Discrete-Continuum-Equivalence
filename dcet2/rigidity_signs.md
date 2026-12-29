# RS. Exact dimension pairs and the ambiguity of a band identification on sign quotients

This is a class where a finite positive-gap test recovers the smooth minimum even when the original band misses almost every point identification on the covering sphere. It also distinguishes recognizing the whole law up to a band isometry from verifying the **same** proposed isometry at every length. The latter can first fail arbitrarily late, even at a cutoff of harmonic degree three.

## 1. Family and answer

Fix \(r\ge2\), \(N=r+1\), the unit round \(S^r\subset\mathbb R^N\), and a subgroup \(G\) of the group \(A=\mathbb F_2^N\) of coordinate sign changes. Write \(\mathbf j=(1,\ldots,1)\) for the antipodal change. Use normalized volume, the heat step \(K=e^{-\tau\Delta}\) at any fixed \(\tau>0\), and every \(G\)-invariant spherical harmonic through degree \(\ell\ge2\) as the observed space \(V\), including the unit. The prescribed energy cutoff is \(\lambda_\ell\le\Lambda<\lambda_{\ell+1}\), where \(\lambda_k=k(k+r-1)\). The stationary law uses one band argument at each instant and positive integer waits.

Use dot-product orthogonality over \(\mathbb F_2\), Hamming weight \(|a|\), and
\[
  \mathcal P=\{a\in G^\perp:1\le |a|\le\ell\},\qquad
  W=\operatorname{span}_{\mathbb F_2}\mathcal P,\qquad H=W^\perp .
                                                               \tag{RS1}
\]
Only \(H\) is needed. It can strictly contain \(G\). Indeed invariant polynomial restrictions through degree \(\ell\) are spanned by
\[
   q^b m_a,\quad q_i=x_i^2,\quad m_a=\prod_{i:a_i=1}x_i,\qquad
   a\in\mathcal P\cup\{0\},\qquad 2|b|+|a|\le\ell ,
                                                               \tag{RS2}
\]
where \(b\) is a nonnegative integer multi-index. This follows by averaging monomials and using the harmonic decomposition of polynomials. Thus \(V\) is also the full \(H\)-invariant cutoff. On the conull set with no coordinate zero, the \(q_i,m_a\) distinguish exactly the \(H\)-orbits. In particular the reached algebra is the whole invariant algebra of \(S^r/H\).

**Theorem RS.** The set of possible dimension pairs for the full law is
\[
               n\ge r+1,\qquad d\ge d_{\min}.
\]
Here \(n\) counts Euclidean coordinates for a separated positive-mass reversible chain with bounded jumps and bounded band representatives at fixed spacing. The upper bound holds on the whole lattice with positive semidefinite transition. The [row argument in the independent review, Section 5](review_rigidity.md) extends the lower bound to unbounded representatives when every measured product is absolutely integrable. The smooth competitor is an ordinary closed connected unweighted manifold with its complete band. For \(r\ge3\), \(d_{\min}\) is given by the first applicable row.

| Subgroup \(H\) | \(d_{\min}\) |
|---|---|
| \(H\subseteq\langle\mathbf j\rangle\) | \(r\) |
| \(\dim H=1\), or \(\dim H=2\) and \(\mathbf j\in H\) | \(r+1\) |
| All other cases | \(r+2\) |

For \(r=2\) add two cases to the second row. These are the group of even sign changes, and \(H=A\) at \(\ell=2\). The other rows apply unchanged.

For the **smooth** conclusion a finite test suffices. Besides the unit, inner product, restricted step and full cutoff, require the third tensor at waits \((1,1)\) and the fourth tensors at waits \((1,1,1)\) and \((1,2,1)\). Every smooth realization passing these tests has exactly the full stationary law up to a possible change of the band isometry, described in Section 4. Thus the same \(d_{\min}\) holds for this finite protocol. The integer \(n_{\min}\) above is for the full record. No implication from these finitely many tensors to all discrete words is used.

For the unmarked conclusion [Propositions RA and RB](review_rigidity.md) reduce the measurements further. Two scalar contractions of the fourth tensors suffice per proposed identification. When \(\ell\ge4\) and the parities through weight \(\ell-2\) generate \(W\), the third tensor alone suffices. The test of a particular identification in Section 4 retains the full protocol.

The family is tested up to arbitrary orthogonal transformations of the observed space preserving the unit and step. One need not supply a sign code or a basis. At fixed step and energy normalization, the largest observed energy is at least \(2(r+1)\), from the squares, and \(\lambda_\ell\le\Lambda\). These give finite bounds on \(r,\ell\). Enumerate the finite sign groups in this range and test the finite tensors for a common orthogonal identification. In fact the first bound uses only the measured spectrum. If several candidates succeed their whole laws are isomorphic, by applying the smooth conclusion to the smooth realization of one candidate. Each candidate has such a realization by [RQ](rigidity.md). Their recovered regular dimensions agree, for instance by the gradient rank test in RQ. This is an exact recognition statement within the declared family.

## 2. The two minima for the full law

**Discrete dimension.** The coordinate squares alone give the affine simplex subrecord with \(N\) singleton parameters. Its lower bound \(n\ge r+1\) follows from [SF, Corollary SF1](../equivalence_20261227b/singular_filter.md). Indeed the \(q_i-1/N\) have energy \(\lambda_2\), \(r\) of the \(q_i\) are algebraically independent, and \((\Delta-\lambda_4)\) lowers each quadratic in them to an affine function. The lower bound uses no completeness of this subrecord as the entire band.

For the upper bound, the nested angular basis of [D, Section 7.2](../dimensions_20261227/duality_max.md) is a simultaneous eigenbasis for the coordinate signs. On the first circle take cosine and sine. At each further stage a homogeneous harmonic of degree \(h\) in the previous coordinates is multiplied by a linear combination of \(z^{m-h-2j}|x|^{2j}\) in the new coordinate \(z\) and the old squared radius, of one parity in \(z\). The successive harmonic degrees give \(r\) nonnegative integer labels with multiplicity at most two. A product with an observed harmonic changes each label by at most \(\ell\) by the successive angular integrals and polynomial degree. Retain the \(H\)-invariant basis members. On the quotient their products keep these bounds, and their heat kernel is the group average of the round heat kernel, continuous and strictly positive at the chosen time. The summable sup-norm heat tails of D are inherited by the subset. Thus the same real conditional construction of D applies directly on the compact quotient with the invariant cutoff. Only that construction's compact space, positive kernel, tail and label hypotheses are needed, as in [DS](../equivalence_20261227b/singular_simplex.md). In particular no unwanted noninvariant low eigenline is included.

**Smooth dimension.** By [Theorem RQ](rigidity.md) on the simply connected sphere, a candidate subgroup \(J\le H\) must satisfy
\[
            \{a\in J^\perp:1\le|a|\le\ell\}=\mathcal P .          \tag{RS3}
\]
These are precisely the groups with no extra invariant harmonic through the cutoff, by (RS2) and the nonzero harmonic \(m_a\) for each square-free parity. A free action on the sphere requires \(J\subseteq\langle\mathbf j\rangle\).

One useful consequence of the first two degrees is the following. Group the coordinate characters of \(J\) according to equality. A zero character stays zero on \(H\) by the degree-one test. Equal characters stay equal by the degree-two test. Consequently
\[
       \dim H\le\#\{\text{distinct nonzero coordinate characters of }J\}.   \tag{RS4}
\]
In particular \(J=H\) if \(\dim J\le1\), and also if \(\dim J=2\) and \(\mathbf j\in J\), since in that case all characters take value one on \(\mathbf j\) and there are only two such linear forms.

For \(r\ge3\), \(H^2(S^r;\mathbb Z)=0\). The circle criterion of RQ demands a homomorphism \(J\to O(2)\) sending each nonzero element except possibly \(\mathbf j\) to a nonidentity rotation. Since every element has order at most two, the required rotation is the half-turn. Two distinct required elements must sum to \(\mathbf j\), otherwise their product contradicts the requirement. Hence the possible groups \(J\) have rank at most one or rank two containing \(\mathbf j\). Conversely in the latter case map the two elements outside \(\langle\mathbf j\rangle\) to the half-turn and \(\mathbf j\) to the identity. In rank one a half-turn works for the generator. Equation (RS4) now proves the table, with the surface construction of RQ for the last line.

For \(r=2\) the only additional possibility for \(J\) comes from rank two without \(\mathbf j\). Rank three has a noncyclic stabilizer at every coordinate axis. In rank two a zero coordinate character also gives such a stabilizer. With all three characters nonzero, absence of \(\mathbf j\) implies the three are pairwise distinct, since two distinct nonzero characters in rank two can simultaneously be assigned value one. Thus \(J\) is the even sign group. It acts freely on the unit tangent circle bundle of \(S^2\). Each nonidentity rotation fixing an axis acts by a half-turn on the tangent plane there. In (RS3) its only nonzero invariant parity is \(111\). Enlargement to \(H=A\) is therefore possible exactly at degree two. This proves the two exceptions.

For example at fixed \(r=4\), let \(\ell=3\) and take the two-dimensional group with coordinate characters \(10,10,01,01,11\). The duplicated pairs and one triple across the blocks generate the orthogonal code, so \(H\) is this group. Every nontrivial stabilizer is cyclic, but all three nonidentity elements have fixed points. The global circle test fails and the dimension minima are \((5,6)\). In smooth dimension four, examples with minima \((3,4),(4,4),(5,4)\) are respectively \(S^2\) with the independent changes of two coordinates, \(S^3\) with one reflection, and \(S^4\) with the antipodal group, all at degree two.

## 3. From two fourth tensors to every smooth realization

The outer waits can be removed within the band by invertibility of the restricted step. Thus the stated observations give
\[
              \langle uv,w\rangle,\qquad
              \langle uv,K^j wz\rangle\quad(j=1,2)              \tag{RS5}
\]
for band arguments. The second expression includes tests against known band functions by taking one argument equal to one. For this proof identify the bands by the proposed unital isometry, writing \(Q_i,F_a\) for the images of \(q_i,m_a\) on a smooth competitor \(Y\). Use \(L\) for its nonnegative Laplacian, \(K_Y=e^{-\tau L}\). The polynomial constructions in the proof are tests on the smooth side, where the heat is injective.

**A spectral observation.** Suppose a residual \(v\) obtained from a product by subtracting known band components has spectral law \(\mu\) on the competitor. Its two measurements match an eigenvector at energy \(E\) of squared norm \(b\) in the reference law, so
\[
               \int e^{-j\tau z}\,d\mu=b e^{-j\tau E}\quad(j=1,2).
\]
Then \(y=\int d\mu\ge b\), by Cauchy–Schwarz. If \(b=0\), injectivity gives \(v=0\). Otherwise the probability measure proportional to \(e^{-\tau z}d\mu\) has mean of \(e^{-\tau z}\) equal to \(e^{-\tau E}\). Jensen gives mean energy at least \(E\), strictly above it unless \(\mu\) is on a single value. Removing the decreasing weight can only increase mean energy, by the covariance inequality for oppositely monotone functions. Consequently if
\[
                      \int z\,d\mu=c\,y+(E-c)b,\qquad c<E,       \tag{RS6}
\]
then \(y=b\) and \(Lv=Ev\). This argument works even with arbitrary multiplicity and with spectral mass below \(E\).

**Squares.** Take any centered linear combination \(f\) of the \(q_i\), of energy \(\lambda_2\). On the reference sphere \(f^2\) has components of degrees \(0,2,4\), with the degree-two part in the span of the centered \(q_i\) by sign symmetry. Subtract its constant and projection onto that span, on both sides. These are forced by (RS5). For an eigenfunction \(u\) of energy \(\lambda\),
\[
          \langle u^2,L u^2\rangle=4\int u^2|du|^2
                              =\tfrac43\lambda\int u^4
\]
by integration by parts. On subtracting the same two known orthogonal components this gives (RS6) with \(c=4\lambda_2/3<E=\lambda_4\). The remaining affine constant in (RS6) is fixed by the reference vector. Thus \(L\) acts on all these squares as on the sphere. Polarization and the linear terms give
\[
    LQ_i=2NQ_i-2,\qquad
    \Gamma(Q_i,Q_j)=4(\delta_{ij}Q_i-Q_iQ_j),\qquad
    \sum_i Q_i=1.                                                \tag{RS7}
\]
For instance the degree-lowering identity on the sphere is
\(\Delta(q_iq_j)=\lambda_4q_iq_j-2(q_i+q_j)-8\delta_{ij}q_i\).
Equation (RS7) implies \(0\le Q_i\le1\) everywhere.

**Square-free monomials.** For \(a\in\mathcal P\), set \(k=|a|\). On the sphere
\[
  \Delta(q_i m_a)=\lambda_{k+2}q_i m_a-(2+4a_i)m_a .
\]
Thus subtract \(c_i F_a\) from \(Q_iF_a\), with \(c_i=(2+4a_i)/(\lambda_{k+2}-\lambda_k)\). This is an orthogonal subtraction by (RS5). By the eigenfunction equation for \(F_a\), one integration by parts and (RS7) give
\[
 \langle Q_iF_a,L(Q_iF_a)\rangle
   =\lambda_k\|Q_iF_a\|^2+\int F_a^2\Gamma(Q_i,Q_i)
   =(\lambda_k-4)\|Q_iF_a\|^2+4\langle Q_iF_a,F_a\rangle .
\]
After the known subtraction this is (RS6) with \(c=\lambda_k-4<E=\lambda_{k+2}\). Therefore the reference product identity holds on \(Y\), yielding
\[
                    \Gamma(Q_i,F_a)=2(a_i-kQ_i)F_a .             \tag{RS8}
\]

**Taking all local signs.** At \(Q_i=0\), \(S=(\arcsin\sqrt{Q_i})^2\) is smooth near the point with \(|dS|^2=4S\), \(LS=-2\) on its zero set, by (RS7). The elementary tube argument of [RQ, Section 3](rigidity.md) gives a smooth hypersurface, squared normal distance and exactly two germs of a signed smooth root of \(Q_i\). Locally these are plus and minus the sine of a signed distance. Away from zero there are also two choices. Take the finite cover of all simultaneous root germs, choose a connected component \(C\), and let \(J\le A\) be its stabilizer. Then \(Y=C/J\), with free \(J\)-action and smooth signed roots \(Z_i\) on \(C\). The metric is the lifted one. Equations (RS7) give
\[
            \sum Z_i^2=1,\qquad
            \Gamma(Z_i,Z_j)=\delta_{ij}-Z_i Z_j,\qquad
            \Delta_C Z_i=r Z_i .
\]
The identities hold first off the zero hypersurfaces, then everywhere. Thus \(Z:C\to S^r\) is an onto Riemannian submersion intertwining Laplacians on all basic functions, by the coordinate chain rule. It pushes normalized volume to normalized round volume. The latter follows by annihilation of the round Laplacian on smooth functions. In particular the hypersurfaces with \(Z_i=0\) meet transversely whenever they meet.

By (RS8), \(F_a\) lifted to \(C\) vanishes when \(Z_i=0\) for any \(a_i=1\). In coordinates along the transverse hypersurfaces, repeated division by the coordinate, using the integral form of Taylor's formula, gives
\[
                            F_a=b\,m_a(Z)
\]
with \(b\) smooth globally. Equation (RS8) gives \(\Gamma(Z_i,b)=0\) for every \(i\) off the hypersurfaces, hence everywhere. Both \(F_a\) and \(m_a(Z)\) have energy \(\lambda_k\), so the product rule gives \(m_a(Z)\Delta_C b=0\). Thus \(b\) is constant by connectedness, and its value is \(s_a=\pm1\) by the norm and the volume identity.

Invariance of the lifted \(F_a\) forces \(J\le H\). Every \(J\)-invariant spherical harmonic through degree \(\ell\) pulls back and descends to a low eigenfunction on \(Y\). Their dimension is at least that of the observed band. By its completeness we get equality, precisely (RS3), and every band vector is one of these pullbacks. It remains to fix the action on all of (RS2). Multiply successively by \(Q_i\) while the degree stays within the cutoff. Each resulting product is already a band member, by the pullback description. Its inner products with the whole band are given by the third tensor in (RS5). Induction from the \(F_a\) and the unit shows that on \(C\) the proposed identification sends
\[
                 q^b m_a\longmapsto s_a\,q^b(Z)m_a(Z),\qquad s_0=1.    \tag{RS9}
\]
Changing the sign on each parity summand accordingly produces an isometry that reproduces all words. Indeed \(Z\) intertwines the entire heat on basic functions, preserves their products and their integral. The third tensor and two fourth tensors therefore force the entire **unmarked** law among smooth competitors. This proves the finite-protocol claim of RS.

## 4. Exact obstruction to keeping the same isometry

Let \(\mathbb F_2^{\mathcal P}\) have one coordinate for each nonzero observed parity. Define
\[
  R=\ker\left(\mathbb F_2^{\mathcal P}\longrightarrow A,\ e_a\mapsto a\right),
  \qquad R_m=\operatorname{span}\{v\in R: |v|\le m\}.
\]
For signs in (RS9) write \(s_a=(-1)^{t_a}\). For every \(m\ge4\) a smooth realization passing the finite test has **that same identification** correct through length \(m\), for all positive waits, exactly when \(t\perp R_m\). It is correct at all lengths exactly when \(t\perp R\), or equivalently the signs come from a single coordinate sign change. The equivalence follows by extending a linear form on \(W\) to \(A\). The answer is independent of the initial signed component since changing it adds precisely such a coordinate character.

In fact any word on fixed parity summands with nonzero total parity has zero expectation by sign invariance of spherical heat and volume. If the total parity is zero, its sign after (RS9) is given by the corresponding relation, repeated parities canceling in pairs. Conversely every relation has a nonzero test using its distinct \(m_a\), in any order and at any positive waits. To see this, for a monomial of arbitrary multi-index \(b\) one has
\[
     \Delta x^b=\lambda_{|b|}x^b-\sum_i b_i(b_i-1)x^{b-2e_i}.
\]
The heat of \(x^b\) is a nonnegative linear combination of these successively lowered monomials, with strictly positive coefficient on the original one. This follows by solving the triangular heat equations degree by degree. With total parity zero the final terms are even in every coordinate, and at least one has positive coefficient and positive integral. This proves both directions. If \(R_m\ne R\), any \(t\in R_m^\perp\setminus R^\perp\) changes the identification on an actual smooth realization while preserving every word through \(m\). A basis of relations suffices for the full test above order four. A basis of \(W\) drawn from the observed parities gives generating relations of length at most \(\dim W+1\), so this bound always suffices in addition to the initial test.

**Arbitrarily late first failure at degree three.** For \(h\ge4\) take the graph consisting of two \(h\)-cycles with matching rungs. Its \(3h\) edges index the coordinates, so \(r=3h-1\). Use the binary space spanned by its \(2h\) vertex stars as \(G^\perp\) and let \(\ell=3\). Its vectors are cuts. The only nonempty cuts of size at most three are stars. Indeed if both cycles are split, at least four horizontal edges cross. If just one splits, at least two horizontal edges and all differing rungs cross, leaving at most one differing rung. This isolates a single vertex or its complement. If neither splits a nontrivial cut has \(h\ge4\) edges.

The only nonzero relation among the \(2h\) stars is their total sum, because a sum vanishes exactly when the chosen vertices have no edges to their complement and the graph is connected. Thus changing a single star's sign preserves all positive-gap tensors through \(2h-1\), and fails at \(2h\) even with every gap one. The smooth unmarked minimum was already decided through four. Here \(\dim H=h+1\) and \((n_{\min},d_{\min})=(3h,3h+1)\). This is ambiguity of the identification on an otherwise recovered law. It does not give two inequivalent unmarked laws with the shorter data.
