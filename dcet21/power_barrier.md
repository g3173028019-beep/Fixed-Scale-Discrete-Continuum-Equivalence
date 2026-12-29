# Optimal scheduling for the additive one-scale placement estimate

The [one-scale lemma PU](power_uniform.md) provides a uniform placement mechanism with deterministic bounds for displacement slope and additive density loss. This note characterizes exactly which volume envelopes permit summing those two bounds with an arbitrary choice of source radii. It isolates an obstruction to improving PU by a different schedule, even under the weaker requirement of a **per-vertex** uniform bound on the sum of local costs. The result applies to the estimates, and does not classify the actual placement of every graph.

## 1. A sharp profile criterion

Fix \(n\ge2\), and let \(\Psi:[1,\infty)\to[1,\infty)\) be nondecreasing. Assume for some \(0<\epsilon<1\) and positive \(c,C\) that
\[
                c r^{1+\epsilon}\le \Psi(r)\le C r^n
                            \qquad(r\ge1).
\]
Write \(V_{X,x}\) for ball size in a connected graph \(X\) with unit edge lengths, and
\[
               \lambda_H(x)=1+\log\frac{V_{X,x}(20H)}{V_{X,x}(H/100)}.
\]
Use arbitrary positive real source radii \(H_s\ge1\) at target scales \(R_s=2^s\), \(s\ge1\). No monotonicity or ratio condition is required on the \(H_s\). We ask when both
\[
 \sum_{s\ge1}\frac{\Psi(20H_s)}{2^{sn}}<\infty,\qquad
 \sup_{x\in X}\sum_{s\ge1}\frac{2^s}{H_s}\lambda_{H_s}(x)<\infty
       \quad \text{for each connected }X\text{ with }V_X=O(\Psi)       \tag{PB1}
\]
can hold. In particular the second bound need not be uniform over graphs.

**Theorem PB.** Such a sequence exists if and only if
\[
       \sum_{h\ge0}\left(
              2^{hn}\sum_{2^h\le i<2^{h+1}}
                    \frac{\Psi(2^i)}{2^{in}}\right)^{1/(n+1)}
                                <\infty .                       \tag{PB2}
\]
This criterion is the sufficient placement condition (PU3). In particular no radius schedule of this kind reaches the bare deficit \(\Psi(r)\asymp r^n/\ell_1(r)^{n+1}\), or a smaller deficit. For the sharper profiles with \(\ell_1(r)=\log(2+r)\) and \(\ell_{j+1}=\log(2+\ell_j)\),
\[
         \Psi(r)\asymp\frac{r^n}{\big(\prod_{i=1}^a\ell_i(r)\big)^{n+1}
                                             \ell_{a+1}(r)^B},
\]
the criterion is exactly \(B>n+1\). Here \(a\ge1\) is any fixed integer. Bounded changes at initial radii are immaterial.

**Sufficiency.** The proof of PU2 supplies the schedule \(H_s=2^{i_s}\) for all sufficiently large levels, and its summability proof gives both assertions in (PB1). Finitely many initial radii can be assigned arbitrarily.

## 2. A graph recording scattered large increments

Suppose (PB1) holds. Write \(a_s=2^s/H_s\), \(I_h=\{2^h,\ldots,2^{h+1}-1\}\), \(A_h=\max_{s\in I_h}a_s\). We claim
\[
                            \sum_h 2^h A_h<\infty .              \tag{PB3}
\]
First, the second assertion in (PB1) on the integer ray gives \(\sum_s a_s<\infty\). Thus \(A_h\le1\) eventually. Discard the indices for which \(A_h< 2^{-2^h/4}\), whose contribution to (PB3) is summable. For a remaining index \(h\) choose \(s_h\in I_h\) attaining \(A_h\). Then
\[
                   2^{2^h}\le H_{s_h}\le 2^{(9/4)2^h}.
\]
Fix any residue class of \(h\bmod 4\), and list the remaining selected radii in this class as \(Q_j=H_{s_h}\) in increasing \(h\)-order. Thus \(Q_{j+1}\ge Q_j^4\) for all sufficiently large indices. We may assume they are all large by discarding a finite number. If the list is finite there is nothing to prove for this class.

Construct a graph with a root \(o\) on an integer ray. At height \(\lceil Q_j\rceil\) attach a separate comb graph \(C_j\) consisting of a base path of length \(\lfloor Q_j\rfloor\), with a hanging path of length \(\lfloor Q_j\rfloor\) at each integer \(\lfloor k^{1/\epsilon}\rfloor\le\lfloor Q_j\rfloor\), \(k\ge1\). Identify only the initial vertex of the base path with the given ray vertex. The degree is bounded. The comb has \(\asymp Q_j^{1+\epsilon}\) vertices. Any interval of length \(2r\) on the base meets \(O_\epsilon(1+r^\epsilon)\) attachment points by concavity of \(x^\epsilon\). Hence the comb ball volumes are \(O_\epsilon((1+r)^{1+\epsilon})\) uniformly in \(j\). Along the ray all smaller combs with \(Q_j\le r\) add at most \(O_\epsilon((1+r)^{1+\epsilon})\) by the lacunary scale condition. At most a bounded number of larger ones meet an interval of length \(2r\) on the ray. If the center is off the ray its own comb is included separately. Thus this graph satisfies \(V_X=O(\Psi)\).

At \(o\), the \(Q_j/100\)-ball sees only the initial ray and earlier combs, so contains \(O_\epsilon(Q_j)\) vertices. Indeed the size of the preceding comb is \(O(Q_j^{(1+\epsilon)/4})\). The \(20Q_j\)-ball contains the whole \(j\)-th comb. Therefore \(\lambda_{Q_j}(o)\gtrsim_\epsilon\log Q_j\). The second bound in (PB1), evaluated just at \(o\), gives the summability of \(A_h 2^h\) over this residue class. Summing the four classes proves (PB3).

## 3. Recovering all dyadic volume costs from arbitrary source radii

Write \(z_i=\Psi(2^i)/2^{in}\), \(v_s=\Psi(20H_s)/2^{sn}\). We have \(\sum_s v_s<\infty\). The issue is that the chosen source radii could skip many volume levels. We assign each level a target index near its logarithmic scale. Let
\[
             B_h=\max\{A_{h-1},A_h,2^{-2^h/4}\},\qquad h\ge1.
\]
Then \(B_h<1\) eventually and \(\sum_h2^h B_h<\infty\). For \(i\in I_h\) set \(s=i+\lceil\log_2 B_h\rceil\). This lies in \(I_{h-1}\cup I_h\). Thus \(a_s\le B_h\), so \(H_s\ge2^i\), and \(2^{s-i}<2B_h\). Monotonicity of \(\Psi\) implies
\[
                 z_i\le(2B_h)^n v_s .
\]
The shift is constant within each block, so each \(s\) is used at most twice over all blocks. Consequently
\[
 \sum_{h\text{ large}}\left(2^{hn}\sum_{i\in I_h}z_i\right)^{1/(n+1)}
 \le 2^{n/(n+1)}\left(\sum_h2^h B_h\right)^{n/(n+1)}
                      \left(2\sum_s v_s\right)^{1/(n+1)}
\]
by Hölder's inequality. This proves (PB2). For the iterated logarithms the function \(z_i\) varies by at most a constant factor on each \(I_h\). Condition (PB2) is therefore equivalent to \(\sum_i z_i^{1/(n+1)}<\infty\), which gives the stated threshold by the integral test. \(\square\)

## 4. A schedule-independent obstruction even for variable target ratios

At the bare exponent there is a simpler necessary test independent of the log-increment examples. Suppose the target radii \(1\le R_0<R_1<\cdots\to\infty\) may be arbitrary. A scheme charging a slope \(R_j/H_j\) and a cap loss \(\Psi(H_j)/R_{j-1}^n\) at each step cannot make both series summable if \(\Psi(r)\gtrsim r^n/\ell_1(r)^{n+1}\). In fact, summability of the cap loss forces \(\log(2+H_j)\le C\log(2+R_{j-1})\) by the polynomial lower bound on \(\Psi\). Hölder's inequality applied to the two charges gives a finite sum of
\[
     \left(\frac{R_j}{H_j}\right)^{n/(n+1)}
     \left(\frac{\Psi(H_j)}{R_{j-1}^n}\right)^{1/(n+1)}
     \gtrsim
          \frac{(R_j/R_{j-1})^{n/(n+1)}}{\log(2+R_{j-1})}
     \gtrsim
          \frac{\log(R_j/R_{j-1})}{\log(2+R_{j-1})}.
\]
The last series diverges by comparison with the integral of \(1/u\) over \(u=\log R\) at infinity. Thus replacing the dyadic target grid by irregular steps does not resolve this obstruction. This is a barrier to the additive cap proof, not a lower bound on the intrinsic placement dimension. In particular [PRL](power_routing.md) already gives the matching placement for the subdivided expander family at \(b=n\).
