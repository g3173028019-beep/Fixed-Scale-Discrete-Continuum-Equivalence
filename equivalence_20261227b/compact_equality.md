# A necessary delocalization theorem at the critical exponent

27 December 2026. The lower bound \(n\ge 3d+1\) in [KF](../dimensions_20261227/kernel_freedom.md) uses linear independence of translated heat rows. Here we study equality. The conclusion is a restriction on every equality realization. It does not yet exclude equality. The stronger lower bound for the particular circuit architecture in [RCT](review_compact.md) has different hypotheses.

## 1. Monomial coordinates and a statement independent of circuit design

Use a basis of signed observed phases on a flat \(d\)-torus, \(d\ge1\). In the notation of KF the operators \(U,X,T\) on unrestricted Fourier sequences give invertible monomials
\[
       A_g=U^b X^w T_v,\qquad
       g=(b,v,w)\in \Gamma=\mathbb Z\times\mathbb Z^d\times\mathbb Z^d .
\]
They obey \(A_g A_h=c(g,h)A_{gh}\) with nonzero scalars, where
\[
       (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v).
 \tag{CE1}
\]
Indeed \(T_v U T_{-v}=e^{-Q(v)}X^vU\) and \(T_v X^{w'}T_{-v}=e^{-2D(v,w')}X^{w'}\) for energy \(Q(p)=D(p,p)\). Put \(s_\nu=(1,\nu,\nu)\) for \(\nu\in\{0,\pm e_1,\ldots,\pm e_d\}\). Multiplication on the **left** by \(A_{s_\nu}\) is, up to a nonzero scalar, the observed row operation \(T_\nu U\). Thus with \(h_x\) the site rows,
\[
                  A_{s_\nu} h_x\in
                    \operatorname{span}\{h_y:y\in B_1(x)\}.
 \tag{CE2}
\]
No inverse step of the physical chain is used.

Let \(G\) be the real group with law (CE1), equipped with a right-invariant Carnot distance \(\rho\) and dilations \(\delta_t(b,v,w)=(tb,tv,t^2w)\). Its homogeneous dimension is \(m=3d+1\). The horizontal layer consists at the identity of the \(b,v\) directions, and their brackets span the central \(w\) layer. One can use the path distance for the right translates of the Euclidean horizontal norm. In these coordinates the group distance to zero is comparable to \(|b|+|v|+\sqrt{|w|}\). Indeed a horizontal path of length \(l\) changes \(b,v\) by at most \(l\) and gives central change \(O(l^2)\) from the identity. Horizontal segments followed by rectangular commutator loops achieve the reverse bound. Lebesgue measure is Haar measure and balls have volume a constant times \(r^m\). Write \(B^G_r(g)\) for the corresponding balls.

Given any linear functional \(\lambda\) on unrestricted sequences, form the scalar arrays
\[
           a_y(g)=\lambda(A_g^{-1}h_y),\qquad g\in\Gamma .
 \tag{CE3}
\]
Only the finite-dimensional restrictions used in a given test need be chosen. In particular a functional chosen on a finite-dimensional span can be extended algebraically. The arrays of an arbitrary vector in place of \(h_y\) transform under left multiplication by \(A_s\) by a shift \(g\mapsto sg\) and nonzero scalar factors, by (CE1). These shifts multiply with the same cocycle as the \(A_s\).

**Theorem CE.** Suppose the sites are \(a\)-separated in \(\mathbb R^m\), jumps have length at most \(J\), and (CE2) holds. For each integer \(K\ge1\) there are \(\epsilon>0\), \(C<\infty\) and \(R_*<\infty\), depending only on \(a,J,d,K\) and the distance convention, such that for every integer \(R\ge R_*\), every root \(x\) and every functional with \(\lambda(h_x)\ne0\), some \(y\in B_R(x)\) has at least \(K\) points of
\[
              \{g\in\Gamma\cap B^G_{CR}(1):a_y(g)\ne0\}
 \tag{CE4}
\]
at pairwise distances greater than \(\epsilon R\). Here \(1\) denotes the group identity. The result also holds for an arbitrary twisted coefficient system with the same local linear propagation and a nonzero coefficient at the identity of the root.

Thus even a union of a uniformly bounded number of clusters of sublinear diameter per site is impossible. The number of labels in each such cluster can be arbitrarily large. There is no hypothesis of bounded diameter for the sites carrying a given label.

**Application to compact errors.** At each finite scale, [KF](../dimensions_20261227/kernel_freedom.md) supplies a root for which the \(A_g^{-1}h_x\) in the test ball are independent. One can impose \(\lambda(h_x)=1\) and \(\lambda(A_g^{-1}h_x)=0\) for all the other test labels. Theorem CE forces a row with the asserted spread for **every** such extension. Equivalently a linear choice of monomial coordinates on the locally free orbit cannot stay concentrated in a bounded number of small regions on all nearby rows. The propagation hypotheses alone do not provide a sparse extension. This last distinction prevents deducing \(n\ge3d+2\) from CE.

## 2. A cone of forward words

There are constants \(c>0\), \(N_0\) such that for integer \(N\ge N_0\) all integer tuples
\[
              (N,v,w),\qquad |v|_1<cN,\quad
                              \|w\|_\infty<cN^2
 \tag{CE5}
\]
are length-\(N\) products of the \(s_\nu\). To check this put \(t=\lfloor N/(2d+7)\rfloor\). A sequence of letters \(\nu_i\) applied in order by left multiplication has \(v=\sum_i\nu_i,\ w=\sum_{i=1}^N i\nu_i\) by (CE1). For each coordinate use a block of \(2t\) letters chosen among the two signed directions and the idle, with zero total displacement. Its weighted sum fills every integer between \(-t^2\) and \(t^2\).

Use induction in \(t\). For \(t=1\), two opposite letters or two idles suffice. All \(j\in[0,(t-1)^2]\) use the inner \(2(t-1)\) slots by induction. Adding the two extreme opposite letters gives all \(j\in[2t-1,t^2]\). For \(t\ge3\) these intervals touch or overlap since \((t-1)^2+1\ge2t-1\). For \(t=2\) the missing \(j=2\) is the pair in slots one and three. Negative values follow by sign reversal. A common offset to the weights does not change a zero-displacement block.

For the displacement, run the schedule of KF **first**, with each listed unit letter of \(v\) placed twice positively and once negatively at weights \(t+i,2t+i,3t+2i\) for \(1\le i\le |v|_1\le t\). The three ranges are disjoint and the third weight is the sum of the first two, so this block has weighted sum zero. Then run the zero-displacement blocks and fill with idles. This proves (CE5) for small fixed \(c\). In particular the number of distinct forward products of at most \(t\) letters is at least \(c' t^m\), by using (CE5) at every integer length between \(t/2\) and \(t\).

Let \(\mathcal C\subset G\) be the open cone given by the strict inequalities in (CE5) with real \(N>0\). Write \(g\prec h\) if \(hg^{-1}\in\mathcal C\). For every pair \(g,h\) at distance \(r>0\) there is a ball of radius \(c_2 r\) in their common future, at distances at most \(C_2 r\) from both. Right translate \(g\) to the identity and dilate to \(r=1\). The other point now runs over a compact unit sphere. A sufficiently large pure \(b\)-translation \((B,0,0)\) belongs to the open future of all such points and of the identity. This follows immediately from (CE1) and (CE5), since multiplying that translation on the right by the inverse of a unit point leaves \(v,w\) bounded. Compactness supplies a common ball. Right translation and dilation give the assertion. The relation need not be used transitively.

## 3. Concentrated rows would produce a relation with controlled covering numbers

Put \(L=1+\max_\nu\rho(1,s_\nu)\) and take \(C=10L\) in (CE4). Suppose CE fails. Then along a sequence \(R\to\infty\) of possibly different systems and roots each row in \(B_R(x)\) has nonzero label set in \(B^G_{CR}(1)\) contained in at most \(K\) balls of radius \(\eta_R R\), where \(\eta_R\to0\). Indeed take a maximal separated family for each failed test. We work with the complex row arrays (CE3). All numerical coefficients of the finite linear combinations can be arbitrary.

Starting at \((1,x)\), follow any forward label word of length at most \(\lfloor R/2\rfloor\). Whenever a current label has a nonzero coefficient at the current site, the new label has a nonzero coefficient at some site within one step. This follows by (CE2) and the exact shift rule in (CE3). Keep all such paired paths. Let \(E_R\) be the set of all their endpoint pairs, scaled by \(\delta_{1/R}\) on labels and by \(y\mapsto(y-x)/R\) in physical space, including the starting pair. These nonempty compact sets lie in a common compact set in \(G\times\mathbb R^m\), since every forward label step has bounded right-invariant length. Pass to a Hausdorff limit \(E\).

Write \(E_g=\{u:(g,u)\in E\}\). For every \(g\prec h\) with \(b(h)<1/2\), each \(u\in E_g\) continues to some \(u'\in E_h\) with
\[
              |u'-u|\le J\,[b(h)-b(g)]\le C_3\rho(g,h).
 \tag{CE6}
\]
Indeed approximate the increment \(hg^{-1}\) by scaled integer tuples converging to it. The strict cone inequalities ensure these are forward products of the appropriate lengths by (CE5). Append them to the converging sequence of endpoint pairs for \((g,u)\). The total length fits for large \(R\). Take another subsequence of the physical endpoints. In particular all fibers over \(\mathcal C\cap\{b<1/2\}\) are nonempty by starting at the identity.

We claim that a physical ball of radius \(r\) meets fibers over a set of labels covered by at most \(M\) group balls of radius \(C_4r\), with constants independent of the ball and \(0<r<1/8\). Fix such a ball and any finite family of pairs in \(E\) with physical entries there and group entries mutually separated by more than \(40Lr\). Approximate these pairs simultaneously by actual endpoints. Before scaling, call the resulting labels \(g_i\) and sites \(y_i\). For sufficiently large \(R\), the labels are separated by \(>30LrR\), the sites are all in a physical ball of radius \(2rR\), and \(\eta_R<r\).

Connect \(i\) to \(j\ne i\) by a directed edge if the support of \(a_{y_i}\) meets \(B^G_{6LrR}(g_j)\). All such tests lie within \(B^G_{CR}(1)\). By the assumed concentration each outgoing degree is at most \(K\), since a single small cluster cannot meet two of the separated balls. Every induced undirected subgraph has average degree at most \(2K\). Selecting successively a minimum-degree vertex and deleting its neighbors retains at least a fraction \(1/(2K+1)\) with no conflicts.

Let \(l=\lfloor rR\rfloor\). From each retained site use every distinct label shift by a forward product of at most \(l\) letters, choosing one word per product. These shifted arrays lie in the span of rows at sites in a common physical ball of radius \((2+J)rR\) by (CE2). Their joint rank is at least the number of retained sites times \(c'l^m\). Here is the needed independence argument, including possible cancellations within a row.

For a given retained \(i\), restrict testing to the ball \(B^G_{3LrR}(g_i)\). The shifts from other retained sites vanish there. In the original row take the portion belonging to the cluster of \(g_i\), where overlapping or close clusters must first be combined. More explicitly choose a radius \(r_i\in[LrR,2LrR]\) with a vacant annulus of width \(4L l'\) on both sides, where \(l'=\lfloor rR/(100(K+1))\rfloor\). Such a radius exists since the at most \(K\) clusters have diameters \(o(rR)\), and the total length of the forbidden radius intervals is smaller than \(LrR\) for large \(R\). Use the shorter words of length at most \(l'\) for this rank test. Restriction to \(B^G_{r_i}(g_i)\) now gives the **entire** shifted portion from inside, with nothing entering from outside, because each shift moves each label by at most \(Ll'\). This is a finite nonzero array, as it contains the original coefficient of \(g_i\).

Distinct left translates of that finite array with the twisted nonzero weights are linearly independent. Order the group lexicographically in \(b,v,w\), which is a two-sided invariant order by (CE1). In any nonzero linear combination the largest shift times the largest supported label contributes a unique largest term. This proves independence. Using \(l'\) instead of \(l\) changes only the positive constant in the rank claim for fixed \(K\).

Packing the \(a\)-separated physical sites bounds the common span dimension by \(C_5(rR)^m\). The number of selected pairs is consequently bounded by a constant depending on \(K\) but independent of \(r\) or the physical ball. This proves the covering claim by maximal separation. In particular for any physical ball \(B\) of radius \(r<1/8\),
\[
        \left|\{g:E_g\cap B\ne\varnothing\}\right|
                      \le C_6 r^m ,
 \tag{CE7}
\]
where the bars are Haar measure. One can use closed balls for compactness.

## 4. Extracting a Lipschitz branch and the contradiction

Cover the bounded physical projection of \(E\) by \(O(r^{-m})\) closed balls of radius \(r\). By (CE7) the integral in \(g\) of the number of these balls hit by \(E_g\) is uniformly bounded. As \(r\) tends to zero, the lower limit of the number is at least the number of distinct points in the fiber, by considering arbitrary finite subsets of it. Fatou's lemma gives finite fibers for almost every \(g\). The counts are measurable by compactness, since existence of a given finite number of points with prescribed positive separations is detected by compact projections.

In an open precompact subset of \(\mathcal C\cap\{b<1/2\}\) choose a positive-measure set \(A\) on which every fiber has exactly \(j\ge1\) points respectively in \(j\) fixed small closed Euclidean balls with pairwise positive distances. This is possible using countably many choices of rational balls. Denote the unique element in the first ball by \(f(g)\). For any sufficiently close \(g,h\in A\) with \(g\prec h\), (CE6) forces \(|f(g)-f(h)|\le C_3\rho(g,h)\). Indeed the continued point cannot enter any other ball.

The right-invariant Carnot metric and Haar measure are doubling by homogeneity, so the ball differentiation theorem applies. Choose \(A'\subset A\) of positive measure and \(r_0>0\) so that for all \(g\in A'\) the measure of \(B^G_t(g)\setminus A\) is at most \(\epsilon_0 t^m\) for \(0<t<r_0\). Choose \(\epsilon_0\) smaller than the volume constant of the common future ball of Section 2 divided by the \(m\)-th power of a fixed radius factor containing that ball. If \(g,h\in A'\) are sufficiently close, a common future point \(k\in A\) therefore exists at distance at most \(C_2\rho(g,h)\) from each. The preceding bound via \(k\) gives
\[
               |f(g)-f(h)|\le 2C_2 C_3\rho(g,h).
\]
For larger distances boundedness of the image suffices. Thus \(f\) is Lipschitz on \(A'\). One may take \(A'\) compact by inner regularity.

Extend the coordinates of \(f\) as Lipschitz real functions on \(G\) by the infimum extension. By [Pansu differentiability, as recalled in Cohen and Pengitore, Section 3.1](https://arxiv.org/pdf/1704.06999), the extended function has a homogeneous group homomorphism as derivative almost everywhere. The right-invariant convention is equivalent to the left-invariant one by inversion. Any homomorphism from this Carnot group to \(\mathbb R^m\) kills its commutator layer, so the image of the derivative lies in a linear subspace of dimension at most \(d+1<m\). It follows that \(f(A')\) has zero \(m\)-dimensional Lebesgue measure.

For detail on the last implication, at a differentiability point the image of a sufficiently small ball of radius \(t\) lies in an \(o(t)\)-neighborhood of a translated proper hyperplane inside a Euclidean ball of radius \(O(t)\). Its outer volume is therefore \(o(t^m)\). For arbitrary \(\epsilon>0\) take arbitrarily small such balls with the same estimate \(\epsilon(5t)^m\) on the fivefold balls and apply the disjoint-ball covering lemma on the bounded domain. The sum of \(t^m\) over disjoint balls is bounded by the volume of a fixed bounded enlargement. The exceptional null set also maps to a null set by Lipschitzness and the two ball volume bounds. Letting \(\epsilon\) decrease proves the assertion.

Now cover \(f(A')\) by physical balls with sum of \(m\)-th powers of radii arbitrarily small. Since \(f(g)\in E_g\), (CE7) makes the Haar measure of \(A'\) arbitrarily small as well. This contradiction proves CE. \(\square\)

## 5. A separate finite-rank restriction

For comparison we recall the finite-rank restriction already proved, with an explicit constant, in [KF Section 7](../dimensions_20261227/kernel_freedom.md). At the same critical spatial dimension, the localized module of any pointed enlargement has finite rank. This restriction is algebraic and does not assume support concentration.

Precisely, take a sequence of rooted systems with common jump and separation bounds. Over a nonprincipal ultrapower field, consider the rows corresponding to sequences of sites at **bounded** graph distance from the root sequence. Extend the module they generate over the algebra of the monomials \(A_g\) to the division ring of fractions as in [KF Sections 2–3](../dimensions_20261227/kernel_freedom.md). Its dimension over that division ring is bounded by a constant depending only on the packing data and \(d\).

Indeed if \(j\) of those rows are independent over the division ring, their separate families of forward translates through length \(t\) are jointly independent over the scalar field, choosing one word per distinct label. A dependence would give a nonzero monomial combination in at least one coefficient by the monomial basis, contradicting independence after localization. For any finite selection of rows take a common bound \(D\) on their distances to the root. By (CE2) all these translates are generated by rows in the \((D+t)\)-ball. Its span has dimension at most \(C(1+D+t)^m\) by uniform packing and a finite enumeration of that ball in the ultrapower. Section 2 gives
\[
                    c' j t^m \le C(1+D+t)^m .
\]
Let \(t\) grow after fixing the rows. The resulting bound is independent of \(D\) and \(j\), as asserted. For compact errors the roots supplied by KF at increasing finite complexity ensure at least one nontorsion row in such an enlargement.

Finite dimension over a division ring permits rational coefficients with arbitrarily long expansions. In particular it does not contradict the required delocalization of (CE4). The unresolved issue is whether self-adjointness and the physical multiplication structure yield any additional control on these expansions, or whether distributed expansions can in fact be realized at the critical dimension.

## 6. A quantitative obstruction from reversible currents

The actual reversible comparison gives a separate count that does not require passage to a scaled relation. Use the arrays (CE3) at a root with \(\lambda(h_x)\ne0\). For a sufficiently large constant \(C\), put
\[
 M_y(R)=\#\{g\in B^G_{CR}(1)\cap\Gamma:a_y(g)\ne0\}.
\]
Then in any bounded-degree reversible realization, for all sufficiently large integers \(R\),
\[
                \sum_{y\in B_{2R}(x)} M_y(R)^2\ \ge\ c R^{m+1}.
 \tag{CE8}
\]
In particular for an \(a\)-separated Euclidean placement with bounded jumps in **dimension \(m=3d+1\)**, the root-mean-square number of occupied labels per site is at least \(c'\sqrt R\). A single row therefore carries at least that many labels. Theorem CE controls spatial spread in the group, while (CE8) controls cardinality.

**Proof.** Take all distinct labels \(g\) of forward words of length at most \(R\). By Section 2 there are at least \(c_0R^m\). For each one there is \(y_g\in B_R(x)\) with \(a_{y_g}(g)\ne0\) by (CE2). Put \(s=(1,0,0)\). For fixed \(g\) and every \(-R\le k\le R\), put
\[
                   u_k(y)=\lambda(A_g^{-1}U^{-k}h_y).
\]
Its nonvanishing is equivalent to that of \(a_y(s^k g)\), since \(A_s=U\) and products differ from their monomials only by nonzero scalars. The unit-letter row equation \(U h_y=\sum_z P(y,z)h_z\) gives the exact recursion \(P u_{k+1}=u_k\). The vectors need not belong to the physical Hilbert space. All sums at a fixed site are finite.

On the layered graph \(0\le k\le R\) give the edge from \((k,y)\) to \((k+1,z)\) the complex weight
\[
            I_k(y,z)=\pi(y)P(y,z)u_{-k}(y)
                                       \overline{u_{k+1}(z)} .
\]
Here \(\pi\) is the stationary probability. The outgoing sum at \((k,y)\) is \(\pi(y)u_{-k}(y)\overline{u_k(y)}\), which agrees with the incoming sum at every interior layer by detailed balance. At layer zero it is \(\pi(y)|u_0(y)|^2\ge0\), strictly positive at \(y_g\).

In the undirected support of these weights follow the component of \((0,y_g)\). It must meet layer \(R\) or a site at graph distance \(R\) from \(y_g\). Otherwise the component would be finite with strictly positive total divergence, a contradiction. A simple path stopped upon first meeting either boundary therefore contains at least \(R\) distinct edges over \(B_{2R}(x)\). This uses conservation only on finite components and makes no summability assumption at infinity.

Each such edge, always recorded in increasing layer order, marks an ordered pair of labels
\[
                           (s^{-k}g,\ s^{k+1}g)
\]
at the ordered adjacent sites \(y,z\). They lie in the test ball of radius \(CR\) by the right-invariant distance bound. Their \(b\)-coordinates differ by \(2k+1\), recovering \(k\) and then \(g\). Thus no ordered site pair and ordered label pair is counted twice, even after adding over all the starting labels. With degree bound \(\Delta\) including loops,
\[
      c_0R^{m+1}
        \le \sum_{y,z\in B_{2R}(x):\,P(y,z)>0} M_y(R)M_z(R)
        \le \Delta\sum_{y\in B_{2R}(x)} M_y(R)^2 .
\]
This proves (CE8). The critical-dimensional conclusion follows by Euclidean packing. \(\square\)

There is a refinement if the occupied labels are thin on lines with \(v,w\) fixed. Write \(m_y(v,w)\) for the number of their different \(b\)'s in the test ball at that \(y\). Since the two marks above have exactly the same \(v,w\), the last proof yields
\[
          \sum_{y\in B_{2R}(x)}\sum_{v,w}m_y(v,w)^2
                                            \ge c R^{m+1}.
 \tag{CE9}
\]
For example, a uniform bound on the number of \(b\)'s at each \((v,w)\) forces mean occupancy at least \(cR\) in dimension \(m\). KF permits the choice of a distant root with independent forward monomial translates over any prescribed finite range. The count does not require positivity of the row coefficients.

The [finite diagnostics](compact_deep_checks.py) check the zero-displacement weighted ranges in (CE5) through \(t=16\) and the displacement schedules through \(t=31\). The other two checks there are for the deformation of CI and the matrix flow of CR. The critical-dimensional obstructions themselves are analytic.

## 7. A stronger count by averaging trajectories

The paired phase transport in [the directed-column argument](stencil_columns.md) admits a quantitative refinement by randomizing the letters, using an ensemble of words with a broad central displacement at every large prefix length. In the same setting as (CE8), write
\[
                p_d=1+\frac1{2d+1}.
\]
Then with a sufficiently large fixed label-ball constant,
\[
               \sum_{y\in B_{2R}(x)} M_y(R)^{p_d}
                         \ \ge\ c R^{m+1}.
 \tag{CE10}
\]
In dimension \(m\) this forces a row with at least \(c'R^{(2d+1)/(2d+2)}\) labels. The exponent is **\(9/10\)** on the four-torus. More precisely the normalized \(p_d\)-mean has this lower bound. The count coexists with (CE9), which additionally tracks occupancy on the pure time lines.

**Transport for a prescribed word.** Denote by \(D_\nu\) the diagonal of the observed phase at \(\nu\), with \(D_0=I\) and \(D_{-\nu}=\overline{D_\nu}\). Use \(u_g(y)=a_y(g)\). The actual comparison gives
\[
              P D_\nu u_{s_\nu g}=c_{\nu,g}u_g,
                 \qquad c_{\nu,g}\ne0 .
\]
Here the scalars absorb the cocycle relation and the choice of normalization for the row letter. This follows by applying \(\lambda A_{s_\nu g}^{-1}\) to the exact row equation, not just its span consequence (CE2).

Take letters \(\nu_1,\ldots,\nu_R\), set \(\nu_0=0\), and write
\[
 h_k=s_{\nu_k}\cdots s_{\nu_1}=(k,v_k,w_k),\quad
            v_k=\sum_{i=1}^k\nu_i,\qquad w_k=\sum_{i=1}^k i\nu_i .
\]
Take \(h_0=1\). For each starting label \(g\) used in Section 6 define
\[
     A_k=h_k g,\qquad B_0=g,\qquad B_{k+1}=s_{-\nu_k}^{-1} B_k .
\]
The symbols \(A_k,B_k\) here denote group labels. The edge from \((k,y)\) to \((k+1,z)\) carries the unnormalized current
\[
  I_k(y,z)=\pi(y)P(y,z)
      \big(D_{-\nu_k}u_{B_k}\big)(y)
                   \overline{\big(D_{\nu_{k+1}}u_{A_{k+1}}\big)(z)}.
\]
Its outgoing sum is \(\overline{c_{\nu_{k+1},A_k}}\) times the charge
\[
      Q_k(y)=\pi(y)\overline{u_{A_k}(y)}(D_{-\nu_k}u_{B_k})(y).
\]
Its incoming sum at \(z\) is \(c_{-\nu_k,B_{k+1}}Q_{k+1}(z)\) by reversibility. Multiply the currents of layer zero by the reciprocal of their outgoing scalar and each next layer by the previous incoming scalar after normalization divided by its own outgoing scalar. These nonzero factors make the intermediate divergences zero and the source charges \(\pi(y)|u_g(y)|^2\). Hence the path argument of Section 6 again finds at least \(R\) distinct marked edges for each starting label, over \(B_{2R}(x)\). The marks are \(B_k\) at \(y\) and \(A_{k+1}\) at \(z\), in the indicated order. All their distances from the identity are \(O(R)\), by the products of forward or inverse letters.

For any fixed letter sequence a pair of labels \((\alpha,\beta)=(B_k,A_{k+1})\) determines \(k\) from its \(b\)-gap \(2k+1\), and then \(g\) from \(A_{k+1}\). This shows that all the paths combined mark at least \(c R^{m+1}\) distinct ordered site and label pairs. The bound holds separately for each word.

**A prefix distribution.** Partition the infinite sequence of letters into independent blocks with lengths \(2d\,t\) for \(t=1,2,4,8,\ldots\). For each block choose uniformly a target in the integral cube \([-t^2,t^2]^d\), and use any fixed representative zero-displacement word of that weight from Section 2. Since each block has zero displacement, its contribution to \(w_k\) at every later prefix is exactly its chosen target, even after including the offset of its indices. For every sufficiently large \(k\), some completed block before positions \(k,k+1\) has parameter \(t\ge c_d k\), by geometric growth. Condition on all other blocks. The two letters \(\nu_k,\nu_{k+1}\) are then fixed and the maximum conditional atom of \(w_{k-1}\) is \(O_d(k^{-2d})\).

For \(k\ge1\), direct multiplication using (CE1) gives, with \(g=(b,v,w)\),
\[
 \begin{split}
 B_k&=(b-k,\ v+v_{k-1},\ w-w_{k-1}+b\,v_{k-1}),\\
 A_{k+1}&=(b+k+1,\ v+v_{k+1},\ w+w_{k+1}+b\,v_{k+1}) .
 \end{split}
\]
In particular for a fixed possible pair \((\alpha,\beta)\) the starting \(b\) is fixed once \(k\) is read. Its central gap must equal
\[
      2w_{k-1}+k\nu_k+(k+1)\nu_{k+1}
                               +b(\nu_k+\nu_{k+1}).
\]
The probability that this pair is compatible with the trajectory of **any** start is therefore at most \(C_d(1+k)^{-2d}\), increasing the constant for the initial indices. For fixed \(\alpha,k\) and a fixed word there is at most one partner \(\beta\), since \(B_k\) also determines the start.

**Averaging the count.** On an ordered edge \(y,z\) fix a first mark \(\alpha\) at \(y\). Through layers \(0\le k<L\) it has at most \(L\) compatible second marks. Above that threshold each possible second mark at \(z\) determines its own layer, so the expected number of compatible partners is at most
\[
                  L+C_d M_z(R)L^{-2d}.
\]
If \(M_z(R)>0\), take \(L=\lceil M_z(R)^{1/(2d+1)}\rceil\), giving \(O_d(M_z(R)^{1/(2d+1)})\). If \(M_z(R)=0\) there are no pairs. The actual path count is bounded by the compatibility count, regardless of how paths were chosen. Sum over first marks and edges and use Young's inequality with exponents \(p_d,2d+2\). This gives
\[
  cR^{m+1}
       \le C_d\!\!\sum_{y,z\in B_{2R}(x):\,P(y,z)>0}
                              M_y(R) M_z(R)^{1/(2d+1)}
       \le C'_d\Delta\sum_{y\in B_{2R}(x)} M_y(R)^{p_d}.
\]
This proves (CE10). The argument needs neither bounded coefficient magnitudes nor common signs for the transferred phases. \(\square\)

## 8. Failure of uniform integrability one spatial dimension higher

The trajectory count strengthens [DC2](stencil_columns.md) for \(n=m+1=3d+2\). Write
\[
       L_{y,R}(v)=\#\{(b,w):(b,v,w)\in B_R^G(1),\
                                               a_y(b,v,w)\ne0\}.
\]
Here \(\Omega_R\) is the root's component inside the **physical** ball of radius \(R\) about \(x\). Use the reversible row equations of Section 7, including any root test (CE3) with \(a_x(1)\ne0\). The systems, roots and functionals can vary with \(R\) under fixed separation and jump bounds.

**Theorem CE11.** Along no sequence \(R\to\infty\) can the following tail condition hold in dimension \(n=m+1\):
\[
 \lim_{B\to\infty}\limsup_{R\to\infty}
     R^{-n}\!\sum_{y\in\Omega_R}
        \mathbf 1_{\{M_y^*(R)>B\}}
                         \sum_v L_{y,R}(v)^{p_d}=0,
    \qquad M_y^*(R)=\sum_v L_{y,R}(v).
 \tag{CE11}
\]
In particular for every \(p>p_d=1+1/(2d+1)\),
\[
                     R^{-n}\sum_{y\in\Omega_R} M_y^*(R)^p
                                 \longrightarrow\infty .
 \tag{CE12}
\]
For \(d=4\) the exponent in this statement is \(10/9\) at \(n=14\). The claim about uniform integrability does not assert divergence of the mean at the endpoint.

**Proof.** First localize (CE10). In its proof the two endpoint labels at an edge have \(v\)-coordinates differing by \(\nu_k+\nu_{k+1}\), with \(\nu_0=0\). For a fixed first mark compare only second marks at one of these boundedly many transverse offsets. The same expectation bound with \(L_z(v')\) in place of \(M_z\), followed by Young's inequality over neighboring \(v,v'\), gives
\[
                    \sum_{y,v} L_y(v)^{p_d}\ \ge\ c t^{m+1}
 \tag{CE13}
\]
for trajectories of length at most \(t\) after the initial \(t\) steps reaching seeds. The counts on the left may be restricted to labels and sites within \(C_0 t\) of the starting pair. Indeed all the words and inverse words used have length \(O(t)\) and the simple path may be stopped at its first spatial or layer exit as in Section 6. Starting from an arbitrary nonzero label amounts to right translation by that label, preserving the distance convention and the \(v\)-differences. Constants are uniform.

Assume (CE11). Take the compact limiting relation \(S\) of DC2 Section 7.2 using the monomial convention (CE1) and the right-invariant distance. That is, take the Hausdorff limit of the nonzero pairs \((\delta_{1/R}g,(y-x)/R)\) in the indicated group ball and root component. The anti-isomorphism in DC2 interchanges the two conventions. Work inside the open product ball of radius \(1/2\). The local forward property (3) of [DC](stencil_columns.md) follows as there, or by (CE6). For every compact \(A\) in this interior and every sufficiently small \(r>0\), let \(N_r\) be the size of a maximal \(r\)-separated family in the product metric of \(A\). Approximate its points by actual incidences. Around each use (CE13) with \(t=\lfloor c_0 rR\rfloor\) and \(c_0\) sufficiently small. The counted site-label pairs lie in disjoint product balls of radius \(r/3\) and their sites project within distance \(r\) of the physical projection \(\pi A\). If several balls use different sets of labels with the same \(y,v\), the sum of their powers is bounded by the power of their total, since \(p_d>1\). It follows that
\[
            N_r r^n \le C R^{-n}
                 \sum_{\substack{y\in\Omega_R:\\
                          (y-x)/R\in (\pi A)_r}}
                                    \sum_v L_{y,R}(v)^{p_d}.
 \tag{CE14}
\]
The right side is uniformly bounded by (CE11) and physical packing. More precisely, for \(M_y^*(R)\le B\) it is bounded by \(C B^{p_d}\mathcal L^n((\pi A)_{2r})\) for all sufficiently large \(R\). For the rest the uniform tail tends to zero as \(B\to\infty\). First take the upper limit in \(R\), then \(r\downarrow0\), and finally \(B\to\infty\) when the projection has Lebesgue measure zero. The result is
\[
       \mathcal H^n(A)<\infty,\qquad
       \mathcal L^n(\pi A)=0\ \Longrightarrow\ \mathcal H^n(A)=0 .
 \tag{CE15}
\]
These are precisely the two consequences of the stronger projection estimate (4) needed in DC Sections 4–5.

It remains to obtain a connected vertical piece through each interior point. The number of ordered pairs at a single site with **equal transverse coordinate** in the whole test region is bounded in total by
\[
                    \sum_{y,v} L_{y,R}(v)^2=o(R^{5d+2}).
 \tag{CE16}
\]
Indeed \(L_{y,R}(v)\le C R^{2d+1}\) by counting \(b,w\), and
\[
             (2d+1)(2-p_d)=2d,\qquad n+2d=5d+2 .
\]
For sites with \(M_y^*(R)\le B\) the contribution divided by \(R^{5d+2}\) tends to zero. On the others use \(L^2\le(CR^{2d+1})^{2-p_d}L^{p_d}\) and (CE11).

Fix an interior witness and a small physical radius \(r>0\) after rescaling. Choose integers \(t\to\infty\) with \(t=o(R)\) and \(t/R\) tending to zero so slowly that the count in (CE16) is \(o(t^{5d+2})\). This is possible by the little-oh there. From the approximating witness reach at least \(c t^m\) seeds in \(O(t)\) steps. For each seed \(g\), apply the paired trajectory argument of Section 7 with a word ending at \(h=(b,0,w)\) of length \(b=O(t)\), followed by one idle letter. There are at least \(c't^{2d+1}\) choices of such \(h\) by (CE5). At the terminal layer the two labels are obtained from \(g\) by adding \((b+1,0,w)\) and its negative in the ordinary coordinates, as follows from the formulas in Section 7. Their midpoint recovers \(g\) and their difference recovers \(h\). In particular the two labels have equal \(v\).

If every such current component stayed inside the radius-\(rR\) spatial ball, conservation and positive source would give a nonzero **terminal charge** in each case. Both marks would have to occur at one site. All intermediate and final labels stay within \(O(t)=o(R)\) of the initial label, and the sites stay inside the tested component. The distinct terminal pairs would number at least \(c''t^{m+2d+1}=c''t^{5d+2}\), contradicting (CE16). Hence one component exits. Its path up to first exit uses sites with at least one mark each, at label distance \(o(R)\) from the original label. The spatial jumps after scaling vanish. A Hausdorff limit is a compact connected subset of the vertical fiber joining the original point to distance \(r\), exactly as in DC2 Section 7.3.

We now have the local forward condition, (CE15), and the connected vertical sections of [DC Sections 3–5](stencil_columns.md). To recall why these suffice, finite \(\mathcal H^n\)-measure gives locally finite length for almost every vertical section. The connected pieces yield a positive-measure family of sections with positive length. Their tangent lines select a compact subset whose projection onto \(G\) times one physical coordinate has positive product measure. On almost every such slice the common-forward argument gives a Lipschitz branch, whose spatial image has zero \(m\)-dimensional measure by Pansu differentiation. Fubini gives zero \(n\)-volume of the entire selected spatial projection, contradicting the null-projection implication in (CE15). This proves CE11. A bounded subsequence of the normalized \(p\)-sum in (CE12) would imply (CE11) along it by the factor \(B^{p_d-p}\), proving the stated divergence. \(\square\)
