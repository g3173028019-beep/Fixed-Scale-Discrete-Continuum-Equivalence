# Unbounded multiplicities, short spectral tests and positive frames

The number of energies one can reach is insufficient when large eigenspaces conceal many independent propagation channels. A replacement uses signed products of spectral projections and measured multiplications. It yields an exact finite-placement criterion whenever such short products give a resolution of the identity by positive operators of bounded rank. The decomposition may be redundant, with no orthogonality between the summands.

## 1. A test at every finite-rank input

Keep the hypotheses and definitions of [finite directed placement](realization.md), dropping the uniform multiplicity bound. Let \(\mathcal W_m\) be the real algebraic span of all products (RZ1) with at most \(m\) mark multiplications, allowing all initial and final energies. Each element has finite rank. These spaces are adjoint closed and \(\mathcal W_j\mathcal W_k\subset\mathcal W_{j+k}\) by orthogonality of spectral projections. Define
\[
     Q(m)=\sup_{0\ne A\in\mathcal W_m}
             \frac{\dim(\mathcal W_m A)}{(\operatorname{rank} A)^{3/2}} .
                                                                  \tag{F1}
\]
The numerator is the dimension of a space of operators. It is equivalently the dimension of the restrictions of \(\mathcal W_m\) to the range of \(A\).

Every stationary realization satisfying the concentration hypothesis in [§1](realization.md) obeys
\[
                 Q(m)\le V(4m+2).                                \tag{F2}
\]
Indeed \(\mathcal W_m A\subset\mathcal W_{2m}\) and the operators vanish on \((\operatorname{ran}A^*)^\perp\). Apply the [Hilbert–Schmidt compression argument (RS2)](review-realization.md) with \(E=\operatorname{ran}A^*\) in place of one eigenspace. The proof uses only that the operators vanish on \(E^\perp\), that a chosen unit vector in \(E\) can be prepared to arbitrary accuracy once at either end by cyclicity, and that each operator admits arbitrarily accurate signed lists of length at most \(2m+1\), beginning and ending in a positive step. The last assertion follows directly from membership in \(\mathcal W_{2m}\). More generally, for \(A\in\mathcal W_h\) of rank \(r>0\),
\[
           \dim(\mathcal W_m A)\le r^{3/2}V(2m+2h+2).              \tag{F3}
\]
Thus even a single test of rank one buried inside a large degeneracy supplies the full local propagation obstruction.

## 2. Sufficient spectral resolution

Assume there are fixed \(h,b<\infty\), \(c>0\), and a finite or countable family of positive operators \(B_v\) such that
\[
  \sum_v B_v=I,\qquad B_v\in\mathcal W_h,\qquad
  U_v=\operatorname{ran} B_v\subset P_{e(v)}H,\qquad
  1\le \dim U_v\le b,\qquad B_v\ge c\,P_{U_v}.                   \tag{F4}
\]
The sum is strong, \(H=L^2\), and \(P_{U_v}\) is orthogonal projection. There are finitely many summands per energy by the trace bound. Every bounded-multiplicity system has (F4) with \(h=0\). Existence here is a condition on the reconstructed continuum operators, with no proposed hidden coordinates.

**Theorem.** Under (F4) the following are equivalent.

* The intrinsic function \(Q(m)\) has a uniform polynomial bound.
* Some finite-dimensional separated placement with a common finite jump cap realizes all stationary mixed words with bounded marks and the concentration in [§1](realization.md).
* Some finite-dimensional placement realizes the complete directed band (C12).

On an infinite space let \(\rho=\limsup \log Q(m)/\log m\) when finite. Both minimum dimensions lie between \(\rho\) and \(C_*\rho\), with an absolute constant. Failure of the endpoint power bound \(Q(m)=O((1+m)^n)\) excludes \(n\).

**Proof.** The two necessary implications are as before, using (F2). For sufficiency put \(S_v=B_v^{1/2}\). By interpolation on the nonzero eigenvalues and at zero, \(S_v\in\mathcal W_{bh}\). On the finite-dimensional spaces \(U_v\) use the arrows
\[
             S_w M_i S_v:U_v\longrightarrow U_w
\]
of cost one, including the blank mark and retaining all nonzero arrows. Adjoints are present. From a fixed \(v\), every genuine composite of positive length at most \(m\), extended by zero off \(U_v\), belongs to \(\mathcal W_{(2bh+1)m} S_v\). Its range belongs to the terminal space. Include also \(S_v\) for length zero by writing \(S_v=P_{e(v)}S_v\).

The span \(R\) of these ranges has dimension at most \(b^{5/2} Q((2bh+1)m)\) for \(m\ge1\). Indeed a basis of the indicated operator space has at most \(b^{3/2}Q((2bh+1)m)\) members, each of rank at most \(b\). Every reached \(U_w\) meets \(R\) nontrivially, so \(\operatorname{tr}(P_R B_w)\ge c\). Summation gives at most \((\dim R)/c\) reached vertices, despite overlap of the spaces. The [linear weighted splitting lemma RS](review-realization.md) now gives orthonormal bases \(u_{v,j}\) of each \(U_v\) such that the graph of nonzero entries of these arrows has uniformly polynomial growth of exponent at most \(\rho\).

The continuous eigenfunctions \(\psi_{v,j}=S_vu_{v,j}\) form a Parseval frame by (F4). Their multiplication graph, including the blank, is precisely the preceding entry graph. This graph is connected. Indeed vectors in different components are orthogonal by the blank. The closed span of each component reduces every mark and heat step by the frame identity. All frame vectors at energy zero belong to one component by simplicity of the constant, and cyclicity forces this component to span \(H\). The grid embedding [used in the first theorem](realization.md) yields a bounded-fiber assignment to \(O(\rho)\) coordinates with bounded displacement on each edge.

It remains to implement a Parseval frame instead of an orthonormal basis. This step is needed since orthogonalizing a redundant family can destroy locality.

### Frame implementation

The upper argument applies to **any** real eigenfunction Parseval frame with finitely many labels per energy and such a bounded-fiber grid map, even without (F4). For an energy threshold \(T>\Lambda\) retain entire eigenspaces through \(T\) in the low part \(F\) with an ordinary orthonormal basis. Use all the high frame labels as the high part. Group the original grid into cubes of side greater than both the displacement bound and the largest coordinate of *any* original low label. This side is finite for each \(T\). The original low labels now lie in the origin cell. Shift all grouped high cells by the vector of ones, so even high labels formerly in the origin cell have a nonzero position. High-high interactions move by at most one cell, and any high neighbor of a low basis vector has radius at most two since that vector is a combination of original low labels. Use [the scalar carrier §10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) with fixed \(D=2\). All cell multiplicities are bounded for each fixed \(T\).

Let \(U:H\to \ell^2(F)\oplus\ell^2(\mathrm{high})\) be the analysis isometry of this hybrid frame. Replace each asymmetric transfer by \(U K_a M_i K_{s-a} U^*\), with \(a=s_0/2\). Its entries are the same eigenfunction integrals with the new labels. Products contract exactly since \(U^* U=I\). The scalar carrier cancellation in (C14)–(C15) is unchanged. For the blank the high block is now \(D_s G\), where \(D_s\) multiplies each frame label by its heat factor and \(G\) is the high frame Gram projection. These commute because distinct energies are orthogonal. The low-high blank terms vanish. The high blank terms may move between nearby cells.

In (C16) use as the low boundary all low basis indices interacting with at least one high frame label, and put each such index in \(J_x\) at every scalar position, along with the local high labels. These boundary energies tend uniformly to infinity with \(T\). Indeed the finitely many original frame labels below any fixed energy have only finitely many neighbors, by the bounded-fiber grid placement. For large \(T\) the measured band misses this boundary. Retain the sender factors \(\zeta_j=e^{-a E_j/2}\) of [§4](realization.md).

In (F4) each frame label has squared norm at least \(c\), so their number at energy \(e\) is at most \(\operatorname{rank}(P_e)/c\). Even for a general redundant frame we can obtain the required summability. Write each nonzero frame function as \(\psi_j=d_j\phi_j\), \(0<d_j\le1\), \(\|\phi_j\|_2=1\).

At each energy separately, express its identity as a positive combination of linearly independent matrices \(\phi_j\phi_j^*\) from the original frame directions. Starting with the coefficients \(d_j^2\), any linear dependence allows subtracting a multiple of it until a coefficient first reaches zero with all others nonnegative. Repeat to independence. Thus at most \(r_e(r_e+1)/2\) labels remain at multiplicity \(r_e\), with new frame functions rescaled along unchanged directions. Each has norm at most one. This thinning is done before the low-high split and never creates new edges. The retained labels satisfy (RZ4) with their multiplicities, since \(\sum_e r_e e^{-t e}<\infty\) for every \(t>0\) implies \(\sum_e r_e^2 e^{-t e}<\infty\), and normalized functions have the smoothing sup bound. Consequently the simple factors \(\zeta_j=e^{-a E_j/2}\) work universally, by the tail estimates of §4 with the union of the boundary and high labels in place of its radial tail.

The sign coordinates in the auxiliary construction remain independent and orthogonal. They carry abstract label coefficients and do not require orthogonality of the high *continuum* functions. Thus positivity, stochasticity, both band actions and the strict complement norm estimate follow from (C16)–(C18) as before. To check commutation explicitly, on the high coefficient space \(Q_s\) of (C16) has the form \(R D_{s-a}\) for a fixed map \(R\). The blank \(\mathsf L Q_t\) acts there by \(D_t G\). Hence \(Q_s\mathsf L Q_t\) on this space is \(R D_{s+t-a} G\), symmetric in \(s,t\). On the low part nothing changed and unused auxiliary directions are killed. This proves the theorem.

### Example and scope

On a square \(d\)-torus with the coordinate sine and cosine band, (F4) holds with \(b=2,c=1,h=2d\), regardless of shell multiplicities. In complex notation write \(Z_j\) for multiplication by the \(j\)-th coordinate character. On the energy shell \(e=|p|^2\) the projection
\[
                P_e Z_j^* P_{e+2p_j+1} Z_j P_e
\]
selects exactly the frequencies with \(j\)-th coordinate \(p_j\). Multiply these projections over \(j\) and add the conjugate projection for \(-p\), with only one term at zero. The result is a real projection in \(\mathcal W_{2d}\): expanding in the real marks cancels imaginary parts. These rank-two or rank-one projections sum to the identity. In dimension four the multiplicities are unbounded even by elementary counting, since a radius-\(R\) lattice ball contains order \(R^4\) vectors spread over at most \(1+R^2\) energies. Thus the hypothesis allows genuinely unbounded multiplicities.

There is a variant for arbitrary positive rank-one resolutions in \(\mathcal W_h\), with no common lower weight. Thin each energy to independent rank-one matrices as above. From each starting ray the domain of all propagated vectors at depth \(m\) has dimension at most \(Q((2h+1)m)\), by the proof above. Every reached ray lies in this domain, so the number of reached rays is bounded by \(q(q+1)/2\) for \(q=\lfloor Q((2h+1)m)\rfloor\), by independence of their matrices. This gives the same finite-placement equivalence and an upper dimension bound \(2C_*\rho\). For higher-rank summands, meeting a subspace need not imply containment.

## 3. Two energies per shell suffice to defeat the energy count

On \(S^d\), \(d\ge2\), use the smoothing perturbation of [§5](realization.md), now splitting each harmonic degree \(l\ge2\) into only **two** eigenspaces of dimensions \(\lfloor h_l/2\rfloor,\lceil h_l/2\rceil\), where \(h_l=\dim\mathcal H_l\). Give the two spaces distinct tiny perturbations constant on each. The same strictly positive kernel proof works, with \(A\) there chosen after fixing the spaces. Every sufficiently high eigenspace now has large multiplicity. The band, its heat action and the propagated spaces from the constant agree with the round comparison. Every coordinate changes the degree by at most one, so
\[
                        D(m)\le 2(2m+1).
\]
Nevertheless there is a choice of the splitting with **no finite placement under concentration**.

Write \(T_l:\mathcal H_l\to\mathcal H_{l+1}\) for multiplication by \(x_{d+1}\) followed by projection to the next full degree. It is injective. If the top harmonic part of \(x_{d+1}H_l\) vanishes then this homogeneous polynomial is divisible by \(|x|^2\) by harmonic decomposition. Since \(|x|^2\) and \(x_{d+1}\) are coprime, \(H_l\) is divisible by \(|x|^2\), impossible for a nonzero harmonic polynomial by the same direct decomposition.

For each \(k=1,2,\ldots\) choose disjoint intervals of degrees \([l,l+1+k]\) so large that every \(h_j\) there is at least \(2^{k+1}\). This is possible by the harmonic dimension formula for \(d\ge2\), which also gives monotonicity. Start with any lower-half space \(U\subset\mathcal H_l\). At degree \(l+1\) choose the lower-half space \(V\) spanned by one unit vector in \(T_l U\) and the remaining vectors in \((T_l U)^\perp\). There is room by monotonicity. Consequently
\[
                 A_k=P_V M_{x_{d+1}}P_U\in\mathcal W_1
\]
has rank exactly one. Here and below the split spaces are spectral subspaces.

Suppose the current image span has dimension \(r\) in degree \(j\). Its image under \(T_j\) still has dimension \(r\). At degree \(j+1\) split so that both projections are injective on that image. For an orthonormal basis \(u_i\) of the image choose orthonormal \(v_i\) in its orthogonal complement. Put \((u_i+v_i)/\sqrt2\) in the first half and \((u_i-v_i)/\sqrt2\) in the second, then complete both halves. The size assumption allows this at every step. Multiplication followed by the two allowed projections doubles the dimension of the image span, since the target halves are orthogonal. One may insert the full degree projection as the sum of its two energy projections.

Starting from \(A_k\) and repeating \(k\) times gives
\[
                   \dim(\mathcal W_k A_k)\ge 2^k .
\]
Indeed these maps all have a common one-dimensional input support, so their rank as a family equals the dimension of their joint image span. All choices concern disjoint shells and define one operator. This contradicts (F3) in every fixed finite dimension. In particular even balanced spectral multiplicities diverging at all high energies do not make the number of genuinely reached energies a reliable test. No claim about a local differential generator follows from this smoothing perturbation.

## 4. Consequences for unconcentrated candidates

The [time-reversal and confinement bounds (H1)–(H6)](rigiditycuts.md) also hold for any strict violation of (F3), without a concentration assumption on the candidate. Use a fixed finite sublist of measured times depending on the violation, a common packing bound and bounds on marks. This covers the sphere in §3 at every proposed fixed dimension and jump ratio, even though its energy count and constant-root propagation give no surplus in sufficiently high placement dimensions.

Here are the changes to the proofs. Put \(V_*=V(2m+2h+2)\). From the strict violation take \(D>r^{3/2}V_*\) Hilbert–Schmidt orthonormal maps in \(\mathcal W_m A\). In the [alternating test for (RS2)](review-realization.md) choose the signed approximations and two outer preparations once so that, for all even \(k\), the stationary \(D^k\)-square matrix \(H_k\) satisfies
\[
       \operatorname{tr}H_k\ge t^k,\qquad \|H_k\|\le M^k,\qquad
       t=D/r-\epsilon,\quad M=\sqrt{(r+\epsilon)(1+\epsilon)},
       \qquad t/M>V_*.
\]
This calculation takes place entirely on the continuum. Fix \(0<\delta<t/(2D)\). At least \(\tfrac12(t/M)^k\) singular values exceed \(\delta^k\), since the remaining ones contribute at most \(D^k\delta^k\) to the trace norm.

In (H4), prefix the lists by \(q=Q_0k\) blanks with \(Q_0\) large enough that the continuum squared error is below \(\delta^{2k}/2\). Each prefixed operator list begins and ends with a positive step, so pairing two by formal reversal in the reversible control uses only admissible scalar words. The first cut from a specified control site costs at most \(V(q+C)\) choices with a fixed \(C\) including the outer preparation. The remaining cuts cost at most \(V_*^{k-1}\). For one fixed sufficiently large even \(k\) the rank is below the large-singular-value count, giving squared error at least \(\delta^{2k}\) pointwise. Thus the finite reversible-control contradiction and (H1)–(H5) follow unchanged.

For (H6) use [the signed test escaping a finite set, proof of (R3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md). The common kernel conditions in that proof cost codimension at most \(C_{Q_0}|F|(1+k)^aV_*^k\) for a fixed power \(a\). The outer preparations cost a fixed extra number of steps and do not alter the alternating factorization. With even \(k\) a sufficiently large multiple of \(\log(2+|F|)\), the common kernel meets the right singular subspace above \(\delta^k\) nontrivially. Choose a unit vector in the intersection. Its image under \(H_k\) has norm at least \(\delta^k\), so the scalar normalization still costs at most an exponential in \(k\). Padding by \(Q_0 k\) blanks on both sides, increasing \(Q_0\) first if necessary, gives the same positive continuum kernel bounds and polynomial hidden cost as (R3). The proof of (H6) now applies, with positive blank steps separating successive signed blocks. These obstructions alone do not rule out every heavy-tailed realization.
