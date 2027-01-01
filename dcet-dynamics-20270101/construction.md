# Exact directed realization in the spectral lattice dimension

At every fixed positive time on a flat \(d\)-torus, every finite trigonometric observation experiment has an **exact stationary, countable, directed hidden Markov realization in \(d\) placement coordinates**. The spacing can be any prescribed \(a>0\), and the jump bound is finite and fixed for the entire infinite record. The chain can be irreducible, aperiodic and exponentially localized, with strictly positive site likelihoods after deleting identically absent letters. For the usual real first-band experiment on the square four-torus, four coordinates therefore suffice. The [reversible comparison](../dcet-fractals-chaos/jump-review.md) requires at least five.

The key is an exact return law on a directed auxiliary chain. During excursions into high frequencies we carry signed coefficients using centered functions on finitely many auxiliary states. Between excursions we propagate a finite positive low-frequency model. The return law makes the scalar factor joining them exactly one for every length, even when the next excursion starts immediately. No frequency is discarded from the output law.

Sections 1–7 treat stationary words with arbitrary positive integer gaps, endpoint kernels and exact recurring resets. **Sections 8–9 strengthen this to the full measured band at arbitrary mixed gaps in a prescribed compact positive interval.** The hidden steps commute and preserve the band isometrically with the correct forward and backward action and a strict operator norm cutoff off the band. Every stationary edge flow can be arbitrarily close to its reverse in relative terms. The remaining distinction is exact detailed balance. Neither version assumes a microscopic semigroup or allows unrestricted simultaneous zero-gap products.

## 1. A sufficient condition

Let \((X,\mu)\) be a compact metric probability space with full support and \(K\) a self-adjoint Markov step. Assume a complete real continuous orthonormal eigenbasis \((\phi_j)_{j\in J}\), with \(\phi_0=1\) and eigenvalues \(\lambda_0=1\), \(0<\lambda_j\le1\). Assume \(K^{1/2}\) has strictly positive continuous kernel. The symbol likelihoods \(f_i\ge0\) are continuous, sum to one, and have positive integrals. Suppose there is a map
\[
   u:J\longrightarrow\mathbb N_0^n,\quad u(0)=0,\quad
   \sup_x |u^{-1}(x)|\le h<\infty .
\]
Write \(r_j=\|u(j)\|_\infty\). Suppose for constants \(C,c>0\), \(\gamma>1\) and an integer \(L\ge1\),
\[
 \|\phi_j\|_\infty\le C(1+r_j)^C,\qquad
 \lambda_j\le C e^{-c r_j^\gamma},\qquad
 \langle\phi_j,f_i\phi_k\rangle=0
       \quad\text{if }\|u(j)-u(k)\|_\infty>L.                 \tag{C1}
\]
Then \(n\) placement coordinates suffice for the exact directed realization above. No dictionary on hidden sites occurs in the hypothesis.

Indeed, the symmetric transfer matrices
\[
  X_i=K^{1/2}M_{f_i}K^{1/2}
\]
give the word law \(\langle1,X_{i_1}\cdots X_{i_k}1\rangle\). They have strictly positive continuous kernels by positivity of the half-step. In the eigenbasis,
\[
 |X_i(j,k)|\le\sqrt{\lambda_j\lambda_k},
 \qquad \sum_i X_i(j,k)=\lambda_j{\bf1}_{j=k}.                  \tag{C2}
\]

## 2. A bounded-jump scalar chain with exact returns

For a large integer \(m\), put \(D=m+L\). We construct a scalar stochastic matrix \(B\) with stationary distribution \(\rho\). Its state space includes one ordinary site for each nonzero \(x\in\mathbb N_0^n\) and two copies of the origin. It embeds with positive separation and bounded jumps in \(n\) dimensions. Constants in the estimates below may depend on \(L,n\), but not \(m\).

* Between ordinary sites at sup distance at most \(L\), and in both directions between either origin copy and every ordinary site of radius at most \(D\), transition probabilities are at least \(e^{-C_1D}\). The same bound holds between origin copies.
* There is a nonnegative column \(a_0\) and a probability row \(b_0\), both supported on the origin copies and bounded independently of \(m\), with
\[
       \rho a_0=b_0{\bf1}=1,\qquad b_0 B^g a_0=1
                  \quad(g=0,1,2,\ldots).                         \tag{C3}
\]

**One coordinate.** Use a root \(o\) and ordinary states \(j=1,2,\dots\). At positive \(j\), make the move \(j\mapsto j-1\) with probability \(1-\epsilon\), and with the remaining probability choose uniformly among positive integers \(k\) with \(|k-j|\le L\), also including \(o\) in this choice when \(j\le D\). Identify 0 with \(o\). Choose \(\epsilon>0\) so small that
\[
          \theta=(1-\epsilon)/2+\epsilon 2^L<3/4.
\]
The transition killed at \(o\) maps the column \(2^j\) to at most \(\theta 2^j\). Thus the probability of avoiding \(o\) during \(l\) steps from \(j\) is at most \(2^j\theta^l\).

At \(o\) hold with probability \(s=1/4\). With total probability \(\eta=c_0 2^{-D}\) jump uniformly to \(1,\dots,D\). The first-return subprobability \(v_k\) contributed by these ordinary excursions satisfies
\[
              v_k\le c_0\theta^{k-2}
                    \le \tfrac12 s(1-s)^{k-1}\qquad (k\ge2)
\]
for a small fixed \(c_0>0\). Supply the remaining first-return probabilities \(q_k=s(1-s)^{k-1}-v_k\), \(k\ge2\), on two more lanes, outward \(U_j\) and returning \(V_j\), with \(V_0=o\). From \(o\) enter \(U_1\) with mass \(\sum_{k\ge2}q_k=1-s-\eta\). At \(U_j\), with denominator \(\sum_{k\ge 2j}q_k\), use numerators \(q_{2j},q_{2j+1},\sum_{k\ge2j+2}q_k\) to go respectively to \(V_{j-1},V_j,U_{j+1}\). Return deterministically from \(V_j\) to \(V_{j-1}\). These paths have precisely the asserted lengths and masses.

The first return to \(o\) is now geometric with parameter \(s\). Normalized expected occupation during one return cycle is stationary by telescoping incoming and outgoing visits. It gives mass \(s\) to \(o\). The renewal equation gives \((B_1^g)_{oo}=s\) for all \(g\ge1\), since the return generating function including time zero is
\[
      (1-sz/(1-(1-s)z))^{-1}=1+sz/(1-z).
\]
This irreducible aperiodic chain has exponential stationary spatial tails since the first return has an exponential tail and steps are bounded. Its ordinary, outward and returning sites use three slots per integer coordinate.

**Product and splitting.** Take the independent \(n\)-fold product with synchronous ticks. It is irreducible and aperiodic since each component can wait at its root. The all-root site has stationary mass \(p=s^n\) and positive-time returns equal to \(p\). Split it into copies \(o_+,o_-\), dividing all incoming probabilities equally and using the same outgoing row on either copy, including the prescribed split for returns. The resulting matrix is \(B\). Let \(a_0(o_+)=2/p,\ a_0(o_-)=0\) and put masses \(p/2,1-p/2\) respectively on these copies in \(b_0\). Then \(b_0a_0=1\). At every positive time the root-copy law from either starting copy has masses \(p/2,p/2\) there, proving (C3). The asserted transition lower bounds follow by multiplying the one-coordinate bounds and allowing the factor \(1/2\) at the split.

## 3. A finite positive compression

Split \(J=F\sqcup H\) at \(r_j\le m\). In the order \(F,H\) write
\[
       X_i=\begin{pmatrix}A_i&C_i\\ C_i^*&D_i\end{pmatrix}.
\]
Choose a finite positive quadrature \(\{(z_r,w_r)\}\), with \(\sum_r w_r=1\), exact for the products \(\phi_j\phi_k,\ j,k\in F\). Existence follows by taking the expectation of that finite vector in its compact convex hull and retaining a finite convex combination. The evaluation map
\[
       Uv(r)=\sum_{j\in F}v_j\phi_j(z_r)
\]
is isometric into the weighted grid space \(\ell^2(w)\), and \(Ue_0=1\). Set \(R_i=UA_iU^*\) and \(V_i=UC_i\). Thus the entry \(R_i(r,s)\) equals \(w_s\) times the low-low truncated kernel of \(X_i\) at \((z_r,z_s)\). By (C1) and (C2) these kernel expansions converge absolutely and uniformly to the positive continuous kernels. The equality holds everywhere because the continuous kernels agree in \(L^2\) and the measure has full support. In particular, for all large \(m\) and all letters,
\[
       R_i(r,s)\ge c_*w_s,\qquad
       \sup_{r,\,j\in H}|V_i(r,j)|+\sup_{j,k\in H}|D_i(j,k)|
                                 \le C_2 e^{-c_2 m^\gamma}.    \tag{C4}
\]
Here the first supremum ranges over all grid points \(r\) and high indices \(j\). The last estimate uses summability of \(\sqrt{\lambda_l}\|\phi_l\|_\infty\). The grid weights need no lower bound. The matrix \(R=\sum_iR_i\) is stochastic and preserves \(w\), while \(\sum_i V_i=0\) and \(\sum_iD_i\) is diagonal.

## 4. Positive implementation of the high-frequency terms

Over each scalar site \(x\) put the grid label \(r\) and a sign vector \(\sigma\in\Sigma=\{-1,1\}^h\) with uniform law. For ordinary sites let \(H_x=\{j\in H:u(j)=x\}\). On all other sites put \(H_x=\varnothing\). Assign distinct coordinate functions \(e_j(\sigma)\) of the sign vector to the indices within each \(H_x\). They are centered and orthonormal there.

Use the following edge matrices from \((x,r,\sigma)\) to \((y,s,\tau)\), with entries
\[
\begin{aligned}
 M_i=\frac{1}{|\Sigma|}\bigg[&B_{xy} R_i(r,s)\\
       &+w_s a_0(x)\sum_{k\in H_y}V_i(r,k)e_k(\tau)\\
       &+w_s b_0(y)\sum_{j\in H_x}e_j(\sigma)V_i(s,j)\\
       &+w_s\sum_{j\in H_x,\ k\in H_y}e_j(\sigma)D_i(j,k)e_k(\tau)
                                \bigg].                         \tag{C5}
\end{aligned}
\]
The second and third terms require a high site of radius at most \(m+L\) by (C1). The last term requires both ordinary sites to be within \(L\) of each other. On every potentially perturbed pair the baseline inside the brackets is at least \(w_sc_* e^{-C_1(m+L)}\), while the absolute perturbation is at most \(w_s C_3 e^{-c_2m^\gamma}\). Choose \(m\) once so the latter is less than half the former. All entries are nonnegative and every letter is positive on each allowed baseline edge.

The sum \(P=\sum_i M_i\) is stochastic and preserves \(\nu(x,r,\sigma)=\rho_x w_r/|\Sigma|\). Indeed the cross terms vanish upon summing letters and the last term has zero mean in either sign. The support is that of \(B\) with all finite auxiliary states accessible on each edge. Hence irreducibility, aperiodicity, bounded jumps and exponential localization hold.

**Equality of every word.** On the space of sign-independent functions \(g(x,r)\) and the space of functions \(\sum_{j\in H_x}v_j e_j(\sigma)\) independent of \(r\), the matrix \(M_i\) acts in blocks as
\[
         \begin{pmatrix}
          B\otimes R_i & a_0\otimes V_i\\
          b_0\otimes V_i^* & D_i
         \end{pmatrix},                                       \tag{C6}
\]
where the bottom left first averages the scalar coordinate using \(b_0\), and \(V_i^*\) uses the grid weights. This is direct multiplication of (C5) using sign orthogonality. Only finitely many high-mode coefficients are reached by a fixed word starting at the constant.

Expand a word between the constant column and \(\nu\) into low and high intervals. A low interval of \(g\) letters between two high intervals has scalar factor \(b_0 B^g a_0=1\), including \(g=0\). At the outer ends the factors are \(\rho B^g a_0=1\) or \(b_0 B^g{\bf1}=1\). An entirely low word has factor \(\rho B^g{\bf1}=1\). What remains is exactly the same block expansion for \(X_i\), since \(U^*U=I\) and \(Ue_0=1\). Therefore
\[
        \nu M_{i_1}\cdots M_{i_k}{\bf1}
           =\langle1,X_{i_1}\cdots X_{i_k}1\rangle              \tag{C7}
\]
for every word and every length. Summing over blank letters preserves every positive gap.

**Site emissions and placement.** One may use the arrival letter as an extra finite auxiliary state. To obtain strictly positive site likelihoods, choose a small \(\varepsilon>0\) with \(M_i\ge\varepsilon P/q\) entrywise for every one of the \(q\) letters. This is possible because (C4) and the half-baseline bound apply everywhere, and \(P\) is bounded above by \(3/2\) times the baseline for \(\sum_i M_i\), whose grid kernel is uniformly bounded. Decrease \(\varepsilon\) to make the inequality strict on the support and \(\varepsilon<1\). Set \(N_i=(M_i-\varepsilon P/q)/(1-\varepsilon)\). From a site \((v,i)\) transition to \((v',j)\) with probability \(N_j(v,v')\), where \(v\) denotes the triple in (C5). The stationary mass is \((\nu N_i)(v)\). At \((v,i)\) emit \(l\) with probability \((1-\varepsilon){\bf1}_{l=i}+\varepsilon/q\). Summing out the auxiliary letter recovers (C7). This is a conventional hidden Markov model with conditionally independent site emissions.

At most a fixed finite number of sites lie over each vector of nonnegative integer coordinates, including the lane, grid, root-copy, sign and arrival labels. Give each vector its own equal-size integer cube and use distinct slots for these sites. Every allowed step has coordinate displacement at most \(D\) before this finite enlargement. Scaling the resulting integer placement by \(a\) proves the spacing and jump assertions. All parameters have been fixed before any word length is specified.

## 5. Examples and scope

For a flat torus use real sine and cosine modes for one representative of each pair \(\{p,-p\}\) of nonzero frequencies. Send each to the vector \((|p_1|,\ldots,|p_d|)\). Multiplicities are bounded in terms of \(d\). Nonzero product coefficients for a finite Fourier likelihood require some \(\pm p\pm q\) in its support, implying (C1). Positive definite heat energies give the Gaussian bound in (C1), and the positive half-step kernel is the periodized Gaussian. This works for any fixed heat time, independently of how small its positive minimum is. If the likelihood frequencies span only a lattice of rank \(r\ge1\), take its own integral basis first. Haar integration and the restricted heat quadratic form give exactly the torus law in \(r\) variables, so \(r\) coordinates suffice.

The separation between directed and reversible realizations is about hidden dynamics. In the separating torus case, reversal of every observed word still preserves its probability. The [directed line problem](../dcet-fractals-chaos/directed.md) in visible rank four remains open. The construction supplies an upper bound without claiming optimality below the visible dimension.

## 6. Positive boundary kernels and exact initial data

The construction yields more than stationary equality. With \(\mathsf M_i\) denoting (C5) to distinguish it from multiplication by a function, there are stochastic kernels \(E\) from \(X\) to the countable states and \(D\) back to \(X\) such that
\[
 \mu E=\nu,\qquad \nu D=\mu,\qquad
 E\mathsf M_{i_1}\cdots\mathsf M_{i_k}D
     = K M_{f_{i_1}}K\cdots M_{f_{i_k}}K .                        \tag{C8}
\]
For the empty word \(ED=K\). Thus both endpoints can be specified. In particular, from any continuum probability law we can reproduce every word starting **after one heat step**, along with a final continuum endpoint one step after the last observation. The claim does not identify an unsmoothed continuum point with a discrete point.

Write \(c_j(z)=\sqrt{\lambda_j}\phi_j(z)\) and
\(g_z(r)=\sum_{j\in F}c_j(z)\phi_j(z_r)\). For \(v=(x,r,\sigma)\) use
\[
\begin{aligned}
 E(z;v)&=\frac{w_r}{|\Sigma|}
       \left[\rho_x g_z(r)+\sum_{j\in H_x}c_j(z)e_j(\sigma)\right],\\
 D(v;z')&=g_{z'}(r)+\sum_{j\in H_x}c_j(z')e_j(\sigma),
\end{aligned}                                                    \tag{C9}
\]
the second a density relative to \(\mu\). The low kernel tends uniformly to the strictly positive half-step kernel. On an ordinary nonzero site of radius \(l\), the stationary mass is bounded below by \(\exp[-C_4(m+l)]\). Indeed, from a root copy, a positive target coordinate can hold at zero, jump to 1 and increase by unit steps, reaching its target precisely at time \(l\). A zero coordinate just holds. The jumps to 1 cost at most \(C(m+L)\) in negative log probability per coordinate, and every other step costs a constant. Start at the root with stationary mass \(p\). The same lower bound, after adjusting constants, holds for \(b_0 B^g\) when \(g\ge l\), since there is mass at least \(p\) on the root copies at time \(g-l\).

For \(l>m\) the high sum in (C9) is bounded by \(C_5 e^{-c_5 l^\gamma}\). Increase the fixed \(m\) if needed. Both kernels are then strictly positive, with \(D\) uniformly bounded below and \(E(z;v)/\nu_v\) uniformly bounded above and below. They are stochastic by centering the signs and integrating the nonconstant modes. These same identities give the two marginal claims in (C8).

On the two spaces of (C6), the left boundary is the row \((\rho\otimes g_z^*,c_H(z)^*)\), where the grid functional uses \(w\). The right boundary is the column \(({\bf1}\otimes g_{z'},c_H(z'))\). The identical low-interval cancellation in (C6) gives the eigenbasis value \(c(z)^* X_{i_1}\cdots X_{i_k} c(z')\), exactly the right side of (C8). The high coefficients are absolutely summable uniformly in the endpoints, so finite truncation and passage to the limit justify the multiplication. For the site version at the end of §4 take the initial auxiliary letter given \(v\) according to the stationary conditional law and let the decoder ignore that letter. The one-letter site operator is then transition followed by observation. On functions ignoring the letter, it acts exactly by (C5).

**Finite preparations.** Suppose an initial probability \(\zeta\) has only finitely many nonzero eigenbasis coefficients. In the row \(\int E(z;\cdot)\,d\zeta(z)\) replace \(\rho\) by \(b_0B^g\) with \(g\) at least the largest radius of an active high mode. The row is still nonnegative by the lower bound just proved, now has finite support, and gives the same output and endpoint law. Every changed scalar factor is either \(b_0B^{g+l}{\bf1}\) or \(b_0B^{g+l}a_0\), both one. In particular
\[
       \beta=b_0\otimes w\otimes\mathrm{Unif}(\Sigma)
\]
prepares the entire stationary output starting from finitely many sites.

## 7. An exact recurring reset and a sharp dimension statement

One can require a **single hidden state** whose occurrence separates the observed past and future into independent copies of the corresponding stationary half-laws. Its visit indicators can even be iid Bernoulli. This strengthens the finite preparation in §6.

Lift the column \(\alpha(v)=a_0(x)\) to the states of (C5). If \(F(w)\) is the target probability of a word, (C3) and (C6) imply
\[
       \nu\mathsf M_w\alpha=\beta\mathsf M_w{\bf1}
                    =\beta\mathsf M_w\alpha=F(w),               \tag{C10}
\]
including the empty word. Consequently \(\xi=\beta P\) satisfies
\(\xi\mathsf M_w{\bf1}=\xi\mathsf M_w\alpha=F(w)\) by stationarity of the target and summation over the preceding letter.

Let \(N_i\) be as in §4 and \(m_i=F(i)\). Decrease \(\varepsilon\) if necessary so \(h_i=(m_i-\varepsilon/q)/(1-\varepsilon)>0\) for every letter. Choose a small \(\tau>0\) so the kernels
\[
            T_i(v,v')=N_i(v,v')-\tau\alpha(v)h_i\xi(v')         \tag{C11}
\]
remain strictly positive on every allowed edge, with \(\tau\|\alpha\|_\infty<1\). This is possible because \(\alpha\) is supported on finitely many root-copy states, all their outgoing rows have the same finite support, and \(\xi\) is supported there. We now use a departure letter in the state instead of the arrival convention of §4.

From \(v\) choose an expanded state using a kernel \(L_0\). Choose a single distinguished state \(*\) with probability \(\tau\alpha(v)\), or \((v,i)\) with probability \(T_i{\bf1}(v)\). At \(*\) emit with probabilities \(m_l\) and choose the next underlying state with law \(\xi\). At \((v,i)\) emit with probabilities \((1-\varepsilon){\bf1}_{l=i}+\varepsilon/q\) and choose the next underlying state with law \(T_i(v,\cdot)/(T_i{\bf1})(v)\). Call this kernel to underlying states \(Q_0\). Emissions are independent of this next choice given the expanded state. The expanded transition is \(P'=Q_0L_0\) with stationary law \(\nu L_0\). Its jumps are bounded since the single state \(*\) collapses only a finite root cell and exits only to the corresponding finite neighborhood. The ordinary expanded states preserve every original edge, yielding irreducibility and aperiodicity. Exponential localization persists.

If \(G_l\) denotes diagonal multiplication by the expanded likelihood, then
\[
        L_0 Q_0=P,\qquad L_0 G_l Q_0=\mathsf M_l.
\]
Indeed the term removed from the ordinary labels in (C11) is exactly restored by the marked state. The full boundary identity persists with \(E'=E L_0\), a decoder \(D'\) satisfying \(L_0D'=D\), and word operators \(G_l P'\). To see this, set \(D'(*;z)=1\) and
\[
       D'((v,i);z)=\frac{D(v;z)-\tau\alpha(v)}{1-\tau\alpha(v)}.
\]
Decrease \(\tau\) further using the uniform positive lower bound in §6. This is a probability density at every expanded state. Here the expanded convention is to emit first and then take the step to the next state.

**The reset law.** Prescribing a visit to \(*\) at a tick with unspecified emission replaces its transfer operator by \(\tau\alpha\xi\). If its letter is specified as \(l\), the operator becomes \(\tau m_l\alpha\xi\). At all other ticks leave the original transfers unchanged. By (C10), the joint probability of any \(k\) prescribed visits and prescribed letters on the intervening segments equals \(\tau^k\) times the product of the target word probabilities of those segments and the prescribed single-letter marginals at the visits. Blanks may be summed. In particular, visit indicators are iid Bernoulli of parameter \(\tau\), by inclusion-exclusion. Conditioned on the visits at these specified indices, leaving all other visit indicators unconditioned, the intervening segments are independent with their original stationary laws. Conditioning on *absence* of visits on intervening segments is a different condition.

**Sharpness with finite preparation.** For a separating torus experiment whose likelihood span contains the generating characters as in [the local test](../dcet-fractals-chaos/jump-review.md), the minimum dimension among stationary directed realizations admitting a finitely supported preparation of the stationary future is exactly the visible rank \(d\). This holds also if one requires the reset above. For the lower bound, the local tests give \(\asymp m^d\) pairs of word polynomials \(T_j,W_k\) of lengths \(O(m)\) with continuum value \(T_jW_k1=\delta_{jk}1\). A finitely supported initial row producing the same future word law forces the scalar matrix of these tests on the chain to equal the identity. It factors through the sites reachable from this support in \(O(m)\) steps. Packing gives rank \(O(m^n)\) in \(n\) coordinates. Thus \(n\ge d\). In a reset model use the next-state row from \(*\), which has finite support by spacing and bounded jumps. The same lower bound applies for any finite preparation reproducing one continuum initial law when the test is constant pointwise.

Ordinary stationarity alone allows the initial row to have infinite support. The lower bound in this paragraph does not dispose of that possibility.

## 8. All mixed times, the actual band and a full norm cutoff

There is a stronger form. Let \(K_s=e^{-s\mathcal L}\) be the heat family with energies \(E_j\), one simple constant mode, and assume (C1) for each member of a complete orthonormal real band \(\phi_i\), \(i\in I=\{j:E_j\le\Lambda\}\), including \(\phi_0=1\). The decay assumption is now \(E_j\ge c r_j^\gamma-C\). Require a positive continuous heat kernel at every positive time. These conditions hold for every finite complete band of a flat torus.

**Theorem.** On any prescribed compact positive interval \([s_0,s_1]\), one countable site set in \(n\) coordinates, one stationary measure, one bounded unital band isometry \(J\) and one family of irreducible aperiodic stochastic steps \(\mathcal P_s\) with a common jump bound suffice for all of the following. Put \(g_i=J\phi_i\).
\[
\begin{gathered}
 \mathcal P_s\mathcal P_t=\mathcal P_t\mathcal P_s,\qquad
 \mathcal P_s g_i=\mathcal P_s^*g_i=e^{-sE_i}g_i,\\
 \|\mathcal P_s|_{(J V)^\perp}\|<e^{-s\Lambda},
 \qquad V=\operatorname{span}\{\phi_i:i\in I\}.                   \tag{C12}
\end{gathered}
\]
All stationary mixed positive-gap moments agree, with each gap any nonempty composition of the specified steps, and with arbitrary band functions at the observed ticks. The model even matches simultaneous products of any fixed prescribed bounded degree at each tick upon enlarging the finite list used in the proof, provided those products lie in a larger finite band satisfying (C1). Only finitely many single-tick functions are needed for the basic assertion. The sites use evaluations of the band functions at a finite set of quadrature nodes generated by the proof. Thus any finite likelihood experiment in the band is available without changing the chain.

The cutoff is in operator norm on a reducing complement. It gives the specified complete band for the singular values and excludes every extra spectral value of modulus at least the cutoff. Detailed balance is absent. No microscopic semigroup identity is asserted. This version uses a different site lifting from §7. The one-state reset in §7 is not being claimed simultaneously in (C12).

### 8.1. Making the scalar chain strongly contracting

For every prescribed \(\kappa>0\) the scalar carrier in §2 can additionally satisfy
\[
                   \|B-{\bf1}\rho\|_{\ell^2(\rho)}<\kappa        \tag{C13}
\]
uniformly for all \(m\) large, with a changed constant in the lower edge bound and a jump radius \(O(m+L)\). The power of a carrier with suitable drift suffices.

In one coordinate change the holding probability at the root to \(s=1-\delta\), with \(0<\delta<1/2\) small. Replace the Lyapunov column \(2^j\) by \(R^j\) with \(R>2/\delta\). Take \(0<\epsilon<1/2\) so small that \((1-\epsilon)/R+\epsilon R^L<\delta\). Let the root send masses \(\eta_j=c_0 A^{-j}\) to \(1\le j\le D\), where \(A>2R\). Choose \(c_0\) sufficiently small that \(\sum_j\eta_j R^j\le s\delta/2\). Then the ordinary contributions are still at most half the geometric first-return mass for every \(k\ge2\). The residual ladder is unchanged in form. All these choices are independent of \(D\). The root-to-ordinary probabilities are bounded below by \(c_0 A^{-D}\), sufficient for §2.

Let \(\omega\) denote the new one-coordinate stationary law, \(H\) the transition killed at the root. Its ordinary block is the sum of the weighted inward shift \(S\), with entries \(1-\epsilon\) from \(j\) to \(j-1\) for \(j\ge2\), and an error of norm at most \(\sqrt\epsilon\). Indeed the nonnegative error has row sums at most \(\epsilon\) and incoming masses bounded by \(\omega\), so weighted Cauchy-Schwarz proves the bound. Also \(\|S\|\le1\).

For \(j>L\), balance of mass across the cut separating ordinary states \(j,j+1,\dots\) gives
\[
 (1-\epsilon)\omega_j\le
       \epsilon\sum_{k=j-L}^{j-1}\omega_k
                +\omega_o\sum_{k=j}^D\eta_k
 \le C_L(\epsilon+A^{-1})\omega_{j-L}.
\]
Here \(\omega_i\ge(1-\epsilon)\omega_{i+1}\) along ordinary states, and if the last sum is nonempty then \(\omega_{j-L}\ge\omega_o\eta_{j-L}\). In normalized coordinates \(S^L\) has entries at most \(C_L\sqrt{\epsilon+A^{-1}}\). Thus for \(k_0=\max(L,2)\) the ordinary block to power \(k_0\) has arbitrarily small norm by telescoping.

On the two additional lanes \(H\) is block triangular. Write \(Q_k=\sum_{l\ge k}q_l\). The stationary masses of \(U_j,V_j\) are \(\omega_o Q_{2j},\omega_o Q_{2j+1}\), respectively. The surviving shift on each lane has normalized entries at most \(\sqrt2\,\delta\), since \(Q_{k+2}/Q_k\le 2\delta^2\). The crossing block is a contraction, so the square of this triangular block has norm \(O(\delta)\). This makes the entire \(H^{k_0}\) small.

Let \(E_o\) be the site projection onto the root. The full one-coordinate step differs from \(E_o+H\) in norm by at most \(\delta+2\sqrt\delta\), extending \(H\) by zero there. For each off-diagonal block this follows from the outgoing root probability \(\delta\) in the forward or stationary reverse chain. The projection \(E_o\) differs from the constant projection by norm \(\sqrt\delta\). Telescoping \(k_0\) factors proves that the \(k_0\)-th power of the full step is arbitrarily close to the constant projection.

Take this power before forming the product and splitting the root. It preserves the positive-time return identities and all required edge bounds, since an ordinary edge can be followed by \(k_0-1\) holding steps at uniformly positive probability. On the product the centered norm is bounded by the maximum centered norm of the factors, by the orthogonal tensor decomposition into constants and centered vectors. Splitting only adjoins a zero direction. This proves (C13).

### 8.2. Exact mixed transfers

Fix \(a=s_0/2\) in §§8.2–8.4, using \(a\) here only as a time. Put \(\lambda_j(t)=e^{-tE_j}\) and use the asymmetric transfers
\[
             X_{s,i}=K_a M_{\phi_i}K_{s-a}.
\]
Products give the correct gaps because \(K_{s-a}K_a=K_s\). Use the same scalar carrier at every time, with (C13). Choose \(m\) so large that every band index lies at radius strictly less than \(m-L\). Choose the grid quadrature in §3 exact also for all triples \(\phi_j\phi_i\phi_k\) with \(i\in I,\ j,k\in F\). Denote grid nodes by \(r,\theta\), abbreviating \(\phi_j(z_r)\) to \(\phi_j(r)\). Write
\[
            k_t^m(r,\theta)=
              \sum_{j\in F}\lambda_j(t)\phi_j(r)\phi_j(\theta).
\]
These kernels are bounded above and uniformly bounded away from zero on \(a\le t\le s_1\) for all sufficiently large \(m\), by uniform convergence and positivity. The Markov step with entries \(w_\theta k_t^m(r,\theta)\) preserves the grid weights.

On the states \(v=(x,r,\sigma)\) of (C5), use local functions \(\psi_{x,j}(r,\sigma)\) defined for all \(j\in F\cup H_x\). They are \(\phi_j(r)\) for \(j\in F\) and \(e_j(\sigma)\) for \(j\in H_x\). At fixed \(x\) they are orthonormal for the product of grid and uniform sign laws. Define coefficients \(T_{s,i}(x,j;y,k)\) by multiplying \(X_{s,i}(j,k)\) by
\[
\begin{array}{c|cc}
      & k\in F & k\in H_y\\ \hline
 j\in F   & B_{xy} & a_0(x)\\
 j\in H_x & b_0(y) & 1
\end{array}
\]
and define the corresponding matrix by
\[
    \mathsf M_{s,i}(v,v')=
      \frac{w_{r'}}{|\Sigma|}
       \sum_{j\in F\cup H_x,\ k\in F\cup H_y}
        \psi_{x,j}(r,\sigma)\,
        T_{s,i}(x,j;y,k)\,\psi_{y,k}(r',\sigma').                 \tag{C14}
\]
Here \(v'=(y,r',\sigma')\). The part involving a high index always requires \(B_{xy}\ge e^{-C_1(m+L)}\), and both indices in that part have radius \(>m-L\). Its entries before the terminal weight are bounded by \(C e^{-c m^\gamma}\), uniformly in \(s\), using \(s-a\ge a\). While \(\mathsf M_{s,i}\) can be signed, the unit transfer \(\mathsf M_{s,0}\) is stochastic for large \(m\) with stationary law \(\nu\). In local orthonormal coordinates its action is \(B\) times \(\lambda_j(s)\) on each low grid frequency, and the scalar \(\lambda_j(s)\) on the unique position carrying each high frequency. It vanishes on the remaining local orthogonal complements.

The block calculation (C6) applies without any need for equal cross blocks. The \(a_0\) and \(b_0\) factors remain exactly as before. Hence, for every finite list of times and letters,
\[
     \nu\mathsf M_{s_1',i_1}\cdots\mathsf M_{s_l',i_l}{\bf1}
       =\langle1,X_{s_1',i_1}\cdots X_{s_l',i_l}1\rangle.        \tag{C15}
\]
Primes distinguish the named gaps from interval endpoints. A trailing time can be chosen arbitrarily since the continuum heat preserves one.

### 8.3. Factoring into site observables without losing either band action

The final sites will be \(w=(x,\theta,\eta)\), with \(\eta\) a uniformly distributed auxiliary sign vector independent of the grid label in the stationary law
\[
               \omega(w)=\rho_x w_\theta/|\mathcal E|.
\]
Write \(J_x=\{j\in F:r_j>m-L\}\cup H_x\). Use at least \(\max_x|J_x|\) independent sign coordinates in the common finite sign space \(\mathcal E\). Within each \(J_x\), assign distinct coordinates \(\eta_{x,j}\). Their indices may be reused at other positions. Denote by \(\Delta_{s,i}(x,j;y,k)\) the coefficients of (C14) with the low-low part deleted. Its two indices are in \(J_x,J_y\) whenever it is nonzero.

Let \(\zeta=m^{-b}\) for a fixed sufficiently large exponent \(b\). Define two kernels by
\[
\begin{aligned}
 \mathsf L(v,w)&={\bf1}_{x(v)=x(w)}\frac{w_\theta}{|\mathcal E|}
  \left[k_a^m(r,\theta)+
    \zeta\sum_{j\in J_x}\psi_{x,j}(r,\sigma)\eta_{x,j}\right],\\
 Q_s(w,v')&=\frac{w_{r'}}{|\Sigma|}
 \bigg[B_{xy}k_{s-a}^m(\theta,r')\\
 &\hspace{12mm}+
   \zeta^{-1}\sum_{i\in I,\ j\in J_x,\ k\in J_y}
     \phi_i(\theta)\eta_{x,j}\Delta_{s,i}(x,j;y,k)
                     \psi_{y,k}(r',\sigma')\bigg].              \tag{C16}
\end{aligned}
\]
The first perturbation is uniformly \(o(1)\) by polynomial size and sup bounds, taking \(b\) large enough. The second is \(o(B_{xy})\) on every allowed edge by the superexponential bound, and vanishes elsewhere. Thus both kernels are positive on their respective baseline supports. Their row sums are one, and
\(\nu\mathsf L=\omega,\ \omega Q_s=\nu\), by orthogonality and centering in (C16).

Put \(g_i(w)=\phi_i(\theta)\). Then
\[
              \mathsf L M_{g_i} Q_s=\mathsf M_{s,i}.             \tag{C17}
\]
In fact, the baseline product is the low-low term by triple quadrature. Both linear perturbations vanish by sign centering. The product of perturbations selects the same sender index by sign orthogonality and the same letter by grid orthogonality. This gives precisely the deleted part of (C14).

For \(i\in I\) put \(F_i(v)=\phi_i(r)\). The two orthonormal systems satisfy
\[
 \begin{aligned}
   \mathsf Lg_i&=\lambda_i(a)F_i,&\mathsf L^*F_i&=\lambda_i(a)g_i,\\
   Q_sF_i&=\lambda_i(s-a)g_i,& Q_s^*g_i&=\lambda_i(s-a)F_i .
 \end{aligned}                                                   \tag{C18}
\]
Each perturbation vanishes in the indicated action, either by sign centering or because \(I\) misses \(J_x\) at every position. The adjoints use the two stationary measures just specified. Thus the site transition \(\mathcal P_s=Q_s\mathsf L\) satisfies both band actions in (C12), with \(J\phi_i=g_i\). The word formula follows by inserting \(\mathsf L\) at the stationary left boundary and \(Q_s{\bf1}={\bf1}\) at the right boundary, then applying (C17) and (C15).

### 8.4. Commutation and cutoff

In \(Q_s\), every local receiving frequency \(k\) has a column coefficient equal to a fixed map times \(\lambda_k(s-a)\). This holds both in the baseline and in \(\Delta_{s,i}\) since the time-dependent heat is on the right of \(X_{s,i}\). On the same frequency \(\mathsf LQ_t=\mathsf M_{t,0}\) acts by \(\lambda_k(t)\) times a fixed map, namely \(B\) on the replicated low frequency and identity on a high frequency. On the remaining complements it is zero. Consequently \(Q_s\mathsf L Q_t=Q_t\mathsf L Q_s\) by equality of \(\lambda_k(s-a)\lambda_k(t)\) and \(\lambda_k(t-a)\lambda_k(s)\). This proves commutation. Hidden blank products retain additional powers of the carrier, so this argument does not assert a semigroup.

Deleting both perturbations in (C16) gives on sites the operator \(B\) tensored with the low grid heat \(k_s^m\) and sign averaging. The true product differs in operator norm by \(o(1)\), uniformly over the interval. Indeed each deleted kernel is bounded entrywise in absolute value by \(o(1)\) times its stochastic baseline, whose norm between the respective weighted spaces is at most one by Jensen's inequality. On the orthogonal complement of the band the baseline norm is at most
\[
                   \max\{\kappa,e^{-s E_+}\},
       \qquad E_+=\min\{E_j:E_j>\Lambda\}.
\]
Take \(E_+=+\infty\) if there is no higher mode. The bound follows by splitting each low frequency into its scalar constant and centered carrier components. Choose \(\kappa<e^{-s_1\Lambda}\). The bound is then uniformly strictly below \(e^{-s\Lambda}\) on the interval. Take \(m\) sufficiently large to preserve the gap after perturbation. This proves (C12).

The placement argument of §4 applies to the fixed finite number of new labels per scalar site. The transition support consists of every pair of labels on each allowed carrier edge, hence the same irreducibility and aperiodicity. The time interval may be arbitrarily far from zero or arbitrarily close to it while remaining compact and positive. If the norm cutoff is omitted, all other assertions work on the full ray \(s\ge s_0\) by uniform half-heat bounds, since the heat kernels converge uniformly to one at large time.

For the torus, this proves a loss of at least one required coordinate when detailed balance is removed, even retaining commuting steps, both exact band actions and a full singular-value cutoff. Exact optimality at \(d\) under finite preparation also applies to this lifting for the separating character experiment, since the finitely supported row \(\beta\mathsf L\) gives the stationary future by (C3), (C14) and (C17).

## 9. Bidirectional support and uniformly small time asymmetry

For every \(\varepsilon>0\), the model of §8 may additionally satisfy
\[
 e^{-\varepsilon}
 \le \frac{\omega_w\mathcal P_s(w,w')}
          {\omega_{w'}\mathcal P_s(w',w)}
 \le e^\varepsilon                                               \tag{C19}
\]
on every allowed edge, at every specified time. In particular, both directions are positive and the relative entropy rate against time reversal is at most \(\varepsilon\). The spacing stays fixed. The jump cap may grow with the required precision of detailed balance. This last dependence is essential for separating tori by [the fixed-cap obstruction](../dcet-fractals-chaos/jump-review.md). At each precision all word laws and the band conclusions remain exact.

We give a replacement for the one-coordinate carrier of §8.1. It uses only two infinite lanes plus the root. The key is to represent a signed difference of return moments by a positive entrance row and exit column on the second lane.

### 9.1. Return moments and positive normalization

Let \(H\) be a real symmetric entrywise nonnegative matrix on \(\ell^2(\mathbb N)\) of norm below one, with connected graph. Given finitely supported nonnegative vectors \(u,v\) with identical nonempty support, set
\[
              A=(I-H)^{-1}v,\qquad C=(I-H)^{-1}u.
\]
Both are strictly positive. Use the transitions
\[
   i\to j:\ H_{ij}A_j/A_i,\qquad
   i\to o:\ v_i/A_i,\qquad
   o\to i:\ u_i A_i .                                           \tag{C20}
\]
These are entries of a row-stochastic chain when combined with other lanes and a root holding probability that make the root row sum one. The first-return contribution at time \(k+2\) is \(\langle u,H^k v\rangle\), by cancellation of the \(A_i\) factors. The sum of these masses is the total entrance probability \(\langle u,A\rangle\). Relative to unit root mass, the stationary masses in the lane are \(A_i C_i\), by \(C=u+HC\). They are summable by Cauchy-Schwarz. When \(c v\le u\le v\) for \(0<c<1\), positivity gives \(c A\le C\le A\). Internal stationary flux ratios are \((C_i/A_i)/(C_j/A_j)\). The ratios on root links are \(u_i A_i/(v_i C_i)\) or their reciprocals. All are in \([c,c^{-1}]\). In normalized stationary coordinates the killed step is \(H\) conjugated by the diagonal with entries \(\sqrt{C_i/A_i}\), hence has norm at most \(\|H\|/\sqrt c\).

### 9.2. Two lanes realizing a geometric return law

Choose \(0<\delta<1/4\) small and \(s=1-\delta\). Prescribe root holding \(s\). The required remaining first-return probabilities at times \(k+2\) are \(s\delta^{k+1}\). Fix \(0<t<\delta/4\), chosen arbitrarily small relative to \(\delta\). On the ordinary lane take a positive definite symmetric band matrix \(H\) with positive entries on every diagonal of distance at most \(L\) and spectrum contained in \([0,t/2]\). For instance take a small positive multiple of
\[
            (2L+1)I+\sum_{j=1}^L(S^j+(S^*)^j)
\]
for the unilateral shift \(S\). Use \(u=v=b\,2^{-D}{\bf1}_{\{1,\ldots,D\}}\), where \(b>0\) is small independently of \(D=m+L\). Let \(\mu_v\) be the spectral measure of \(H\) at \(v\), so its mass is \(\|v\|^2\). This lane accounts for the moments of \(\mu_v\). All ordinary steps required in §2 have lower bounds \(e^{-C_1D}\). Indeed \(A_j\ge H_{ji} A_i\), giving \(H_{ij}A_j/A_i\ge H_{ij}^2\) wherever needed. At the root, \(u_i A_i\ge v_i^2\) on the prescribed support, and \(v_i/A_i\) uses \(A_i\le \|v\|/(1-\|H\|)\).

The remaining return moments are the moments of the signed measure
\[
      \sigma=s\delta\,\delta_{\delta}-\mu_v .
\]
Define a normalized positive measure \(\chi\) and scalar \(Z>0\) by
\[
           d\chi(\lambda)=\frac{d\sigma(\lambda)}
                             {Z(\lambda-t)(\lambda+t)}.          \tag{C21}
\]
The denominator has the sign of the numerator on each of the two disjoint pieces of support. By taking \(b\) small, the mean \(a_1=\int\lambda\,d\chi\) is at least \(\delta/2\), uniformly in \(D\). Indeed the negative part before division has mass \(b^2D4^{-D}\), and its denominator has absolute value at least \(3t^2/4\) before normalization.

Orthogonalize \(1,\lambda,\lambda^2,\dots\) in \(L^2(\chi)\), choosing positive leading coefficients. The basis is infinite since \(H^k v\) reaches the new last coordinate \(D+kL\) with nonzero coefficient, so \(\mu_v\) has infinite support. Polynomials are dense by uniform approximation on the compact interval. Multiplication by \(\lambda\) has a tridiagonal matrix \(G\) in this basis. Entries more than one diagonal away vanish by degree and symmetry, the off-diagonals are strictly positive by leading coefficients, and the diagonal entries are nonnegative by the support of \(\chi\). We have \(\|G\|\le\delta\), \(G_{11}=a_1\). Use the second lane (C20) with matrix \(G\) and vectors
\[
     u'=\sqrt Z (G-tI)e_1,\qquad v'=\sqrt Z(G+tI)e_1 .
\]
Both are strictly positive on \(\{1,2\}\) and zero elsewhere. Their ratio there lies in \([c,1]\) with \(c=(\delta/2-t)/(\delta/2+t)\). By (C21),
\[
        \langle u',G^k v'\rangle
            = Z\int\lambda^k(\lambda-t)(\lambda+t)\,d\chi
            = \int\lambda^k\,d\sigma .
\]
Thus the sum of the two lanes gives exactly the desired return law. In particular the entrance probabilities sum to \(\sum_{k\ge0}s\delta^{k+1}=\delta\). Both entrance and exit supports are finite, and the second lane has steps of size at most two counting its root links.

### 9.3. Uniform bounds and lifting

By (C20) the killed full step has norm at most \(\delta/\sqrt c\) in stationary coordinates. As in §8.1 the step differs from the stationary projection in norm by at most \(\delta+3\sqrt\delta+\delta/\sqrt c\). Take \(\delta\) sufficiently small for (C13) and \(t/\delta\) small enough that \(c>1/2\) and \(n\log(1/c)<\varepsilon/2\). The \(n\)-fold product has log flux ratios bounded by \(n\log(1/c)\) in absolute value. Root splitting preserves the ratios and the exact return identities. Exponential tails follow as in §2.

In §8 the unperturbed final site step is the carrier times a reversible grid heat and independent sign refreshment. Its log flux ratios therefore agree with those of the carrier. Each kernel in (C16) differs from its baseline by a relative \(o(1)\) on the common support, uniformly in \(s\). Summing the products of their entries gives the same relative \(o(1)\) for \(\mathcal P_s\), with exactly the same stationary measure as its baseline. Increasing \(m\) now gives (C19) together with all of (C12).

One may fix the spacing throughout and choose any compact positive time interval in advance. In the separating torus case no uniform bound on the jump ratio works as \(\varepsilon\downarrow0\) in \(n=d\). Indeed the total variation distance between the directed stationary edge law and its transpose is at most \((e^\varepsilon-1)/2\), contradicting (J5) at exact word equality if the cap stayed bounded.

### 9.4. A quantitative jump bound on flat tori

Fix the torus, band and compact positive interval. For \(0<\varepsilon<1/2\) one may take
\[
                    A_{\mathrm{jump}}
                      \le C\sqrt{\log(2/\varepsilon)}.            \tag{C22}
\]
Keep the ordinary low cutoff \(\|p\|_\infty\le m\) in Fourier indices, but group high modes at scalar positions
\[
        x(p)=\left(\left\lfloor\frac{|p_l|}{m+1}\right\rfloor
                                    \right)_{l=1}^d .
\]
Each nonzero position has \(O(m^d)\) high modes, with both sine and cosine counted. A nonzero high-high coefficient connects positions within sup distance one, since \(m>L\). A high mode coupled to a low one has position of sup radius one. Thus use §§9.1–9.3 with **scalar** bandwidth and root radius both equal to one. For the intermediate states \(v\) take as many sign coordinates as the largest high multiplicity. These states do not enter the final placement. The sums in (C14) and (C16) still have polynomial size in \(m\), and the perturbation terms containing a high mode still have Gaussian decay in \(m\).

For (C13) fix \(\delta\) once, and take \(t=c_1\varepsilon\) for a sufficiently small constant \(c_1>0\). In (C21) take \(b=c_2 t\) with \(c_2>0\) sufficiently small to ensure \(a_1\ge\delta/2\). Use the ordinary matrix with entries proportional to \(t\). In (C20) each required ordinary edge then costs at most a constant times \(\log(2/\varepsilon)\) in negative log probability, by the lower bounds of §9.2. Hence the perturbed pairs in (C14) all satisfy \(B_{xy}\ge c_3\varepsilon^{C_3}\). The remaining scalar edges need no lower bound. Choose \(c_1\) small enough for the product carrier to have absolute log flux ratios below \(\varepsilon/2\).

The sign vector \(\eta\) in the **final** sites is unnecessary. Replace its coordinate functions by grid functions
\[
                \eta_{x,j}(\theta)=\sqrt2\cos(q_{x,j}\cdot\theta)
\]
in \(2\pi\)-periodic torus coordinates. For each \(x\), take distinct integer vectors from a box \([3m,C_4m]^d\), separated by more than \(2L\) in sup norm. A sufficiently large fixed \(C_4\) provides enough vectors for the largest \(O(m^d)\) multiplicity. They can be reused at other scalar sites. Use a uniform product grid of side length \(N>C_5m\) with \(N=O(m)\), choosing \(C_5\) so large that every product below integrates exactly by Fourier orthogonality. The grid used for \(\theta\) is the same as that used for \(r\). The final sites are just \((x,\theta)\), with mass \(\rho_x/N^d\).

Any single \(\eta_{x,j}\) has zero integral against a polynomial with frequencies of sup norm at most \(m+2L\). Two such functions at the same \(x\), multiplied by a polynomial of bandwidth \(2L\), integrate to the polynomial's mean times \({\bf1}_{j=j'}\) by the product-to-sum identity. These identities cover all linear and quadratic terms in (C16)–(C18), including both adjoints. For example a linear perturbation from \(Q_s\) in (C17) is paired with one low kernel of bandwidth \(m\) and two band letters. There are no cubic perturbation terms.

Take \(\zeta=\exp(-c_6m^2)\) for a sufficiently small \(c_6>0\). The two perturbations relative to their baselines are bounded by
\[
                 C\,m^C\varepsilon^{-C}\exp(-c_7m^2)
\]
for fixed positive constants. Thus \(m=\lceil C_8\sqrt{\log(2/\varepsilon)}\rceil\), with a sufficiently large fixed \(C_8\), suffices for the cutoff and the remaining \(\varepsilon/2\) of the log flux budget. The scalar jump radius stays bounded independently of \(m\) and \(\varepsilon\). There are \(O(m^d)\) final states per integer position, fitting in an integer cube of side \(O(m)\). This proves (C22).

For the separating first band, (J5) only gives a lower bound of order \((\log\log(1/\varepsilon))^{1/d}\). The gap between these rates remains open.

## 10. A shorter route through a reversible scalar chain

The auxiliary chain itself can in fact be reversible. This gives a second, shorter proof of the carrier needed in §§8–9. The full site steps after (C16) remain directed. The two compactly supported vectors in (C3) are deliberately different.

Take two copies of \(\mathbb N_0\) with signs \(+,-\). At positive positions move outward with probability \(p\), inward with \(q>p\), and hold with \(r=1-p-q>0\), preserving sign. At zero go outward with \(p\), switch sign in place with \((q-p)/2\), and hold with \(r+(p+q)/2\). Call this matrix \(B_1\). Its reversible masses are \((1-\lambda)\lambda^j/2\) per sign, with \(\lambda=p/q\).

On the sign-even and sign-odd sectors, in normalized coordinates, the two matrices \(H_+,H_-\) have diagonal \(r\) at positive positions and off-diagonal \(\sqrt{pq}\). Their root diagonals are \(r+q,r+p\), respectively. Their root spectral measures satisfy
\[
               \mu_+=(1-\lambda)\delta_1+\lambda\mu_- .         \tag{C23}
\]
Indeed the common positive-position tail has first resolvent entry \(h=(z-r-pq h)^{-1}\) by elimination. The two root entries are \(h/(1-qh)\) and \(h/(1-ph)\). The first minus \(\lambda\) times the second is \((1-\lambda)/(z-1)\) by the equation for \(h\). Expansion at infinity gives (C23) by polynomial density. The odd-sector norm is at most \(r+2\sqrt{pq}\) by absolute row sums. The root vector is cyclic in each tridiagonal matrix, by induction along its nonzero off-diagonals. Thus (C23) gives this same bound for the whole centered norm. Taking \(r=p\) and \(q=1-2p\) makes it arbitrarily small.

Use \(b_0\) concentrated at \((0,+)\) and \(a_0\) equal to \(1,(1+\lambda)/(1-\lambda)\) respectively on \((0,+),(0,-)\), zero elsewhere. Its stationary mean is one. Then (C23) says exactly
\[
               b_0 B_1^k a_0
             =\frac{\int x^k\,d\mu_+-\lambda\int x^k\,d\mu_-}
                      {1-\lambda}=1\qquad(k\ge0).                \tag{C24}
\]
Take \(B_1^{D+1}\) and then a product in \(n\) coordinates, with tensor products of the two boundary vectors. Assign the ordinary positions the all-plus sign. Each required ordinary edge of radius at most \(L\), and each edge in either direction from any root sign to an ordinary position through radius \(D\), is realized with probability at least \(e^{-C(D+1)}\) by unit moves, at most one switch per coordinate, and holding. The jump remains \(O(D+1)\). These are all carrier conditions for §8. The position marginals are exponential. In §9.4 take \(D=1\), since the high modes have been grouped. Then \(p,q,r\) can be fixed independently of \(\varepsilon\), and the carrier has exactly balanced fluxes. Only the perturbations in (C16) cost log flux, recovering (C19)–(C22).

This version need not have identical rows at the root signs. The reset lifting of §7 used the original split carrier. The point of (C24) is that one can localize a scalar return identity even in a reversible chain by using *different* incoming and outgoing preparations. Using one preparation with its own stationary adjoint would force it to be constant by the zero-step identity and equality in Cauchy-Schwarz.

## 11. Spheres, real projective spaces and products

The spectral placement condition (C1) holds in exactly \(d\) coordinates for a round \(S^d\), every finite complete band and every positive heat time. To see this, write \(\mathcal H_l^{k}\) for degree-\(l\) spherical harmonics on \(S^k\). Use the successive rotation subgroups acting on the first \(k+1\) Euclidean coordinates, \(1\le k\le d\). A real orthonormal basis has simultaneous labels
\[
                  0\le l_1\le l_2\le\cdots\le l_d ,
\]
with at most two functions per label. The top energy is \(l_d(l_d+d-1)\) on the unit sphere. At every level the basis function, as a function of the angular variable in the first \(k+1\) coordinates, is a degree-\(l_k\) spherical harmonic times a factor independent of that angular variable.

Here is a direct construction. In \(k+1\) variables \((x,z)\), let \(P(x)\) be homogeneous harmonic of degree \(j\le l\) in \(k\) variables. Extend it harmonically by
\[
 P(x)\sum_{b=0}^{\lfloor(l-j)/2\rfloor} c_b |x|^{2b}z^{l-j-2b},
 \quad c_0=1,\quad
 c_{b+1}=-\frac{(l-j-2b)(l-j-2b-1)}
                 {2(b+1)(2j+k+2b)}\,c_b .
\]
The recurrence follows by applying the Euclidean Laplacian. Distinct \(j\)'s are orthogonal on the sphere by angular integration. For fixed \(j\) the extension is injective by its leading power of \(z\). These spaces exhaust \(\mathcal H_l^{k}\) because
\[
 \sum_{j=0}^l
 \left[\binom{j+k-1}{k-1}-\binom{j+k-3}{k-1}\right]
       =\binom{l+k}{k}-\binom{l+k-2}{k},
\]
using zero for binomial coefficients with too small an upper index. The harmonic dimensions follow by splitting homogeneous polynomials into harmonics and multiples of squared radius, or by the surjectivity of the Laplacian onto polynomials of degree two less. The latter follows by successively correcting \(|x|^2 P\) with multiples of \(|x|^{2b+2}\Delta^b P\) until the derivatives vanish. Iterate from the cosine and sine basis on \(S^1\) and normalize. These harmonics are complete since polynomial restrictions are dense.

At any nested level \(k\), multiplying by an ambient coordinate either leaves the angular degree unchanged or moves it by one. Indeed a degree-\(j\) harmonic multiplied by a coordinate splits into harmonics of degrees \(j+1\) and \(j-1\) on the corresponding sphere, since the resulting polynomial is killed by two Laplacians. A polynomial observation of degree \(L\) therefore moves each \(l_k\) by at most \(L\). This proves the bandwidth assertion of (C1). The squared sum of an orthonormal basis at fixed top degree is rotation invariant and integrates to the dimension, so every normalized basis function has polynomially bounded sup norm. The energy and hence the required heat decay follow by separating the radial and angular parts of the Euclidean Laplacian on homogeneous harmonics. Positive-time kernel positivity on the connected sphere follows from the heat maximum principle.

On \(\mathbb{RP}^d\), retain the even top degrees. This is the antipodally invariant subspace and all the same bounds hold. Finite products of these spaces and flat tori use concatenated coordinates and tensor harmonics. The sup bounds multiply, total energy is a sum and only finitely many tensor degrees occur in any fixed band. Consequently §§8–9 apply with \(n\) equal to the sum of the factor dimensions. In separating experiments covered by the homogeneous local tests, the finite-preparation lower bound in §7 is again sharp. The quantitative bound (C22) used a torus-specific quadrature argument.

### 11.1. Small placement without Fourier modulation

The same order of upper bound as (C22) holds on the examples above. More generally, suppose in (C1) that products \(\phi_j\phi_k\phi_i\), with \(j,k\in F\) and \(i\in I\), are contained in the span through radius \(C m\), for a fixed \(C\). This includes the products with one or two factors omitted. Then (C19) is attainable with
\[
               A_{\mathrm{jump}}\le
                       C'\big(\log(2/\varepsilon)\big)^{1/\gamma}.
                                                                    \tag{C25}
\]
The examples in §11 have \(\gamma=2\) and the extra product hypothesis by polynomial degree. The following quadrature trick also gives an alternative to the modulation in §9.4.

Group the original index coordinates componentwise into blocks of width \(m+1\) as in §9.4. Each \(J_x\) now has at most \(K=O(m^n)\) indices. Use §10 with the scalar radius fixed to one. It remains to implement the auxiliary signs and triple quadrature with \(O(m^n)\) final labels per spatial position.

Fix a finite positive quadrature \(\nu_0\) for all products \(\phi_i\phi_l\), \(i,l\in I\). Its size is independent of \(m\). The polynomial
\[
          H_m(z)=\sum_{r_j\le Cm}\phi_j(z)\int\phi_j\,d\nu_0
\]
has polynomial sup norm by (C1). Take \(\xi=m^{-b}\) with \(b\) fixed large, so \(1-\xi H_m\ge1/2\). Use a positive quadrature of size \(O(m^n)\) for the spectral span through \(Cm\) against \((1-\xi H_m)d\mu\), by finite convexity. Add \(2K\) distinct labelled copies of \(\nu_0\), each of mass \(\xi/(2K)\). The sum is a probability quadrature exact on that span by orthonormality. Distinct labels at identical grid points are allowed.

For the \(j\)-th auxiliary coordinate use the grid function \(\eta_j\) equal to \(+\sqrt{K/\xi}\) on copy \(2j-1\), \(-\sqrt{K/\xi}\) on copy \(2j\), and zero elsewhere. Its integral against *any* function of the underlying grid point is zero. Different coordinates have disjoint supports, and
\[
        \int \eta_j^2 \phi_i\phi_l\,d\mathrm{grid}
                         =\int\phi_i\phi_l\,d\nu_0
                         ={\bf1}_{i=l}\qquad(i,l\in I).
\]
These are exactly the first and second sign tests in (C16)–(C18). Polynomial sup bounds suffice. Take \(\zeta=\exp(-c_6 m^\gamma)\) for small fixed \(c_6>0\), then \(m\) of order \((\log(2/\varepsilon))^{1/\gamma}\) with a large constant. The same relative bounds as in §9.4 prove (C25). There is no charge in the placement for the intermediate state space, since the actual transition is the product \(Q_s\mathsf L\) on the final labels alone.
