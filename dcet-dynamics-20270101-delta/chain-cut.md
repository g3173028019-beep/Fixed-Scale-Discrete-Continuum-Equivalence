# A single measured time on subgroup chains

One positive heat step suffices for the sharp directed dimension obstruction on compact homogeneous subgroup chains with quadratic joint energies. No rationality, positive definiteness on the entire label space, or quantitative lower bound on high spectral gaps is needed. A short sequence of joint shifts is chosen at a *fixed generic starting label*. It distinguishes all proper rational relations between those shifts. The remaining interpolation takes place on an algebraic torus. An isotropic subspace accounts for possible failures of interpolation on the full lattice.

## 1. Setup

Let \(X=G/H\) be a compact homogeneous manifold of dimension \(d>0\), \(G\) compact connected and \(H\) closed. Use a \(G\)-invariant Riemannian metric and the joint representation labels of [JC](normal.md) from a fixed chain of compact connected subgroups ending at \(H\). The heat generator is scalar on each joint block of type \(\lambda\) and the scalar is
\[
                  E(\lambda)=B(\lambda,\lambda)+\ell(\lambda),     \tag{CC1}
\]
where \(B\) is a real symmetric bilinear form and \(\ell\) is real linear on the joint weight span. This holds for [LC](Lie2.md), including signed linear combinations of nested subgroup Casimirs and arbitrary quadratic terms in commuting center variables. It also holds for the flag metrics in the finite case of [FLG](review-sumrank.md). Use the one positive step \(K=e^{-tL}\) at any \(t>0\), and a finite real observed mark space containing the unit and contained in a finite representative sum. A complete band has this property.

For a separating complete band, or more generally whenever the original marks have independent differentials of rank \(d\) at one point, a stationary countable realization with bounded observed marks, bounded jumps and (AC2) in separated dimension \(n\) must have \(n\ge d\). The upper bound of JC is valid already for all mixed times. The proof below constructs a constant selector of length \(O(m)\) on all joint labels of size \(O(m)\). This is an exact test at the chosen step. Its coefficients need not be well conditioned.

Write \(\Gamma\) for the set of occurring joint labels, \(\mathcal L\) for their generated lattice and \(V=\mathcal L\otimes\mathbb Q\) for its rational span. The top label dominates the other labels in norm up to a fixed factor by restriction. Ellipticity relative to the normal Casimir gives
\[
            B(x,x)\ge c|x|^2-C(1+|x|)\qquad(x\in\Gamma).          \tag{CC2}
\]
The constant has label zero and is a simple energy space. Multiplication by a fixed representative function has shifts in a finite subset of \(\mathcal L\), by tensor reciprocity at every level, as in JC.

## 2. Interpolation on a quadratic lattice

We need a particular form of the interpolation theorem of [Fischler and Nakamaye, Proposition 3.2](https://arxiv.org/pdf/1209.2354#page=8). On the complex torus \((\mathbb C^*)^s\) use the embedding \([1:z_1:\cdots:z_s]\) in projective space. If finite sets \(\Omega_m\) have the following property then arbitrary data on them can be interpolated by ordinary polynomials of degree \(O(m)\). For every translate of every connected algebraic subtorus of positive dimension \(h\), the set of \(h\)-fold products of points of \(\Omega_m\) in that translate must have cardinality at most \(C m^h\), with \(C\) uniform. Indeed use their result at multiplicity one, taking degree a sufficiently large fixed multiple of \(m\). The closure of the chosen torus is projective space, so dehomogenization gives the assertion. We use the standard character description of subtori, whose annihilating integral characters have rank \(s-h\).

For a rational subspace \(U\subset V\) define
\[
 U^\perp=\{v\in V:B(v,U)=0\},\qquad
 \delta(U)=\dim U+\dim U^\perp-\dim V .
\]
These dimensions are **over the rationals**, even for irrational coefficients in \(B\). Choose a maximizer \(W\) of \(\delta\) of minimum dimension. Then
\[
                   W\subset W^\perp,\qquad W^{\perp\perp}=W.      \tag{CC3}
\]
Indeed \(\delta\) is supermodular, since \((U+U')^\perp=U^\perp\cap U'^\perp\) and \((U\cap U')^\perp\supset U^\perp+U'^\perp\). The intersection of any two maximizers is again a maximizer. Thus the minimum-dimensional one is unique and contained in every maximizer. Since \(W^{\perp\perp}\supset W\), passing to \(W^\perp\) cannot decrease \(\delta\), proving both assertions.

Take any basis \(u_1,\ldots,u_s\) of \(W^\perp\) in the lattice and form
\[
           Z(x)=\big(\exp(-2t B(x,u_i))\big)_{i=1}^s .
\]
Here \(s>0\) by (CC2) and the unbounded label set. For any fixed \(C_0\), nonzero integer \(a\) and fixed target \(z_*\) in the positive torus, the sets
\[
    \Omega_m=\{Z(x)^a:x\in\mathcal L,\ |x|\le C_0m\}\cup\{z_*\}
\]
satisfy the interpolation hypothesis. To see this, fix a subtorus of dimension \(h\). Its integral character constraints, written using the \(u_i\), span a rational space \(F\subset W^\perp\) of dimension \(s-h\). The preimage of the subtorus under \(Z^a\) is \(\mathcal L\cap U\) for \(U=F^\perp\), because the exponentials are positive real. We have \(W\subset U\) and \(U^\perp\supset F\), hence by maximality
\[
               \dim U-\dim W\le s-\dim U^\perp\le h .
\]
The whole kernel on the lattice is \(\mathcal L\cap W\) by (CC3). Modulo this fixed primitive sublattice, the possible differences of points in a single translate lie in a rational space of dimension at most \(h\). In fixed quotient lattice coordinates they have size \(O(m)\). Project to at most \(h\) coordinates injectively on that space; the bound on the number of differences is \(O(m^h)\) independently of \(F\). The same argument applies to \(h\)-fold products, whose lattice sizes grow by at most the fixed factor \(h\). The added target costs at most \(h+1\) choices for its number of appearances. This proves the claim.

It follows that a polynomial in the components of \(Z^a\), of degree \(O(m)\), can equal one at \(z_*\) and annihilate all the displayed other points. On the occurring labels the surviving fiber is bounded independently of \(m\). Indeed if it is nonempty, choose one fixed lattice preimage \(x_*\). Every other preimage lies in \(x_*+W\). By (CC3), \(B(x,x)\) grows at most linearly there. Compare (CC2). This last argument is the reason one can afford failure of interpolation along \(W\).

## 3. Leading labels and a fixed test path

For each nonzero finite representative sum define its leading joint label using a translation-invariant lexicographic order on the weight lattice strictly increasing under every nonzero nonnegative combination of the positive simple roots in any factor. One can use first a functional positive on all those simple roots, then coordinate tie-breakers. We claim
\[
                      \operatorname{lead}(fg)
                         =\operatorname{lead}(f)+\operatorname{lead}(g).
                                                                    \tag{CC4}
\]
To see this pull the functions back to \(\prod_{j=0}^s G_j\) by \((g_0,\ldots,g_s)\mapsto g_0\cdots g_s H\). This is injective and multiplicative. A joint block pulls into the corresponding Peter–Weyl block for the product group by inserting the chain intertwiners as in (NH9); all factors use the same label convention, or its dual. Product types are bounded above by the Cartan sum in each factor. The Cartan-sum projection of the product of two nonzero single-block functions is nonzero. Indeed choose a common left translation on the product group so both have nonzero left highest components. Such choices are open dense by irreducibility and analyticity, even with multiplicities. The component of their product at the sum of these extremal weights is the product of these two components, nonzero by analyticity and connectedness. No lower type can contain that weight. Translating back preserves the Cartan-sum block. This proves (CC4) by strict compatibility of the order with addition.

Let \(\mathcal P\) be the polynomial algebra in the measured marks. Its leading labels span \(V\) provided the marks have differential rank \(d\) somewhere. Here is the count for this assertion, which avoids requiring the marks to contain any particular highest vectors. Let \(r=\dim_{\mathbb Q} V\). Every joint block of size \(|\lambda|\le M\) has dimension \(O((1+M)^{d-r})\) uniformly. Indeed the [joint slice calculation (NH9)–(NH12)](normal.md) bounds the top dual dimension by \(O((1+M)^b)\) and the multiplicity dimension by \(O((1+M)^c)\) by injection into polynomials of degree \(O(1+M)\) in \(c\) slice coordinates. There \(r+b+c\le d\). Equivalently these bounds follow by the finite label count in the same proof. This use of JC concerns its continuum representation theory alone.

The space of polynomials in the marks of degree at most \(M\) has dimension \(\gtrsim M^d\) by the chart, and all its labels have norm \(O(1+M)\) by bounded shifts. Its dimension is at most the sum of dimensions of its possible leading blocks, by successive elimination in the finite ordered filtration. A proper rational span for the leading labels would allow only \(O((1+M)^{r-1})\) of them. This contradiction proves the claim. The same reasoning applies to a full-rank mark tuple on a finite isometric quotient pulled back to \(X\).

Choose fixed polynomials \(f_1,\ldots,f_r\) with leading labels \(\tau_1,\ldots,\tau_r\) forming a rational basis of \(V\). Write \(a_j=\tau_1+\cdots+\tau_j\), \(a_0=0\). From a starting vector which is a polynomial of leading label \(p\), prescribe the successive numerical energy values
\[
                              E(p+a_j),\qquad 0\le j\le r .
\]
Apply multiplication by \(f_j\) at each step, projecting initially and after each multiplication to the prescribed numerical energies. By (CC4) and induction the result after each projection is nonzero with leading label \(p+a_j\). Other labels of the same energy cause no problem. We next install the energy tests at a cost linear in the window size, using only the one given heat step.

Let \(N_0=V^\perp\), the **rational** radical, and \(\bar V=V/N_0\). Retain a set \(I\subset\{1,\ldots,r\}\) for which the \(a_j\), \(j\in I\), form a basis modulo \(N_0\). In any expansion of the fixed polynomials into words of the original marks with arbitrary heat powers interspersed, the possible tuples \(u=(u_j)_{j\in I}\) of cumulative shifts from the beginning to the indicated positions belong to a fixed finite set. This is independent of the test label \(p\), the heat powers and the spectral window. At a starting label \(x\) the energy differences there are
\[
              L_j^u(x)=2B(x,u_j)+B(u_j,u_j)+\ell(u_j).
\]
For each tuple failing to span \(\bar V\) choose a nontrivial integral relation \(\sum_{j\in I} n_j u_j\in N_0\). Then \(\sum n_j L_j^u(x)\) is constant in \(x\). On the target list \(\sum n_j L_j^a(p)\) is **nonconstant** in \(p\), since \(\sum n_j a_j\notin N_0\). Choose \(p\) among the nonnegative integer combinations of \(\tau_1,\ldots,\tau_r\), avoiding all these finitely many proper affine equations. This is possible since the integer orthant in a basis is Zariski dense. It is the leading label of a fixed product \(f_*\) of the chosen polynomials. The choice is made once, before varying the window size.

## 4. Killing every other input in a growing window

Let \(F_m\) be the sum of all joint blocks of norm at most \(m\). Starting from the constant first prepare \(f_*\), then perform the test of §3. These fixed calculations can be implemented on the constant by finite signed lists of measured words. All intermediate spectra in the ideal calculation are finite. On any such finite spectrum the distinct one-step heat multipliers are nonzero and distinct for distinct numerical energies. A polynomial in \(K\) without a constant term can therefore give the identity or any of the prescribed projections on that set by ordinary interpolation. Insert interpolated identities between original marks even within a single polynomial. Allow complex linear combinations using the real mark space. Pad by positive heat steps at the ends, with scalar adjustment on the target. Outside this calculation the lists may behave arbitrarily subject to the fixed finite shift bound.

At the test positions, including the start after preparing \(f_*\), let \(H_j\) denote the heat multiplier on the path's label there. By inserting additional heat steps one can multiply the path expansion by any polynomial in these variables. Laurent polynomials can be used after clearing denominators by a common monomial. Normalize each resulting polynomial by its value at the target \(H_j^0=e^{-t E(p+a_j)}\), whenever this value is nonzero. This gives a legitimate finite sum of longer words; negative waits never occur. It preserves the nonzero result on the constant since the original interpolated projections already enforce exactly these numerical energies on that input. More explicitly, insert the extra powers next to the projection polynomials. For each individual monomial they act by scalars at all earlier successfully projected positions, so the same interpolation remains valid at the next one.

For every deficient tuple from §3 the Laurent monomial \(\prod_{j\in I}(H_j/H_0)^{n_j}\) is constant on that tuple and differs from its target value. Subtract this constant to kill the tuple. For a spanning tuple choose integral combinations of the shifts \(u_j\) equal modulo \(N_0\) to \(a u_i'\), where \(u_i'\) are the basis elements of \(W^\perp\) in §2 and \(a\) is one fixed positive common denominator. Thus fixed Laurent monomials in the ratios \(H_j/H_0\), divided by fixed nonzero scalars, give precisely \(Z(x)^a\) on that tuple. Evaluate the same expressions at the target to get \(z_*\). Use the interpolating polynomial of §2 at \(z_*\), for a box including all possible \(x\) from initial \(F_m\). Its degree is \(O(m)\). On this tuple it kills every label except a bounded set independent of \(m\).

Multiply the factors for all tuples, a fixed finite number, and clear the Laurent denominators. The total extra degree is still \(O(m)\). Every surviving path from \(F_m\) now has bounded \(x\), and hence bounded **original** input label, since the preparation uses fixed shifts. Before the preparation insert one further fixed heat polynomial preserving the constant and killing all the nonconstant energies in that bounded set of original labels. Denote the resulting list by \(U_m\). We have proved
\[
                  U_m(F_m\ominus\mathbf1)=0,\qquad U_m1\ne0 .
\]
Every list term contains only a **fixed** number of genuine mark multiplications, independently of \(m\), despite the longer waits. Consequently \(U_m^*U_m1\) has support inside a fixed window, contained in \(F_m\) for all sufficiently large \(m\). It is orthogonal to \(F_m\ominus\mathbf1\), so
\[
          \left.\frac{U_m^*U_m}{\|U_m1\|^2}\right|_{F_m}
                          =\left.\Pi_{\mathbf1}\right|_{F_m}.      \tag{CC3a}
\]
This is a positive-step selector of length \(O(m)\) with positive steps at both ends. All adjoints in the continuum calculations mean formal reversals of the corresponding lists when evaluating the scalar identities on a directed realization.

## 5. Counting independent columns without interpolating their internal gaps

The following expansion argument was supplied by the one-time rank collaborator. Let \(W_m\) be the span of all vectors obtained from \(1\) using at most \(m\) factors \(K M_f\), including the unit mark. It consists of finite representative sums, hence analytic functions. Write \(w_m=\dim W_m\). Choose \(d\) independent measured coordinates \(f_1',\ldots,f_d'\) on a patch. Their polynomial ring is free and the module of analytic functions is torsion free by connectedness. For a finite-dimensional subspace \(W\), choose a basis of its rational-function span in the localization by this polynomial ring. Express a vector-space basis of \(W\) therein and clear a common denominator. This embeds \(W+\sum_i f_i'W\) linearly into a finite direct sum of polynomial rings, respecting the indicated multiplications.

Choose leading monomials with their summand tags by echelon elimination in any monomial order. Each set \(S\subset\mathbb N^d\) of leading exponents for a given tag contributes at least \(|S|+|S|^{1-1/d}\) distinct exponents to the enlarged space when nonempty. Indeed a shift along coordinate \(i\) adds an exponent beyond the end of each occupied \(i\)-line, and by the discrete Loomis–Whitney inequality at least one projection deleting one coordinate has size at least \(|S|^{1-1/d}\). Sum over tags. Since \(K\) is injective and \(W_{m+1}\) contains the heat of this enlargement of \(W_m\),
\[
                    w_{m+1}\ge w_m+w_m^{1-1/d}.
\]
Thus \(w_m\gtrsim(1+m)^d\), for instance by comparing successive \(d\)-th roots.

Orthonormalize the \(w_m\) columns, writing them as \(A_j1\) for signed lists of length at most \(m\). Use lists beginning in a heat step on the left, adding a blank on the constant there if needed. On the right of each list place the self-adjoint selector (CC3a) made on a window of radius \(C m\) containing every \(A_i^* A_j1\) by bounded label shifts. The new halves \(B_j\) have length \(O(m)\), positive steps at both ends, and \(B_i^* B_j1=\delta_{ij}1\). [The alternating cut bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) now gives
\[
                 c m^d\le w_m\le V(C' m).
\]
Indeed at any fixed \(m\) the \(k\)-pair matrix is the identity of size \(w_m^k\), while retaining the first cut on a set of mass at least \(1-e^{-Ak}\) costs rank at most \(e^{o(k)} V(C'm)^{k-1}\). Choose \(A\) large enough for the operator norm error to be below one, then take \(k\)-th roots. All coefficient costs are fixed before \(k\) varies. Packing proves \(n\ge d\).

This argument includes every separating complete band on the homogeneous space. For a finite free isometric quotient it applies whenever the actual measured marks have full differential rank at one point downstairs, by lifting to the cover. For the hypotheses just proved, combining the result with [JC](normal.md) gives exact one-step minimum \(d\) for both the concentrated and the full norm-cutoff directed problems. The same lower bound holds under the decay or oscillation condition that implies concentration in [the one-step tests](review-tick.md). In the separating case, the construction and obstruction there also give the sharp exponent \(2n/d\) in the likelihood experiment: all labels in NH–JC have size \(O(1+\sqrt E)\), and the bounded joint shifts and (CC1) give bounded square-root energy shifts. The decay construction concerns the stationary likelihood words only.

## 6. Making the selector sublinear

The previous proof can be strengthened to length \(o(m)\). The key is to repeat directions in the **target** list and impose rational relations on all their heat ratios. No Weyl rigidity of an alternative path is needed. We give the quantifiers since a coefficient or conditioning estimate does not follow from this argument.

Fix an arbitrary integer \(b\ge1\). After the original \(r\) positions append, for each \(j\in I\), a run of \(b\) copies of a fixed polynomial with leading label \(a_j\), for instance \(f_1\cdots f_j\). Extend the target cumulative-shift list \(a\) accordingly, starting at zero. Include every test position, even those outside \(I\). Denote the length of the enlarged list by \(l\). For each possible cumulative-shift list \(u\) at these positions let
\[
       N_u=\{v\in\mathbb Q^l:\ \sum_j v_j u_j\in N_0\},
\]
and define \(N_a\) likewise. There are only finitely many lists at this fixed \(b\). For any \(N_u\not\subset N_a\), choose an integral vector in \(N_u\setminus N_a\). As in §3, avoid the corresponding affine equation by choosing the target starting label \(p=p(b)\) generically among available sums. Use also an integral basis over \(\mathbb Q\) of each \(N_u\).

For every selected relation, if the constant value of its associated Laurent monomial on the list differs from the target, annihilate the list by subtracting that value. This requires only a fixed cost depending on \(b\). On every list not annihilated we have \(N_u\subset N_a\). In fact equality holds: the target has rank \(\dim\bar V\), the largest possible. Moreover the target and alternative energy differences agree on every rational relation of that common kernel. With normalized ratios
\[
                Z_j=\frac{H_j/H_0}{H_j^0/H_0^0},\qquad Z_0=1,
\]
we thus have \(\sum v_j\log Z_j=0\) for every \(v\in N_a\) on each such path. In particular, in the run belonging to \(j\in I\), starting at position \(k_j\),
\[
                   Z_{k_j+s}/Z_{k_j}=Z_j^s
                                \qquad(0\le s\le b).             \tag{CC5}
\]
This uses exact equality of the affine constants, even when the linear term \(\ell\) does not vanish on \(N_0\).

Now use the interpolation factors of §4 for each possible **initial prefix** \((u_j)_{j\in I}\) of survivors, without distinguishing their continuations. This set of candidate prefixes is bounded independently of \(b\), since it uses only the original fixed polynomials. It spans \(\bar V\) for each survivor by the kernel equality. Express the interpolation product as a Laurent polynomial in the \(Z_j\), \(j\in I\), normalized to equal one at \(Z_j=1\). Its monomial exponents have absolute value at most \(C m\) with \(C\) independent of \(b\) for all sufficiently large \(m\) at each fixed \(b\). Indeed the integer combinations of §4 come from a fixed finite set. The window after the preparation is contained in \(|x|\le2m\) for large \(m\), and the subtorus counting bound of §2 is uniform in the added target point. Changing the target normalization changes only scalar coefficients.

Use (CC5) to encode each power \(Z_j^v\), writing \(v=bq+s,\ 0\le s<b\), by
\[
              (Z_{k_j+b}/Z_{k_j})^q (Z_{k_j+s}/Z_{k_j}).
\]
Thus at the two endpoints of each run only \(O(1+m/b)\) powers may have to be cleared, and at all the intermediate positions only a bounded amount per position. There are a fixed number of runs. The whole new selector, including the additional bounded-input kill of §4, has length
\[
                              C' m/b+C_b ,
\]
where \(C'\) is independent of \(b\). The right side after substitution has the same action on the constant and every surviving path; the other paths have already been killed. The number of true multiplications is bounded for fixed \(b\), and the support argument for (CC3a) still holds for large \(m\). Taking the upper limit of the minimum length divided by \(m\) and then letting \(b\to\infty\) proves that selectors \(S_m\) of length \(o(m)\) exist. This does not estimate their coefficient sums.

## 7. Reversible placement at one time

**Corollary.** Under the hypotheses of §1, including full differential rank of the measured tuple on a patch, every reversible stationary model matching all words at this single time has \(n\ge d+1\). No concentration, cutoff or lower bound on atom masses is required.

Take a nested orthonormal basis of the \(W_s\) of §5 and list operators \(A_i\) with \(A_i1\) that basis. For \(i\le w_s\) the cost is at most \(s+1\). For all \(i,j\le w_m\), the vectors \(A_i^*A_j1\) lie in \(F_{Cm}\). Thus
\[
                  S_{Cm}A_i^* A_j1=\delta_{ij}1 .
\]
In the discrete model these are pointwise identities at every positive-mass site: the squared norm of the difference is a measured scalar word combination by reversibility, with positive padding at the leftmost selector. Remove zero-mass sites. Put \(u(y)=((\widetilde A_j1)(y))_{j\le w_m}\) using the hidden lists. For every site \(x\) the rows \(u(y)\) within \(a_m+s+1\) jumps of \(x\), \(a_m=\operatorname{length}S_{Cm}=o(m)\), span the **same** first \(w_s\) coordinate vectors for every \(s\le m\). This follows by using the row of \(\widetilde S_{Cm}\widetilde A_i^*\) at \(x\).

Here is a direct packing proof of the critical exclusion. Scale the spacing to one and let \(A\ge1\) bound one jump in Euclidean sup norm. Already \(s=m\) excludes \(n<d\). Assume \(n=d\), center coordinates at a site, and let \(R=10Am\). There are at least \(c R^d\) sites in the cube of radius \(R\) by the preceding row bound, and at most \(C R^d\) in the cube of radius \(2R\). Restrict the row family to the latter cube. Partition it by nested ambient grids of side lengths \(l_i=B^i l_0\le R\), where \(B\) is a large integer fixed below and \(l_0=\lceil 32A(a_m+2)\rceil\). Use a common shift uniformly distributed over a largest grid cell.

At side \(l\), call a cell good if it contains a site of the inner cube at sup distance at least \(l/4\) from the cell boundary. A fixed inner site has probability \(2^{-d}\) to be so positioned. Packing bounds its cell by \(C l^d\) sites, so the expected number of good cells is at least \(c_1(R/l)^d\). In every good cell the restricted rows span the same coordinate space of dimension at least \(c_2 l^d\), by taking \(s=\lfloor l/(16A)\rfloor\). Its needed neighborhood stays in both the cell and the larger cube. Constants may depend on the placement but not on \(m,l,B\).

When joining cells of side \(l\) into parents of side \(Bl\), each parent with \(h\) good children loses at least \((h-1)_+ c_2l^d\) in summed span dimension. There are at most \(C_3(R/(Bl))^d\) parents meeting the outer cube for \(Bl\le R\). Choose \(B\) so \(C_3 B^{-d}<c_1/2\). The expected dimension loss on **each** joining level is therefore at least \(c_1 c_2 R^d/2\). Total loss cannot exceed the number of available rows, at most \(C R^d\), whereas the number of levels tends to infinity because \(a_m=o(m)\). This contradiction proves the corollary.

In particular the reversible upper bounds of [RO](reversible.md) under these one-time hypotheses are sharp already at a single positive step. The projected directed and reversible lower proofs above concern the word law itself, with no semigroup requirement on the discrete side.

## 8. Full gradient rank suffices, even when the original marks miss directions

In §§1–7 replace the differential rank hypothesis on the marks by full differential rank somewhere in the unital algebra \(\mathcal A\) they generate under products and \(\Gamma(f,g)=\langle df,dg\rangle\). Assume as before the marks are finite representative sums. Both one-time dimension conclusions still hold:
\[
           n\ge d\quad\text{under (AC2)},\qquad
           n\ge d+1\quad\text{under reversibility alone}.         \tag{CC6}
\]
All the upper conclusions for complete bands are unchanged. We prove this separately because one cannot simply insert a new gradient letter at the cost of a bounded number of steps on arbitrary inputs.

Every \(f\in\mathcal A\) is a finite representative sum, and \(M_f\) is a fixed sum of lists in \(L\) and the original multiplications by
\[
                       2M_{\Gamma(f,g)}=[M_f,[L,M_g]] .
\]
On a set of input vectors supported in a bounded number of joint labels, a fixed such list is implemented with boundedly many measured positive steps: only a bounded number of intermediate numerical energies occur, and one interpolates each polynomial in \(L\), including the identity, by a polynomial without constant term in \(K\). The same assertion holds when only the number of distinct intermediate **numerical energies** is bounded. Coefficients may depend on the input support. In particular every fixed calculation from \(1\) uses finitely many steps.

Use \(\mathcal A\) in place of \(\mathcal P\) for the selectors of §§3–4 and 6. Monomials of degree at most \(M\) in a fixed independent chart of gradient expressions still give \(\gtrsim M^d\) dimensions at label size \(O(M)\). Thus the leading labels still span \(V\). On the constant every template calculation still uses only finitely many spectra, and every fixed auxiliary multiplier has a fixed bound on mark count and label shifts when implemented by those differential lists and spectral interpolation. This is all the selector proof requires. It remains to prove \(w_m\gtrsim m^d\) for the **original** single-step columns.

### 8.1. Independent leading vectors

In addition to the joint label we can choose a finer additive leading exponent on nonzero members of \(\mathcal A\) with the following properties:

* the first coordinates are the leading label;
* the exponent of a product is the sum of the exponents;
* on labels of size at most \(M\) all exponent coordinates are \(O(1+M)\), and distinct leading exponents certify linear independence.

To construct it, use the product-group pullback of §3. At the leading label take the component in the matrix coefficient line given by a highest vector on both sides of the matrix pairing, that is, the coefficient of \(g\mapsto\langle v,\pi(g)v\rangle\) with \(v\) a unit highest vector. Normalize this coefficient to be one on the indicated function. This pair of torus weights is extremal in both directions. Its coefficient on the Cartan product of two leading blocks is the product of the coefficients, since the tensor of the two highest vectors is unit highest of the Cartan component and no other pair of weights can sum to those extremes. A dual convention for labels only changes the weight coordinates by a fixed linear map.

Before reading the coefficient, apply independent left and right translations in complex unipotent directions that move this pair of extremal functionals towards the other weights. More explicitly, in the two representation factors of the matrix coefficient space choose ordered root exponentials acting on the dual of each extremal line, in the lowering or raising direction from that extremum. The extremal coefficient of the translated block is a polynomial in their parameters. Its coefficients detect the entire block by the ordered lowering theorem on each dual factor. Its degree is \(O(1+M)\) by the weight bound. Translation is multiplicative, and the same polynomial product identity holds for the complexified translations by local analytic continuation. The leading monomial in any fixed multiplicative order supplies the extra exponent coordinates. Use lattice coordinates for the leading label and independent parameters for all of the fixed root lists.

On a finite-dimensional space, echelon elimination first in leading labels and then in these polynomial coefficients gives as many distinct leading exponents as its dimension. The chart monomials just considered thus give \(\gtrsim M^d\) distinct integer vectors in a box of size \(O(1+M)\). Choose \(d\) fixed elements \(h_1,\ldots,h_d\in\mathcal A\) with linearly independent leading exponents. Otherwise every such box would contain only \(O((1+M)^{d-1})\) possible exponents. We shall realize enough products of these leading vectors by adding a fixed sequence of steering factors before each one.

### 8.2. A finite preparation controlling the energy differences

Use \(f_j,\tau_j,a_j,I\) as in §3, now from \(\mathcal A\). A bar denotes the class modulo the rational radical \(N_0\). The initial template applies \(f_1,\ldots,f_r\). Extend it by a run of repeated factors for each direction
\[
                 d'=a_j,\quad a_j+a_k\quad(j,k\in I,\ j<k
                                      \text{ for the pair sums}).
\]
For each such direction take a fixed product of the \(f_i\) with that leading label. Repeat it more times than its number of possible one-factor label shifts. The list length is fixed. At each position retain the numerical energy prescribed by adding the leading label of the factor to the current target. Begin with a fixed preparation of leading label \(p=T\rho\), where \(\rho\) is a positive integer combination of the \(\tau_j\) and \(T\) is a large positive integer. The preparation is the corresponding product from the unit followed by the target energy projection. The choices of \(\rho,T\) are specified below.

Consider any path of actual nonzero joint-block contributions to this finite calculation, starting after that preparation at a label \(x\) of energy \(E(p)\). Denote its cumulative shifts at the first \(r\) positions by \(u_j\). For generic \(\rho\) and sufficiently large \(T\), the argument of §3 forces \(\bar u_j\), \(j\in I\), to be a basis. Indeed, each deficient tuple would impose a fixed nontrivial affine equation in \(p\). Let \(P\) be the rational isomorphism of \(\bar V\) taking those \(\bar u_j\) to \(\bar a_j\). Equality of numerical energy differences at these positions gives
\[
          B(x,v)=B(p,P\bar v)+k(\bar v) \quad (v\in V)             \tag{CC7}
\]
for a rational-linear functional \(k:\bar V\to\mathbb R\), with \(B\) read on classes. Both \(P\) and \(k\) come from a fixed finite list independent of \(p\): solve in the indicated basis using the constants \(B(a_j,a_j)+\ell(a_j)-B(u_j,u_j)-\ell(u_j)\), divided by two.

For every step of this entire finite template let \(v\) be its actual increment and \(d'\) its prescribed increment. Substituting (CC7) into the equality of step differences gives
\[
                   2B(p,P\bar v-\bar d')=\text{a fixed scalar}
\]
for each proposed path of increments. The scalar depends only on the finite template, \(P,k\) and those increments. If \(P\bar v-\bar d'\ne0\), choose \(\rho\) avoiding the nonzero rational-direction functional \(B(\cdot,P\bar v-\bar d')\); then large \(T\) rules out equality. Thus throughout the finite template
\[
                                P\bar v=\bar d'.                  \tag{CC8}
\]
Although \(B\) may have a larger real radical after extending scalars, its pairing with each nonzero **rational** class is a nonzero functional on \(V\).

In a repeated run for \(d'\), two actual increments coincide as full labels by the chosen length. Subtract the step energy differences there. If the positions are separated by \(j>0\), the cumulative intervening difference on the actual side has class \(j P^{-1}\bar d'\) by (CC8); the linear and single-increment terms cancel. We obtain
\[
             B(P^{-1}\bar d',P^{-1}\bar d')=B(\bar d',\bar d').
\]
By the basis and pair sums this proves \(P\) preserves \(B\) on \(\bar V\). Consequently, at the current actual and prescribed labels \(x',p'\), relation (CC7) now reads
\[
      B(x',v)=B(p',P\bar v)+k(\bar v),\qquad E(x')=E(p').          \tag{CC9}
\]
It remains valid after any further matched step satisfying (CC8), by the isometry just proved. Prescribing the numerical energies never loses the actual leading component by (CC4).

### 8.3. Maintaining bounded numerical branching indefinitely

Take the finite list of increments possible in any of the individual \(f_i,h_i\), together with the finite template above. Before fixing \(\rho\), include in the avoidance conditions all nonzero functionals
\[
                     B(\cdot,P\bar v-\bar d')
\]
for \(v,d'\) drawn from this list and all finitely many candidate \(P\). Neither the list nor the candidates depend on \(\rho\). The positive integer combinations of the basis \(\tau_j\) avoid this finite union of proper hyperplanes for some choice of \(\rho\). This choice also includes the avoidance for all deficient tuples in §8.2. Let \(g\) be the corresponding ordered product of the individual \(f_j\), with leading label \(\rho\).

After the finite preparation perform an arbitrary number of blocks. Each block uses \(L_0\) copies of the fixed word for \(g\), followed by one freely chosen \(h_i\). In each copy of \(g\) retain the prescribed numerical energy **after every individual** \(f_j\), and likewise after \(h_i\). Thus the allowable single-step increments are the previously fixed ones, independent of \(L_0\). After \(a\) completed blocks and \(b'\) complete copies of \(g\) in the current block the target label is
\[
                  p'=(T+aL_0+b')\rho+O(1+a).
\]
The bound includes an incomplete copy of \(g\) and all preceding \(h_i\), and its constant is independent of \(L_0,T\) once \(\rho\) is chosen.

Assume (CC9) up to this step. Equality of actual and prescribed next energies implies
\[
        2B(p',P\bar v-\bar d')
           = B(d',d')+\ell(d')-B(v,v)-\ell(v)-2k(\bar v).
\]
The right side ranges over a fixed finite set. For nonzero \(P\bar v-\bar d'\) the absolute value on the left grows at least as a fixed positive multiple of \(T+aL_0+b'\) minus \(C(1+a)\), by the avoidance property. Fix \(L_0\) and then \(T\) sufficiently large. Thus (CC8) holds forever and (CC9) propagates.

The significant point is the bound on the number of energies for **all intermediate operations**, not just on the successful numerical projections. For each current path and each shift \(w\) in the fixed finite lists of possible partial displacements in a single \(f_j\) or \(h_i\) differential expression,
\[
         E(x'+w)=E(p')+2B(p',P\bar w)+2k(\bar w)
                              + B(w,w)+\ell(w).
\]
Hence the number of possible intermediate numerical energies is bounded by an absolute constant for these choices of generators. Each individual expression and final projection therefore use only a bounded number of original positive-time steps, by the interpolation at the start of §8. This is true even if the actual support contains unboundedly many labels at the same energy. The initial preparation has a fixed cost independent of all subsequent choices.

Finally denote the additive exponents from §8.1 by \(\nu\). We can require \(L_0\) large enough above and also require the \(d\) vectors
\[
                             L_0\nu(g)+\nu(h_i)
\]
to be independent. One of their maximal minors is a nonzero polynomial in \(L_0\) since its constant term is nonzero. Every projected multiplication retains the whole leading joint block and therefore adds its finer exponent exactly. Taking the blocks in a fixed order with choice counts summing to at most \(m\) gives \(\binom{m+d}{d}\) independent columns at cost \(O(1+m)\), by distinct leading exponents. This proves the needed \(w_m\gtrsim m^d\) and completes (CC6). The entire argument uses only the heat at the specified single time and positive integer compositions of that step.
