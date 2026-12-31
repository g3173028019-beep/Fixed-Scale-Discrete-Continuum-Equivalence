# Three letters force the two sides, with a stable finite reduction

Use the alphabet and target law of [Theorem 22](tagged-stream.md). Call the observation symbols \(C\)-symbols and the time tags \(D\)-symbols. Write \(c=1-\beta\), \(\lambda=2\beta-1\ne0\), \(q_i=c^2\omega_i\) and \(q=\min_i q_i>0\). The arguments below work for any fixed \(0<\beta<1\) other than \(1/2\), with positive tag weights summing to one.

**Theorem TR.** For any stationary reversible hidden chain, equality with the target on output words of lengths at most three already forces the two sides, their sitewise crossing probabilities, and the stochasticity of (51). More generally, suppose a finite or countable stationary reversible hidden chain approximates all consecutive tagged word probabilities through length \(2k+1\), \(k\ge1\), to absolute error \(\delta\). For sufficiently small \(\delta\) there is a stationary reversible family on a subset of the same sites, with one common emission law and one transition per tag. For every mixed schedule of \(k'\le k\) transitions its ordinary observation word probabilities differ from the target at times \(2t_i\) by at most
\[
                       C(k'+1)q^{-k'}\sqrt\delta .                  \tag{TR1}
\]
The jump bound increases by at most a factor two. If there is an auxiliary reversible kernel of centered upper gap \(0<g\le1\) on the input sites with the same masses, the output sites admit one with at least the same gap. Its jump bound increases by at most twice the original tagged jump bound. The constants in the accuracy estimate depend only on the fixed alphabet and tag parameters. No spectral input or limiting argument is required.

## 1. The equality test and its stability

Let \(P,\pi\) be the candidate step and stationary law, discarding zero masses. Write \(H\) for the conditional probability of any \(C\)-symbol and \(d_i\) for the conditional probability of tag \(i\). Let \(s=2H-1\). The observed sign, \(+1\) for a \(C\)-symbol and \(-1\) otherwise, has target mean zero and target lag-one and lag-two correlations \(\lambda,\lambda^2\), since the target flips sides at conditional probability \(c\) on every tick.

Conditional independence and reversibility therefore give
\[
       \pi s=O(\delta),\qquad
       \langle s,Ps\rangle=\lambda+O(\delta),\qquad
       \|Ps\|_2^2=\lambda^2+O(\delta).
\]
Only a fixed number of words is summed here. Since \(|s|\le1\),
\[
     \|Ps-\lambda s\|_2^2+\lambda^2(1-\|s\|_2^2)=O(\delta).
\]
For equality, \(s=\pm1\) almost surely and \(Ps=\lambda s\). This proves the exact side identification without passing through the reached space of the effective operator.

In general round \(s\) to its sign \(s'\), resolving ties toward \(+1\), and let \(C,D\) be its two level sets. Since \(|s-s'|=1-|s|\le1-s^2\),
\[
 \|H-1_C\|_1=O(\delta),\quad
 \pi(C)=1/2+O(\delta),\quad
 \|Ps'-\lambda s'\|_2=O(\sqrt\delta).
\]
In particular the probabilities \(v(x)=P(x,C)\) on \(D\) and \(P(x,D)\) on \(C\) are \(c+O_{L^2(\pi)}(\sqrt\delta)\).

The probabilities of the patterns \((C,i)\) and \((i,C,i)\), summing observation symbols in the middle of the latter pattern, are
\[
      \int H P d_i\,d\pi,\qquad
      \int H (P d_i)^2\,d\pi
\]
by reversibility about the central site. In the target these are \(\tfrac12 c\omega_i\) and \(\tfrac12(c\omega_i)^2\). Replacing \(H\) by \(1_C\) costs \(O(\delta)\). Expanding the squared difference gives
\[
               \int_C (P d_i-c\omega_i)^2\,d\pi=O(\delta).
\]
Also \(d_i 1_C\le(1-H)1_C\) has squared \(L^2\) norm \(O(\delta)\). Thus \(\|P_{CD}d_i-c\omega_i\|_{L^2(\pi|_C)}=O(\sqrt\delta)\), with the input restricted to \(D\).

Set \(U_i=q_i^{-1}P_{CD}M_{d_i}P_{DC}\) on \(C\), with the blocks adjoint in the unnormalized restricted masses. It is entrywise nonnegative and reversible for \(2\pi|_C\). Its row sums are bounded by \(q^{-1}\) and satisfy
\[
               \|U_i1-1\|_{L^2(\pi|_C)}=O(\sqrt\delta)
\]
by inserting \(v=P_{DC}1_C\) and using contraction of the restricted blocks. This proves the remaining equality assertion when \(\delta=0\).

## 2. Preserving geometry and the auxiliary gap

Keep the sites \(C'=C\cup\{x\in D:v(x)=0\}\). Send each retained site to itself and every other site of \(D\) to \(C\) according to \(P(x,\cdot)|_C/v(x)\). Write \(L\) for this Markov kernel from all sites to \(C'\), and \(\rho=\pi L\). Let \(\sigma=2\pi|_C\) extended by zero, and extend \(U_i\) by zeros. Then
\[
                         \|\rho-\sigma\|_1=O(\sqrt\delta).
\]
Indeed replacing the assignment on \(D\) by \(P(x,\cdot)|_C/c\) costs at most \(\int_D|1-v/c|\,d\pi\), including the zero rows. By detailed balance the replacement contributes \(\pi_yP(y,D)/c\) to \(y\in C\), within \(O(\sqrt\delta)\) in total absolute error of \(\pi|_C\).

An auxiliary kernel \(B\) passes to \(L^*BL\), where the adjoint from \(L^2(\pi)\) to \(L^2(\rho)\) has entries \(L^*(y,x)=\pi_x L(x,y)/\rho_y\). Both \(L,L^*\) preserve constants and are contractions by Jensen's inequality. For a centered \(f\) the form is at most \((1-g)\|Lf\|^2\le(1-g)\|f\|^2\). The two assignment steps give precisely the asserted displacement bound.

For each \(i\) let \(F(x,y)=\sigma_x U_i(x,y)\) and \(f_x=\sum_y F(x,y)\). This symmetric flow satisfies \(\|f-\rho\|_1=O(\sqrt\delta)\). Multiply each entry by
\[
                    \min(1,\rho_x/f_x,\rho_y/f_y),
\]
omitting ratios with zero denominator. All resulting row sums are at most \(\rho_x\). The removed total is at most \(2\sum_x(f_x-\rho_x)_+\), by charging the larger of the two fractional losses to their sum. Fill the remaining deficits by holding. This changes the original flow in total absolute norm by \(O(\sqrt\delta)\). Dividing by \(\rho_x\) gives reversible stochastic \(R_i\), with the asserted jump bound. Since the row sums of \(U_i\) are uniformly bounded,
\[
       \sum_x \rho_x\sum_y |R_i(x,y)-U_i(x,y)|=O(\sqrt\delta).     \tag{TR2}
\]

## 3. Ordinary mixed words

On \(C\) renormalize the observation probabilities by \(H\), which is at least \(1/2\) there. Write \(M_j\) for multiplication by the resulting likelihood of the \(j\)-th specified observation, extended to the extra sites by any emission law. In the original chain, zero out the observation probabilities on \(D\) and the tag probabilities on \(C\), leaving the retained tag probabilities unchanged. Use the renormalized observations on \(C\). For each specified symbol this temporary replacement changes its site function in \(L^1(\pi)\) by \(O(\delta)\), by the first estimate of §1. All factors are between zero and one, so by telescoping and stationarity it changes any probability of a string of \(2k'+1\) symbols by \(O((k'+1)\delta)\). No normalization of this temporary array on \(D\) is needed.

For an alternating string with tags \(i_1,\ldots,i_{k'}\), the modified probability is exactly
\[
       \frac12\Big(\prod_{j=1}^{k'}q_{i_j}\Big)
           \sigma M_0 U_{i_1}M_1\cdots U_{i_{k'}}M_{k'}1 .
\]
The target has the same prefactor times the genuine smooth probability with successive steps \(K_{i_j}^2\). Divide by the prefactor. Replacing \(\sigma\) by \(\rho\) now costs \(O(q^{-k'}\sqrt\delta)\). Replace the \(U\)'s from left to right. At every replacement the row measure on the left is dominated by \(\rho\), since the already replaced kernels are stationary for it and \(0\le M_j\le I\). The column on the right has sup norm at most \(q^{-k'}\) by the row bounds. Thus (TR2) proves (TR1).

This reduction also applies when the tagged process is observed without any candidate spectral condition. For the length-\(j\), error-\(2^{-j}\) version of Theorem 22, choose \(k\) a sufficiently small constant times \(j\). It gives exponentially accurate mixed words of linear depth **before** passing to a limit. The loss \(q^{-k'}\) comes from conditioning on a designated alternating pattern. No uniform-in-depth accuracy for the extracted law at fixed positive input error is asserted.
