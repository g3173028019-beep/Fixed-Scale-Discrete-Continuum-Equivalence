# Every larger intrinsic placement dimension can occur

A larger ambient dimension can be obtained by appending zero coordinates. A stronger assertion requires the graph itself to force the extra coordinates.

Use bounded observed functions, a finite nonempty list of reversible stochastic steps with common strictly positive stationary probability, a complete band at each cutoff \(\beta_i>0\) containing the simple constant, and prescribed stationary words with any specified finite orders or all orders. Include positivity of the operators, commutation or a uniform positive floor on nonzero transition probabilities if desired. The steps are listed operators. There is no semigroup condition on unobserved directions. The geometry requires a prescribed positive separation and some finite jump cap. Denote by \(G\) the union of their nonloop supports and by \(e(G)\) its intrinsic least positive placement dimension as in [Theorem P](placement.md).

**Theorem PR.** If the least dimension over all admissible comparisons is a finite integer \(m\), the set of finite values of \(e(G)\) for individual comparisons is exactly
\[
                  \{m,m+1,m+2,\ldots\}.
                  \tag{PR1}
\]
There is also an admissible bounded-degree graph of infinite placement dimension when the Euclidean restriction is dropped. If multiplication errors on the whole reached space must be compact, the theorem still holds with that requirement. The result presumes that hidden directions are allowed. It need not apply to an isomorphism of full algebras, a prescribed support or a specified jump cap.

## 1. Fast reversible steps on arbitrary bounded-degree graphs

**Lemma PR1.** Let \(H\) be any connected finite or countably infinite graph of bounded degree. For every \(\epsilon>0\) there exists a stochastic reversible positive semidefinite step \(Q\), with strictly positive stationary probability \(\nu\), nonloop support exactly \(H\), positive diagonal and
\[
               \|Q|_{\mathbf1^\perp}\|<\epsilon.
               \tag{PR2}
\]
Its positive entries have a common positive floor, which can depend on the degree bound and \(\epsilon\).

**Proof.** A single vertex is immediate. Otherwise let \(D\ge1\) bound degree, fix an origin \(o\), write \(h(x)=d_H(x,o)\) and choose a parent from height \(h(x)-1\) at each nonroot. Use masses proportional to \(q^{h(x)}\) with \(0<q<1/(2D)\). They are summable. First give a preliminary step \(K\) the following off-diagonal entries.

* On parent edges the step toward the parent has probability \(1-2Dq\), and the reverse probability is \(q(1-2Dq)\).
* On each other edge use \(q\min(1,\nu(y)/\nu(x))\) from \(x\) to \(y\).

Complete with holding. These probabilities satisfy detailed balance. The total off-diagonal rate of a nonroot is at most \(1-2Dq+(D-1)q<1\). Its holding lies between \(Dq\) and \(2Dq\). At the root the holding is at least \(1-Dq\).

Conjugate by multiplication by \(\sqrt\nu\) to counting coordinates. The off-diagonal entries of the symmetric matrix are \(\sqrt{K(x,y)K(y,x)}\le\sqrt q\). Thus the matrix is within \(a_q=D\sqrt q+2Dq\) of the orthogonal projection onto the root by the row and column sum test. Its normalized stationary vector is \(\sqrt\nu\) and its squared mass outside the root is \(O_D(q)\). The two rank-one projections differ in norm by \(O_D(\sqrt q)\). Hence the off-constant norm of \(K\) tends to zero. Also \(K\ge -a_q I\). Take
\[
                    Q=(K+a_q I)/(1+a_q)
\]
for a sufficiently small fixed positive \(q\). This gives (PR2). Possible off-diagonal probabilities form a finite set, since adjacent heights differ by at most one. The holding bounds above prove the floor. \(\square\)

## 2. The support of the tensor construction

Fix an admissible comparison on \(G\). On \(G\times H\), use the product probability, pull every band function back from the first coordinate, and take the steps \(P_i\otimes Q\) with \(\epsilon<\min_i\beta_i\). The space constant in the second variable carries the original process. Its orthogonal complement has operator norms less than all required cutoffs. The band is therefore still complete with precisely the same eigenvalues and multiplicities. All observed words are unchanged, including ones with adjacent observed factors at equal instants if required. Commutation and positive semidefiniteness pass to the tensor steps when imposed on the original list. A common positive floor for the list multiplies by the floor in Lemma PR1.

Any closed subspace generated from the unit by observed multipliers and steps stays in the constant-in-\(H\) space. A prescribed isometry onto a reached subspace lifts by \(u\mapsto u\otimes\mathbf1\). Its multiplier errors lift by the same bounded isometry, preserving compactness and the singular values. This assertion concerns errors from the reached space into the ambient space.

Write \(X\) for the resulting support. Every edge projects to at most one step in either factor. Any move in \(G\) lifts with the second coordinate fixed, using the positive diagonal of \(Q\). To move in \(H\) alone, use any positive move of one \(P_i\) from the current vertex and return by reversibility. Make the \(H\)-move on the first step and hold on the second. This costs at most two, also when the chosen move is a loop. Therefore
\[
 \max(d_G,d_H)\le d_X\le d_G+2d_H,
 \qquad
 V_G(r)V_H(r)\le V_X(3r)\le V_G(3r)V_H(3r).
 \tag{PR3}
\]
In particular \(\rho(X)=\rho(G)+s\) whenever \(V_H(r)\asymp r^s\). Independent separated placements give \(e(X)\le e(G)+e(H)\) when both are finite.

## 3. Forcing the desired integer

Choose \(G\) realizing the record with \(e(G)=m\), so \(m-1\le\rho(G)\le m\) by Theorem P. Fix \(n>m\) and put \(s=n-m\).

* If \(\rho(G)>m-1\), take \(H=\mathbb Z^s\). The product admits an \(n\)-coordinate placement, and \(\rho(X)>n-1\) excludes all smaller integers.
* If \(\rho(G)=m-1\), take \(H\) with \(V_H(r)\asymp r^{s+1/2}\). One choice is an integer ray with a copy of \(\mathbb Z^s\) attached at its origin to each square-numbered vertex. An interval of length \(2r\) meets \(O(\sqrt r)\) squares, and even a ball starting in an attached lattice meets at most one further partial lattice outside that interval. Each contributes \(O(r^s)\) vertices. At the origin the squares up to \(r/2\) give the matching lower bound. Now \(\rho(X)=n-1/2\). Both bounds of Theorem P force \(e(X)=n\).

This includes a finite optimal support with \(m=1\) and \(\rho(G)=0\). The extra infinite value follows by using an infinite binary tree as \(H\). This proves Theorem PR. \(\square\)

More generally, starting from any comparison with exponent \(\rho\), the same tensor argument attains every real exponent at least \(\rho+1\). Use ordinary lattices for integers \(s\ge1\). For exponent \(s+\alpha\) with \(s\ge1\) an integer and \(0<\alpha<1\), attach the lattices at \(\lceil j^{1/\alpha}\rceil\) instead of squares. An interval of length \(2r\) meets \(O_\alpha(r^\alpha)\) such points by concavity of \(t^\alpha\). The matching lower bound holds at the ray's origin.

For the complete first square four-torus band at one positive step and all positive-gap orders, the unrestricted minimum is five by [the visible-rank theorem](../dimensions_20261227/duality_max_quotients.md). Consequently every integer from five onward occurs already as the intrinsic minimum of some comparison of that **same** record. [The sharpness examples](placement_examples.md) also show how to force different intrinsic minima while keeping the same uniform growth order. These observations do not identify extra microscopic directions from the measured data.
