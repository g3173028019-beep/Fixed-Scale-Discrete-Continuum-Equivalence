# O4. Finiteness through seven observations on the fixed product

The [28 December checkpoint](../equivalence_20261227b/README.md) left open whether the jump at six on its fixed \(S^2\times S^2\) example leads immediately to infinite dimension. The following argument gives finiteness for both six and seven. It uses the negative sign of the band under a free or nonfree isometric involution separately on each factor. The ambient dimension furnished by the proof is large.

## 1. Result

**Theorem O4.** Let \(Y\) be any closed connected smooth Riemannian manifold, with probability volume. Suppose an isometric involution negates every nonconstant member of the centered complete heat band \(V=\operatorname{span}\{1,f_1,\ldots,f_m\}\) through \(\Lambda\), \(m>0\). Write \(\mathcal E,\mathcal O\) for the two parity spaces. Given any finite nonempty list of strictly positive times, there is a finite-dimensional separated Euclidean comparison at any prescribed spacing, with bounded jumps, strictly positive stationary masses, bounded observed labels, reversible positive semidefinite steps \(P_a\) and the entire prescribed cutoffs. The comparison has an isometry \(\mathcal U\) on the whole of \(L^2(Y)\) preserving the unit. With \(K_a=e^{-t_aL}\), \(g_p=\mathcal U f_p\), it satisfies
\[
 \begin{split}
 P_a\mathcal U &=\mathcal U K_a,\qquad
 \mathcal U^*M_{g_p}\mathcal U=M_{f_p},\\
 P_a M_{g_p}\mathcal U v&=\mathcal U K_a M_{f_p}v
                 \quad(v\in\mathcal E+\operatorname{span}\{f_1,\ldots,f_m\}).
                                                               \tag{O4.1}
 \end{split}
\]
In particular, one comparison matches every stationary word through **seven** observations, with any nonempty mixed compositions in each gap. One may use a full lattice and finite-image observed labels.

**Corollary O4P.** The single smooth product and band of [CH3](../equivalence_20261227b/last_chain.md) have finite Euclidean minimum at six and seven for every finite time list of rational rank \(r\). Thus the table on that same fixed four-manifold is
\[
 \begin{array}{c|c}
 \text{order}&\text{minimum}\\ \hline
 4 & [r,r+1]\ \text{and }1\text{ at }r=1\\
 5 & r+1\\
 6,\ 7 & [3r+1,\infty)\ \text{with a finite integer attained}\\
 8\text{ or higher}& \text{no finite dimension}.
 \end{array}
\]
The notation \([3r+1,\infty)\) here excludes infinity. No equality of the six- and seven-order minima is claimed. In particular a finite-dimensional model through seven need not extend even one more order.

**Proof of the deductions.** Under (O4.1) the discrepancy of an unpropagated multiplication on the specified inputs lies in the common kernel of all steps. A propagated pair is in the image of \(\mathcal E+\operatorname{span}\{f_p\}\), since two odd letters give an even product. Each propagated triple therefore agrees exactly. For an even word of length six one applies the central nonempty gap to the two unpropagated triples in the inner product. A kernel error at either end is killed by the adjacent step, by self-adjointness. For seven one has two propagated triples paired across a central multiplication. The full compression in (O4.1) gives the value, and units handle shorter lengths. This proof uses all gap lengths, including a central gap of a single step.

For the product take the tensor of the two separate comparisons, with each single-factor cutoff chosen at energy five. Both factors have only the odd first triple below that nonconstant cutoff. The product band is the tensor of the two single-factor bands, including all mixed letters, since the sum of their largest first energies is below five. On the complementary tensor blocks the step has norm strictly below the cutoff multiplier by the construction of [O1](orders_replication.md), since the other factor is contractive. Thus no unmeasured modes enter. Tensor products preserve spacing via juxtaposition of coordinates and preserve bounded jumps. Words on simple tensors factor for every list of gaps. Multilinearity treats general band letters. The other entries and lower bounds are the [previously proved results](../equivalence_20261227b/README.md). The tensor argument also works for a smaller actual complete band contained in a tensor of the controlled factor bands, provided each excluded factor complement is below the desired cutoff. \(\square\)

## 2. The layers

We prove O4 by verifying the input to [O1](orders_replication.md). Use its half times \(s_a\) and cutoff \(R\), and the low and high spaces there. Work in a parity-adapted eigenbasis. Write \(H=E\oplus O\) for the high even and high odd spaces, \(T_a\) for the high half heats, \(A_p\) for compressed multiplication by \(f_p\), \(h_{pi}\) for the high projections of \(f_p\phi_i\) with low nonconstant \(\phi_i\). The \(T_a\) commute and preserve parity. The \(A_p\) exchange it. Take \(H'=E\) in O1. The reason this choice suffices is that all first odd modes are low.

Construct increasing finite spaces \(E_k\subset E,\ O_k\subset O\), with \(E_0=O_0=0\), by the following recursion for \(k\ge1\).
* Put all the \(h_{pi}\) into the first spaces in their respective parity. At level \(k\) include all high eigenvectors in that parity of energy \(<R(k+1)\).
* Include the preceding space and all its \(T_a\) images in the respective parity.
* Include \(A_p O_{k-1}\) in \(E_k\) and \(A_p E_{\lfloor\sqrt{k-1}\rfloor}\) in \(O_k\) for all \(p\).

Take the span of the specified vectors at each stage. Only smooth vectors are used. Write \(H_k^E=E_k\ominus E_{k-1}\), \(H_k^O=O_k\ominus O_{k-1}\), \(H_k=H_k^E\oplus H_k^O\). Their sum is dense. The heats are tridiagonal in \(k\) by symmetry. Moreover
\[
              \|T_a|_{\oplus_{j\ge k} H_j}\|\le e^{-s_* R k}.   \tag{O4.2}
\]
There are polynomially many vectors through each level, uniformly in \(R\). Indeed let \(e(k)=\dim E_k,\ o(k)=\dim O_k\). Unroll the recursion within a parity. All products of up to \(k\) heats cost at most \(C(1+k)^u\) choices for \(u\) listed operators by commutation. The increasing input spaces can all be taken at the last applicable index, and the ambient eigenvalue count is polynomial. Thus, enlarging fixed exponents,
\[
 e(k)\le C k^C\big(R^C+o(k)\big),\qquad
 o(k)\le C k^C\big(R^C+e(\lfloor\sqrt{k-1}\rfloor)\big).
\]
With \(e(0)=0\), substitution gives \(e(k)\le C k^C(R^C+e(\lfloor\sqrt{k-1}\rfloor))\). After dividing by \(R^C\), induction with a sufficiently large exponent of \(k+1\) gives the polynomial bound. The same holds for \(o(k)\).

Group the levels into the shells of [O3](orders_dictionary.md). The high multipliers have bounded shell displacement, in fact at most one. For an odd vector at level \(k\) its even output is in \(E_{k+1}\), and is orthogonal to \(E_j\) whenever \(j^2+1\le k-1\), by the opposite inclusion and symmetry. An output level \(i\) therefore satisfies \(i\le k+1,\ k\le i^2+1\). If \(i\) is below a shell boundary \(b\ge2\), then \(i^2+1\le(b-1)^2+1<b^2\). This proves the assertion including the first shells. The fast and slow directions in the recursion will be used differently. Two-way multiplication closure at unit speed in the original levels could instead give exponential counts.

## 3. A frame with room for additional rows

Let the finite space called \(H_0\) in O1 be \(H_1\) here, and denote its inclusion by \(E_0'\). It contains every \(h_{pi}\). We use the head in [D4](../equivalence_20261227b/degree_sparse.md), with angles indexed by the shells numbered from zero, at parameters \(\delta,\vartheta,b,d_0\) of O1. To avoid ambiguity in the citation, the construction from [the sparse lemma, §§1–2](../equivalence_20261227b/degree_sparse.md) is as follows. Give shell \(j\) angle
\[
 \theta_j=\vartheta+(\pi/2-\vartheta)\min(j/W,1),\qquad
 u_j=\cos\theta_j,\quad v_j=\sin\theta_j.
\]
On \(V_*=\bigoplus_{j<W}\{\text{shell }j\}\) place the head \(Q_{\rm head}=(U,0)^{\mathsf T}\), \(J_{\rm head}=(E_*/\cos\vartheta,bI)^{\mathsf T}\) and \(D_{p,{\rm head}}=(\Pi_{V_*}A_p|_{V_*})\oplus0\), with \(U\) weighting by \(u_j\) and \(E_*\) including \(H_1\) into \(V_*\). The other rows of \(J\) are zero. It suffices to complete \(Q\) off the head by a Parseval frame followed on inputs by \(V=\operatorname{diag}(v_j)\), with the frame multiplier compression before this weighting equal to
\[
          B^p_{jl}=\frac{1-u_j u_l}{v_j v_l}(A_p)_{jl}.
\]

The following initial rows use only finitely many consecutive shells each. For an integer \(N\) and \(j=aN+h,\ 0\le h<N\), let
\[
            w(j)=\cos(\pi h/(2N))\,e_a+\sin(\pi h/(2N))\,e_{a+1}.
\]
On the finitely many shells where \(w_a(j)>0\), a finite positive cubature for an orthonormal basis and products of two such functions with a letter gives a Parseval frame compressing its diagonal tuples to the true \(A_p\) there. This follows by finite-dimensional convexity, using at most a constant times the square of the dimension plus one points. Multiply those rows on the right by \(w_a(j)\sqrt{1-\delta}\) on each shell and take the tuples \(f(y)/(1-\delta)\). Their total ordinary Gram before \(V\) is \((1-\delta)I\). Their weighted Gram on \(j,l\) is \(\langle w(j),w(l)\rangle(A_p)_{jl}\). Only neighboring shells require a correction. Its norm for each \(p\) tends uniformly to zero as \(W,N\) grow, since the quotient defining \(B^p\) differs from one by \((1-\cos(\theta_j-\theta_l))/(v_jv_l)\). Choose \(c_0>0\) with \(0,\pm c_0 e_p\) in the convex body of band values. Choose fixed \(W,N\) so all the symmetric corrections on adjacent pairs have norm \(\le c_0\delta/(8m)\). For each pair and \(p\) use an orthonormal eigenbasis of this symmetric correction with row scale \(\sqrt{\delta/(8m)}\) and tuple \(8m/\delta\) times the eigenvalue in coordinate \(p\) only. This corrects the weighted Gram exactly and uses at most \(\delta I/4\) of ordinary Gram. The remaining ordinary Gram before \(V\) is a scalar on each shell of size at least \(3\delta/4\).

After weighting by \(V\), call the resulting off-head rows the initial rows. The remaining ordinary Gram is diagonal in the parity-adapted raw basis with entries at least \((3\delta/4)\sin^2\vartheta\). The number of initial rows meeting a shell with lower endpoint \(k\) is bounded by \(C(Rk)^C\), since all relevant dimensions occur within a fixed number of shells, and \(N,W\) are fixed independently of \(R\). The same is true of the head for its finitely many shells. Every row tuple used is in the alphabet range of O1 since \((1-\delta)^{-1}\le1+2\delta\) for our small \(\delta\).

## 4. Equations to be solved

For a row of \(Q\) write \(q_i\in H\) for its transpose. Work in the column space \(\mathcal K=H\oplus E^m\oplus H_1\), writing \(I_E:E\to H\) for inclusion. Set
\[
 \begin{split}
 F&=[Q,D_1QI_E,\ldots,D_mQI_E,J],\\
 L'&=[I,A_1 I_E,\ldots,A_m I_E,E_0'],\qquad G_a=Q T_a L'.
 \end{split}                                                     \tag{O4.3}
\]
We seek \(S_a F=G_a\). Once the ordinary Gram is filled, \(Q^*F=L'\) by construction, so \(F^*G_a=(L')^* T_a L'\) is symmetric. Outside the head, with diagonal tuple \(d_i\),
\[
 F_i=(q_i,(d_{ip}\Pi_E q_i)_p,0),\qquad
 (G_a)_i=(T_a q_i,(\Pi_E A_p T_a q_i)_p,(E_0')^* T_a q_i).
                                                                  \tag{O4.4}
\]
The crucial triangularity is exact. For an even row the middle terms of the target vanish. For an odd row they are even, so the extra vectors needed in the directed equations never generate another odd multiplier request. A full two-sided equation on all of \(H\) would lose this property.
## 5. Building the list of row directions

The scale choices in §6 are made before assigning addresses.

Prepare places for every initial row. In addition prepare, for each raw label \(j\), a potential filling row in direction \(e_j\), and for every pair of distinct raw labels in shells at distance at most two, potential filling rows in directions \(e_i+e_j\) and \(e_i-e_j\). Their eventual amplitudes can be zero. These extra rows are used only with the zero tuple. Assign each initial or potential filling row an address with polynomial multiplicity in \(R\) and sup norm \(O(n^{\varepsilon_0})\), with \(n\) the lower endpoint of its earliest specified shell. Use the enumeration by increasing \(n\) in [O3 §2](orders_dictionary.md). The count through \(n\) is polynomial in \(R,n\). The head stays at zero.

For each such row split its direction into individual shells and parities. Normalize each nonzero piece to a unit vector for use as a seed at that row's address. There are boundedly many pieces per row. Reconstructing the direction uses bounded coefficients. In particular the seeds for the two potential filling directions are independent of the amplitudes still to be determined.

Apply [O3](orders_dictionary.md) to the odd seeds on \(O\) with exponent \(\varepsilon_O\). This includes a distinguished raw vector for every odd high label. At the position of every resulting odd vector \(v\), prepare additional even seeds by splitting
\[
                           \Pi_E A_p T_a v
\]
into individual shells and normalizing nonzero pieces, for every \(p,a\). There are only boundedly many pieces since \(v\) occupies at most three consecutive shells, \(T_a\) moves at most one shell and \(A_p\) at most one. The restoring coefficients have modulus at most \(C e^{-s_* R l(v)}\) by (O4.2). This includes requests from the original odd seeds. Now apply O3 to **all** even seeds with exponent \(\varepsilon_E\). Use the entire odd address for each new even seed. In the larger grid of this second construction the whole odd grid goes in the first part of the first block, padded by zeros. The original small addresses retain that same padding. Thus each request is local. Section 6 verifies the needed counts and size conditions.

Make one slot in odd direction \(v\) with zero tuple at each odd list entry. Make slots in even direction \(v\) with tuples \(0,\pm c_0 e_p\) at each even list entry, all copies at the same address. Multiply every row just added by
\[
                         \gamma(v)=c_3 (R\,l(v))^{-C_3}.
\]
With \(C_3\) sufficiently large and \(c_3>0\) sufficiently small the total ordinary Gram of the new list rows has absolute row sums less than \((\delta/4)\sin^2\vartheta\) in the raw basis. Indeed the sum of \(\gamma(v)^2\|v\|_1^2\) can be made that small since each support size and the list count through \(l\) are polynomial in \(Rl\). Their weighted Grams vanish by the opposite tuples and the zero tuples. Their ordinary Gram has no entries beyond two shells by the support property of O3. Thus each off-diagonal entry \(z_{ij}\) of the remaining Gram, \(i<j\), is filled by the prepared row \(\sqrt{|z_{ij}|}(e_i+\operatorname{sgn}(z_{ij}) e_j)\). The diagonal cost at an index is its absolute off-diagonal row sum. Fill the remaining nonnegative diagonal by the individual raw rows. This completes \(Q^*Q=I,\ Q^*D_p Q=A_p,\ Q^*J=E_0'\). Adding the list does not initiate a further sequence of Gram corrections.

For [O2](orders_routing.md) use \(F_i=\gamma_i r_i\) with \(\gamma_i=\gamma(v)\) on the odd and even list slots and \(\gamma_i=1\) on the head, initial and filling rows. Small or zero filling amplitudes are carried by \(r_i\), never inverted. Distinguished raw directions in the first summand of \(\mathcal K\) use the zero tuple. For a raw even \(e\) use also the directions with first summand \(e\) and one extra middle summand \(c_0 e\) for each \(p\). These come from the positive tuple at the distinguished raw copy. The last summand uses the second part of the head with directions \(b e\) in its own coordinates. Together they form a Riesz basis with bounds independent of \(R\) by the fixed finite triangular changes of coordinates.

The exact relations in O2 are now available.

* To decompose \(r_i\), resolve an initial or filling row into its seed pieces, then use the identity expressions of O3 with the same tuple on the even copies. Arbitrary tuple coefficients are resolved into the zero and positive tuple directions at the same even vector. An isolated \(p\)-th middle vector \(v\) is the difference of the \(+c_0 e_p\) and zero copies divided by \(c_0\). Negative copies can be carried with their tuple to the end and then resolved in this same way. Pure odd first components always use the zero tuple. For the boundedly many head shells expand directly in the distinguished basis. This is a polynomial number of terms in \(R\), all at bounded addresses. Products of decomposition coefficients on a path are polynomially bounded since all possibly noncontractive changes are confined to the first or last resolution of a direction.
* For a directed target in (O4.4), use the one-heat expressions of O3 on the row or its seed pieces for the first component. Use the new even seeds at the same odd position for the middle components, isolating each middle slot by the indicated difference. No further vectors are required on either list. The last component can occur only at bounded original levels and is expanded in the corresponding head basis. For arbitrary head rows expand the targets directly using (O4.2). All terms from a source with declared scale \(n\) have modulus \(\le C(Rn)^C e^{-cR n}\), taking \(n=l(v)\) on list entries, the first shell endpoint on initial and filling rows, and \(n=1\) on the head. There is no inverse factor involving a small measured coefficient in this bound.

## 6. Radius choices and uniform estimates

Here we verify the simultaneous address conditions and (O2.1). Fix \(M\) so large that for a term from a source at scale \(n\), every scale \(l\) at its endpoints or on their two identity trees satisfies
\[
                     c\,n^{1/M}\le l\le C n^M .                 \tag{O4.5}
\]
Require the same bounds between a seed and the row supplying its address. The choice does not depend on any of the small exponents. Indeed an initial row meets at most \(2N+2\) consecutive shells, a potential filling row at most three, and a head row lies within the first \(W\) shells. In O3 a heat followed by identities stays between \(c\,l\) and \(C(l+1)^2\) in declared level, and the support lies within these bounds up to fixed powers. A new even seed from an odd vector requires at most two extra shell changes. Taking the lower endpoint of one shell changes the scale by at most a square, up to constants. There is only one change from the odd list to the even list in a directed target, and no further such change in either identity tree. Thus a fixed number of squarings, for example \(100(N+W+10)\), suffices in both directions. Take \(M=2^{100(N+W+10)}\). This very coarse choice is for convenience only.

Use exponents
\[
 \theta_E=\tfrac13,\qquad \theta_O=\frac1{8M},\qquad
 \theta_0=\frac1{32M^2},\qquad
 \varepsilon_E=\frac1{512 M^6},\qquad
 \varepsilon_O=\frac{\varepsilon_E}{8M},\qquad
 \varepsilon_0=\frac{\varepsilon_O}{8M}.
\]
Initial positions with norm \(O(n^{\varepsilon_0})\) are \(o(l^{\varepsilon_O})\) at every one of their seed scales \(l\), by (O4.5). Likewise the odd positions \(O(n^{\varepsilon_O})\) are \(o(l^{\varepsilon_E})\) for their new even seeds. In both cases the positions are uniformly bounded at each bounded scale. The number of sources for seeds through a given scale is polynomial by the reverse bound of (O4.5), and address multiplicity is polynomial in \(R\) by the fixed number of requests per supplying vector and O3. This proves the hypotheses of the two successive applications of O3. The list counts and the number of terms in the directed equations at every scale are polynomial in \(Rn\). Every decomposition tree has polynomial size by O3. All row factors \(\gamma_i^{\pm1}\) are polynomially controlled throughout both trees by (O4.5).

Choose the copy radius of a type of scale \(l\) to be
\[
                   B_i=\lceil C_4 l^{\theta}\rceil ,
\]
with \(\theta_E,\theta_O\) on the two lists and \(\theta_0\) elsewhere. A fixed large \(C_4\) ensures (O2.1), since the largest address in the two trees is \(O(n^{M\varepsilon_E})\) whereas their smallest radius is at least \(c C_4 n^{\theta_0/M}\), with \(M\varepsilon_E<\theta_0/M\). The same choice ensures that each radius covers its own address. All radii in the first finitely many shells are bounded independently of \(R\).

Along a directed heat edge within one list the declared level drops by at most one. Hence the radius drop is bounded. Along a directed edge from the initial or filling rows to either list the drop is bounded since \(\theta_0<\theta_O/M\) and (O4.5) holds. Similarly an odd directed target that uses a new even seed has \(\theta_O<\theta_E/M\). All remaining edges involving a head coordinate have bounded endpoint levels. This proves the one-sided radius condition of O2. The address displacements follow from O3, coincident seed positions and bounded positions of the first shells.

## 7. Completion

Use O2 with \(b=1\) in its exponential estimate, simultaneously for every half heat. Repeat the scalar tuples on every duplicate slot. Compress the head back to its original coordinates as in O2. This gives the signed slots of O1 in dimension \(q=2d_*\), where \(d_*\) is the dimension of the address grid after the second application of O3. Symmetrization supplies all equations \(S_a F=G_a\) on the duplicated system, exactly (O1.1) on \(H'=E\). The ordinary and weighted Gram identities persist because repeated rows are divided by the square root of their multiplicity. The head form and \(J\) are unchanged after compression. All dimensions and polynomial exponents are independent of the large cutoff \(R\), so the exponential smallness of the signed motions pays for the conditional labels and the cell weights of O1.

The resulting \(q+2\) coordinates prove (O4.1) and hence Theorem O4. \(\square\)

The extra paths solve a directed multiplication equation on the even inputs and a compression on all inputs. The eighth-observation obstruction for the fixed product applies to a propagated equation also on the odd inputs. No argument here makes that stronger equation hold.
