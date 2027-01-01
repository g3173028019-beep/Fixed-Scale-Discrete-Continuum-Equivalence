# Five observations of one smooth sensor

The [one-sensor quotient theorem](inverse.md) admits a finite-order form. Fix a closed connected smooth manifold \(X\), positive sampling time \(t\), and any countable collection of smooth finite-dimensional families of Riemannian metrics on \(X\). Their parameter manifolds are second countable and need not be compact. There is a residual set of single smooth functions \(p:X\to(0,1)\) with the following property, simultaneously for **all** metrics in these families. At a heat-chain state \(x\), independently read a plus with probability \(p(x)\). Let
\[
 s_q(m)=\Pr\{\text{pluses at }0,m,m+m^2,\ldots,m+m^2+\cdots+m^{q-1}\}.
 \tag{J1}
\]
All other positions are left unread. One integer tick is the same fixed positive heat time throughout.

**Theorem J.** For any such sensor and metric the following statements hold.

* The scalar sequence \(s_5(m)\), on **any unbounded subset of positive integers**, determines the manifold and sensor up to isometry among sources satisfying the same generic conditions. The sources may have different dimensions and arbitrarily large eigenvalue multiplicities.
* The sequence \(s_6(m)\) has the stronger conclusion against **any** smooth binary heat source on a closed connected manifold. Equality is equivalent to the existence of the sensor-preserving Laplace-intertwining Riemannian submersion in [I1](inverse.md). In particular equality forces equality of all word laws at every order.
* Against an arbitrary stationary reversible hidden chain, selected positive-gap tests through order six still force all orders, including mixed steps and other marks. This version uses the gap patterns in §1, without assuming the hidden spectrum has a discrete expansion.
* For a compact semianalytic parameter set of dimension \(b\) in an analytic family, at most \(2b+1\) suitably chosen individual probabilities \(s_5(m_i)\) suffice within the family. One may take the integers successively as large as desired. For smooth families there are local and randomized versions in §4.

Each member of a comparison may choose its own sensor under the stated hypotheses. No prior identification between points is required. For different unknown times the isometry statement uses the rescaled metrics \(g/t\). The five and six are sufficient observation counts, with no assertion of optimality. These sensors generically have infinitely many spectral components. Section 5 shows why a fixed order cannot simply replace the full law in the finite-band theorem.

## 1. The finite-order Gram argument

On each source write \(L=-\Delta\ge0\), \(K=e^{-tL}\), use normalized Riemannian volume and denote multiplication by \(p\) by \(M_p\). The two generic conditions needed from a sensor are

1. the functions \(h_0=p,\ h_{j+1}=\langle\nabla p,\nabla h_j\rangle\) distinguish points,
2. the closed span
   \[
   W_2=\overline{\operatorname{span}}\{1,\ K^a p,\ K^a M_p K^c p:a,c\ge1\}
   \tag{J2}
   \]
   equals \(L^2(X)\).

The second condition says that the two observations on *one side* of a meeting location span the whole space after taking linear combinations and closure. Section 2 proves both conditions. Section 3 shows how (J1) gives arbitrary positive-gap moments through order \(q\).

Suppose first these moments agree through order five. Join two half-words from (J2) at their initial blanks. Reversibility makes all Gram entries positive-gap moments through order four. Consequently sending each half-word to its counterpart on the competing source \(Y\), with sensor \(p'\), gives a unitary \(U:L^2(X)\to W'_2\) preserving the unit and intertwining the heat steps. The subspace \(W'_2\) reduces \(K'\) because it is invariant and \(K'\) is self-adjoint. Placing one additional observation at the blank between the two halves gives
\[
                    U^* M_{p'}U=M_p .                              \tag{J3}
\]
Here and below \(U\) is viewed as an isometric inclusion into \(L^2(Y)\). If both (J2) spans are full, this already intertwines multiplication. By [I1](inverse.md), when both sensors separate this yields a sensor-preserving isometry.

For a general smooth competitor the compression in (J3) may in principle miss a component. Decompose
\[
 M_{p'}Uv=UM_pv+Dv,\qquad Dv\perp W'_2 .
\]
Two central observations separated by a single tick, instead of one at the meeting point, use moments through order six. They give
\[
 \langle M_{p'}Uv,K'M_{p'}Uv\rangle
             =\langle M_pv,K M_pv\rangle .
\]
This holds first for finite sums of the displayed half-words, then by continuity for every \(v\). The reducing property makes the difference \(\langle Dv,K'Dv\rangle\). Heat is positive semidefinite and injective, hence \(D=0\). We have full intertwining onto the reached part and therefore every word identity. Theorem I1 now gives the exact quotient statement including the converse. An arbitrary microscopic kernel need not be positive semidefinite or injective. The argument against smooth competitors does not license those assumptions on a discrete chain.

More generally a full half-word span of depth \(k\) gives the same two conclusions at \(2k+1\) and \(2k+2\), respectively. On a fixed simple-spectrum manifold, a smooth sensor with nonzero component on every positive eigenline has full depth-one span by spectral projection. Thus the corresponding counts there are three and four. For depth two the main issue is handling unbounded multiplicities.

**Theorem J1, reversible comparison at all orders.** Assume only the full span (J2) for one designated bounded real probe \(p\) at one reference step. Allow any family of additional bounded real letters \(a\), including \(p\) itself, and any family of reversible steps \(K_s\) on the source including the reference step. On the candidate probability space use bounded corresponding marks \(a'\) and self-adjoint Markov steps \(P_s\) with the same stationary measure there. Neither injectivity, nonnegative spectrum nor pairwise commutation is needed for the candidate.

Take any two reference half-words \(v,w\) from (J2), with their formal counterparts \(v',w'\). Require equality of the bilinear entries \(\langle v,Bw\rangle=\langle v',B'w'\rangle\) just for
\[
     B\ \in\ \{ I,\ K_s,\ K_s^2,\ M_a,\ M_a K_s^2 M_a\},
     \qquad B'\ \text{given by the corresponding marks and steps}.
 \tag{J1a}
\]
These are exactly selected observations through order six. The exterior halves use only \(p\) and the reference step, reversed on the left, and every nonempty half starts with a positive blank. Thus \(M_a\) is a single central reading and the two central readings in the last test have two ticks between them. No test requires mixing two different additional letters. These entries agree if and only if **all** positive-gap words agree for every alphabet letter and every ordered composition of the listed steps.

Indeed \(I\) gives the unital isometry \(U\) by the same Gram construction. The \(K_s\) and \(K_s^2\) tests give
\[
 U^*P_sU=K_s,\qquad \|P_sUv\|^2=\|K_sv\|^2 ,
\]
so the projection onto the range of \(U\) accounts for the full norm and \(P_sU=UK_s\). By self-adjointness also \(U^*P_s=K_sU^*\). The central single reading gives \(U^*M_{a'}U=M_a\). Consequently
\[
 U^*P_s M_{a'}U=K_s M_a,\qquad
 \|P_s M_{a'}Uv\|^2=\|K_s M_av\|^2
\]
by the last test. This proves \(P_s M_{a'}U=UK_sM_a\). Every positive-gap word now agrees by working backwards through the letters, using at least one step immediately to the left of each noninitial letter and the unit pairing at the first. The converse is immediate from the construction of the tests.

For a single step the distinction is that a central gap of **two** gives \(\|P_s Dv\|^2=0\), even when a central gap of one would only give \(\langle Dv,P_s Dv\rangle=0\) for an indefinite \(P_s\). The leakage \(Dv\) itself may survive in the kernel. The theorem certifies the word identities, with no conclusion that multiplication intertwines on an invisible microscopic kernel. Remaining DCET conditions such as spectral cutoff, mark identification and placement must be checked separately. If the observed correspondence is unknown, the equivalence applies to each candidate correspondence and hence also under existential quantification over it.

## 2. A common scalar for entire metric families

**Lemma J2.** In any smooth \(b\)-parameter metric family, a residual set of smooth \(p:X\to(0,1)\) has both stated properties at every parameter. If \(d=\dim X\), the list \(h_0,\ldots,h_{2d+b}\) already separates. Taking countable intersections handles the families in Theorem J.

**Parameter avoidance.** We use the following elementary dimension argument. Let \(y\) range over a finite-dimensional parameter manifold of dimension \(v\), and \(f\) over the open sensor space. Suppose \(k>v\) scalar equations in \((f,y)\) are smooth on finite-dimensional slices, with continuous derivatives, and their derivative in smooth \(f\)-directions is onto \(\mathbb R^k\) at the points under consideration. Generically these equations have no simultaneous zero there. Indeed, locally choose \(k\) fixed smooth perturbation directions keeping the derivative invertible, and restrict \(y\) to a compact coordinate piece within the neighborhood. For a fixed nearby \(f\) the zero set in the product of the \(k\) perturbation coefficients and the \(y\)-chart has dimension \(v\). Its projection into the coefficients is null. Thus small perturbations avoiding all these zeros on the compact piece are dense, and avoidance is open by compactness. Use countably many smaller product neighborhoods with closures in the tested neighborhoods, and intersect the resulting open dense requirements, allowing \(f\) outside the smaller closed sensor neighborhood. This is legitimate since the smooth sensor space is second countable and Baire.

**Separation.** At a noncritical point the list through \(h_{2d+b}\) has full differential rank in the corresponding sensor jet. Its first two entries are \(p,|\nabla p|^2\), and the leading term in \(h_j\) for \(j\ge2\) is \(2\nabla^j p((\nabla p)^{\otimes j})\). Derivatives at different points can be varied independently with smooth bumps. Thus equality at distinct points, one noncritical, imposes \(2d+b+1\) independent conditions against \(2d+b\) parameters of the pair and metric. At pairs of critical points it suffices to forbid \(dp(x)=dp(y)=0,\ p(x)=p(y)\), independent of the metric, with \(2d+1\) independent conditions against \(2d\) variables. The avoidance argument proves the first condition.

**A supply of disjoint spectral blocks.** At a fixed metric let \(h\) be any smooth nonconstant real function. Write \(u_i\) for a real orthonormal Laplace basis of energies \(\lambda_i\), with repeated energies listed separately. We first show that one can find arbitrarily many disjoint pairs of energies, each pair above any previously prescribed energy, such that the matrix of multiplication by \(h\) between the selected rows and columns is invertible.

The differential operator
\[
                 [L,M_h]v=(Lh)v-2\langle\nabla h,\nabla v\rangle
\]
is unbounded on \(L^2\). On a small patch choose a phase \(\varphi\) with \(\langle\nabla h,\nabla\varphi\rangle\ne0\) and test on \(\chi e^{i n\varphi}\) with nonzero smooth cutoff. In its spectral matrix the entries are
\((\lambda_i-\lambda_j)\langle u_i,h u_j\rangle\). For some fixed large integer \(B\) there must therefore be pairs with
\[
 \lambda_i>\lambda_j,\qquad
 |\langle u_i,h u_j\rangle|\ge (1+\lambda_i)^{-B}
 \tag{J4}
\]
at arbitrarily high lower energy \(\lambda_j\). Otherwise the off-diagonal part above a finite cutoff would be Hilbert–Schmidt by the polynomial eigenvalue counting bound on a closed manifold, taking \(B\) large. Each omitted row and column is square summable by smoothness of each \(h u_j\). The equal-energy part is zero. Boundedness on finite eigenfunction sums would then extend to all smooth tests by smooth spectral approximation, a contradiction.

Inductively append the row \(i\) and column \(j\) from (J4) above all earlier energies. The entries pairing the new row with old columns decay faster than any inverse power of \(1+\lambda_i\) by smoothness of each old \(h u_l\). The old rows against the new column remain bounded. Therefore the correction to the new diagonal entry in the Schur complement of the previous invertible matrix is \(o((1+\lambda_i)^{-B})\). Choosing sufficiently large energies proves the assertion. Taking the corresponding **whole** energy projections preserves these rank lower bounds.

**Simultaneous control of every unit test vector.** In a parameter chart choose a positive energy interval with rational endpoints avoiding the spectrum at the parameter of interest. Its spectral projection has locally constant finite rank \(l\) and varies smoothly. Take \(y=(\theta,h)\) in its local unit sphere bundle, \(\theta\) the metric parameter. Now \(v=\dim y=b+l-1\). Every such \(h\) is smooth, mean zero and nonconstant. These charts, with rational intervals and compact exhaustion, cover every unit positive-energy eigenvector, including at eigenvalue crossings. Smoothness of the projections follows from the resolvent integral on a fixed enclosing contour and elliptic regularity, as detailed in §4.

Fix \(y_0\), let \(r=v+1\), and choose \(k>v+r-1\). At \(y_0\) use the preceding construction to obtain \(rk\) row-column pairs. Group the rows into \(r\) groups of \(k\), and collect all columns in a common group. Write \(P_i\) for the whole spectral projection of row group \(i\) and \(P_J\) for the column projection. Continue them by small disjoint enclosing spectral intervals. By persistence of a nonzero minor, near \(y_0\)
\[
                \operatorname{rank}(P_J M_h P_i)\ge k,\qquad 1\le i\le r.
\]
Indeed at \(y_0\) the full square matrix is invertible, so every group of \(k\) rows has rank \(k\). For every \(a\in S^{r-1}\), the operator
\[
                  B_{y,a}=\sum_{i=1}^r a_i(P_iM_h+M_hP_i)
\]
has rank at least \(k\), since \(P_J B_{y,a}P_i=a_iP_J M_hP_i\) and some \(a_i\ne0\). Locally choose \(k\) smooth linear tests and \(k\) smooth input directions giving an invertible minor. Applying parameter avoidance to those tests of \(B_{y,a}p\), with \(v+r-1<k\) parameters, excludes every kernel simultaneously for residual \(p\).

Consider now the \(r\) equations
\[
                 Q_i(p,y)=\langle h,p(P_i p)\rangle=0 .
\]
Their gradients in the sensor variable are \((P_i M_h+M_hP_i)p\). Dependence of those gradients would place \(p\) in one of the excluded kernels. On the open region of independent gradients, parameter avoidance with \(r>v\) excludes simultaneous zeros. A countable cover of the sphere bundles by these local constructions yields one residual set of sensors.

**Conclusion of the span proof.** Each \(P_i p\) is a limit of linear combinations of \(K^c p\), \(c\ge1\). Indeed its spectral indicator is continuous on the compact spectrum of \(K\) and vanishes at zero, so can be uniformly approximated there by polynomials with zero constant term. If \(W_2\) were proper, its orthogonal complement would reduce the compact injective \(K\) and contain a unit heat eigenvector \(h\) at some positive energy \(\lambda\). Then
\[
      0=\langle h,K M_pP_i p\rangle
        =e^{-t\lambda}\langle h,p(P_i p)\rangle
\]
for every chosen row projection, a contradiction. This proves Lemma J2. The sensor conditions are independent of \(t>0\), so the same sensor works at any one such time.

**Rigidity when the sensor is fixed on the same domain.** We may additionally arrange that the only isometries between metrics of the prescribed families preserving this same \(p\) are the identity. If a nonidentity isometry \(F:(X,g)\to(X,g')\) exists, choose \(x\) in a countable dense subset with \(F(x)\ne x\). Near \(x\),
\[
              F(z)=\exp^{g'}_y\big(A(\exp^g_x)^{-1}(z)\big),
              \qquad y=F(x),\quad A=dF_x .
\]
Here \(g,g',y,A\) lie in a finite-dimensional parameter space, allowing all invertible \(A\) in local frames. On a neighborhood of the parameter point this formula is smooth on a common small open patch \(U\) of \(x\) with images disjoint from \(U\). Choose more distinct points \(z_i\in U\) than there are parameters. The equations \(p(z_i)-p(Fz_i)=0\) have independent sensor derivatives by independent bumps at the \(z_i\) supported in \(U\). Parameter avoidance on countably many such neighborhoods excludes the isometry. Thus in this fixed-domain experiment the recovered metric tensor itself is unique. When the two sensors can differ the correct conclusion remains the isometry in Theorem J.

## 3. A single sequence resolves all positive gaps

**Lemma J3.** For any two compact connected heat sources with nonnegative bounded sensors of positive mean and fixed \(q\ge2\), either they have identical positive-gap plus probabilities through order \(q\), or their sequences in (J1) differ with a fixed strict sign for every sufficiently large integer \(m\).

Let \(E\) run over the distinct energies, multiplied by the fixed heat time. Write \(\Pi_E\) for the corresponding projections, so \(K=\sum_E e^{-E}\Pi_E\). The general \(q\)-point probability at integer gaps \(n=(n_1,\ldots,n_{q-1})\) is
\[
 c_q(n)=\sum_{E_1,\ldots,E_{q-1}}
       a_E\exp\left(-\sum_{j=1}^{q-1} n_j E_j\right),\qquad
 a_E=\langle1,M_p\Pi_{E_1}M_p\cdots\Pi_{E_{q-1}}M_p1\rangle .
\]
The coefficients are bounded by \(\|p\|_\infty^q\) and the series is absolutely convergent already at all gaps one, since heat is trace class. In a difference combine coefficients on the union of the two energy lists. If any coefficient is nonzero, take the smallest such tuple \(E^*\) in lexicographic order starting from the **last** coordinate. It exists by local finiteness and nonnegativity. Write \(\Phi_m(E)=\sum_j m^j E_j\).

For a different contributing tuple let \(j\) be the highest index at which it differs. Then \(E_j-E_j^*\ge \delta_j>0\), where \(\delta_j\) is the gap to the next available value above \(E_j^*\). Thus
\[
  (\Phi_m-\Phi_1)(E)-(\Phi_m-\Phi_1)(E^*)
   \ \ge\ \delta_j(m^j-1)-\sum_{i<j}(m^i-1)E_i^*
   \ \ge\ c m
\]
for all sufficiently large \(m\), uniformly over tuples. Summability at one bounds the difference of (J1) by the exact asymptotic
\[
              e^{-\Phi_m(E^*)}\big(a^{\rm diff}_{E^*}
                                        +O(e^{-c m})\big).
\]
This proves eventual strict sign. If every coefficient agrees, all \(q\)-gap patterns agree. Sending all gaps to large positive integers gives the \(q\)-th power of the positive mean. Sending just the last gap to large integers next gives the \((q-1)\)-point probabilities times this mean. Iteration supplies all shorter ones, and expansion of the minus probabilities supplies the binary words. This proves J3 and the two infinite-sequence assertions of Theorem J.

No uniform numerical precision is implicit. A high-energy distinction can be smaller than any fixed measurement tolerance at the selected large gaps. The sequence resolves compact heat sources by their discrete spectra. The same proof would require additional hypotheses for arbitrary infinite-state transition operators.

## 4. Finitely many measurements for finite-dimensional families

Here \(s_q(m;\theta)\) is one event probability for parameter \(\theta\). Call two parameters equivalent if their entire sequences agree. By the preceding results this is equality of the metrics in the common generic-sensor family at \(q=5\). The following reductions apply to either observation count whenever the stated parameter regularity holds.

**Parameter regularity.** A smooth family of smooth metrics gives smooth operators at fixed positive heat time, and real analytic dependence of the metrics as \(C^2\) tensors suffices for real analytic probabilities. To see this, identify the varying \(L^2\) spaces with a fixed one by the square roots of their normalized volume densities. The transported Laplacians \(A_\theta\) have common domain \(H^2\), with the indicated parameter dependence as maps \(H^2\to L^2\), by the coordinate formula. The transported unit has the same regularity, and the fixed sensor multiplication is unchanged.

At any reference parameter the resolvent \((z-A_\theta)^{-1}\) has bounded \(L^2\to H^2\) norm along the two rays \(-1+s e^{\pm i\omega}\), \(s\ge0,\ 0<\omega<\pi/2\), by spectral calculus and the elliptic graph norm estimate. A small change of parameter therefore allows the resolvent Neumann series uniformly on both rays. Integrating it against \(e^{-tz}\) along the enclosing contour gives the heat assertion by the scalar residue formula and spectral calculus at real parameters. The exponential decay on the rays justifies analytic extension or smooth parameter differentiation. For a fixed isolated cluster the same reasoning uses a bounded contour enclosing it. In the smooth case, elliptic estimates in all Sobolev orders applied to smooth input vectors give smooth local frames of the finite spectral projection by projecting a basis at the reference parameter and orthonormalizing. This justifies the varying clusters in §2 without selecting individual eigenvectors across a crossing.

**Deterministic finite tests.** Suppose the parameter set \(B\) is compact semianalytic of dimension \(b\) in a finite-dimensional real analytic manifold, and each probability is real analytic on a neighborhood of \(B\). After selecting \(m_1,\ldots,m_k\), let \(Z_k\subset B\times B\) be the compact semianalytic set of pairs agreeing on these tests, initially \(Z_0=B\times B\). Stratify it into finitely many connected semianalytic real analytic manifolds, refining the previous stratification on \(Z_{k-1}\). Such compatible stratifications exist by [Bierstone–Milman, Proposition 2.10 and Corollary 2.11](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf#page=11), with finiteness here by compactness.

From each stratum containing any inequivalent pair choose one such pair. By J3 every sufficiently large \(m_{k+1}\) distinguishes all these finitely many witnesses at once. The corresponding probability difference is then analytic and not identically zero on each of those connected strata. Its zero set contains no relatively open piece there. Hence every new stratum of \(Z_{k+1}\) still containing an inequivalent pair has dimension strictly less than its previous stratum, since an included submanifold of equal dimension would be open. Starting at dimension at most \(2b\), after \(2b+1\) choices no inequivalent pairs remain. This argument permits any prescribed unbounded set of candidate integers. It gives existence, without an effective cutoff. A finite union of compact analytic family pieces is handled on their disjoint union.

**Local tests without analyticity.** On a smooth parameter manifold of dimension \(b\) there is a dense open set where at most \(b\) individual probabilities determine all the others locally. In every open patch choose a point of maximum rank among all finite lists of differentials there. A list realizing that rank, reduced to independent rows, is a submersion on a smaller patch. Every other differential is in the span there by maximality. In product coordinates all other probabilities therefore depend only on the chosen coordinates, after shrinking to connected local fibers. If the family has no repetitions up to equivalence the rank must be \(b\), and the chosen list has a smooth local inverse.

**Corollary J4, a local finite-band inverse.** In an injectively parametrized smooth family of metrics on a fixed \(X\), there is a dense open set of parameters where \(b\) individual five-plus tests suffice for a local inverse using a single scalar sensor in a sufficiently high finite band. The design is a fixed smooth reference \(p\) from J2 and a fixed taper \(\chi\) equal to one near zero, smooth and supported in \((-2,2)\). For a chosen large finite \(R\), use the scalar
\[
                  p_R(\theta)=\chi(L_\theta/R)p
\]
in the complete band through \(2R\) of the candidate metric. This is a prescribed sensor construction within the family. Its coefficients can vary with the metric. No correspondence between microscopic sites and points of the manifold enters the test.

Indeed the last assertion of §2 gives injectivity for the common \(p\). Choose a regular point and the \(b\) tests of the preceding paragraph. Their nonsingular differential persists under \(C^1\) approximation of the sensor in the parameter, measured in spatial sup norm, because each test is a finite product of smoothly varying operators. We record the approximation argument to account for eigenvalue crossings.

Work with the transported \(A_\theta\) above and even \(s>d/2\). Its graph norms for powers of \(1+A_\theta\) of orders \(s/2\) and \(s/2+1\) are locally uniformly equivalent to the fixed \(H^s,H^{s+2}\) norms by elliptic estimates. Put \(B_\theta=e^{-A_\theta/R}\). Spectral calculus gives \(B_\theta-I=O(R^{-1})\) from \(H^{s+2}\) to \(H^s\). The parameter derivative has the same bound, since in any coordinate direction
\[
       \partial B_\theta=-\int_0^{1/R}
         e^{-(1/R-v)A_\theta}(\partial A_\theta)e^{-v A_\theta}\,dv .
\]
The formula follows on smooth inputs by differentiating the two-semigroup difference identity. Each heat factor is uniformly bounded in the indicated graph norms and \(\partial A_\theta:H^{s+2}\to H^s\) is bounded.

Take \(\psi\in C_c^\infty(\mathbb R)\) agreeing with \(z\mapsto\chi(-\log z)\) on \(0<z\le1\), extended by zero near zero. Then \(\chi(A_\theta/R)=\psi(B_\theta)\). The operators \(e^{iuB_\theta}\) are unitary in both graph norms. Differentiating their exponential by the same integral formula costs \(O(|u|/R)\) from \(H^{s+2}\) to \(H^s\). Fourier inversion of \(\psi\) has integrable first absolute frequency moment, so \(\partial\psi(B_\theta)=O(R^{-1})\) in these norms. The bound on \(\psi(B_\theta)-I\) follows from \(\psi(1)=1\) and spectral calculus. Undoing the smoothly varying density changes and applying Sobolev embedding proves \(p_R-p=O(R^{-1})\) in the required \(C^1\) parameter norm on a smaller compact chart. In particular the likelihoods stay strictly between zero and one. Choose a single finite \(R\) for which the differential remains nonsingular. The inverse function theorem proves the claim.

**Randomized tests without compactness.** For \(z\in(0,1)\) the number
\[
       R(z;\theta)=(1-z)\sum_{m\ge1} z^{m-1}s_q(m;\theta)
\]
is one event probability using a geometric random choice of the integer \(m\). For any countable collection of smooth families of dimension at most \(b\), almost every list of \(2b+1\) real parameters \(z\) distinguishes all inequivalent pairs by these probabilities. Each test uses \(q\) observations but can have unbounded duration.

Indeed \(R\) is analytic in \(z\) and smooth jointly with the metric parameters. Every fixed order of parameter derivatives of \(s_q\) grows at most polynomially in \(m\) on compact charts, by the product rule on \(O_q(m^{q-1})\) factors of the contraction \(K\) and the bounded derivatives of each step. For an inequivalent pair the difference in \(R\) is a nonzero analytic function of \(z\). At each equality a derivative one order below the first nonzero derivative vanishes with nonzero \(z\)-derivative. For a tuple of \(2b+1\) equalities the resulting equations have independent pivots in the distinct parameter slots. Countably many such regular zero sets cover all bad incidences. Their dimensions are at most \(2b\) including the two source parameters, so their projections to the \((2b+1)\)-tuples have Lebesgue measure zero. This is the scalar analytic incidence argument also used in [the calibrated orbit experiment WX](weierstrass.md), here with an analytic randomization variable and smooth source parameters.

## 5. Why finite bands and finite order must be distinguished

**Counterexample J5.** Fix any \(d\ge1\), including four, and any observation order \(J\). On the square \(d\)-torus there are two centered unit finite-band sensors which each satisfy both conditions of [I2](inverse.md) and agree in every moment through order \(J\), at all positive gaps, yet are inequivalent even up to isometry.

Use period \(2\pi\), a low complete band \(|k|\le B\) large enough for the two-point jet interpolation and spectral splitting argument of I2, and an integer \(N>\max(2,JB,B)\). Take
\[
 f_\phi(x)=p_0(x)+c\cos(Nx_1+\phi),\qquad c>0,\qquad
                 \phi\in\{0,\pi/2\}.
\]
Here \(p_0\) is a centered real linear combination of the low band. We can make \(p_0\) and both \(f_\phi\) separating at once. Indeed the jet argument of I2 is unchanged by a fixed smooth summand, since the perturbation directions from the low band still prescribe all required two-point jets modulo a common constant. Three null exceptional sets suffice. The high mode affects neither the first eigenspace projection nor the compression of multiplication there, since first-frequency pair differences have length at most two. Choose \(p_0\) also satisfying the nonzero determinant of I2. The two \(f_\phi\) have the same norm and can be normalized by a common factor.

In a positive-gap Fourier expansion the heat factors preserve frequency and integration requires total frequency zero. Any imbalance between occurrences of \(Ne_1\) and \(-Ne_1\) would have length at least \(N\), too large to be offset by \(J\) low letters. Their phases therefore cancel, proving all the claims of finite-order equality, also for common affine readouts. But an isometry carrying one sensor to the other would preserve their common low spectral projection \(p_0\), hence all its gradient functions. Separation forces that isometry to be the identity, which is impossible. By I1 the complete laws differ. Taking \(c\) arbitrarily small gives arbitrarily close examples. The ambient torus is the same in this counterexample. The failure is recovery of the observed multiplication and full law.

The obstruction also shows why (J2) uses a smooth generic sensor. With finite Fourier support on a flat torus, every half-word of fixed depth lies in a finite-dimensional space of frequencies. None of these depth bounds follows from a finite observed band alone.

## 6. Five derivatives of periodic local dimension

The finite-order argument has a geometric counterpart. Here the input is a germ at zero readout strength, as in [I6](inverse.md), and the sampling time is fixed. The following version works for general scalar probes by using an unequal baseline.

**Lemma J6.** In the setting of [I4](inverse.md), let \(T=S^N\) be the chosen separated step and \(g\) the bounded probe. Choose \(1/2<\beta<1\), and read with plus probability \(\beta+\epsilon g\). The Taylor coefficients through degree \(j\) of the local dimensions at all periodic forecasts determine all positive-gap moments of \(g\) through order \(j\) at the step \(T\). Use the same symbolic marking over strengths. The two constant histories are distinguished by their unequal limiting local dimensions, so the marking can also be oriented intrinsically using I3. The assertion is an implication, without the two-order gain specific to the eigenletter in I6.

**Recovering ratios of the periodic mass exponents.** For a period \(w\) let \(G_w(\epsilon),L_w(\epsilon)\) be the positive mass and distance exponents averaged over one period, so the local dimension is \(\alpha_w=G_w/L_w\). These have analytic extensions to zero with
\[
 G_w(0)=-\frac1{|w|}\sum_{s\in w}\log\beta_s,\qquad
 L_w(0)=-\log r,\qquad
 \beta_+=\beta,\quad\beta_-=1-\beta ,
\]
where \(r\) is the simple slow eigenvalue of \(T\). Indeed the contractions (I6) of [the filter proof](inverse.md) and their normalized slope maps extend to a small complex strength disk with strict inward and contraction margins. At zero they are affine with the same strict bounds on the corresponding complex balls. The rational denominators stay separated from zero, and the two geometric contraction estimates give exponential cylinder variations uniformly on a smaller disk. The logarithms are taken near their positive values at zero. Cauchy's formula gives the same variation estimates for every fixed Taylor coefficient. In particular the concatenation limit (I4) in that note is valid coefficientwise, since the accumulated discrepancies in each block's log sums are bounded for every fixed coefficient.

For words \(u,v\) of different plus frequencies the zeroth-order dimensions differ. If \(a\) denotes the equal-length block mixture limit of (I4), then
\[
           \frac{G_u}{G_v}
               =\frac{\alpha_u}{\alpha_v}\frac{a-\alpha_v}{\alpha_u-a}.
\]
There is no zero denominator at order zero. The two constant words serve as references, with one suitable for every other word. Thus for two sources producing identical dimension jets, the mass exponents through order \(j\) differ by one common formal scalar factor \(c(\epsilon)\), with \(c(0)=1\).

**Recovering the scale and the moments together.** Write \(b_s=s/\beta_s\) for \(s=\pm1\). Given a period \(w\) of length \(n\), extend its signs periodically in chronological order. The exponent \(G_w\) is minus the per-tick log of the probability of arbitrarily many repetitions in the limit. This holds analytically near zero. For example the single-period product of the operators \(T M_{\beta_s+\epsilon s g}\) has at zero the isolated simple leading eigenvalue \(\prod\beta_s\). The complementary powers divided by the leading powers decay geometrically on a small complex disk by resolvent integration. The leading spectral projection paired with the units is one at zero. This gives convergence of the normalized log coefficients, as in (I11).

Proceed by induction on \(l=1,\ldots,j\). Assume the two sources have identical moments through order \(l-1\) and that the lower positive coefficients of \(c\) vanish. Write \(\Delta m_l(k)\) for their difference of \(l\)-point \(g\)-moments at successive gaps \(k=(k_1,\ldots,k_{l-1})\), and \(K_i=\sum_{a=1}^i k_a,\ K_0=0\). For \(l\ge2\),
\[
                 |\Delta m_l(k)|\le C_l\zeta^{\max_i k_i},
                    \qquad 0<\zeta<1 .
\]
In each chain replace the longest heat gap by projection onto constants. The factored terms agree by induction and both centered restrictions are contractions. The bound is summable.

Divide a repeated word probability by the product of its baseline probabilities. The result is the expectation of \(\prod_i(1+\epsilon b_{s_i}g(X_i))\). By induction the first differing coefficient in the logarithm, at degree \(l\), is just the difference of the degree-\(l\) coefficients before taking logs. Counting translates, using summability to pass to the rate, and writing \(c_l=[\epsilon^l]c\), gives
\[
 c_l G_w(0)
    =-\frac1n\sum_{i=0}^{n-1}\sum_{k}
             \Delta m_l(k)\prod_{a=0}^{l-1} b_{s_{i+K_a}} .
 \tag{J6}
\]
For \(l=1\) use the single empty list and the difference of means.

Average (J6) over independent signs on the \(n\) positions with probabilities \(\beta_s\). The factors \(b_s\) are centered. Lists of total length below \(n\) give zero, and the remaining tail vanishes as \(n\to\infty\). The left average is \(c_l\) times the strictly positive baseline entropy, proving \(c_l=0\). Now multiply the right side by \(n\prod_{a=0}^{l-1} b_{s_{K_a}}\) for a **fixed** target list and average again. For \(n\) larger than twice its total length, a competing list of length sum below \(n/2\) contributes only when the two position sets coincide. The unique longest complementary gap fixes both the anchor and the ordered list. The term is \(-\Delta m_l(k)(\mathbb E b_s^2)^l\). All longer lists have exponentially small total even with the factor \(n\), by the largest-gap bound. Thus the difference vanishes. This proves the induction and J6.

For a simple first eigenvalue this lemma already gives the five-jet inverse on the original heat chain, choosing a generic smooth probe with nonzero first overlap and taking a sufficiently large fixed stride. The next step handles arbitrary multiplicity.

## 7. Preserving two-observation density through a tilt

**Theorem J7.** On each closed connected manifold with any fixed heat time, take a generic centered unit smooth \(f\). Use the [affine weighting of I5](inverse.md)
\[
             a=1+\eta f,\qquad a_+=\beta a+\epsilon f,\qquad
             a_-=(1-\beta)a-\epsilon f .
\]
For every sufficiently small positive \(\eta\) outside a countable exceptional set, and every sufficiently large fixed stride \(N\) after this choice, the **degree-five jets of the periodic local dimensions** identify the original manifold and sensor up to isometry among such experiments. Degree six forces the quotient conclusion against any smooth centered unit competitor of the same weighted form satisfying the separated simple-mode conditions of J6. The baseline and stride are supplied. The tilt can be unknown. These data involve all periods. The exceptional set and smallness thresholds may depend on the source.

**Choice of the sensor.** Lemma J2 applies to a fixed metric and is unchanged by nonconstant affine changes of the sensor. For (J2) this follows by expanding the words in both directions. The avoidance proof also applies in the unrestricted smooth space. The open set of nonconstant smooth functions is a product of the normalized functions with the two coordinates mean and positive standard deviation. For any open dense set in this product, and any open box from a countable base of the last two coordinates, the normalized functions whose section meets that box form an open dense set. Intersect these requirements for all boxes and the countably many open dense sets in J2. At each resulting normalized function, a Baire intersection in the two coordinates is nonempty. Affine invariance proves J2 for the normalized function itself. Intersect also with the open dense condition of a simple, fully visible compression of \(M_f\) to the first eigenspace from the polynomial proof in I2. The argument there supplies a nonzero finite-band witness, hence nonvanishing is dense among all smooth sensors as well.

**Analytic spectral blocks.** Work on the original \(L^2\) space and put
\[
 A_\eta=M_{\sqrt a}K M_{\sqrt a},\quad
 A_\eta u_\eta=\rho_\eta u_\eta,\quad
 \rho_\eta=\|A_\eta\|,\quad \|u_\eta\|=1,\quad u_\eta>0.
\]
On a small open interval about zero this is an analytic family of positive, injective compact self-adjoint operators. Its leading eigenvalue is simple as in I5. The driven representation has step \(A_\eta/\rho_\eta\), unit vector \(u_\eta\), and multiplier \(M_{g_\eta}\) with \(g_\eta=f/a\), under the unitary change of density in (I8). We show that its depth-two span is full off a countable set of \(\eta\).

Here are the continuation details needed at repeated eigenvalues and at the spectral accumulation point. Every isolated positive eigenvalue cluster admits a local analytic orthogonal spectral frame. First take the Riesz projection and orthonormalize the projected reference basis analytically. In this finite-dimensional analytic symmetric matrix split distinct eigenvalue clusters recursively. If the matrix is scalar at the center, subtract its normalized trace times the identity. Unless the remainder vanishes identically, divide by the first nonzero power of the parameter difference. At the center the resulting nonzero traceless symmetric matrix has distinct clusters and the recursion continues on strictly smaller blocks. This proves local analytic diagonalization.

For every positive analytic eigenvalue branch \(\nu\) with local unit eigenvector \(v\),
\[
 A_\eta'=\tfrac12(M_{g_\eta}A_\eta+A_\eta M_{g_\eta}),
 \qquad (\log\nu)'=\langle v,M_{g_\eta}v\rangle .
\]
On each compact subinterval the logarithmic derivative is bounded by \(\sup_\eta\|g_\eta\|_\infty\). A branch therefore cannot end by running into zero. At any interior endpoint of a proposed continuation it has a positive limit and is included in a local finite cluster there. On the overlap it coincides identically with one of the finitely many local eigenvalue functions by analyticity. This continues every branch across the interval, including continuation back to zero tilt from any point. The distinct analytic functions obtained this way are countable and their accidental coincidences form a countable set.

For each such function take the projection \(Q_\eta\) onto the sum of the local analytic eigenlines whose eigenvalues agree identically with it. Off collisions this is the ordinary whole eigenprojection. At a collision its analytic continuation is unique by agreement nearby, so this defines an analytic projection of constant finite rank. At zero tilt the depth-two vectors have dense span, hence finitely many of their projections form a basis of \(\operatorname{ran} Q_0\). Keep this same list of words with the varying driven step, unit and multiplier. The Gram determinant of their \(Q_\eta\)-projections is analytic and nonzero at zero, so its zeros are isolated. Remove these exceptional points for the countably many projections and the accidental coincidences. At every remaining parameter the projected words span each whole eigenspace. The closed word span reduces the step, hence it is the entire Hilbert space.

Replacing the driven step by its \(N\)-th power does not affect this assertion. A positive semidefinite contraction is a norm limit of polynomials in its \(N\)-th power with no constant term, by uniform approximation to the positive root on \([0,1]\). Apply this approximation separately in each gap. Thus all finite strides have the same depth-two span.

**Inversion.** For small positive tilt the first nonconstant driven eigenvalue is simple and visible by the splitting argument of I5. The large stride gives the separated forecast of I4. Apply J6 to recover the driven \(g_\eta\)-moments through order five. The Gram argument in §1, valid also for signed bounded probes, recovers the driven step and multiplication on the entire space when both depth-two spans are full. Order six against a general competitor forces full intertwining onto its reached space because the driven operator too is positive semidefinite and injective.

Finally use the positive \(N\)-th root and undo the tilt by the minimization in (I9) of [the previous note](inverse.md). Here the recovered multiplier is \(M_{g_\eta}\) itself, so the minimizing factor is \(D_\gamma=I-\gamma M_{g_\eta}\) with minimizer \(\gamma=\eta\). Equivalently one may restore the entire law of a fixed sufficiently weak readout from these operators before applying I5. This yields the original full binary law, then I1 gives the isometry or submersion. The order five here counts derivatives in readout strength. The finite number of probabilities in §4 is a separate assertion for finite-dimensional source families, and does not bound the number of periodic points needed for J7.
