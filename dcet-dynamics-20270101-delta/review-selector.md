# Torus interpolation and square-root length at one measured time

For the quadratic subgroup-chain setting of [chain-cut](chain-cut.md), the selector length on a window of radius \(m\) can be bounded by \(O(\sqrt m)\). A fixed initial list of tests is followed by repeated blocks whose cumulative shifts are checked **one step at a time**. This controls the cost omitted from the earlier \(C_b+C'm/b\) estimate. The result is algebraic, with no uniform bound on coefficient sizes or numerical stability.

## 1. Check of the interpolation input

I checked the precise interpolation hypothesis in [Fischler and Nakamaye, Proposition 3.2, p. 8](https://arxiv.org/pdf/1209.2354#page=8) and its source [Corollary 1.2(i), p. 5](https://arxiv.org/pdf/1205.4088#page=5). The latter permits a general compactification with a very ample divisor. Thus using the coordinate torus in \(\mathbb P^s\) with \(\mathcal O(1)\) does not require that this particular compactification be a Serre compactification. For each translate \(xH\) of a positive-dimensional connected algebraic subgroup, including the whole group, the cardinality is that of the \(h\)-fold product **after intersection** with \(xH\), \(h=\dim H\). At multiplicity one, a uniform \(C m^h\) bound suffices by choosing the integer degree strictly larger than a fixed multiple of \(m\), taking the maximum over \(1\le h\le s\). The constant is independent of the actual points. The sections on the projective closure give ordinary polynomials of degree at most that integer in the chart with first coordinate 1.

Use the rational weight span \(V\), lattice \(\mathcal L\), and rational annihilator \(U^\perp=\{x\in V:B(x,U)=0\}\), even though \(B\) is real-valued. The defect \(\delta(U)=\dim U+\dim U^\perp-\dim V\) is supermodular, so its minimum-dimensional maximizer \(W\) is contained in all maximizers. The inequality \(\delta(W^\perp)\ge\delta(W)\) is an equality; hence \(W=W^{\perp\perp}\) and \(W\subset W^\perp\). The rational radical \(N_0=V^\perp\) lies in \(W\).

Use a basis in the lattice over \(\mathbb Q\) for \(W^\perp\), of size \(s\), and the coordinate exponentials \(Z\) of §2 there. For a translate of an \(h\)-dimensional subtorus its annihilating characters span a rational \((s-h)\)-space \(F\) in \(W^\perp\). Since the exponentials are positive real, differences of lattice preimages in the translate belong to \(U=F^\perp\), unchanged by any nonzero integer power of \(Z\). The common kernel is \(\mathcal L\cap W\). From \(W\subset U,\ U^\perp\supset F\) and maximality of the defect,
\[
           \dim(U/W)\le s-\dim U^\perp\le h.
\]
Take fixed integer coordinates in the quotient lattice, which is free since \(\mathcal L\cap W\) is primitive. Differences of sums of \(h\) preimages project to a box of side \(O(m)\) in these coordinates. Select a nonsingular coordinate minor of the rational space \(U/W\). This projects its lattice points injectively to at most \(h\) integer coordinates, without any inverse-minor norm in the bound. For an added target sort the products by the number of its occurrences, compare each nonempty class to one representative and use the same count. This proves the uniform bound including arbitrary moving targets. A fixed target with a lattice preimage has a coset of \(W\) for its full rational preimage. On this coset the quadratic form grows at most linearly since \(B(W,W)=0\). Thus (CC2) bounds the occurring labels there. One must keep the target fixed when using this last boundedness conclusion.

## 2. Check of the remaining one-step argument

* A joint matrix coefficient pulled back by \((g_0,\ldots,g_s)\mapsto g_0\cdots g_sH\) has the intervening intertwiners of [NH9](normal.md) and belongs to one product-group block. For two nonzero pure blocks the left translations exposing nonzero highest components are open dense: irreducibility gives a nonzero projection for some translate and analyticity excludes an open zero set. At the sum of the two extremal weights only their extremal components contribute. Their product is nonzero by connectedness and analyticity, and a smaller dominant summand cannot contain that weight. The order positive on the simple roots and compatible with addition gives (CC4), including central directions. Pullback itself is multiplicative. It need not be invariant under the translations used to prove nonvanishing.
* The slice bound of [NH9–NH12](normal.md) gives multiplicity growth \(O(M^c)\) and top-representation growth \(O(M^b)\) for size \(M\ge1\), with \(b+c\le d-\dim_{\mathbb Q}V\). Leading-label elimination in the chart polynomial space forces full rational span. In the path test, a relation modulo the rational radical gives a constant linear combination of energy differences even if the linear energy term is nonzero on that radical. Avoidance uses only finitely many nonzero rational directions and a Zariski-dense positive orthant.
* The extra Laurent factors act diagonally on path expansions at specified numerical tests. Clearing by one common monomial preserves all zeros. Normalizing at the target preserves the constant computation since each successful energy projection makes the added powers act by scalars. The preparation causes bounded shifts, so the final finite list of unwanted input energies is independent of \(m\). The support of the adjoint composition is controlled by the number of genuine marks, independently of the waits.
* For column expansion, analytic functions form a torsion-free module over the polynomial ring of a full-rank tuple. Clearing denominators in a basis over its fraction field embeds the relevant span into finitely many polynomial copies. Use a monomial order on tagged monomials compatible with a common shift. Each occupied line in a fixed coordinate contributes at least one new exponent by translating its last member. The projection inequality and summation over tags give the claimed increment, also in \(d=1\) by counting one new exponent per nonempty tag. The recursion \(w_{m+1}\ge w_m+w_m^{1-1/d}\) gives \(w_m^{1/d}\gtrsim1+m\) by the mean value theorem.
* On the original space the halves \(A_j S\) satisfy \((A_i S)^* A_j S1=\delta_{ij}1\) because \(S\) agrees with the constant projection on the required window. The directed cut uses formal reversal of the continuum lists and does not replace the discrete transition by its adjoint. Positive padding gives legal concatenations. The truncation in [AC6, AC8–AC9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) pays the stationary tail count only once. At each fixed window even very large coefficients are fixed before the number of pairs tends to infinity.

## 3. A bounded-cost test for each extra step

**Theorem.** Under the quadratic and full differential rank hypotheses of [chain-cut](chain-cut.md), including the gradient-algebra version of §8 there, the one-time selector (CC3a) on \(F_m\) has a realization of length \(O(\sqrt m)\) with positive steps at both ends. Here length is the maximum expanded word length, not the number of summands. No interpolation condition number is asserted.

Use the original notation \(V,N_0,\bar V=V/N_0\), writing bars for classes. Put \(Q(v)=B(v,v)+\ell(v)\). All new tests below are Laurent polynomials in heat multipliers at positions of a path, later cleared to ordinary polynomials. Choosing a test that vanishes on one specified kind of path does not require observing which path occurred.

### Fixed preparation and growing runs

Choose the fixed factors \(f_i\) with leading labels \(\tau_i\) as in §3 there, \(a_i=\sum_{j\le i}\tau_j\), and a subset \(I\) giving a basis \(\bar a_i\) of \(\bar V\). Use the fixed initial template of §§8.2–8.3, including the short repetition tests for each \(a_i\) and \(a_i+a_j\) modulo the radical. Work throughout with a finite alphabet of possible displacements of a factor, **including all displacements from its expanded lists**, even those that would have canceled. This alphabet is fixed since the differential representations, if needed, have bounded mark counts per factor. The repetition tests use lengths exceeding these enlarged alphabet sizes. The initial preparation, before the template, gives the target starting label \(p=T\rho\) from the unit, with \(\rho\) a positive integer combination of the \(\tau_i\). It has fixed cost.

Let \(g\) be the corresponding fixed product of the \(f_i\) with leading label \(\rho\). Choose \(\dim\bar V\) indices \(i_j\) so that the classes of \(\tau_{i_j}\) are a basis. Use a block consisting of \(L\) copies of the word for \(g\) followed by one \(f_{i_j}\), keeping the original individual \(f_i\) as the step positions. Its target displacement is
\[
                       d_j=L\rho+\tau_{i_j}.
\]
The classes \(\bar d_j\) form a basis for all but finitely many positive integers \(L\), since the determinant at \(L=0\) is nonzero. After the initial template append one run of \(b\) identical blocks for each \(j\), with \(b\) arbitrary. The choices \(\rho,L,T\) below are fixed before \(b\) varies.

At the first \(r=\dim V\) template positions write \(x\) for the actual starting label and \(u_i\) for the cumulative displacements from it. Put
\[
 D_i=E(x+u_i)-E(x)-E(p+a_i)+E(p),\qquad Y_i=e^{-tD_i}
                           \quad(i\in I).
\]
These are normalized cumulative heat ratios, with target values one. Eliminate all deficient initial tuples as in §4 of chain-cut. For any spanning initial tuple let \(P\) be the rational map on \(\bar V\) taking \(\bar u_i\) to \(\bar a_i\) for \(i\in I\). Write \(\bar v=\sum_{i\in I} c_i(v)\bar u_i\) and
\[
        2k(\bar v)=\sum_i c_i(v)(Q(a_i)-Q(u_i)).
\]
Then for **every** \(x\), without assuming the test has succeeded,
\[
             2B(x,v)=2B(p,P\bar v)+2k(\bar v)+\sum_i c_i(v)D_i .
                                                               \tag{S1}
\]
Here and below \(B\) descends to classes in either argument. The list of possibilities for \(P,k\) is finite.

### Killing initial discrepancies on arbitrary inputs

For each full proposal of shifts through the fixed template, at a position with actual and target increments \(v,d\), let \(u,a\) denote the corresponding cumulative displacements just before it. Write
\[
       \Delta=E(x+u+v)-E(x+u)-E(p+a+d)+E(p+a),\qquad Z=e^{-t\Delta}.
\]
On this proposal (S1) gives
\[
    \Delta-\sum_i c_i(v)D_i
     =2B(p,P\bar v-\bar d)+2k(\bar v)+2B(u,v)-2B(a,d)+Q(v)-Q(d).
                                                               \tag{S2}
\]
The right side is independent of \(x\). Whenever it is a nonzero constant \(c\), include the factor
\[
                   Z^M\prod_i Y_i^{-M c_i(v)}-e^{-tMc},        \tag{S3}
\]
with fixed positive integer \(M\) clearing the coefficients. It kills the proposal and is nonzero at the target. Every factor is applied to all paths. These finite initial tests ensure (S2) has zero right side on surviving templates.

Choose \(\rho\) to avoid all nonzero functionals \(B(\cdot,P\bar v-\bar d)\) for the finite displacement lists, including later individual steps, and the homogeneous parts of the deficient-tuple equations. Choose \(T\) large. Then on the fixed template a zero in (S2) forces \(P\bar v=\bar d\). The repeated directions imply that \(P\) preserves \(B\): in a run for \(d\), two equal full increments \(v\) occur. Subtracting the zero right sides of (S2) there cancels the terms involving \(k,Q\). For a separation of \(j>0\) steps this gives \(2j B(P^{-1}\bar d,P^{-1}\bar d)=2j B(\bar d,\bar d)\). Testing basis and pair sums gives the form identity. Thus at the end of the fixed template \(P\bar u=\bar a\) and \(P\) is an isometry on the rational quotient.

### Induction through the long blocks

At a subsequent position assume that the preceding displacement classes match under \(P\). Now (S2) becomes
\[
          \Delta-\sum_i c_i(v)D_i
             = 2B(p+a,P\bar v-\bar d)+2k(\bar v)+Q(v)-Q(d).
                                                               \tag{S4}
\]
The past actual labels have disappeared. For every initial tuple surviving the fixed template and each possible **one-step** increment \(v\), include (S3) if the right side is nonzero. There are only boundedly many such factors per position, and their exponents are bounded independently of \(b\).

After \(j\) complete blocks and \(k'\) complete copies of \(g\) in the current block, \(p+a=(T+jL+k')\rho+O(1+j)\), including any fixed partial copy. The error constant is independent of \(T,L,b\). By the avoidance property, choosing \(L\) large and then \(T\) large ensures that the first term of (S4) dominates the other fixed terms whenever \(P\bar v\ne\bar d\). Take \(L\) also to satisfy the basis test above. It follows inductively on every surviving path that
\[
                  P\bar v=\bar d,\qquad
                  \Delta=\sum_i c_i(v)D_i.                     \tag{S5}
\]
No stage requires enumeration of all long continuations. The \(O(b)\) factors in total have summed Laurent degree \(O(b)\), also counting the repeated occurrences of the initial variables.

## 4. Compressing the remaining interpolation and implementing the tests

Write \(R_{j,l}\) for the normalized heat ratio from the beginning of run \(j\) to the end of its \(l\)-th block, with \(R_{j,0}=1\). These are directly available Laurent monomials of bounded degree in the heat multipliers at the two endpoints. Equation (S5) gives on surviving paths
\[
          R_{j,l}=R_{j,1}^{\,l},\qquad
          R_{j,1}=\exp\left(-t\sum_i c_i(P^{-1}\bar d_j)D_i\right).
                                                               \tag{S6}
\]
The coefficient matrix in this last expression is an invertible rational matrix for every surviving initial tuple. In particular for each of the lattice basis elements \(u'_h\) of \(W^\perp\) from §1, a fixed integral Laurent monomial in \(R_{j,1}\) equals
\[
            C_h\exp(-2tM' B(x,u'_h))
\]
on that tuple. Indeed invert the matrix, write \(\bar u'_h\) in the basis \(\bar u_i\) and clear rational denominators by a fixed positive \(M'\). The constants \(C_h\) depend on the initial tuple and fixed choices, never on \(b,m,x\). Thus §1 supplies for each such tuple an interpolating Laurent factor of degree and absolute exponents \(O(m)\) in the \(R_{j,1}\), normalized at 1, eliminating all but bounded \(x\) in the window after preparation. The box after preparation can be taken of radius \(2m\) for large \(m\). All tuple-specific target points are fixed because (S6) is independent of the number of earlier blocks. Only a fixed number of initial tuples and interpolation factors are needed.

Expand their product. In each monomial replace \(R_{j,1}^v\), writing \(v=bq+s,\ 0\le s<b\), by
\[
                          R_{j,b}^{\,q}R_{j,s}.
\]
This preserves (S6) even for negative \(v\). At the two endpoints of each run the exponents now cost \(O(1+m/b)\) to clear, and at each intermediate block endpoint only \(O(1)\). Include the tests of §3 and clear all denominators by one common monomial, normalized at the target. Thus each expanded word uses \(O(b+m/b)\) additional heat steps. It is important here to bound **the sum over positions of the largest negative exponent at each position**, not merely the maximum total degree of a single Laurent term.

### The constant computation

The preceding masks must preserve a nonzero path sum on \(1\). Use the target numerical-energy projections at the template and all subsequent individual factors, initially as ideal projections. On input \(1\), leading-label additivity preserves the nonzero leading component. The fixed preparation and template have bounded cost. On any actual path of the ideal calculation the \(D_i\) and each \(\Delta\) vanish, so the same (S1)–(S5) argument applies **before any Laurent insertion**. At a current actual label \(x+u\) and target \(p+a\) past the template we have
\[
 E(x+u+w)= E(p+a)+2B(p+a,P\bar w)+2k(\bar w)+Q(w)
\]
for every partial displacement \(w\) in the fixed expansion of the next individual factor. Thus only boundedly many numerical energies can occur at any intermediate operation, uniformly over all ideal paths arriving there. This remains true in the gradient-algebra setting by using the fixed differential lists of [chain-cut §8](chain-cut.md). Interpolate the required identity, generator powers and final energy projection on those bounded lists by polynomials in the single step with no constant term. This implements the entire ideal computation on \(1\) using \(O(b)\) heat steps. On arbitrary inputs the implemented lists merely have the prescribed finite stepwise shift bounds, already included in §3.

Insert the cleared polynomial next to the test positions in this implementation. For each inserted monomial all earlier powers act scalarly on the target projected states, so induction through the next ideal computation remains valid on \(1\). The normalized sum preserves its nonzero value. On other inputs the Laurent argument applies to all expanded paths. Consequently the surviving original input labels in \(F_m\) have bounded norm, since the fixed preparation shifts \(x\) by a bounded amount. A fixed initial heat polynomial removes the remaining nonconstant energies. This gives \(U_m1\ne0\), \(U_m(F_m\ominus1)=0\), with \(O(b)\) genuine mark multiplications and \(O(b+m/b)\) total length. With \(b=\lceil\sqrt m\rceil\) the support of \(U_m^*U_m1\) lies in a window of radius \(O(\sqrt m)\subset[0,m]\) in label norm for large \(m\). Orthogonality as in (CC3a) completes the proof. Finitely many small \(m\) are handled by direct spectral interpolation.

The square-root estimate also makes the number of usable nested packing scales in [chain-cut §7](chain-cut.md) at least \(c\log m\) for any fixed sufficiently large grid ratio. It does not bound the size of the Laurent coefficients, which involve interpolation at positive numbers arbitrarily close to one another.

## 5. Extension to arbitrary polynomial energies

Here is a more general argument. It gives an independent proof of the square-root conclusion for quadratic energies, and a higher-degree speedup without a rationality assumption on the polynomial.

**Theorem P.** Keep the joint-label decomposition, finite shifts, leading-product property, and full-rank finite representative marks of [chain-cut §§1–3](chain-cut.md). Replace the quadratic energy by any fixed real polynomial \(E\) of degree \(k\ge2\) on the label span, \(E(0)=0\), with simple zero energy on the constant and \(E>0\) on the other occurring labels. Use the single step scalar \(e^{-tE}\) at \(t>0\). Assume
\[
       E(x)/|x|\longrightarrow\infty
                          \quad(x\in\Gamma,\ |x|\to\infty).       \tag{S7}
\]
Then the one-time selector on \(F_m\) has length \(O(\sqrt m)\). If in addition
\[
             E(x)\ge c |x|^k-C(1+|x|^{k-1}) \quad(x\in\Gamma),  \tag{S8}
\]
its length is \(O(m^{1/k})\). Neither condition requires ellipticity on the whole ambient lattice. In particular the directed obstruction under (AC2) and the reversible obstruction without a tail assumption persist for these **one-step word laws**. The proof requires only scalar action of the given step. Positivity of a whole higher-order heat semigroup is not claimed.

In place of the given marks one may also use fixed auxiliary multipliers with enough independent leading labels, provided each has a fixed expansion into the given marks and polynomials in the generator, with boundedly many mark positions. The selector proof below applies to that setting as well. To infer a dimension lower bound one still needs growth of the original column space. For full-rank original marks this follows from §2. For the auxiliary case one can use the argument at the end of §8 below when sufficiently many independent finer leading exponents are available.

### 5.1. Interpolating a family of linear forms

Let \(V\) be any finite-dimensional rational lattice span and \(P\) a nonzero homogeneous real polynomial on it of degree \(l\ge2\). Let \(\mathcal P\) denote its symmetric polar form, so \(P(x)=\mathcal P(x,\ldots,x)\). Put
\[
    \mathcal D=\operatorname{span}_{\mathbb Q}
          \{x\mapsto \mathcal P(x,v,\ldots,v):v\in V\}.
\]
Polarization gives all contractions with arbitrary \(l-1\) rational arguments. This space has finite rational dimension even for real coefficients, by expanding in a fixed rational basis. Use the defect
\[
              \delta(U)=\dim_{\mathbb Q} U-
                           \dim_{\mathbb Q}(\mathcal D|_U).
\]
The rank of restriction is submodular: the kernels for \(U+U'\) intersect, and the kernel for \(U\cap U'\) contains the sum of the two kernels. Thus the defect is supermodular. Let \(W\) be a maximizer of minimum dimension. Write \(\mathcal D_0\) for the forms vanishing on \(W\). Their common rational kernel is \(W\), since enlarging \(W\) to that kernel does not raise restriction rank.

In fact
\[
                               P|_W=0.                         \tag{S9}
\]
Fix \(l-2\) rational arguments of \(\mathcal P\) in \(W\) and regard the two remaining arguments as a symmetric form \(B'\) on \(W\). If it is nonzero, let \(U\subsetneq W\) be its rational radical. The image of \(v\mapsto B'(v,\cdot)\) has dimension \(\dim W-\dim U\) over \(\mathbb Q\) and belongs to \(\mathcal D|_W\). By symmetry its entire image vanishes on \(U\). Therefore \(\dim(\mathcal D|_U)\le\dim(\mathcal D|_W)-\dim W+\dim U\), so \(\delta(U)\ge\delta(W)\), a contradiction. This proves (S9). In particular \(W\ne V\) and \(\mathcal D_0\ne0\).

For a basis \(D_1,\ldots,D_s\) of \(\mathcal D_0\), the coordinate map
\[
                   x\mapsto (e^{-t M D_i(x)})_{i=1}^s
\]
has the same linear-degree interpolation bound as in §1, for any fixed nonzero integer \(M\). Indeed the character constraints for a dimension-\(h\) translate span a space \(F\subset\mathcal D_0\) of dimension \(s-h\). Put \(U=\bigcap_{f\in F}\ker f\). Then
\[
      \dim U-\dim W\le\dim(\mathcal D|_U)-\dim(\mathcal D|_W)
                    \le s-\dim F=h .
\]
The fixed quotient lattice count and the same interpolation theorem apply. At a fixed target, surviving lattice points lie in a single affine coset of \(W\), or there are none.

### 5.2. A finite module of translated differences

For \(v\in\mathcal L\) write \(Q_v(x)=E(x+v)-E(x)\). Let \(\mathcal C\) be the rational span of the coefficients of \(E\) in lattice coordinates, regarded as constant functions, and
\[
             \mathcal H=\mathcal C+
                       \operatorname{span}_{\mathbb Q}\{Q_v:v\in\mathcal L\}.
\]
This is a finite-dimensional rational vector space of actual real-valued polynomials. Constants in it are exactly \(\mathcal C\). It is invariant under translations \(T_u f(x)=f(x+u)\), by
\[
                  Q_{u+v}=Q_u+T_u Q_v .                        \tag{S10}
\]
Throughout this proof a map on \(\mathcal H\) which fixes constants fixes them pointwise, even when polynomial coefficients are irrational.

Choose a fixed word of factors whose cumulative target displacements \(a_i\) include a basis of \(\mathcal H/\mathcal C\) in the form \([Q_{a_i}]\). This is possible successively. From any already reached displacement, the positive integer combinations of the independent leading labels enter a translated Zariski dense set. The coordinates of \([Q_v]\) are rational polynomials in the lattice coordinates of \(v\), by expansion using a rational basis of \(\mathcal C\). They span the full quotient on every such set. Select steps until the required basis is available.

Call this fixed word the beginning of a cell. Allow as cells this word alone and the word followed by one of the independent factors. Thus the cell displacements \(\mathscr D\) span \(V\) over \(\mathbb Q\), since their differences include all those leading labels. Inside all cells keep a position after each individual factor. Each cell has bounded length and finitely many possible shift lists, including every displacement from all marked terms in any fixed differential expansion. The heat powers inserted later do not enlarge this alphabet.

## 6. Transporting the polynomial data through adjacent cells

Fix a prospective sequence of cells. For each possible adjacent pair of cell types and each candidate pair of actual shift lists, denote all cumulative offsets in these two cells, relative to their starting boundary, by \(u_i\) on the actual path and \(a_i\) on the target. Take an integral basis over \(\mathbb Q\) of the kernel of the map \(v\mapsto\sum_i v_i[Q_{u_i}]\) to \(\mathcal H/\mathcal C\). For each basis relation write
\[
                   \sum_i v_i Q_{u_i}=c,\qquad
                   F_v(x)=\sum_i v_i Q_{a_i}(x)-c .
\]
There are finitely many such polynomials, since we use pairs of cells from a fixed alphabet. Choose a positive integer combination \(\rho\) of their allowed **cell displacements** on which the top homogeneous part of every nonzero \(F_v\) is nonzero. This is possible by the span property and polynomial density. All sufficiently large targets in a fixed narrow cone around that ray avoid the nonzero \(F_v\)'s. More precisely all points \(L\rho+w\) with \(L\ge L_*\), \(|w|\le c_* L\) avoid them for some \(c_*>0\). We use only paths starting at a fixed \(p=T\rho\) with every subsequent target cell boundary in this region.

For each nonzero \(F_v\) at a pair of adjacent cells use the Laurent factor
\[
                          \prod_i (H_i/H_0)^{v_i}-e^{-tc},        \tag{S11}
\]
where \(H_i\) are the heat multipliers in that pair and \(H_0\) is its local starting value. It vanishes on the proposed path and is nonzero at the target. Applying all factors costs bounded degree per cell. On any surviving path every relation of the actual offsets goes to the same relation of the target offsets **including its constant**. This holds also on any path satisfying the prescribed numerical energy tests exactly. The target offsets span \(\mathcal H/\mathcal C\) already in the first cell of the pair. Hence the alternative offsets have full rank, the kernels coincide, and there is a unique rational linear automorphism \(P_j\) of \(\mathcal H\) fixing \(\mathcal C\) and taking the actual \(Q_{u_i}\) to the target \(Q_{a_i}\). The index \(j\) is the starting cell. In the last cell define the map using just its own offsets, as obtained below. The possible maps belong to a fixed finite list and are determined by the offsets of the first cell alone: its target offsets have full rank and all the same kernel conclusions restrict to it.

Write \(v_j,d_j\) for the actual and target net displacements of cell \(j\). For a local offset \(u\) in the next cell with target \(a\), (S10) gives
\[
              P_j T_{v_j}Q_u=T_{d_j}Q_a.
\]
Thus \(T_{-d_j}P_jT_{v_j}\) maps the actual differences of the next cell onto its target differences, fixing constants. It is the unique next-cell map, including at the final cell. In particular
\[
          P_j T_{v_j}=T_{d_j}P_{j+1},\qquad
          P_j Q_{v_j}=Q_{d_j}.                                  \tag{S12}
\]
Iterating shows that for **any** cumulative offset \(u\) measured from the start of the entire sequence, with corresponding target \(a\), one has \(P_0Q_u=Q_a\). This follows by substituting (S10) successively, including at internal positions of the final cell.

For a surviving path with input label \(x\) after preparation, introduce the functional on the target module
\[
                   \mathcal E(f)=(P_0^{-1} f)(x)-f(p).
\]
It vanishes on constants. At a position with cumulative target displacement \(a\), the directly available heat ratio from the beginning, divided by its value at the target, is therefore
\[
                                e^{-t\mathcal E(Q_a)}.           \tag{S13}
\]
There is no dependence of \(P_0\) on the length of the sequence beyond a finite initial choice.

**Cost on the constant input.** The ideal computation retains the prescribed numerical energy after every individual factor, beginning with the preparation of a vector with leading label \(p\). The first cell costs a fixed number of positive heat steps, by finite spectral interpolation. For each completed ideal cell the preceding kernel test on that single cell is valid as well: include its individual relations in the original finite list and masks. At its start \(x_j\), the exact energy data on that cell imply
\[
                       f(x_j)=(P_j f)(p_j)
                              \quad\text{for all } f\in\mathcal H,
\]
where \(p_j\) is the target label at the same boundary. This uses the spanning list of the cell and exact equality of all its measured numerical differences. In the next cell any partial displacement from \(x_j\), including a partial term in the differential implementation, is taken from a fixed finite list of offsets \(w\) over at most two cells. Its numerical energy is
\[
                           E(p_j)+(P_j Q_w)(p_j).
\]
There are only boundedly many possibilities at each position, since the maps also come from a fixed list. This gives inductive bounded-cost interpolation of every operation on the ideal input and all intermediate supports. It avoids assuming that the current cell already satisfies an identity whose proof requires its own completed projections. The target survives by leading-label multiplication. As in §4, normalization and insertion next to the energy projections preserve the result on the unit while acting on arbitrary expanded paths by the masks.

## 7. Isolating the starting label

### 7.1. A finite family of interpolation tests on the module

Fix one possible \(P_0\). Suppose first that (S8) holds. Apply §5.1 to the leading form \(E_k\) of \(E\). The linear space \(\mathcal D\) there is contained in \(\mathcal H\). Indeed for every lattice \(v\), the \((k-1)\)-st finite difference in \(j\) of \(Q_{jv}\) is \(k!\mathcal P_k(x,v,\ldots,v)\) up to a constant in \(\mathcal C\). Rational \(v\)'s follow by rescaling. For each \(D_i\) in the basis of §5.1 use (S13) on the module element \(P_0 D_i\), so that the desired exponential argument is
\[
                            D_i(x)-(P_0D_i)(p).
\]
Here and below being able to use a module element means obtaining a fixed positive integral power of its exponential by Laurent operations. Clearing a common rational denominator and applying §5.1 on the box \(|x|\le2m\) gives a polynomial of degree \(O(m)\) in these exponentials, one at the target where all are 1. On this initial map it kills all lattice inputs off one fixed coset of \(W\), possibly all lattice inputs. On the surviving coset the restriction of \(E\) has degree at most \(k-1\) by (S9). Therefore the occurring inputs there are bounded by (S8).

Under (S7) alone repeat this construction on the surviving affine lattice coset. At a stage use one fixed lattice origin \(x_*\) in it, and the rational direction space \(U\) of the coset. If \(E(x_*+u)\) has degree \(l\ge2\) on \(U\), apply §5.1 there to its leading form. Each required contraction on this coset is, up to a constant, the restriction of an element of \(\mathcal H\): take the \((l-1)\)-st difference of \(Q_{jv}\) with \(v\in\mathcal L\cap U\), using coordinates \(x=x_*+u\). Constants can be retained as fixed nonzero scalar factors. Thus another degree-\(O(m)\) test, still normalized at the original target, confines the inputs to a fixed subcoset on which the degree drops again. If a target has no preimage on a given coset, that branch has no surviving inputs. The terminal case of an affine or constant restriction has bounded occurring inputs by (S7).

This makes a finite product of interpolation factors, over the degree drops and the finite list of \(P_0\)'s. The choices of cosets and origins are fixed once \(p\) and the list of possible \(P_0\)'s are fixed. They are independent of \(m\). The desired product has Laurent exponents of size \(O(m)\) in a fixed list of exponentials \(e^{-t\mathcal E(f)}\), \(f\in\mathcal H\), allowing a fixed common integral power as above. All exponents and factors refer to the same path positions, and a factor intended for a different \(P_0\) cannot undo a zero.

### 7.2. Preserving the top contraction space when (S8) holds

For the improvement under (S8), only elements \(f\in\mathcal D+\mathcal C\) should be needed, including after applying \(P_0\). This can be enforced by a fixed preliminary sequence of cells. Choose finitely many target directions \(d\), expressed as sums of cell displacements, so that \(\mathcal P_k(\cdot,d,\ldots,d)\) span \(\mathcal D\) over \(\mathbb Q\). Such directions exist by polynomial density of the positive monoid. For each \(d\) repeat one fixed word of cells with net direction \(d\) a fixed large number of times. The whole preliminary part is fixed and can be placed inside the cone by increasing \(T\).

Let \(a+jd\) be the successive target positions of one such run relative to the start of all cells. Write \(u_j\) for the actual cumulative offsets there. By (S12),
\[
                        Q_{u_j}=P_0^{-1}Q_{a+jd}.
\]
As a function of the integer index \(j\), this is a polynomial of degree at most \(k-1\) modulo constants. We claim the successive increments \(u_{j+1}-u_j\) are constant modulo the common rational radical of the homogeneous terms \(E_k,E_{k-1},\ldots,E_2\). For a homogeneous term the radical means vanishing upon insertion in any one slot of its polar form.

For the leading term compare the component of degree \(k-1\) in \(x\) in this identity. It equals \(k\mathcal P_k(x,\ldots,x,u_j)\). Hence \(u_j\) modulo the top radical is polynomial of degree at most \(k-1\) in \(j\), by injectivity of this rational-linear map on the quotient. Equivalently apply \(k\)-th finite differences in \(j\) to the identity before using injectivity. Each increment is drawn from a fixed finite list of net shifts of one word of cells. A polynomial of degree at most \(k-2\) taking values in a set of size \(A\) at more than \(A(k-2)\) distinct arguments must be constant, by applying a separating linear functional or counting the roots after subtracting a frequently attained value. Use runs also of length at least \(k+1\).

Descend to \(E_l\) by comparing degree \(l-1\) in \(x\). The terms from \(E_i,\ i>l\), depend on \(u_j\) modulo the radicals already treated, so they are polynomials in \(j\) of degree at most \(i-l+1\le k-1\). Subtract them and apply the same argument to the term linear in \(u_j\) from \(E_l\). This proves the claim. All run lengths here are fixed using the full finite shift list for each repeated word of cells.

Take the \((k-1)\)-st difference in \(j\). The actual offsets can be replaced by \(u_0+jv\), for the first actual increment \(v\), in every term modulo constants. We get
\[
 P_0^{-1}\mathcal P_k(\cdot,d,\ldots,d)
                  \equiv\mathcal P_k(\cdot,v,\ldots,v)
                                  \pmod{\mathcal C}.
\]
Consequently \(P_0^{-1}\) and \(P_0\) both preserve \(\mathcal D+\mathcal C\) by finite-dimensionality. It suffices to use the initial maps possessing this property in §7.1 since every survivor possesses it. No real nondegeneracy of the top form or its Hessian was used.

## 8. Encoding the powers in a short word

In fixed integer coordinates write, modulo constants,
\[
                Q_v(x)\equiv\sum_{1\le|\alpha|\le k-1}
                                       v^\alpha F_\alpha(x).   \tag{S14}
\]
The \(F_\alpha\)'s span \(\mathcal H/\mathcal C\) over \(\mathbb Q\): evaluate the polynomial at a nonsingular system of integer points and invert the rational coefficient matrix. Those with \(|\alpha|=k-1\) span precisely the classes of \(\mathcal D\), by expansion of \(E_k\) and polarization. Thus in the general case the interpolation of §7.1 only needs exponentials for these \(F_\alpha\), whereas under (S8) it needs only the last group by §7.2.

### A path through scaled interpolation points

Let \(N\) be the number of monomials in (S14). Choose offsets \(\gamma_1,\ldots,\gamma_N\) in the positive cell monoid with \((\gamma_i^\alpha)_{i,\alpha}\) invertible, by polynomial density. Put
\[
                      v_i=(L+iK)\rho+\gamma_i .
\]
Choose \(K\) large and then \(L\) large, integral, so \((v_i^\alpha)\) is still invertible: its determinant polynomial in \(K,L\) is nonzero at zero, so first avoid the finitely many \(K\) making it identically zero as a function of \(L\). These choices can satisfy the following additional conditions.

The initial offset \(v_1\) can be reached from the end of the preliminary cells by adding cells. Every \(v_{i+1}-v_i\) and \(2v_1-v_N\) is a sum of cell displacements. Indeed the coefficient vector expressing \(\rho\) in the fixed cell list is strictly positive, so a sufficiently large multiple absorbs each of the fixed signed differences. Fix words of cells for these moves. By taking \(K,L\) large they may also be taken to stay in the cone required by §6 when used as follows. For the moves \(v_{i+1}-v_i\) use \(K-O(1)\) complete copies of a word for \(\rho\) and then a bounded correction. For \(2v_1-v_N\) the same is possible with \(L+(2-N)K-O(1)\) copies and a bounded correction, since the remaining difference of the \(\gamma_i\)'s is fixed. The first arrival at \(v_1\) is a fixed finite calculation and can be accommodated by \(T\).

Visit, in order, the offsets
\[
                2^jv_1,\ldots,2^j v_N,\qquad 0\le j\le J,
                                                               \tag{S15}
\]
using the indicated move words repeated \(2^j\) times at scale \(2^j\). Every intermediate offset in that layer differs from a nonnegative multiple \(a\rho\), \(a\ge 2^j L\), by \(O(2^j)\), including unfinished copies. The constant can be chosen independent of \(L\). Thus increasing \(L\) and then \(T\) as above ensures all required target boundaries are in the cone, uniformly in \(J\). With \(b=2^J\), the total number of cells is \(O(b)\). None of these choices makes the initial \(p\) grow with \(b\).

### Realizing the interpolation polynomial

At every layer, (S13) and rational inversion of \((v_i^\alpha)\) give, by fixed Laurent monomials in the \(N\) observed heat ratios in that layer,
\[
                     \exp[-tM\,2^{j|\alpha|}
                                           \mathcal E(F_\alpha)]
                                                               \tag{S16}
\]
for all indicated \(\alpha\), with \(M\) a fixed positive integer clearing denominators. Choose the common integral powers in §7.1 also to absorb denominators of all the selected rational expansions in (S14) and this \(M\). This causes no change of the degree order or the target cosets, since all values being raised are positive reals. The interpolation product is now a Laurent polynomial in the layer-zero quantities (S16) with each exponent \(O(m)\).

For each such exponent \(v\), for a fixed \(\alpha\), write
\[
  v=q\,2^{J|\alpha|}+\sum_{j<J}s_j2^{j|\alpha|},
      \qquad 0\le s_j<2^{|\alpha|},
      \quad |q|\le 1+C m/b^{|\alpha|}.
\]
This includes negative \(v\) by Euclidean division. Implement it using (S16) at all layers. There are only \(O(1)\) measured positions per layer and fixed Laurent monomial coefficients for the conversion. Clearing across **all** interpolation terms therefore costs \(O(1+J+m/b^l)\), where \(l=1\) in the general case and \(l=k-1\) under (S8). This includes the common starting multiplier occurring in every ratio. The local tests (S11) and the implementation on the unit cost \(O(b)\). All Laurent clearings can be performed at the end, with normalization at the target, so every path eliminated by a test remains eliminated and only positive integer heat steps are required.

As in §4, fixed initial interpolation kills the finitely many residual nonconstant input energies. With \(b\) the next power of two above \(m^{1/(l+1)}\), the total length is \(O(m^{1/(l+1)})\). The number of marks is \(O(b)=o(m)\), so adjoint composition still gives (CC3a) on the required window. This proves Theorem P.

### Column growth with auxiliary multipliers

Suppose a fixed algebra of auxiliary multipliers as in §5 has \(d\) elements \(h_i\) with independent additive finer leading exponents as in [chain-cut §8.1](chain-cut.md). The original columns still have growth at least \(c m^d\). Include a cell type consisting of the same spanning initial word followed by \(h_i\) for each \(i\), retaining the initial options. Repeat the cone choice with this finite alphabet. If \(g\) denotes a word of cells realizing \(\rho\), take arbitrary sequences of blocks \(g^L\) followed by one of the new cells. Partial displacements have the form \(a\rho+O(1+j)\) after \(j\) blocks, \(a\ge j L\). Large fixed \(L,T\) therefore keep the computation in the cone. The ideal energy projections and bounded interpolation at the end of §6 apply indefinitely. The finer leading exponent of block \(i\) is
\[
               L\nu(g)+\nu(\text{spanning initial word})+\nu(h_i).
\]
To ensure independence, allow the terminal cell to contain \(h_i^K\) in place of \(h_i\), choosing a fixed common \(K\) **before** choosing the cone. Indeed a maximal minor of the vectors \(\nu(\text{spanning initial word})+K\nu(h_i)\) has nonzero leading coefficient in \(K\). Having chosen \(K\), the corresponding minor after adding \(L\nu(g)\) has nonzero constant term in \(L\). Choose \(L\) large avoiding its zeros. Fixed-order products indexed by all \(d\) counts of total at most \(m\) give independent columns by their leading exponents, at length \(O(1+m)\). This argument requires the specified differential-list implementation of the auxiliary algebra. It does not presume that a general higher-order generator has the Laplacian double-commutator identity.

### Nonquadratic one-step examples

On a flat torus take \(E(n)=|n|^{2a}\), integer \(a\ge2\), with a full set of generating sine and cosine marks. For sufficiently large fixed time \(t\), the real Fourier series of the step kernel has constant term 1 and sum of absolute nonconstant coefficients below 1, so this is a strictly positive stationary Markov step. The theorem gives length \(O(m^{1/(2a)})\) on the frequency window. More generally one may replace a nonnegative quadratic subgroup-chain energy \(E_0\) in (CC2) by \(E_0^a\). The spectral series is likewise uniformly close to the constant kernel at sufficiently large time since the diagonal of each invariant spectral projector is its dimension in normalized volume, with polynomial spectral counting. Here even the earlier Laplacian gradient-algebra implementation is available: on each bounded list of numerical energies, \(E_0\) is the nonnegative \(a\)-th root of \(E\), so each required lower-order scalar is interpolated at exactly the same cost. Each example retains the fixed positive step. No assertion about positivity at arbitrarily small times is needed.

## 9. Intermediate growth and the polynomial filtration

In fact for any integer \(2\le h\le k\) satisfying
\[
           E(x)/|x|^{h-1}\longrightarrow\infty
                              \quad(x\in\Gamma,\ |x|\to\infty)
\]
the length is \(O(m^{1/h})\). This need not coincide with the ambient polynomial degree. To see it let \(\mathcal H_j\) be the span of \(\mathcal C\) and the \(F_\alpha\) of (S14) with \(|\alpha|\ge j\). Use \(\mathcal H_k=\mathcal C\). The preliminary runs in §7.2 can force every surviving \(P_0\) to preserve this entire filtration.

For each \(j=1,\ldots,k-1\) choose enough run directions \(d\) that their vectors of degree-\(j\) monomials span the corresponding rational coordinate space, again by density of the cell monoid. Take the fixed lengths in §7.2 so that along each run every actual displacement is affine in the repetition index modulo the common nonlinear radical. The \(j\)-th forward difference of \(Q_{a+ld}\) at \(l=0\) belongs to \(\mathcal H_j\), and modulo \(\mathcal H_{j+1}\) it is
\[
                        j!\sum_{|\alpha|=j} d^\alpha F_\alpha .
\]
Its image under \(P_0^{-1}\) is the corresponding difference along an affine progression of actual offsets, modulo constants, so belongs to \(\mathcal H_j\). Descend from \(j=k-1\) to \(1\) using the spanning directions and the previously established invariance of \(\mathcal H_{j+1}\). This gives the inclusion for \(P_0^{-1}\) and hence equality by finite-dimensionality.

The degree-drop procedure of §7.1 can stop as soon as the restricted degree is at most \(h-1\). Every contraction used earlier on a coset of restricted degree \(l\ge h\) is obtained by taking \(l-1\) differences, hence lies modulo constants in the restriction of \(\mathcal H_{l-1}\subset\mathcal H_{h-1}\). Its \(P_0\)-transform also belongs there. In the compression of §8 all the needed exponents consequently have \(|\alpha|\ge h-1\). Taking \(b\) comparable to \(m^{1/h}\) proves the bound.
