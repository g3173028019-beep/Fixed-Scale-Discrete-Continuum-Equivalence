# UT. Signed resolutions suffice for a positive comparison

## 1. The class and answer

The intrinsic criterion [UB](unbounded.md) uses a positive resolution of the reached space. Here we remove positivity. Under a full gradient rank point the resulting criterion still has the sharp dimension bounds (UB3). This extension permits linear polynomial identities in place of sums of squares.

Use the all-order high-time-rank regimes, smooth observations, and notation of UB. Assume the observed gradient algebra has rank \(d\) at some point. A signed resolution consists of real self-adjoint \(R_\alpha\ne0\) on the reached space, each supported on a single energy, represented by loops as in (UB1) with the same bounded length and bounded reuse requirements. Require
\[
      \sum_\alpha R_\alpha=I,\qquad \|R_\alpha\|\le C_0,\qquad
                          \operatorname{rank} R_\alpha\le m       \tag{UT1}
\]
with finite uniform constants. Strong sums are meant. There is no sign restriction. For nonsymmetric real matrices one can first symmetrize at the expense of doubling the rank bound and including adjoints among the allowed edge tests.

Let \(U_\alpha\) be the orthogonal projection onto the range of \(R_\alpha\). Write \(E_\alpha\) for that range. Take the degree bound and the actual reachable dimensions of UB using arrows \(U_\beta M_p U_\alpha:E_\alpha\to E_\beta\), for \(0\le p\le b\), including also the extra self-adjoint diagonal arrows \(R_\alpha|_{E_\alpha}\) in the reachable-dimension calculation. Their addition does not affect the neighbor relation. At this point \(\sum U_\alpha\) need not be the identity. The edge test is equivalently \(R_\beta M_p R_\alpha\ne0\), since the \(R\)'s are self-adjoint.

**Theorem UT.** A finite minimum exists exactly when
\[
           \Delta=\sup_\alpha\#\{\beta: R_\beta M_p R_\alpha
                 \ne0\ \text{for some}\ 0\le p\le b\}<\infty .
\]
If so, writing \(\delta\) for the upper uniform exponent of the actual reachable dimensions just defined,
\[
      d\le\delta\le 2d-1,\qquad
          \max(d+1,\lceil\delta\rceil)\le n_*
                                 \le\lfloor\delta\rfloor+1 .       \tag{UT2}
\]
The critical tests of UB still apply, including the logarithmic sufficient bound and the necessary dyadic sum based at the unit. Under the null-direction hypothesis of [UV](unbounded_symbol.md) the minimum is \(d+1\). The constants can depend on the chosen signed resolution.

**Proof plan.** The projections \(U_\alpha\) are measured short products but can fail to sum to the identity. A norm approximation by itself would only recover approximately the requested observations. Sections 2–3 construct a new exact positive resolution by finite polynomials, with final correction on pairs of slots. Section 4 compares the reachable dimensions of the two systems.

## 2. Before normalizing

The orthogonal projections \(U_\alpha\) are polynomials of degree at most \(m\) in \(R_\alpha\) with zero constant term, by interpolation at its finitely many distinct nonzero eigenvalues and at zero. Thus they have bounded length and bounded reuse in (UB1). In detail, expanding a product of boundedly many loops into paths preserves bounded length. A resulting path has boundedly many factorizations into such paths by cutting the indicated letter positions and allowing empty lengths. Every factor specification, even a length-zero projection, allows only boundedly many choices of its original index by bounded reuse. This reasoning will also apply below to sums indexed by a bounded number of intermediate slots with unbounded total choices.

The necessity in UB, Sections 2–3, used only row locality of the chosen operators, their bounded reuse and the rank bound to prove \(\Delta<\infty\), \(D(k)\le C(1+k)^n\) and the dyadic necessary bound. Apply it directly to \(U_\alpha\) in place of \(G_\alpha\), allowing also the extra diagonal arrows since both \(U_\alpha\) and \(R_\alpha\) have short loop representations. The unit slot has \(U_o1=1\). Those arguments do not require resolution of the identity. In particular (UB4), (UB6) and (UB7) apply.

Assume henceforth \(\Delta<\infty\). Color the graph with at most \(\Delta\) colors, so that distinct ranges within a color are orthogonal. Put
\[
  Wu=(U_\alpha u)_\alpha,\quad
  B=\bigoplus_\alpha R_\alpha|_{E_\alpha},\quad
  S=W^*W,\qquad A=WW^* .
\]
We have \(W^*BW=I\), and
\[
                   C_0^{-1}I\le S\le\Delta I .
\]
Indeed the upper bound uses the colors, and the lower follows by \(\langle Wu,BWu\rangle=\|u\|^2\). Each energy has only finitely many slots by the color bound and finite spectral multiplicity.

Multiplication sends each \(E_\alpha\) into the sum of the neighboring \(E_\beta\) by (UT1). Thus the argument of UB, Section 4, gives the interpolation cost for **all** short loops on each \(E_\alpha\). To apply the weak frame hypothesis of V carefully, an arbitrary normalized global Parseval frame might mix all the \(E_\alpha\)'s. Instead use the family \(W^* e_{\alpha,j}\) for an orthonormal basis in each slot. It is a frame on each energy with bounds \(C_0^{-1},\Delta\) and each individual vector has the prescribed finite spectral sparsity after every gradient-algebra multiplication. The proof of [V](lead_valence.md) needs no exact Parseval identity. Spanning holds by the lower bound. In (V4) the sum of squared norms of the frame at each energy is at most \(\Delta\) times its dimension, and the Hilbert–Schmidt norm squared is at most \(C_0\) times the frame sum of squared output norms. These change only the fixed constant. Hence the reached kernel is positive and V's differential count holds. Applying the color argument of (UB9)–(UB10) with terminal operators \(U_\beta\) now shows
\[
                           D(k)\le C(1+k)^{2d-1}.                 \tag{UT3}
\]
In particular from any fixed initial slot the number of possible final slots reachable by a nonzero product of at most \(k\) arrows is at most this same bound. Since the set of arrows is closed under adjoints the same estimate holds in reverse.

The lower bound \(D_o(k)\gtrsim(1+k)^d\) follows by the comparison in Section 4, or by including the extra diagonal arrows explicitly between consecutive letter arrows.

## 3. Exact positive normalization

Write \(a=C_0^{-1},\, b_*=\Delta,\ \sigma=1/(2b_*)\). Thus \(\operatorname{spec} S\subset[a,b_*]\) and \(\operatorname{spec} A\subset\{0\}\cup[a,b_*]\). Fix \(K\) large with \(C_0^2/(4K^2)<\sigma/4\). For all sufficiently large integers \(N\) there are real polynomials \(g_N,u_N\) of degree at most \(N\) with
\[
   u_N(0)=K,\qquad
   \max_{[a,b_*]}\left(|u_N(t)|+
      \left|g_N(t)-\sqrt{1/t-\sigma}\right|\right)
                                         \le C e^{-cN}.
\]
Indeed take \(u_N(t)=K(1-t/b_*)^N\). The square root has a holomorphic branch on the open disk of radius \(b_*\) centered at \(b_*\) since the only zero and pole of the squared expression are \(2b_*\) and zero. Taylor expansion at that center yields the geometric bound. Drop subscripts \(N\). Define
\[
 \begin{split}
    p(t)&=1-t(g(t)^2+u(t)^2+\sigma),\qquad q(t)=p(t)-u(t)/K,\\
    P&=g(A)^2+u(A)^2+\sigma I+\tfrac12\big(Bp(A)+p(A)B\big).
 \end{split}
\]
Then \(q(0)=0\) and \(\|q(A)\|\le C e^{-cN}\). The identity \(A W=W S\) and \(W^* B W=I\) imply the **exact** equality
\[
                              W^*P W=I .                         \tag{UT4}
\]
The off-range issue at \(0\) matters, since \(p(0)=1\). Completing a square gives
\[
    P=g(A)^2+(u(A)+B/(2K))^2+
      \sigma I-B^2/(4K^2)+\tfrac12(Bq(A)+q(A)B).                 \tag{UT5}
\]
The first two squares are finite products on the slot space. For either of the two self-adjoint factors \(D\), put \((D W)_\alpha^*(D W)_\alpha\) into the new resolution at each index. These are positive operators of rank at most \(m\). The final correction in (UT5) needs a separate argument.

Write \(Z=(Bq(A)+q(A)B)/2\). A nonzero block \(Z_{\beta\alpha}\) requires a path of nonzero product in the **identity** arrows through length \(2N+1\) from \(\alpha\) to \(\beta\). This follows from the block formula for \(A=WW^*\), which is exactly the identity arrow \(U_\beta U_\alpha|_{E_\alpha}\). By (UT3) each row or column has at most \(C(1+N)^{2d-1}\) such blocks. Each has norm at most \(C e^{-cN}\). Thus for one fixed sufficiently large \(N\) all block row sums of norms are at most \(\sigma/4\).

For each nonzero off-diagonal pair \(\{\alpha,\beta\}\) put \(Z_{\beta\alpha},Z_{\alpha\beta}\) in the two off-diagonal entries of a matrix on \(E_\alpha\oplus E_\beta\), with both diagonal blocks equal to \(\|Z_{\beta\alpha}\|\) times their respective identities. This is positive by Cauchy–Schwarz. Subtract the cost of these diagonal terms from the last line of (UT5) as well as using the specified \(Z_{\alpha\alpha}\). The remaining diagonal blocks are positive by the choices of \(K,N\). Pull all these pair and diagonal matrices back by \(W\) on their indicated components. The resulting operators have rank at most \(2m\). All constructions use only slots of a single energy at a time because \(A\) and \(B\) do. The sum of the resulting operators, including the earlier squares, is \(I\) by (UT4). This is a strong sum of positive operators, for instance first summing the finitely many slots at each energy. Omit zero operators.

Each new operator has a bounded-length loop expression with bounded reuse as in Section 2. More explicitly, pulled-back blocks of powers of \(A\) are products of the \(U\)'s, with \(B\) inserting \(R\) at its own slot. Every term in a square contains the \(U\) or \(R\) for the outer slot where that square was split. The pair correction terms involving only a single \(U_\alpha\) can be reused once for each partner, and this number is bounded by (UT3) at the chosen fixed \(N\). Diagonal terms are of the same kind. All other terms are finite sums of bounded products of the old loops with the designated slot appearing in the product. Cutting paths as in Section 2 establishes bounded reuse. This proves that the new family satisfies the full positive resolution definition of UB.


## 4. Comparing the two systems

Use the enlarged path list in Section 1, allowing also the indicated diagonal \(R_\alpha|_{E_\alpha}\) as a single arrow. The necessity estimate with those arrows follows by (UB1), since unprojected rows are still carried to a bounded-radius span. The color proof of (UT3) is unchanged. Every new slot \(j\) constructed in Section 3 has an anchor set \(C_j\) of at most \(C_N\) old slots whose ranges sum to a space containing its range. Indeed in the two squares use the support of the corresponding row of \(D\), including the diagonal, and in pair and diagonal corrections use the indicated slots. Each old slot occurs in at most \(C_N\) anchor sets by degree and the fixed choice of \(N\). Hence the new valence is also bounded. If two new slots interact, at least one old pair in the corresponding anchors interacts. This suffices for finite-dimensional comparison by UB.

For the exponent, let \(G_j\) denote the new positive operators. Each is a finite combination of operators
\[
               W_\beta^* T_l\cdots T_1 W_\alpha,\qquad
                     \alpha,\beta\in C_j,\qquad l\le C_N ,       \tag{UT6}
\]
where \(W_\alpha\) is the \(\alpha\)-coordinate map of \(W\). This follows directly from (UT5) and the construction of its positive terms. The extra diagonal \(R\) arrows account for \(B\). The endpoints of each product are in the named anchor set by taking, if needed, every old slot within a bounded graph distance of the original anchor. Such enlargement preserves bounded incidence. Since \(\operatorname{rank}G_j\le2m\), its square root is an interpolating polynomial of degree at most \(2m\) with zero constant term. Products of (UT6) concatenate via \(W_\beta W_\alpha^*=U_\beta U_\alpha|_{E_\alpha}\), an old identity arrow. Thus (UT6) also holds for the square roots with adjusted fixed constants.

A new product of at most \(k\) arrows expands accordingly, with each intermediate \(W_\beta M_p W_\alpha^*\) an old letter arrow. Forgetting the final new slot, all outputs lie in the sum of old synthesized ranges reached from the bounded number of old starting slots through \(C'_N(1+k)\) old arrows. This has dimension at most \(C_N D(C'_N(1+k))\). Remembering the final new slots costs a factor of at most their color count, since different ranges in a color are orthogonal. The resulting uniform estimate is therefore
\[
                       D_{\rm new}(k)\le C D(C'(1+k)).
\]
The same holds starting at the unit by the same argument. Hence \(\delta_{\rm new}\le\delta\), and UB gives \(\delta_{\rm new}\ge d\) and the desired upper bound in (UT2), including the logarithmic refinement. Alternatively \(D_o(k)\gtrsim(1+k)^d\) follows directly in the old system by expanding \(I=W^* B W\) between consecutive multiplications. Indeed a word from the unit acting by successive \(M_p\) uses at most two old arrows per letter, one for the multiplier and one for \(B\). An application of \(L\) takes at most two arrows as well, since the scalar can be absorbed at the starting slot.
 
Under the finite null-direction test, the proof of UV, Sections 2–4, applies in the original windows because their valence is bounded and the normalization uses only bounded-length loops. All extended paths obey the same reduced derivative count. Hence \(\delta=d\). This completes the proof.
