# O5. An intrinsic finite-rank condition at any observation depth

Let \(V\) be a complete finite Laplace band containing the unit and a nonconstant function on a closed connected smooth manifold. Fix any positive-time heat \(K\) and define
\[
 \mathcal R_0=\mathbb R1,\qquad
 \mathcal R_j=\overline{\operatorname{span}}
       \{K^a(bv):b\in V,\ v\in\mathcal R_{j-1},\ a\ge1\}.
\]
These increasing spaces are independent of the positive step. Indeed each reduces \(K\), hence all energy projections. The product \(bv\) belongs to the closed span of its positive powers under \(K\) by applying \(1-(1-K)^m\) and passing to the limit. The energy-projection description is therefore independent of time.

**Theorem O5.** Suppose \(j\ge1\) and for every centered band basis letter \(f_p\),
\[
         \operatorname{rank}\big(\Pi_{\mathcal R_j}
                     M_{f_p}|_{\mathcal R_j}\big)<\infty.       \tag{O5.1}
\]
Then for each finite nonempty list of positive times there is a common finite-dimensional separated Euclidean comparison of the type in [O4](orders.md), with all composition gaps nonempty, through **\(2j+3\) observations**. It has an isometry on the full smooth-side Hilbert space, intertwines the listed heats, compresses each measured multiplication on the full space, and realizes actual multiplication followed by one step on all of \(\mathcal R_j\). The hypothesis is intrinsic to the record through \(2j+1\). No symmetry is needed.

The condition entails \(\dim\mathcal R_{j-1}<\infty\). Multiplication by a nonconstant eigenletter takes \(\mathcal R_{j-1}\) into \(\mathcal R_j\). The restrictions of \(\mathcal R_{j-1}\) to an open set where this letter does not vanish therefore lie in a finite-dimensional space. Restriction is injective on the algebraic sum of the energy components in \(\mathcal R_{j-1}\), by applying polynomials in the Laplacian on that open set to isolate each component and using eigenfunction unique continuation. This algebraic sum is dense. Condition (O5.1) is sufficient. Tensoring two factors covered by O4 can handle certain infinite-rank compressions as well.

## Proof

The only changes needed in O4 are in the construction of the levels and the treatment of bounded levels in the directed equations. Put \(W=\mathcal R_j\), \(H\) equal to the high spectral complement at the auxiliary cutoff \(R\), and now
\[
                      E=W\cap H,\qquad O=W^\perp\cap H .
\]
These are orthogonal complements in \(H\) reducing every heat. Their projections preserve smoothness since they commute with every power of the Laplacian and contract every spectral Sobolev norm. Use a low eigenbasis adapted to \(W\). In (O4.3) keep exactly the same column restrictions to \(E\).

Write \(A_{UV,p}=\Pi_U M_{f_p}|_V\) for \(U,V\) chosen among \(E,O\). By (O5.1) the \(EE\) operators have finite ranks bounded independently of the auxiliary cutoff. Their ranges consist of smooth vectors. Indeed the image of the dense finite spectral span in \(E\) is a dense linear subspace of the finite-dimensional range and hence equals it. Every such image is smooth by the projection observation.

Use the same nested spaces as in [O4 §2](orders.md) with the following changes.

* Put the two projections of every \(h_{pi}\) into their respective first spaces and include the ranges of all \(A_{EE,p}\) in \(E_1\).
* In \(E_k\) include \(A_{EO,p}O_{k-1}\). In \(O_k\) include both \(A_{OE,p}E_{\lfloor\sqrt{k-1}\rfloor}\) and \(A_{OO,p}O_{\lfloor\sqrt{k-1}\rfloor}\).

The heat and spectral-prefix clauses are unchanged. The counting proof works with
\[
 \begin{split}
 e(k)&\le C k^C(R^C+o(k)),\\
 o(k)&\le C k^C\big(R^C+e(\lfloor\sqrt{k-1}\rfloor)
                           +o(\lfloor\sqrt{k-1}\rfloor)\big).
 \end{split}
\]
Substitution gives the same polynomial estimate for \(e(k)+o(k)\). All four blocks have shell displacement at most one. This holds for the cross blocks by O4, for the \(OO\) block by the two bounds \(k\le i^2+1,\ i\le k^2+1\) for levels with a nonzero matrix entry, and for \(EE\) by self-adjointness and its range in \(E_1\). Heat tridiagonality and decay (O4.2) hold without change.

The frame construction uses all the \(A_p\) for the weighted Gram and works verbatim. The directed middle terms in (O4.4) are now
\[
                A_{EO,p} T_a\Pi_O q_i
                  + A_{EE,p} T_a\Pi_E q_i .
\]
The first term uses the same odd-to-even list construction, with the names referring now to the two indicated orthogonal spaces. The second can be nonzero only for \(\Pi_E q_i\) with a component in the first two levels, and lands entirely in level one. Indeed \(A_{EE,p}\) is self-adjoint and supported on \(E_1\), and \(T_a\) moves one level. Direct expansion of this term in the distinguished \(E\) basis therefore occurs only on bounded initial levels, costs polynomially many terms in \(R\), and meets the same exponential coefficient bound and all address requirements. Initial or filling rows involving these levels meet at most a fixed range of shells. No further multiplication request is generated. Thus [O2](orders_routing.md), [O3](orders_dictionary.md) and [O1](orders_replication.md) give (O4.1) with propagated multiplication on \({\rm low}\oplus E\), in particular on \(W\).

Each of two halves through \(j+1\) letters can now be propagated by the actual comparison. For \(2j+2\) a central nonempty gap kills the kernel errors on both ends. For \(2j+3\) use the compression on all of \(L^2\) at the middle letter. Units cover shorter words. Finally the Gram matrix of propagated halves through \(j\) is recovered with \(2j\) letters by reversing one half and concatenating the central waits. Its completion is \(\mathcal R_j\). Inserting a central letter recovers all forms of the compressed multipliers there, so (O5.1) is a property of the measured data. \(\square\)

## Arbitrary delays

Apply O5 to the [earlier delayed family](../equivalence_20261227b/six_late_delay.md). There \(\mathcal R_{j-1}\) is finite and an involution negates all centered band letters. In \(\mathcal R_j\), only the parity \((-1)^j\) can be infinite-dimensional, since words of the other parity use at most \(j-1\) centered letters. Every centered multiplier switches parity, giving (O5.1).

Consequently for each \(j\ge2\) there are examples in smooth dimension \(2^{j-1}+4\), and also in dimension four when \(j=3\), for which at a single positive step the following hold.

* Through \(2j-1\) a finite site set works.
* At \(2j\) infinitely many sites are necessary, and through \(2j+1\) a separated line works.
* At **both \(2j+2\) and \(2j+3\)** the least Euclidean dimension is finite and at least two.

The first two statements and the line exclusion are from the earlier proof. Finiteness in the last statement is new here. At a finite list of positive times the same final interval of possible minima holds by O5 and restriction to a single listed time. No higher-order threshold is asserted for these general delayed examples.
