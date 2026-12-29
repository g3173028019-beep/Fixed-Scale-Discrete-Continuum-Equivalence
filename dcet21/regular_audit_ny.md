# RY. Audit of the volume examples and a single-step end theorem

**Verdict.** [NE](nil_ends.md) and [NY](nil_spectrum.md) pass. The uniform ball lower bounds hold at every center including the joining faces, the spine and the high cone boundaries. The exclusion for a regular map of the support into the carrier is stronger than a statement about models on the entire graph. The rank interval includes zero as the case of no nonconstant visible band. The positive cases are uniform on a prescribed compact positive interval. The negative cases in NY require the time hypotheses there. The subsequent [NB4](nil_single.md) strengthens the specific examples to a single positive time.

There is also a general one-step consequence. Theorem RY below excludes visible rank at least two on **every** thin exhaustion of NE2, even at one prescribed positive time, with no global growth bound. In particular the tree classification is single-time as well. This argument only uses an approximate identity of masses on finite cuts, and does not imply the exact signed NI transports for arbitrary carriers at one step.

## 1. The joined cubes

Use \(1\le k\le Q-1\). There are exactly \(2+(Q-k-1)+(k-1)=Q\) coordinates. The vacant \(\xi\)-list at \(k=Q-1\) and vacant \(z\)-list at \(k=1\) cause no change. Translating the \(a\)-coordinate of consecutive cubes by cumulative sums of \(4s+1\) makes every portal edge an ordinary lattice edge. Missing ambient edges do not affect the upper bound on ball sizes. A ball starting in \(C_s\) has at least \((1+\min(2s,\lfloor R/Q\rfloor))^Q\) vertices by choosing the longer side from the center in each coordinate. This is uniform for \(R\le100Qs\), after decreasing the constant. For \(R\ge100Qs\) a dyadic \(t\in[R/40,R/20]\) satisfies \(t>s\). Travel along the joining sequence at \(z=0\). The distance to the left origin of \(C_t\) is at most \(4Qs+5t<R/2\), by the dyadic sum of side lengths. The internal bound there with the remaining radius has order \(R^Q\). This works from the whole initial cube, including any portal. Disjoint Euclidean packing at positive separation gives \(e(Y)=Q\).

The graph has one end since every finite prefix of cubes has connected infinite complement and the prefixes exhaust. For a center in a fixed prefix, exiting the prefix through \(C_s\) requires crossing its \(a\)-length \(4s\) for large \(s\). The boundary has exactly \((4s+1)^{k-1}\) edges, since every allowable \(z\) gives exactly one edge to the next cube. On a one-ended graph the infinite component of this complement has full end mass. The lower power \(s^{d-1}\) in NE5 therefore excludes \(d>k\) for \(d\ge2\) in the stated NQ regimes.

The synchronized type trajectories in NY have the following endpoint and multiplicity checks.

* At the beginning of the dyadic scale \(t\), the coordinate center is \(2t\) or \(6t\) modulo \(8t\). The next center is obtained by movement of \(+2t\) or \(-2t\) respectively. The clipping of \(r(l)\) sends \(l=4s\) to the last cell. This keeps the first \(t=1\) centers at coordinate distance at most two from the starting point. The time ranges \(2t-2\le j<4t-2\) join exactly at the next initial center. The moving \(z\)-coordinates have the additional offset \(u_i\le j\). Reflection on the stated interval preserves the jump bound. At \(j=2s-2\) the center has \(2s+u_i\le4s-2\), so no reflection remains when the travel-to-exit formula starts.
* At the portal, the final clock \(3s-2\) on \(C_s\) is followed by \(3s-1\) on \(C_{2s}\). The old \(z\)-coordinate is \(u'\), within the allowed portal, and the new one differs in at most one coordinate by one. For the transit of earlier starting vertices across \(C_t\), the slope \(4t/(3t/2-1)\) lies in \((2,4]\) for dyadic \(t\ge2\), hence the integer clock is recovered from the transit coordinate and successive displacements are bounded. At \(s=1\) the first tick goes directly to the exit, whose distance is bounded by the diameter of this fixed cube. Unit sup-norm changes of the label cost at most \(k\) coordinate changes.
* In a merging scale, use \(0\le q<t\) for the first part and \(t\le q<2t\) for the second. The standing coordinate is a nonzero odd multiple of \(2t\) or \(4t\) respectively. It determines \(t\) separately for either hypothesis. For the moving coordinate the residue below \(4t\) determines the positive sign, and the residue above \(4t\) the negative sign, then the position in the relevant half of the scale. There are at most two possible clocks from merging. Each \(z_i\) leaves at most two choices of unfolded value, and for each at most two residues of the moving center modulo \(8t\). Each residue fixes the offset because \(0\le u_i<4t\). The final coordinate of the label is determined by the clock and the other offsets. Together with the exit, transit and zero cases this bounds the number of distinct labels by \(3+2\cdot4^{k-1}\), uniformly in the starting cubes. Repetition of the same label from many starting points does not count separately.

This proves precisely the hypothesis (NA1) of [NA](nil_positive.md). Its pushforward couplings use a common root distribution, and the positive floor of the root transition controls the normalized transfer entries via a fixed power. The overlap bound is independent of the observation time and of the carrier location.

## 2. The zero threshold and the spine

At height \(t\), distinct contributing addresses are at least the least dyadic power \(\ge t\) apart. Their horizontal radii are at most \(t/8\), so the cones are disjoint in the exhibited unit-edge placement. All ray vertices are at height zero. The count of the cone through any level \(s\) is \(\asymp_Q s^Q\) by summing its \((Q-1)\)-dimensional sections. At every ray vertex and every large radius \(R\), a positive multiple of a dyadic \(s\in[R/(16Q),R/(8Q)]\) is within distance \(s\) along the ray. The cone there reaches level \(s\), and all points through that level are within \(Qs\) of its attachment by moving up first. For a point in a cone at level \(t\), descending after moving horizontally to its center costs at most \(Qt\), settling the case \(t\le R/(2Q)\). Otherwise set \(m=\lfloor R/(1000Q^2)\rfloor\). At large \(R\) the narrowest section in \([t-m,t]\) has radius at least \(4m\). Moving each horizontal coordinate by at most \(m+\lceil m/8\rceil\) to leave margin \(m\) there is sufficient. The total cost to reach and fill the whole indicated subbox is at most \((Q-1)(3m+1)+m\le R\). This includes centers at the very tip and at the outermost horizontal coordinates of the top face. Uniform growth and exact dimension \(Q\) follow.

Each finite prefix of addresses with its attachments is finite, with connected complement. Hence there is one end. In the NQ regimes, a regular placement of the actual support gives the rank-one paths used in NY. The image of an infinite connected support with bounded point fibers must have unbounded addresses. Interpolating its edges therefore supplies starting points within distance \(J\) of every sufficiently large ray address. There is no surjectivity assumption on this image. For \(l=(4n+2)r\), \(r\) dyadic, the address interval of radius \(r\) misses multiples of \(4r\) and all attachment heights are at most \(2r\). The vertex count is bounded by
\[
          C_Q\sum_{s\le2r,\ s\ {\rm dyadic}}(1+2r/s)s^Q
                        \le C'_Q r^Q .
\]
Each location belongs to at most a fixed number of labels across **all** the chosen paths. This bounds exit time from the address interval by \(O(r^Q)\). Each crossing of a ray point at distance between \(r/2\) and \(3r/4\) is within \(J\) of a recorded vertex, inside the tested address interval for \(r>8J\), after time at least \(r/(4J)\). The address function is 1-Lipschitz. One recorded vertex is charged at most \(2J+1\) such addresses. Distinct center intervals at fixed scale are disjoint. Across a segment of length \(L\) they give \(\gtrsim L\) distinct charged vertices per scale for \(L\) sufficiently large relative to that scale. The bounded-width neighborhood of the segment has \(O(L)\) vertices. Distinct scales with disjoint time windows can be chosen in any finite number before \(L\) is chosen. This proves the contradiction even for support merely regularly mapped into the carrier.

At one step with no global transport reduction, NB3 supplies the needed local finite counts. To check the two different thresholds in NB4, the width-\(3r\) enlarged interval still misses multiples of \(4r\), furnishing a bound \(B(r)\) independent of the address index \(n\). The resulting exit time depends on \(r\) but remains finite. The fixed-width windows centered away from multiples of \(P\) have uniformly bounded total size, bounded cut and the required fixed interior margin. Their support bound \(B_*\) does not depend on \(r\). Good addresses have lower density at least one half in every sufficiently long interval by periodicity. Thus the exit count can use \(B(r)\) while the final charging argument uses \(B_*\). There is no uniform-in-\(r\) inference from \(B(r)\).

## 3. End weights and qualifications on the time regime

The rank-one criterion NE1 uses every carrier site in the root type. A quasi-isometry to \(Y\) transfers the trajectories by coarse inversion and bounded point fibers. From a regular map alone there are only starting points in its image, which is why the spine argument was needed. For nonamenable graphs the finite Hall inequalities hold by the fixed doubling of finite sets under enlargement. Iterating the first injection on the disjoint range of the second gives pairwise disjoint positive-time image sets.

At \(d\ge2\), for each finite cut \(E\), only labels within bounded distance of its edges can witness a change of \(\mu_p(E)\) across a neighboring pair, because all absolute transport sums converge. Removing these labels leaves one infinite lattice component. Every coordinate line through the remaining exceptional set meets a removed label, so the coordinate projections have size at most \(C b(E)\). The projection inequality and the exponent in (NE2) follow. Additivity on the Boolean algebra follows by taking an eventual common label for any finite set of cuts. For the tree-decomposition application, every attached branch outside a finite connected subtree meets the subtree through a single pair of adjacent bags. A crossing neighbor must occur in both bags on that edge by connectedness of its occurrence set. This bounds the cut of each complementary component, even if its own subtree is infinite.

In NE3 the entrywise comparison along a path of \(|p|_1\) increments costs a product of the quadratic exponentials in NI2, whose logarithm is \(O((1+|p|_1)^3)\). The root step has spectral gap and bounded jumps, giving the required exponential tail. Thus the choice \(|p|_1\le\eta R^{1/3}\) in NE4 beats the polynomial size of the label list by choosing \(\eta\) sufficiently small. For nonnegative transfers the same mass estimate at distances \(R-J|p|_1\) follows by composing actual probability couplings, yielding the larger linear-scale label list. NE5 uses a different fact. Lifting to all labels in the label ball gives strictly positive mass in \(K\), so at least one positive-end mass differs for each such label. Strictly positive here refers to the marginal **at the visited state**. No sign bound on individual transported entries is assumed. The total boundary exponent follows because the \(\ell^1\) norm dominates the \(\ell^{d/(d-1)}\) norm.

For the threshold question with \(Q\ge2\), one can therefore use all the original time conditions of NY. The ambient upper bound on possible thresholds follows from [Q](../dimensions_20261227/duality_max_quotients.md). On a graph with uniform growth \(O(R^Q)\), \(d>Q\) violates the site count already at one step and \(d=Q\) violates the reciprocal dyadic sum. Under NQ, all smaller positive visible ranks are admitted whenever one rank is admitted. The floor in the positive comparisons is common on each fixed compact interval. There is no claim of one floor over all positive times. The later [NB4](nil_single.md) uses a separate argument to give the same exclusions on the constructed examples already at a single prescribed step. One cannot infer NQ's signed transports in arbitrary growth from that local result.


## 4. A single-time obstruction even with arbitrarily many ends

**Theorem RY.** Let \(Y\) be an infinite connected bounded-degree graph admitting finite sets \(K_R\) containing its radius-\(R\) root balls, each complementary component of each \(K_R\) having at most \(b\) edges to the remainder of \(Y\), for one common \(b\). For every visible rank \(d\ge2\), an all-order comparison of any complete flat quotient band of that rank at **one** fixed positive time cannot have support regularly mapped into \(Y\). There is no growth or probability-floor hypothesis. Thus an infinite regular tree of degree at least three admits precisely rank one among positive visible ranks even at a single time, with the positive half available on every compact positive interval by NE1.

This strengthens NE2 outside the time regimes in which the global transport test has been proved necessary. The conclusion uses a normalized trace on packets of chamber frequencies. In contrast with (NE2), it does not require that individual label masses become exactly constant.

### 4.1. Finite-rank commutators on the ambient Fourier lattice

Use the reduced lattice and the detected Fourier combination \(f\) of [NQ](nil_quotient.md), and [Q3](../dimensions_20261227/duality_max_quotients.md) at the given one heat. Let \(J\) be the reached isometry in atomic counting coordinates, extended by zero on the orthogonal complement of the smooth reached space. Then \(J^*J=\Pi\), the reached projection in the ambient Fourier space. The smooth heat and each observed multiplication reduce this subspace. For any carrier cut \(E\) with at most \(b\) edges let \(C_E\) be the diagonal projection on the atomic preimage of \(E\). Put
\[
                    R_E=J^* C_E J,\qquad 0\le R_E\le\Pi.
\]
For each fixed word \(A\) in the observed multipliers and positive heat powers with heat on both ends and a positive gap between letters, the commutator \([A,R_E]\) has rank bounded by a constant depending on the word and \(b\). The same is true of the heat itself. In fact \(JA=\widehat A J\) and \(JA^*=\widehat A^*J\) by the propagated Gram identities, since the leftmost heat after each multiplication kills the discrepancy. Thus \([A,R_E]=J^*[\widehat A,C_E]J\). Only a bounded number of vertices lie over the fixed-width neighborhood of the carrier boundary edges, by the common jump and multiplicity bounds of the location map. The bound applies separately to any fixed finite list of such words and their linear span, whose commutator ranges lie in a single space of uniformly bounded dimension.

Use the complex Laurent torus variables \(Z_i\), \(z(p)_i=e^{-2D(p,e_i)}\). The finite symmetry group \(G\) of Q acts on \(Z\) by Laurent monomials so that \(z(p)\mapsto z(gp)\). Choose finitely many invariant Laurent polynomials \(I_j\) separating all its orbits in \((\mathbb C^*)^d\). For instance take all coefficients in \(t,\lambda\) of
\[
               \prod_{g\in G}\left(t-\sum_i\lambda_i(gZ)_i\right).
\]
Factorization into monic linear factors recovers the unordered multiset of orbit points. Apply Q3 at one common sufficiently high fixed degree with the polynomial \(1\) and these invariants, adding a heat on the left of each combination if necessary. This gives a diagonal \(D_0\) and diagonals \(D_0 I_j\), all with the preceding finite-rank commutator bound. The nonzero set \(B_0\) of \(D_0\) contains every sufficiently deep frequency by Q3. It is \(G\)-invariant.

In the next argument finite rank means finite algebraic column rank of a matrix on the lattice, without a boundedness condition on its columns as vectors in Hilbert space. Multiplication on either side by a diagonal preserves the rank bound, as does multiplying by a finite sum of weighted shifts. For \(D_0^\#\) equal to the diagonal reciprocal on \(B_0\) and zero elsewhere, \([D_0^\#,R_E]\) has rank at most three times the bound for \([D_0,R_E]\). In the block \(B_0\times B_0\) it is \(-D_0^\#[D_0,R_E]D_0^\#\). In either mixed block it is obtained by multiplying the corresponding commutator block by \((D_0^\#)^2\) on the nonzero side. The last block vanishes. Consequently every one of
\[
             L_0=\mathbf1_{B_0},\qquad L_j=\mathbf1_{B_0} I_j
\]
has a uniformly finite-rank commutator with \(R_E\).

### 4.2. A finite-rank reduction to orbit blocks on generic columns

We prove the following useful inference. There is a nonzero Laurent polynomial \(D_E(Z)\) of bounded degree and a finite-dimensional space \(F_E\) of sequences of bounded dimension, with both bounds independent of \(E\) for the chosen \(b\). For every \(p\in B_0\) with \(D_E(z(p))\ne0\), the Fourier column \(R_E\chi_p\) has the form
\[
                R_E\chi_p=a_p+c_p,\qquad
           \operatorname{supp}a_p\subseteq Gp,\quad c_p\in F_E.    \tag{RY1}
\]
Here and below \(\chi_p\) denotes the standard frequency vector.

Let \(F\) be the span of all ranges of \([L_j,R_E]\), including \(j=0\). Its dimension is uniformly bounded. Let \(I_0=1\). For a column with \(p\in B_0\), the vectors \(v_j=(L_j-I_j(z(p)))R_E\chi_p\in F\) solve the simultaneous equations
\[
      (L_i-I_i(Z))v_j=(L_j-I_j(Z))v_i\quad\text{at }Z=z(p).       \tag{RY2}
\]
Use any bases in \(F\) and \(F+\sum_i L_i F\). These are finite matrices of uniformly bounded size over \(\mathbb C[Z_1^{\pm1},\ldots,Z_d^{\pm1}]\), with uniformly bounded exponents. Pick a nonzero full-rank minor over the rational function field, meaning a minor of size the generic rank. Use 1 for rank zero. Take its determinant for \(D_E\). Outside its zero set the nullspace is spanned by specializations of a fixed finite list of Laurent polynomial solutions \(v_j(Z)\), each of uniformly bounded degree and with coefficients in \(F\). Indeed solve on the pivot variables, choosing the independent free variables in turn and clearing the one common determinant. The other rows impose no new constraint, by the generic rank and polynomial identities.

Fix one such solution and one output lattice point \(x\). The Laurent polynomials \(L_j(x)-I_j(Z)\), including index zero, have no nonunit common factor. If \(x\notin B_0\), the zeroth factor is \(-1\). Otherwise their joint zero set is a single finite \(G\)-orbit. A nonunit common factor would have infinitely many torus zeros since \(d\ge2\). To see this, select a variable with at least two distinct powers, clear its lowest power, and fix the other \(d-1\) nonzero variables away from the zero sets of the first and last coefficients. There are infinitely many such choices, each giving a nonzero root in the selected variable. By (RY2), over the rational function field the list \(v_j(Z)(x)\) is a scalar multiple of the list \(L_j(x)-I_j(Z)\). The scalar \(\phi_x(Z)\) is a Laurent polynomial since a reduced denominator would divide every one of those factors. Its exponents are uniformly bounded. Indeed in any one variable the extreme exponents of nonzero Laurent products add, and both sides of
\[
                 v_j(Z)(x)=(L_j(x)-I_j(Z))\,\phi_x(Z)
\]
have the stated bounded degree on the input factors \(v_j,L_j-I_j\). Use any nonzero factor or take \(\phi_x=0\) for the zero solution at that row.

Taking each coefficient of \(\phi_x\) as a sequence in \(x\), for each of the finitely many polynomial solutions, gives \(F_E\) of uniformly bounded dimension. Specialize at \(z(p)\), use the scalar linear combination representing the column data, and subtract the resulting \(c_p\) from that column. The remainder is killed by every \(L_j-I_j(z(p))\), so is supported on the orbit of \(p\), since \(z\) is injective and \(B_0\) is invariant. This proves (RY1). We did not need the corrections to be in \(\ell^2\) for arbitrary choices of coefficients. For the actual columns they are, being differences from finitely supported sequences.

### 4.3. Most columns have the same scalar entry

Fix the exponent bound just obtained. In each chamber of NQ choose the \(d\) independent string directions \(w_i\) so that for every two distinct exponents \(\alpha,\beta\) in that bound
\[
                         D(w_i,\alpha-\beta)\ne0 .
\]
This is possible by avoiding finitely many hyperplanes inside the open chamber. On every line \(q+n w_i\), \(D_E(z(q+n w_i))\) is a nonzero combination of distinct positive real exponentials in \(n\). Taking a nonzero real or imaginary part and using the exponential zero count by Rolle induction shows it has at most \(L\) zeros there, for one fixed \(L\) independent of \(E,q,i\). Choose the starting depth and \(q_*\) as in NQ for this list of strings. All the points \(q(u)=q_*+\sum_i u_i w_i\), \(u\in\mathbb N_0^d\), lie in \(B_0\) and their projections under \(\Pi\) have a common positive norm \(\gamma\). Their group orbits are distinct. In fact a group element taking two points of the same chamber to one another preserves the strict ordering of the pairings with the members of \(S\). Its permutation of that ordered finite list must be the identity, so the element is the identity since \(S\) spans.

Join labels differing by \(1,\ldots,L+1\) along one coordinate. For each edge \(p=q(u)\), \(p'=q(u')\), the NQ operators and their compositions give an \(A\) in the linear span of a fixed finite list of two-sided positive-gap words satisfying
\[
                         A\chi_p=\chi_{p'},\qquad
                          A^*\chi_{p'}=\chi_p .
\]
The coefficients may depend on the edge and need no bounds. Every such \(A\) has output shifts in a fixed finite set \(D\). For both columns outside the exceptional zero set, \(Aa_p-a_{p'}\) lies in one fixed space of uniformly bounded dimension, by the commutator range bound and (RY1), adding the spans of \(F_E\) and its images by the finite word list. These vectors are supported in
\[
                            (Gp+D)\cup Gp'.
\]
Each frequency belongs to only boundedly many such sets over all edges, by finiteness of \(G,D\), injectivity of \(q(u)\) and bounded label valence. Each set itself has bounded cardinality. Thus only boundedly many of the vectors can be nonzero. Otherwise a greedy selection gives arbitrarily many nonzero vectors of disjoint supports in a space of fixed bounded dimension. Delete the endpoints of the exceptional edges, a set of at most \(L'\) labels, uniformly. Across every remaining edge,
\[
                           a_p(p)=a_{p'}(p')
\]
by the adjoint equation.

Let \(\Lambda_N=\{0,\ldots,N-1\}^d\). The remaining graph in this box has a connected component of cardinality at least \((1-C/N)N^d\) for a constant independent of \(E\). Indeed for two uniform independent box points take the coordinate-by-coordinate path between them. Each turning point is uniform and at most \(L/N\) of all points lie in the zero set. Every axis line used is uniform among \(N^{d-1}\) lines in its direction. The probability of encountering a line through one of the extra \(L'\) deletions is at most \(d L'/N^{d-1}\). If these events and the turning-point exceptions are avoided, every segment can be traversed by jumping over at most \(L\) missing points with the allowed hops. Thus a proportion \(1-O(1/N)\) of ordered pairs lies in common components. This forces one component of the indicated size. For large \(N\) the largest components at \(N\) and \(N+1\) intersect, by the same volume estimate. Their common scalar value is therefore a single \(\omega(E)\) independent of \(N\) beyond a uniform threshold.

### 4.4. Recovering the end obstruction from traces

On the coordinate subspace of that largest component, compression of \(R_E\) has the form \(\omega(E) I\) plus a matrix of uniformly bounded rank \(B\), by (RY1) and distinctness of orbits. Positivity and contractivity force \(0\le\omega(E)\le1\) when the component is larger than \(B\), and the trace on it is at least \((|\mathrm{component}|-B)\omega(E)\). The remaining diagonal entries of \(R_E\) are nonnegative. Thus, putting
\[
          t_N(E)=\frac1{N^d}\sum_{u\in\Lambda_N}
                     \langle\chi_{q(u)},R_E\chi_{q(u)}\rangle ,
\]
one has
\[
       t_N(E)\longrightarrow\omega(E),\qquad
                  t_N(E)\ge(1-C'/N)\omega(E)                      \tag{RY3}
\]
for every sufficiently large \(N\), uniformly in the lower bound over the cuts of size \(\le b\). For the limit use the upper trace bound from rank at most \(B\) and the \(O(N^{d-1})\) omitted diagonal terms. This argument uses real nonnegativity of the compressed operator, even though the algebra of the preceding reduction is complex.

For a fixed finite \(K\), \(t_N(K)\to0\) since the preimage of \(K\) is finite and the characters in the trace are distinct. On the entire carrier \(t_N(Y)=\gamma^2\). Thus for the finitely many components of \(Y\setminus K_R\),
\[
                        \sum_U\omega(U)=\gamma^2.
\]
Fix just one sufficiently large \(N\) with \(1-C'/N\ge1/2\). The lower bound in (RY3) gives \(t_N(Y\setminus K_R)\ge\gamma^2/2\) for every \(R\). But this is the average of finitely many tails of fixed \(\ell^2\) vectors \(J\chi_{q(u)}\) outside preimages of enlarging balls, so tends to zero. This contradiction proves RY. For a regular tree of degree at least three each component outside a ball has boundary one, and NE1 gives the rank-one comparison. \(\square\)

The argument gives the bound on a finite packet depending on \(b\). It does not supply an equality of individual diagonal entries at all but a uniformly bounded number of labels. The finite-rank corrections can change infinitely many individual entries. The trace lower bound in (RY3) is the feature that permits arbitrarily many ends.



## 5. Removing the exceptional zero set on an entire chamber

The finite-rank reduction in Section 4.2 can be propagated to **all** columns of the chosen chamber packet. In particular the area error \(O(1/N)\) in the lower trace bound (RY3) can be replaced by \(O(1/N^d)\), for fixed boundary cap \(b\).

For a column at a zero of the chosen minor, follow the first coordinate by \(1,\ldots,L+1\) steps until reaching a column \(p'\) outside its zero set. The operators \(A\) of Section 4.3 have the additional property
\[
                      A^*\chi_{g p'}\in\mathbb C\chi_{gp}
                                 \qquad(g\in G).
\]
Indeed the elementary filters in NQ select the same heat energy on each image of \(p'\) by \(g\). The candidate predecessor frequencies from the orbit point are the \(g\)-images of the original list, since \(gS=S\). Their energy separations persist by isometry. The coefficients of \(f\) at \(gs\) may differ from those at \(s\), but this only changes the scalar. Compose the elementary shifts to get the assertion. Now
\[
                  R_E\chi_p=A^*R_E\chi_{p'}+[R_E,A^*]\chi_{p'} .
\]
Use (RY1) on the right. Absorb all correction terms into one space obtained by adding the previous \(F_E\), the images under the fixed finite adjoint word list, and the corresponding commutator ranges. This increases the uniform dimension bound by only a constant depending on \(b\). We now have (RY1) at every packet column.

Consequently only finitely many ordinary nearest-neighbor edges of the whole orthant have unequal diagonal scalars, with number bounded by one constant independent of the cut \(E\). The proof is the same bounded-overlap independence count as in Section 4.3, now on all neighbors. Delete the endpoints of those edges. The unique infinite complementary component in the orthant carries a single scalar. The union of the deleted vertices and the remaining finite components has uniformly bounded cardinality by the projection argument of NE2 using one-sided coordinate rays. In detail, every coordinate line within the orthant through this exceptional union meets the deleted set, because otherwise the entire infinite line would lie in the infinite complementary component. This gives the same projection bound. Thus there is a scalar \(\omega(E)\) such that on the whole infinite packet
\[
 \operatorname{rank}\left(
       [\langle \chi_{q(u)},R_E\chi_{q(v)}\rangle]_{u,v\in\mathbb N_0^d}
                   -\omega(E)I\right)\le B_b                     \tag{RY4}
\]
for a fixed \(B_b\). The columns in distinct orbits have no cross-packet contributions from their orbit terms. The exceptional scalar columns add only the uniformly bounded count above. The resulting difference is a bounded finite-rank operator since the compressed matrix is a contraction. Compressing (RY4) to **any** finite packet subset of size \(m\) gives mean diagonal at least \((1-B_b/m)\omega(E)\), proving the improved bound as well as the end conclusion of RY.

An immediate consequence concerns the entire distribution across the components. For every fixed finite \(K\) and a collection of disjoint components with boundary cap \(b\), the normalized diagonal measures \(\langle \chi_{q(u)},R_{(\cdot)}\chi_{q(u)}\rangle/\gamma^2\) converge in total variation, as \(u\) leaves finite sets, on the partition by \(K\) and those complementary components when the collection is the whole complement. Indeed finite-rank operators have diagonal tending to zero in any orthonormal sequence. The partition is finite. No assertion of joint total variation convergence on all subsets of the carrier follows.
