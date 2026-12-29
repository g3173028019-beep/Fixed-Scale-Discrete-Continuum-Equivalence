# Exact exponential cost and arbitrary rank-two lists

This sharpens [TR](focus_rank_lower_fourier.md) and [LP](focus_rank_lower.md) for one source for each prescribed finite list. The logarithmic losses disappear. The clock ratio need not be badly approximable.

**Theorem TX.** Given any finite list of positive times of rational rank two, there exists a smooth metric on the four-torus with simple spectrum and a cyclic square of the normalized first eigenfunction for which (TR1), (TR9) and (MA3) hold along an unbounded sequence with
\[
                           R=S=K^4 .
\]
Use any two fixed independent times \(t_1,t_2\) from the list. The inner sums use \(\asymp K^2\) copies of each and the outer sums \(\asymp K\) copies of each. In particular the sharp order of the uniform rank for \(e^{-D}\) approximation of the three-factor columns is \(D^{3/2}\) along a sequence, with fixed constants.

For the same source every cubic comparison through five in the sense of LP satisfies, at arbitrarily large integer \(D\) with constants \(c,C>0\),
\[
 s_{\lfloor cD\rfloor}
     \left(\chi_D^\perp\Pi P_{t_1}^{\lfloor D^{1/6}\rfloor}
                            \chi_{\lceil C D^{2/3}\rceil}\right)
                  \ \ge\ e^{-C D^{2/3}}.                          \tag{TX1}
\]
The unsmoothed version and the hidden sixth discrepancy bounds of (LP2) have the same exponent and rank. Thus any comparison on a separated subset of \(\mathbb R^3\) with bounded jumps is impossible under the condition
\[
 \lim_{D\to\infty} D^{-2/3}\log
 s_{1+q(D)}\left(\chi_D^\perp\Pi P_{t_1}^{\lfloor D^{1/6}\rfloor}
                                  \chi_{\lfloor\rho D\rfloor}\right)
                                  =-\infty                       \tag{TX2}
\]
for some \(0<\rho<1,\ q(D)=o(D)\), with \(\log0=-\infty\). The worst-case dimension under (TX2) is exactly four by (LP9). The same source has a different four-coordinate realization with **both** upper and lower bounds of order \(\exp(-\Theta(D^{2/3}))\) at linear rank, by (LP10)–(LP11). In those formulas replacing \(K_j\) by \(K_{jt_1}\) changes only constants. These facts leave the unrestricted three-coordinate question open.

## 1. Inner interpolation at cost \(e^{CR}\)

Keep the proof of TR up to (TR7) with the following refinements. In (TR4) replace \(e^{-\lambda}-e^{-E_{p,+}}\) by \(e^{-t_1\lambda}-e^{-t_1 E_{p,+}}\), so the two outer times are now \(u_a+t_1\) and \(u_a\). The same substitution applies to (TR6). All algebraic and off-diagonal estimates remain unchanged.

Take \(G\) as near \(16I\) as needed in the small cube of [MV, Section 2](mixed_volume.md), retaining the algebraic entries and rational linear independence of 1 and the independent entries. Take infinitely many reduced fractions \(p/q\) with \(|t_2/t_1-p/q|<q^{-2}\), \(q\to\infty\). Put \(K=\lfloor c_*\sqrt q\rfloor\) with \(c_*>0\) sufficiently small. For the inner times take sums \(a t_1+b t_2\) with integer \(a,b\in[q/4,q/2]\). There are enough for the \(m_0\asymp K^4\) interpolation rows of Section 3 of TR. Any two distinct sums differ by at least \(c/q\). Indeed for a nonzero difference of second indices of magnitude at most \(q/2\), compare with the reduced numerator to obtain \(1/q-1/(2q)\) before scaling by \(t_1\). For the outer times take integers \(a,b\in[K,C_0 K]\) with \(C_0\) sufficiently large to provide \(J\asymp K^2\) sums. The same rational approximation gives gaps at least \(c/q\) for large \(K\). This is adequate in (TR2) for the outer matrices since \(J\log K=O(R)\).

For the inner matrices the normalized determinant estimate in (TR2) costs \(e^{CR}\). To bound the ordinary cofactors put \(T_*=E_*=K^2\) as units of the time and energy axes, so the lists lie in fixed multiples of those units. For the times,
\[
             \prod_{j\ne i}|s_j-s_i|
                          \ge T_*^{m_0-1} e^{-C m_0}.
\]
Indeed the gaps in units of \(T_*\) are at least \(c/m_0\), and the products on the two sides of the ordered point include the two factorials.

For the energies the same product estimate holds with \(E_*\) in place of \(T_*\). To see this, group the list by horizontal frequency \(k\). For each group, all angular indices among \(n,n\pm2\) lie in \([K-2,2K+2]\), and distinct energies differ by \(\ge c K\). For any chosen list energy \(E\) remove its own point. The nearest remaining point in any group costs at most \(C\log K\) in \(\log^+(E_*/|E-E'|)\), by the fixed number field separation. The \(j\)-th nearest point for \(j\ge2\) is at distance at least \(c(j-1)K\). The sum of the logarithms in one group is therefore \(O(K)\) by the factorial bound. There are \(O(K^3)\) groups and the two extra energies \(0,4\) cost \(O(\log K)\). This proves the energy product estimate. The remaining factor \((m_0-1)!/(E_*T_*)^{m_0-1}\) in the cofactor bound is at most \(e^{C m_0}\). The inner coefficient matrix now has norm \(\le e^{CR}\).

Write \(m=m(K)\asymp K^6\) as in TR and let \(\mathcal D_K\) be the determinant in (TR7). On the fixed local analytic charts of MV and [its transfer proof](mixed_volume_transfer.md) the new bound is
\[
                 \log|\mathcal D_K|\le C m R.                     \tag{TX3}
\]
This follows from the coefficient estimates just proved, the heat bounds and fixed flat testing. At the reference the mixed coefficient has absolute value \(\ge e^{-C mR}\) by (TR7).

## 2. One perturbation retaining infinitely many scale determinants

The same perturbation must serve all retained scales. Simply adding all angular and horizontal deformations could introduce mixed terms into the coefficient of interest. We isolate it by varying two bounded scalars independently at each scale before following a single analytic path.

Pass to distinct increasing \(K\). Let \(H_K,D_{0,K}\) be the respective fields of (TR3). Choose independent variables \(a_K,b_K\) uniformly distributed in \([0,1]\), independently across the sequence, and put
\[
     H_*=\sum_K e^{-K^4}a_K H_K,\qquad
     D_*=\sum_K e^{-K^4}b_K D_{0,K}.
\]
Both sums converge in every \(C^j\) norm, uniformly in all choices. Drop finitely many terms to make the fields sufficiently small in the required fixed chart norms. In (TR3) replace \(\alpha H,\delta D_0\) by \(zH_*,zD_*\) and write \(A(z)\) for the resulting cometric. It is defined in the separately even analytic chart for \(|z|<16\). For one fixed \(K\), condition on all variables other than \(a_K,b_K\). Then
\[
                         Q_K=[z^{2m}]\mathcal D_K(A(z))
\]
is a polynomial in these two variables of total degree at most \(2m\). Its coefficient of \(a_K^m b_K^m\) is exactly
\[
                e^{-2m K^4}[\alpha^m\delta^m]\mathcal D_K .
\]
Indeed the Taylor coefficient in \(z\) is homogeneous of degree \(2m\) in the two full fields, by analytic composition. The indicated monomial uses the entire degree, so that no other fields enter it. This also follows by first taking finite sums and passing to the limit by Cauchy estimation. The absolute value of the indicated coefficient is at least \(e^{-C mR}\).

For clarity, a polynomial of degree at most \(n\) on \([0,1]\) with any coefficient of magnitude at least \(B\) has magnitude at least \(B e^{-C(n+1)}\) on a subset of length at least \(3/4\). If the bad set had length greater than \(1/4\), select \(n+1\) points there with successive gaps at least \(1/(16(n+1))\). On the unit disk the Lagrange weights have sum \(\le e^{C_0(n+1)}\) by the factorial products in their denominators. Cauchy's bound on the selected coefficient gives a contradiction for \(C>C_0\). Apply this first to the polynomial \([a_K^m] Q_K\) in \(b_K\), then to \(Q_K\) in \(a_K\). Conditionally and therefore unconditionally,
\[
                 \mathbb P\{|Q_K|\ge e^{-C' m R}\}\ge 9/16
\]
with \(C'\) uniform. By the limsup measure bound, fix one choice of the entire sequence succeeding for infinitely many \(K\). There is no claim of independence between success events.

For these scales Cauchy estimation gives \(\sup_{|z|\le1}|\mathcal D_K(A(z))|\ge e^{-C'mR}\). Use [EC5](mixed_endpoint_cubic.md) on \([0,1]\), with (TX3) and radius 16. On at least three quarters of that interval a lower bound \(e^{-C'' mR}\) holds. Another limsup choice fixes one real \(z\) succeeding infinitely often. As in [EC3, Section 3](mixed_endpoint_cubic.md), add the cosine-splitting displacement of (V5) near \(\eta_*\) on the even chart, then the Morse perturbation near its chosen nonzero value on the full simple chart. Use the same fixed small intervals and rescaled disks there. The added displacement \(A(z)-A(0)\) is fixed, respects both symmetries and is sufficiently small for the branch and chart margins. Applying EC5 and taking the limsup at each transfer gives one smooth Morse background in \(\mathcal U\) with
\[
                          |\mathcal D_K|\ge e^{-C_0m R}           \tag{TX4}
\]
on an infinite sequence, for a fixed \(C_0\ge1\).

## 3. Summable losses and the final metric

Use the nested-neighborhood argument of [EC3, Section 4](mixed_endpoint_cubic.md), including its prefix cyclicity condition. We detail why the different upper bound causes no new loss. With the notation of EC5 take \(U=CmR\) from (TX3) and \(V=C_j mR\), where \(C_j\ge1\) is the current constant in (TX4). Thus \(U/V\) remains bounded. For \(\epsilon_j=2^{-j}\) choose the disk radius \(L_j\) sufficiently large **before** choosing perturbations. The cost in (C3) is at most \(\epsilon_j V\) at all sufficiently large retained scales. The factor per transfer is \(1+\epsilon_j\), and the product of two such factors at each stage is finite.

At stage \(j\) first perturb toward a nearby smooth simple metric cyclic on a prefix of rank at least \(j\), cut off the spectrum. The line for \(|z|<L_j\) stays inside the fixed analytic chart by smallness of the perturbation. On the real interval the cut remains in a spectral gap. The analytic Gram determinant for positive-power heat translates of the projected square is nonzero at the chosen endpoint by the Vandermonde identity. Hence almost every parameter gives the prefix property. EC5 gives a set of measure at least three quarters retaining infinitely many scale bounds with the indicated loss. Choose a parameter satisfying both.

Next choose a sufficiently large retained \(K_j\), increasing with \(j\), and use the packet line (MA5) of [MA, Section 3](lead_mixed.md) at \(R=K_j^4\) with orders chosen for the neighborhood. Every real parameter in \([1,2]\) passes (MA3), and the line lies in the fixed chart for \(|z|<L_j\). EC5 retains the determinant at \(K_j\) on a set of length at least three quarters. Its application to the remaining infinite sequence on this same line gives a limsup set of length at least three quarters. Choose a parameter in their intersection.

Preserve the finite prefix, strict output estimates and determinant lower bound \(e^{-2C_*mR}\) at this scale in a small open neighborhood with closure inside the preceding neighborhood, where \(C_*=C_0\prod_{j\ge1}(1+\epsilon_j)^2\). Require these properties on the closure and the diameters to tend to zero in a complete smooth tensor metric as in EC3. The resulting single limiting metric has all required output tests, simple spectrum and cyclic square. The determinant and the upper bound \(e^{C R}\) on each singular value imply at least \(m/2\) singular values \(\ge e^{-C' R}\) after increasing \(C'\). The final orthonormalization and high-frequency tail bound of TR give (TR1), (TR9) with \(S=R\).

Finally take \(D=\lfloor aK^6\rfloor\) in (LP5) with \(a\) sufficiently small for the comparison, and strip \(\lfloor D^{1/6}\rfloor\) copies of the first step as in (LP7). All outer times have enough such copies. In these formulas \(S=K^4\asymp D^{2/3}\), which proves (TX1) and its stated consequences. \(\square\)
