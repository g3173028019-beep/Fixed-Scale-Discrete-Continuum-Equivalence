# NP. Compact eigenvectors forced by the critical torus record

Let \(d\ge3\), \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\). Take any exact all-order comparison for the complete first square \(d\)-torus band at one fixed positive time \(t\), with all strictly positive integer waits. More generally take a complete finite band containing lattice-basis characters of any flat \(d\)-torus. Use the unital Gram isometry \(U\) on the full reached space and assume the physical support \(X\) admits a regular map to \(Y\). This includes every comparison whose support is quasi-isometric to \(Y\). Use counting coordinates for the reversible step \(P\), with \(r_p=U\chi_p\) in these coordinates, \(\chi_p\) the character at \(p\in\mathbb Z^d\), \(P r_p=b_p r_p\), \(b_p=e^{-tQ(p)}\), \(Q\) positive definite. For an observed coordinate phase let \(g_j\) denote its representative in probability coordinates, so multiplication by it has the same diagonal in counting coordinates.

**Theorem NP.** There are constants \(C,c>0\) and an integer \(D\) with the following properties. Every \(X\)-ball of radius \(C R\), \(R\) sufficiently large, contains at least \(c R^d\) mutually disjoint nonzero eigenvectors of \(P\), each supported in a ball of radius \(D\), with eigenvalues in
\[
                            [e^{-CR^2},e^{-cR^2}].
\]
Each vector is a restriction of a transported character to a finite set. For any prescribed finite label radius \(l\) the vectors can be taken as the central members of families satisfying the exact propagated phase equations on a translated radius-\(l\) label ball. The constants may then depend on \(l\). When there is a common comparison for several times with uniform jumps in \(X\), the eigenvector families are simultaneous.

**Proof.** By [KM](../dimensions_20261227/kernel_mixed.md), uniform growth \(O(R^{d+1})\) at a single step forces uniformly bounded individual Fourier support of every evaluation row. Indeed the uniform ball bound for \(Y\) transfers by the regular map, and unbounded row sizes in KM would force at least \(cR^{d+2}\). Form the states \((x,p)\) with \(r_p(x)\ne0\), so there are uniformly boundedly many over each \(x\). Include all \((x,0)\) since the root masses are positive. Join any states at physical distance at most two and label distance at most one, retaining different states over the same physical site or the same label. Their location map to \(Y\) is regular and the label map is a Lipschitz quotient on each connected component. Indeed for \(q=p+e_j\),
\[
            P M_{g_j}P r_p=b_p b_q r_q,\qquad
            P M_{\overline g_j}P r_q=b_p b_q r_p .
\]
The first identity gives a lift to the previous label from every nonzero output, and the second gives the forward lift. These follow by the all-order Gram equations. Distances for several steps can be taken in the union support.

Fix \(l\ge1\). By [NC](../dcet21/nil_collapse.md), there is a constant \(D_0\) such that from any state one reaches within \(D_0\) incidence steps a state \(a\) whose component \(C_a\) over the label ball \(B(\pi(a),l)\) has diameter at most \(D_0\) in the incidence graph. This is exactly the contrapositive of the uniform large-ball exclusion with \(T=l\). The component is finite and contains a state of every label in that ball, by path lifting. Define
\[
                v_p(x)=r_p(x)\mathbf1_{\{(x,p)\in C_a\}}
                         \qquad (p\in B(\pi(a),l)).
\]
Then \(P v_p=b_p v_p\) on the entire physical space. In fact all nonzero \(p\)-entries on the input of any single row of \(P\) are within distance two of one another. If one belongs to \(C_a\), they all belong, and any nonzero \(p\)-entry at the output itself belongs as well. If none belongs, the truncated row gives zero, and a nonzero retained output would contradict the original eigen-equation and positivity of \(b_p\). The identical argument with the labels \(p,q=p+e_j\) at the input and output shows
\[
              P M_{g_j} v_p=b_q v_q,\qquad
              P M_{\overline{g_j}}v_q=b_p v_p
\]
when both labels belong to the ball. In particular the vectors have equal norms by adjunction and the eigen-equations. All these identities hold separately for every step of the union. Their supports lie within bounded physical distance of the starting state since each incidence step costs at most two.

From a fixed physical center start at label zero and lift separately to each \(p\) with \(R\le|p|_1\le2R\). Apply this construction at each endpoint. Each selected central label differs by at most \(D_0\) from its original \(p\), so at least \(c_1R^d\) distinct central labels occur, all of norm comparable to \(R\). Each selected physical center can occur only boundedly often among these distinct labels, by bounded row support. Choose greedily a separated sublist of centers with mutual distance greater than \(4D_0+2\), still of cardinality at least \(c_2R^d\) by bounded degree. Their families have disjoint support in the claimed ball. Positive definiteness gives the asserted eigenvalue bounds. \(\square\)

## Consequences for the actual physical matrices

Write \(P_B\) for a principal compression to a finite ball, and \(\operatorname{pdet}\) for the product of its nonzero eigenvalues, using multiplicities and the empty product one. The vectors in NP remain eigenvectors of the compression. All other eigenvalues have modulus at most one by contractivity. Therefore at every physical center
\[
            |\operatorname{pdet}P_{B_{C R}}|
                                   \ \le\ \exp(-c' R^{d+2}).
\]
The same bound holds in probability coordinates by diagonal similarity of the compression. Since \(|B_{CR}|\le C'R^{d+1}\), finite mean bounds on the negative logarithms of the nonzero absolute eigenvalues along even one sequence of expanding balls are impossible. No compactness or invertibility assumption on \(P\) enters the estimate.

In particular **a finite alphabet of transition probabilities is impossible**. A bounded-radius principal compression has uniformly bounded size. With a finite alphabet there would be only finitely many such matrices in probability coordinates up to ordering, so their nonzero eigenvalues would be bounded away from zero. This contradicts NP on the individual supports of radius \(D\). The same argument works whenever these bounded-radius compressions have a uniform gap around zero after discarding exact zeros. For a common model on the standard first four-torus band one needs order \(R^4\) disjoint bounded-size witnesses contributing order \(R^6\) to the negative logarithmic sum in each sufficiently large radius-\(O(R)\) ball.

This is an obstruction for actual transition matrices under the specified coordinate-phase assumption. The finite-step transfer of [NQ](../dcet21/nil_quotient.md) replaces one comparison by a new one, so a conclusion about individual original entries on an arbitrary quotient would require additional argument. A common lower bound on the positive entries by itself does not give a uniform lower bound on nonzero eigenvalues of fixed-size compressions. Thus NP alone leaves the arbitrary-coefficient critical support question open.
