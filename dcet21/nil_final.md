# NF. A finite integer certificate for the critical signed problem

## 1. Normalizing the question

Take \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\), \(d\ge3\), with the coordinate word metric. In particular \(d=4\) gives the degree-five support problem. We ask for a support **quasi-isometric** to \(Y\), including a transitive realization if possible, with an all-order exact comparison at a single positive step for any given complete flat quotient band of visible rank \(d\). By [NI3](nil_incidence.md) and [NQ](nil_quotient.md), existence is independent of the choice of band and time. It is equivalent to existence on a finite blow-up of a power of \(Y\) throughout an arbitrary compact positive interval. Below we give a reduction using finite integer certificates of polynomial bit size, without quantifier elimination or continuous variables.

**Theorem NF.** There is such a model exactly when there is one choice of positive integers \(L,J,K,M\), \(M\ge2\), and one sequence of positive integer lower-bound witnesses \(b_0,b_1,\ldots\) as specified in Section 4, for which the finite integer tests below pass at arbitrarily large integers \(n\). Each test has a certificate of size polynomial in the **value** of \(n\), checkable with polynomially many integer arithmetic operations of polynomial bit length. The degree of this polynomial may depend on \(d\), and its constants on the fixed parameters. The test refers to bounded balls in the carrier. Passing it at every sufficiently large \(n\) is equivalent. The model produced has a transitive actual support.

In either of two important cases there is **no witness sequence**. With the additional requirement of a common positive probability floor on positive entries, take \(L=1\) and the additional neighboring ratio condition as specified below. For arbitrary regular placement of the support into \(Y\), with no quasi-isometry requirement, omit the sequence and the positivity test over each location, retaining arbitrary \(L\). In these two cases the same certificate uses just four fixed integer bounds and the finite arrays at each \(n\).

## 2. A local criterion for the root gap

Write \(X=Y\times\{1,\ldots,L\}\), \(X_n\) for slots over the radius-\(n\) origin ball, and \(x\sim y\) if their location distance is at most \(J\). Include each loop, and let \(\Delta\) bound the neighborhood cardinalities. For a positive probability mass \(m\) on \(X\) and a root \(o\), the following local flow inequalities replace the gap condition of [NT](nil_cuts.md):
\[
 \begin{split}
   &F_{xy}=-F_{yx},\qquad F_{xy}=0\quad(x\not\sim y),\\
   &|F_{xy}|\le M\min\{m(x),m(y)\},\\
   &\sum_{y\sim x}F_{xy}=m(x)\quad (x\ne o).
 \end{split}                                                     \tag{NF1}
\]
In particular, every finite cut has the inequality
\[
  \sum_{x\in E,\ y\notin E,\ y\sim x}\min\{m(x),m(y)\}
      \ge M^{-1}m(E)(1-m(E)).
\]
For sets avoiding the root one can drop the factor \(1-m(E)\), and for sets containing it apply the same estimate to the complement. Sums are absolutely convergent by the flow bound and bounded degree. These estimates imply exponential lower tails \(m(X_R)\ge1-\theta^{\lfloor R/J\rfloor}\), where \(\theta=1-1/(M\Delta)\), provided \(o\) belongs to \(X_0\). Indeed apply the stronger bound to the outside of \(X_R\), charging the boundary to \(X_{R+J}\setminus X_R\) at most \(\Delta\) times.

Conversely, if the root law has the cut estimate of NT, then increasing \(M\) by a factor depending on \(m(o)^{-1}\) gives the stronger inequality for every set avoiding \(o\). This yields (NF1). To see this, give each undirected edge the capacity \(M\min(m(x),m(y))\). The prescribed functional on finitely supported potentials zero at \(o\) is \(\phi\mapsto\sum_x m(x)\phi(x)\). Its absolute value is at most the sum over edges of capacity times \(|\phi(x)-\phi(y)|\), by integration over the positive and negative superlevels. On each finite set of divergence equations this is exactly the support-function criterion for membership in the image of the edge capacity box under the divergence map, as in NT Section 4. Finite-dimensional separation gives feasibility, and diagonal extraction gives a common flow. This proof also works for nonnegative \(m\), omitting zero slots from the positive support.

## 3. Finite integer tests

For each \(n\ge1\) take slots \(X_{n+J}\) and labels \(u\in\{0,\ldots,n\}^d\). Write \(C_u=M^{(1+|u|_1)^3}\), \(C'_u=M^{(1+|u|_1)^2}\). Use the following finite system with a tolerance convention stated below.

* At each slot take amplitudes \(s_u(x)\in[0,1]\) with at most \(K\) nonzero, \(a(x)=s_0(x)\), and set \(m(x)=a(x)^2\). Choose \(o\in X_0\) with \(m(o)\ge M^{-1}\). Require
\[
 s_u(x)\le C_u a(x),\qquad
 \sum_{X_{n+J}}s_u^2\le1,\qquad
 \sum_{X_R}s_u^2\ge1-C_u^2\theta^{\lfloor R/J\rfloor}
                         \quad(0\le R\le n).
\]
* Use (NF1) on the available edges, imposing the divergence equation only on \(X_n\setminus\{o\}\). For every location \(y\) up to radius \(n\), require that the sum of \(m\) over all its slots is **positive**. For the unrestricted test this last condition needs a compact replacement, supplied in Section 4.
* For each unordered neighboring pair \(u,v\), choose the orientation with smaller \(|u|_1\) first. Take real numbers \(r_{yx}\in[-C'_u,C'_u]\) on \(x\sim y\) within the available slots, separately for each pair. Require
\[
    |r_{yx}|a(y)\le C'_u a(x),\qquad
    |r_{yx}|a(x)\le C'_u a(y),
\]
\[
      \sum_{x\sim y} r_{yx}s_u(x)=s_v(y),\qquad
      \sum_{y\sim x} r_{yx}s_v(y)=s_u(x).
\]
Use each equation of the second line only when its free index lies in \(X_n\). No support distinction is needed for zero entries. At the limit project the matrix onto the positive supports of its two vectors. This preserves the vector equations.
* For the floored version require \(L=1\) and \(a(x)\le M a(y)\) in both directions on nearest-neighbor edges in \(X_{n+J}\).

The certificate uses all the displayed variables on the grid \(2^{-n^2}\mathbb Z\). The bounds \(0\le s_u\le1\), overlap, absolute coordinate caps, symmetry of \(F\), and index restrictions are exact. For the flow use the exact cap \(|F_{xy}|\le M\). All other tests are applied after dividing each scalar inequality or equality by the maximum of 1 and the absolute values of its coefficients and constant term, with the convention below on large matrix coordinates. The allowed violation in an inequality and absolute residual in an equality is \(2^{-n}\) after normalization.

For precision about the large matrix entries, record \(r_{yx}/C'_u\) on the grid in \([-1,1]\), use the corresponding \(r_{yx}\) in the formulas, then normalize coefficients as just specified. Thus all the input grid coordinates have a uniform bound at fixed \(M\). Absolute values and minima can be expressed by both signed inequalities or both upper bounds. The padding makes all tests local except for the displayed finite mass sums. Each polynomial has degree at most two.

## 4. Removing the strict positivity requirement


For the unrestricted quasi-isometry class choose one sequence of positive integers \(b_R\). At level \(n\), for \(0\le R\le n\) with \(b_R\le n\), require
\[
        \sum_{x\text{ over }y}m(x)\ge2^{-b_R}
                                  \qquad(d_Y(y,1)\le R).          \tag{NF2}
\]
Use the same tolerance convention. Only the truncated list \(\min(b_R,n+1)\) up to \(n\) is read. Thus each level has polynomially many bits even if the eventual integer values grow without an explicit bound. The same sequence is needed across levels, and the statement does not eliminate that quantifier for the unrestricted quasi-isometry class. For the positive-floor version, (NF2) can be omitted since the nearest-neighbor ratios propagate the root lower bound. For regular placement without coarse surjectivity omit (NF2) and also the requirement of positive mass over every single location.

## 5. Proof of the reduction

Use [NI3](nil_incidence.md) for the exact coarse class, [NI](nil_incidence.md) for regular placement only, and the one-time equivalence of [NQ](nil_quotient.md) at growth degree \(d+1\). A positive witness puts its vertices in \(L\) slots per location for a sufficiently large \(L\), using its own finite blow-up in the coarse-class question. For regular placement only, one may move one vertex to the root at a finite change of the jump bound and multiplicity. Enlarge \(J\) to include all projected jumps of the root and all signed transports. Extend by zero on unused slots. Use the inequalities of [NT](nil_cuts.md), with a suitable increase of \(M\), and the root flow construction above. In particular entrywise \(B^D(y,x)\le\min(a(x)/a(y),a(y)/a(x))\) on supported slots gives exactly the two weighted bounds on \(r\). The flow tail and \(s_u\le C_u a\) give the displayed mass lower estimates. In the coarse-class version the positive support maps onto the chosen locations, so each finite \(X_R\) allows a finite lower witness \(b_R\). With a floor take the scalar witness of NI3 and the ratio inequalities.

Rounding toward zero to mesh \(2^{-n^2}\), using the same choice for antisymmetric pairs with opposite signs, respects all exact support and grid bounds. The normalized tests have bounded coefficients, bounded variables and at most polynomially many terms. The rounding error in each is \(O_{L,J,K,M,d}((1+n)^C 2^{-n^2})\) for a fixed \(C\), hence less than \(2^{-n}\) for all sufficiently large \(n\).

Conversely take any sequence of passing levels tending to infinity with the same bounds and, where applicable, the same sequence \((b_R)\). Extract coordinatewise on the countable family of bounded grid coordinates using a diagonal subsequence, first fixing the root slot. Every fixed scalar local test involves finitely many variables and a fixed normalization independent of the growing level. Thus it passes exactly at the limit. The upper mass bound passes by finite subsums, and the lower bounds on each \(X_R\) imply norm one by letting \(R\) grow at fixed label. Overlap is closed since \(K+1\) positive limit amplitudes would already be positive in each sufficiently late test. The other amplitudes vanish at zero-root slots by domination. Delete these slots. The root flow gives a connected remaining graph with a positive semidefinite gapped Metropolis step as in NT Section 3. After projection onto the two positive supports, the \(r\)'s give (NI1) and (NI2), since their absolute entries are dominated by \(2\Delta C'_u\) times the symmetric root step, using (NT4). For (NF2), each fixed \(b_R\) is eventually used and survives in the limit. The remaining graph is then coarsely onto \(Y\) by a regular map, and NI3 gives a finite blow-up of a graph power of \(Y\). This step converts a coarsely onto regular placement to a genuine quasi-isometry **of a new model**. In the floored version the root probabilities are uniformly comparable across each bounded jump and all locations survive without (NF2). This proves all the existence equivalences.

There are \(O_{d,L,J}((1+n)^{d+1})\) slots and \(O_d((1+n)^d)\) labels. Retaining only the \(K\) nonzero indices at each slot is optional. Even storing every label and incident matrix entry uses \(O((1+n)^{2d+1})\) grid coordinates. The powers \(C_u,C'_u\) need \(O_M((1+n)^3)\) bits, and the rational tail powers have linear bit size. For the word ball one may enumerate integer coordinates using the quadratic bound on the central coordinate and linear bounds on the others, and generate distances by breadth-first traversal. All checks, including the mass sums and all products, consequently have polynomial bit complexity for each fixed parameter choice. No finite bound on how far to continue the tests is asserted. \(\square\)

## 6. Remaining obstruction

The finite-component multiplicity bounds in [PF](power_final.md) and the persistent cohomology requirement in [NO](nil_cohomology.md) apply to the nonzero limiting transports of these certificates. The reduction leaves existence open for \(d=4\) on \(\mathbb H_3(\mathbb Z)\times\mathbb Z\). Its gain over NT is local verification by finite integer arrays in polynomial bit complexity and the explicit distinction between a regular placement and an actual transitive support.
