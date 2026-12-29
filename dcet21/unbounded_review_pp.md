# PU. Pure spectral equations with local cancellation, arbitrary gaps and the exact placement endpoint

## 1. Audit of PP and PJ

The pure and mixed tests in [PP and PJ](lead_pure.md) pass. There is a useful strengthening. At all orders the exact integer test of **Section 14** requires no isometry tests on any nonconstant energy and no separation of spectral levels. Each edge of a fixed graph power uses only boundedly many energy values and **fixed-size polynomial moment tests**. The first version carries a value and a first derivative. Section 9 removes every derivative, leaving one ordinary Vandermonde test on each edge and no common spectral spacing assumption. The derivative terms in the intermediate proof annihilate the relevant columns separately. They allow arbitrarily close levels to cancel on the hidden space. Neither a common numerical heat step nor a proposed family of stochastic operators is required. One can also remove the unknown mixing matrix at the exact integer endpoint and treat every finite observation order \(N\ge4\) as well as infinity.

Here are details of the audit before the extension.

**Stacking and interpolation in PP.** A finite row support of size \(K\) permits a stack with at most \(K\) occupied copies over each vertex, adding one empty copy if needed. The merged map \(E\) has \(\|E\|\le\sqrt K\) for \(K\ge1\). The growth comparison is uniform in the basepoint by the graph projection and an arbitrary choice of one vertex in each nonempty fiber, retaining empty copies at all other sites. For (P5), if \(\nu>\lambda\), then
\[
 e^{-s\lambda}-e^{-s\nu}\ge
   e^{-s\lambda}(1-e^{-s})\min(1,\nu-\lambda).
\]
For the opposite order the same right side with the absolute gap follows from \(e^x-1\ge x\) and \(s\ge1-e^{-s}\). Thus (P3) gives an exponentially small lower bound also after passing to the heat multipliers and including zero. A selector of positive width comparable to this lower bound, multiplied by \(z^{-2}\), has the required exponential derivative bounds of every fixed order. The local interpolation identity DI1 applies with signed entries by taking absolute values of the underlying finite-propagation matrix in the estimates, as in [US](unbounded_signed.md). The identity
\[
     Z_\lambda E_\lambda J\Pi_\lambda
        =Z_\lambda J\Pi_\lambda=J\Pi_\lambda
\]
establishes \(R^*Q=J\) in (P2) after summing. Each output row sees only finitely many old vertices and a uniformly bounded number of labels above each. Hence this computation is legitimate even though the unweighted stack \(R\) need not be bounded. The symmetric compression has the required size and \(T_p^*Q=E D_pJ=B_pQ\).

**Positive matrix construction.** Let \(D=\operatorname{diag}(e^{-\tau\lambda_x/2})\) on the pure labels and \(W=[I,T_1-B_1,\ldots,T_b-B_b]\). Entry and support bounds give \(\|DW\|<\infty\) for \(\tau>2C\). Thus \(S'=(DW)^*(DW)\) is bounded and positive. To apply the unheated transpose identity, note that \(D^2 Q=Qe^{-\tau L}\) and \(D^2 QA_p=Q e^{-\tau L}A_p\). Consequently all applications of \(W^*\) to heated columns are within the tested range, with the entrywise identities giving actual bounded columns. Local diagonal splitting preserves the exponential decay at the unit and increases the number of energies in a row to at most two, including zero directions. The extra [HF](hom_frame.md) variant changes the geometry and is correctly stated only for finiteness.

**The weighted interpolation test.** For (P6), differentiate \(z^{-2} f(-s^{-1}\log z)\) at most \(m\) times. The coefficient of each \(f^{(h)}\) in derivative order \(j\) is a constant times \(z^{-2-j}\) with \(h\le j\). This gives a fixed weighted estimate as claimed for \(c>(m+2)s\). A single compact cutoff in the energy variable suffices on any finite test vector list. The passage back to (US2) by cutoffs of \(e^{-(c+1)u}\) has a uniform weighted norm because the transition region is translated without rescaling.

For (P7) a concise combinatorial justification uses a path whose edge order is increasing in the pair (gap, left endpoint). For adjacent nodes \(x,y\) with gap \(g\) let \(C\) be the component of both just after their joining edge is included. Any greedy list starting in \(C\) exhausts \(C\) before leaving it, unless it stops earlier. Indeed from a proper connected subinterval of \(C\) there is an available edge in \(C\) preceding every boundary edge of \(C\). If \(|C|<m\), the subsequent choices coincide. Otherwise all used gaps in either list are at most \(g\) and the lists stay within \(mg\) of the original pair. Consecutive retained \(m\)-tuples differ by a slide. Their interpolants differ by a product of the \(m-1\) shared linear factors times the order-\(m\) divided difference and the signed full width. This identity follows by subtracting both degree-\((m-1)\) interpolants from the degree-\(m\) interpolant of their union. Derivative order \(h<m\) therefore has the stated \(g^{m-h}\) bound on the intervening gap. The order-\(m\) difference is zero. For \(m=1\) the same argument gives the ordinary Lipschitz bound. Individual Newton polynomials remain bounded with all their derivatives through \(m\) on the whole length-two interval. Smooth patching and the bounded-overlap partition of unity preserve the assigned values, with exponential weights comparable inside each interval. Thus no spacing assumption entered the smooth extension.

**Exact endpoint.** A lazified reference step has nonnegative spectrum and a centered gap. Its lift by the finite alphabet splitting retains this gap, vanishes on the extra copy complement and fixes the positive split unit. Each absolute power of the lifted original step is dominated by the corresponding power of twice the lifted lazy step, with the zeroth power treated separately. The reverse construction uses two lifts. The unit lift kills the nonconstant columns and sends all tested columns to the unit line. A smooth high-pass cutoff times \(e^{-\tau u}\) has weighted norm tending to zero for \(\tau\to\infty\), since the support stays away from zero. The high lift kills the unit and has norm below \(1/4\) once \(\tau\) is large. The matrix \(C_0H^N C_0+C_+\) therefore has the required centered norm and the correct action on both sets of columns. This verifies the weighted endpoint of PJ.


## 2. A canonical cut condition replaces the mixing matrix

Hereafter take the exact high-rank existence question at a fixed positive integer dimension \(n\). A connected graph \(X\) admitting an \(n\)-placement is part of the search. The separation is fixed and the jump bound free. Write \(x\sim y\) for distinct neighbors and \(D\) for a finite degree bound, which follows from packing. We may include any fixed power of the graph at no dimension cost. Take a strictly positive unit vector \(\alpha\in\ell^2(X)\). Define
\[
   w_{xy}=\min\{\alpha_x/\alpha_y,\alpha_y/\alpha_x\},
            \qquad w_{xx}=1,\qquad
   \pi(A)=\sum_{x\in A}\alpha_x^2 .
\]
Require one number \(\varepsilon>0\) for which
\[
   \sum_{x\in A,\ y\notin A,\ x\sim y}
               \min(\alpha_x^2,\alpha_y^2)
                 \ \ge\ \varepsilon\pi(A)(1-\pi(A))
                 \qquad(A\subset X\text{ finite}).              \tag{PU1}
\]
In particular this requirement involves only the graph and the unit masses. It may be used on a finite graph as well. No further stationary operator is needed.

**Lemma PU1.** Condition (PU1) gives a symmetric nonnegative contraction \(H\) fixing \(\alpha\), with positive semidefinite spectrum and a centered gap. Its off-diagonal support is the graph and its entries on every edge are \(c w_{xy}\) with \(c>0\) fixed. Conversely any symmetric entrywise nonnegative \(H\) fixing \(\alpha\) with a centered gap and edge support inside this graph implies (PU1). A fixed finite support enlargement preserves (PU1), with the same lower bound for the cuts. Also \(\alpha\) satisfies the exponential decay of (P1).

**Proof.** In probability coordinates use conductances \(c\min(\alpha_x^2,\alpha_y^2)\), \(c=1/(2D+2)\), and fill the remaining row masses by loops. The holding probabilities are at least \(1/2\). Thus the symmetric counting-coordinate operator \(H\) is nonnegative in both senses, and the stated entry formulas hold. The cut inequality extends to arbitrary sets by finite exhaustion and summability of conductances. For a nonnegative function \(g\) supported on a set of \(\pi\)-mass at most \(1/2\), integrate the cut bound over the superlevel sets of \(g^2\). Writing \(a_{xy}\) for the edge conductances gives
\[
    \frac{c\varepsilon}{2}\|g\|_{L^2(\pi)}^2
          \le \sum_{\{x,y\}}a_{xy}|g(x)^2-g(y)^2|
          \le
       \left(\sum_{\{x,y\}}a_{xy}(g(x)-g(y))^2\right)^{1/2}
                           \sqrt{2}\|g\|_{L^2(\pi)} .
\]
For an arbitrary real function subtract a median and apply the inequality to its positive and negative parts. The sum of their edge energies is at most the original one, and the squared distance from a median is at least the variance. This gives the claimed gap. For the converse, in counting coordinates \(H_{xy}\le w_{xy}\) by applying \(H\alpha=\alpha\) at both endpoints. Its Dirichlet inequality on indicators then gives (PU1). Lastly \(\|H^l-\alpha\alpha^*\|\le\theta^l\) for some \(0\le\theta<1\), and \(H^l(x,o)=0\) for \(d_X(x,o)>l\). This gives exponential decay at any root \(o\). A singleton graph is immediate. \(\square\)

Consequently in [PJ §6](lead_pure.md) one may replace the unknown \(H\) and its powered majorant by (PU1) and the weights \(w_{xy}\) on the permitted edges, including unit weights on loops. Necessity follows by taking the fixed power graph of the original support needed by its interpolation lemma. Every entry of \(\sum_{j=0}^l H^j\) is at most \((l+1)w_{xy}\). Sufficiency uses the canonical \(H\) of PU1, since \(I+H\) controls \(w\) on every permitted entry.

## 3. The exact pure endpoint with no auxiliary matrix variables

Use arbitrary finite numbers of pure slots over each vertex of \(X\), bounded by a common \(K\). Write \(x(i)\) for the vertex of slot \(i\). The rows \(v_i\) form a Parseval family in the reached space and each is supported on one energy \(\lambda_i\). A zero row may receive any label. Set
\[
             \alpha_x^2=\sum_{i:x(i)=x}|\langle v_i,1\rangle|^2 .
\]
Require strict positivity on all vertices and (PU1). Allow an ordered pair \(i,j\) whenever their base vertices are equal or adjacent, including all diagonals. Set \(w_{ij}=w_{x(i)x(j)}\). For a real array \(u_{ij}\), write
\[
          {\cal S}_w(u)=\sum_i |u_{ii}|+
                  \sum_{i<j\ {\rm allowed}} w_{ij}|u_{ij}+u_{ji}|
\]
using an arbitrary enumeration. For each observed letter \(p\) and all finite-support lists of vectors \(\xi_i,\eta_i\in\mathcal H\), require for some finite integer \(C\ge1\)
\[
\begin{split}
 \left|\sum_i\langle \xi_i,A_p v_i\rangle\right|
 \le C\bigg(&\sum_{i,j\ {\rm allowed}}w_{ij}e^{C\lambda_i}
       |\langle\xi_i,v_j\rangle+\langle\eta_j,v_i\rangle|\\
            &+{\cal S}_w\big((\langle\eta_i,v_j\rangle)_{ij}\big)\bigg).
\end{split}                                                        \tag{PU2}
\]

**Theorem PU2.** Under the gap condition (P3) of PP, the existence of this data is necessary and sufficient for a comparison at the very integer \(n\) in the freely chosen high-rank problem. For sufficiency the gap condition is unnecessary. There is no auxiliary signed operator, heat parameter, stationary step or complementary spectral estimate in this test. The only numerical unknowns beyond the geometry, integer bounds and cut constant are the pure frame vectors. For fixed such data (PU2) is an exhaustion by finite scalar tests, using only finite energy coordinates of the test vectors by density.

**Proof of the linear equivalence.** Let \(Q\) have rows \(v_i\). Apply Hahn–Banach to the image of the test list under the linear functionals inside the two outer sums of absolute values, with the indicated factors as weights in \(\ell^1\). The left functional on that image is well-defined by (PU2), and extending it gives independent bounded coefficients on the first sum and on the unordered second sum. Equivalently there are matrices \(T_p,B_p\) with the common permitted support, satisfying
\[
 \begin{split}
    T_pQ&=QA_p,\quad T_p^* Q=B_p Q,\quad B_p^*=B_p,\\
    |T_p(i,j)|&\le C e^{C\lambda_i}w_{ij},\qquad
                         |B_p(i,j)|\le C w_{ij}.
 \end{split}                                                     \tag{PU3}
\]
The sign of the second sum's coefficients is chosen to represent \(-B_p\). All equations use finite rows, allowing \(T_p\) to be unbounded. Conversely (PU3) tested against the lists gives (PU2). These arguments require neither closedness of the test image nor a lower bound on the weight of a nonzero edge.

**Necessity.** Apply the stacking argument of PP to an actual comparison at one of its times, using the uniform energy-row bound from the full list. Use its actual bounded observed diagonal marks, so no alphabet reduction is needed here. Choose the graph of the selected step and take a fixed large power. By PU1 it obeys (PU1). For the spectral selectors of (P5), the entrywise bound in DI1, augmented by the two outside powers of the selected step from (F4), gives
\[
                |Z_\lambda(x,y)|\le C e^{C\lambda} w_{xy}.
\]
Indeed each power of the symmetric nonnegative step fixes \(\alpha\) and is bounded entrywise by \(w\). Stack by occupied energies of each row, one coordinate per such energy. The old stationary amplitude is unchanged in the new squared aggregate at every vertex, by the unit energy. The formulas \(T_p=R D_p E^*, B_p=E D_p E^*\) now satisfy (PU3) with the indicated local weights.

**Sufficiency.** Form \(J',W,D'_p\) as in Section 3 of PP. Let \(H\) be the canonical matrix of PU1 on the base vertices. In the pure slot space put \(P_0=\operatorname{diag}(\mathbf1_{\lambda_i=0})\) and \(q=Q1\). Lift \(H\) by the isometry whose column at \(x\) is the restriction of \(q/\alpha_x\) to slots over \(x\). Denote the lift by \(B\), setting it to zero on the complementary directions. Thus \(Bq=q\), \(B=P_0 B P_0\), and its norm off \(q\) is less than one. Its entries can have signs. Their absolute values are bounded by \(w_{ij}\).

For fixed large \(N,\tau\) put
\[
 S=W^*B^N W+
        W^*(I-P_0)\operatorname{diag}(e^{-\tau\lambda_i})W .
                                                                  \tag{PU4}
\]
Because \(P_0 W\) has uniformly bounded entries and degree, the first summand is bounded. The second tends to zero in norm by splitting the heat in half and using the positive first nonzero reached energy. Let \(\widetilde\alpha=J'1\). We have \(W^*q=\widetilde\alpha\) by (PU3), \(WJ'=Q\) and \(WD'_p J'=QA_p\). Moreover \(P_0Q=Q\Pi_0\). These identities give
\[
        SJ'=J'e^{-\tau L},\qquad SD'_pJ'=J'e^{-\tau L}A_p .
\]
On \(\widetilde\alpha^\perp\), the first summand has norm at most
\(\|P_0 W\|^2\|B|_{q^\perp}\|^N\), since \(P_0W\) takes this orthogonal complement to \(q^\perp\). Thus the centered norm is below one for large fixed \(N,\tau\).

Every allowed product of a fixed number of weighted matrices satisfies an entrywise bound by a fixed constant times the endpoint weight on its power graph. Indeed along any path the product of its weights is at most both ratios of the endpoint amplitudes, by telescoping each orientation. There are uniformly boundedly many terms. Apply this to \(P_0 W\), the heat-weighted nonconstant part of \(W\), and the matrices \(B,D'_p\). Now rotate independently within each vertex of the enlarged slot space, sending its \(\widetilde\alpha\)-fragment to equal positive entries. Each new entry is comparable to \(\alpha_x\) since the slot counts are uniformly bounded. The entrywise weight bounds persist, so the signed absolute row inequalities of F hold. There are still boundedly many occupied energies per row. All slots may be placed in the original \(n\) dimensions by fixed dilation and distinct small offsets. This gives F, including the compression equation by adjunction and injectivity. Hence the original comparison exists in the proposed dimension. \(\square\)


## 4. Removing the spectral spacing hypothesis with pure frame vectors

There is a way to retain pure frame variables at arbitrary gaps. It allows local signed assembly of value and derivative data. Two conditions on the chosen frame replace (P3). They are a local cancellation estimate in the energy variable, measured on **individual scalar edges**, and a linear equation for a finite list of auxiliary coefficients. The coefficients can also be eliminated by finite-dimensional duality in Section 6.

Use \(X,\pi,\alpha\) and the weights of PU1. At each vertex \(x\) give the nonzero spectral slots a finite index set \(S_x\) of at most \(K\) distinct energies and real vectors \(v_{x,\lambda}\in H_\lambda\) for \(\lambda\in S_x\). The following normalization is used:
\[
 \begin{split}
  &v_{x,0}=\alpha_x1,\qquad v_x=\sum_{\lambda\in S_x} v_{x,\lambda},\\
  &\sum_x v_{x,\lambda} v_{x,\lambda}^*=I_{H_\lambda},\qquad
       \sum_x v_{x,\lambda} v_{x,\mu}^*=0\quad(\lambda\ne\mu).
 \end{split}                                                       \tag{PU5}
\]
Missing slots count as zero. The sums define exactly the isometric analysis \(J\) with rows \(v_x\). Indeed bounded slot counts initially give a bounded map by Cauchy–Schwarz and the diagonal identities, and the cross identities give its isometry on a dense direct sum. The scalar marks \(d_p(x)\) are any uniformly bounded reals. They may alternatively be taken in the fixed finite alphabet of US after a bounded copy splitting. Set
\[
          F_x=(v_x,d_1(x)v_x,\ldots,d_b(x)v_x),\qquad
       L_{x,\lambda}=(v_{x,\lambda},A_1v_{x,\lambda},
                                     \ldots,A_bv_{x,\lambda}).
\]
Choose a fixed integer \(l\) and take as edges the unordered pairs of distance at most \(l\) in \(X\), including loops. At an edge \(a=\{x,y\}\) allow the energy set
\[
              U_a=\bigcup_{d_X(z,\{x,y\})\le l} S_z .
\]
The size of \(U_a\) is uniformly bounded independently of the edge. Give it a real coefficient pair \((c_{a,\lambda},b_{a,\lambda})\) per allowed energy. Missing coefficients are zero. Require
\[
 \begin{split}
       \sum_y c_{\{x,y\},\lambda}F_y&=L_{x,\lambda},\\
       \sum_y b_{\{x,y\},\lambda}F_y&=0
 \end{split}                                                       \tag{PU6}
\]
for all vertices and all labels incident in this system. All sums here are finite. A fixed split at integers can destroy cancellation for two very close levels straddling an integer. Use disjoint groups chosen separately for each edge instead.

At each edge use its ordered list of distinct energies. Start a new group after every gap larger than one, and no other gap. Thus groups \(G\) have uniformly bounded diameters, are separated by gaps \(>1\), and each has a first energy \(\lambda_G\). Let \(D_*\) be a uniform upper bound on \(\#U_a\). For some fixed integer \(c>0\) impose
\[
\left|
 \sum_{\lambda\in G}
     \left[c_{a,\lambda}(\lambda-\lambda_G)^j+
          j b_{a,\lambda}(\lambda-\lambda_G)^{j-1}\right]
\right|
       \le C e^{c\lambda_G} w_{xy}
                 \quad (0\le j<2\#G).                            \tag{PU7}
\]
At \(j=0\) the \(b\) term is zero, and \(0^0=1\) in a polynomial evaluation. These are finite lists of scalar inequalities at each edge. There is no bound on the individual coefficients prior to their cancellation in (PU7). No heat multiplier, time step, unknown operator norm or spatial mixing search occurs.

**Theorem PU3.** At arbitrary reached energy gaps, existence of the frame and mark data with (PU1), (PU5)–(PU7) on some \(n\)-placeable graph is necessary and sufficient for the high-rank comparison in dimension \(n\). In the unweighted version, omit (PU1), put \(w_{xy}=1\), allow signs and zeros in \(v_{x,0}\), and impose instead exponential decay of \(|\langle v_{x,0},1\rangle|\) in the distance to some root. The infimum of upper uniform growth exponents of graphs where the unweighted test passes is exactly \(\zeta\) of US. No multiplicity bound is imposed.

For finite maximum observation orders, the same tests apply with the changes in Section 7. In particular the pure-slot weighted test with local cancellation is an exact alternative to the global scalar inequalities in PJ. The use of first derivative coefficients is only in the auxiliary equations. No measurement of a derivative with respect to a heat time is requested.

## 5. Proof of PU3

**Necessity.** At an actual comparison take one step \(S\) in symmetric counting coordinates and the true bounded diagonal marks \(D_p\). Let \(J\) be its reached isometry and \(v_x=J^*e_x\). The finite spectral support and (PU5) follow by interpolation and isometry. Use the support graph of this step, with a fixed power enlargement if needed. Its lazy step has a centered gap, giving (PU1). For the unweighted claim take instead an arbitrary US test, including the signed symmetric \(S\) supplied by (US2). Only the estimates on absolute matrix entries will differ. Empty rows in this case may be handled by assigning a zero component at energy zero.

The formula [DI1–DI4](../equivalence_20261227b/degree_times_interval.md) supplies much more than an operator separately for each smooth \(f\). It supplies a **linear** map on functions, with values symmetric matrices of fixed propagation, whose \(xy\)-entry depends on only finitely many values \(f(z)\) and first derivatives \(f'(z)\) at occupied heat multipliers \(z\) near \(x,y\). Indeed each local \(q_x\) is the Hermite interpolation polynomial on the union of the occupied heat values of its neighbors and itself. Its coefficients depend linearly on precisely such data. The divided difference and finite polynomial remainder for \(K_{xy}\) in DI2 are linear in those polynomials. Multiplication by fixed powers of \(S\), endpoint transposition, summation and the symmetric averaging in DI4 preserve linearity. Since every power in the formula is bounded by a common integer depending only on degree and \(K\), enlarging the integer \(l\) once ensures that only the displayed \(U_a\)'s are involved. This applies also to the extra multiplication by \(S\) on the left and right in [F4](../dcet2/lead_frame.md). In case a row has no occupied values one may always include energy zero among its zero slots when computing its polynomial, so all these sets are nonempty.

For a compactly supported smooth function \(f\) of the energy, use the scalar input
\[
             z^{-2} f(-s^{-1}\log z)
\]
inside F4. The derivative order needed is some fixed \(m\), and the norm bound is at most a constant times the weighted seminorm of PJ for any fixed integer \(c>(m+2)s\). By the chain rule the resulting entry is exactly
\[
     \sum_{\lambda\in U_a}
                  (c_{a,\lambda} f(\lambda)
                         +b_{a,\lambda}f'(\lambda)) .              \tag{PU8}
\]
In the weighted case its absolute value is bounded by the seminorm times \(C w_{xy}\), since absolute powers of the original symmetric positive-entry step obey the ratio bound of Section 2. In the unweighted case the same estimate uses a fixed constant from the finite degree and bounded entries of \(S\). Coefficients may be large at a cluster of close levels. Symmetry is preserved in (PU8) by using one common edge set \(U_a\). Testing F4 at a fixed vertex and prescribing arbitrary values and first derivatives on the union of its incident edge sets via smooth bump functions proves (PU6) term by term.

For (PU7) use a smooth function agreeing with \((u-\lambda_G)^j\) on the group and an open neighborhood, supported on the interval extending the group's convex hull by \(1/3\) at either end, restricted to the half-line. A fixed smooth transition on either shoulder suffices. The group diameter and \(j\) are bounded by \(D_*,2D_*\) respectively. Its seminorm is at most \(C e^{c\lambda_G}\) uniformly, and the other groups contribute zero. Thus (PU7) holds.

**Sufficiency.** Conversely define the symmetric matrix for a smooth \(f\) by (PU8) independently on each edge. For each group replace \(f\) by its Hermite polynomial of degree at most \(2\#G-1\) matching the value and first derivative at every node of the group. In powers of \(u-\lambda_G\) the coefficients have absolute values bounded by
\[
            C_{D_*}\max_{0\le j\le 2D_*}
                                \sup_{u\in\operatorname{conv}G}|f^{(j)}(u)|.
\]
Indeed Newton interpolation with all nodes doubled bounds divided differences by the corresponding derivative supremum over the hull divided by a factorial. This also holds at repeated nodes by continuity. The Newton products expanded around the first node have coefficients bounded only in terms of the diameter and degree bounds, hence uniformly. A single node uses just its value and derivative. Summing (PU7) over the polynomial coefficients and then the at most \(D_*\) groups proves the uniform estimate
\[
              |S_f(x,y)|\le C' w_{xy}
              \max_{0\le j\le2D_*}\sup_{u\ge0} e^{cu}|f^{(j)}(u)|.
\]
The identities (PU6) give \(S_f J=Jf(L)\) and \(S_f D_pJ=J f(L)A_p\). Thus (P6) holds with a fixed derivative order \(2D_*\). Section 2 of this note and PJ Section 6 prove weighted sufficiency at the specified integer. The unweighted construction gives the US test directly by taking \(f(u)=e^{-(c+1)u}\). Neither argument requires a limit in the underlying separation. Both necessity and sufficiency keep the exponent, since fixed powers and bounded copies of a graph preserve the upper uniform growth exponent. This proves PU3.


## 6. Eliminating the edge coefficients

The linear matrix search in (PU6) can be eliminated while keeping the local, finite character of (PU7). At a group \(G\) the \(2\#G\) displayed polynomial moments are an invertible linear transform of its pairs of coefficients. This is exactly the transpose of the Hermite evaluation map in the basis \(1,(u-\lambda_G),\ldots,(u-\lambda_G)^{2\#G-1}\). The evaluation map is invertible because a polynomial in its kernel would vanish to order two on every node, which exceeds its degree. Denote the inverse moment transform by \(R_{a,G}\). Write the moment vector as \(e^{c\lambda_G}w_{xy} t_{a,G}\) with \(\|t_{a,G}\|_\infty\le C\).

Take any finitely supported tests \(\xi_{x,\lambda},\eta_{x,\lambda}\in\mathcal H^{b+1}\) indexed by vertex and by the union of allowed labels on its incident edges. Define \(\ell_{a,G}\) as the vector of pairs, for \(\lambda\in G\), with entries
\[
 \begin{split}
     &\langle\xi_{x,\lambda},F_y\rangle+
                          \mathbf1_{x\ne y}\langle\xi_{y,\lambda},F_x\rangle,\\
     &\langle\eta_{x,\lambda},F_y\rangle+
                          \mathbf1_{x\ne y}\langle\eta_{y,\lambda},F_x\rangle.
 \end{split}
\]
Outside their indexing sets the tests are zero. Conditions (PU6)–(PU7) are equivalent to the single family
\[
      \left|\sum_{x,\lambda}\langle\xi_{x,\lambda},L_{x,\lambda}\rangle\right|
          \le C\sum_{a,G} e^{c\lambda_G}w_{xy}
                                     \|R_{a,G}^\top\ell_{a,G}\|_1 . \tag{PU9}
\]
Necessity is immediate. For sufficiency the functional on the linear image of the test lists is bounded in the indicated \(\ell^1\) norm. Hahn–Banach extension gives the coefficient vectors \(t_{a,G}\), bounded by \(C\). Every edge has boundedly many entries and every finite test has only finitely many contributions. This proves the converse without having to construct a single scalar extension interpolating all the energy values in a large test.

The test is also a direct product of finite feasibility problems in a monotone sense. At fixed graph, labels, vectors and constants, impose the vector equations on any finite list of vertices, testing the output against finitely many energy coordinates. Include all incident edge moments as bounded scalar variables. These are finite linear systems inside fixed boxes. If each finite system is feasible, joint feasibility follows by the finite intersection property in the product of those boxes. One can use a countable dense set of energy coordinates by taking an orthonormal basis. Thus close energy gaps never require a uniform interpolation condition number. They enter only the explicit Hermite matrices and the local cancellations.

## 7. Finite observation depths

Let \(N=2j\) or \(2j+1\), \(j\ge2\), with reached spaces \(W=W_j,\ W_-=W_{j-1}\) of [F](../dcet2/lead_frame.md), and \(A_p=\Pi_W M_p|_W\). Write \(P_-\) for the orthogonal projection of \(W\) onto \(W_-\). For either parity use \(W\) for the isometry and replace the test space \(\mathcal H^{b+1}\) by \(W\oplus W_-^b\). The modified rows are
\[
 \begin{split}
      F_x&=(v_x,(d_p(x)P_-v_x)_p),\\
      L_{x,\lambda}&=(v_{x,\lambda},(P_- A_p v_{x,\lambda})_p).
 \end{split}
\]
At odd order impose in addition
\[
                     J^*D_pJ=A_p,\qquad D_p(x,x)=d_p(x).         \tag{PU10}
\]
The weighted version of PU3 with these changes is equivalent to the free high-rank comparison in the specified dimension, simultaneously for every such \(N\).

Indeed necessity is unchanged, since the second F4 identity holds on \(W_-\) and the compression holds at odd order. Sufficiency yields as before the unit lift and nonconstant lift at a late step, with the second column relation on \(W_-\). Inserting the mixing power between the two unit lifts requires only that the rightmost one send the tested columns into the constant line, which still holds. The other columns are unchanged. The compression imposed separately at odd order is retained. Apply F at that depth. This proof also works in the mixed scalar form of PJ after making exactly the same changes to the test vectors and adding (PU10).

For the unweighted formulation at finite depths replace the centered multiplier tests \(G_x\) of [US](unbounded_signed.md) by \((T v_x,(P_- A_p T v_x)_p)\), with the same \(F_x\) as above. For odd depth impose (PU10). The finite alphabet splitting, replication and local rotations preserve the unrestricted compression \(J^*D_pJ\), by isometric embedding and the compression identity for the alphabet. The signed interpolation and the gap repair of US require the propagated identity only for the designated inputs in \(W_-\). Thus exactly the argument of US gives the corresponding infimum criterion at each finite depth, using no gap hypothesis. The lower bound \(q+1\) of US concerns all orders and is not transferred to finite depths.

## 8. A strictly local version of the spectral gap hypothesis

The uniform gap hypothesis (P3) in PP is sufficient for (P5) on all rows. Its actual use is more local. In the mixed-frame test just established one may instead require, for the chosen edge sets \(U_a\),
\[
    \lambda\ne\mu\in U_a\quad\Longrightarrow\quad
          |\lambda-\mu|\ge c_0 e^{-C_0\min(\lambda,\mu)} .         \tag{PU11}
\]
There is no condition on energy pairs that never meet on one tested edge. Under (PU11) the same weighted pure criterion (PU2) is necessary from such a mixed witness. In detail the individual value coefficients of (PU8) obey
\[
               |c_{a,\lambda}|\le C' e^{C'\lambda} w_{xy}.
\]
Take a smooth bump at \(\lambda\) of radius half the minimum of one and the distances to the other labels of that edge, equal to one near \(\lambda\), and use the seminorm bound in Section 5. The derivative contributions at that edge vanish. By (PU6) the symmetric matrix of all these coefficients at a given \(\lambda\) is a selector with exactly (P5), including the second identity on the tested input space. Stacking as in Section 1 now proves (PU3) in the sense of the matrix display in Section 3. This last stacking gives the pure criterion at all orders. At finite orders the second matrix equation \(T_pQ=QA_p\) must be restricted to \(W_-\) and the separate compression \(Q^* B_p Q=A_p\) imposed when required. For that finite-order claim the old compression after stacking is \(J^* D_p J\), obtained from \(E^*Q=J\). Sufficiency by the weighted construction of Section 3 is unchanged.

The hypotheses (PU11) and (P3) are distinct. A collection of isolated pairs of levels can have arbitrarily small spacing while different pair members never occur on the same local list. The necessary condition on this particular witness is then much easier to verify. No assertion is made that (PU11) can always be achieved at unchanged dimension.



## 9. Eliminating every derivative variable, including at arbitrarily small gaps

One can dispense even with the derivative coefficients in (PU6)–(PU7) by allowing a bounded number of extra energy indices on each edge. The extra indices need not be used at either endpoint of the edge. This leads to an exact test with one symmetric matrix per energy and a finite list of scalar moment inequalities per edge.

**Theorem PU4.** In the tests of Sections 4–7 keep the same pure frame, masses, marks, cut or unweighted conditions and finite graph power. On each edge \(a=\{x,y\}\) choose any finite set \(U'_a\) of reached energy numbers such that \(S_x\cup S_y\subset U'_a\) and \(\sup_a |U'_a|<\infty\). These sets are auxiliary choices. No locality relation beyond this requirement is imposed. One may take them to contain the old \(U_a\)'s as well. The only matrix variables now required are symmetric scalar edge coefficients \(c'_{a,\lambda}\) for \(\lambda\in U'_a\). Use zero elsewhere. Require
\[
         \sum_y c'_{\{x,y\},\lambda}F_y=L_{x,\lambda}.          \tag{PU12}
\]
For groups \(G\) of the **enlarged** \(U'_a\) formed by cutting at gaps larger than one, impose
\[
   \left|\sum_{\lambda\in G}c'_{a,\lambda}
                             (\lambda-\lambda_G)^j\right|
         \le C e^{c\lambda_G}w_{xy},\qquad 0\le j<\#G.             \tag{PU13}
\]
This gives exactly the same weighted and unweighted existence conclusions as PU3, including the finite-order version of Section 7. One may eliminate \(c'\) by (PU9) with ordinary Vandermonde matrices in place of Hermite matrices, omitting all the \(\eta\)-tests. No uniform lower bound on any energy gap is needed.

**Necessity.** Begin with (PU6)–(PU7). They supply the symmetric linear lift (PU8) with operator-entry bound
\[
  |S_f(x,y)|\le C w_{xy}\|f\|_{m,c},\qquad
  \|f\|_{m,c}=\max_{0\le i\le m}\sup_{u\ge0}e^{cu}|f^{(i)}(u)|
\]
for one fixed positive \(m\). We construct a common modification of \(f\) on the half-line that keeps its values on the entire spectrum and prescribes its derivatives at each energy by a linear combination of only boundedly many energy **values**. It is essential here to use the same modification at every edge, so the null equations for the derivatives in (PU6) continue to cancel.

Use the interpolation extension of [PJ, Section 5](lead_pure.md) on the entire reached spectrum. Each interval \([j-1,j+1]\cap[0,\infty)\) meets only finitely many distinct levels by compactness of the heat. Choose its local stencils and cutoffs once, independently of the function. Interpolate by the node polynomials of degree at most \(m-1\) and patch, then use the fixed smooth partition of unity over the intervals. If \(f\) has compact support only finitely many of these local interpolants can be nonzero. The output \(Ef\) is smooth and compactly supported, and
\[
            (Ef)(\lambda)=f(\lambda),\qquad
                       \|Ef\|_{m,c}\le C_{m,c}\|f\|_{m,c}.
\]
Indeed ordinary divided differences on each interval obey the local bound used in PJ by the derivative supremum. The proof of PJ shows these estimates are uniform in the number and spacing of nodes. At a node the interpolant of a single interval agrees with its fixed node polynomial on a neighborhood inside that interval. Differentiation of the partition of unity therefore gives fixed real coefficients \(d_{\lambda\mu}\) such that
\[
        (Ef)'(\lambda)=\sum_{\mu\in D_\lambda}d_{\lambda\mu} f(\mu),
        \qquad \#D_\lambda\le 3m,\qquad |\mu-\lambda|\le2 .
\]
If an interval boundary equals a node, both one-sided statements used by the partition are sufficient. The cutoff has all derivatives zero at any boundary abutting the exterior of its support inside the positive half-line. At zero use right derivatives. Each interval with nonzero contribution at the node uses one stencil of size at most \(m\). The value term due to a differentiated cutoff is already part of that stencil. The coefficients may be large, but their weighted cancellation has just been proved without using their individual sizes.

Use now \(S_{Ef}\) in place of \(S_f\) and substitute this derivative formula on each edge. Enlarge its energy list to
\[
                         U'_a=U_a\ \cup\
                            \bigcup_{\lambda\in U_a}D_\lambda.
\]
The new coefficients are the old value coefficients plus the derivative coefficients times the fixed \(d_{\lambda\mu}\), summed over \(\lambda\) on the edge. Their action on the tested columns is unchanged since (PU6) annihilates every one of the derivative coefficients **as a matrix on those columns**. Equivalently, \(E\) preserves \(f\) on every input energy, so the action of \(S_{Ef}\) is prescribed by exactly \(L_{x,\lambda}\). Testing arbitrary scalar assignments at the finitely many labels incident to \(x\) gives (PU12). The pointwise bound on \(S_{Ef}\) and the single-group monomial cutoffs of Section 5 give (PU13), now using the enlarged list and degrees through \(\#G-1\).

**Sufficiency.** For each compactly supported smooth \(f\) set
\[
                 S_f(x,y)=\sum_{\lambda\in U'_a}
                                        c'_{a,\lambda} f(\lambda).
\]
On a group \(G\) use the ordinary Newton interpolant of \(f\), of degree at most \(\#G-1\). Its coefficients in the centered monomial basis are bounded by a fixed constant times the supremum of its data function's derivatives through degree \(\#G-1\) on the convex hull, as in Section 5. Thus the moment bounds (PU13) imply the uniform weighted estimate with \(m=\sup_a |U'_a|\). By (PU12) we have the exact dual equations (P6), in the weighted or unweighted versions as appropriate. The previous sufficiency arguments apply unchanged. The ordinary Vandermonde transform is invertible on each group, so the elimination by duality is precisely the argument of Section 6. This proves PU4.

**Choice-free local lists.** In the necessary construction one may replace the discretionary \(U'_a\)'s by the sets obtained from the deterministic stencil rule above, with a single unknown integer parameter \(m\) in addition to the graph power and number of pure coordinates per site. Take \(m\) sufficiently large for the seminorm of the initial lift. In the sufficient direction any larger lists are harmless as long as each has a common finite size bound. All spectral locations in a stencil are known from the record. Their numerical use is limited to ordering, nearby gaps and finitely many real polynomial moments.


## 10. A finite family of convex inequalities per finite graph patch

Here is an alternative to (PU9) for the final test. It clarifies why the one-matrix-per-energy formulation is stronger than the existence of separate bounded selectors with degree-dependent constants. For a fixed finite list of base vertices \(\mathcal B\), let \(A\) be the set of its incident edges. Denote by \(U(x)\) the union of \(U'_a\) over edges at \(x\). All data at this stage are fixed except the scalar coefficients of (PU12). Write
\[
       \mathcal K=\operatorname{span}\left\{F_y, L_{x,\lambda}:
            x\in\mathcal B,\ y\sim_l x,\ \lambda\in U(x)\right\}.
\]
Here \(y\sim_l x\) includes \(x=y\) and the chosen graph power. This space is finite dimensional even when the original multiplications have infinite spectral images. Form its Gram matrix by the reached operations. In taking the action on all the vectors of \(\mathcal K\), write a test as a real linear combination of this displayed list, retaining dependencies if desired. Let \(q\) denote all these real coefficients.

Let \(h(q)=\sum_{x,\lambda}\langle\xi_{x,\lambda},L_{x,\lambda}\rangle\) and let \(M q\) be the finite vector of **weighted** transformed edge evaluations on the right of (PU9), using the ordinary matrices and no derivative tests. The condition is
\[
                           |h(q)|\le C \|M q\|_1
                                  \quad(\text{all real }q).
\]
There are two finite checks. First \(h\) must vanish on \(\ker M\). Then evaluate \(h\) on the finite vertex list of \(\operatorname{im} M\cap\{v:\|v\|_1\le1\}\), a compact polytope. The zero-dimensional case is covered by the kernel test. These checks use the same constant \(C\) on every finite patch. The vector correspondences are via the finite Gram matrix only. If one wants tests involving just finitely many individual energy entries as in PJ, instead use successively larger finite spectral test subspaces and all their finite coefficient checks. Density passes the inequality to \(\mathcal K\) without changing \(C\). Either approach is equivalent by the finite intersection proof of Section 6.

All results in Sections 2–10 are at fixed positive separation. They decide existence through a finite or countably infinite collection of tests on a common frame. They do not provide a finite algorithm for choosing that frame.



## 11. Removing even the mark variables at the exact endpoint

In the weighted PU4 test one may prescribe
\[
              d_p(x)=\frac{\langle v_{x,\lambda_p},f_p\rangle}
                                      {\alpha_x},                 \tag{PU14}
\]
where \(\lambda_p\) is the energy of the letter \(f_p\) and the numerator is zero when that slot is absent. Require only uniform boundedness of these computed ratios. Alternatively retain the independent finite alphabet as above. For (PU14), necessity uses the original comparison itself with no alphabet splitting. Its exact complete-band isometry is the restriction of the reached isometry at every tested depth. Hence \(J f_p\) in counting coordinates is precisely \(\alpha_x d_p(x)\), and (PU14) holds. Sufficiency of PU4 allows arbitrary bounded marks, so remains valid. This choice reduces the search at a fixed integer to the graph, the pure vectors and integer bounds. The positive weights, cut test, ordinary polynomial edge inequalities and all marked columns are then read from those vectors. In the unweighted infimum problem the directed ratios can be undefined, so we retain the independent alphabet there.

One can also replace the cross-frame condition in the list of normalizations by a family of finite inequalities. With independent energy frames as in the diagonal part of (PU5), for each distinct pair of levels \(\lambda,\mu\), the cross equation is a finite matrix identity between two finite-dimensional spaces. Its entries are absolutely summable by Cauchy–Schwarz. Testing these identically vanishing entries by increasing finite vertex subsums with a prescribed tolerance tending to zero is valid if the tolerance is chosen to majorize the true tail. For example for \(v\in H_\lambda,w\in H_\mu\) the bound
\[
 \left|\sum_{x\in B}\langle v,v_{x,\lambda}\rangle
                              \langle v_{x,\mu},w\rangle\right|^2
 \le
 \left(\|v\|^2-\sum_{x\in B}|\langle v,v_{x,\lambda}\rangle|^2\right)
 \left(\|w\|^2-\sum_{x\in B}|\langle v_{x,\mu},w\rangle|^2\right)
\]
for every finite initial vertex set \(B\), with \(v,w\) from fixed orthonormal bases, is equivalent to the cross identity. Necessity follows by moving the partial sum to its omitted tail, and sufficiency by exhaustion and the two diagonal frame assumptions. This is a finite comparison of actual frame entries, with no unknown tail rate. The same test using squared compression errors and the squared uniform mark bound times the two tails handles (PU10), with the target matrix entry subtracted on the left and with the diagonal pairs included there. The diagonal frame identities themselves are still required.



## 12. All orders require no frame or moment normalizations

There is a further simplification at all orders. The diagonal and cross-frame equations in (PU5) are both automatic. No squared-summability test is needed on **any** nonconstant spectral column.

**Theorem PU5.** Use (PU12)–(PU13) of Section 9, equivalently their ordinary Vandermonde dual of Section 6. For the exact integer test take the placed graph with (PU1), positive mass amplitudes \(\alpha_x\) of squared sum one, one finite set of at most \(K\) pure vectors \(v_{x,\lambda}\in H_\lambda\) at each vertex, one per listed energy, and \(v_{x,0}=\alpha_x1\). Use bounded marks as computed by (PU14), or the independent bounded finite alphabet. Impose no other normalization. This is necessary and sufficient for an all-order comparison in this dimension with some time list of higher rank. For the growth infimum use the unweighted convention and independent marks, retaining a nonzero square-summable unit column with (P1), normalized by one global scalar. This yields the same \(\zeta\) as before.

**Proof.** Write \(Jv\) for the sequence \(\langle v_x,v\rangle\) with \(v_x=\sum_\lambda v_{x,\lambda}\). A priori it need not belong to \(\ell^2\). The local polynomial argument of Section 9 yields a bounded symmetric operator \(S_\lambda\) for each fixed energy selector, using a smooth bump equal to one there and zero at the other reached energies. Its radius is bounded independently of \(\lambda\). Its norm can depend arbitrarily on \(\lambda\), and no such norms are used in the test. By (PU12), for every finite spectral vector \(v\) the exact pointwise equalities hold:
\[
          S_\lambda Jv=J\Pi_\lambda v,\qquad
           S_\lambda D_pJv=J\Pi_\lambda A_pv .                   \tag{PU15}
\]
These equalities use only finite sums at a vertex, even on a sequence with no prior norm bound. Since \(J1=\alpha\) is square summable, every iterated projected product applied to the unit has square-summable image by (PU15), boundedness of \(S_\lambda\) and boundedness of the marks. Those products span each individual reached energy space. Indeed their closed span contains the unit, reduces the spectral projections, and is invariant under the \(A_p\) by taking the orthogonal sum of their spectral projections. It thus contains all half words. Its algebraic span at a single level is already closed by finite dimensionality. Every finite spectral vector therefore has square-summable image.

For \(u\in H_\lambda,\ v\in H_\mu,\ \lambda\ne\mu\), symmetry of \(S_\lambda\) in (PU15) gives \(\langle Ju,Jv\rangle=0\). Let \(G_\lambda=(J|_{H_\lambda})^*(J|_{H_\lambda})\). For arbitrary \(\lambda,\mu\) and vectors from those two levels,
\[
\begin{split}
   \langle G_\lambda u,\Pi_\lambda A_p v\rangle
        &=\langle Ju,S_\lambda D_p Jv\rangle
          =\langle Ju,D_p Jv\rangle\\
        &=\langle S_\mu D_p Ju,Jv\rangle
          =\langle\Pi_\mu A_p u,G_\mu v\rangle .
\end{split}
\]
Thus \(G_\lambda\Pi_\lambda A_p|_{H_\mu}
=\Pi_\lambda A_p G_\mu|_{H_\mu}\). Since \(G_0=I\), the identity propagates along every projected product starting at the unit, and these span each \(H_\lambda\). Hence \(G_\lambda=I\) for every \(\lambda\). This proves all frame identities, extends \(J\) isometrically to the closed reached space and even proves \(J^*D_pJ=A_p\). The previous criterion now applies. This reasoning involves neither inverting a Gram matrix nor assuming the new frame spans its target. \(\square\)

The same propagation of *square summability* holds at finite orders by stopping after the prescribed number of observed multiplications. The orthogonality of different levels is also automatic. Identity propagation of \(G_\lambda\) then need not follow from (PU15) alone because the second equation is restricted to shorter halves. At odd finite order, however, the separately imposed full compression (PU10) restores it. In fact pairing \(Ju\), \(u\in H_\lambda\), with the second identity on each shorter \(v\) gives
\[
                  G_\lambda\Pi_\lambda A_pv=\Pi_\lambda A_pv .
\]
These shorter products with the unit among the allowed letters span \(H_\lambda\) at the prescribed depth. For the unit letter, (PU10) must not be read as silently imposing \(J^*J=I\) here. Instead obtain the shorter-space identity by induction from the nonconstant products and the normalized constant, since remaining unit letters can be omitted from projected words. Thus the Gram conclusion does not require a separate normalization at odd finite order when the nonconstant compressions have been tested.

For the all-order weighted criterion the unit normalization itself may be replaced by any strictly positive square-summable column. Divide every spectral vector by its norm as a column at zero, a single common scalar. Use normalized masses in the cut condition, or equivalently use its homogeneous version with right side \(\varepsilon\min(\pi(A),\pi(A^c))\) before normalization, allowing an adjusted fixed constant. Under the free exponential decay condition square summability is automatic by polynomial ball growth. Thus the all-order formulation is a family of local polynomial equations and inequalities together with a graph cut condition and an exponential bound on the unit. It contains no unknown time, no frame normalization at positive energy, no auxiliary operator spectrum and no quantitative eigenvalue-spacing hypothesis.




## 13. Even depth needs only the unforced Gram entries

For an even maximum order \(2j\), write \(H_\lambda^l=\Pi_\lambda W_l\) for \(l\le j\). Assume (PU12)–(PU13) with Section 7's restricted propagated equations and unit normalization. Then
\[
     \langle Ju,Jv\rangle=\langle u,v\rangle
                 \qquad(u\in H_\lambda^a,\ v\in H_\mu^b,\
                                              a+b\le j).          \tag{PU16}
\]
In fact the square-summability argument of Section 12 already applies to all levels reached through depth \(j\). For \(u\in H_\lambda^{j-1}\), \(v\in H_\mu^{j-1}\) one has
\[
     \langle J\Pi_\lambda A_p v,Ju\rangle
        =\langle D_p Jv,Ju\rangle
        =\langle Jv,J\Pi_\mu A_p u\rangle.
\]
Transfer letters from one side of a projected-word pair to the other until only the unit remains there. The total letter count is fixed throughout. Before each transfer both participating source lengths are at most \(j-1\). At the end different energies are orthogonal, the unit line has dimension one and its norm is correct. The same transfers are identities for the original symmetric multiplications. This gives (PU16).

Consequently to replace the full Gram normalization at even order it suffices to test at each energy just the pairs in the orthogonal increments \(H_\lambda^a\ominus H_\lambda^{a-1}\) and \(H_\lambda^b\ominus H_\lambda^{b-1}\) with \(a+b>j\). These unforced entries can be imposed with local partial-sum inequalities and an arbitrarily accurate sequence of lower tests for diagonal sums. For diagonal entries requiring norm one, the partial squared sums are bounded above by one and must eventually exceed \(1-1/k\) for each positive integer \(k\). Distinct columns with the tested norms can use the cross inequality in Section 11. This finite-depth refinement does not impose any assumption of bounded multiplicity.

## 14. The all-order test as an explicit local system

For convenience, at all orders the following is a standalone version of the endpoint test. Choose a connected graph with an \(n\)-placement, a root, a positive integer \(K\) and constants \(c,C>0\). One may enlarge them independently, using distinct constants in the different estimates.

1. At each vertex \(x\) specify at most \(K\) pure coordinates \(v_{x,\lambda}\in H_\lambda\), with \(v_{x,0}=\alpha_x1\) and \(0<\alpha_x\le Ce^{-c d_X(x,o)}\). Require the graph cut condition (PU1), after normalizing the squares to unit total. No conditions on the sum of squared norms of the other columns are needed. Use \(v_x=\sum_\lambda v_{x,\lambda}\) at that vertex.
2. Use the bounded marks (PU14) and the corresponding \(F_x=(v_x,(d_p(x)v_x)_p)\). Set \(L_{x,\lambda}=(v_{x,\lambda},(A_p v_{x,\lambda})_p)\).
3. On every edge of one fixed graph power, including loops, choose at most \(K'\) reached energies containing both endpoint lists. Give each such label a real symmetric edge coefficient. Impose (PU12) at the two endpoints and (PU13) on the groups of that edge, cut at gaps larger than one. These are uniformly bounded-size local data, with \(K'\) another common finite integer. To test the vector equations it suffices to take projections onto each individual energy, giving a countable set of finite matrix equations. Equivalently eliminate the scalar edge coefficients by Section 10.

Such a system exists if and only if the original all-order record has an exact positive-spacing comparison at the proposed dimension for some list of rank greater than that dimension. Necessity follows by Section 5 and the derivative-free interpolation of Section 9 applied at an actual comparison, and the decay follows by the lazy spectral gap. In the other direction, after a common normalization of every vector at every energy, Section 12 forces the entire isometry and the other signed identities. Sections 2, 5 and 9 and [F](../dcet2/lead_frame.md) complete the stochastic realization. In particular this is an exact test at the critical integer even in the presence of arbitrarily close levels and arbitrary multiplicity.

A positive success here imposes no size relation between a site's distance and its assigned energies. It does not provide a model at an arbitrarily chosen early set of times. It gives the same necessary exclusions for any prescribed list whose rank exceeds the dimension, and suffices on a sufficiently late ray with a common jump cap on each compact subinterval. Thus the remaining issue for an early prescribed interval lies in positivity at that interval, separately from the local cancellation and normalization questions decided here.
