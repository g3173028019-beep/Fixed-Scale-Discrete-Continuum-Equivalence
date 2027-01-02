# The endpoint problem for directed Gaussian controls

This note checks [HG](higher-stars.md) and studies the remaining single-history lower endpoint of [TG](review-tails.md). The convention matters. For a finite linear group the general directed lower bound $n>p$ is **false**, even with a common stationary probability having exponential tails, by [T15](tails.md). For nonabelian virtually nilpotent affine groups there is a stronger obstruction without literal hidden adjoints. **A finite-rank failure of the microscopic adjoint identities cannot attain the critical dimension**, with no assumption on stationary tails. The rank condition is on the original transition errors, not on the infinite spaces of forward and backward prediction errors.

Section 4 gives the HG audit. Section 6 obtains finite discrepancy witnesses even if all stationary atoms escape. Sections 7 and 9 give a uniform hidden reversal exponent and a quantitative spatial lower bound on the remaining discrepancies. Section 10 makes the finite-rank exclusion stable under errors in both the stationary operator norm and finitely many ordinary words. The unrestricted directed endpoint for nonabelian polynomial growth is not settled by these statements.

## 1. The class and the result

Use the controlled torus experiments of TG, with a common positive trigonometric alphabet containing the coordinate quadratures in its linear span. Each named Gaussian control is
$$
                   K_i e_v=e^{-Q_i(v)} e_{B_i v},
                \qquad B_i\in GL_d(\mathbb Z),
$$
and the named index $\iota(i)$ is its stationary adjoint. More generally one may use any finite list permitting positive inverse linear actions and any involution $\iota$ on the available list for the hidden error test below. The reference need not identify the two controls as adjoints in that variant. We compare **ordinary stationary word probabilities** with a countable directed hidden model of common stationary probability $\pi$, common site likelihoods and hidden steps $P_i$. Assume a fixed positive separation and finite jump bound in $n$ Euclidean coordinates. Remove zero-mass sites. The star compares two independent histories conditionally on one present state only when explicitly stated.

Let $H=\langle B_i\rangle$ and $\Gamma=\mathbb Z^d\rtimes H$. Write $p$ for the degree of polynomial growth of $\Gamma$ when finite. The following assertion is independent of concentration.

**Theorem ER.** Assume each $P_i-P_{\iota(i)}^*$ has finite rank on $\ell^2(\pi)$. If $\Gamma$ has polynomial growth with $H$ infinite, then $n\ge p+1$. The bound is attained for the original paired experiments by the adjoint construction of TG. If $\Gamma$ has exponential growth there is no such finite-dimensional placement.

A condition on a one-step error does not require the whole invisible subspace of [A1](autonomous.md) to be finite-dimensional. Repeated multiplication of a fixed nonzero finite-rank error by long local words can produce infinitely many independent directions. The proof treats all those errors using only the **input support** of the fixed one-step failures.

## 2. The observable quotient and a row formula

Let $\mathscr A$ be the complex unital algebra of padded lists in the hidden model. A nonempty padded list starts and ends with a step and has at least one step between consecutive likelihood multipliers. The reference list is given by the same scalar coefficients and control and letter names. Products of padded lists remain admissible. Set
$$
    Y=\overline{\mathscr A1},\quad
    V=\overline{\mathscr A^*1},\quad
    Z=Y\cap V^\perp,\qquad W=Y\ominus Z .
$$
Both $Y$ and $Z$ are invariant under $\mathscr A$, by their definitions. The unit belongs to $W$. For each Fourier character $e_v$ choose a finite padded preparation $U_v1=e_v$ on the reference. These exist by padding coordinate multiplications with a positive identity-linear loop. Define
$$
                   h_v=(I-\Pi_Z)U_v^{\rm hid}1\in W .
$$
A different preparation changes the hidden vector by an element of $Z$: testing against all hidden adjoint prefixes gives the same scalar word values. Every $h_v$ is nonzero, by pairing with a prefix sending $e_v$ to a nonzero multiple of $1$. The same reasoning gives, for any padded list $D$ with $D_{\rm ref}e_v=c e_w$,
$$
             (I-\Pi_Z)D h_v=c h_w .                              \tag{ER1}
$$
This remains valid for signed lists including diagonal interpolants, with $c$ possibly zero. There is no assertion that the linear map $e_v\mapsto h_v$ is isometric or bounded on the completed space.

Define $D^\#$ by reversing the hidden list, conjugating scalar coefficients, and using the control $\iota(i)$ in place of $i$. It is an actual element of $\mathscr A$. In particular $D^\# Z\subset Z$. Consequently on every $u\in W$
$$
      (I-\Pi_Z)Du=Du-\Pi_Z(D-(D^\#)^*)u.                         \tag{ER2}
$$
This follows because $(D^\#)^*u$ is orthogonal to $Z$. It does not require the formal reversal to match the reference operator on any unobserved part.

On a separated bounded-jump space every row and column of an individual step and its stationary adjoint has finite support in a uniform neighborhood. A finite-rank difference of two such steps is supported on a finite submatrix. Indeed choose finitely many columns spanning its range among the columns on individual sites, which is possible by density and finite rank. Their union of supports is finite, and the row support condition finishes the claim. Thus there is one fixed finite set $B$ covering all the one-step error supports. For any list of cost at most $l$ the telescoping difference $D-(D^\#)^*$ has **all its input columns zero outside** the $O(l)$ neighborhood of $B$, by propagation on either side of the single error in each term. The multipliers are actual diagonal operators, and the involution on controls ensures precisely those step differences. This holds for a sum of lists with the same length bound.

It follows from (ER2) that for every site $x$ the value of $(I-\Pi_Z)Du$ at $x$ depends only on the input entries of $u$ in
$$
                   B_{Cl}(x)\ \cup\ B_{Cl}(B).                  \tag{ER3}
$$
Here and below the balls are physical balls in separation units and $C$ is independent of all coefficients of the list. One may also use undirected graph balls. The orthogonal projection can spread the **output** of an error to arbitrary distance, but it cannot read an input outside the second set in (ER3). This is the additional locality missing from a bare quotient action.

The same argument covers the following extension. If the genuine adjoints are available up to finitely supported errors as *bounded-length unital-algebra words* rather than the named single steps, use those words in $D^\#$. To make this precise it suffices that the substituted reversed list be padded and have length $O(l)$, with each individual substituted step differing from the desired adjoint by a finite-rank operator. A finite list of such substitutions gives (ER3) with enlarged constants.

## 3. Using the row formula at critical growth

Suppose $H$ is infinite and virtually unipotent. The finite-index unipotent subgroup of TG gives a torsion-free nonabelian nilpotent group $\Lambda\subset\Gamma$ of growth degree $p$. Pass to its finite generating set, keeping the fixed cost of implementing each generator. Use [TG-A, TG-B](review-tails.md) and its §7 extension. On any prescribed large finite ball one may choose a remote starting frequency $v_0$ so the labels $g v_0$ are distinct throughout the enlarged region. Unit group moves and their inverses have uniformly bounded-cost nonzero scalar actions on these labels. On a union of $k$ group balls of radius $s\ge2k$ in the region all diagonal coordinate functions are available at cost $O(s)$ with a constant independent of $k$. Choose the start for all the required integer scales at once. Write $E_g=\{x:h_{g v_0}(x)\ne0\}$.

Assume $n\le p$ and add zero coordinates if necessary. Given $k$ group centers meeting a physical ball of radius $s$ through their support sets and with mutual group distances greater than $3s$, every label in their disjoint group balls of radius $s$ has nonzero support somewhere in a union of at most $1+|B|$ physical balls of radius $C_1s$. Indeed apply the list sending the new label to its center and use (ER1)–(ER3). For each of these at least $c k s^p$ labels, evaluate its diagonal interpolant at one such site. This gives a diagonal array with nonzero diagonal on the quotient representatives. All rows factor through restriction of those representatives to the same union of balls enlarged by another $O(s)$, by (ER3). The rank is at most $C_2(1+|B|)s^p$ by packing. A sufficiently large fixed $k$ gives a contradiction. Thus the inverse-packing condition of [TG §4.2](review-tails.md) holds.

At a fixed integer radius $s_0\ge2k$ large enough for all one-generator costs, the preceding bound implies that at most a **constant number** of the tested group labels can have support meeting $B_{s_0}(B)$. Use one ball at each point of $B$ and a maximal $3s_0$-separated subset of the labels there, then bound the size of each resulting group ball of radius $3s_0$. The constant is independent of the overall tested region. In a region of radius $C_3 L$ for large fixed $C_3$, some group ball of radius $10L$ therefore avoids all these exceptional labels. This follows by comparing the lower volume of the full region with the union of the fixed number of radius-$10L$ balls about exceptions, enlarging the original test patch to cover the needed margins. On the resulting clean ball (ER3) gives genuine two-sided bounded propagation between support sets of adjacent group labels. For any two labels in the inner radius-$3L$ ball concatenate along a shortest path, which remains in the clean region.

These are precisely the inverse packing and support propagation assumptions of TG §§4.3–4.4 or [A1 §3.3](autonomous.md). In brief, after rescaling by $L$, passage to the graded nilpotent ball and a compact Euclidean observation window gives a closed relation with Hausdorff propagation and bounded inverse packing. Each spatial $r$-cube meets group fibers over measure $O(r^p)$, hence integration over the $O(r^{-p})$ cubes gives finite fibers almost everywhere. Selecting one isolated sheet over a positive-measure subset gives a Lipschitz map retaining the same inverse packing. A nontrivial last-layer central translation at horizontal scale $r$ has image displacement $o(r)$ in local mean, by telescoping its zero-sum word of horizontal displacements after Lipschitz extension and differentiation on lines. Finitely many powers of a sufficiently large central translation then contradict inverse packing on that positive-measure set. This proves the nonabelian claim of ER.

When $\Gamma$ grows exponentially, use the $2^l$ affine shifts of TG §5.1 or §7 and their diagonal test $T_a W_b1=\delta_{ab}1$ at cost $O(l)$. The projected products in (ER1) multiply exactly on $W$ because $Z$ is invariant. At any fixed positive-mass site the resulting identity matrix factors through the representatives on the union (ER3) of finitely many radius-$O(l)$ balls. This is impossible by polynomial packing. The proof of ER is complete.

The method at the nonabelian endpoint uses neither a concentration assumption nor a Hilbert norm estimate on the lifted labels. It uses a fixed finite exceptional set for the generator errors. The analogous argument with an arbitrary positive-density exceptional set does not give a bounded inverse-packing constant.

## 4. Audit of the two- and three-arm endpoint in HG

I checked the reduction, weighted profiles and corrected channels of [HG](higher-stars.md), using the earlier interpolation, packing and cell-placement inputs as stated.

* The two-arm Gram is an isometry on the whole Fourier span. Prefixing it by a padded operator gives the exact site action on this image even if the observed opposite word has a different action on its orthogonal complement. A positive blank loop with identity linear action is enough for the coordinate generator argument. In finite $H$ the strict future Gram on repeated loops gives the precise two-arm hypothesis in [TT](triple-jumps.md), whereas ordinary directed single words do not give that hypothesis. On four arms the positive norm of the difference between the product and the lifted product uses at most four conditional factors. Its vanishing implies multiplicative evaluations on the countable character basis, impossible for a countable mixture representing Haar probability.
* In (HG1) left multiplication by a linear generator transports all three labels simultaneously. For the last channel a change of its parity representative by a bounded shift is repaired by shifting $v$ by the corresponding half-difference. The signed real representative convention allows the negative label to be carried by separate slots. For fixed $h,\delta$, a specified signed label has exactly one location in each of the channels, including one parity choice in the third channel. The growth exponent used for placement is that of a single group copy; the countably many components are not joined in the input graph.
* In the squared mass estimate from (HG2)–(HG3), the large common factor $\rho_z$ cancels. At fixed signed label and $h$, each of the two other basic frequencies is injective in the allowed $\delta$, including the parity-restricted half-translates. Their Gaussian sums are bounded by the whole translation sum. The fixed-label term pays only polynomially many near choices of $\delta$, and the factor $e^{-2\eta M^2}$ on this term supplies Gaussian decay in the fixed label up to a bounded offset. On a primary route $r(\delta)$ does not change, and the change of $(r(\delta)^2-4r(n)^2)_+$ is bounded by the change of $4r(n)^2$. This is $O(1+r(n))$. For the lower triple product the two larger cut penalties vanish because $r(b-a)\le 2r(b)$. The remaining lower exponent is nonnegative for $\eta<\lambda/6$. Sorting by translation length is essential.
* The final taper convention in HG §3 puts the pure head through height $L+4$. Wherever a moving-type ball is used, removing an offset of sup norm at most $Lk$ costs at most $L$ low shifts, so that ball avoids the deleted core. The norm overlap for neighboring frequencies changes by $O_d(1/L)$ in squared distance, by the overlap of two shifted lattice boxes on the signed cover. This gives the required small covariance errors at small slots. At a fixed cluster the count of slots is polynomial in $k$ for fixed $L$. No polynomial bound on the total spatial occupancy as $k$ changes is used.
* For one low and two high entries the global product uses the auxiliary slots and their actual weighted overlap. Two low and one high require auxiliary height one and the constant profile. Thus at **each** cluster the product of a measured low and any mode has its prescribed conditional coefficient against each low slot, even in the presence of separate primary copies of a high mode. For repeated real labels in an all-high triple, the number of slot orderings producing the selected unordered triple really is the product of the label multiplicity factorials. All-high corrections are bounded before the finite cubature. In [TU §9.2](triple-jumps.md) the coarse cube correction can use an inverse-polynomial variance since the number of active slots is polynomial and here the target entries are bounded independently of high label size. It gives the polynomial large-slot bound required by HG, stronger here than the exponential-in-label bound used for the other profile construction in TU.
* In (HG6) the route through cells with probability $\mu(C\cap C')/\mu(C)$ cancels the uncontrolled part of the mass ratio via $\mu(C\cap C')\le\mu(C')$. Neighboring heights differ by bounded amounts, the dyadic sides are comparable when intersecting, and the remaining incidence is polynomial for fixed $L$. The many-to-one input to a local head is paid by the location-average part of the scalar kernel, without charging its total incoming degree in the final Metropolis factor. Conditioning the nearest-location walk on the destination cluster gives irreducibility on all positive-mass clusters.
* In (HG7) the correction removes exactly the $X_l$ coefficient of $Y_p U\phi_n$ for $n\ne0$. Its $R_{p',b}$ coefficient is $\eta_0\alpha_b$ precisely when $p'=p$ and the slot has label $n$. Consequently the second term reinstalls $T_{pnj}$ with the desired output amplitude. On $1$, on $Y_p$ alone and on $U\phi_n$ there is no such correction. The conditional mean of the product is $\delta_{pn}$ since the measured mode has just its one low slot. Thus the two identities following (HG8) hold. Integrating over the current cluster kills the centered correction terms, yielding stationarity. Dividing an entry by destination conditional mass leaves the polynomial conditional variables and the routed coefficients only, not a factor depending on the smallest cubature mass. The order of choices in HG leaves a strictly positive margin after the common Gaussian tail. The resulting construction indeed identifies all three-arm words. It need not implement two independently repeated instantaneous marks at a vertex with the measured site variables $Y_p$.

These checks establish no hidden-adjoint property on the whole space for HG. The theorem uses exactly the distinction between a common-root comparison and an ordinary stationary comparison.

## 5. Essential duality can be tested on longer control blocks

The one-step finite-rank hypothesis admits two useful weakenings. They concern single-history data without any measured microscopic adjoint assumption.

**Weighted version.** On $\ell^2(\pi)$ suppose there is a bounded positive invertible self-adjoint operator $G$ with finite propagation such that for each control and each true site multiplier $M_j$,
$$
      G P_i-P_{\iota(i)}^*G,\qquad [G,M_j]                       \tag{ER4}
$$
have finite rank. The index set need only permit the reverse substitutions in §2. The lower conclusion of ER is unchanged. Indeed use the equivalent Hilbert norm $\langle u,v\rangle_G=\langle u,Gv\rangle$ and define the invisible subspace directly by
$$
 Z=\{z\in Y:\langle1,D z\rangle_{\ell^2(\pi)}=0
                                      \quad\text{for all }D\in\mathscr A\}.
$$
It is closed and invariant. The reference pairings still use the original stationary state, even though the projection now uses the new norm. Representatives are projected off $Z$ as before and never vanish for a nonzero character. In (ER2) replace $(D^\#)^*$ by $G^{-1}(D^\#)^*G$. The difference acting on $u$ is
$$
                        G^{-1}(G D-(D^\#)^*G)u .
$$
The parenthesis has finite-anchored input support of radius $O(l+1)$ by telescoping (ER4). Neither $G^{-1}$ nor the orthogonal projection needs any locality on its output. This proves (ER3), and the rest of the proof is identical. For example this permits arbitrary uniformly comparable diagonal reweightings making the hidden reversal relations hold off a fixed finite set; the reweighted measure need not be stationary.

**Blocked version.** Fix $b\ge1$. Suppose every positive blank control word of length $b$ has a companion word of the same length satisfying (ER4) for their transition products and the common $G$. Assume the controls include both directions on the continuum side. Then ER applies to the subexperiment reading only at every $b$-th site. In fact the linear group $H_b$ generated by the length-$b$ words has finite index in $H$. Its generating set is symmetric because the original list is. Every word of the original group decomposes into length-$b$ blocks followed by one of finitely many remainders. Hence $\mathbb Z^d\rtimes H_b$ still has growth degree $p$ and an infinite linear part when $H$ is infinite, or still has exponential growth. The quadratic forms on the block words are sums of positive definite pullbacks, so TG applies. Hidden jumps cost at most $b$ times the original bound. Thus symmetry at one block size can rule out the critical dimension even if the one-step failures have infinite rank.

For a simple example showing that the block condition does not imply the one-step finite-rank condition, tensor any infinite-rank genuinely paired implementation with an independent deterministic three-cycle, using the same forward three-cycle with every control and ignoring its coordinate in the likelihoods. Stationarity uses uniform phase. Each named one-step reversal differs from the actual adjoint by the infinite-rank tensor of the old step with the difference of the two nonidentical cycle permutations. At block length three the discrepancy is zero. Placement dimension is unchanged by adding three copies at each site and rescaling. The old steps have infinite rank in the paired Gaussian experiment since their restriction to the full reached torus is injective on infinitely many independent modes.

**A local test on the coupling to invisible directions.** There is another sufficient condition which does not compare pairs of controls. Use the algebra generated by the elementary observed maps $A_{ij}=P_i M_j$, also allowing the blank mark, and use its forward space $Y$, invisible subspace $Z$ and projection as before. Suppose that for each generator the map
$$
                        \Pi_Z A_{ij}|_{Y\ominus Z}
$$
depends on input coordinates in a fixed finite set $B$, meaning it vanishes on vectors zero on $B$. Then the projected generator on $Y\ominus Z$ has rows depending only on $B$ and their ordinary bounded neighborhoods. Iterating the projected maps gives (ER3) with a linear radius because each dependence on the finite set restarts at that set. Composition on the projected space implements composition exactly modulo the invariant $Z$. The same rank and central argument proves ER. This condition permits an infinite-dimensional invisible space and arbitrary nonadjoint action wholly within that space.

## 6. A finite discrepancy certificate, even with complete escape of the stationary masses

The next result is different from the microscopic rank test (ER4). It involves only finite collections of ordinary word probabilities and the two-branch table of a proposed directed model. Exact pairwise agreement is unnecessary. One can allow an arbitrary **prescribed finite rank** in the matrix of failures of reference zero relations. The placement bound is uniform, and there is no atom-mass or tail hypothesis.

Fix the separation in spatial units, a common jump cap and the ambient dimension $n$. Let the reference be TG with infinite virtually unipotent $H$ and $n\le p$, or the exponential alternative in any fixed finite $n$. Use the original paired controls or the positive inverse-action version of TG §7. A *null list* means a finite complex linear combination $R$ of admissible padded words, including the unit, satisfying $R_{\rm ref}1=0$. For any proposed directed model set
$$
               G_{ab}=\langle R_a^{\rm hid}1,R_b^{\rm hid}1
                                       \rangle_{\ell^2(\pi)} .    \tag{ER5}
$$
This is a Gram matrix computed from common-root two-branch probabilities, each branch having its own prescribed controls. It vanishes in the reference experiment.

**Theorem EF.** Given any integer $D\ge0$, there exist a finite collection of reference null lists $R_1,\ldots,R_s$, a finite set of ordinary stationary words and a number $\epsilon>0$, depending on the reference and the fixed placement bounds, such that every stationary directed model in those bounds satisfies at least one of the following:

* An ordinary word among the selected ones has probability error at least $\epsilon$.
* The $(D+1)$-st largest eigenvalue of (ER5) is at least $\epsilon$.

In particular arbitrarily matching the single-history data while keeping the extra Gram discrepancy uniformly close to any rank-$D$ matrix is impossible. The theorem gives finite existence at a fixed jump-to-spacing ratio; it makes no assertion of an efficient bound on the needed lengths. The reverse orientation admits the same test by reversing the observed experiment. This does not eliminate critical models with large discrepancies in both directions.

### 6.1. A bounded local limit with a stationary moving root

Normalize the minimum separation to one and call the jump cap $J$. Work with rooted configurations, translating the chosen site to the origin. At every site retain its position, its likelihood tuple and the transition probabilities to its finitely many neighbors for each control. No positive lower bound on a nonzero entry is needed. The closure in the local marked-configuration topology is compact metrizable. Here are details of this compactness assertion. On every bounded ball the number of sites is bounded by Euclidean packing. From any sequence one may take successively convergent subconfigurations on larger balls, ignoring boundary ambiguities by using smaller open balls or radii avoiding the limit sites. Separation prevents collisions, and each row's entire support lies in the next enlarged ball. The limit therefore still has each row summing to one and supported within the closed jump radius. Likelihoods stay in the closed simplex. Equivalently give each site the compact mark consisting of its tuple and its finitely many transition **measures on relative displacements** in the closed radius-$J$ ball, with weak topology. Use local vague convergence of the marked point measures on Euclidean space. The separated support condition and the condition that every displacement atom lands on a site are closed under the same local convergence. This last description also gives metrizability and continuity of moving the root to corresponding sites.

Choose the root with the stationary probabilities of the proposed model. Let $\zeta$ denote a subsequential weak limit of such laws on configurations. For control $i$ there is a Markov operator $\mathcal P_i$ moving the root with the indicated probabilities, using the entire unchanged marked configuration. It preserves continuous functions, because sites of positive limiting transition mass have matching nearby sites and re-rooting there is continuous. In particular each ordinary finite word and each null list on $1$ is a bounded continuous function of the rooted configuration. The distribution $\zeta$ is stationary under every $\mathcal P_i$. This construction retains all stationary scalar and common-root tables that converge, even if the largest original stationary atom tends to zero.

### 6.2. Why a finite-dimensional null space localizes

Suppose in this limit that the ordinary word table is exact and the span
$$
        Z_0=\operatorname{span}\{R1:R\text{ a reference null list}\}
                          \quad\text{in }L^2(\zeta)
$$
has dimension at most $D$. It is invariant under the padded algebra, and all of its vectors have integral zero by ordinary agreement. Choose $z_1,\ldots,z_r$ a basis made of null-list outputs. On the space of **one** rooted configuration, evaluate these functions at all its forward reachable sites by moving the root. For almost every sampled configuration:

1. all null-list outputs there are in the span of these $r$ functions, and that span is invariant under the padded operators;
2. the constant function on that forward orbit is not in their span.

For the first statement, the formal padded vector space has a countable Hamel basis of words. Its null subspace also has a countable basis (intersect with increasing finite initial spans). Use countably many almost-sure linear relations and stationarity under each of the countably many control strings. A probability-one identity holds at every reachable site for almost every root, since each finite positive path to that site has positive probability.

For the second, draw controls independently with fixed strictly positive probabilities and run the stationary root chain using the corresponding transitions. Emit the site likelihoods, also retaining the controls. The resulting finite-alphabet process has the same law as the analogous reference process by ordinary agreement. This observed process is ergodic. The reference kernels have a common positive minorant, so the state chain with independent controls forgets its initial state exponentially, giving mixing of finite observed blocks. For each null-list basis vector $z_i$, there is a bounded finite-window statistic of the controls and letters with expectation zero, and with conditional expectation given the current rooted state exactly $z_i$. Indeed select each control string, divide by its positive selection probability, use products of letters and blanks, and add the coefficients of the null list.

The ergodic averages of these statistics tend almost surely to zero. Their differences from the conditional expectations have the same vanishing averages: split the time indices into finitely many progressions farther apart than the longest window. On each progression the differences are bounded martingale differences relative to the histories through successive starts and ends. The strong law here also follows by applying the $L^2$ martingale convergence theorem to the differences divided by their indices and summing by parts. Consequently the averages of the finitely many $z_i$ along almost every stationary path of roots vanish simultaneously. A single path with that property exists from almost every initial root by disintegration. On such a forward orbit no linear combination of the $z_i$ can be the constant one. This proof avoids any requirement that the random rooted configuration itself have an ergodic stationary law.

### 6.3. Completing the contradiction

Fix such a configuration and restrict to its countable forward orbit, retaining ordinary site coordinates even if distinct sites yield equivalent rooted configurations. The restricted null-list space $Z'$ has dimension at most $D$ and does not contain $1$. Use no stationary measure on this individual orbit. Choose finitely many sites $B$ separating this finite-dimensional space. Subtract from any function on the orbit the unique member of $Z'$ fitting its values on $B$; choose exactly $\dim Z'$ independent coordinate evaluations. Denote the resulting map by $R$. This projection is linear, kills $Z'$ and differs from identity by a function in $Z'$.

Define $h_v=R U_v1$ using any of the padded preparations of §2. These representatives are well defined. They are nonzero since otherwise a fixed return list with nonzero reference coefficient would put $1$ in $Z'$. For every relation $D_{\rm ref}e_v=c e_w$ of padded lists, the defining property of $Z'$ gives
$$
                         R D h_v=c h_w .
$$
Indeed $D$ propagates the removed term within $Z'$ and $DU_v-cU_w$ is itself a null list. The evaluation at a site $x$ uses input values only within the propagation radius of $x$ and of $B$. This is (ER3). The geometric proof in §3 now gives the same contradiction. For the exponential case use a nonzero evaluation of $h_0=R1$ in place of the unprojected constant. No norm, closability or stationarity of the single-orbit lifts was used.

Finally, if EF were false, exhaust the countable ordinary word list and a countable basis of reference null lists by finite initial segments and take the error threshold tending to zero. The finite-table continuity of §6.1 yields one stationary rooted limit with exact ordinary agreement. Each finite initial Gram has rank at most $D$ there by eigenvalue continuity. Thus $\dim Z_0\le D$, contradicting §§6.2–6.3. This proves EF.

A useful feature of EF is that it concerns the **algebraic** discrepancy of finitely prepared vectors. In the original countable realization even an infinite-dimensional closed space $Y\cap V^\perp$ cannot help if the algebraic null outputs have finite-dimensional span. The finite testing assertion is stronger still, since it gives a positive gap uniform in all stationary tails and in all possible near-rank-$D$ subspaces.

## 7. Every low-dimensional directed model has a uniform loss of reversible mass

The next obstruction does not assume any smallness, finite rank, localization or summability of the failures of hidden reversal. It applies also when $H$ is finite and $n\le d$. The unrestricted one-arm models of T15 therefore have to pay this loss. Here the named controls really are stationary adjoints in the reference, and the spatial jump-to-spacing ratio is fixed.

Let $b$ be the number of named controls counted with their involution, with each chosen uniformly. For a directed hidden system write
$$
       Q_i(x,y)=\min\{P_i(x,y),P_{\iota(i)}^*(x,y)\},\qquad
                        T=\frac1b\sum_i Q_i.                    \tag{ER6}
$$
These are entrywise minima of transition probabilities. The $Q_i$ are substochastic, $Q_{\iota(i)}=Q_i^*$, and $T$ is a nonnegative self-adjoint contraction on $\ell^2(\pi)$.

**Theorem EG.** In the polynomial case fix $n\le p$ and in the exponential case any finite $n$. For all stationary directed realizations of the exact single-history law in the fixed placement bounds,
$$
                             \|T\|\le 1-\epsilon                 \tag{ER7}
$$
for some $\epsilon>0$ depending only on the reference and the bounds. Thus no such model contains even a remote finite almost-closed subsystem of nearly reversible mass with arbitrarily small escape, measured by the norm of the common part. No stationary tail estimate, atom mass anchor, uniform ellipticity or hidden irreducibility is assumed.

### 7.1. A stationary path tilt on a finite set

Otherwise choose finite site sets and restrictions in a sequence of models with largest eigenvalue $\lambda\to1$ for the restriction of $T$. Indeed nonnegative entries permit replacing a test vector by its modulus, and finite supports are dense. Take a connected maximizing component and a strictly positive eigenvector $h$ there with $\sum\pi_x h_x^2=1$. Write $F$ for this component. On it set
$$
        \rho_x=\pi_x h_x^2,\qquad
        A_i(x,y)=\lambda^{-1} h_x^{-1}Q_i(x,y)h_y .
$$
Then $A_{\iota(i)}=A_i^*$ for $\rho$ and $b^{-1}\sum_i A_i$ is exactly stationary stochastic. Individual row sums may differ from one but are bounded by $b$. The kernels retain the original geometry. Generate a stationary process by honoring the original site likelihoods and choosing the next control label and site jointly with probabilities $A_i(x,y)/b$. In this tilted process the control labels need not be independent.

Its observed word law of length $N$ including control labels is dominated by
$$
                  (\max_F h)^2\lambda^{-N}
$$
times that of the reference with independent uniform controls. To see this compare the full hidden path law on $F$ with that of the original stationary directed model. The $h$-factors telescope, leaving $h$ at each end from the change of initial law, and $Q_i\le P_i$. Passing to the letters and controls preserves the bound, and the latter law is exactly the reference law. Factors due to a last omitted control can be avoided by retaining the full list and then taking marginals.

For each fixed bounded window statistic $g$ of letters and controls, the expectation in these stationary tilted laws converges to its reference expectation as $\lambda\to1$, even if the displayed leading constant is arbitrarily large. Indeed at any fixed positive tolerance the reference probability of a deviation of the empirical average through $N$ from its mean is $O_g(e^{-c_gN})$ for some $c_g>0$. One elementary proof first uses disjoint windows. The reference state chain with independent controls has a uniform common minorant and therefore forgets initial distributions at a fixed geometric rate. In the Doob martingale of the sum of disjoint window scores, revealing one full window including its terminal state changes the current score by a bounded amount and the expected remaining sum by a bounded geometric series. The bounded-difference exponential estimate gives the claim. Splitting starts into finitely many residue classes handles overlapping windows. For $-\log\lambda<c_g$ the tilted deviation probability tends to zero by taking $N\to\infty$ **at that fixed tilt**. Boundedness and stationarity give the expectation bound. Taking progressively smaller tolerances proves convergence. In particular the fixed scalar products of the $A_i$ and likelihoods against $1$ converge to all the desired controlled words, after multiplying by the fixed powers of $b$ for specified control labels.

### 7.2. Local limit with exact zero relations

Apply the local compactness of §6.1 to these rooted finite models with root probability $\rho$. The same argument works for nonnegative transition rows of mass at most $b$, since the averaged step is stationary stochastic. The limit is stationary under the averaged step. For every reference null list $R$ in the padded algebra one has
$$
            \|R(A)1\|_{L^2(\rho)}^2
                    =\langle1,R^\#(A)R(A)1\rangle_{L^2(\rho)}
                              \longrightarrow0 ,
$$
since the reversal on the right is an actual named word and the reference norm is zero. Thus every such null relation holds pointwise on a forward orbit of a typical limiting root by stationarity of the averaged step and countability, as in §6.2. In particular all the individual limiting rows there sum to one by the one-step blank relations. In the infinite-linear or exponential case §6.3 with $D=0$ is already the contradiction.

For finite $H$ use the reference blank loop $K_i^*K_i$ as one effective flat heat $K$. The pointwise exact null relations give a unital linear map $e_v\mapsto h_v$ from all trigonometric polynomials to functions on this orbit, with $h_0=1$, intertwining every padded list. At each site its evaluation is an algebraic row indexed by the frequencies. It need not be a bounded functional on $L^2$; this is immaterial for [TT §4](triple-jumps.md). In detail, row operations from $K M_{e_j}K$ and the signed coordinate versions move a frequency by a unit shift up to a nonzero scalar. Along a closed path the sum of the quadratic exponents is twice the corresponding sum in (TJ13), since both neighboring steps include the heat at a common visit. The stopped slots can use $K^2$. Thus (TJ14) holds for the doubled quadratic, and the Gaussian interpolation on separated batches tests ordinary coordinates of the row. If support sizes were unbounded, for each $m$ one row with $m$ frequencies separated by more than $2m$ would generate at least $m(2m+1)^d$ independent coordinate restrictions in a ball of cost $O(m)$, contradicting packing. Hence every row has uniformly bounded Fourier support. Polynomial interpolation in $K$ now isolates the identically nonzero constant coefficient at every site. The signed moves give the same full character boxes of size $\asymp m^d$ inside all radius-$O(m)$ row spans. The nested deficit proof in TT excludes dimension $d$ or below. It applies to algebraic rows since only these finite linear independences are used. This proves (ER7) in all cases.

### 7.3. Hidden time reversal has a positive Hellinger exponent

There is a stronger version of EG. Let $P_i^- = P_{\iota(i)}^*$ and set
$$
               G_i(x,y)=\sqrt{P_i(x,y)P_i^-(x,y)},\qquad
                         G=b^{-1}\sum_i G_i .
$$
Then the same uniform gap holds:
$$
                          \|G\|\le 1-\epsilon .                  \tag{ER8}
$$
Indeed the stationary model with hidden steps $P_i^-$ realizes **the same** joint law of all control strings and readings as the original one, by reversing the order and replacing every control by its partner on the reference side. This uses the actual paired reference hypothesis. At each edge $G_i$ is the geometric mean of the two transition entries. It has row sums at most one. Its stationary path weights, before normalization, are the geometric means of the full hidden path weights in the two systems. The finite tilt of §7.1 applied to $G$ has the same domination estimate on observed events by Cauchy–Schwarz over hidden paths, since the two comparison probabilities of each observed event agree. The exact adjoint identity of the tilted matrices still holds. This proves (ER8) by the same local-limit argument. In particular (ER7) follows by positivity and entrywise comparison.

For $N$ transitions including their control labels, the Hellinger affinity between the two complete stationary hidden path laws equals $\langle1,G^N1\rangle_\pi$. It is therefore at most $(1-\epsilon)^N$. Including the same conditionally independent emissions on both sides leaves this affinity unchanged, while projecting to just the observed data gives affinity **one**. In particular the hidden relative entropy rate of reversal, with the named control involution, is at least $-2\log(1-\epsilon)$, allowing infinity. This follows by Jensen's inequality for the square-root likelihood ratio; the direction of either comparison is allowed. It is uniform over all stationary tails. Even T15's low-dimensional directed examples must lose a positive amount of reversal information at every fixed bound on jump ratio.

**Local mass form.** Define
$$
 d(x)=1-\sum_y G(x,y)
       =\frac1{2b}\sum_{i,y}
          \left(\sqrt{P_i(x,y)}-\sqrt{P_i^-(x,y)}\right)^2 .
$$
For every subset $S$ of sites the indicator Rayleigh quotient gives
$$
       \epsilon\pi(S)\le \sum_{x\in S}\pi_x d(x)
                          +\sum_{x\in S,y\notin S}\pi_xG(x,y).   \tag{ER9}
$$
Thus for the set $E=\{x:d(x)\ge\epsilon/2\}$, the mass at graph distance more than $r$ from $E$ decreases exponentially:
$$
              \pi\{x:\operatorname{dist}(x,E)>r\}
                               \le (1-\epsilon/2)^r,
                            \qquad r=0,1,2,\ldots .              \tag{ER10}
$$
Use the undirected union of the supports. Indeed for $S=\{\operatorname{dist}>r\}$, the second term of (ER9) is at most the mass of the next inner boundary layer, $\pi\{\operatorname{dist}=r+1\}$. The first term is at most $(\epsilon/2)\pi(S)$. This proves the recursive estimate, including absence of any mass at infinite distance. A similar inequality for the minimum kernel in (ER6) uses the mean total-variation discrepancy of the rows in place of $d(x)$.

More precisely, choose a nearest point of $E$ for every site and let $\sigma$ be the pushed-forward stationary probability on $E$. Then for constants depending only on the fixed comparison,
$$
                  N_\pi(e^{-u})\le C(1+u)^n
                                     N_\sigma(e^{-u}/2)          \tag{ER11}
$$
by retaining the radius-$O(1+u)$ balls about the selected centers and using (ER10) and Euclidean packing. In particular if a hypothetical directed implementation evades a concentration-based lower bound by a large stationary tail, this same obstruction to concentration must be present among the cells assigned to sites of definite reversal discrepancy. The use of the pushed-forward masses here is important. A site chosen as a center need not itself carry a comparable mass.

## 8. Quantitative interpolation at polynomially distant starts

We give a strengthened form of TG-B needed for approximate adjoint errors. It holds for **arbitrary fixed real positive definite Gaussian forms**. No Diophantine bounds or arithmetic assumptions on the form entries are used.

**Lemma EQ.** Let $\Lambda$ be the finite-index unipotent affine subgroup used in TG. On a group region of radius $C_* L$, at scales through $C_* L$ and on unions of at most a fixed number $k$ of translated balls as in TG-B, one may choose the common starting frequency $v_L$ with Euclidean norm at most $C L^C$. The labels are distinct and all relevant preparations, normalized shifts, returns and diagonal interpolants can be taken with absolute list coefficient sums at most
$$
                              M_L=\exp(C L^C).                    \tag{ER12}
$$
The interpolant statement is for scalar values bounded by one. The jump costs of the **interior** shifts and selectors are still the original linear bounds in group distance or ball radius, respectively. Preparation and return at the outer ends can cost polynomially many jumps. The coefficient constants may depend on the region factor and $k$; the linear jump constants for the batched selectors do not depend on $k$ provided their scale is at least $2k$.

**Proof.** Use a common rational triangular basis of the linear space, obtained from the descending powers of the rational algebra generated by $B_i-I$ in the unipotent group. In these coordinates the linear parts are unit upper triangular. All matrix entries of the group elements in a fixed multiple of the radius-$L$ region, their inverses and their translations are bounded by a polynomial in $L$, by the finite nilpotent expansion in homogeneous coordinates. They also have denominators bounded independently of $L$ in this fixed rational basis. The quadratic form $Q$ in TG-A is expressed in these coordinates, with arbitrary real coefficients.

Choose a vector $v$ with positive coordinates in decreasing order so that, uniformly for all affine centers $a$ used below, $u=a v$ satisfies
$$
    u_i^2\gg L^D u_1 u_{i+1}\quad(i<d),\qquad
    u_d^2\gg L^D u_1 .                                         \tag{ER13}
$$
Here $D$ can exceed any fixed finite list of polynomial degrees, fixed before choosing $v$, and $\gg$ here can be read as a ratio tending to infinity. For instance take $v_i=L^{T-b_i}$ times a fixed common positive integer ensuring lattice membership. Choose $b_1=0$, $b_{i+1}>2b_i+D+1$ and $T>2b_d+D+1$. Increasing $D$ first also ensures that $u_i/v_i\to1$ uniformly by upper triangularity and polynomial entry bounds. Distinct affine maps in the tested region give distinct labels: a first nonzero entry in a differing row dominates the later entries and translation, and a difference solely in translation cannot vanish.

For $E$ any of the group balls in TG-B consider its determinant of Gaussian entries $\exp[-Q(g^{-1}h u)]$ indexed by $g,h\in E$. For a permutation $g\mapsto h(g)$ put
$$
               T_g=B_g^{-1}B_{h(g)},\qquad
                     g^{-1}h(g)u=T_g u+c_g .
$$
If some $T_g\ne I$, take the **first column** $i$ in which any $T_g-I$ is nonzero. The decisive cancellation is
$$
                            \sum_g (T_g-I)e_i=0 .                \tag{ER14}
$$
Indeed the permutation preserves each class of indices with the same first $i-1$ columns of $B_g$. On such a class $B_g^{-1}$ has the same restriction to the span of the first $i-1$ basis vectors. Each difference $(B_{h(g)}-B_g)e_i$ belongs to that span and these differences sum to zero within the class. Factoring out the common restricted inverse proves (ER14).

Expand the total quadratic discrepancy. Contributions with one unrestricted factor $u$ and one copy of $(T_g-I)e_i u_i$ cancel by (ER14). What remains is
$$
  \sum_g Q(T_g u+c_g)-|E|Q(u)
       = u_i^2 \sum_g Q((T_g-I)e_i)
                         +O(L^{D_0}(u_1u_{i+1}+u_1+1)),          \tag{ER15}
$$
where $u_{d+1}=0$. Here $D_0$ depends only on the entry and group growth bounds, not on the sizes of the chosen coordinates. The leading sum is bounded below by a fixed positive constant, by the fixed denominator lattice and positivity of $Q$. Thus all mismatching permutations carry an additional cost at least $c u_d^2$, by (ER13).

The terms matching equal linear parts have total determinant contribution
$$
              e^{-|E|Q(u)}\prod_{\text{linear blocks}}
                                 \det[e^{-Q(z_h-z_g)}]
$$
by the translated Gaussian computation of TG §3.1, with $z_g=B_g^{-1}b_g$. Within each block the $z_g$ are distinct members of a single fixed lattice. Every displayed Gram matrix has least eigenvalue uniformly bounded below by $c_0>0$: it is a finite compression of Gaussian convolution on that lattice, whose torus symbol is the strictly positive periodized Gaussian density. Equivalently integrate the squared modulus of the trigonometric polynomial against that density. Thus the product is at least $\min(1,c_0)^{|E|}$. The unmatched determinant terms in total absolute value are at most $e^{-|E|Q(u)}|E|!e^{-c u_d^2}$. The hierarchy can be chosen to make this smaller than half the matched lower bound, since $|E|$ is polynomial in $L$. This gives simultaneously an inverse norm bound $\exp(C L^C)$ for each single-ball matrix by cofactors. It also avoids counting possible near-collisions among the nonminimal exponent polynomials.

For completeness, the bounded-coefficient version of the union interpolation can be obtained without any estimates for arbitrary nearly dependent frames. Use vectors $b(v)=(1,(f_g(v))_g)$ as in TG-B. Distinct labels here have some coordinate difference at least $\exp(-C L^C)$. Indeed the logarithms of the Gaussian ratios for unit translations differ by the polar pairings of the two labels' difference against a basis, times two. At least one such difference is at least a fixed positive number, and all the Gaussian values in this test are at least $\exp(-C L^C)$. The mean-value bound for logarithms gives the asserted separation.

To isolate a target vector $x$, remove it from each batch and use the dual linear functions $l_j$ of that single batch, restricted from the whole-ball inverse. If $|\sum_j l_j(x)-1|\ge1/2$, use $1-\sum_j l_j$. Otherwise some $|l_j(x)|\ge1/(2|E|)$. Multiply that $l_j$ by a coordinate difference vanishing at the $j$-th vector but separated from zero at $x$ as just proved. This kills the entire batch and gives a quantitatively nonzero value at the target. An empty batch needs no factor. The product over at most $k$ batches now uses degree at most $2k$ and has coefficient sum and inverse target value at most $\exp(C L^C)$ after adjusting the constants.

TG-A evaluates each monomial times the same strictly positive multiplier. Its assembled padded words have cost $O(s)$ at scale $s$; every intermediate label from these polynomially bounded starts remains polynomially bounded by the same group estimates. Consequently the reciprocal common multiplier is at most $\exp(C L^C)$, and expanding the actual measurement combinations costs at most exponentially in the list length. The filters normalize with the bounds in (ER12). The preparations and returns of individual labels use polynomially many unit translations with Gaussian loops between, and the same estimates apply. This proves EQ.

## 9. Approximate hidden adjoints: a quantitative exclusion at the endpoint

The polynomial hierarchy rules out a stronger class of directed placements. The one-step reversal errors may now have **infinite rank**, and their locations may depend on the resolution. Write $P_i^-=P_{\iota(i)}^*$ and
$$
                d_1(x)=\max_i\sum_y|P_i(x,y)-P_i^-(x,y)|.
$$
The control pairing is the genuine reference adjoint pairing.

**Theorem EA.** Suppose $H$ is infinite and virtually unipotent. Fix $n\le p$, the jump cap and separation unit, and an integer $b_0\ge1$. There are $C,D,r_0<\infty$, depending only on the reference and these fixed bounds, such that every exact directed stationary model in those bounds satisfies, for every $r\ge r_0$ and every union $E$ of at most $b_0$ physical balls of radius $r$,
$$
                    \sup_{x\notin E} d_1(x)\ge e^{-C r^D}.        \tag{ER16}
$$
In particular even errors decaying faster than $e^{-r^D}$ for every power $D$ away from finitely many centers cannot attain the critical dimension. This is an explicit type of bound, without a claim of an optimal power. No concentration hypothesis is added. We give the scaling argument since a norm-small error on its own need not give small evaluations at rare sites.

**Proof.** Suppose there are radii $r\to\infty$, models possibly varying with them and sets $E$ as above with arbitrarily fast power-exponential decay of the outside supremum along this sequence. More precisely the negation of (ER16) allows $\sup_{x\notin E}d_1(x)<e^{-r^j}$ at radii $r\ge j$ with $j\to\infty$. Set $L=\lceil r^2\rceil$. Use EQ through a group patch of radius $C_* L$ with fixed sufficiently large margins as in §3. Constants in the algebraic estimates can be chosen after the fixed batched packing constant and the region factor have been specified. Enlarge $M=M_L=\exp(C L^C)$ so that every list coefficient sum, the norms of the corresponding bounded hidden operators and every preparation supremum are at most $M$. The preparations satisfy
$$
             M^{-1}\le\|h_v\|_2\le M .
$$
The upper bound is immediate by orthogonal projection, the lower follows by applying the prepared return in (ER1), since $h_0=1$ in the original stationary inner product. At these scales we may assume the outside discrepancy is below $M^{-100L^2}$, by the choice of sequence. All estimates use this last threshold and are uniform over the centers.

Use the normalized site coordinates $\sqrt{\pi_x}\,u(x)$ so ordinary coordinate $\ell^2$ is the stationary norm. For any interior list $D'$ of cost at most $l$ among the ones in EQ, the exact operator $(I-\Pi_Z)D'$ on $W$ of §2 differs in operator norm by at most $M^{-20L^2}$ from a matrix of norm at most $3M$ whose row at $x$ uses only
$$
                   B_{C_1(l+1)}(x)\ \cup\ E^{+C_1(l+1)}.        \tag{ER17}
$$
Here $E^{+s}$ is the spatial $s$-neighborhood. In fact telescope $D'-(D'^\#)^*$ exactly as in §2. In each one-step difference keep only its output rows in $E$. The remaining portion has stationary operator norm at most $\sqrt{2\sup_{x\notin E}d_1(x)}$ by the weighted Schur estimate, since the absolute row sum is small and the stationary-weighted column sum is at most two. All other elementary factors have norm at most one. Each retained term reads its inputs only in the indicated enlargement of $E$, even after the left projection $\Pi_Z$. Thus (ER2) gives the estimate after summing the coefficients and the $O(L)$ possible positions. Importantly the error in a **normalized** site coordinate is bounded by its global $\ell^2$ norm.

Every label has at least one normalized coordinate of modulus $\ge M^{-5}$. Indeed (ER10) applies uniformly across the models, and the points of definite Hellinger discrepancy in that estimate must belong to $E$, since $d\le d_1/2$. Hence outside an $O(\log M)$ enlargement of $E$ the stationary mass is below $M^{-12}$. Inside this enlargement there are only polynomially many sites by packing and the fixed bound on the number of centers. Use
$$
                \langle h_v,U_v^{\rm hid}1\rangle=\|h_v\|_2^2.
$$
The outside contribution is at most $M^2 M^{-6}$ by Cauchy–Schwarz and the preparation supremum bound. The inside norm of $h_v$ must be at least $M^{-3}/2$, which implies the stated coordinate estimate. This step does not assume that projecting off $Z$ preserves any supremum norm.

For each label $g$ use weighted site witnesses of level
$$
             j(g,x)=\max\{0,-\log_M|\sqrt{\pi_x}\,h_{gv_L}(x)|\},
$$
infinite at zero. If a witness has level $j\le 2L^2$ and one takes another tested label at group distance $s$, an inverse shift in (ER1),(ER17) gives a witness of level at most $j+4$ for that label in the region (ER17) with radius $C_2(s+1)$. In fact the error is negligible relative to $M^{-j}$, the approximating row has norm at most $3M$ and the number of sites in its allowed region is polynomial in $L$. The shift has been normalized to act by coefficient one at the target label in EQ.

Use any group scale $s\ge\max(r,2k)$ up to $L$. There cannot be $k$ labels separated by more than $3s$ with witnesses of level at most $L^2$ in a single radius-$s$ spatial ball, for a fixed sufficiently large $k$. Otherwise propagate to the disjoint $s$-balls of all those labels. At the resulting witnesses of level at most $L^2+4$ evaluate the individual diagonal interpolants from EQ using (ER17). On the columns of the union the rows differ from a diagonal matrix with diagonal moduli at least $M^{-L^2-4}$ by at most $M^{1-20L^2}$ entrywise. The number of entries is polynomial in $L$, so the matrix is still invertible by the operator norm bound. It factors through the physical ball enlarged by $O(s)$ and $E$ enlarged by $O(s)$; these together contain at most $C_3(1+b_0)s^p$ sites, independent of $k$. This gives the contradiction for fixed $k$ as in §3.

Consequently the labels with any witness of level at most $L^2$ in the fixed generator enlargement of $E$ are contained in a bounded number of group balls of radii $O(r)$, by the preceding inverse packing at $s=\lceil 2r\rceil$ and a maximal separated subset. Since $r=o(L)$, choose as in §3 a translated clean group ball of radius $10L$ avoiding all these exceptional labels. The region factor $C_*$ needed here depends only on the packing constants, not on the exponent of $M$. A witness of level below $L^2-4$ propagates on this ball to each generator neighbor by a bounded spatial move, increasing its level by at most four. The enlargement of $E$ cannot supply the new witness.

Finally rescale both spaces by $L$, with one central witness of level at most five as spatial origin. Include the **third coordinate** $j(g,x)/L^2$ in the compact-relation argument of TG §4.3, taking only witnesses with $j\le L^2$. Pass to a subsequential Hausdorff limit over the same bounded windows with a fixed spatial margin, and keep the slice with third coordinate zero. This slice has nonempty fibers on the group unit ball, by propagation from the central witness. It has local Hausdorff propagation at the same Lipschitz constant: a path of $O(L)$ moves from a sequence of witnesses of level $o(L^2)$ still has level $o(L^2)$ and stays below the allowable threshold throughout. The inverse-packing bound passes to every fixed positive scaled radius, since $r/L\to0$. The central-collapse argument of TG applies to this slice and gives the contradiction. This proves (ER16).

## 10. A finite ordinary-word test against approximate finite-rank reversal

There is also a stable version of ER for operator-norm approximation. It only requires a **finite** portion of the single-history table. Define the approximation numbers
$$
           a_{D+1}(A)=\inf_{\operatorname{rank}F\le D}\|A-F\|
$$
in the stationary Hilbert space, with no assumption of compactness. All controls below have their true paired names on the reference side.

**Theorem EN.** In the infinite-linear case with $n\le p$, or in the exponential case at any fixed finite $n$, fix the jump-to-spacing bound and a finite $D$. There exist a finite list of ordinary controlled words and $\epsilon_D>0$ such that every directed stationary model with these bounds either fails one of those word probabilities by at least $\epsilon_D$, or has
$$
                 \max_i a_{D+1}(P_i-P_{\iota(i)}^*)\ge\epsilon_D.
                                                                 \tag{ER18}
$$
This is a criterion on the original one-step operators. It involves neither common-root observations nor their invisible-span dimension. The constant may deteriorate with $D$.

**Proof.** Suppose instead that a sequence matches all finite words asymptotically and that every displayed difference approaches rank $D$ in norm. Separate two cases after taking a subsequence.

**An atom persists.** If some selected site has stationary mass bounded below, center the physical placement there and pass to the compact local limit in §6.1, also retaining the individual stationary weights as marks. The pointwise limiting weights sum to a positive number at most one by Fatou. Local finiteness of incoming and outgoing rows implies exact stationary balance for these weights at every site and for every control. In particular a positive-weight site has no outgoing probability to a zero-weight site. Delete the latter and normalize the surviving probability.

The resulting stationary controlled law equals the reference law. Indeed with independent uniform controls its nonnormalized cylinder probabilities are bounded by the reference probabilities by Fatou on increasing bounded spatial windows. This gives domination on the full sequence sigma-field by the monotone class theorem. Normalization gives a stationary probability absolutely continuous with respect to the ergodic reference law, hence equal to it, for instance by the almost sure frequencies of all finite cylinders. Specifying the controls recovers all fixed-control words.

Each fixed finite matrix corner of $P_i-P_{\iota(i)}^*$ between retained sites converges in stationary orthonormal coordinates, since the finitely many limiting weights are positive. Its singular values past the $D$-th thus vanish by the approximation assumption. Every finite minor of size $D+1$ vanishes, forcing rank at most $D$ on the whole space by density of the coordinate vectors. This contradicts ER.

**No atom persists.** Take $\pi_{\max}\to0$ and write $A=P_i-P_{\iota(i)}^*$ in stationary orthonormal coordinates. Its rows have at most $b_1$ entries by the fixed spatial packing bound. Choose rank-$D$ operators $F$ with $\|A-F\|\to0$ and $\|F\|\le3$. Then
$$
 \sum_x\pi_x\sum_y|P_i(x,y)-P_{\iota(i)}^*(x,y)|
   =\sum_{(x,y)\in\operatorname{supp}A}
                         \sqrt{\pi_x\pi_y}|A_{xy}|
   \le 3\sqrt{D b_1\pi_{\max}}+b_1\|A-F\|.                    \tag{ER19}
$$
For the first term use Cauchy–Schwarz and $\|F\|_{\rm HS}\le3\sqrt D$, and for the second use the uniform bound on the entries of $A-F$ and $\sqrt{\pi_x\pi_y}\le(\pi_x+\pi_y)/2$, with the same column degree bound.

It follows that in the average stationary pairing of any fixed lists the named formal reversal can replace the true adjoint with error tending to zero. Telescope the difference one step at a time between the bounded functions on the two sides. Each step, its stationary adjoint and each actual likelihood have supremum norm at most one, and the one-step pairing error is bounded by (ER19) times the two supremum norms. Fixed signed coefficients only change the constant. Therefore the squared norm of every fixed reference null-list output tends to zero by ordinary word convergence. This contradicts the finite test EF with $D=0$. These two cases exhaust the possibilities and prove EN.

A numerical consequence worth distinguishing from (ER16) is that an exact critical candidate must retain infinitely many independent reversal directions, and **no sequence** with the same fixed geometry and a common finite rank budget approximates it at the observed-word level while also driving the operator error to zero. The theorem does not by itself give a positive essential norm lower bound.
