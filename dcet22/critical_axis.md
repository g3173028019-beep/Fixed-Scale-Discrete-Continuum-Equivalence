# KA. A one-axis rational obstruction at both critical dimensions

## 1. Statement

Here is a stronger version of [KR](critical_rational.md) for the heat twist. At a fixed \(d\ge1\) let \(m=3d+1\). Write
\[
        v=(u,\bar v),\quad w=(c,\bar w),\qquad
        E=\mathbb F^{(\mathbb Z^{d-1}\times\mathbb Z^{d-1})}.
\]
The hidden vector space has basis indexed by \((\bar v,\bar w)\), with arbitrary finite linear combinations. As in [CZ](../dcet21/critical_centers.md) the distinguished axis may be any one coordinate in the chosen frequency basis. The scalar field is complex or a complex ultrapower. The horizontal visible label is \((b,u)\) and the group mark is \((b,u,c)\in\Gamma_1\). Use the left letter convention \(L_\nu=T_\nu U\) for the genuine quadratic form \(Q\) with polarization \(D_Q\). In the basis \(U^b X^w T_v\),
\[
        L_\nu A_{b,v,w}
          =e^{-(b+1)Q(\nu)-2D_Q(\nu,w)}
                              A_{b+1,v+\nu,w+(b+1)\nu}.          \tag{KA1}
\]
Over each visible horizontal label an ordinary Laurent coefficient vector can thus be described as an \(E\)-valued polynomial in \(z=X_1\), recording central powers on the **left** of \(T_v\). Extend to rational functions of \(z\) with coefficients in \(E\). With \(q_\nu=e^{-2D_Q(\nu,e_1)}\) the action is
\[
       C(z)\longmapsto z^{(b+1)\nu_1} H_{b,\nu} C(q_\nu z),
\]
at label \((b+1,u+\nu_1)\). Here \(H_{b,\nu}\) is the invertible map on \(E\) sending the hidden basis index to
\((\bar v+\bar\nu,\bar w+(b+1)\bar\nu)\), multiplied by the remaining scalar in (KA1) with \(c=0\). In particular the idle letter leaves all central and hidden coefficients unchanged. These formulas do not require orthogonality of the frequency basis for \(Q\).

**Theorem KA.** In the setting of (KR2), suppose each site uses at most \(K\) visible horizontal labels \((b,u)\). At each such label require
\[
          C_{y,b,u}(z)=
               \frac{\sum_{c\in I_{y,b,u}} z^c a_{y,b,u,c}}
                    {Q_{y,b,u}(z)},\qquad
       a_{y,b,u,c}\in E\setminus\{0\},\quad |I_{y,b,u}|\le K,        \tag{KA2}
\]
where each scalar Laurent denominator has exponent diameter at most \(D\). All numerator gaps, all hidden supports and all physical separations between occurrences of any mark are unrestricted. Then \(n\ge m+2\) for a reversible idle step, even if every other letter uses its own bounded-propagation scalar matrix. Without reversibility \(n\ge m+1\). These conclusions are uniform finite-radius exclusions about a nonzero seed for the fixed packing, jump and \(K,D,d\) bounds.

For a four-torus one may hide three angular and three central directions simultaneously, with arbitrary finite terms in all six, and use unrelated rational factors of bounded denominator diameter on the remaining central line. This rules out both dimensions 13 and 14 for that coding. It includes all boundedly many numerator terms at one axis with denominators of fixed degree and no common denominator. A bounded sum of such fractions at one visible pair is allowed by local clearing. In contrast to [VC](../equivalence_20261227b/focus_torus_currents.md), the actual Laurent polynomial obtained by clearing over the entire system may have arbitrarily many visible central powers. The restriction is still on the formal representation. No such representation is presumed for the full compact-error problem.

## 2. Rank with hidden directions

Normalize every denominator to exponents in \([0,D]\) by a common monomial translation of its numerator and denominator. Call the individual numerator coefficients, with their marks \(g=(b,u,c)\), the entries. A list of entries is independent when at each identical \(g\) the corresponding vectors of \(E\) are independent. This is linear independence in the direct sum of marked coefficient spaces. On any physical \(R\)-ball with enough margin, the largest independent list has size \(O((1+R)^m)\) for \(n\le m\) by counting, and also for \(n=m+1\) in the reversible case. For the latter, the first idle current of [KR §2](critical_rational.md) with horizontal label \((b,u)\) bounds the scalar rank of all rational packets by \(C(1+R)^m\). Multiply by the denominator monomials \(z^0,\ldots,z^D\) separately on each visible horizontal label. The span of the resulting vectors contains all numerators and its dimension is at most \(D+1\) times the preceding bound. Select a basis of the span of the numerators from the numerators themselves. Extraction of all individual marked terms from that basis spans every marked term of every numerator, since extraction at a fixed \(c\) is a linear map. Each basis element gives at most \(K\) extracted vectors, proving the claim. The same argument on any selected subset gives
\[
 \#\text{ independent marked entries}\le K(D+1)
                    \times\dim\operatorname{span}
                         \{\text{corresponding packets}\}.        \tag{KA3}
\]
It works also **within** any fixed central bin after restricting the numerator of each packet to that bin, retaining its original denominator.

We claim that on a single available physical star every marked coefficient \(a_{y,b,u,c}\) has the property
\[
 H_{b,\nu} a_{y,b,u,c}\ \in\
        \operatorname{span}\{a_{y',b+1,u+\nu_1,c'}:
          |y'-y|\le J,\ |c'-c-(b+1)\nu_1|\le C_0\}.             \tag{KA4}
\]
Indeed isolate the horizontal output and clear the denominators of this one equality, including the substituted denominator on the input. Every full input or output mark is replaced by a list of exponents of bounded diameter starting within a bounded distance of its nominal shifted location. Group the corresponding intervals by connected components as in KR §3. There are only boundedly many terms in a physical star, so components have uniformly bounded length. On one component the source polynomial is multiplied by one fixed nonzero scalar polynomial. Every coefficient of the source in that component can be recovered as a scalar linear combination of coefficients of that product: use the lowest coefficient of the multiplier and solve upwards in exponent order. All these product coefficients lie in the span of the indicated destination vectors. Substitution \(z\mapsto q_\nu z\) contributes only the nonzero scalar \(q_\nu^c\) to each input. This proves (KA4), including when several distinct source exponents would cancel inside the component.

## 3. Controlled corrective words with no effect on the hidden indices

A controlled transport of a vector in the sequel means membership in the scalar span of available labeled entries. At the next step one uses (KA4) on each such entry. In particular, after \(l\) letters the physical displacement is bounded by \(Jl\), the visible horizontal displacement is exact, and the individual central errors of each term have total modulus at most \(C_0 l\). The maps \(H_{b,\nu}\) at any given step are common across terms starting at a single visible horizontal label.

A word using only \(0,\pm e_1\) and ending at zero angular displacement has the following useful property. The product of its hidden maps is a nonzero scalar times the **identity** on \(E\). The hidden indices do not change, and their exponent-dependent factor is the exponential of
\[
                         -2D_Q\big(\sum\nu,(0,\bar w)\big)=0 .
\]
This property is independent of the length, positions of the letters and initial \(b,u,c\). The scalar itself may depend on the word and on \(b\).

For any large \(l\), an error of size \(\le C_0 l+C_1\) in a central coordinate can therefore be repaired, individually for each term of a span representation, to error \(\le C_1\) by spending one common extra number of steps \(O(\sqrt l)\), with zero net angular displacement. Use the recursive schedule of [KR-A](critical_rational.md), at each stage taking a single-axis word whose sum of weighted angular increments equals minus that term's current error. The one-coordinate [CE5](../equivalence_20261227b/compact_equality.md) gives every integral value through a fixed multiple of the square of the current stage length. Take the successive lengths \(\lceil A\sqrt l\rceil,\lceil A\sqrt{\lceil A\sqrt l\rceil}\rceil,\ldots\) for sufficiently large fixed \(A\), stopping before the length falls below a sufficiently large fixed threshold. Equivalently pick a large threshold \(l_*\) and allow final error \(C_1=C_0 l_*\), choosing \(A\) for twice the coefficient \(C_0\) and \(l_*\) so that the lengths decrease geometrically while \(l>l_*\). Use lengths until the last actual one is \(\le l_*\). The error at its end is at most \(C_1\). The corrected terms represent the **same** hidden vector by absorbing the nonzero scalar of each correction into the expansion coefficient of that term. Their target visible time has increased by exactly the common number of steps.

From any chosen nonzero entry one may now produce \(\gtrsim l^m\) independent marked entries within physical and marked distance \(O(l)\). To see this, take all the full forward products with times in \([l,2l]\) and all angular and central coordinates in the small full boxes of [CE5](../equivalence_20261227b/compact_equality.md). Apply these words by (KA4), correcting each terminal expansion as above. The nominal marks are their true left translates of the starting mark followed by the common pure-time increment for the correction. At every fixed nominal visible mark the resulting hidden vectors are independent. Indeed the full word operators acting on the finite polynomial consisting of the starting entry are independent over different full group elements by the leading-term argument. At a fixed projected label all of this independence occurs in its hidden coefficient space. The omitted scalar factors and the correcting words do not affect it. Keep a constant fraction of the list by selecting a single residue class of nominal visible center modulo \(2C_1+1\) (round \(C_1\) up to an integer). Distinct nominal marks now use disjoint sets of possible corrected output marks. For each nominal mark, expand the nonzero exterior product of its independent hidden vectors in the corresponding actual entry vectors. The chosen vectors in a nonzero term are independent even when the marks are forgotten, within that one list. Thus all the selected actual entries together are independent in the marked sense. All intermediate letters have bounded displacement in the projected group by (KA4). This proves the claim.

It follows by the disjoint-list argument of KR §3 that over every physical \(r\)-ball the marks are covered by boundedly many \(G_1\)-balls of radius \(O(r)\) for \(r\ge1\). The lists from well-separated starting marks are jointly independent because their marks stay disjoint, and the uniform upper rank bound of Section 2 applies to the entire enlarged physical ball.

## 4. Bounded occupation for independent lists

For \(n=m+1\), use [KR §4](critical_rational.md) with bins on one central coordinate \(c\), of length \(\lceil R^{3/2}\rceil\). The bounded number of such coordinates per site gives the same \(O(R^{m-1/2})\) count of bad physical sites. The hidden coefficients have no effect on binwise conservation. In particular each of the two sides of a cleared idle identity is a polynomial with coefficients in \(E\), equality holds in each bin away from the bad stars, and division by the common scalar multiplier recovers the rational equality on the retained pieces. The current uses a finite basis on each finite test, with the full hidden vector included. By (KA3), any given independent starting list of \(O(R^m)\) entries of positive limiting normalized mass contains enough starting bin pieces to retain a uniform positive fraction of its mass, including for a nonnegative weighted test by the greedy prefix argument of KR §5. The deleted paths at bad stars have total normalized loss \(o(1)\) by the aggregate congestion bound. All the remaining conclusions of KR §4 hold with the new projected group. In particular the physical occupation measures have bounded density and every marked limit is Ahlfors \(n\)-regular by the lower construction of Section 3.

Let \(S\) be a limit with maximal horizontal translation space \(W\) as in KR §5. It is purely physical by the short-arc shear test using the idle and \(e_1\): both constant-letter lifts exist by following any one nonzero successor in (KA4). The maximal-translation argument [NTb](../equivalence_20261227b/next_transport.md) places the velocity of almost every vertical current path in \(W\) almost everywhere. Thus any limit \(\mu\) of independent marked lists with mass \(R^{-m}\) per entry in a bounded product region satisfies
\[
                 \operatorname{pr}_\#\mu\le
                   C\,\mathcal H^{n-\dim W}|_{S'},\qquad
                 S=W\times S',                                  \tag{KA5}
\]
where \(\operatorname{pr}\) removes the \(W\) coordinate. Indeed each nonnegative test on the quotient captures a fixed fraction of its starting integral in the current, via (KA3). The current paths become constant on the quotient. The quotient projection of the occupation on a bounded cylinder is bounded by the right side by the product covering estimate [VC6](../equivalence_20261227b/focus_torus_currents.md). Constants are uniform on bounded sets independently of the choice of list and test. This argument treats \(W=0\) as well. For \(n=m\) omit the current and the maximal-translation step entirely. Use \(W=0\), and (KA5) follows just from bounded entry count per physical site and separation. Smaller dimensions can be padded to \(m\).

## 5. Two incompatible horizontal motions

In the chosen approximation to \(S\), take independent lists of \(\gtrsim R^m\) entries in a bounded product region as in Section 3. Retain a single central residue class of actual starting marks modulo \(2C_1+1\), chosen to keep a fixed fraction. Make two trajectories from each start, one using idle letters and one using \(e_1\). Use common blocks of \(\lfloor\sqrt R\rfloor\) letters, followed at each block end by the same-length correction schedule of Section 3. The error before correction is at most the preceding fixed central allowance plus \(O(\sqrt R)\). Correct relative to the prescribed nominal label, including all previous pure-time increments. Nominal labels at block seams move by true left translation with no central error.

Inductively, at each seam there is an actual entry for every path within the fixed central allowance of its nominal mark. Entries with the same nominal mark are independent as hidden vectors. This is true at the start. To advance, the hidden maps of the main block are identical invertible maps on every list with a common nominal mark, since their actual times are identical. They do not depend on the actual central error. Use (KA4) and absorb correction factors separately in every term as in Section 3. The exterior expansion now selects an independent list of actual terminal entries, one for each preceding index, all within physical distance \(O(\sqrt R)\) of their own corresponding starts. Different nominal groups cannot interfere, since horizontal differences are preserved, and central separation at identical horizontal pairs is unchanged by left translation. Thus the full seam list is independent in the marked sense. This proves the induction.

Join successive seam positions by physical line segments. At every fixed scaled time the marked limiting trajectories belong to \(S\) since the seam mesh tends to zero. Their physical Lipschitz constants are uniformly bounded. The correction steps use a vanishing fraction of the total time. Hence the marked limiting motions are exactly
\[
               g(t)=\exp(t X)g(0),
                         \qquad X=(1,0,0)\quad\text{or}\quad (1,1,0)
\]
in logarithmic horizontal coordinates. For example this follows by comparing the nominal increments to the constant-letter word at each prefix. In \(O(R)\) steps there are \(O(R^{3/4})\) correcting steps, which are pure time at seams. They change the final angular coordinate by \(O(R^{3/4})\) and the central coordinate by \(O(R^{7/4})\) after right recentering at the start. The fixed final allowance disappears too. Thus the stated convergence holds uniformly.

Project both laws to \(S'\). They have common nonzero starting measure and uniformly dominated time marginals by (KA5) applied at the nearest seam. The mark cover passes to \(S'\) by taking representatives with the same physical \(W\)-coordinate. The linked short-motion argument of [CF §3](../dcet21/critical_frames.md) now gives a contradiction. In brief, at random times the physical quotient velocities exist almost everywhere. Select a common positive-mass set with both short motions available at fixed physical velocities up to arbitrarily small relative error, using domination and convergence at the common start. Disintegrate the shifted path laws there and concatenate three such motions, idle for \((1-\lambda)t\), angular for \(t\), idle for \(\lambda t\). The physical endpoints lie in an arbitrarily small relative ball while the projected centers for different \(\lambda\)'s differ by \((\lambda'-\lambda)t^2\), violating the uniform mark cover for sufficiently many fixed choices. This proves KA. \(\square\)

The argument works for the hidden coefficient space tensored with any finite multiplicity. The crucial features of (KA2) are scalar denominators on the observed central variable and finite support of each individual starting entry in the hidden algebra. The latter gives independence of the full word translates. No uniform bound on that hidden support is required.
