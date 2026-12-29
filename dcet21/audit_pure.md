# APJ. Verification of pure spectral tests and removal of all derivative slots

**Verdict.** [PP and PJ](lead_pure.md), including the weighted endpoint, pass under their stated high-rank quantifiers. The matrix criterion (PU2), the unrestricted-gap version (PU5)–(PU9), and the finite-depth modifications in [PU](unbounded_review_pp.md) also pass. At finite depth the projection to \(W_-\) belongs on the **test-output** leg of the multiplier equations, and the odd compression remains a separate requirement. Sections 1–4 give these checks. Sections 5 and 6 verify the derivative elimination and normalization refinements of PU. Sections 7–9 show how to bound every spectral variable and eliminate the unknown frame, placement and edge lists by an explicit closed finite hierarchy, including all finite depths. A second hierarchy determines the unweighted exponent.

The time set may be chosen freely above the rational-rank threshold or as an infinite family with a common finite jump bound. Existence gives a model on a sufficiently late ray with uniform jumps on compact subintervals as in [F](../dcet2/lead_frame.md). A comparison at a prescribed finite list with rational rank greater than the proposed dimension implies the tests, without a general assertion of sufficiency at those particular numerical times.

## 1. Stacking and the two transpose requirements

Work first at all orders in the real reached space \(\mathcal H\), with centered observed multipliers \(A_p\). Adopt the signed criterion [US](unbounded_signed.md) with analysis \(J\), symmetric finite-propagation \(S\), diagonal bounded marks \(D_p\), and heat \(T=e^{-sL}\). Thus \(SJ=JT\), \(S D_p J=JT A_p\). The one-step row support bound is a bound on **distinct energies**, independent of their multiplicities.

At energy \(\lambda\) let \(E_\lambda\) restrict the old rows to those seeing \(\lambda\), regarded as a map to the corresponding coordinate space. Let \(Q_\lambda=E_\lambda J\Pi_\lambda\), \(E=(E_\lambda)_\lambda\) and \(Q=(Q_\lambda)_\lambda\). Then \(Q^*Q=I\) since the spectral projections resolve the identity, \(\|E\|\le\sqrt K\) by incidence, and \(E^*Q=J\). This is consistent with the diagonal indicators in PP after suppressing zero coordinates. Empty rows kept for connectivity can be assigned a zero copy.

For \(z_\lambda=e^{-s\lambda}\) the multiplier distance to zero and all other \(z_\mu\) is at least \(c_s z_\lambda\delta_\lambda\), where \(\delta_\lambda\) is the smaller of one and the distance to the remaining reached energies. Thus (P3) permits a bump of width at least \(c'e^{-C'\lambda}\), multiplied by \(z^{-2}\) as in (F4), with every prescribed fixed-order derivative bounded exponentially in \(\lambda\). The symmetric interpolation of [DI1](../equivalence_20261227b/degree_times_interval.md) in its signed version gives the selectors \(Z_\lambda\) of (P5). The two outer powers of the step are essential for the second selector identity when the designated marks do not preserve the reached space.

Stack \(R=(E_\lambda Z_\lambda)_\lambda\). Each row of the transpose has bounded finite support by the old degree bound, common selector propagation and per-vertex spectral incidence. Hence
\[
       RJ=Q,\qquad RD_pJ=Q A_p,\qquad R^*Q=J
\]
are legitimate row equations even when \(R\) has unbounded entries. For the last one the contribution of one level is \(Z_\lambda E_\lambda^* E_\lambda J\Pi_\lambda=J\Pi_\lambda\), and rowwise only finitely many summands occur. Taking \(T_p=R D_p E^*\), \(B_p=E D_p E^*\) gives both \(T_pQ=Q A_p\) and \(T_p^* Q=B_pQ\). In particular the latter follows from the transposed selector, and is stronger than compression alone.

For the weakened finite-rank statement in PP, the rank assumption concerns each ordered block of \(T_p-B_p\) when \(B_p\) is a specified bounded symmetric compression. With a bounded directed lift and the choice \(B_p=(T_p+T_p^*)/2\), it can equivalently use its skew part. Each rank-\(k\) block with uniformly sparse rows and columns has at most a constant times \(k\) distinct nonzero rows and columns, by taking a basis of its columns and one of its rows. Splitting on just these supports by the two orthogonal kernel projections gives the bounded-arity decomposition of [HF §6](hom_frame.md). The polynomial row count through an energy cutoff pays for the number of blocks and sums per starting energy. This supplies the interface to HF, a finiteness criterion with no assertion about conserving the original graph exponent in this weaker case.

## 2. The heated square and positive unit repair

Write \(C_p=T_p-B_p\), \(W=[I,C_1,\ldots,C_b]\), and let \(J'\) have first component \(Q\) and the rest zero. For the pure slots \(D=\operatorname{diag}(e^{-\tau\lambda_i/2})\), one has \(D^2 Q=Q e^{-\tau L}\). For \(\tau>2C\) with \(C\) the row cost exponent, \(D W\) has uniformly bounded absolute row and column sums by finite incidence. Its square \((D W)^*(D W)\) is bounded positive semidefinite and of bounded propagation. The essential equalities before heating are
\[
           WJ'=Q,\quad WD'_p J'=Q A_p,\quad W^*Q=J'.
\]
The last identity uses \(C_p^*Q=0\). The formal transpose with no boundedness assumption is used only in finite row sums at the tested columns. Inserting \(D^2\) first produces \(Q e^{-\tau L}\) or \(Q e^{-\tau L}A_p\), so these equations yield bounded operator identities for the square without a domain assumption on a formal unheated \(W\).

To reach the fixed diagonal alphabet of US, split each old slot isometrically across the incident pairs of its finite propagation graph and a singleton. Multiply each assigned symmetric entry by the reciprocals of the two amplitudes, then apply the positive effects \(I/(2b)\pm D_p^{\rm block}/(2M)\) on each resulting block with a sufficiently large fixed integer \(M\). Stacking square roots and assigning values \(\pm M e_p\) gives an isometry with the correct simultaneous compressions. Lifting the step by this isometry preserves both signed equations. A new row meets at most two old energy labels. Choose an owner endpoint for each new slot and keep adjacencies within the fibers and across the old graph, enlarged by a fixed graph power if necessary. There are boundedly many slots per old vertex and at least one. The owner projections and one chosen section give upper and lower ball estimates up to constant dilation and multiplicity. The unit exponential tail persists because one can reach every new slot along an old path plus bounded displacement. This proves the PP exponent assertions by US. The bound \(e+1\) follows already from the independence of a tuple of maximal differential rank on a local open image and [C](../dcet2/lead_cost.md). The sharper identification of the algebraic rank with \(e\) is [H](lead_horizontal.md).

For the exact weighted version (PU2), bounded degree follows from the placement. The cut bound PU1 yields the lazy reversible conductances \(c\min(\alpha_x^2,\alpha_y^2)\), \(c=1/(2D_{\max}+2)\). Layer integration of the cut inequality on the positive and negative parts about a median gives spectral gap at least \(c^2\varepsilon^2/8\). The estimate extends from finite cuts by exhaustion since the sum of edge conductances is finite. Conversely any nonnegative symmetric matrix \(H\) fixing \(\alpha\) has \(H_{xy}\le w_{xy}\), using the unit relation at both ends. A centered gap gives PU1 by testing centered indicators. Laziness gives positive semidefiniteness where needed. The one-vertex case is immediate.

Testing \(T_p Q=QA_p\) against a list \(\xi_i\), and \((T_p^*-B_p)Q=0\) against \(\eta_i\), gives the exact coefficients of every directed entry and every symmetric unordered entry in PU2, with each loop counted once. Extending the resulting bounded real functional on the image of these tests in \(\ell^1\) gives precisely PU3, with a minus sign for the symmetric \(B_p\) coefficients. The bound \(C e^{C\lambda_i}w_{ij}\) need not be uniform. Each test uses only finitely many entries. Conversely such matrices imply the inequality directly.

In PU4 the lift of \(H\) onto the normalized unit fragments is supported in energy zero on both sides. It may have signed entries. It is positive semidefinite as a quadratic form, fixes \(q=Q1\), and has a norm gap on its perpendicular complement. Since \(P_0 W\) is bounded and \(W^*q=J'1\), the centered compression of its \(N\)-th power is at most \(\|P_0W\|^2\|H|_{\alpha^\perp}\|^N\). The energy-positive square tends to zero in norm by the strict first positive energy and the uniform row and column bounds on the weighted factors. Multiplying weighted entries along any bounded path costs at most the endpoint ratio in either orientation, hence its minimum. This applies also to transposes. Rotating each base vertex's unit fragment to equal positive entries changes these bounds only by a fixed factor, and retains a uniform number of occupied energies per row. This verifies the absolute row inequalities and the centered gap in F. Using a fixed graph power when passing from finite propagation to the allowed edge set is harmless at the integer endpoint, since the jump bound may increase by a fixed factor. Positive spacing is retained by dilating and separating the boundedly many copies at each vertex.


## 3. Finite scalar interpolation and the PJ endpoint

For a mixed row \(v_x\) with finite spectral support and marks \(d(x)\), the row of \(J f(L)A_p\) is \(A_p f(L)v_x\), in that order. The support of \(f\) is needed only to form \(z^{-2}f(-s^{-1}\log z)\) smoothly at zero in the interpolation argument. At derivative order \(j\) the coefficients of the differentiated \(f^{(l)}\) are constants times \(z^{-2-j}\) for \(l\le j\). Thus any fixed integer \(c>(m+2)s\) in (P6) works for the orders through the required \(m\). The resulting norm bound controls each entry of the lift uniformly. The converse uses \(f(u)=e^{-(c+1)u}\) multiplied by a translated smooth upper cutoff, whose weighted derivatives have uniform bounds. On a finite test list all scalar values become exact simultaneously, giving US2.

For the passage from (P7) back to (P6), the greedy \(m\)-node lists have the needed diameter property even at ties. Process the consecutive gaps by the total order on the pair of length and left endpoint. For adjacent \(x,y\), the component just after their gap is added is an interval in the ordered node list. Every internal edge precedes any boundary edge in that total order. A greedy construction starting anywhere inside must exhaust that entire component or stop before leaving it. Thus either both starts exhaust it and thereafter coincide, or both lists consist of nodes within \((m-1)|x-y|\) of their respective starts. In the latter case the two lists are consecutive windows with at most \(m\) slides between them. The difference of adjacent degree-\((m-1)\) interpolants is the product over the \(m-1\) common nodes times a scalar of magnitude bounded by the width of the \(m+1\) nodes times the order-\(m\) divided difference. This follows by subtracting each interpolant from the polynomial through the \(m+1\) nodes. The \(j\)-th derivative of that difference over \([x,y]\) is \(O_m(e^{-ch}|x-y|^{m-j})\) for a window centered at integer \(h\), including a zero \(m\)-th derivative. Thus a fixed smooth transition rescaled to the gap retains uniform estimates through order \(m\). Singletons, \(m=1\), and exterior tails use constant or Newton polynomials as appropriate. All intervals in the partition of unity overlapping a node give its prescribed value. Only finitely many intervals meet the input list, so the constructed function is compactly supported. Weighted comparability on each length-two interval proves the claimed equivalence.

At the endpoint, for a graph carrying a positive reference column and a mixing \(H\), apply the weighted scalar duality separately to a smooth unit selector and to a high-pass cutoff times \(e^{-\tau u}\). The high-pass weighted norm through order \(m\) tends to zero since its support avoids zero. The noncompact tail may alternatively be treated directly on each finite test list by the same translated cutoffs. The symmetric lifts \(C_0,C_+\) have \(C_0\alpha=\alpha\), \(C_+\alpha=0\). The first lift sends each tested column family into the unit line, with the coefficients prescribed by \(\Pi_0\). Thus \(C_0 H^N C_0+C_+\) realizes the required heat and propagated letters and has centered norm at most \(\|C_0\|^2\|H|_{\alpha^\perp}\|^N+\|C_+\|\). Take the two summands each below \(1/4\) by the independent choices of \(N,\tau\). Absolute domination passes through the fixed products because \(H\) is entrywise nonnegative and fixes \(\alpha\). For necessity one can use a lazy original step and the square-root alphabet split, removing zero-weight copies. The gap survives on the lifted image and the orthogonal complement is killed. Powers of the lifted lazy step control the absolute values of the required entry estimates, with the identity on every copy used for order zero. Thus this argument preserves the actual integer placement and its uniform growth exponent.

## 4. Local moments in PU and finite observation orders

In PU5 the separate Parseval identities and the cross-energy zero identities give an isometry with rows \(v_x=\sum_\lambda v_{x,\lambda}\). The bound on occupied labels provides an a priori bounded analysis by Cauchy–Schwarz even before verifying the cross identities. This differs from PU2, where the pure slots are separate analysis rows and no cross cancellation is needed. In the unweighted PU5 version the unit coefficient may have either sign or vanish.

In the necessity argument the local matrix entries in DI1–DI4 depend linearly on values and first derivatives only. Hermite polynomial formation, polynomial divided difference and remainder with fixed divisor, and every subsequent matrix multiplication by fixed factors are linear in those data. The contributing energy labels lie at bounded graph distance from the entry endpoints, so one common integer \(l\) covers both support and label neighborhoods. The signed estimate uses bounded degree and bounded entries. The weighted one uses domination by powers of the nonnegative symmetric step, all of which fix the positive column. Testing with arbitrary jets on the **finite union** of the edge lists incident to a given vertex yields PU6 including the zero derivative constraints. The separate group bump tests yield PU7 without assuming individual bounds on the value coefficients.

In the reverse direction, the groups cut only at gaps greater than one, so all group diameters are bounded by the fixed cardinality bound. The Hermite polynomial through each doubled group has coefficients about the first group energy bounded by a fixed multiple of the derivative supremum through the stated order. This estimate is uniform through close pairs and uses the hull of each group, including the singleton derivative for a singleton. Thus PU7 gives the weighted test, and PU6 supplies the exact action identities. In PU9 the moment transformation is the transpose of an invertible Hermite evaluation matrix. The support function of the coefficient box pulls back by the transpose of the **inverse** moment transformation, as written. Each edge contributes finitely many coordinates and each test touches finitely many edges. The Hahn–Banach argument and the alternative compactness argument by boxes are valid without any uniform bound on the inverses of the Hermite matrices.

For \(N=2j\) or \(2j+1\) replace \(\mathcal H\) by \(W_j\), let \(P_-\) project onto \(W_{j-1}\), and use \(W_j\oplus W_{j-1}^b\) in the tests. The correct second output is \(P_- A_p v_{x,\lambda}\), adjoint to \(J\Pi_\lambda A_p|_{W_-}\). It need not equal \(A_p P_- v_{x,\lambda}\). The finite signed identities recover compression only on the tested \(W_-\) by adjunction and cancellation of the injective heat. At odd order the additional full compression PU10 is required. It persists under the alphabet isometry and under the replication and local rotations in US. At even order no such extra full compression is imposed. At all orders injectivity suffices for full compression. The gap-selector construction and positive-unit repair use the second relation only on the designated inputs, so there is no finite-order loss. The lower bound from independence of the entire gradient algebra belongs to the all-order protocol.

Under the local gap test PU11 take one bump centered at a selected label and separated only from the other labels of that particular edge. It supplies the estimate on that edge's value coefficient, since its derivative on every tested label there is zero. The global selector action follows by PU6, not by attempting to use this bump simultaneously on every edge. This confirms that only the local spacing of the chosen witness is needed in this variant.


## 5. Ordinary values suffice at arbitrary gaps

[PU, Section 9](unbounded_review_pp.md) uses exactly the same extension operator as the constructive proof of (P7), with one essential difference. The node sets for interpolation must be fixed on the entire spectrum, independently of the support of an individual test. Each local window contains only finitely many levels, by compact resolvent. A fixed greedy stencil of size at most \(m\) per contributing window then determines the derivative at a given node. At window boundaries away from zero all derivatives of any exiting cutoff vanish. At zero take one-sided derivatives. There are at most three contributing windows. The derivative of the extension there is a linear combination of at most \(3m\) original values at distance at most two, with a well-defined common choice at each node.

Consequently the substitution into PU8 enlarges the edge list by at most the factor \(1+3m\), preserving bounded incidence of the edge data. It preserves each vertex identity because the original derivative equations annihilate their columns before testing any smooth function. The modified edge functionals have exactly the same kind of weighted smooth norm estimate. Testing them on smoothed monomials for the **new** groups proves PU13. Conversely interpolation through simple nodes bounds those functionals by weighted smooth derivatives with no inverse spacing. This verifies PU4 at arbitrary gaps, including the finite-dimensional dual and the finite-patch polytope test. A kernel direction in a finite subproblem must be tested for annihilation before taking the ratio bound on the image. This is accounted for in PU §10.

For necessity at the weighted endpoint the formula PU14 for the marks uses an actual comparison, where \(J f_p=D_p J1\) holds by definition. It is not a formal consequence of the signed conditions on an arbitrary witness. For sufficiency either these bounded ratios or independent bounded marks are allowed. In the unweighted version signed or zero unit entries are permitted. One cannot use a ratio at zero. The finite alphabet is always available after bounded splitting when appropriate.

## 6. Automatic norm and Gram propagation

For a fixed energy \(\lambda\), a bump selecting it gives a bounded finite-propagation matrix \(S_\lambda\) from PU12–13. Its norm may depend arbitrarily on \(\lambda\) and its neighboring gaps. All- and finite-order versions give the coordinate equations
\[
    S_\lambda Jv=J\Pi_\lambda v,\qquad
    S_\lambda D_p Jv=J\Pi_\lambda A_p v
                                  \quad(v\in W_- \text{ in the second equation}).
                                                                   \tag{AJ1}
\]
At this stage each expression is rowwise finite, and the analysis \(J\) need not be assumed bounded. Starting at the unit, all projected words have square-summable images by iteration of bounded operators. For each \(\lambda\) the projected words with that endpoint span the whole available energy space. Indeed adjoining spectral projections to the construction by heat powers gives exactly the same closed spaces by spectral reduction and the injectivity of heat. Projection to one finite-dimensional space then removes the closure. Thus \(J\) is defined with square-summable columns on every finite spectral subspace, and the first equation gives orthogonality across different energies by symmetry.

At all orders put \(G_\lambda=J_\lambda^*J_\lambda\) on \(H_\lambda\). Testing the second equation against the image of the target energy and moving the symmetric step, then the diagonal multiplier, to the other side gives
\[
          G_\lambda\Pi_\lambda A_p|_{H_\mu}
                    =\Pi_\lambda A_p G_\mu|_{H_\mu}.
\]
The Gram on the unit line is one, so this identity propagates exact norms on every projected word. This proves the all-order simplification PU5, including all Parseval and compression equations. The norm of the unit must be interpreted after one common rescaling of **all** vectors, as in PU §14.

At finite odd order use PU10 on finite spectral vectors. It combines with (AJ1) by the same adjoint calculation to give \(G_\lambda\Pi_\lambda A_pv=\Pi_\lambda A_pv\) for \(v\in W_-\) of finite spectral support. Every nonempty projected word is a product ending in such an insertion after removing unit letters. This proves the full Gram conclusion. At finite even order the basic transfer
\[
  \langle J\Pi_\lambda A_p v,Ju\rangle
                         =\langle Jv,J\Pi_\mu A_pu\rangle
\]
requires that both \(u,v\) be in \(W_-\) at their respective levels. Transferring every letter is therefore legal whenever the two projected word lengths sum to at most \(j\). This verifies the corrected PU16. The remaining Gram entries at even depth must still be tested. In particular one should not infer full norms on \(W_{j-1}\) from transfers alone at larger \(j\). The use of partial sums and two-tail Cauchy–Schwarz bounds for the remaining entries is valid once the separate diagonal normalizations are tested.

## 7. Quantitative localization makes all Gram tests closed

The tests in PU are particularly helpful for a search in pure spectral coordinates. One additional estimate removes the need to guess lower-bound schedules for diagonal sums. It also prevents an apparent loss of massive spectral labels at infinity from invalidating the local equations. The observation data in the rest of this chapter are the **recovered spectral data**, including the numerical energies, the finite-dimensional energy spaces, the depth subspaces and the known matrix entries of the multiplication blocks required at that depth. No smooth coordinates or site map are specified.

We give a closed finite hierarchy, different from the stochastic test [UAC](audit_ub.md). Here one uses only spectral matrix entries, the order of the levels and a spectral isolation radius for each fixed target. The hierarchies need not be compared for efficiency. The present one also computes the unweighted graph exponent as an infimum of countably many volume tests.

**Lemma AJ.** In a successful ordinary-value system PU12–13, fix all uniform constants. Allow the power radius \(l\ge1\) and a degree bound, a uniform mark bound and a root decay
\[
                   |\alpha_x|\le A\,2^{-d_X(o,x)/B}
\]
with positive integers \(A,B\). This holds in the weighted case by PU1. Use, equivalently, \(2^{c\lambda_G}\) in PU13 for a fixed integer \(c\ge1\). Replacing exponentials by powers of two amounts to increasing a fixed integer. Then for every finite projected word \(v\) starting at \(1\) in the relevant depth there is a constant \(A_v<\infty\) such that
\[
                         |(Jv)_x|\le A_v\,2^{-d_X(o,x)/B}.       \tag{AJ2}
\]
The bound can be selected in advance from the integer parameters and the **finite sequence of energies of this one word** with the distances from each to its adjacent reached levels. No frame data or unknown matrix enters its choice.

**Proof.** In a group \(G\) containing a given energy \(\lambda\), the Lagrange cardinal polynomial
\[
                  \prod_{\mu\in G\setminus\{\lambda\}}
                           \frac{z-\mu}{\lambda-\mu}
\]
has coefficient absolute sum in powers of \(z-\lambda_G\) bounded by \((1+K')^{K'}\delta_\lambda^{-K'}\), with \(K'\) the maximum edge list size and \(\delta_\lambda=\min(1,\inf_{\mu\ne\lambda}|\lambda-\mu|)\). This uses only the bounded group diameter and the gap from the given energy. Applying PU13 to this polynomial gives
\[
     |c'_{\{x,y\},\lambda}|\le M_\lambda w_{xy},\qquad
     M_\lambda=C\,2^{c\lceil\lambda\rceil}(1+K')^{K'}\delta_\lambda^{-K'} .
                                                                    \tag{AJ3}
\]
An absent label gives zero. This is a finite upper bound at each fixed energy, with no dependence on the other labels of the edge. The same bound holds unweighted. One application of \(S_\lambda D_p\) in (AJ1) now costs at most \(\Delta_l M_\lambda M\,2^{l/B}\) times the previous decay constant, where \(\Delta_l\) bounds the number of vertices in a closed \(l\)-ball and \(M\ge1\) bounds the marks. Iteration gives (AJ2). \(\square\)

Choose one orthonormal basis in each reached energy by applying Gram–Schmidt to a finite independent list of projected words of the prescribed depth ending there. The resulting constants \(A_i\) for each basis vector \(e_i\) can be computed by taking an absolute linear combination of the \(A_v\)'s. The list exists by Section 6. If working in preassigned orthonormal coordinates, express those coordinates as finite linear combinations instead. At finite depth choose adapted bases, so \(W_-\) is spanned by the marked subset of the basis. Finite word computations require only finitely many energy blocks because every intermediate projection is prescribed.


## 8. A finite hierarchy, including the exact integer endpoint

**Theorem AJ1.** At any maximum order \(N\ge4\), finite or infinite, and any positive candidate dimension \(n\), the freely chosen high-rank comparison exists in \(n\) coordinates if and only if the following finite systems pass at every integer stage for one tuple of positive integer parameters. These systems use no proposed global graph, energy lists, frame, numerical heat time, tail witnesses or stochastic matrices. A finite stage allows finite alternatives and real polynomial inequalities with coefficients determined by the reached spectral data. No uniform computation bound on the necessary number of stages is asserted.

### Fixed parameters

Fix degree, graph power \(l\), per-vertex and per-edge energy bounds \(K,K'\), mark bound \(M\), exponential constants \(A,B\) as in AJ, the coefficient constants \(C,c\) as in (AJ3), an inverse cut constant \(H\), a volume constant \(V\), and an integral jump cap \(J_0\) for a placement at separation one. A dilation gives any prescribed separation afterward. Allow the PU13 bound \(C 2^{c\lceil\lambda_G\rceil}w_{xy}\) instead of \(C e^{c\lambda_G}w_{xy}\), since each gives the other after enlarging constants. Use nonnegative unit coordinates \(\alpha_x\) normalized to have squared sum one in the limit. Weak zero coordinates are intentional and treated below.

Take a fixed ordering of the reached energies and within each choose the bases described after (AJ3). Let \(F_j\) be a nested finite exhaustion of energies starting with zero, including all observed levels from the first stage. It may stop increasing for a finite spectrum. Write \(P_j\) here for the orthogonal projection onto these levels. Define the fixed finite tail bound
\[
             T_R=V\sum_{h>R}(1+h)^n 2^{-2h/B}.
\]
This is an explicit expression using powers and a rational function of \(2^{-2/B}\), by differentiation of the geometric sum.

### Finite stage \(R\ge1\)

Choose a finite connected rooted graph whose vertices all have distance at most \(R+2l\) from the root, with its induced balls denoted \(X_j\). The graph may terminate earlier. Require degree at most the chosen bound and \(|B(x,h)|\le V(1+h)^n\) for each vertex and \(1\le h\le 2(R+2l)\). Choose positions \(z_x\in\mathbb R^n\) with root zero, mutual separation at least one and edge lengths at most \(J_0\). They are bounded automatically by \(J_0 d_X(o,x)\). Only finitely many graph types occur. A genuine solution can be restricted to its induced ball, since distances inside that ball cannot decrease. Powers of the graph needed below about \(X_R\) are unchanged under this restriction.

At each vertex take at most \(K\) nonzero spectral entries \(v_{x,\lambda}\) for \(\lambda\in F_R\), zero for unused entries, with total squared norm at most one. Write \(v_x=\sum_{\lambda\in F_R}v_{x,\lambda}\) at this stage. Impose \(v_{x,0}=\alpha_x1,\ \alpha_x\ge0\), and for each basis vector \(e_i\) in these levels impose
\[
        |\langle v_x,e_i\rangle|\le A_i 2^{-d_X(o,x)/B}.
\]
Here \(A_0=A\) on the unit. Take real marks \(|d_p(x)|\le M\). Require the cut inequality on each \(E\subset X_R\) for **all** ordinary graph edges leaving \(E\) in the finite graph, with masses \(\alpha_x^2\), inverse constant \(H\) and right side \(H^{-1}\pi(E)(1-\pi(E))\). We do not renormalize by a partial sum. Require the total partial mass in the finite graph to be \(\le1\).

At each unordered pair \(a=\{x,y\}\) of graph distance at most \(l\), including loops, choose at most \(K'\) **nonzero** energy coefficients \(c_{a,\lambda}\), \(\lambda\in F_R\). No label is required just because it appears at an endpoint. For all \(\lambda\in F_R\) impose
\[
 \begin{split}
          |c_{a,\lambda}|&\le M_\lambda,\\
    |c_{a,\lambda}|\max(\alpha_x,\alpha_y)
                  &\le M_\lambda\min(\alpha_x,\alpha_y).
 \end{split}                                                       \tag{AJ4}
\]
For loops these formulas use the same vertex twice. At each \(x\in X_R\), for every \(\lambda\in F_R\) impose PU12, projected onto the available levels in the **test coordinates**. In detail,
\[
  \sum_{y:\,d(x,y)\le l} c_{\{x,y\},\lambda}
        \left(v_y,(d_p(y)P_-v_y)_p\right)
       =\left(v_{x,\lambda},(P_R P_- A_p v_{x,\lambda})_p\right),
                                                                    \tag{AJ5}
\]
where \(P_-=I\) at all orders. The notation \(P_R\) denotes the current spectral projection, not a spatial restriction. For an even maximum depth, the product on the right uses only the transpose of \(A_p|_{W_-}\), so no additional information beyond the prescribed depth is needed.

The following smooth-norm tests avoid a difficulty with edge labels escaping to infinity. For each \(j\le R\) and edge \(a\), take arbitrary values \(b_\lambda\) on \(F_j\) extended by zero to **every other energy**. Use the constraint
\[
  \max_{h\in\mathbb N_0}2^{ch}
   \max_{\substack{\lambda_0,\ldots,\lambda_k\ {\rm distinct}\\
       \lambda_i\in[h-1,h+1]\cap[0,\infty),\ 0\le k\le K'}}
       |[\lambda_0,\ldots,\lambda_k]b|\le 1 ,                       \tag{AJ6}
\]
where the nodes range over all reached levels. This is finite. Only intervals meeting \(F_j\) can yield a nonzero divided difference. One includes every reached energy within two of those levels, finitely many by compact resolvent. Test
\[
 \begin{split}
       \left|\sum_{\lambda\in F_j}c_{a,\lambda} b_\lambda\right|
            &\le C,\\
       \left|\sum_{\lambda\in F_j}c_{a,\lambda} b_\lambda\right|
                    \max(\alpha_x,\alpha_y)
           &\le C\min(\alpha_x,\alpha_y).
 \end{split}                                                       \tag{AJ7}
\]
Use the same \(C,c\), enlarged if necessary before starting all stages, including the bounds (AJ3)–(AJ4). The bound on a true edge by PU13 and ordinary interpolation holds also for (AJ6) by extending the values with PJ's fixed stencils on all windows. The support of the extension is compact because \(b\) is finitely supported. Its weighted norm is bounded by a constant depending only on \(K'\) and \(c\), so one enlarged \(C\) suffices. Testing the vertices of the finite polytope in (AJ6) suffices. This avoids trying to impose PU13 on a group cut apart by the arbitrary stage boundary.

Finally for each pair \(e_i,e_j\) in the currently available energy levels put \(a_{xi}=\langle v_x,e_i\rangle\) and impose the Gram inequalities
\[
   \left|\sum_{x\in X_R}a_{xi}a_{xj}-\delta_{ij}\right|
               \le A_i A_j T_R .                                  \tag{AJ8}
\]
For odd depth impose also
\[
   \left|\sum_{x\in X_R}d_p(x)a_{xi}a_{xj}-\langle e_i,A_p e_j\rangle\right|
                   \le M A_i A_j T_R .
\]
One may use the second inequality also at all orders. No compression beyond the available observation depth is required for even order. All finite-stage max, min and support-count conditions can be expressed by finite real polynomial alternatives.

### Proof

Necessity follows by taking a true weighted PU4 witness, restricting the graph as above, and truncating the spectral vectors and coefficient lists. Equations (AJ5) are exact even under this truncation: both the source family on the left and the right side on the tested output leg have been projected to the same levels, while \(\lambda\in F_R\) itself was retained. The marks in these equations are fixed real numbers. Unoccupied higher labels do not enter (AJ7) since the test values there are zero. The Gram errors follow from (AJ2) and the uniform volume bound. A placed graph has such a polynomial bound by packing. This proves necessity for some fixed parameters.

Conversely pass to a diagonal subsequence of growing stages. The rooted balls of fixed radius stabilize as marked combinatorial balls, by bounded degree and finite local possibilities for the underlying graphs. This can be done with compatible rooted identifications, for example by fixing arbitrary port numbers at each vertex before extraction. Rooted distances and all fixed graph powers stabilize on each fixed ball with its finite buffer. Bounded placements have coordinatewise convergent subsequences, preserving separation and the jump cap. Every fixed spectral entry, mark and edge coefficient has a uniform bound by the stage constraints and (AJ4), so further diagonal extraction makes them converge. There are at most \(K\) nonzero row entries and \(K'\) nonzero edge entries in the limit: any larger finite set of nonzero entries would already be visible at sufficiently late stages. Neither an energy tail bound at a moving vertex nor a bound on the largest energy used on a fixed patch is needed.

Equations (AJ5) pass to the limit at each fixed coordinate since they involve only finitely many variables there. The cut inequalities limit on all finite sets. For each fixed pair of basis coordinates, (AJ2) bounds the full spatial tail uniformly by \(A_iA_j T_R\) when cutting at any radius \(R\). Therefore (AJ8), by first fixing a smaller radius and then letting it increase, gives the full Parseval and required compression equalities. In particular \(\sum\alpha_x^2=1\). Spectral labels lost at infinity are harmless since these two conclusions are made **column by column**.

Discard all vertices with \(\alpha_x=0\). To justify the deletion, there is no nonzero coefficient between a retained vertex and a discarded one by (AJ4). Starting with \(J1\), equation (AJ5) in the limit forces each projected-word column to vanish on every discarded vertex, by induction on the length and using only the relations on shorter inputs when required. At each fixed \(\lambda\) the limiting matrix of coefficients is bounded by degree and \(M_\lambda\), so these operations are well-defined also in Hilbert-space terms. Since the projected words span each reached level, all rows at discarded vertices are zero. The cut inequality and unit total imply the induced positive-vertex graph is connected: otherwise apply exhaustion to a component, using the finite total of the boundary capacities and the absence of positive-capacity outgoing edges, to contradict the positive right side. Retain the edges of the original \(l\)-power joining positive vertices, even if a shortest original path used discarded vertices. This is a bounded-degree enlargement with the same placement at jump cap at most \(l J_0\), and preserves the cut inequality.

At a fixed retained edge, (AJ7) holds for all finitely supported spectral values normalized by (AJ6). In particular, sample a smooth compactly supported energy function \(f\). Its restriction has finite support and satisfies (AJ6) up to a constant times its weighted derivative seminorm by the mean value estimate. Hence (AJ7) bounds the edge functional on these samples by the weighted endpoint ratio times that seminorm. To recover PU13 directly, take the union of the limiting nonzero coefficients and the two endpoint row lists as the edge list. Its size is at most \(K'+2K\). On each of its groups cut at gaps greater than one, sample a smooth cutoff of each centered monomial as in PU §5. Its degree and group diameter are uniformly bounded, and the weighted norm is at most a fixed multiple of \(2^{c\lambda_G}\). Thus PU13 follows with a larger fixed constant and the same weight. PU12 follows from the limiting coordinate equalities and the uniform local incidence. All hypotheses of the weighted PU4 criterion hold on this new graph. This proves the theorem at the exact proposed integer.


## 9. Finite spectral tests of the sharp growth infimum

Use the same construction with the following changes. Drop placement variables, the cut condition, the sign requirement on \(\alpha\), and all inequalities in (AJ4) and (AJ7) involving the endpoint amplitudes. Retain exponential decay of the unit, its Gram normalization and all other specified constraints. Require the finite alphabet of US for the marks. Replace the spatial volume bound by \(V(1+h)^p\) for a prescribed nonnegative integer \(p\), in the tests at every center, and also require \(V(1+h)^a\) there for a fixed positive rational \(a\le p\). Use \(p\) for the tail sum in (AJ8). Denote by \(\mathscr A\) the set of rationals admitting some tuple of fixed integer parameters for which every unweighted finite test passes.

**Corollary AJ2.** The signed exponent in PU is exactly
\[
                           \zeta=\inf\mathscr A ,
                     \qquad \inf\varnothing=\infty .
\]
At finite order use the corresponding signed exponent rather than the all-order lower bound. Indeed a graph passing the unweighted tests gives every rational above its upper uniform exponent, enlarging \(V,p\) if needed. Conversely the diagonal limit in AJ1 now needs no deletion of zero-unit vertices. All finite ball bounds survive, with \(\rho(X)\le a\). The unweighted PU test then gives the reverse inequality. The same finite tests with a fixed power-log upper profile in place of the rational power bound test that profile directly, retaining an ordinary polynomial majorant for the tails.

At all orders (AJ8) can be omitted except for the unit norm, in either hierarchy, by PU5. One can also replace the bounds \(\|v_x\|\le1\) on partial rows by the individual (AJ2) bounds. The limit identities then force the same global normalization as before. The marked equations using (PU14) can be imposed at the weighted endpoint as \(d_p(x)\alpha_x=\langle v_{x,\lambda_p},f_p\rangle\) on the finite systems without any division at vanishing amplitudes, still retaining the uniform bound on \(d_p(x)\). Necessity follows by starting with the actual comparison. The zero-amplitude deletion in the converse is unchanged.

The finite hierarchies quantify over a single tuple of integers and then all finite levels. The input consists of recovered spectral data. A single entry of this input may require infinitely many original scalar observations to recover. The distinction matters when comparing AJ1 with the finite **record-coordinate** tests in [UAC](audit_ub.md). Neither construction asserts an effective decision bound on the length of the hierarchy.
