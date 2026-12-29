# KMZ. Mixed central denominators and arbitrary hidden angular fractions

## 1. A coding with central interactions

Use the one-step torus and its full twist as in [KC](critical_clock.md). Put \(m=3d+1\). Mark the angular coordinate \(u=v_1\) and its central coordinate \(c=w_1-bv_1\), hiding the time and the entire subgroup \(H=\{(b,v,w):v_1=w_1=0\}\). Write \(z=X_1\), \(Y=(X_2,\ldots,X_d)\) for the commuting central Laurent variables and \(\mathcal D_H\) for the division ring of the remaining twisted algebra, containing the \(Y_i\) and \(U\). The scalar field \(\mathbb F\) and growth and jump hypotheses are those of KC.

A noncommutative left fraction on the angular packet \(u\) will be written in the following order:
\[
         a_y=\sum_{u\in I_y} T_{ue_1}
             Q_{y,u}(z,Y)^{-1}
                    \sum_{c\in I_{y,u}} z^c a_{y,u,c},
          \qquad 0\ne a_{y,u,c}\in\mathcal D_H.                  \tag{KM1}
\]
Each \(Q_{y,u}\) is a nonzero scalar Laurent polynomial in the **full** central variables. We assume:

1. The sets \(I_y\) and \(I_{y,u}\) have cardinalities bounded by \(K\).
2. Each denominator has support in a translate of a fixed cube \([-D,D]^d\). After combining equal terms, the face of **least** exponent in \(z\) consists of one monomial in that denominator.

All other faces are unrestricted. The one-point face condition can be replaced by a greatest-exponent condition, uniformly throughout the system, by reversing the triangular elimination below. No bound is imposed on the number of monomials in the hidden fractions \(a_{y,u,c}\), and none of their numerators or denominators needs to have a one-point face.

**Theorem KMZ.** For any family of nonzero systems of type (KM1) on arbitrarily large physical balls obeying the left-letter equations with a reversible idle and arbitrary other directed local letter maps, one must have \(n\ge 3d+3\). Without reversibility \(n\ge3d+2\). With a reversible idle but with no bound on \(|I_y|\), allowing any finite number of angular positions, the bound is again \(n\ge 3d+2\).

In particular in the square four-torus problem this excludes both 13 and 14 when, for example, the visible central coefficient is a sum of a bounded number of terms with denominators of the form \(1-z B_{y,u}(Y)\), for arbitrary uniformly bounded-degree mixed polynomials \(B_{y,u}\), and the indicated uniform counts. The numerator gaps may diverge and depend arbitrarily on the site. Bounded sums with separate such denominators combine into (KM1) by clearing them within that angular packet. This is a genuine enlargement of the scalar-denominator proof in KC: a nonconstant \(B(Y)\) may produce independent hidden multiplication operators in the coefficients of every visible power in the expansion of this inverse. Multiplication by a common scalar polynomial in \(z\) alone need not give a finite sum.

## 2. Tracking a bounded hidden translation error per step

Shift the numerator and denominator by a common left monomial in \(z,Y\) to normalize the denominator exponents to a fixed nonnegative box. This preserves the order in (KM1). Every normalized denominator has its least \(z\)-coefficient a single invertible Laurent monomial in \(Y\). Apply (KC3) with \(\mathcal H_\nu=T_{\bar\nu}U\). When moving the denominator to the left, conjugation by the hidden translation multiplies each central monomial by a nonzero scalar depending on that monomial. Thus the support and one-point face are unchanged. Translation by \(T_{ue_1}\) on the outside is left untouched after collecting the common destination packet.

After clearing the denominators on one star by multiplying on the left by their product in the central variables, use the interval argument of (KC4). In each connected component the \(z\)-length is bounded in terms of \(K,D\) and the degree alone. The common source multiplier has lowest \(z\)-coefficient a scalar monomial in \(Y\), with inverse another such monomial of bounded exponent. Ascending triangular elimination takes a bounded number of steps. All the coefficients used in this inversion are therefore Laurent polynomials of bounded degrees in \(Y\). No hidden coefficient is commuted past one of these factors. We obtain
\[
   \mathcal H_\nu a_{y,u,c}
       \in\operatorname{span}_{\mathbb F}
       \left\{Y^h a_{y',u+\nu_1,c'}:
       |y'-y|\le J,\quad |c'-c+u|\le C_0,\quad |h|_\infty\le C_0\right\}.
                                                                    \tag{KM2}
\]
The same holds for a shifted input \(Y^l a_{y,u,c}\) with \(|h-l|_\infty\le C_0\) instead, since \(\mathcal H_\nu\) commutes with \(Y^l\) up to a nonzero scalar. A constant \(C_0\ge1\) suffices. After any \(r\) successive letters both the visible residual error and the successive hidden exponent increments are bounded by \(C_0r\).

## 3. Rank counting for shifted hidden coefficients

Use the large-angular origin and local lift (KC5). The lifts have the exact horizontal motions and visible central error of (KC6), by (KM2). Fix any integer \(A\ge1\), independent of the scale. An independent list now consists of entries with chosen extra hidden factors \(Y^h,\ |h|_\infty\le A\), independent over \(\mathbb F\) separately at every actual visible mark. The rank upper bounds in KC hold for these lists, with constants depending additionally on \(A\).

Indeed at an exact \(u\) and recovered clock, apply to the scalar span of the rational pieces all left multipliers \(z^j Y^h\) in the bounded box large enough for the normalized denominators and for the \(A\)-shifts. Its dimension increases at most by the number of such monomials. It contains the shifted numerators of every selected piece. Take a basis of the shifted numerator span chosen from these same vectors. Extracting each marked coefficient separately from the basis spans all the marked entries, with at most \(K\) terms per member. The aligned idle action commutes with every variable \(z,Y\), so the same reasoning applies at a common starting clock after alignment. This proves the analogue of (KA3), also for every prefix of a selected list.

The current in (KC7) applies unchanged. Both the first clock cuts and the random central-bin cuts are in the scalar **exponent** of \(z\). Products of the mixed denominators change this exponent by a uniformly bounded amount on any star. Equality after clearing at a good star is therefore an equality separately for each retained bin, with coefficients in the full hidden vector space. Dividing back by the common product is legitimate by the domain property. Counting visits still uses the number of marks, not the number of hidden indices. At \(n=m\) the bound on the number of extra shifts per entry suffices directly. At \(n=m+1\) the analogue of (KA3) transfers the same fixed fraction of the weighted sum of any independent list to the vertical paths. Their marked trajectories have the same clock and central-bin control as in KC.

## 4. Correcting visible and hidden shifts simultaneously

Unlike in KC, hidden coefficients representing a given transported vector may each have acquired a different monomial factor. If these factors were left intact at each block, the list multiplicity and the rank estimate in Section 3 could diverge. A common time correction fixes this problem.

Work in the lifted marks \((b,v,w)\) with \(b\) integer. For a main word of length \(r\) acting on a marked list with a common nominal visible mark, suppose the current visible central errors and the extra hidden shifts are bounded in modulus by \(A\). At the end, expansion by (KM2) represents the transported vector as a linear combination of terms \(Y^l a_{y,u,c}\) with \(|l|_\infty\le A+C_0r\). The visible central discrepancy \(e\) of each such term from the nominal visible mark has \(|e|\le A+C_0r\). Both \(e,l\) are integral. Choose an additional word of common length \(s\), zero **full** angular endpoint and full central shift
\[
                                      (-e,l).                       \tag{KM3}
\]
The length depends on the common bound and not on the individual term. By [CE5](../equivalence_20261227b/compact_equality.md) one may take \(s=\lceil B\sqrt r\rceil\) for all \(r\ge r_*\) once \(A=C_0 r_*\), \(B\) large enough for a central bound \(2C_0r\), and \(r_*\) sufficiently large afterwards.

Apply this word to the **unshifted** entry of the term. Its nominal visible change is the common time increment with central displacement \(-e\), and its hidden operator is exactly a nonzero scalar times \(U^s Y^l\) by the full monomial formula. This is the desired hidden multiplier, since a common \(U^s\) is being applied to the previously represented vector. The extra scalar in each summand is absorbed separately. After expansion the visible and hidden discrepancies are now bounded by \(C_0 s\), independent of \(e,l\). The positive sign of the hidden exponent in (KM3) is necessary here. We are recreating a factor that was already present on the old coefficient, whereas the previous visible displacement was an error in its address. The common time is preserved throughout each list. Repeat the correction until the last length is at most \(r_*\), so the error bound is again \(A\). The sum of lengths is \(O(\sqrt r)\) by decreasing geometrically while above the threshold. Any bounded adjustments of the first length, for example to treat the range \(r\) through \(2r\) in the lower construction, are harmless.

Starting from one nonzero entry use all the full positive products in the box of KC §5. Their hidden monomials are independent on the common starting vector at a fixed nominal visible mark. The correcting schedule above preserves this rank, since every hidden vector is multiplied by the same \(U^{\sum s}\). Take a fixed residue class of nominal visible central marks as in KA §3 to ensure that the bounded residual neighborhoods are disjoint. Expanding the exterior product within each group gives \(\gtrsim r^m\) actual independent entries with extra shifts bounded by \(A\). This proves the lower list estimate. The same corrected procedure applies at every seam of the two main motions in KC §6. At each seam the actual selected vectors include their residual hidden shifts, which are explicitly permitted as inputs to (KM2). The correction at the following seam starts from the actual shifted representation of the newly transported vector. Thus no coefficient error accumulates with the number of seams.

## 5. Conclusion

The uniform upper and lower rank counts and the vertical path argument give exactly the mark cover, measured paths and quotient domination used by [KC](critical_clock.md) and [KA](critical_axis.md). The two main motions have the same limits and nonzero bracket as there. Additional hidden shifts are bounded at every seam and do not enter the spatial metric. Applying [CF §3](../dcet21/critical_frames.md) as in those proofs gives the contradiction. Removing the angular count at \(n=m\) uses the extra coordinate \(u\) and idle reversibility of [KF2 §3](critical_fiber.md), since (KM1) still separates angular positions. This proves KMZ. \(\square\)

A denominator supported in a bounded cube but having more than one monomial on **both** visible endpoint faces introduces rational functions of the hidden \(Y\)'s in the inversion step leading to (KM2). Their number of independent translations through a long word is not controlled by this proof. Nothing here asserts a dimension bound for a comparison without a presentation restriction.
