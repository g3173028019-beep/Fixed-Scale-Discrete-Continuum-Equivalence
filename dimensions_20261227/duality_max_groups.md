# Compact Lie groups at one fixed heat step

27 December 2026. The discrete comparison uses the complete spectral cutoff of a reversible probability chain on countably many positive atoms, bounded representatives, a unit-preserving band isometry and all strictly positive-gap stationary words. All observations use a single fixed positive heat step. This note extends the [flat frequency filters](duality_max_quotients.md) to full Peter–Weyl blocks, including every matrix coefficient within those blocks.

## 1. Results

Let \(G_0\) be a compact connected Lie group with a bi-invariant Riemannian metric, probability Haar volume and a complete finite heat band at time \(\tau>0\). Use its full real band, including constants. The complexified band consists of matrix coefficient spaces of a finite list of irreducible unitary representations. Let \(N\) be the intersection of their kernels and put
\[
                G=G_0/N,\qquad d=\dim G,\qquad d\ge1.
\]
The group \(G\) has the quotient bi-invariant metric. The number \(d\) is the dimension seen by the observed representations, possibly less than \(\dim G_0\). The notation \(G\) in this note denotes the effective group, whereas the finite symmetry group of a weight list will be denoted by \(F\).

**Theorem L.** For every such \(G_0\) the following conclusions hold.

1. The measured Gram ranks of propagated half words of length at most \(k\) with unit heat steps have two-sided order \((1+k)^d\). The observed matrix coefficients separate \(G\) and reach its whole \(L^2\).
2. On any countable reversible realization, a uniform support-graph ball bound \(C(1+R)^d L(1+R)\), \(L\ge1\) finite and nondecreasing, requires
\[
                             \sum_{j\ge0}1/L(2^j)<\infty.           \tag{1}
\]
In particular any bounded-jump realization on an \(a\)-separated subset of Euclidean \(n\)-space requires \(n\ge d+1\). The lower result only needs agreement on the observed arguments, with no hypothesis of spectral completeness or operator positivity on the discrete complement.
3. Suppose \(G\) has a finite cover by a product of tori and simply connected groups of types \(A,B,D\), including the low-dimensional coincidences. Then (1) and \(n\ge d+1\) are also sufficient together. With no separate growth constraint, \(n\ge d+1\) is necessary and sufficient. The construction applies in particular to \(U(m)\), \(SU(m)\), \(SO(m)\), their connected finite covers and central quotients, and every compact connected group of dimension four. This upper result uses branching chains and makes no corresponding claim for the remaining simple types.

The essential lower-bound step is to make a radial heat word act on **scalar multipliers of entire coefficient spaces**. Restricting a row to the class functions alone would discard uncontrolled parts of it. Instead, a nested sum of pairs of observed matrix entries multiplies the convolution kernel by one character. The Weyl numerator then transforms this kernel calculation into the ordered Fourier calculation of Q3. The filters produced this way act on every matrix coefficient of each retained representation.

## 2. Harmonic analysis and the effective dimension

We spell out the representation facts being used. Standard sources for the input are [the compact Peter–Weyl and highest weight theorems, Theorems 1.6.9, 4.5.5 and 4.5.8 in these Princeton notes](https://web.math.princeton.edu/~shouwu/publications/Note23.pdf), and [Schlichtkrull, Trapa and Vogan, equation (2.7), for the quadratic Casimir eigenvalue](https://math.mit.edu/~dav/spheres.pdf#page=6). The Laplacian of a bi-invariant metric is the negative sum of squares of an orthonormal basis of invariant vector fields, and hence the corresponding positive quadratic Casimir. The torus center contributes its ordinary Fourier quadratic form.

Irreducible representations of \(G_0\) trivial on \(N\) are exactly those of \(G\). The quotient map preserves probability measure and the norm of gradients of lifted functions by the Riemannian submersion property. Equivalently the orthogonal vertical directions in the sum of squares act trivially on lifts. Thus the observed band descends to a complete band of \(G\) with the same heat multipliers. Conversely a qualifying coefficient space of \(G\) lifts into the original band. Heat, inner product and every observed multiplication on lifted functions are preserved. The direct sum of the observed representations on \(G\) is faithful by construction. Its matrix entries separate points, and their differentials span the cotangent space everywhere. Indeed an element of the Lie algebra in the kernel of the differential generates a one-parameter subgroup in the kernel of the representation. Faithfulness then gives zero kernel, also after translation to every point.

Write \(P\) for the character lattice of a maximal torus of \(G\), of rank \(l\), and \(P_+\) for its dominant weights. Put \(\rho\) equal to the half sum of positive roots, \(\mathfrak W\) the Weyl group and \(D\) the positive definite, time-scaled, Weyl-invariant dual metric on weights. Write \(Q(v)=D(v,v)\) and \(\|v\|_D^2=Q(v)\). The Peter–Weyl splitting and its heat action are
\[
   L^2(G)=\widehat{\bigoplus}_{\lambda\in P_+}\mathcal H_\lambda,
   \qquad \dim\mathcal H_\lambda=d_\lambda^2,\qquad
   K|_{\mathcal H_\lambda}=
          e^{Q(\rho)-Q(\lambda+\rho)} I=:b_\lambda I,              \tag{2}
\]
where \(d_\lambda\) is the representation dimension. Here and throughout the proof we complexify the real spaces. The observed list of representations \(\mathcal O\) includes duals. Let \(S\subset P\) be the union of their nonzero weights. This symmetric finite set generates \(P\), since otherwise its annihilator would contain a nonidentity element of the maximal torus acting trivially in all observed representations. For example the annihilator assertion follows from integer diagonal form in a lattice basis.

Use the formal exponentials \(e_p\) and the alternants \(A_p=\sum_{w\in\mathfrak W}\det(w)e_{wp}\). The Weyl character formula reads
\[
                 \chi_\lambda A_\rho=A_{\lambda+\rho}.             \tag{3}
\]
The shift \(\rho\) need not lie in \(P\). All the numerator frequencies lie in \(\rho+P\), since \(w\rho-\rho\) is in the root lattice. One can work throughout with coefficients on that translate, without assuming single-valued numerator functions on the original torus.

**Finite change of the highest weights.** If \(\mu\) occurs in \(\lambda\otimes\pi\), where \(\pi\) is observed, then
\[
             \mu+\rho=w(\lambda+\rho)+v
                  \quad\text{for some }w\in\mathfrak W,\
                         v\in S\cup\{0\}.                          \tag{4}
\]
Indeed expand the character product times \(A_\rho\). The strictly dominant frequency \(\mu+\rho\) occurs with coefficient the multiplicity of \(\mu\), because all the dominant shifted weights are regular and different Weyl orbits are disjoint. The other side is \(A_{\lambda+\rho}\chi_\pi\), proving (4). This gives the uniform bound
\[
                \|\mu-\lambda\|_D\le\max_{v\in S}\|v\|_D .         \tag{5}
\]
For dominant \(x,y\), \(\|x-y\|_D\le\|x-wy\|_D\), since successively reflecting a non-dominant orbit member across a violated simple wall weakly increases its pairing with \(x\) and brings it into the closed chamber. Termination follows, for instance, by testing against a strictly dominant point and using the finiteness of the orbit. This proves (5). The same argument works on the central torus coordinates, where the Weyl group acts trivially.

Let \(F_m\) be the span of ordinary products of at most \(m\) observed coefficients. A product is a coefficient of a tensor product, and conversely all coefficients of a tensor product are spanned by these products. Therefore \(F_m\) is a direct sum of whole spaces \(\mathcal H_\lambda\), precisely those occurring in tensor words of length at most \(m\). It is finite dimensional and \(KF_m=F_m\). The union is dense by the unital self-conjugate Stone–Weierstrass theorem and faithfulness. In particular every irreducible representation occurs in some tensor word by orthogonality.

Induction using \(KF_m=F_m\) shows that applying words of length at most \(m\) in \(M_fK\) to 1 spans exactly \(F_m\). The same holds for the propagated half words obtained by multiplying on the left by one more heat step. Since \(d\) real observed components are local coordinates somewhere, their distinct monomials of degree at most \(m\) are independent. This gives \(\dim F_m\ge\binom{m+d}{d}\). Conversely (5) bounds every occurring highest weight by \(O(1+m)\), so there are \(O((1+m)^l)\) of them. The Weyl dimension product for the positive roots gives \(d_\lambda=O((1+m)^{|\Phi^+|})\), where \(l+2|\Phi^+|=d\). This proves the first assertion of Theorem L.

## 3. Nested contractions turn radial words into scalar filters

For a central convolution operator \(T\) scalar \(t_\lambda\) on \(\mathcal H_\lambda\), use the kernel convention
\[
           T(x,y)=\sum_\lambda d_\lambda t_\lambda
                                      \chi_\lambda(xy^{-1}).
\]
We only use smoothing operators here, starting with \(K\). Their kernels are transformed by
\[
                         \mathcal J(T)
                     =\sum_\lambda d_\lambda t_\lambda A_{\lambda+\rho}.
\]
In particular the coefficient at \(\lambda+\rho\) is \(d_\lambda t_\lambda\). Let \(K_0 e_p=e^{-Q(p)} e_p\) on the shifted lattice. Then
\[
               \mathcal J(KT)=e^{Q(\rho)}K_0\mathcal J(T).           \tag{6}
\]
Take the real trigonometric polynomial on the maximal torus
\[
             f=\sum_{\pi\in\mathcal O}\chi_\pi-c_0
                         =\sum_{v\in S}c_v e_v,
\]
where \(c_0\) is the total multiplicity of the zero weight in the sum and \(c_v>0\) are the weight multiplicities. For a unitary matrix of \(\pi\), denote its entries by \(u^\pi_{ij}\). The transformation
\[
    \mathcal C(T)=\sum_{\pi\in\mathcal O}\sum_{i,j}
                  M_{u^\pi_{ij}}\,T\,M_{\overline{u^\pi_{ij}}}
                                      -c_0 T                        \tag{7}
\]
preserves central convolution. Indeed \(\sum_{i,j}u^\pi_{ij}(x)\overline{u^\pi_{ij}(y)}=\chi_\pi(xy^{-1})\). Thus it multiplies the kernel by the class function whose torus restriction is \(f\), and (3) gives
\[
                         \mathcal J(\mathcal C(T))=M_f\mathcal J(T).
                                                                    \tag{8}
\]
Equation (7) uses observed entries on both sides of the kernel. It requires no access to a full arbitrary product of the entries at one instant.

Fix a lattice basis of \(P\), put \(z(p)_i=e^{-2D(p,e_i)}\), and let \(F=\{g\in O(D):gS=S\}\). This finite group preserves \(P\) and contains the Weyl group. It need not preserve \(\rho+P\). Write \(\mathcal D=\{u-v:u,v\in S,\ u\ne v\}\).

**Lemma L1.** Fix any constant \(A>0\). For \(k\ge1\), every Laurent polynomial \(P_0\) of coordinate exponents bounded in magnitude by \(Ak^2\) gives a linear combination of \(O(k)\)-length words in observed \(M_u K\), diagonal on every full \(\mathcal H_\lambda\), with scalar there
\[
            b_\lambda^{N+1}
            \sum_{g\in F}H_k(g^{-1}p)\,P_0(z(g^{-1}p)),
                                  \qquad p=\lambda+\rho ,          \tag{9}
\]
where \(N=O(k)\) and the nonnegative \(H_k\) do not depend on \(P_0\). The value \(H_k(p)\) is strictly positive whenever \(|D(p,h)|>Ck\) for all \(h\in\mathcal D\), for a fixed constant \(C\).

**Proof.** Apply [Lemma Q3](duality_max_quotients.md) to \(K_0,M_f K_0\). Its calculation is valid on the translate \(\rho+P\), since the coefficients of a path use only
\[
                    Q(p+v)-Q(p)=2D(p,v)+Q(v).
\]
For clarity, the short insertion-time comparisons in Q3 force each ordered choice of weights to be a common \(g\in F\) applied to a repeated template. Its spatial endpoint is zero. Each \(g\) has equal template coefficient and the two-term and three-term comparisons impose all norms and pairings. The products of squared differences give the common nonnegative filter \(H_k\) away from the indicated hyperplanes, and shifting equal-length blocks produces the full exponent cube in linear cost. Nothing in that calculation assumed \(p\) was integral, even though the exponents to be synthesized are integral. The shifted support stays in \(\rho+P\). The final scalar in (9) is Weyl-invariant as a function of \(p\), by relabeling \(g\), hence it acts on an entire alternant by the same scalar as on its dominant frequency.

We explain exactly how the ordered radial calculation is implemented by positive-gap words on the group. The schedules of Q3 can be taken with every pair of consecutive insertions separated by at least **two** heat steps and with at least one heat step before the leftmost insertion. Increase the baseline spacing and endpoint reserves by two, which costs \(O(k)\) and only changes the common exponential factor in \(H_k\). Keep the common length \(N\). For each radial schedule, start at the central convolution \(T=K\). Process its \(N\) radial time steps and its insertions from the right using (6) and (7). At an intervening stretch of \(a\ge2\) steps between two consecutive radial insertions use \(K T K^{a-1}\) for \(K^a T\). This is allowed because the entire operator at this stage is central convolution. Each new application of (7) then inserts one observed entry on each side with positive separation from any inner entries. At the innermost stretch keep the initial \(K\) with its additional heat powers. At the outermost stretch of length \(a\ge1\) use \(T K^a\), providing the rightmost required positive step. The scalar subtraction in (7) just removes that pair of entries and cannot reduce the gaps. Every expanded term thus belongs to the span of actual \(M_u K\) words of length \(N+1\) by filling unused steps with \(K=M_1 K\).

The resulting radial expression equals the scheduled Fourier word on \(\mathcal J(K)\) times \(e^{NQ(\rho)}\). At the dominant frequency \(p=\lambda+\rho\) the input coefficient is \(d_\lambda b_\lambda\). Combining this with \(e^{-NQ(p)}e^{NQ(\rho)}=b_\lambda^N\) and dividing by \(d_\lambda\) gives exactly (9). These operations are identities on smooth kernels. For example all series after starting with \(K\) have rapidly decaying coefficients, since only finitely many changes and Gaussian factors occur in each word. \(\square\)

## 4. Moving an occupied representation to a regular one

Let \(\Pi_\lambda\) denote projection onto \(\mathcal H_\lambda\). For an observed \(\pi\) and any vector \(h\) one has
\[
   \sum_{i,j}\|\Pi_\mu M_{u^\pi_{ij}}h\|^2
              =\sum_\lambda\frac{d_\mu}{d_\lambda}
                      [\mu:\pi\otimes\lambda]\ \|\Pi_\lambda h\|^2 .
                                                                    \tag{10}
\]
Indeed the operator on the left as a quadratic form is \(\sum_{ij} M_{\bar u^\pi_{ij}}\Pi_\mu M_{u^\pi_{ij}}\), with kernel \(d_\mu\overline{\chi_\pi}\chi_\mu\) evaluated at \(xy^{-1}\). Its scalar on \(\mathcal H_\lambda\) is \(d_\mu[\lambda:\pi^*\otimes\mu]/d_\lambda\), which gives (10) by character orthogonality. This identity ensures there is no destructive interference from other occupied representations. If \(\Pi_\lambda h\ne0\) and \(\mu\) occurs in \(\pi\otimes\lambda\), applying it to \(Kh\) gives an observed entry with \(\Pi_\mu M_{u^\pi_{ij}}K h\ne0\).

Choose an integral strictly dominant weight \(\eta\) with \(D(\eta,h)\ne0\) for every \(h\in\mathcal D\). The open chamber minus finitely many hyperplanes contains such a weight by rational density and scaling, with the entire central directions unrestricted. By Section 2 its representation occurs in a fixed observed tensor word. The representation of highest weight \(\lambda+m\eta\) occurs in \(\lambda\otimes\eta^{\otimes m}\), as seen by tensoring highest weight vectors. Decomposing successively gives a path of at most \(C_0 m\) observed tensor transitions from \(\lambda\) to this weight. For a prescribed constant \(C>0\) some \(m\) with \(0\le m\le C_1 k\) satisfies
\[
                   |D(\lambda+\rho+m\eta,h)|>C k
                                  \qquad(h\in\mathcal D).          \tag{11}
\]
Indeed each \(h\) excludes at most \(1+2Ck/|D(\eta,h)|\) integers. By (10), from every vector with nonzero \(\lambda\)-component an actual word of length \(O(k)\) reaches a vector with nonzero \((\lambda+m\eta)\)-component. Its frequency displacement is at most a fixed constant times \(k\).

## 5. Uniform sparsity is forced below the next power

Let \(h_x\) be the reached row of a microscopic site as in [Q1](duality_max_quotients.md), now in \(L^2(G)\). Equation (5) of Q1 applies to the present observed functions, since its proof only uses positive-gap Gram matrices, boundedness and the adjoint identities. Write
\[
       \mathcal S_x=\{\lambda+\rho:\Pi_\lambda h_x\ne0\}
                           \subset\rho+P_+.
\]
We claim there are constants \(C_2,C_3\) such that if \(\mathcal S_x\) contains \(k\) members \(p_i\) separated in the sense
\[
                 \|gp_i-g'p_j\|_D>C_2 k
                            \quad(i\ne j,\ g,g'\in F),
\]
then
\[
                         |B_{\lceil C_3 k\rceil}(x)|
                             \ge k\binom{k+d}{d}.                  \tag{12}
\]

Let \(R\ge1\) bound the one-step weight displacement in (5). A ball of \(D\)-radius \(2R k\) lies in a coordinate cube of radius \(R'k\) for a fixed integer \(R'\). Use L1 with \(A=|F|(R'+1)\). From each \(p_i\) use Section 4 to obtain a word on \(h_x\) giving \(h_i\) with nonzero component at \(q_i=\lambda'_i+\rho\) satisfying (11). Take the margin \(C\) in (11) larger than the one in L1 and larger than \(4R\max_{v\in S}\|v\|_D\). Then for any nonidentity \(g\in F\), \(\|gq_i-q_i\|_D>4Rk\). Indeed pick \(v\in S\) with \(g^{-1}v\ne v\) and use \(|D(gq_i-q_i,v)|=|D(q_i,g^{-1}v-v)|\). Since each initial displacement was \(O(k)\), choose the separation constant \(C_2\) large enough to ensure that different \(Fq_i\) stay more than \(4R k\) apart too.

On the union of all cubes \(g^{-1}q_j+[-R'k,R'k]^l\) with **integer offsets**, \(g\in F\), interpolate a Laurent polynomial \(P_i\) equal to one at \(q_i\) and zero at all other points in the union, meaning evaluation at their \(z\)-tuples. This uses the proof of Q5. The evaluation matrix on one cube after column rescaling has entries \(e^{2D(a,b)}\) on its offsets. Strict positive definiteness holds independently of the real center. Multiply the cardinal or vanishing factors for at most \(|F|k\) cubes, giving coordinate degree at most \(|F|k(R'k+1)\) as required. This also addresses nonintegral \(\rho\). Indeed if \(p\in\rho+P_+\) has distance at most \(2Rk\) from \(q_j\), then \(g^{-1}(p-q_j)\in P\) has norm at most \(2Rk\), since \(g\) preserves \(P\). Thus its transformed point lies in the indicated translated cube even when \(g^{-1}\rho\) belongs to another translate.

Apply L1 to \(h_i\) with \(P_i\). On the union of the \(2Rk\)-balls about the \(q_j\) the resulting vector has exactly one nonzero block, at \(q_i\), because its own other orbit points and all the other tested orbits are separated as above. That block is a nonzero multiple of \(\Pi_{\lambda'_i}h_i\) by (11). Apply any \(k\) further observed letters and test the output on the union of the \(Rk\)-balls. By (5) the result in this region is exactly the vector obtained from that one nonzero block alone. The whole latter vector stays in the \(Rk\)-ball about its own center.

By [the polynomial shadow estimate CG](curvature_growth.md) the further words span dimension at least \(\binom{k+d}{d}\) on each of the nonzero blocks. Its hypotheses hold since the observed components contain \(d\) algebraically independent functions by their differential rank. In this application all initial and subsequent vectors have finite representation support and are analytic. For clarity, CG uses the inequality
\[
   \dim\left(\sum_{u\in\{1,f_1,\ldots,f_d\}} M_u K E\right)
                        \ge \binom{s+1+d}{d}
       \quad\text{when }\dim E=\binom{s+d}{d},\quad s\ge0 .
\]
For finite representation vectors one may embed \(K E\) in the vector space obtained by adjoining fractions in the \(d\) independent polynomial variables. No nonzero analytic vector is killed by a nonzero polynomial. Clearing denominators and taking distinct leading monomials reduces the estimate to the finite shadow inequality in Section 2 of CG. Neither cases of heat eigenvalue degeneracy nor the dimension of a single Peter–Weyl block require changes. The disjoint test regions now give (12) by the row-span implication.

Suppose the proposed uniform ball bound holds and (1) fails. There is a sequence \(j\to\infty\) with \(L(2^j)/2^j\to0\), since otherwise the reciprocal series would converge. Take one sufficiently large such \(j\), with \(k=\lfloor(2^j-2)/C_3\rfloor\). Then (12) contradicts the ball bound at every center if the separated family exists. A maximal separated family at this one \(k\) therefore has fewer than \(k\) members at every site, and its radius-\(C_2 k\) neighborhoods about all orbit points cover \(\mathcal S_x\). A translate of a fixed lattice has uniformly bounded counts in any prescribed finite-radius ball, regardless of the center. Thus
\[
                             |\mathcal S_x|\le T<\infty             \tag{13}
\]
uniformly over \(x\).

## 6. Counting the full dimensions of the occupied levels

Each row has constant coefficient one. By (13) a polynomial of degree at most \(T\) in \(K\) isolates that coefficient, even when some heat multipliers coincide. Thus \(1\in E_{B_T(x)}\) for every \(x\), in the notation of Q1. Consequently
\[
                         F_m\subseteq E_{B_{T+m}(x)}
                              \quad\text{for all }x,m .
\]
Let \(G_m=F_m\ominus F_{m-1}\), with \(F_{-1}=0\), and \(g_m=\dim G_m\). These are sums of whole coefficient spaces as established in Section 2. Each row has nonzero projection on at most \(T\) such levels. The \(G_m\)-projections of the rows in each \(B_{T+m}(x)\) have rank \(g_m\), so at least \(g_m\) different sites there must project nontrivially.

Count these incidences for \(x\in B_R(o)\) and \(0\le m\le R\). Each fixed site counted for \(m\) can occur for at most \(C(1+T+m)^d L(1+T+m)\) centers. Summing over levels gives
\[
       \frac{|B_{2R+T}(o)|}{|B_R(o)|}
          \ge\frac1{CT}
                  \sum_{m=0}^R\frac{g_m}{(1+T+m)^d L(1+T+m)} .
\]
The partial sums of \(g_m\) are at least \(\binom{m+d}{d}\). By summation by parts against the decreasing reciprocal denominator, the sum is at least the same sum with \(g_m\) replaced by \(\binom{m+d-1}{d-1}\). The latter diverges by grouping dyadic shells when (1) fails. Hence the ratio \(|B_{3R}(o)|/|B_R(o)|\) eventually exceeds \(3^{d+2}\) for all \(R\ge T\). Iteration and monotonicity give growth at least a constant times \(R^{d+2}\) for every sufficiently large radius, contrary to the preceding subsequence \(L(2^j)/2^j\to0\) at \(R=2^j-1\). This proves (1). The Euclidean exclusion follows by packing disjoint radius-\(a/2\) balls in a ball of radius linear in the graph radius. \(\square\)

## 7. Sharpness for branching chains of the classical groups

We prove the sufficient condition of [Theorem D](duality_max.md) with exactly \(d\) integer coordinates for the groups in part 3 of Theorem L. We use multiplicity-free branching for the compact unitary and orthogonal chains. The representation-theoretic input is [Molev, *Gelfand–Tsetlin bases for classical Lie algebras*, Theorem 2.1 and Section 4, especially (4.4) and (4.7)](https://arxiv.org/pdf/math/0211289). The orthogonal rule includes the half-integral weights of the spin groups. For the compact groups, orthogonal direct sums can be used at each restriction. The finite-dimensional branching multiplicities agree with those of the complexified Lie algebras because the subgroups are connected.

First work on the stated finite cover with its lifted metric. The coefficient space of a top representation is the tensor product of its left and right irreducible factors, dual to one another according to the action conventions. Retain the highest weight of the right top factor and, independently on the two sides, the whole list of lower highest weights along a multiplicity-free chain ending in a torus. This determines a line of matrix coefficients, since each final torus character is one dimensional and each intermediate restriction is multiplicity-free. Choose a normalized coefficient on each such line. These form a complex orthonormal eigenbasis.

For the factors of the finite cover use the following chains and coordinate counts.

* For a torus factor retain its ordinary signed frequency with one entry per dimension.
* For \(SU(m)\) use the chain \(SU(m)\supset U(m-1)\supset\cdots\supset U(1)\), where \(A\in U(m-1)\) embeds as \(\operatorname{diag}(A,\det(A)^{-1})\). The first restriction is also multiplicity-free. Indeed lift a top representation to \(U(m)\) with integral dominant highest weight \(\lambda\) and last coordinate zero. In its ordinary \(U(m-1)\) branching a summand of weight \(\mu\) has final circle exponent \(|\lambda|-|\mu|\), where vertical bars in this sentence mean the sum of coordinates. This follows by acting with the scalar center. Under the displayed embedding its weight becomes \(\mu-(|\lambda|-|\mu|)\mathbf1\), injective in \(\mu\) since summing the coordinates recovers \(|\mu|\). Thus the number of integer labels on the two-sided chain is
\[
                    (m-1)+2\sum_{j=1}^{m-1} j=m^2-1 .
\]
  The analogous direct chain for \(U(m)\) has \(m+2\sum_{j=1}^{m-1}j=m^2\).
* For \(\operatorname{Spin}(m)\) take the successive \(\operatorname{Spin}(j)\) restrictions through \(\operatorname{Spin}(2)\). Integer coordinates in each character lattice can be used, or the half-integer coordinates can be doubled. The count is
\[
               \lfloor m/2\rfloor+
                   2\sum_{j=2}^{m-1}\lfloor j/2\rfloor
                                  =m(m-1)/2 .
\]
  The \(SO(m)\) rule uses the integral subfamily.

The total number of coordinates on the product is \(d\). Passing to a central quotient just selects top representations whose kernel contains the finite central subgroup, since each central element acts as a scalar on each irreducible representation. The retained lines still form a complete eigenbasis on the quotient.

To prove bounded change, consider a nonzero matrix entry
\[
                           \langle u_j,u_p u_i\rangle ,
\]
where \(u_p\) is one of the finitely many observed coefficients. Under each indicated left or right subgroup the corresponding representation type of \(u_j\) must occur in the tensor product of the types of \(u_p\) and \(u_i\). Indeed matrix coefficient multiplication is equivariant, and the projection onto the required isotypic space has a nonzero component. The chain construction places each vector in its declared isotypic component for every intermediate subgroup. Applying (5) for that subgroup, with any fixed invariant positive form there, bounds the change from the label of \(u_i\) to that of \(u_j\) by a fixed constant. There are only finitely many subgroups and observed types. Hence all coordinates change by a uniformly bounded amount.

For a real eigenbasis one must group conjugates without spoiling these inequalities. On a fixed subgroup the highest weight of the conjugate is \(-w_0\lambda\), where \(w_0\) is the longest Weyl element, and on a torus it is \(-\lambda\). Thus conjugation acts on the full coordinate tuple by a fixed linear involution. It takes each coefficient line to its indicated line by the multiplicity-one property. Apply the finite-group folding map of Theorem D, Section 7.1, to the \(d\)-tuple, using the group generated by that involution. The map is homogeneous and piecewise linear with finitely many invertible pieces, invariant under the involution. Taking coordinatewise integer parts gives a nonnegative \(d\)-tuple of bounded multiplicity, with bounded changes on every previously bounded pair. Use a real orthonormal basis in the sum of each line and its conjugate, or the real form of a fixed line. Any nonzero real triple has a nonzero complex matrix entry among these choices, since the coefficient space is closed under conjugation. The folded label is the same on both conjugates. This verifies the real version of the hypothesis of Theorem D.

Theorems [D](duality_max.md), [E](duality_max_growth.md) and [F](duality_max_embedding.md) now give the claimed spatial realizations and full spectral cutoff. The same construction works for one fixed band across a compact interval of positive times. A compact connected Lie group of dimension four, or any of its positive-dimensional connected effective quotients, is covered by a torus or by \(SU(2)\) with at most one additional circle. Indeed its compact Lie algebra splits into its abelian center and compact simple ideals. A simple ideal of rank at least two has at least three positive roots and dimension at least eight, whereas rank one gives the three-dimensional compact simple algebra. The group receives the finite covering from its central torus and the simply connected compact factors. This proves all of Theorem L. \(\square\)

The use of the quotient by the common kernel is essential. For instance a low band may consist entirely of characters of the central torus of a larger nonabelian group. In that case the effective dimension is smaller than the original one. For a faithful band on \(U(2)\) it is four, including when the band does not separately present the individual factors of a torus times a three-sphere. The lower proof is carried out at one positive heat step and allows completely unrestricted invisible reversible dynamics.
