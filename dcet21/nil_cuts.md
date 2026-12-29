# NT. Finite cut tests for the geometry of a torus carrier

## 1. An exact criterion using only weights and cuts

Take any rooted infinite connected graph \(Y\) with degree bounded by a fixed integer, and a visible rank \(d\ge1\). In the all-order setting of [NQ](nil_quotient.md) we ask whether the record can be supported over \(Y\), meaning by a regular map of its support into \(Y\). Equivalently one can ask for the [NI](nil_incidence.md) signed incidence test. The present theorem removes both the transport and the stochastic matrices from that test.

**Theorem NT.** Choose five positive integers \(L,J,K,M,d\) with \(M\ge2\), fixing \(d\) as prescribed. The finite polynomial tests below use only these integers and finite balls in \(Y\). An exact comparison in the regimes of NQ exists over \(Y\) if and only if, for some common \(L,J,K,M\), **every** finite level passes. No additional sequence of endpoint choices is needed. The property is \(F_\sigma\) on rooted bounded-degree graph space at fixed degree bound. It is independent of the root.

For the question whether there is a realization **quasi-isometric to \(Y\) with a common positive transition floor**, use \(L=1\) and the single extra family of inequalities (NT5) below. This is again necessary and sufficient. For a vertex-transitive \(Y\) the resulting support can be vertex-transitive as well. The unrestricted regular-map criterion does not itself retain a quasi-isometry class.

The theorem applies, in particular, to the open question at degree five for a visible rank-four flat torus and a nonabelian transitive support. At that growth degree it tests a single positive time, or an entire compact positive interval, with the same answer for every complete flat quotient band of the same visible rank. The assertion is a countable union of intersections of finite tests. A computable stopping bound for the intersections is not supplied.

### Finite levels

Write \(X=Y\times\{1,\ldots,L\}\) and write \(x\sim y\) when their \(Y\)-coordinates have distance at most \(J\), including identical coordinates. Let \(\Delta\) be any common upper bound for the sizes of these neighborhoods, including the point itself, depending just on the degree bound and \(L,J\). Write \(X_R\) for the slots over the graph ball of radius \(R\) at the fixed root. Choose
\[
   \theta=1-\frac{1}{M^2\Delta},\qquad
   C_u=M^{(1+|u|_1)^3},\qquad C'_u=M^{(1+|u|_1)^2}.
\]
At level \(N\ge1\), take nonnegative real variables \(s_u(x)\) on \(X_{N+J}\) for all \(u\in\{0,\ldots,N\}^d\). Write \(a=s_0\), \(m_u(E)=\sum_{x\in E}s_u(x)^2\) and \(m=m_0\). Use the following finite tests.
\[
 \begin{split}
  &m(X_0)\ge 1/M,\qquad
    s_u(x)\le C_u a(x),\qquad \#\{u:s_u(x)>0\}\le K,\\
  & m_u(X_{N+J})\le1,\qquad
    m_u(X_R)\ge 1-C_u^2\theta^{\lfloor R/J\rfloor}
                                  \quad(0\le R\le N).
 \end{split}                                                       \tag{NT1}
\]
For every \(E\subseteq X_N\), require
\[
  \sum_{x\in E,\ y\notin E,\ y\sim x}\min(a(x)^2,a(y)^2)
             \ge M^{-1} m(E)(1-m(E)).                            \tag{NT2}
\]
For every ordered coordinate-neighbor pair \(u,v\) in the label set and every \(E,F\subseteq X_N\), require
\[
  |m_u(E)-m_v(F)|\le C'_u
    \sum_{\substack{x\sim y\\\mathbf1_E(x)\ne\mathbf1_F(y)}}
                            s_u(x)s_v(y)\,c_a(x,y),              \tag{NT3}
\]
where
\[
      c_a(x,y)=\min\{a(x)/a(y),a(y)/a(x)\}
                              \quad(a(x)a(y)>0),                 \tag{NT4}
\]
and the corresponding summand is defined as zero if either root amplitude vanishes. All neighbors needed are in the available halo. The summand extends continuously over the allowed region by (NT1) and \(0\le c_a\le1\). The data determining these inequalities are finite rooted balls. To compute distances \(\le J\) between a point in \(X_N\) and another point, only \(Y\)'s radius-\((N+J)\) ball is needed. Overlap can be tested by setting every product of \(K+1\) different amplitudes at one site to zero. The comparisons and absolute values are finite semialgebraic constraints. Where denominators are used, separate the zero cases and clear positive denominators. Thus finite real feasibility suffices without any infinite-dimensional variable.

In the floored quasi-isometry-class version take \(L=1\) and require
\[
            a(x)\le M a(y)\qquad
         \text{on every oriented nearest-neighbor pair in } X_{N+J}.
                                                               \tag{NT5}
\]

## 2. Necessity

Take a witness from NI and embed its vertices injectively in \(X\) using its regular map into \(Y\) and a bounded multiplicity index. Extend all vectors by zero. Increase \(J\) to bound the projected jumps of both the root matrix \(B\) and all matrices \(R\). The first positive mass might not lie over the fixed root. Reassign one site there, adding another slot if needed and increasing the finite jump bound by its old distance from the root. Let \(s_u=\sigma_u\) in this indexing. On the positive root support, \(B^k a=a\) and entrywise nonnegativity and symmetry give
\[
                 0\le B^k(y,x)\le c_a(x,y).
\]
Summing the signed margins on \(E\) and \(F\), the terms with both endpoints inside cancel, and only the discrepancies of their indicators remain. This proves (NT3) by (NI2) upon increasing \(M\). The same bound (NI2) on each edge of a monotone label path from \(0\) gives \(s_u\le C_u a\) by induction, since \(B^D a=a\) and the exponents sum to at most a constant times \((1+|u|_1)^3\). The remaining pointwise conditions of (NT1) follow directly.

The spectral gap of \(B\) applied to \(a\mathbf1_E\) gives
\[
    \sum_{x\in E,\ y\notin E} a(x)B(x,y)a(y)
                             \ge \gamma\,m(E)(1-m(E))
\]
for some \(\gamma>0\). These terms are bounded by \(\min(a(x)^2,a(y)^2)\), proving (NT2). Now apply (NT2) to \(X_R\). Each omitted site contributes at most \(\Delta\) times its mass and belongs to \(X_{R+J}\). As \(m(X_R)\ge1/M\), one obtains
\[
              1-m(X_{R+J})\le\theta (1-m(X_R)).
\]
Iteration gives the tail bound of (NT1) for \(a\), and the other bounds follow from pointwise domination. All finite restrictions therefore pass with a common choice of the four parameters.

For the strengthened question use the scalar floor-preserving construction in [NI3](nil_incidence.md). Its root masses are uniformly comparable at distance one on \(Y\), with uniform spectral gap for a bounded-jump root step. Thus the test passes on \(Y\) with \(L=1\) and (NT5), on increasing \(M\) as needed.



## 3. Limit weights and a root chain

Use any witnesses at increasing levels with the same constants. All amplitudes are bounded by one. A diagonal subsequence gives coordinatewise limits for each fixed label and site. Every finite pointwise and cut test holds in the limit by continuity of the summands. For each fixed \(u\), the lower bounds on \(m_u(X_R)\) tend to one and the total mass is at most one by finite subsums. Thus each limit vector has norm one. Bound (NT1) ensures that the support of every vector lies in \(A=\{a>0\}\), and zero slots can be discarded. Every occupied site has at most \(K\) incident labels by finite products. Tests (NT2) and (NT3) extend to arbitrary subsets by approximation with larger finite balls. The first boundary sum is bounded by \(\Delta\sum_x a(x)^2\). The second is bounded by a constant times \(\Delta\) by Cauchy–Schwarz and the unit norms of \(s_u,s_v\).

Give \(A\) all the edges of \(\sim\) between its distinct points. A disconnected component would have positive mass and zero boundary, contrary to (NT2). Define a reversible transition on this graph by
\[
     P(x,y)=(2\Delta)^{-1}\min\{1,a(y)^2/a(x)^2\}\quad(y\sim x,\ y\ne x)
\]
and complete by holding. Its symmetric counting matrix \(B\) has diagonal at least \(1/2\), is positive semidefinite and fixes \(a\). All its nonloop entries on \(\sim\) equal \(c_a(x,y)/(2\Delta)\). It has a strict gap. Here are details that avoid any assumptions at infinity. Define flows \(w_{xy}=a(x)^2P(x,y)\). For sets of mass at most \(1/2\) the outward flow is at least \(\kappa m(E)\) by (NT2), where \(\kappa=1/(4M\Delta)\). For a nonnegative function \(g\) supported on such a set, integrate over the superlevels of \(g^2\). This gives
\[
 \kappa\|g\|_{L^2(m)}^2
 \le\tfrac12\sum_{x,y} w_{xy}|g(x)^2-g(y)^2|
 \le\big(\mathcal E(g)\big)^{1/2}\sqrt2\|g\|_{L^2(m)},
 \qquad
 \mathcal E(g)=\tfrac12\sum_{x,y} w_{xy}|g(x)-g(y)|^2 .
\]
For general real \(g\), subtract a median and take the two nonnegative parts. Their energies sum to at most \(\mathcal E(g)\) and their squared norms sum to at least the variance of \(g\). Thus \(\mathcal E(g)\ge(\kappa^2/2)\operatorname{Var}_m(g)\), as required.

## 4. Signed transport from the cut inequalities

Fix an unordered adjacent pair \(u,v\). Set
\[
                 b_{xy}= C'_u\,s_u(x)s_v(y)c_a(x,y)
                                    \mathbf1_{\{x\sim y\}}
\]
as capacities on the bipartite graph from \(I_u\) to \(I_v\), with slots on the two sides considered distinct. We seek a signed edge flow \(\xi_{xy}\) of magnitude at most \(b_{xy}\), and margins \(m_u,m_v\). For real finitely supported test values \(r_x,t_y\), (NT3) gives
\[
  \left|\sum_x r_xs_u(x)^2-\sum_y t_ys_v(y)^2\right|
                 \le\sum_{x,y} b_{xy}|r_x-t_y|.                 \tag{NT6}
\]
Indeed integrate over common scalar superlevels of \(r,t\). Negative levels may have infinite supports, for which the extended cut test is available. The total masses are equal, so subtracting the common lower endpoint of the integration has no effect on the discrepancy.

For any finite list of margin equations the capacities determine a finite box of allowed edge flows on all incident edges. Its image under the signed divergence map is compact, convex and symmetric. Its support function is exactly the right-hand side of (NT6) on tests supported on the selected list, with the right margin entered with negative sign. Separation implies feasibility of all those equations together. Diagonal extraction over increasing lists yields a flow satisfying every equation, because every incidence has only finitely many neighboring slots. Divide by \(s_u(x)s_v(y)\) to get \(R_{v,u}\), and take the transpose for the opposite orientation. Then (NI1) holds. Entrywise
\[
        |R_{v,u}|\le 2\Delta\, C'_u B .
\]
The same estimate for the reverse uses an adjusted common exponential constant, since neighboring heights differ by at most one. This is precisely (NI2) for \(D=1\), including boundedness of the matrices by domination. The root and the incidence data now pass NI. This proves sufficiency.

With (NT5), connectedness of \(Y\) and the mass at its root imply that every site is occupied by \(a\). The matrix \(P\) has a positive floor since ratios at distance \(J\) are bounded, and its support is a graph power of \(Y\). NI and NQ give the strengthened conclusion. This finishes the proof. \(\square\)

## 5. Why the compactness is compatible with hidden cutoff obstructions

At fixed integers, each finite test is a property of a finite rooted ball, hence clopen in the local topology on rooted bounded-degree graphs. The intersection over levels is closed. The countable union over \(L,J,K,M\) is \(F_\sigma\). For any fixed degree bound the ambient rooted graph space is compact by the finite choices of each ball and diagonal extraction. Infinite connectedness is automatic in its subspace of graphs with a vertex at every integer radius, a closed condition. Thus the fixed-constant tests are compact there.

This assertion varies **the geometry** of a carrier for a fixed flat visible-rank problem. [R2](../dcet2/recognition.md) instead varies arbitrary word entries and tests exact cutoffs in the given steps. The new proof discards the hidden step and realizes the data again by a different positive construction, using (NI7) and the strictly positive continuum kernel. It does not place arbitrary hidden endpoint problems in an \(F_\sigma\) class. Integer constants can be large and the theorem asserts no finite-time decision algorithm for rejecting every choice.


## 6. Small exact checks

The [rational diagnostics](nil_checks.py) check a family of signed transports on a single label square with different path products, the normalized profile equations for both paths, a three-edge instance where signed flow is necessary with the specified support, and the two orientations of cosine-orbit filtering on a finite frequency patch. They do not decide the existence problem on any infinite critical target.
