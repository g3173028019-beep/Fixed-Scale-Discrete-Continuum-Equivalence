# One heat step already forces the sharp lower bound on the torus quotients

## 1. Result

Use any successful metric of [TB](rf_toric.md) on \(M=(S^3)^k/H\), with \(d=k+m,\ m=2k-\dim H\), or any equivariant pullback in [BO](rf_orbit.md). The cometric correction \(A\) can be indefinite or singular. Its contribution to the energy can have either sign. Take a nonconstant complete finite band and assume its gradient algebra has rank \(d\) at some point. Assume the complete all-order protocol with common bounded representatives, reversible transitions and strictly positive masses.

**Theorem BS.** For every single positive time the least dimension of a separated placement with bounded jumps is exactly
\[
                                   n_{\min}=d+1.                    \tag{BS1}
\]
The same is true on any nonempty subset of any compact positive interval, with one model and one jump bound. If one also prescribes uniform support-ball volume \(O((1+R)^d L(1+R))\), for a nondecreasing finite \(L\ge1\), existence in this same minimum dimension is equivalent to
\[
                             \sum_{j\ge0} L(2^j)^{-1}<\infty .      \tag{BS2}
\]
The upper bound follows from [D](../dimensions_20261227/duality_max.md) and its envelope versions [E](../dimensions_20261227/duality_max_growth.md) and [F](../dimensions_20261227/duality_max_embedding.md) with the bounded-change labels of TB. We give the lower bound. It extends the [scheduling method MH](../dimensions_20261227/duality_max_homogeneous.md) to these generally nonhomogeneous manifolds. The key is to interpolate only the positive definite radial quadratic form. No isometric action on the full set of energy labels or definiteness in the full lattice of labels is needed.

## 2. Radial degree, extreme entries and advancing any occupied component

The joint complex basis of TB §4 can be indexed by \(l\in\mathbb N_0^k,\ w\in\mathbb Z^m\), subject to
\[
       l_i\ \ge\ m_i(w):=|a_i^\top w|+|b_i^\top w|,
          \qquad l_i-m_i(w)\text{ even}.
\]
Each such line occurs once. Write \(z=l+\mathbf1\), \(\mathcal Q(v)=t\sum_i c_i v_i^2\), with polarization \(\mathcal D\), and let \(K=e^{-tL}\). Its multiplier is
\[
                  \exp\big(-\mathcal Q(z)+\mathcal Q(\mathbf1)
                                       -t w^\top A w\big).          \tag{BS3}
\]
Select the whole finite list of observed joint basis functions, including their complex conjugates. The all-order reached evaluation rows lie in the ambient smooth \(L^2\)-space and satisfy the forward relation \(M_f K h_x\in\operatorname{span}\{h_y:y\in B_1(x)\}\) by [F](../dcet2/lead_frame.md), since the reached space reduces multiplication and heat. We can therefore count independent outputs of linear combinations of words directly in the full smooth joint basis. The complete cutoff allows these complex linear combinations of the actual observed real letters. Multiplication by a basis function of index \((h,\eta)\) takes \(w\) to \(w+\eta\) and changes each degree \(l_i\) by at most \(h_i\). A nonzero entry changes it by \(h_i\) modulo two. For each coordinate \(i\) there is an observed function with \(h_i>0\). In fact otherwise all observed functions lift to functions independent of that sphere, and the round Laplacians and constant angular correction preserve independence of it under products and gradient operations. The \(i\)-th radial derivative would annihilate every expression on the principal part, precluding full rank.

We record two facts about these extreme shifts. In one sphere, the entry taking \(l_i\) to \(l_i+h_i\) under multiplication by any fixed nonzero basis function of degree \(h_i\) is nonzero. Indeed the highest harmonic component of the product vanishes only if the product of the two homogeneous harmonic polynomials is divisible by the squared Euclidean radius polynomial in four variables. The latter polynomial is irreducible over \(\mathbb C\) by rank, and neither nonzero harmonic is divisible by it by harmonic decomposition. The lowest extreme \(l_i-h_i\), when admissible at the output weight, is nonzero by adjointing the same assertion for the conjugate. Product basis coefficients factor by the product-volume formula of TB. Hence every coordinatewise extreme signed increment produces a nonzero entry whenever it is admissible.

For any vector \(v\in L^2(M)\) with a nonzero component at \((l,w)\), one can obtain a vector with a nonzero component at \((l+h,w+\eta)\) by a linear combination of words of bounded length in \(M_f K\), including \(f=1\). Indeed all candidate inputs of this output under the chosen multiplication have angular weight \(w\) and degrees between \(l\) and \(l+2h\) componentwise. The selected input has the unique smallest energy of these candidates by (BS3). Interpolate on the finitely many candidate multipliers by a polynomial in \(K\) using positive powers only. Its degree is bounded by \(\prod_i(1+2h_i)\). Multiplying after this interpolation gives the asserted output without interference from other inputs. No isolation of the entire input vector is claimed. Repeating with the conjugate gives a move by \(2h\) in the radial degrees with angular weight unchanged. In particular by repeating a fixed list of such moves one can add a positive integer vector of arbitrarily large size in every radial coordinate at cost linear in its size.


## 3. Escaping ties and placing radial centers

**Equal-energy component lemma.** Fix a positive definite quadratic form on \(\mathbb R^k\) and a finite displacement list in the integer lattice. On any one level of the quadratic form, connect lattice points differing by a listed displacement or its negative. Every connected component has bounded diameter uniformly in the level.

To prove this, use induction on the dimension \(s\) of the affine span of any connected subset. The case of one point starts the induction. Choose one point \(z\) and a breadth-first traversal. Until the points found have affine dimension \(s\) they are a connected set of dimension at most \(s-1\), hence of uniformly bounded diameter. Therefore \(s\) independent offsets from \(z\), all from a fixed finite list, occur once dimension \(s\) is first reached. For each such offset \(a\), \(\mathcal D(z,a)=-\mathcal Q(a)/2\). Thus the orthogonal projection of \(z\) onto the direction span of the set is uniformly bounded, since there are just finitely many systems of these equations. All other points have the same perpendicular component and the same norm as \(z\), giving the required bound. This also applies after discarding arbitrary invalid labels.

For each observed \((h,\eta)\) choose the operator
\[
                          B_h=M_{\overline f} K M_f K .
\]
It leaves \(w\) fixed and has possible radial shifts \(u_i\in[-2h_i,2h_i]\) coordinatewise from a fixed finite list. Each signed extreme \(v=(2\sigma_i h_i)_i\), \(\sigma_i\in\{1,-1\}\), has exactly one intermediate degree \((l_i+\sigma_i h_i)_i\) and a nonzero entry whenever \(l_i-m_i(w)\) are sufficiently large compared to \(h_i\). This follows from Section 2 and the bound \(m_i(\eta)\le h_i\). We will only use these moves far from the lower degree walls. Denote by \(S\) the symmetric finite set of all these extreme shifts, discarding zero. It spans \(\mathbb R^k\) by the separate choices of signs and the presence of every coordinate. Assign to every \(v\in S\) one fixed witnessing \(B_h\).

Fix any nonzero real normal \(a\). Starting with a nonzero component at \((l,w)\) with sufficiently large slack \(l_i-m_i(w)\), we can obtain a nonzero component with the same \(w\), at bounded radial displacement, and with \(\mathcal D(z,a)\) increased by a fixed positive amount, using a linear combination of bounded-length words. Choose \(v\in S\) with every nonzero sign agreeing with \(a_i\) where \(a_i\ne0\), and \(\mathcal D(v,a)>0\). On the fixed \(w\) and \(\mathcal Q(z)\) join labels by displacements up to \(4\max_{h,i} h_i\) in sup norm. Within the component containing \(z\), choose an occupied \(z'\) maximizing \(\mathcal D(z',a)\), breaking ties by the linear functional with coefficient signs \(\sigma_i\) in all the coordinates of the chosen extreme (including the zero entries of \(a\)). The component lemma bounds the displacement and hence the additional slack needed.

Target \(z'+v\) under \(B_h\). An input at \(z''\) with a possible contribution to this target has the same \(w\) and satisfies \(\sigma_i(z_i''-z_i')\ge0\) coordinatewise. If it has the same energy as \(z'\), it lies in the same component and cannot be another occupied label by the maximal choice. Inputs with other energies are eliminated by a polynomial in \(K\) of uniformly bounded degree before the operator, interpolating at the bounded number of possible inputs of this target. The target therefore has nonzero coefficient. The increase in \(\mathcal D(z,a)\) is at least \(\mathcal D(v,a)\). The same construction works in the decreasing direction by changing \(a\).

Consequently for any fixed list \(\mathcal N\) of nonzero normals and fixed \(C>0\), at any positive integer scale \(R\), one can move a nonzero component to a nonzero component at \(z_*\) with the same angular weight satisfying
\[
       |\mathcal D(z_*,a)|>CR\quad(a\in\mathcal N),\qquad
             l_{*,i}-m_i(w)>CR\quad(1\le i\le k).                \tag{BS4}
\]
The cost and radial displacement are \(O(R)\). First use the pure positive shifts of Section 2 to supply all the requisite slack. Then take the normals one at a time, moving away from zero in whichever sign is currently appropriate. Choose the numbers of steps backwards from the last normal, each a fixed multiple of \(R\) large enough to cover the desired final margin and all possible losses from later moves. The number of normals is fixed. Choose the initial slack after those step bounds are known. This verifies (BS4) without any lower bound on differences of distinct energies.


## 4. Diagonal schedules for the radial labels

Let \(\mathcal J\) be the finite family of \(\mathcal Q\)-orthogonal maps that send all the chosen extreme template vectors \(v\in S\) to possible shifts of their assigned operators. This family contains the identity. It is finite since the images of a spanning set are chosen in finite lists. It need not preserve the integer lattice. Instead all its matrices have rational entries with one fixed common denominator, by solving on any independent subset of \(S\). Write \(\Lambda\) for the integer span of \(S\). It is a finite-index sublattice of \(\mathbb Z^k\).

Fix the integer \(R\ge1\) and form the repeated template of [MH §4](../dimensions_20261227/duality_max_homogeneous.md) from \(S\). In detail a standard sublist has all \(v\in S\), then all pairs \((v,v)\), then all triples \((v,v',v)\) with \(v,v'\in S\). Its sum is zero by symmetry. Append one \(v\) to this sublist for a block of type \(v\), and concatenate \(R\) blocks of each type in consecutive groups. Write \(V=(v_1,\ldots,v_h)\) for this full list in left-to-right operator order and \(B_i\) for their assigned operators. Insert the additional heat steps in
\[
        K^{t_1}B_1 K^{t_2-t_1}B_2\cdots B_h K^{N-t_h},
                \qquad 0\le t_1<\cdots<t_h<N.                    \tag{BS5}
\]
For a possible shifted path \(W=(w_1,\ldots,w_h)\), with the \(w_i\) now denoting **radial shifts only**, its contribution on an input \((z,w)\) is its fixed product of scalar \(B_i\)-entries times
\[
  b_{z,w}^N\exp\left(-\sum_i t_i\left[
     \mathcal Q(w_i)+2\mathcal D(w_i,\sum_{l>i}w_l)
                         +2\mathcal D(z,w_i)\right]\right),       \tag{BS6}
\]
where \(b_{z,w}\) is (BS3). This telescoping computation is valid because each \(B_i\) returns exactly to \(w\). In particular the possibly degenerate angular term cancels from all the heat differences. Invalid paths contribute zero.

For every two consecutive blocks apply the finite-difference eliminations of MH §4. We spell out the argument since scalar entries here need not be nonnegative. Let \(W_I,V_I\) be candidate and template shift lists on the window. Unless \(W_I=gV_I\) for one \(\mathcal Q\)-isometry, choose an integer vector \(u\) on that window with \(W_Iu=0\), for which either \(V_Iu\ne0\) or the dot product with \(u\) of the constant parts of the bracket in (BS6) differs for the two window lists. If the first alternative is unavailable the rational kernels agree, since the template spans the full space. A common linear invertible map then takes \(V_I\) to \(W_I\). A failure of norm preservation is detected by the difference vector on a pair \((v,v)\), and a failure of pairing preservation by the outside entries of a triple \((v,v',v)\). This gives the second alternative. Apply the difference between translation of the schedule by \(u\) and multiplication by the scalar exponential of the negative candidate constant dot product. This annihilates the candidate regardless of its initial point and long suffix, since \(W_Iu=0\). It never kills the template in the second alternative, and in the first alternative the template survives whenever \(|\mathcal D(z,V_Iu)|>CR\) for a sufficiently large fixed \(C\), by the \(O(R)\) bound on all suffixes.

All comparisons use bounded witnesses from a fixed finite list, and each schedule position meets only two windows. One fixed slack in (BS5) implements the resulting linear combination. The surviving paths are precisely a subset of \(gV\), \(g\in\mathcal J\), since neighbors agree on a spanning overlap. All return to the original radial label. Distinct such paths have distinct shift lists. The identity path's coefficient before interpolation is nonzero for **every** angular weight at its radial label with the margin in (BS4). This follows from the nonzero extreme entries in Section 3 and the bounded suffix displacements.

The extra interpolation argument in MH applies with exponents in \(\Lambda\). Normalize the time-dependent expression by the nonzero factor for the template's constant parts in (BS6). Move every whole block within its group by integers in \([0,JR]\) nondecreasing along the group, with the additional reserve \(JR\) between groups and beyond the last. The resulting total shift in the schedule exponents in each direction \(v\) assumes all integers from zero to \(JR^2\), by the quotient-remainder rule. Since \(S=-S\), the exponent increments thus contain all \(\Lambda\)-points of a cube of radius \(C_0R^2\) for any fixed \(C_0\) after fixing \(J\). The schedule length is \(N=O(R)\). It follows that for every Laurent polynomial with these exponents one gets a linear combination of words of length \(O(R)\), diagonal in \((z,w)\), with value
\[
         b_{z,w}^N\sum_{g\in\mathcal J} d_{g,R}(z,w)
                               P(Z(g^{-1}z)),\qquad
                 Z(a)^u=\exp(-2\mathcal D(a,u)).                 \tag{BS7}
\]
The coefficients \(d_{g,R}\) are independent of \(P\). Their signs are irrelevant. Only \(d_{I,R}(z,w)\ne0\) at regular labels with slack will be used.

## 5. Simultaneous interpolation and growth

For clarity we verify the interpolation cost on rational offsets. On a cube \(a+[-R'R,R'R]^k\cap (a+D^{-1}\mathbb Z^k)\), for fixed \(R',D\), the values of a Laurent polynomial of exponents \(\Lambda\) of radius \(O(R)\) can be prescribed arbitrarily. Indeed choose an integer \(m_0>0\) with \(m_0\mathbb Z^k\subseteq\Lambda\), and index the offsets by \(u/D\) for integer \(u\). The monomials of exponents \(-m_0 u\) give, up to nonzero column factors, the matrix
\[
                        \exp(2m_0\mathcal D(u,v)/D).
\]
It is positive definite, by expanding the exponential and using polynomial separation of distinct points for the tensor-power Gram form. For an extra point outside the cube, obtain a polynomial equal to one there and zero on the cube at cost of one further fixed shift. In fact some cardinal polynomial is nonzero at the extra point since their sum is the constant one. Multiply that polynomial by a difference of a character separating its node from the extra point, then normalize. The character can be taken among \(m_0 e_j\) by nondegeneracy of the positive definite pairing.

Let \(h_x\) be any evaluation row of a putative all-order comparison, and suppose there are \(R\) occupied radial labels \(z_i^0\) whose finite transformed sets \(\{g^{-1}z_i^0:g\in\mathcal J\}\) are mutually farther apart than a fixed large multiple of \(R\). Choose one nonzero angular component per label. By Section 3 move each separately to a new regular label \(z_i\) within distance \(O(R)\), on a vector obtained by words of length \(O(R)\). In (BS4) also exclude the normals \(v-gv\ne0\) for \(v\in S,\ g\in\mathcal J\). Thus \(z_i\) has distance more than \(4R_0R\) from every nonidentity image of itself, where \(R_0\) bounds a single letter's radial displacement in the \(\mathcal Q\)-norm. The original separation is chosen large enough that different transformed sets still have that margin. The interpolation cost depends only on \(R_0,\mathcal J\) and the fixed lattice, so it can be chosen before the constants for regular movement.

For each center use (BS7) with an interpolant equal to one at \(z_i\) and zero at every other point in the transformed radius-\(2R_0R\) neighborhoods of all the \(R\) centers. All transformed offsets belong to one fixed \(D^{-1}\mathbb Z^k\), without any requirement that \(g\) preserve the lattice. Multiplication of the cardinal polynomials for the at most \(|\mathcal J|R\) cubes gives the stated \(O(R^2)\) bound on exponents. At the selected radial label the chosen angular component is nonzero. All other radial labels in the tested neighborhoods vanish. There may be several surviving angular components at the chosen radial label. Their sum is nonzero and has finite spectral support since \(w\) is bounded at every fixed \(l\) by the injectivity of the angular weight map.

The regular-center argument of Section 6 applied to the surviving vector produces at least \(cR^d\) independent outputs from words of length at most \(R\). These are the actual projected outputs on the radius-\(R_0R\) neighborhood of that center, since no uncontrolled input can reach it. All other tested neighborhoods see zero, so the counts add over the \(R\) centers. By the all-order forward row relations of [F](../dcet2/lead_frame.md), all these outputs before final testing lie in the span of the rows of a common ball. The row space itself is contained in the possibly proper reached subspace in ambient smooth \(L^2\), and the intermediate coordinate projections used for independence need not preserve it. We obtain
\[
                              |B_{C_1 R}(x)|\ge cR^{d+1}.         \tag{BS8}
\]
If (BS2) fails, then \(L(2^j)/2^j\to0\) along a subsequence. Choose a sufficiently large fixed \(R\) along that subsequence after dividing the radius by \(C_1\), to contradict (BS8) at every center. Every row's radial support is now uniformly finite: a maximal separated family has fewer than \(R\) elements, and ordinary lattice points whose transformed sets approach this family lie in a fixed number of fixed-radius balls after applying the finitely many transformations back. A bound on the number of **radial** labels by itself does not bound the number of angular labels. The remaining argument in Section 7 handles this distinction.


## 6. Uniform growth from one radial label with arbitrary angular multiplicity

**Lemma BS9.** For any nonzero vector \(v\) supported on a single radial label \(z\), the span of words in \(M_f K\), \(f\) in the observed band including the unit, through length \(R\) applied to \(v\) has dimension at least \(c(1+R)^d\) with a constant independent of \(v,z\). The original letters need not themselves have differential rank \(d\).

For (BS8) we will need the assertion only at the regular centers used in Section 5. For an arbitrary single starting label, a preliminary movement of cost \(O(R)\), followed by one filter of length \(O(R)\), produces the same regular starting condition. When starting with one radial label, the required interpolation only concerns the same radius-\(2R_0 R\) test neighborhood of the new center as in Section 5, irrespective of how far that center moved. If some transformed copies of other points coincide with the selected center, the resulting vector could retain an unwanted label, but every such label lies beyond the tested neighborhood by the regular-center separation. The independence test below on the final outputs then uses only the retained central vector. This is sufficient for a dimension lower bound.

At a regular center \(z\), keep the angular weight \(w_*\) chosen to meet the slack inequalities of (BS4). Increase the normal list in (BS4) by every nonzero difference of two possible radial outputs under any single observed joint basis multiplier or any paired operator \(B_h\). Increase the regularity constant in (BS4) so every label within \(O(R)\) steps of the selected \((z,w_*)\) is still far from all the radial walls and avoids every such equality of output energies. The required paths have bounded displacement per step, independent of the constants in (BS4). Thus the larger constants can be chosen before moving the center.

For an input of fixed radial degree but arbitrary angular support, isolate a desired **paired radial increment** after \(B_h\) by linear combinations of
\[
                          K^j B_h K^{N-j},\qquad 0\le j\le N.
\]
The exponent ratio between output and input cancels the angular term by (BS3). The remaining radial ratios are distinct for different increments at the given regular label. Choose \(N\) at least the uniformly bounded number of these increments and interpolate. Thus the projected vector after any chosen paired radial path is supported on its single target radial degree across **all** angular weights. The coefficients on weights where every path step attains its extreme are nonzero. This works even when some entries for other angular components vanish.

There is a small distinction about the margin required here. A selected angular weight at the center may satisfy (BS4) while another occupies the same radial degree at a lower-wall boundary. Before choosing radial targets, use the paired radial projections just described with **positive** maximal increments \(2h\). At each step these are always nonzero on all angular components by the highest-degree argument of Section 2. Repeat the fixed list of positive increments \(O(R)\) times so that every angular component has lower-wall slack exceeding the total possible losses from all subsequent chosen paths, which also have length \(O(R)\). In doing so stay within the neighborhood of radial regularity by choosing its constant initially sufficiently large. This does not presuppose slack from any particular starting angular weight. The available positive increments have positive sum in every radial coordinate, and all constants here depend only on the fixed multiplier list.

Now take nonnegative combinations of \(k\) linearly independent members of \(S\) with coefficients between \(0\) and \(R\). Using the same paired projections, obtain at least \(cR^k\) distinct pure radial targets, retaining **exactly the same nonempty angular support** on all of them, by the uniform slack just supplied. The total word length is at most \(C_2R\). Also choose \(m\) observed functions with linearly independent angular weights. They exist since otherwise a nonzero angular direction annihilates the whole observed band and, by invariance under the corresponding torus flow, the entire gradient algebra, contrary to full rank. Their nonnegative combinations with coefficients between \(0\) and \(R\) supply at least \(c'R^m\) distinct angular shifts \(\delta\). For each \(\delta\) append the corresponding word to every radial target. Use the lexicographic ordering of the angular labels first, then that of the radial degrees. Every resulting vector has leading label
\[
              (w_{\max}+\delta,\ l_{\rm target}+h(\delta)),
\]
where \(w_{\max}\) is common to all the radial targets and \(h(\delta)\) is the sum of the degree vectors in the appended word. The leading entry is nonzero by the maximal degree property of Section 2. All these labels are distinct, giving at least \(c'' R^{m+k}=c''R^d\) independent outputs. Rescaling \(R\) by a fixed factor accounts for the total length of every word, and the finitely many smaller values are harmless. This proves BS9, with the preliminary filter for general starting labels as in the first paragraph.

The same proof from a single pure radial starting vector works in Section 5 with \(O(R)\) extra operations. In choosing the interpolation neighborhoods there one may either enlarge \(R_0\) by the fixed multiplier of the step count just obtained, or use a smaller fixed fraction of \(R\) in this proof. No operator corresponding to a zero gap has been used.


## 7. Recovering the constant without controlling all angular labels

By Section 5, failure of (BS2) forces a uniform finite number \(J_0\) of occupied radial labels in each row. For each row one of them is \(l=0\), which carries only \(w=0\), since \(m_i(w)=0\) for every \(i\) implies \(w=0\). The unit coefficient of a normalized evaluation row is one. We now show that the unit itself lies in a uniformly bounded-radius row span.

Choose once and for all a word combination \(W\) using paired radial moves with zero angular shift which sends the unit to a vector having a nonzero component at a regular label \(z_*\) for the template at the fixed scale \(R=1\). Existence follows from Section 3. Its radial displacement is at most a fixed \(D_*\). This choice is independent of the Laurent degree needed for interpolation, since the schedule comparison witnesses use just the template positions. Use the heat interpolation on the original row to annihilate every nonzero component with \(\mathcal Q(z)^{1/2}\le \mathcal Q(z_*)^{1/2}+D_*+1\) except the unit. Only finitely many joint labels are possible in this bounded region, uniformly, by the degree constraints on \(w\). Every nonconstant energy differs from the unit's energy.

On the resulting vector apply \(W\). All nonseed terms now have radial norm larger than \(\mathcal Q(z_*)^{1/2}\) regardless of the angular weights. The entire vector still has uniformly bounded radial support **cardinality** since \(W\) has bounded displacement. Use (BS7) with \(R=1\), interpolating a polynomial equal to one at \(Z(z_*)\) and zero at every distinct \(Z(g^{-1}z)\) from all occupied radial labels after \(W\), except the target value. This requires only a uniformly bounded degree, by the cardinality bound and ordinary product interpolation using nonzero multiples of the coordinate vectors in \(\Lambda\) as exponents. It kills every contribution coming from the outside part, since the transformations preserve radial norm. The output on the unit part is nonzero at \(z_*\) by regularity. Other surviving labels present no problem. The resulting vector has only zero angular weight and bounded radial support.

For clarity, a second step returns it to the unit exactly. Write \(B\) for this last filter composed with \(W\), without the preliminary row-dependent heat interpolation. Its word length is uniformly bounded. Since \(B\) kills the outside part and \(B1\ne0\), apply \(B^* K\) to the filtered vector \(B1\). This is a legitimate combination of words because the adjoint reverses the letters and the extra heat ensures a trailing heat on each reversed term. Its constant component is precisely \(\langle B1,K B1\rangle>0\) by strict positivity of the smooth heat quadratic form. Its support is still in a fixed bounded radial region by bounded displacement on the unit input and the final adjoint. Interpolate once more in \(K\) on those finitely many possible energies to select the constant. This provides the desired uniform accessibility. If an adjoint term includes two successive multipliers, it would need another heat, but every original term is a word in \(M_f K\) with the unit letter allowed. Reversal preserves separation of successive letters, so no such additional requirement occurs.

Finally the common span obtained by applying words through length \(R\) to the unit belongs to every radius-\((R+C)\) row span. It has dimension at least \(cR^d\) by BS9. The common-subspace bound [O9](../dcet2/orders_return.md) forces (BS2), a contradiction. Hence \(n\le d\) is excluded by Euclidean packing and the theorem follows. \(\square\)
