# HR. Quantitative short relations in energy packets

## 1. The data

Use [SG](lead_sparse.md), with real centered multiplications \(A_p\) on the reached space, full gradient rank at one point, and a uniform rank bound \(s\) on the individual transition blocks. Use paired real singular bases \(r_i\in H_\lambda\), \(r_{\bar i}\in H_\mu\) for an ordered nonzero block \(\Pi_\mu A_p\Pi_\lambda\), so its expression is
\[
                  \sum_i \sigma_i r_{\bar i}r_i^* ,
                  \qquad \sigma_i=\sigma_{\bar i}\ne0 .
\]
Use signed eigenvalues and \(\bar i=i\) on self-adjoint diagonal blocks. Distinct blocks have separate feature indices. The degree for overlaps of **spaces** \(F_B\) is uniformly bounded under test 1 of SG. This test is necessary at a finite-dimensional free high-rank comparison, by [UJ7](../dcet21/unbounded_channel.md). At all such levels (SC3) of [SC](lead_scale.md) therefore gives
\[
                  1+\lambda_i\asymp 1+\lambda_{\bar i}            \tag{HR1}
\]
uniformly. Only comparability is used below. The individual singular values need no positive lower bound.

The scalar singular bases above need not be the choices of [AM](../dcet2/audit_multiplicity.md) giving the polynomial-growth feature graph in SG. A change to an arbitrary singular basis could introduce new edges. We therefore use the following convention.

* For a directed upper construction we allow an old AM basis \(r_i\) with the graph and address conclusions of SG. For each ordered block use its actual entries \(a_{ij}^p\) in that basis, with row \(i\) at the target \(\lambda\) and column \(j\) at the source \(\mu\). All formulas below hold with this convention as well, replacing each single singular term by the sum over at most \(s\) indices at its fixed target block. Formal weighted identities are imposed on the **whole column restricted to a specified output energy**, not separately after dividing by a singular entry. The arguments for necessity and packet identities use either convention. The eventual sufficiency argument uses only the AM bases.

Partition the energy levels into finite packets \(P\) of diameter at most one and require
\[
           \min(1,|\lambda-\nu|)\ge c e^{-C\lambda}
                         \quad(\lambda\in P,\ \nu\notin P).       \tag{HR2}
\]
Such partitions always exist. Choose a boundary in each \([j+1/4,j+1/2]\), at distance at least \(c(1+j)^{-C}\) from all levels, using the smooth Weyl upper bound and the longest gap. Subdivide further by choosing also a boundary in \([j+3/4,j+7/8]\) with the same property. Take the intervals between consecutive boundaries, including the initial half-line segment starting at zero. Drop empty intervals. Singletons are allowed whenever the exponential gap condition [P3](../dcet21/lead_pure.md) holds.

At each packet choose finitely many real vectors \(v_a\in H_P=\bigoplus_{\nu\in P}H_\nu\) forming a Parseval frame. Write \(v_{a\lambda}=\Pi_\lambda v_a\). Suppose every row uses at most a fixed number of feature indices across the packet, meaning the number of \(i\) with \(\langle v_a,r_i\rangle\ne0\). This bounds the number of occupied energies, since the initial spaces on each energy span it. Require at most polynomially many vectors in \(1+\min P\).

For \(\lambda\in P\) use the following finite list of formal coordinates, distinguished even if the represented vectors coincide.

* A slot \([a]_\lambda\) representing \(v_{a\lambda}\), with a zero representative permitted.
* A slot \([i]\) for each feature in \(H_\lambda\), representing \(r_i\). In the weighted singular variant it represents \(w_i r_i\) as specified below.

A vector of formal coefficients is **null** if its synthesis in \(H_\lambda\) is zero. For a fixed \(m\) write
\[
 \|c\|_{\rm rel}=
     \inf\left\{\sum_l\|b_l\|_1:
                  c=\sum_l b_l,\quad
              b_l\text{ null with at most }m\text{ entries}\right\}.
\]
Use infinity if no such expression exists. This is a norm on its finite-dimensional domain. Its unit ball is the convex hull of the compact union of the indicated null unit balls. In particular every bound permits a finite certificate using at most one more than the total dimension of the formal space many relations. Limits of uniformly bounded certificates, including absolutely summable series, obey the same estimate. For a map from a Hilbert space into the formal coefficient space, a bound on its relation norm means a bound on the supremum over unit inputs.

For \(\lambda,\nu\in P\) and each feature \(j\) at any energy \(\mu\) write
\[
 \begin{split}
    R_{\lambda\nu}u&=\sum_a [a]_\lambda\langle v_{a\nu},u\rangle ,
                                           &&u\in H_\nu,\\
    y^p_{\nu j}&=\Pi_\nu A_p r_j,\qquad
    [y^p_{\lambda j}]_{\rm feat}
             =\sum_{i:\lambda_i=\lambda}[i]\sum_l a^p_{il}
                                               \langle r_l,r_j\rangle .
 \end{split}                                                       \tag{HR3}
\]
Only features \(l\) at \(\mu\) contribute. The bracket on the right uses the *actual* coefficients. When \(j\) belongs to the chosen basis of \(F_{\Pi_\lambda A_p\Pi_\mu}\), this expression is simply \(\sum_{i:\lambda_i=\lambda} a^p_{ij}[i]\), as the summation in \(l\) is over this one ordered input block and that basis is orthonormal. No contribution from unrelated input blocks is included at the fixed \(\lambda,\mu,p\).

**Theorem HR.** Suppose a separated all-order comparison exists in a finite dimension with infinitely many listed times and uniformly bounded jumps, or with rational time rank higher than the dimension. Then for every partition (HR2) there are frames as above and one uniform arity \(m\) with
\[
 \begin{split}
   \| (t_\lambda-t_\nu) R_{\lambda\nu}\|_{\rm rel}
                             &\le C(1+\lambda)^C,\qquad t_u=e^{-s u},\\
   \left\| \sum_{\nu\in P} R_{\lambda\nu} y^p_{\nu j}
                             -[y^p_{\lambda j}]_{\rm feat}
            \right\|_{\rm rel}
                             &\le C e^{C\lambda}
 \end{split}                                                        \tag{HR4}
\]
for any fixed listed step \(s>0\). The constants can depend on the comparison and the partition bounds. The second inequality holds also for an arbitrary unit input \(u\in H_\mu\) replacing \(r_j\) and the corresponding feature expansion, provided \(1+\mu\le C'(1+\lambda)\) with \(C'\) fixed. Only the application to \(r_j\) is needed for the one-level theorem. Under (HR2) the first inequality is equivalent up to \(e^{C(1+\lambda)}\) factors to using \(\lambda-\nu\) instead of \(t_\lambda-t_\nu\).

The finite certificate count is polynomial individually at every packet. In each relation \(\sum_l b_l\), its total cost is the sum of absolute scalar coefficients **after** compression into this one finite list. The relation norm tests are stronger than requiring equality of the physical vectors, which is automatic by Parseval. In particular no estimate on a Gram pseudoinverse is assumed.


## 2. Compression before taking any quotient

In symmetric counting coordinates take the actual reached isometry \(J\), its row representatives \(w_x=J^*e_x\), a bounded real symmetric step \(S\) of bounded propagation and the diagonal observed matrices \(D_p\), writing \(d_{px}=D_p(x,x)\). The all-order identities are
\[
             SJ=J T,\qquad S D_p J=J T A_p,\qquad
                               T=e^{-sL}.
\]
Each row has at most \(K\) energies uniformly by the interpolation argument of [F](../dcet2/lead_frame.md). By [C](../dcet2/lead_cost.md), each of these components has uniformly boundedly many output energies under letter multiplication, since it can be propagated into a fixed-radius span of rows. Thus each \(w_x\) uses a uniformly bounded number of scalar feature indices. For a single output energy and centered letter at a given input energy, the support counts at most \(s\) indices, independently of the orthonormal choice within the corresponding initial space.

Fix a packet \(P\). Group the projected vectors \(w_{xP}=\Pi_P w_x\) by their exact nonzero feature supports \(A\) on \(P\), omitting zero vectors. There are polynomially many groups: by coloring and Weyl counting there are polynomially many indices through \(\max P\), and the cardinality of \(A\) is bounded. Every projected vector in a fixed group lies in a space of dimension at most \(|A|\) by injectivity of feature evaluation. Form its frame operator
\[
                  G_A=\sum_{x\text{ in group }A} w_{xP}w_{xP}^*.
\]
Take as \(v_a\) an orthogonal eigensystem on its support scaled by the square roots of its positive eigenvalues. These columns still use only the indices in \(A\), and their total frame operator over all groups is \(I_{H_P}\) by Parseval. There are coefficient columns \(\rho_{xP}\), each supported on the corresponding group indices, with
\[
   w_{xP}=\sum_a\rho_{xP,a} v_a,\qquad
       \sum_x\rho_{xP}\rho_{xP}^*=I,\qquad
       \sum_x\|\rho_{xP}\|^2=\#\{a\text{ in }P\}.                \tag{HR5}
\]
Indeed take coordinates against the chosen orthonormal eigenvectors divided by their positive square-root eigenvalues, separately in each group. The frame-operator identity gives the second formula exactly. Even if an eigenvalue is tiny the coefficient matrix has norm one. Set the coordinates of zero vectors to zero. The uniform number of nonzero coefficients and the last sum in (HR5) are crucial.

At a fixed output energy \(\lambda\in P\) set
\[
       q_{x\lambda}=\sum_a \rho_{xP,a}[a]_\lambda,\qquad
       R_{\lambda\nu}=\sum_x q_{x\lambda} w_{x\nu}^*
\]
for every reached energy \(\nu\), where \(w_{x\nu}=\Pi_\nu w_x\). The synthesis of \(q_{x\lambda}\) is \(w_{x\lambda}\). For \(\nu\in P\) the two definitions of \(R_{\lambda\nu}\) coincide by (HR5). In particular \(R_{\lambda\lambda}\) is the packet frame analysis on \(H_\lambda\) with **formal** coordinates in the original rows. All these sums are absolutely convergent on each unit input by Cauchy–Schwarz, because
\[
           \sum_x\|q_{x\lambda}\|_1^2\le C(1+\lambda)^C,
                  \qquad \sum_x|\langle w_{x\nu},u\rangle|^2=\|u\|^2
                    \quad (u\in H_\nu).                          \tag{HR6}
\]

## 3. The two scalar identities with estimates

For a row \(x\) put
\[
 \begin{split}
    E_x&=\sum_y S_{xy}q_{y\lambda}-t_\lambda q_{x\lambda},\\
    F_x&=\sum_y S_{xy} d_{py}q_{y\lambda}
           -\sum_\nu t_\nu[\Pi_\lambda A_p w_{x\nu}]_{\rm feat}.
 \end{split}                                                       \tag{HR7}
\]
Both are null with a common bounded arity: apply the row identities of Section 2 and project their smooth side to \(H_\lambda\). The last sum uses at most \(K\) energies, each giving at most \(s\) output indices in one specified block. All other terms involve a bounded number of neighbors with boundedly many slots each. One may choose a single \(m\) for every packet, letter, row and step on its bounded-degree graph. Moreover
\[
                \sum_x(\|E_x\|_1^2+\|F_x\|_1^2)
                                     \le C'(1+\lambda)^{C'}.      \tag{HR8}
\]
For the step terms use bounded entries, uniform degree and (HR6). The final term follows by summing the squares first over \(x\) for each neighbor block of \(\lambda\), using Parseval on its \(s\) or fewer orthonormal input features and the bounded matrix norm. There are polynomially many such blocks at \(\lambda\) by test 1 and the coloring bound.

Take a unit \(u\in H_\nu\), multiply \(E_x\) by \(\langle w_{x\nu},u\rangle\) and sum. Symmetry of \(S\) and \(SJ=JT\) give
\[
              \sum_x E_x\langle w_{x\nu},u\rangle
                           =(t_\nu-t_\lambda)R_{\lambda\nu}u .
                                                                    \tag{HR9}
\]
Its relation cost is polynomial by (HR8) and Parseval, uniformly even for \(\nu\notin P\). An infinite sum gives the same finite certificate bound by closedness of the relation unit ball.

Now fix a unit \(u\in H_\mu\). The same operation with \(F_x\) gives the identity
\[
       \sum_x F_x \langle w_{x\mu},u\rangle
          =t_\mu\left(\sum_y d_{py}q_{y\lambda}\langle w_{y\mu},u\rangle
                              -[\Pi_\lambda A_p u]_{\rm feat}\right).
                                                                    \tag{HR10}
\]
Indeed on the right of the second term in (HR7), the sums over \(x\) of products of the two ordinary coefficients give the ordinary Hilbert-space orthogonality of different energies. This is an equality of coefficients of the original **features**, since the map to the prescribed feature list on a fixed block is linear. No division by an individual multiplier matrix element occurs.

Finally sum \(E_y\) against \(d_{py}\langle w_{y\mu},u\rangle\). By \(S D_p J=J T A_p\) the result is
\[
       \sum_\nu t_\nu R_{\lambda\nu}\Pi_\nu A_p u
                 -t_\lambda\sum_y d_{py}q_{y\lambda}\langle w_{y\mu},u\rangle .
                                                                    \tag{HR11}
\]
All sums interchange legitimately by (HR6)–(HR8) and bounded valence of \(S\). Only polynomially many \(\nu\) occur for fixed \(\mu\), by coloring at \(\mu\) and adjoint closure. This polynomial is measured in \(1+\mu\). Subtract the corresponding instances of (HR9) to replace all \(t_\nu\) by \(t_\lambda\) in the first term. Dividing (HR10) by \(t_\mu\), (HR11) by \(t_\lambda\), and adding proves the second estimate in (HR4) with all \(\nu\) included and cost \(C e^{C(\lambda+\mu)}\). To remove \(\nu\notin P\), (HR2) gives
\[
         |t_\nu-t_\lambda|\ge e^{-s\lambda}
                 (1-e^{-s})\min(1,|\nu-\lambda|)
                                   \ge c' e^{-C'\lambda}.
\]
Apply (HR9) termwise once more. This is still the same cost up to changing \(C\). For \(\mu\) comparable to \(\lambda\) use (HR1). If no transition from \(\mu\) to any level in \(P\) exists then both terms in the requested estimate vanish. Consequently no comparison of unrelated remote energies is needed. This proves HR. \(\square\)

**Useful form.** On a given \(H_\lambda\) and packet \(P\) write \(R_\lambda\) for packet analysis, with each slot \([a]_\lambda\) synthesizing \(v_{a\lambda}\). Then the exact statement for any block column or unit pure input at a comparable source level is
\[
             R_\lambda\Pi_P A_p u
                     \equiv [\Pi_\lambda A_pu]_{\rm feat},\qquad
            (\lambda-\nu)R_\lambda\Pi_\nu\equiv0\quad(\nu\in P).   \tag{HR12}
\]
Here each congruence is a finite sum of short null relations of total cost at most \(C e^{C\lambda}\), using an arity independent of the energy, and using the same packet frame for all the tests. For any common compact time range, \(\lambda-\nu\) can be replaced by the difference of the heat multipliers throughout that range by the scalar mean value estimate. If one works only with the formal coordinates at a given \(\lambda\), slots synthesizing zero may be removed by singleton nulls. For a fixed packet it is also legitimate to keep these slots together in all the tests.


## 4. One-level equivalence, with no lower bound on singular values

Return to the single levels \(P=\{\lambda\}\), now omitting the energy subscripts on \([a]_\lambda\) at that level. Here is an exact criterion requiring neither the dual-basis hypothesis of SG nor a bound on redundancy or on condition numbers of the transitions.

**Theorem HR13.** Suppose the distinct reached energies satisfy the exponential separation condition (HR2) for singletons. Then a finite-dimensional free high-rank all-order comparison exists if and only if the following hold.

1. Test 1 of SG.
2. A Parseval family of polynomial cardinality and uniformly bounded feature support exists at every energy. There are fixed \(m,c,C\) such that for every singular feature \(i\)
\[
       \left\|\sigma_i\sum_a\langle v_a,r_i\rangle [a]-(\sigma_i/w_i)[i]
                  \right\|_{\rm rel}\le C e^{c\lambda_i}.          \tag{HR13}
\]
The formal list in this norm consists only of the family rows and the weighted feature slots at that energy, with \(w_i\) given in (HR14). The labels in \(\sigma_i\) include their observed-letter index.

For sufficiency we use the following particular choice of paired singular bases. Select the bases of [AM](../dcet2/audit_multiplicity.md) as in [SG](lead_sparse.md). Diagonalize each off-diagonal block using a real singular value decomposition separately on each connected component of the bipartite graph of its nonzero entries in those bases. Its matrix between the two initial spaces is invertible, so every such component is square and full rank. There are at most \(2s\) vertices per component. Each component has bounded diameter in the AM graph. Use ordinary symmetric diagonalization on the connected components of each symmetric diagonal block. Keep transpose pairs consistent. After identifying each new basis line with an old index in its own component, the new support graph has edges within a fixed power of the old one. Each nonzero overlap or reversal comes from some pair of old indices inside the corresponding two components. Thus the address bounds (SG2) and bounded valence persist. In the criterion require the singular bases so chosen, or equivalently require some paired singular bases with that geometric control. Necessity works for every such choice by (HR4) with \(u=r_{\bar i}\) and source \(\mu=\lambda_{\bar i}\).

The sufficient direction needs no gap assumption, only (HR1) for the possible nonzero transitions, which already follows from test 1 and SC. The conclusion gives a common comparison on sufficiently late positive intervals, with one law and identification on the late ray. No sharp dimension upper bound is claimed here.

### 4.1. Using a fitted scale for each singular direction

In this subsection insert the weighted feature rows \(g_i=\kappa w_i r_i\), where \(\kappa>0\) is a small fixed number and
\[
  w_i=w_{\bar i}=
       \begin{cases}
       1 & |\sigma_i|\ge e^{-(1+\lambda_i+\lambda_{\bar i})},\\
       |\sigma_i|&\text{otherwise}.
       \end{cases}                                                \tag{HR14}
\]
Call the two cases ordinary and small respectively. The latter weights can be arbitrarily small. Division of (HR13) by \(\sigma_i\) in the ordinary case costs at most \(e^{C(1+\lambda_i)}\) by (HR1). In the small case we keep precisely this weight. 
For the weighted variant of (HR3)–(HR12), use a paired singular basis and replace every coefficient \(\sigma_i\) in a target-feature expansion by \(\sigma_i/w_i\), while its formal feature vector now represents \(w_i r_i\). All proofs apply unchanged: the magnitude of this ratio is bounded by \(\max(1,\|A_p\|)\). No use is made of the inverse of \(w_i\) separately. In particular this proves necessity of (HR13), which for singleton packets is the weighted instance of (HR4).

### 4.2. A joint packet identity without separating the levels

In a packet \(P\), let \([a]_P\) represent the **entire** frame vector \(v_a\), let \([i]\) represent \(w_i r_i\), and use the short-relation norm on this new list. Write
\[
       R_Pu=\sum_a [a]_P\langle v_a,u\rangle,\qquad
       Y_P^p u=\sum_{i:\lambda_i\in P,\,p(i)=p}
                        (\sigma_i/w_i)\langle r_{\bar i},u\rangle [i] .
\]
Here \(p(i)\) is the letter of the ordered singular slot going from its partner to \(i\). The synthesis of \(Y_P^p u\) is \(\Pi_P A_p u\).

**Theorem HR15.** For every partition (HR2) the same packet frames of Section 2 satisfy
\[
                 \|R_P A_pu-Y_P^p u\|_{\rm rel}
                          \le C e^{C\min P}\|u\|,
                             \qquad u\in\mathcal H .             \tag{HR15}
\]
This estimate keeps the actual signed singular weights. The allowed arity is fixed. One may take a single common arity for (HR4), (HR13) where applicable, and (HR15). The related propagation identities in Section 4.3 below also have this property.

**Proof.** Put \(q_{xP}=\sum_a\rho_{xP,a}[a]_P\). By (HR5) its synthesis is \(w_{xP}\), and its coefficients have the square-sum estimate of (HR6). For a true comparison choose a symmetric finite-propagation selector \(S_P\) satisfying
\[
   S_P J=J\Pi_P,\qquad
        S_P D_p J=J\Pi_P A_p,\qquad \|S_P\|\le C e^{C\min P}.       \tag{HR16}
\]
For completeness take a real smooth bump on reached energies equal to one on \(P\), zero outside the packet, with derivatives through a prescribed fixed order bounded by \(C e^{C\min P}\). Here values outside the packet are required to be zero on the other reached energies. A smooth transition across each of the two outside gaps works, or one may take disjoint bumps about the connected clusters obtained by merging all radii \(\epsilon=c'e^{-C'\min P}\) that overlap. Keep the lower edge at zero when the packet contains zero and cut off beyond the packet by one unit. The gaps and diameter in (HR2) ensure this bound, including any number of collisions inside the packet. On \(z=e^{-s\lambda}\) multiply this energy function by \(z^{-2}\), setting it equal to zero near \(z=0\). The derivatives through every one fixed order have the same exponential bound. Apply the local symmetric interpolation of [F4](../dcet2/lead_frame.md) on the single step \(S\), sandwiching the interpolated matrix by \(S\) at both ends as there. This gives (HR16) with radius independent of \(P\). Equivalently one can use a previous signed test and the uniform support of its rows. No coefficient estimate for individual closely spaced spectral selectors enters.

There are now two uniformly short null vectors
\[
      E_x^P=\sum_y (S_P)_{xy}q_{yP}-q_{xP},\qquad
      F_x^P=\sum_y(S_P)_{xy}d_{py}q_{yP}-Y_P^p \Pi_P w_x .
\]
The key arity estimate for the second term is that every original mixed row \(w_x\) has boundedly many active feature indices across all energies. Thus the sum over the entire packet in \(Y_P^p\Pi_P w_x\) still involves only boundedly many slots. The sum of the squared coefficient one-norms of both types of null vectors over \(x\) is at most \(C e^{C\min P}\). Use (HR5), bounded degree and (HR16) for the first parts. For \(Y_P^p\Pi_P w_x\) use bounded \(|\sigma_i/w_i|\), the uniform number of hits per \(x\), and \(\sum_x|\langle r_{\bar i},\Pi_P w_x\rangle|^2\le1\) per \(i\). There are polynomially many indices in the packet.

First take \(u\in H_\mu\). The old marked equation at the original \(S\) gives the uniformly short null
\[
        H_x^P=\sum_y S_{xy}d_{py}q_{yP}
                      -\sum_\nu t_\nu Y_P^p w_{x\nu}.
\]
Its square-sum bound follows in exactly the same way. Multiply by \(\langle w_x,u\rangle\) and sum over \(x\). Using symmetry of \(S\), \(SJ=JT\) and ordinary Parseval, the result is
\[
         t_\mu\left(\sum_y d_{py}q_{yP}\langle w_y,u\rangle
                                             -Y_P^p u\right).      \tag{HR17}
\]
As before the second term follows coefficientwise by linearity, since the feature list is fixed. Summing \(E_x^P\) against \(d_{px}\langle w_x,u\rangle\) gives
\[
                  R_P A_pu-\sum_x d_{px}q_{xP}\langle w_x,u\rangle ,
\]
by \(S_P D_p J=J\Pi_P A_p\) and (HR5). Together with (HR17) this proves the estimate on one input energy after division by \(t_\mu\). When there is a nonzero block into \(P\), (HR1) makes this division cost at most \(C e^{C\min P}\). On every other energy both terms of (HR15) vanish identically. There are only polynomially many distinct inputs contributing, by the number of output features and adjoint closure. Cauchy–Schwarz over these input energies gives the result on arbitrary \(u\). \(\square\)

### 4.3. Two-leg identities needed for packet propagation

For a tuple of formal slots representing physical vectors, write \(\equiv\) for equality modulo sums of uniformly short nulls, of total size at most \(C e^{C\min P}\) on packet \(P\). Include also formal slots \([a]_\lambda\) representing the pure components, so that the new list has at most a fixed number of slots per old coordinate after zero projections are omitted. We may use the exact short relation \([a]_P-\sum_{\lambda\in P}[a]_\lambda\equiv0\). In a tensor product allow lifting a null relation in either leg times any single basis element of the other, with total coefficient one-norm bounded by the designated cost. Linear combination over a polynomial number of such elements with coefficients bounded by \(C e^{C\min P}\) is permitted, with changed constants.

For every packet \(P\), write \(t_\lambda=e^{-s\lambda}\) as above. We have
\[
            (t_\lambda-t_\nu)\sum_{a\in P}
                 [a]_\lambda\otimes[a]_\nu\equiv0
                        \qquad(\lambda,\nu\in P).                 \tag{HR18}
\]
Here and below \(a\in P\) means a row belonging to the packet. Indeed apply (HR7) for \(E_x\) in each leg and sum the tensor product of this identity with the coordinates of the other leg. The mixed term \(\sum_{x,y} S_{xy} q_{y\lambda}\otimes q_{x\nu}\) cancels by symmetry, and \(\sum_x q_{x\lambda}\otimes q_{x\nu}\) gives the displayed diagonal sum by (HR5). The total cost before any division is polynomial by (HR6)–(HR8), with the same finite-dimensional cone reduction for both legs. As a consequence for any fixed compact time interval \(I\subset(0,\infty)\),
\[
   \sum_a \left(\sum_{\lambda\in P}e^{-t\lambda}[a]_\lambda\right)
                           \otimes[a]_P
       \equiv
   \sum_a [a]_P\otimes
             \left(\sum_{\lambda\in P}e^{-t\lambda}[a]_\lambda\right)
                                     \qquad(t\in I).              \tag{HR19}
\]
To see this use the bounded scalar ratio at a distinct pair in (HR18), of modulus at most \((t/s)e^{s\max P}\) by the mean value theorem, and use zero on the diagonal. In fact for \(t\ge2s\) the ratio is bounded by \((t/s)e^{s}e^{-(t-s)\min P}\). Thus the divided-difference transfer costs only the stated heat factors, without any inverse gap between two members of the packet.

For applications needing only polynomially many test directions and a common set of relations at all times, take (HR18) separately on the finitely many pairs, with fixed certificates, rather than solving again for each \(t\). The same applies to the linear identities in (HR15), by taking the singular input vectors or an orthonormal basis of the polynomially many source levels. In (HR19) the formal tensor appearing in both orders must use the same frame normalization. Recovering it with independent Parseval compressions at the two levels would in general be unjustified.


## 5. A formal insertion retaining the one-level relations

We prove the sufficient direction of Theorem HR13. Write \(f_i=w_i r_i\) in this section, with \(w_i\) now given by (HR14) and with formal vector \([i]\). On one energy use synthesis matrices \(V\) for the Parseval family and \(R\) for the \(f_i\)'s. Set
\[
     P=V^*R,\qquad C=R^*R=P^*P .
\]
The entries of \(C\) and \(P\) are bounded, and each of their rows has bounded support by the overlap count and the frame support bound. In this notation (HR13) gives
\[
                         P e_i\equiv [i].                        \tag{HR20}
\]
Here a column of \(P\) is interpreted in the old \([a]\) coordinates. Indeed multiplying (HR13) by \(w_i/\sigma_i\) costs at most \(e^{C(1+\lambda_i)}\) by (HR1) and the threshold in (HR14). In particular for a small singular pair the cost of this rescaling is one.

Choose \(\delta>0\) fixed so that \(I-\delta C\) is diagonally dominant with nonnegative diagonal and let \(F F^*=I-\delta C\) be its one- and two-coordinate factorization. In the old formal space with slots \([a],[i]\) take the columns
\[
  \frac{[a]}{\sqrt2},\qquad
  \frac{[a]-\delta\sum_i P_{ai}[i]}{\sqrt2},\qquad
  \sqrt{\frac{\delta}{2}}[i],\qquad
  \sqrt{\frac{\delta}{2}}\sum_i F_{il}[i] .                        \tag{HR21}
\]
Here the first two families are indexed by each \(a\), the third by each \(i\), and the last by the columns \(l\) of \(F\). Call the resulting formal column matrix \(B\), each column \(b_z\), and its physical synthesis \(u_z\); write \(U\) for their synthesis. Each column is uniformly short and bounded. Each \(u_z\) has bounded feature support. Zero vectors may be retained as named rows. Write \(\kappa=\sqrt{\delta/2}\). The third family gives distinguished rows \(\iota(i)\) with physical vectors \(\kappa w_i r_i\). The first and third families explicitly realize every old formal basis element with a fixed positive factor.

After formally replacing \([i]\) by \(P e_i\) **without** invoking any metric norm in this step, the four families in (HR21) become columns of
\[
               2^{-1/2}[I,\ I-\delta P P^*,\
                               \sqrt\delta P,\ \sqrt\delta P F].
\]
The sum of their outer products in the old \([a]\)-space is exactly \(I\), since \(P^*P=C\). Their synthesis through \(V\) agrees exactly with \(U\); consequently \(UU^*=I\). The map \(B\) from the new formal coordinates into the original formal space satisfies
\[
                B U^* f_i \equiv V^* f_i=P e_i\equiv[i].         \tag{HR22}
\]
The first congruence uses (HR20) only once per occurrence and the formal covariance identity just proved. Every vector \(U^* f_i\) has norm at most one. Since the number of occurrences is polynomial, (HR22) costs \(C e^{C\lambda_i}\). Send each old slot to the corresponding named row divided by its factor, \(1/\sqrt2\) or \(\kappa\). The difference between any new formal row and the result of sending its column \(b_z\) back into new coordinates is a uniformly short null. Thus after lifting (HR22) the **new** list has the certificate
\[
                 U^* f_i-\kappa^{-1}e_{\iota(i)}\equiv0          \tag{HR23}
\]
at the same exponential cost with possibly changed arity and constants. This proof is in coefficient space. It remains valid for extremely small \(w_i\), since (HR20) never requires dividing by those weights.

## 6. The ordinary singular terms

Let \(Q=U^*\) on the direct sum over all levels, with rows \(u_z\). Use the multi-anchor isometry \(\mathcal D\) from [SG, Section 5](lead_sparse.md). Give every distinguished \(\iota(i)\) its single feature anchor. Give each remaining row its support anchors and one unique identifier, even for a zero row. The integer \(l\) of product coordinates will be chosen larger than the total anchors of any bounded-arity relation plus all possible partner anchors and three spare places. Denote the weight of each copy by \(d(z')\), so \(Q'=\mathcal D Q\). These weights are independent of \(w_i\).

Fix \(p\) and split the ordered expansion
\[
                         A_p=\sum_i \sigma_i r_i r_{\bar i}^*
\]
into ordinary and small pairs as in (HR14). Both parts are symmetric, since reversing a pair does not change the choice. These sums are operator bounded separately: the feature synthesis of all \(r_i\) is bounded by the bounded Gram degree on every level, and the coefficient matrix in the intervening index spaces is a signed weighted permutation. In the notation of SG, the ordinary terms use \(w_i=w_{\bar i}=1\). For them (HR23) gives exactly the required column relations (SG5). Therefore SG §§4–6 give bounded symmetric local marks \(B_{\rm ord}\) and a local correction \(C_{\rm ord}\) satisfying
\[
 (B_{\rm ord}+C_{\rm ord})Q'=Q' A_{p,\rm ord},\qquad
            C_{\rm ord}^*Q'=0,\qquad
       |C_{\rm ord}(z',y')|\le C e^{C\lambda_z}.
\]
In detail the ordinary directed row entries into \(\iota(\bar i)\) are \(\sigma_i\langle u_z,r_i\rangle/\kappa\). The symmetric feature matrix has entries \(\sigma_i/\kappa^2\) between \(\iota(i)\) and \(\iota(\bar i)\). The column defect before copying is the multiple \(\sigma_i/\kappa\) of (HR23). The estimates survive uniformly by polynomial counts and (HR1), including the physically zero rows.

## 7. The small singular terms

For these terms we place a bounded **symmetric** entry only at selected copies, paying for the placement losses with the small singular value. The full argument is given to distinguish this from simply dividing either end by \(w_i\) in a bounded matrix.

For each ordered physical pair \(z,y\) with nonzero entry
\[
                L_{zy}=\langle u_z,A_{p,\rm small}u_y\rangle
                         =\sum_{i\ \rm small}
                  \sigma_i\langle u_z,r_i\rangle\langle u_y,r_{\bar i}\rangle ,
\]
choose a joint product location carrying disjoint anchor lists for both participants, all other coordinates zero. Make the same choice for the reverse pair with participants reversed. At \(z=y\) one may simply use one copy and its diagonal for this allocation. Set the corresponding matrix entry of \(B_{\rm small}\) equal to \(L_{zy}/(d(z')d(y'))\). For each pair the two copy indices are fixed by this choice. This symmetric matrix has displacement zero. Its entries are uniformly bounded: \(|L_{zy}|\le C e^{-(1+\lambda_z+\lambda_y)}\) by both feature support and (HR14). The reciprocal weights are each bounded by \(C e^{C\sqrt{1+\lambda_z+\lambda_y}}\). Grid occupancy gives the norm bound. For later use define the finite signed row marginals
\[
          b_{z',y}=\sum_{y'\text{ over }y}
                     d(z') B_{\rm small}(z',y')d(y'),\qquad
                        \sum_{z'\text{ over }z} b_{z',y}=L_{zy}.
\]
Every nonzero such term has its two participants' anchor lists present at the same point. If the two lists belong to the same row and a diagonal was used, use the version with two disjoint lists instead, dividing the total between the two opposite ordered edges. Thus we can and do require disjoint anchor blocks in every nonzero assignment.

On the original rows prescribe the directed entries
\[
          T_{z,\iota(\bar i)}
                    \mathrel{+}=
                 \frac{\sigma_i}{\kappa w_{\bar i}}\langle u_z,r_i\rangle
                                     \quad(i\ {\rm small}).
\]
Each row has uniformly few entries of bounded size. Its synthesis is \(A_{p,\rm small}u_z\), and every used feature partner is within fixed distance of some anchor of \(z\). For the distinguished \(z=\iota(j)\), the path to the partner uses a Gram edge and a reversal. For ordinary rows the path uses the listed support anchor and a reversal. Moreover, as a vector in the original formal frame coordinates,
\[
                 T_{z,\cdot}-L_{z,\cdot}
          =\sum_{i\ \rm small}\frac{\sigma_i}{w_{\bar i}}
             \langle u_z,r_i\rangle
                 \left(\kappa^{-1} e_{\iota(\bar i)}
                               -U^* f_{\bar i}\right).           \tag{HR24}
\]
Consequently (HR23) supplies a list of uniformly short null relations with exact coefficient total \(T_{z,\cdot}-L_{z,\cdot}\) at cost \(C e^{C\lambda_z}\), by (HR1). The relations on the right are on one partner energy each. All their participant anchors have norms \(O(\sqrt{1+\lambda_z})\).

We construct a local correction \(C_{\rm small}\) using scalar entries \(c(z',y')=d(z') C_{\rm small}(z',y')d(y')\). At a single copy of \(z\) assign each entire short relation from (HR24), placing its participants on disjoint anchor blocks from that row and from one another, and setting all unused blocks to zero. Write \(d_{z',y}^*\) for the assigned scalar coefficients with these new locations. The notation is only for this signed relation list. Since its scalar total over \(z'\) is \(T_{z,y}-L_{zy}\), require the following row and column marginals, separately for each physical pair:
\[
 \begin{split}
        \sum_{y'\text{ over }y} c(z',y')
                &=d(z')^2 T_{z,y}-b_{z',y}-d_{z',y}^*,\\
        \sum_{z'\text{ over }z} c(z',y')&=0 .
 \end{split}                                                       \tag{HR25}
\]
The total row marginal vanishes as required. All nondistributed terms occur at joint positions with disjoint anchor sets. They route directly to one common joint position for this pair, by the spare-coordinate swaps of SG §6. The distributed term \(d(z')^2 T_{z,y}\), when nonzero, uses a partner \(y\) with a single anchor close to an anchor of \(z\). Route it first to the free-coordinate origins using the two-edge moves and exponentially weighted subtree sums of SG §6. At each origin move a spare coordinate to the partner anchor as in that argument. Route the result to the same common joint position. Each transfer between left copies uses an alternating path of even length, the two signs cancelling at every intervening right vertex, so each column marginal at every right copy is zero. The remaining total at the common left copy vanishes. The route lengths, normalized coefficients and absolute sums are bounded by \(C e^{C\lambda_z}\) in the bounded region by (HR24) and the polynomial incidence counts. At arbitrarily remote free coordinates the normalized entries are bounded by \(C e^{C\sqrt{1+\lambda_z}}\|T_{z,\cdot}\|_1\) by the same subtree estimate as in SG.

Summing the row relation against \(u_y\) and using \(\sum_y d_{z',y}^* u_y=0\) yields
\[
       (B_{\rm small}+C_{\rm small})Q'=Q' A_{p,\rm small},
                \qquad C_{\rm small}^*Q'=0 .
\]
These are pointwise equations. At each fixed copy bounded occupancy and finite displacement make the sums finite. Each individual physical row meets finitely many relevant partner rows because there are only polynomially many on levels through \(C(1+\lambda_z)\), and the original short relation lists can be taken to have polynomial length by the finite-dimensional norm construction. There is no requirement of uniform original row counts in \(L\).

Add the two lifted systems. This gives (P2) of [PP](../dcet21/lead_pure.md) on the product grid, with a uniform exponential row estimate, bounded local symmetric compression, pure-energy Parseval rows and exponentially decaying unit column. Apply the sufficient direction of PP and [US](../dcet21/unbounded_signed.md). This proves the sufficiency in HR13, and its necessity was proved in Section 4.1. \(\square\)


## 8. Tensor identity directly on mixed power slots

Use the same proof of HR and the full packet scales. Here the formal list at \(P\) uses **only** the following slots, with no projection to single energies required for mixed rows:
\[
                 [a,k]\mapsto L^k v_a\quad(0\le k<K),\qquad
                 [i]\mapsto w_i r_i .
\]
Take \(K\ge2\) an integer bounding the number of levels in every nonzero original support group of Section 2. It can be enlarged by any fixed factor. Choose monomial slots as above or use powers of \(e^{s\min P} e^{-sL}\) in place of \(L\). The mixed short-relation estimate (HR15) is valid with \([a,0]\) for the former slot \([a]_P\). The original packet representatives still have uniformly bounded support; each extra slot has polynomial norm on its own packet and feature support contained in that of its row.

**Lemma HR26.** In the two-leg relation norm of Section 4.3, now using only this mixed list, one has
\[
           \sum_a \big([a,k]\otimes[a,l]-[a,l]\otimes[a,k]\big)
                                            \equiv0
                                  \qquad(0\le k,l<K).              \tag{HR26}
\]
A uniform bound on the arity in either leg suffices. The certificate length is polynomial in \(1+\min P\) and its total coefficient cost at most \(C e^{C\min P}\). The same conclusion holds for slots obtained by uniformly smooth functions of the generator at bounded derivative orders, with corresponding growth bounds on these functions and their derivatives.

**Proof.** For each \(k\), take a symmetric finite-propagation selector \(S_{P,k}\) satisfying \(S_{P,k}J=J\Pi_P L^k\) by the argument of (HR16). Its norm is at most \(C e^{C\min P}\) since multiplying the smooth packet cutoff by the \(k\)-th power costs only a fixed polynomial in \(1+\min P\) through any required derivative order. The alternative rescaled heat powers satisfy the same estimate. Put \(q_x^k=\sum_a\rho_{xP,a}[a,k]\), with the same coefficient columns of (HR5) for every \(k\). Thus its synthesis is \(L^k w_{xP}\), and its coefficient one-norms have polynomial square-sum as in (HR6).

To avoid any assumption that the hidden step matrices commute, use a single chosen \(k\) and the null relation
\[
       N_x^k=\sum_y (S_{P,k})_{xy} q_y^0-q_x^k .
\]
The supports are uniformly short by the degree bound and (HR5). The squared coefficient one-norms sum to at most \(C e^{C\min P}\) by bounded degree, the operator norm bound and (HR6). For \(l=0\) tensor these relations on the right by \(q_x^0\) and sum over \(x\). The sum of the first terms is symmetric in the tensor legs, by symmetry of \(S_{P,k}\). The remaining tensor is \(\sum_a[a,k]\otimes[a,0]\) by (HR5). This proves the claim for \(l=0\).

For general \(k,l\), take a selector \(S_{P,k+l}\) as well, defining an auxiliary formal vector \(q_x^{k+l}\) in terms of the available mixed slots. In fact if \(k+l\ge K\), for each \(a\) interpolate \(z^{k+l}\) on the at most \(K\) levels occupied by \(v_a\) using a polynomial of degree at most \(K-1\). Let \(\widetilde e_a^{k+l}\) be the resulting linear combination of \([a,j]\). The coefficients are polynomially bounded in \(1+\min P\), with no inverse gap. For example divide \(z^{k+l}\) by the monic product of the linear factors at those distinct nodes; the remainder uses only fixed-degree polynomial combinations of the nodes. In the rescaled-heat convention take those scalar heat values as the nodes. Put \(q_x^{k+l}=\sum_a\rho_{xP,a}\widetilde e_a^{k+l}\), using \([a,k+l]\) itself when it is available. More generally use smooth Newton interpolation on the compact packet with fixed derivative bounds, as in [DI1](../equivalence_20261227b/degree_times_interval.md). In all cases its physical synthesis is \(L^{k+l}w_{xP}\) or the corresponding product of the scalar functions.

The additional vectors
\[
                Z_x^{k,l}=\sum_y (S_{P,k})_{xy} q_y^l-q_x^{k+l}
\]
are short nulls with the same estimates. Indeed the synthesis of the first term is \(L^l\Pi_P J^* S_{P,k}e_x=L^{k+l}w_{xP}\), and no product of two hidden selector matrices is used. Consequently
\[
 \sum_a [a,k]\otimes[a,l]
     =\sum_x q_x^k\otimes q_x^l
     \equiv \sum_{x,y} (S_{P,k})_{xy}q_y^0\otimes q_x^l
     \equiv \sum_y q_y^0\otimes q_y^{k+l}.
\]
Repeating with \(k,l\) reversed produces the same tensor on the right. Shortness in either leg and the scalar estimates follow by Cauchy–Schwarz on the square sums already proved. In the finite-dimensional tensor space the compact unit ball of the relation norm gives a polynomial certificate count by convex hull reduction, exactly as in Section 1. This proves HR26. \(\square\)

**Additional one-leg formula.** Summing \(N_x^k\) against \(\langle w_x,u\rangle\) gives
\[
              \sum_a[a,k]\langle v_a,u\rangle
                        \equiv \sum_a[a,0]\langle v_a,L^k u\rangle
                                     \qquad (u\in H_P).            \tag{HR27}
\]
The cost is \(C e^{C\min P}\|u\|\). Applying (HR15) after moving a power through the corresponding mixed coefficients gives the analogous identities with a letter. In particular from the marked selector in (HR16) the same calculation with \(H_x^P\) and \(E_x^P\) gives, for a unit input \(u\in H_\mu\),
\[
             \sum_a [a,k]\langle v_a,A_pu\rangle
                            \equiv L_{\rm feat}^k Y_P^p u ,         \tag{HR28}
\]
where \(L_{\rm feat}\) is diagonal with value \(\lambda_i\) on slot \([i]\). Explicitly, in (HR17) replace \(q_{yP}\) by \(q_y^k\) and \(Y_P^p\) by \(L_{\rm feat}^kY_P^p\). This is a null because synthesis in both terms applies the same scalar function after projection to the packet. Replace \(E_x^P\) by \(\sum_y(S_P)_{xy}q_y^k-q_x^k\) and sum against the same marked coefficients. Symmetry and (HR5) give (HR28) after addition. A general input follows as before. These equalities require no pure slots and no separation inside the packet.
