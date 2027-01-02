# Finite directed placement from every spectral starting point

Mixed positive gaps let us test propagation from an arbitrarily remote eigenspace. The price for reaching it is paid only at the two ends of an arbitrarily long test. For bounded spectral multiplicity this gives an intrinsic criterion for the existence of a finite placement dimension. Two positive heat families on the same sphere can have identical band, identical action on it and identical propagated spaces from the constant at every depth, yet have minimum dimensions \(d\) and infinity.

## 1. Statement

Use a compact metric probability space of full support and a strongly continuous self-adjoint Markov semigroup \(K_s=e^{-sL}\) on real \(L^2\), with a continuous strictly positive kernel at every \(s>0\) and simple constants. There are discrete energies of finite multiplicities and continuous real eigenfunctions by compactness and smoothing. Use all functions of the complete finite band through \(\Lambda\), with a real orthonormal basis of marks including \(1\). Assume the marks separate points. More generally, it suffices that the vector \(1\) be cyclic under the heat steps and mark multiplications. Indeed, separation implies cyclicity by polynomial density. Gaps are freely mixed in a nondegenerate compact positive interval and their nonempty compositions. There is at most one observation per tick.

Write \(P_e\) for the orthogonal projection onto energy \(e\). Count the distinct final energies \(f\) for which at least one product
\[
 T=P_f M_{i_r} P_{e_{r-1}}\cdots P_{e_1}M_{i_1}P_e,
 \qquad 0\le r\le m,                                            \tag{RZ1}
\]
is nonzero, counting \(P_e\) at length zero. Call the number \(D_e(m)\). Put \(D(m)=\sup_e D_e(m)\). Here \(M_i\) is multiplication by a mark. A string of nonzero consecutive blocks can have zero product. The test uses the product.

**Theorem.** Suppose the spectral multiplicities are uniformly bounded by \(b\). The following are equivalent.

1. \(D(m)\le C(1+m)^p\) for some finite \(C,p\).
2. Some finite-dimensional separated placement with a common finite jump cap realizes all stationary mixed words by bounded site marks and a common stationary probability \(\pi\) satisfying
   \(\log N_\pi(e^{-u})=o(u)\), where \(N_\pi(\eta)\) is the minimum number of sites carrying mass at least \(1-\eta\).
3. Some finite-dimensional placement realizes the full directed measured band of [the January construction, (C12)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md), including commuting steps, both band actions, a unital band isometry, irreducibility and a strict operator norm cutoff on its orthogonal complement.

For an infinite space let \(\rho=\limsup_{m\to\infty}\log D(m)/\log m\) when (1) holds. Each of the two minimum dimensions in (2) and (3) belongs to
\[
             [\,\rho,\ C_* 2^{b-1}\rho\,]                         \tag{RZ2}
\]
with an absolute constant \(C_*\). Failure of a power bound at the endpoint \(p=n\) already excludes \(n\). In simple spectrum (1) is ordinary uniform polynomial ball growth in the graph of nonzero multiplication entries. The lower bound and upper construction below also have versions for unbounded multiplicities. Neither asserts necessity without the stated concentration or a condition implying it.

The [linear splitting refinement](review-realization.md) removes the factor \(2^{b-1}\) from (RZ2). The [frame criterion](realization2.md) extends finite-placement equivalence to a class with unbounded multiplicities and shows why the unmodified count \(D\) can then fail.

The criterion depends only on the experiment. Scalar products of word vectors are obtained by reversing the first list, inserting blank steps as needed. For the cyclic representation one can take lists starting and ending with heat, since the positive steps approach the identity strongly at time zero and each such step belongs to the norm-closed span of measured ones as shown below. Multiplication between padded lists is an allowed observation. Thus their Gram space recovers the operators on a dense span, and hence their spectral projections. No site correspondence is specified.

## 2. A uniform local lower bound

For any finite-dimensional realization in (2), write \(V(l)\) for the maximum number of sites within \(l\) jumps in the undirected union of step supports. If \(b_e=\operatorname{rank}P_e\), then
\[
                D_e(m)\le b_e\,V(2m+2).                          \tag{RZ3}
\]
This needs no uniform bound on the \(b_e\). Packing gives \(V(l)\le C(1+l)^n\). Condition (3) implies (2) by the centered contraction argument of [AC §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). For one fixed step, start from a positive atom. The \(L^2(\pi)\) distance of the density from one decays geometrically by the adjoint norm, bounding the mass outside the reachable ball by its square.

Each \(P_e\) is approximable in norm by a finite real signed combination of measured steps, costing one hidden jump. Indeed, as in [R1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md), annihilators of their span annihilate every \(K_s\) by norm analyticity at positive times. Taking \(s\to\infty\), then subtracting earlier spectral terms and rescaling before taking successive limits, extracts each projection. The same proof works for a time set with a positive accumulation point.

Choose \(D\) different final energies in (RZ1), one operator \(T_i\) for each, normalized to norm one. Their ranges are orthogonal. On \(P_e L^2\), the positive sum \(\sum T_i^*T_i\) has trace at least \(D\), hence a unit vector with quadratic form at least \(D/b_e\). By cyclicity and strong approximation of the identity by heat, choose a normalized vector \(v=U1\) from finite signed measured lists, padded on both ends by positive steps, arbitrarily close to it. In each \(T_i\) approximate all its projections as above, producing \(W_i\) with at most \(m+1\) steps per summand. In particular, every summand begins and ends in heat. For any fixed small \(\epsilon>0\) we can achieve
\[
 \langle v,Sv\rangle\ge D/b_e-\epsilon,\qquad
 S=\sum W_i^*W_i,\qquad
 \big\|[W_i^*W_j]_{ij}\big\|,\
 \big\|[W_j^*W_i]_{ij}\big\|\le 1+\epsilon .
\]
The two block norms follow independently by continuity at the same block diagonal matrix \(\operatorname{diag}(T_i^*T_i)\).

Form a \(D^k\)-square scalar matrix \(H_k\) by taking the expectation against \(v\) of the ordered product of \(k\) blocks \(W_{i_l}^*W_{j_l}\), exchanging the two labels at even \(l\). On the tensor product of the \(k\) index spaces and \(L^2\), each block acts on its own index space and the shared \(L^2\) factor. Thus
\[
 \|H_k\|\le (1+\epsilon)^k,\qquad
 \operatorname{tr} H_k=\langle v,S^kv\rangle\ge(D/b_e-\epsilon)^k
\]
by scalar Jensen for the spectral measure. Formal adjoints mean reversed lists on the hidden side. No hidden self-adjointness is used.

Cut between the two halves in each pair, retaining a finite set \(F_k\) at the first cut. The alternating argument [AC §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) gives rank at most \(|F_k|V(2m+2)^{k-1}\). Indeed each fixed tuple contributes an outer product, with \(U\) and its reverse affecting only the ends. The operator norm error is at most \(C_\epsilon^k\pi(F_k^c)\) by bounded marks and stationarity. Take \(\pi(F_k^c)\le e^{-Ak}\), so \(|F_k|=e^{o(k)}\) and the trace error, bounded by \(D^k\) times the norm error, is negligible for large fixed \(A\). The absolute trace of the retained matrix is at most its rank times its norm. Taking \(k\)-th roots yields \(D/b_e-\epsilon\le V(2m+2)(1+\epsilon)\). Let \(\epsilon\downarrow0\). This proves (RZ3).

## 3. Resolving multiplicities without artificial shortcuts

Here is a finite-dimensional linear algebra lemma. Give vertices real Hilbert spaces of dimensions at most \(b\), and arrows nonzero linear maps with positive integer costs, including each adjoint with the same cost. A genuine path has nonzero composite. Choose orthonormal bases and form the graph whose vertices are individual basis vectors and whose edges are nonzero arrow entries with the arrow cost.

**Lemma.** Bases can be chosen so that any graph path of cost at most \(m\ge1\) connects original spaces joined by a genuine path of cost at most \(C_b m^{2^{b-1}}\). The genuine path need only connect the spaces.

**Proof.** For \(b=1\) the assertion is immediate. Call an arrow good if both dimensions are \(b\) and it is a nonzero scalar multiple of an orthogonal map. At each \(b\)-vertex \(v\), take a least-cost path consisting of good arrows followed by one other arrow, if it exists. Write \(t_v\) for this cost, \(A\) for its composite. The symmetric matrix \(A^* A\) is nonscalar. Indeed the last arrow is nonzero and either drops dimension or has nonscalar Gram, and the preceding product is a scaled isometry. Split \(v\) into the distinct eigenspaces of \(A^*A\). Each new summand has dimension at most \(b-1\), and its projection is a polynomial of degree at most \(b-1\) in \(A^*A\). It is therefore a combination of return paths of cost at most \(c_v=2(b-1)t_v\), including the identity at cost zero. Vertices where no such path exists form entire components of good arrows alone. Choose their bases freely and put these components aside. At smaller vertices do nothing and put \(c_v=0\).

Restrict each arrow from \(u\) to \(v\) to all pairs of new summands by projecting at the ends, discarding zero blocks. Give each block the old cost plus \(c_u+c_v\). Apply induction to these smaller spaces for the final bases. A genuine path of blocks expands into a linear combination of original paths at no greater cost by the projection formula, so some original composite is nonzero.

Consider a path of basis entries in the original graph. If all its arrows are good the composite is invertible. Otherwise trim the leading and trailing stretches of good arrows. Each remaining \(b\)-vertex has \(t_v\le m\), by following the path forwards or backwards through good arrows to the first other arrow, using adjoints when going backwards. The remaining basis path thus costs at most \(m+4(b-1)m^2\) in the split system. Apply induction, expand the resulting genuine path and reattach the two trimmed stretches. Their invertibility preserves nonvanishing. This gives the claimed exponent. \(\square\)

Apply the lemma to all nonzero blocks \(P_f M_i P_e\) of cost one. Under (1) every radius-\(m\) ball of the resulting basis graph has size at most \(b D(\lceil C_b m^{2^{b-1}}\rceil)\). This graph is connected since the component containing the constant is invariant under all heat steps and marks, and \(1\) is cyclic. By [Bernshteyn and Yu, Corollary 1.7](https://arxiv.org/pdf/2302.04727), a connected infinite graph of finite uniform polynomial growth exponent \(q\) admits a contraction into the integer sup grid of dimension \(O(q)\) with distances tending uniformly to infinity as graph distances tend to infinity. In particular the fibers are uniformly bounded by the graph ball bound. Translate the constant to zero and fold by coordinatewise absolute value, multiplying the fiber bound by at most \(2^n\). This gives a map \(u\) of the eigenbasis to \(\mathbb N_0^n\) with bounded fibers and bounded displacement on every multiplication edge, with \(n=O(2^{b-1}\rho)\). The finite case needs only one coordinate. It remains to verify that this purely combinatorial condition suffices without imposing any growth rate on the energies.

## 4. The upper theorem needs only spectral locality

In fact, any eigenbasis admitting such a map \(u\) suffices for (3) in the same dimension, even with unbounded multiplicities. Thus the existence of *some* real orthonormal eigenbasis with uniformly polynomial growth of its multiplication graph is always sufficient. We give the modifications to [the January construction §§8 and 10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md), retaining its notation (C14)–(C18). This removes both quantitative growth hypotheses from (C1).

Let \(a=s_0/2>0\) for the lower endpoint \(s_0\) of the time interval. For any \(t>0\),
\[
           \sum_j e^{-t E_j}(1+\|\phi_j\|_\infty)<\infty .       \tag{RZ4}
\]
Indeed \(K_{t/4}\) is Hilbert–Schmidt, hence \(\sum e^{-t E_j/2}<\infty\), and maps \(L^2\) boundedly to continuous functions with the sup norm. Applying this to each normalized eigenfunction gives \(\|\phi_j\|_\infty\le C_t e^{tE_j/4}\). The same argument with a shorter time allows any fixed power of this sup norm in (RZ4).

Let \(L_0\) bound the displacement on edges. Take \(m>L_0\), retain as \(F\) all modes with \(\|u(j)\|_\infty\le m\), and group the high modes into cells \(x=\lfloor u(j)/(m+1)\rfloor\) componentwise. Each cell has finitely many modes with a uniform bound for *fixed* \(m\). All high cells are nonzero. Adjacent modes move by at most one cell and any high neighbor of \(F\) has cell radius one. Use the scalar carrier of §10 there with \(D=1\) and centered norm \(\kappa<e^{-s_1\Lambda}\), where \(s_1\) is the upper endpoint. Its required edge probabilities have a common positive lower bound independent of \(m\). Use all-plus positions for high modes. On the other scalar positions there are no high modes. The placement of arbitrarily many finite labels per cell is allowed here, since the final jump cap need only be finite.

Apply (C14) with the same triple quadrature and sign coordinates. The truncated heat kernels converge uniformly on the required times by (RZ4), so their positive lower bounds persist. For (C16), use \(J_x\) consisting of the modes of \(F\) of radius greater than \(m-L_0\), together with the high modes of that position. The measured band is disjoint from every \(J_x\) for large \(m\). Replace the common \(\zeta\) in the sender sum of \(\mathsf L\) by
\[
                    \zeta_j=e^{-aE_j/2},
\]
and replace \(\zeta^{-1}\) in \(Q_s\) by \(\zeta_j^{-1}\) for that same sender index. Write
\[
       h_m=\sum_{\|u(j)\|_\infty>m-L_0}
                        e^{-a E_j/2}(1+\|\phi_j\|_\infty).
\]
This tends to zero by (RZ4). The absolute first perturbation before terminal weights is bounded by \(h_m\). For the second, the absolute (C14) transfer coefficient involving a high mode is bounded by \(C e^{-aE_j-aE_k}\), using the mark norm, the fixed carrier vectors and \(s-a\ge a\). Both indices have radius greater than \(m-L_0\). After division by \(\zeta_j\), summing the coefficient bound times \(1+\|\phi_k\|_\infty\) and the bounded mark factors costs at most \(C' h_m^2\). All these perturbations occur on required carrier edges with the fixed positive lower bound. Thus the errors relative to the stochastic baselines tend uniformly to zero without counting the number of modes per grouped cell.

The two factors \(\zeta_j,\zeta_j^{-1}\) cancel by the sender sign orthogonality in (C17). All mean, adjoint and orthogonality identities (C14)–(C18) are unchanged. The time dependence in \(Q_s\) still factors by the receiving frequency, giving commutation. The relative error bounds give operator norm errors tending to zero by Jensen, and the strict complement gap follows as in §8.4. Fix one sufficiently large \(m\), enlarge cells into finite cubes for all labels and scale once to the desired spacing. This completes the proof of the theorem.

## 5. The same propagated spaces can give opposite answers

On the unit round \(S^d\), \(d\ge2\), with normalized volume, take
\[
        L_0=-\Delta+I-P_0,\qquad L_1=L_0+A ,
\]
where \(P_0\) is averaging and \(A\) is a real self-adjoint smoothing operator preserving every spherical harmonic degree, zero at degrees zero and one. On every degree \(l\ge2\) give it distinct eigenvalues in \((0,1/4)\), as small as necessary to make its kernel smooth and of sup norm less than \(1/2\). This is possible in any chosen orthonormal bases by taking the degree-\(l\) kernel norm through \(l\) derivatives below \(2^{-l-2}\). The energies at different degrees stay disjoint. Both semigroups have continuous strictly positive Markov kernels at every positive time. Indeed
\[
                e^{-sL_1}=e^{-s}e^{s\Delta}e^{s(P_0-A)} .
\]
The last exponential has nonnegative terms as kernel operators including its identity term, since \(P_0-A\) has strictly positive kernel. The heat factor already gives strict positivity and the full product preserves one. The same argument applies at \(A=0\).

Take the complete band through \(d+1\), consisting of the constant and coordinates. For either experiment the propagated space from the constant at depth \(m\) is *exactly* the full span of harmonic degrees through \(m\). Multiplication raises degree by at most one, and the heat steps preserve the filtration. Conversely the closed span contains all coordinate monomials through that degree by taking each gap to zero in the strong closure of the signed span. All observations themselves use only the original positive intervals. The dimension therefore grows as \(m^d\) up to constant factors.

For \(L_0\) the degree-adapted basis of [the January construction §11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) has bounded displacement in \(d\) coordinates. The upper theorem and the [AC propagated-space rank bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) give minimum \(d\). Here one must count independent vectors inside the harmonic degrees, since (RZ3) alone counts only \(m+1\) distinct energies. Equivalently, use the §2 argument with \(e=0\) and signed sums of products (RZ1) sending the unit to an orthonormal basis of the propagated space. These operators have norm one and orthogonal ranges because \(P_0\) has rank one. The same \(m+1\) step cost per half gives the required rank bound.

For \(L_1\) choose as one eigenvector at every even degree \(l\ge2\) the normalization of
\(\operatorname{Re}(x_1+\mathrm i x_2)^l\). Its product with \(x_{d+1}\) is a nonzero pure harmonic of degree \(l+1\), because the first polynomial is independent of that coordinate. At degree \(l+1\) choose an eigenbasis in which the product has every coordinate nonzero, by an orthogonal rotation. All those energies are distinct. Hence \(D_e(1)\) for this simple even mode is at least the entire multiplicity of the next harmonic degree, unbounded as \(l\to\infty\). This contradicts (RZ3) in every finite placement dimension. All multiplicities for \(L_1\) are bounded by \(d+1\). In particular the two experiments on \(S^4\) have minima four and infinity even though every propagated space from the constant agrees.

This comparison uses a nonlocal Markov perturbation and does not settle the corresponding question for Laplace–Beltrami operators alone. The obstruction uses arbitrarily ill-conditioned signed tests, so no uniform finite-precision stability follows. The theorem concerns exact measured words and the stated full band, with no microscopic semigroup assumption.
