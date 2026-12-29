# RL. Projection leakage on the same four-manifold at every large radius

## 1. A second rank law

Use the fixed metric, time list and notation of [RK](ranktwo.md). Let \(K_t=K_t^1\otimes K_t^2\) denote the two-factor heat, with the fixed second scale included. Write \(f_1,f_2\) for the first odd letters on the two factors and \(M_b\) for multiplication by \(b\). Let \(\mathcal P\) denote the closed propagated pair space at the indicated cutoff.

**Theorem RL1.** On the 16-mode band of [U4+](../dcet2/upper_four.md), the minimal dimension approximating all the compressed three-letter columns
\[
              K_u\Pi_{\mathcal P} M_b K_s(vw),
      \qquad u,s\in\mathcal S,\quad b,v,w\in V_5
\]
with \(b,v,w\) in their unit balls to error \(e^{-D}\) in Hilbert norm is \(\Theta(K_1(D)^2)\). This is an exact estimate up to constants at every sufficiently large \(D\). The Gram matrix of these columns would involve six observations, but the individual compressed columns are fixed by five. Their lifts without projection can have different Gram matrices.

**Proof of the upper bound.** By U4+, the pair space is the tensor product of the two factor spaces of all even functions plus the initial odd triple. It suffices to take individual product basis letters, allowing a constant change in the accuracy for the finite sums. On each factor a pair of such basis letters gives a constant, a first odd eigenfunction, or an even product. A constant middle letter gives a translate at \(s+u\). A first odd middle letter with even input projects to the fixed odd triple. With odd input it gives a scalar times a translate at \(u\) of a fixed even product. Thus in each factor the columns are bounded scalar multiples of a fixed finite family of even heat orbits, or belong to a bounded subset of a fixed finite space. RK supplies a common approximating subspace of dimension \(O(K_1(D))\). Taking the tensor product and using the uniform bound on each factor gives the assertion.

**Lower test.** Take
\[
      b=f_1\otimes1,\qquad v=1\otimes f_2,\qquad w=f_1\otimes f_2.
\]
Then the columns become
\[
         V_{u,s}=e^{-s\lambda_{f_1}}
                       K_u^1 f_1^2\otimes K_{u+s}^2 f_2^2.        \tag{RL1}
\]
They lie in the even-even sector. This calculation and this sector remain valid in the 17-mode band and all larger complete bands that contain it.

Use \(E=K_1(D),\ T=D/E\). For \(u,s\) take independent choices from the lists of [RK, Sections 4–5](ranktwo.md) for \(h=1\), each of size \(k\asymp E\), using the smaller of the two available fixed prefactors. In either factor choose \(k\) positive even levels in \([E,2E]\). Write these energies as \(\xi_i,\eta_j\) and the corresponding coefficients of the squares as \(a_i,b_j\). On the rectangle of \(k^2\) product lines the evaluation matrix has entries
\[
       a_i e^{-u\xi_i}\,e^{-u\eta_j}\, b_j e^{-s\eta_j}
                            e^{-s\lambda_{f_1}} .                 \tag{RL2}
\]
This matrix acts first in \(s\) at each \(u\), then by the diagonal in \(u,j\), and finally in \(u\) at each \(j\). The single-factor inverses have norm at most \(e^{CD}\) by RK. The two extra diagonal inverses cost \(e^{O(TE+T)}=e^{O(D)}\). Thus the whole rectangular test has least singular value at least \(e^{-CD}\), proving the lower bound after the fixed rescaling of \(D\) in RK. \(\square\)

The same calculation gives the lower width bound \(\gtrsim K_1(D)^2\) on the 17-mode band, with no upper bound for that full column family asserted.

## 2. A spatial consequence in the 17-mode problem

For each large \(R\) let \(D=D(R)\) be the unique real solution of
\[
             K_1(D)=\sqrt R,\qquad E=\sqrt R,\quad T=D/E .
\]
Existence and uniqueness for large parameters follow by RK, Section 2. In particular
\[
 \begin{split}
    R^{3/4}\le D=o(R),\qquad
    D\asymp\max\left\{R^{3/4},
           \min\{R/q,\sqrt{R\log q'/q}\}\right\},
    \quad q\le R^{1/4}<q'.                                    \tag{RL3}
 \end{split}
\]
Indeed \(K_1(D)=\min\{D^{2/3},[Dq(1+D/\log q')]^{1/2}\}\). The solution starts from \(D=R^{3/4}\) in the corresponding denominator interval. If it needs to be larger, the second expression increases to \(\sqrt R\) before \(D=(q')^3\), where the ratio in RK4 equals one. Solving the quadratic to within constants gives (RL3). The little-oh follows either from \(K_1(D)/\sqrt D\to\infty\) or from \(q\to\infty\). In particular \(T\ge R^{1/4}\) and \(T=o(\sqrt R)\).

Use the original through-five protocol for the 17-mode band, with bounded representatives and complete cutoffs. Let \(U:\mathcal P\to L^2(\pi)\) be the propagated pair isometry, \(\Pi=UU^*\), and \(\chi_s\) the projection to sites inside the union-support ball of radius \(s\) around a fixed center \(o\). Write \(s_j\) for decreasing singular values or approximation numbers. Assume only the cubic volume bound at this one center,
\[
                           |B_r(o)|\le C(1+r)^3 .                 \tag{RL4}
\]
This follows in any three-coordinate separated realization. All following conclusions are necessary for any such candidate, with neither commutation nor positivity of the complementary step restrictions assumed.

**Theorem RL2.** For any fixed finite list of rational rank two, the single metric of U4+ forces constants \(a,c,C,C_0>0\) such that for every sufficiently large \(R\) and every word \(\omega\) of \(p\ge0\) listed steps, including the empty one,
\[
  e^{-C(D+p\sqrt R)}
    \ \le\ s_{\lfloor cR\rfloor}
       \left((I-\chi_{aR})\Pi P_\omega\chi_{C_0D}\right)
    \ \le\ e^{-c' p\sqrt R} .                                  \tag{RL5}
\]
In particular, for \(p\ge T\) the negative logarithm has **exact order** \(p\sqrt R\), uniformly over the words. When \(p+C_0D\le aR\), the same bounds hold after replacing \(\Pi\) by \(I-\Pi\). The upper estimate uses only the measured Weyl count. For \(p=0\) no positive lower bound on the logarithm is claimed.

The identical statement holds for a larger complete band using the projection to its restricted 17-mode pair law. Taking the restricted band avoids presuming that the larger pair space has the same complementary strip count.

For \(\log q'=O(q^3)\), (RL3) gives \(D=O(R^{3/4})\), so the unsmoothed and order-\(R^{1/4}\) lower bounds are \(e^{-O(R^{3/4})}\) at every large radius. The earlier [TX](../equivalence_20261227b/focus_rank_lower_exact.md) gives the stronger exponent \(2/3\) along a sequence on a different, list-dependent metric. Here (RL5) applies at all radii on one source independent of the time list, with the exact order at every sufficiently long word.

## 3. Proof of the leakage bounds

Let \(\mathcal L\) be the \(k^2\)-dimensional rectangle of (RL2), where \(\ell=k^2\asymp R\), and write \(Q_{\mathcal L}\) for its orthogonal projection. Let \(B\) be the physical matrix with these columns
\[
                B_{u,s}=P_u M_{\widehat b} P_s(\widehat v\widehat w)
\]
using any one realization of each time as a positive word and the identified bounded representatives. The pair and middle-insertion identities of [F](../dcet2/lead_frame.md) give \(U^*B=V\) from (RL1). All physical columns are uniformly bounded. A lazy gapped step implies an exponential stationary tail from \(o\), as in U46. Consequently if
\[
                            Z=U^*\chi_{C_0D} B ,
\]
then \(\|Z-V\|\le e^{-A D}\) with \(A\) arbitrarily large by choosing fixed \(C_0\) large. In particular \(s_{\ell}(Q_{\mathcal L} Z)\ge e^{-C_1D}\), with fixed \(C_1\) independent of further increases of \(C_0\). The operator norms of \(B,V,Z\) are \(O(\sqrt\ell)\).

Let \(t\) be the total time of \(\omega\). The compressed map \(K_t Z\) retains least singular value at least \(\exp(-C_1D-4tE)\) on projection to \(\mathcal L\). Let \(Q_+\) be the positive-in-both-factors even-even projection. Below energy \(C_2 E\), its orthogonal complement in the 17-mode pair space has rank \(O_{C_2}(E)\) by U4+, Sections 1 and 6. Restrict the domain to the kernel of this part of \(Z\), losing only \(O_{C_2}(E)=o(R)\) directions. The surviving dimension is \(\ell'\ge\ell/2\) for large \(R\).

Use \(C_2>4\) sufficiently large. Above \(C_2 E\) the original columns of \(V\) have norms bounded by \(C e^{-c C_2 D}\), by (RL1) and \(u\gtrsim T\). Thus the tail of \(K_t Z\) above that cut has norm at most
\[
            e^{-C_2 tE}\big(C\sqrt{\ell}\,e^{-c C_2D}+e^{-A D}\big).
\]
Choose \(C_2\) and \(A\) so \(c C_2,A>C_1+4\). Inverting the Gram square root of the restricted \(K_t Z\) costs at most \(\exp(C_1D+4tE)\) and gives an isometry \(V_t\) with
\[
                \|(I-Q_+\mathbf1_{[0,C_2 E]}(L))V_t\|
                                 \le e^{-2D} .                   \tag{RL6}
\]
This is uniform in every \(t\ge0\). Restriction to the complementary low-sector kernel before smoothing is important. A fixed truncation error propagated in low energies could otherwise dominate the required lower bound at very large \(p\).

For clarity, let \(g\otimes1\) be the single even letter added at the 17-mode cutoff and let \(b_g\) be its microscopic representative. Write \(d=\lfloor aR\rfloor\). A subspace of the domain where
\[
                            \|(I-\chi_d) U V_t\|\le e^{-\sqrt D}
\]
in restriction has dimension at most \(|B_{2d}(o)|/\binom{d+2}{2}\). Indeed its image under
\(U^*\chi_d M_{b_g} U V_t\) approximates the multiplication by \(g\otimes1\) on the leading part of RL6 to \(O(e^{-\sqrt D})\). The leading part has least singular value \(1-O(e^{-2D})\) there, takes values in \(Q_+\), and its product remains in the pair space. Apply the single-letter U411 test from [U4+, Section 6](../dcet2/upper_four.md) on a stage polynomially large in \(R\), as in [RK, Section 6](ranktwo.md). The errors are negligible relative to \(e^{-C\log^2 R}\) since \(D\ge R^{3/4}\). The translates of all these test columns through length \(d\) are independent and lie in the row span of the \(2d\)-ball. This proves the dimension estimate.

By RL4 choose \(a>0\) so small that this bound is less than \(\ell'/2\) for all large \(R\). The singular subspace estimate now gives
\[
                    s_{\lfloor cR\rfloor}((I-\chi_{aR})UV_t)
                                      \ge e^{-\sqrt D}
\]
for small fixed \(c>0\). Undoing the coefficient inversion and the factor \(B\) gives the first inequality of RL5. For the second, the norm of each ordered measured product is that of \(K_t\) on the pair space, with \(j\)-th singular value at most \(e^{-c t\sqrt j}\) at sufficiently large \(j\) by the Weyl upper count. The surrounding factors are contractions. Finally finite propagation gives \((I-\chi_{aR})P_\omega\chi_{C_0D}=0\) when \(p+C_0 D\le aR\), proving the hidden bound as well. \(\square\)
