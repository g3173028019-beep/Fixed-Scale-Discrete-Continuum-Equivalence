# Review and strengthening of local spectral collapse

I find [SC and SCQ](focus_collapse.md) valid for reversible steps including those with negative spectrum. The strongest extra consequence below concerns **actual local pieces of bounded radius**. At critical growth a positive density of these pieces have a nonzero singular value for the full outgoing step as small as \(\exp(-cR^2)\). In particular a finite alphabet of arbitrary real transition probabilities is impossible, without an arithmetic assumption. There are also a nearly full reached-rank version of the spectral bound, pointwise arithmetic costs and a growth restriction above the critical exponent.

## 1. Audit of SC and SCQ

Use the notation \(m=3d+1\), \(F=H(S)\), \(D=\dim F\), \(e=e_1(S)\), \(H=J^*|_F\) and \(B=E_F P|_F\) from SC. The phase identity needed on all site inputs is \(J^*MP=T K J^*\), obtained by adjointing the opposite signed identity \(PM^*J=JKT^{-1}\). For a finite \(S\), \(F=\operatorname{ran}(\mathbf1_S J)\) is closed and is the orthogonal complement of the kernel of \(J^*\) on that set. No inverse norm estimate for \(H\) is used.

The exterior output of \(P|_F\) factors through the values on the inner frontier. In the interior the difference between \(P\mathbf1_S Jh\) and \(JKh\) vanishes for any lift \(h\). Projecting to \(F^\perp\) within \(S\) therefore loses at most the same number of dimensions. This gives the common space \(F_0\) of codimension at most \(2e\), independent of the chosen phase. On it \(H B=K H\), so \(B|_{F_0}\) is injective even when \(B\) is indefinite. For \(v\in B F_0\), \(H A v=T H v\) and \(H A^*v=T^{-1}H v\). Restrict further by \(Av\in B F_0\), of additional codimension at most \(2e\), to get \(A^*Av=v\). Extending this isometry gives the unitary with (SC3).

The shifts have total length \(4k\) in the Gaussian identity, costing \(24ke\). The two heat factors on each side cost another \(8e\). The exponent follows from
\[
                Q(p-k\nu)+Q(p+k\nu)=2Q(p)+2k^2 Q(\nu).
\]
The two lower singular estimates in (SC4) are both strict because the removed subspace includes all singular values equal to the threshold. The first one also ensures the intermediate vector is nonzero. Passing to the actual matrix loses at most \(2e\) for \(F_0\), then at most \(2e\) for orthogonality to \(\ker P_{SS}\). The latter count uses \(E_F(\ker P_{SS})\perp B F_0\) by self-adjointness. Trivial intersection alone would not imply this projection estimate. The total loss is \((12k+8)e\) as claimed. The argument concerns absolute eigenvalues; replacing them by positive eigenvalues of \(P_{SS}\) would require additional justification.

The characteristic-polynomial coefficient in SCQ is the product of the nonzero eigenvalues up to sign, even for an arbitrarily large kernel. Similarity by the diagonal mass weights cancels on each principal minor. Rational row clearing and the number-field norm bound both follow. Section 4 below gives a sharper form using just one nonsingular maximal principal minor.

## 2. Almost the entire reached rank collapses

For each basis direction take the unitary of (SC3), and let \(V_z\) be a fixed ordered product of the integer powers for \(z\in\mathbb Z^d\). Telescoping (SC3) gives
\[
 \operatorname{rank}(H V_z-T_z H),\
 \operatorname{rank}(H V_z^{-1}-T_{-z} H)
                                 \le 6 |z|_1 e .
\]
The unitaries themselves need not commute. Put \(\gamma=\min_{\|x\|_2=1}Q(x)>0\).

**Proposition SCF.** For every \(D>0\), integer \(k\ge1\), there is a subspace \(L\) of vectors supported on \(S\) and orthogonal to \(\ker P_{SS}\) with
\[
 \dim L\ \ge\
     D-C D\left(\frac{k e}{D}\right)^{d/(2d+1)}-4e,\qquad
 \|Pu\|\le e^{-\gamma k^2/2}\|u\|\qquad(u\in L).               \tag{C1}
\]
As in SC, this bounds from below the number of nonzero singular values below or equal to the displayed threshold of both \(P_{SS}\) and the rectangular full outgoing map \(P\mathbf1_S\) on site inputs at \(S\). In a critical-growth ball of SC, for every fixed \(\eta>0\) at least \((1-\eta)D(S)\) such singular values have size at most \(e^{-c_\eta R^2}\) for all large \(R\). If \(k=o(R)\), the loss is \(o(D(S))\).

**Proof.** Take \(N\ge1\) and \(z\in\{0,\ldots,N-1\}^d\). Write \(B_z=V_{2kz} B V_{2kz}^{-1}\). The smooth identity obtained by adding two quadratic forms about their midpoint is
\[
 (T_{2kz}K T_{-2kz})(T_{2kz'}K T_{-2kz'})
   =e^{-2k^2 Q(z-z')} T_{k(z+z')} K^2 T_{-k(z+z')}.
\]
Consequently
\[
 \operatorname{rank}\left(
 B_z B_{z'}-e^{-2k^2 Q(z-z')}
              V_{k(z+z')}B^2 V_{k(z+z')}^{-1}\right)
                                      \le C_d k N e.             \tag{C2}
\]
Indeed multiply on the left by the injective \(H\) and telescope both sides. This uses no commutation or sign information on the finite matrices.

Let \(\Pi_z\) be the orthogonal projection onto the absolute eigenvalues of \(B_z\) greater than \(t=e^{-\gamma k^2/2}\), of common rank \(b\). With \(C_z\) the inverse of \(B_z\) there extended by zero, \(\Pi_z\Pi_{z'}=C_z B_z B_{z'} C_{z'}\). For \(z\ne z'\), (C2) expresses this product as a matrix of rank at most \(C_d k N e\) plus one of norm at most
\[
       t^{-2}e^{-2k^2 Q(z-z')}
                       \le e^{-\gamma k^2\|z-z'\|_2^2}.
\]
The product is also a contraction of rank at most \(b\). The singular-value variational principle gives
\[
 \operatorname{tr}(\Pi_z\Pi_{z'})
     =\|\Pi_z\Pi_{z'}\|_{\rm HS}^2
       \le C_d k N e+b e^{-2\gamma k^2\|z-z'\|_2^2}.
\]
Write \(M=N^d\). By the trace Cauchy–Schwarz inequality and the summable Gaussian on the difference lattice,
\[
   (M b)^2/D
       \le\operatorname{tr}\left(\sum_z \Pi_z\right)^2
       \le C_{\gamma,d} M b + C_d M^2 k N e .
\]
Here the middle expression means the trace of the square. Thus
\(b\le C(D/N^d+\sqrt{DkNe})\). If \(0<ke<D\), take \(N\) comparable to \((D/(ke))^{1/(2d+1)}\). If \(ke\ge D\) the bound is trivial. If \(e=0\), one may let \(N\) grow without bound, giving \(b=0\). The small singular space of \(B\) therefore has dimension at least \(D-C D(ke/D)^{d/(2d+1)}\). The two restrictions in the proof of SC cost at most \(4e\) and give (C1). Since \(\ker(P\mathbf1_S|_{\mathbb C^S})\subseteq\ker P_{SS}\), the outgoing assertion follows as well. \(\square\)

## 3. Bounded-radius near-null vectors and the finite-alphabet obstruction

**Theorem SCL.** In the setting of SC the test balls \(S=B_s(x)\) contain at least \(c R^m\) nonempty subsets \(A_i\) of uniformly bounded graph diameter and cardinality, pairwise at graph distance greater than two. For each there is a unit vector \(u_i\) supported on \(A_i\), orthogonal to \(\ker P_{A_i A_i}\), such that
\[
               0<\|P_{A_i A_i}u_i\|\le\|P u_i\|
                                     \le e^{-c' R^2}.             \tag{C3}
\]
All norms here use symmetric counting coordinates. The full images \(P u_i\) have disjoint supports. Each actual compression \(P_{A_i A_i}\) has a nonzero absolute eigenvalue at most \(e^{-c' R^2}\). Constants, in particular the size bound on the pieces, are fixed independently of \(R\).

Consequently **no comparison at the critical exponent can have a finite alphabet of transition probabilities**, even if these probabilities are arbitrary real numbers. More strongly, for any fixed finite alphabet there are at least \(c R^m\) distinct rows in each large test ball containing a transition outside that alphabet. The same conclusion holds for an alphabet of symmetric counting entries. No algebraicity or uniform lower bound on positive transition values is required.

**Proof.** The proof of SC already supplies a subspace \(L\subseteq(\ker P_{SS})^\perp\) of dimension \(b\ge c_0R^m\) on which \(\|Pu\|\le\tau\|u\|\), \(\tau=e^{-c'R^2}\). In particular \(b\ge c_1|S|\) by the critical growth bound. One may also use (C1).

Use on \(S\) the graph joining vertices at original distance at most two, allowing paths through the exterior to compute that distance. Fix \(0<\eta<c_1/4\). In any induced subgraph on the remaining sites, every radius-\(j\) ball has at most \(C(1+2j)^m\) sites. Choose an integer \(L_*\) with \((1+\eta)^{L_*}>C(1+2L_*)^m\). Starting at any remaining vertex, for some \(0\le j<L_*\) its next sphere has cardinality at most \(\eta\) times that of its \(j\)-ball, since otherwise all sizes would increase by factors larger than \(1+\eta\). Retain the \(j\)-ball as a piece \(A_i\), discard the next sphere into \(Z\), remove both and continue in the remaining induced graph. The pieces have original diameter at most \(4L_*\), size at most \(M_*=C(1+2L_*)^m\), and mutual distance greater than two. At termination \(G=S\setminus Z=\bigsqcup_i A_i\) and \(|Z|\le\eta |S|\).

Pass from \(L\) to vectors supported in \(G\), losing at most \(|Z|\) dimensions. Embedded by zero extension, \(\ker P_{GG}\) maps under \(P_{SS}\) into \(\mathbb C^Z\). Hence its quotient by \(\ker P_{GG}\cap\ker P_{SS}\) has dimension at most \(|Z|\). Requiring orthogonality to all of \(\ker P_{GG}\) therefore costs at most another \(|Z|\) dimensions, because the original vectors were orthogonal to \(\ker P_{SS}\). There remains a subspace of dimension at least \(b/2\) with the full norm estimate inside
\[
  \mathbb C^G\ominus\ker P_{GG}
        =\bigoplus_i \left(\mathbb C^{A_i}\ominus
                                             \ker P_{A_i A_i}\right).
\]
The quadratic form \(\|Pu\|^2\) on this displayed space is a direct sum over the pieces since their outgoing supports are disjoint. Each summand is positive definite by the definition of its domain. The variational principle gives at least \(b/2\) eigenvalues in \((0,\tau^2]\) for the direct sum, so at least \(b/(2M_*)\) pieces have such a direction. This proves (C3). On each selected piece the same vector gives a positive singular value at most \(\tau\) for \(P_{A_i A_i}\) by min–max off its kernel.

In probability coordinates there are only finitely many matrices of size at most \(M_*\) over a fixed finite alphabet with zero adjoined. Their nonzero absolute eigenvalues have a common positive lower bound if any occur. The same eigenvalues occur in counting coordinates by diagonal similarity. Thus for large \(R\) every selected piece contains an entry outside the alphabet. Disjointness gives the asserted row count. This proves SCL. \(\square\)

The argument also excludes any class of local matrices of these bounded sizes whose nonzero absolute eigenvalues are uniformly bounded away from zero. A lower bound on the positive **entries** alone does not give this property. For example, the symmetric stochastic two-state matrix with first row \((1/2+\epsilon,1/2-\epsilon)\) has second eigenvalue \(2\epsilon\). No contradiction is inferred from an entry floor alone.

## 4. Pointwise arithmetic strengthening

For a finite Hermitian contraction \(A\) of rank \(r>0\), write \(A=U\Lambda U^*\) with \(U\) an isometry of \(r\) columns and \(\Lambda\) the invertible diagonal of its nonzero eigenvalues. Every principal minor of order \(r\) satisfies
\[
             \det A_{II}=\det\Lambda\,|\det U_I|^2 .
\]
At least one is nonzero, and each has absolute value at most \(|\det\Lambda|\). This proves the claim without sign cancellation for indefinite steps. For a principal compression of \(P\) the identity bounds the corresponding probability-coordinate determinants by similarity.

If the entries in such a principal compression are rational, choose a nonsingular principal minor of maximal order and clear just the rows of that minor. With \(L_y\) clearing the row denominators as in SCQ, we obtain
\[
        -\log|\det\Lambda|\ \le\ \sum_{y\in I}\log L_y .          \tag{C4}
\]
For entries in a fixed number field \(K_0\), use the same minor with each row cleared into algebraic integers, and set
\[
   h_y=1+\log L_y+
      \sum_\iota \log\max(1,\max_z|\iota(P_{yz})|).
\]
The absolute value of the cleared determinant under a conjugate embedding is at most \(\prod_{y\in I} L_y(1+\Delta)\max(1,\max_z|\iota(P_{yz})|)\) by the row norm bound. Its field norm is a nonzero integer. Hence \(-\log|\det\Lambda|\le C_{K_0,\Delta}\sum_{y\in I}h_y\). Only one minor is needed, with no combinatorial factor from summing characteristic coefficients.

Apply these bounds on the pieces of SCL. The nonzero eigenvalues have modulus at most one, and one has modulus at most \(e^{-c'R^2}\). Thus **at least \(cR^m\) individual rows** in \(S\) have
\[
            \log L_y\ge c''R^2 \quad\text{in the rational case},
 \qquad    h_y\ge c''R^2 \quad\text{in the fixed-field case}.     \tag{C5}
\]
This excludes paying (SC6) by a vanishing fraction of exceptionally large denominators. If some entries lie outside the field, count those rows as having infinite cost; the same conclusion holds. It suffices to clear entries inside the bounded principal pieces for the estimates on each such piece.

## 5. Above the critical exponent

The original estimate (SC5) works at any volume growth. It gives a restriction at \(n=14\) for the four-torus even when no significant share of the **whole** local spectrum is reached.

For any finite \(S\) let
\[
  \mathcal L(S)=-\log\prod_{\lambda\ne0}|\lambda(P_{SS})|,
    \qquad
  N_S(t)=\#\{\lambda:0<|\lambda(P_{SS})|\le t\},
\]
with the empty product one. For every integer \(k\ge1\), (SC5) gives
\[
       D(S)\le C(k+1)e+2N_S(e^{-a k^2})
              \le C(k+1)e+\frac{2\mathcal L(S)}{a k^2},\qquad
                        a=Q(\nu)>0.                              \tag{C6}
\]
Balancing the two terms by a rounded positive integer gives
\[
        D(S)\le C'\big(e+e^{2/3}\mathcal L(S)^{1/3}\big).        \tag{C7}
\]
If \(e=0\), taking \(k\to\infty\) in (C6) gives \(D(S)=0\). These estimates allow arbitrary nullity and signs.

Take any graph center and a radius \(s\in[R,2R]\) with \(e_1(B_s)\le 2V(2R)/R\). Suppose some uniform \(A\ge1\) satisfies \(\mathcal L(B)\le A|B|\) on balls. This holds for a finite alphabet in any fixed number field by (C4) and its norm version. Then every center satisfies
\[
     D(B_R(x))\le C_A R^{-2/3}V(2R).
\]
The KF roots give \(V(2R)\ge c_A R^{m+2/3}\). In particular the uniform polynomial growth exponent is at least \(13+2/3\) in dimension four under this arithmetic hypothesis. If there is a placement in fourteen coordinates with that hypothesis, then
\[
             D(B_R(x))=O(R^{13+1/3})\quad\text{uniformly in }x.  \tag{C8}
\]
Choose the KF roots with \(D(B_{\lfloor R/2\rfloor}(x))\gtrsim R^m\) at the inner half radius. They satisfy \(|B_R(x)|\gtrsim R^{m+2/3}\) by applying the shell argument at that half radius. Thus the reached row rank in \(B_R(x)\) divided by its number of sites is at most \(O(R^{-1/3})\) there. In fact it is \(O(R^{-2/3})\) on those tests when the denominator in the ratio counts the outer ball \(B_{2R}(x)\). More explicitly, the argument giving (C7) uses only \(|B_{2R}(x)|\) in place of \(V(2R)\), so
\[
           D(B_R(x))\le C_A R^{-2/3}|B_{2R}(x)|.
\]
The comparison of inner and outer balls is intentional, since no uniform doubling of the particular graph is assumed.

More generally if for some fixed \(\alpha>0\) one has a uniform estimate
\[
             N_S(t)\le C\big(e_1(S)+|S|t^\alpha\big)
\]
on all balls and all \(0<t<1\), then take \(k=\lceil C_1\sqrt{\log(2+R)}\rceil\) in (C6), with \(a\alpha C_1^2\ge1\). The same choice of a shell gives
\[
  D(B_R(x))\le C'
       \frac{\sqrt{\log(2+R)}}R |B_{2R}(x)|,\qquad
  V(2R)\ge c\,\frac{R^{m+1}}{\sqrt{\log(2+R)}} .                 \tag{C9}
\]
Thus the uniform polynomial growth exponent is at least \(m+1\) under this small-spectrum bound. Under a uniform gap for nonzero absolute eigenvalues of all ball compressions, a fixed \(k\) suffices and the logarithmic loss disappears. These are conditional results. The compact multiplier errors on their own have not been shown to imply either estimate.

For completeness, a concrete restriction in Euclidean dimension \(m+1\) without any arithmetic hypothesis follows from (C6). If one has a sequence of centers with \(D(B_R(x))\ge b_R R^m\), \(b_R\to\infty\), choose the same good shell with \(e\le C R^m\). Taking \(k\) a sufficiently small fixed multiple of \(b_R\), rounded down, forces at least \(c b_R R^m\) nonzero absolute eigenvalues at most \(e^{-c'b_R^2}\) in that compression. The KF lower count alone only gives \(b_R\gtrsim1\). Thus the case of a bounded reached rank ratio \(D(B_R)/R^m\) is still an obstruction to extending SC unconditionally to dimension fourteen.

## 6. Scope

The local restrictions use no bound on spectral labels per row and no assumed correspondence between smooth points and sites. The finite-alphabet exclusion already applies to arbitrary real alphabets at \(n=13\), and the row height bound is stronger in the arithmetic case. Neither excludes variable transition entries with many small local nonzero singular values. The unrestricted Euclidean gap \(13\) through \(15\) for the first four-torus phases is unchanged.
