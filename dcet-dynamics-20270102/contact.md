# An entropy increment before every heavy critical reading

Use the weak positive cosine window, the stationary sign law \(\nu\) and any prescribed chart \(T_q\), including finite, infinite and empty histories. For \(w\) a finite word write
\[
 T_q(wx)=a_w+W_w T_{\bar w q}(x),\qquad
 \mu=(T_q)_*\nu.
\]
Here \(a_w\) is the left endpoint, \(W_w=W_w(q)>0\) the width and \(\bar w\) the reversal. A stop at width \(r\) reads through the first word with \(W_w\le r\).

**Theorem AC.** There are absolute constants \(A>1\) and \(c_0>0\) with the following property in a sufficiently weak window. Let \(L\) be a large integer, \(K=\lceil A L\rceil\), \(j\ge 3K+2\) and \(h_*=j-K-2\). Take any event \(E\) determined by the stopped word at \(2^{-h_*}\), and \(B\ge1\) such that
\[
                         \nu[u]\le B W_u
\]
for each retained stopping word \(u\). Put \(m=(T_q)_*(\nu|_E)\), with no normalization. For any translated grid of mesh \(2^{-j}\), denote its cells by \(I\) and their left and right halves by \(I^-,I^+\). Then
\[
  \boxed{\displaystyle
        \sum_{I:\ 2^j m(I)\ge B\,2^{40K}}
                |m(I^+)-m(I^-)|\le C_\epsilon\,2^{-c_0 L}.}    \tag{AC1}
\]
Constants and the threshold for large \(L\) may depend on the fixed strength, uniformly over all other inputs. This estimate and the [deterministic barrier argument](fourier.md) give the ordinary arcsine law with absolute coefficient one at every critical chart. The proof of (AC1) itself needs no criticality assumption, beyond the weak-window estimates used below.

There are three steps. A local spread of the competing charts makes a much finer measured bit nearly fair. Two distinct candidates are exponentially unlikely to agree in a long suffix when weighted by their actual probabilities. Finally the spread in the first step can be guaranteed at **one** of finitely many earlier scales per path, using the second step. The scales can be tried in chronological order.

## 1. A local Fourier estimate for mixtures

Use [Theorem F and its notation](fourier.md). A component has scalar map \(F_\lambda(x)=z+sT_p(x)\), \(0.4\le s\le2\), and input \(\nu\) conditional on an earlier word \(w\), with \(p=\bar w q\). Record its four coordinates
\[
                    P(\lambda)=(z,s,\epsilon u_{p,1},\epsilon b_{p,2}).
\]
Distances here are sup distances. They control \(C^1\) differences of the maps on the state ball at fixed strength by (F4)–(F7). Distance \(r\) forces at least \(\frac14\log_2(1/r)-O_\epsilon(1)\) common initial digits of \(p\) by (F2), unless the histories coincide.

Fix a sufficiently small absolute \(\delta>0\) and put
\[
                    a=1-\delta,\qquad b=1-\delta/2 .
\]
For every fixed sufficiently small absolute \(\alpha>0\), after shrinking the weak window there is \(\sigma>0\) with the following property. Put \(T=2^k\), assume \(|w|\ge k\), and take a positive mixture of mass at most one whose parameter diameter is at most \(T^{-a}\). Assume that every parameter ball of radius \(T^{-b}/4\) has mixture mass at most \(T^{-\alpha}\). If \(f\) is bounded by one, constant on the children of a translated mesh \(1/T\) and of mean zero on each parent, then for the output mixture \(\tau\)
\[
                             \left|\int f\,d\tau\right|
                                    \le C_\epsilon T^{-\sigma}. \tag{AC2}
\]
A parent has length \(1/T\). There is no independence assumption among location, scale and chart. If the mixture and ball bounds have a common factor \(M\), multiply the conclusion by \(M\).

### The annular bound

Use an arbitrarily small absolute \(\eta>0\), chosen after \(\delta,\alpha\) and the exponent in (F1), with \(100\eta<\delta\). Take the window weak enough that single-step widths, masses and ratios of \(A(w)=N_2(w)/N_1(w)^2\) are between \(2^{-1-\eta}\) and \(2^{-1+\eta}\). Use the same \(\eta\) in [the near-one interval estimate B2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md) and in the uniform congestion bound of [intervals](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/intervals.md). We prove, for some \(\sigma_0>0\),
\[
     \int_{T^{1-\eta}\le|\xi|\le T^{1+\eta}}
                    |\widehat\tau(\xi)|^2\,d\xi
                              \le C_\epsilon T^{-\sigma_0}.      \tag{AC3}
\]

Fix a reference component \(F_*\). All earlier input laws can be replaced by its conditional law \(\rho\) with \(O_\epsilon(T^{-0.2})\) error in the densities relative to \(\nu\). Indeed the words have length at least \(k\), their reversed words have at least \(ak/4-O_\epsilon(1)\) common digits, and the conditional likelihood is the inner product involving \(V_1\) in [B1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md), with variation \(O(0.51^l)\) at \(l\) common digits.

Within the common law split the input into length \(d=\lfloor(1-2\delta)k\rfloor\) boxes \(J\). Define
\[
 F_J(\xi)=\int_{[J]}e^{i\xi F_*(x)}d\rho(x),\qquad
 Q_J(\xi)=\int e^{i\xi(F_\lambda(x_J)-F_*(x_J))}d\gamma(\lambda),
\]
where \(\gamma\) is the mixing measure and \(x_J\) any representative. The transform on \(J\) is \(F_J Q_J\) up to error
\[
     C_\epsilon\rho[J]\big(T^{-0.2}+T^{1+\eta-a}0.51^d\big)
                            \le C_\epsilon\rho[J] T^{-0.19} .
\]
This uses the \(C^1\) difference bound and state contraction. Keep the actual box transforms when discarding far pairs. For each smooth dyadic annulus of radius \(R\) meeting the integration range, two boxes are near when their reference values differ by at most a large constant times \(T^{-1+2\delta+\eta}\). The omitted pairs give \(O_\epsilon(T^{-2})\) by integration by parts in the rescaled Fourier integral sufficiently many times, since the offset errors are smaller than that distance and \(R T^{-1+2\delta+\eta}\gtrsim T^\delta\). The degree is at most \(C_\epsilon T^{5\eta}\) by congestion, covering a neighbor interval by intervals of the minimum depth-\(d\) width as in [B11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md). Thus on the annulus it suffices, with this degree loss, to bound
\[
                    \int\sum_J |F_J(\xi)|^2 |Q_J(\xi)|^2\,d\xi .
\]
Indeed use smooth nonnegative majorants, \(2|uv|\le |u|^2+|v|^2\) on near pairs, and \(\sum_J\rho[J]^2\le C T^{-1+2\delta+\eta}\) for the squared errors.

At this point the variation of the reference transforms with frequency matters. Conditional on the first and last \(\lfloor d/3\rfloor\) digits of a \(\rho\)-random box \(J\), uniformly for \(|\xi|\asymp R\), we have
\[
             \mathbb E\left(\frac{|F_J(\xi)|^2}{\rho[J]^2}
                         \ \middle|\ \text{ends}\right)
                            \le C_\epsilon T^{-2\delta+6\eta}.   \tag{AC4}
\]
Choose \(\delta\) small enough that the middle block meets (F11) with frequency parameter \(T^{3\delta}\). To check (AC4), expand \(F_*(Jz)\) by (F12) at the finite state \(u_J\), and freeze its derivative in direction \(h_J\), the quotient \(Q_{\bar J}\) of (F12) and the input law of \(z\) at one completion of the ends. The derivative is bounded above and away from zero by (F4) at the fixed strength. The phase and likelihood errors are \(O_\epsilon(T^{-0.15})\) by \(0.51^{\lfloor d/3\rfloor}\) forgetting and the quadratic Taylor bound. The remaining transform in modulus is that of the fixed quotient law at \(\xi c_* A(J)\), whose magnitude of argument lies in \([T^{2\delta-3\eta},T^{2\delta+3\eta}]\) for large \(T\). By (F11) each unit interval has conditional probability at most \(C_\epsilon T^{-2\delta+3\eta}\), also for \(\rho\) by bounded Gibbs likelihoods. The sum of the squared suprema of this transform on the tested unit intervals is \(O_\epsilon(T^{2\eta})\) by the B2 ball bound of exponent \(1-\eta\) and the unit interval Sobolev argument of Theorem F. This proves (AC4).

One may freeze \(Q_J(\xi)\) at the first \(\lfloor d/3\rfloor\) digits with error \(O_\epsilon(T^{-0.15})\), by the same small \(C^1\) difference estimate. Applying (AC4), then unfreezing this factor, bounds the required squared sum at each frequency by
\[
           C_\epsilon T^{-1+7\eta}
           \left(\int |Q(x,\xi)|^2d\rho(x)+T^{-0.1}\right),
\quad Q(x,\xi)=\int e^{i\xi(F_\lambda(x)-F_*(x))}d\gamma(\lambda).
\]
We used \(\max_J\rho[J]\le C T^{-1+2\delta+\eta}\).

Average the integral in parentheses over the smooth annulus, dividing by \(R\). Expand the square. Parameter pairs closer than \(T^{-b}/4\) cost at most \(T^{-\alpha}\). On other pairs, if the scale and chart separation \(D\) of (F1) exceeds \(c_\epsilon T^{-b}\), (F1) gives a bound \(C_\epsilon T^{-\gamma_0\delta/3}\) with \(\gamma_0>0\) its absolute exponent. Otherwise translation dominates everywhere by (F7), taking \(c_\epsilon\) sufficiently small. Integrate in frequency first for a bound \(O_\epsilon(T^{-\delta/3})\). These gains beat the \(O(T^{13\eta})\) losses by choosing \(\eta\) sufficiently small. Summing the \(O(k)\) annuli proves (AC3).

### From the annulus to a signed reading

Translate the common support into a fixed compact interval and truncate \(f\) to whole parent cells covering a unit neighborhood, keeping zero average on each. Smooth \(\tau\) by a probability Schwartz function with Fourier support of radius \(T^{1+\eta}\) and spatial scale \(T^{-1-\eta}\). The error against \(f\) is \(O_\epsilon(T^{-c\eta})\). Outside a displacement \(T^{-1-\eta/2}\) use the Schwartz tail, and at smaller displacements count \(O(T)\) possible boundaries using B2 at exponent \(1-\eta/10\). For the smoothed pairing, the middle frequencies are controlled by (AC3) and \(\|f\|_2=O(1)\). Below \(T^{1-\eta}\), the \(L^2\) norm of \(\widehat f\) is \(O(T^{-\eta})\), since the primitive of \(f\) has \(L^2\) norm \(O(1/T)\). The low-frequency \(L^2\) norm of \(\widehat\tau\) is \(O_\epsilon(T^{\eta/10})\) by B2 and Gaussian majorization. This proves (AC2).

## 2. The mass of a long matching suffix

Fix a target level \(j\), let \(h=j-k\) and take all words stopped at \(2^{-h+U}\) for any fixed \(0\le U\le1\). Write \(\mathcal W_h\) for this complete cut and
\[
       P_h(w)=(2^h a_w,2^h W_w,\epsilon u_{\bar wq,1},
                                     \epsilon b_{\bar wq,2}).
\]
All normalized widths lie in \([0.4,2]\). The translation coordinate may be large, which is immaterial locally. Let \(w\in\mathcal W_h\) be the word on the sampled input \(x\), \(I=I_j(x)\) the target cell of \(T_q(x)\), and put
\[
       D_k(r)=2^h\sum_{w'\in\mathcal W_h:
                   \ |P_h(w')-P_h(w)|\le2^{-r}}\nu[w'] .
\]
The cut phase is suppressed in this notation. The sum always uses the unrestricted word probabilities.

We need a constant \(c_1>0\), absolute in all sufficiently weak windows, such that for \(j\ge3k+2\),
\[
  \nu\left\{D_k(ak)-2^h\nu[w]>
                        2^{-c_1 k}2^j\mu(I)\right\}
                                     \le C_\epsilon 2^{-c_1 k}. \tag{AC5}
\]
All bounds in this section are uniform in the translation of the target grid and the cut phase.

For each distinct word \(w'\) counted, remove the longest common suffix \(\rho\), writing \(w=u\rho,\ w'=v\rho,\ g=|\rho|\). Then \(g\ge k/6\) for large \(k\). Indeed both lengths are at least \(k\), and if the suffix is shorter than both, the preceding signs differ and (F2) applies. Bounded distortion gives \(W_v\asymp W_u\), because \(W_{u\rho}/W_u\) and \(W_{v\rho}/W_v\) are comparable uniformly by the chart width formula. The two parent hulls are within \(C W_u\). For each fixed \(u\), list all possible \(v\) with these two geometric bounds and either differing last signs or precisely one of \(u,v\) empty. Write \(M_u\) for the sum of their word probabilities. For any point \(Y\) in the hull of \(u\),
\[
                         M_u\le C\mu(B(Y,C'W_u)).
\]
Indeed the candidate hulls lie in that enlargement, and comparable widths have bounded multiplicity along any one sign sequence.

For each fixed pair in this list the set of continuations \(z\) that can have such a shared \(g\)-word has conditional probability, given \(u\), at most
\[
                                C_\epsilon 2^{-c_2 g}           \tag{AC6}
\]
for an absolute \(c_2>0\). In fact the two continuations using the **same** \(z\) must satisfy
\[
 \left|\frac{a_u-a_v}{W_u}+
        T_{\bar u q}(z)-\frac{W_v}{W_u}T_{\bar v q}(z)\right|
                         \le C\, 2^{-h}/W_u\le C'(0.51)^g.
\]
Both terminal hulls have diameter \(O(2^{-h})\), and their left endpoints differ by at most \(2^{-h}\). For different last signs the scale and chart separation of (F1) is bounded below in terms of \(\epsilon\) by (F2). For exactly one empty word the two scales differ by a fixed amount, even if the reversed histories happen to coincide. Apply (F1) and majorize the short interval by a Gaussian. A Fourier bound \(C_\epsilon(1+|\xi|)^{-\gamma_0}\) gives interval mass \(O_\epsilon(t^{\min(\gamma_0/2,1/2)})\) at length \(t\), proving (AC6).

Here is the necessary control of the likelihood denominator. For any \(0\le t\le j\) integer, any fixed \(C\), any \(\lambda>0\),
\[
       \Pr\{2^j\mu(I)<\lambda 2^t\mu(B(Y,C2^{-t}))\}
                                                   \le C'\lambda. \tag{AC7}
\]
For each offending cell enlarge its ball to one about the cell center, sum the resulting bounds on cell mass and use overlap at most \(C'2^{j-t}\). In our application \(2^{-t-1}<W_u\le2^{-t}\). Since \(W_w\asymp2^{-h}\), the single-step width estimates give
\[
                 |t-(h-g)|\le \eta g+C.
\]
Thus for each \(g\ge k/6\) we may remove probability \(O((1+g)2^{-\kappa g})\) to ensure
\[
                       2^j\mu(I)\ge c\, 2^{-\kappa g}M_u/W_u
\]
at all possible \(u\) on the sampled path. Take \(\kappa>0\) small compared to \(c_2\).

On the retained event the contribution of one \(v\rho\) divided by \(2^j\mu(I)\) is at most
\[
            \frac{2^h\nu[v\rho]}{2^j\mu(I)}
                \le C\,2^{(2\eta+\kappa)g}\frac{\nu[v]}{M_u}.
\]
This follows from \(2^hW_u\le C2^{(1+\eta)g}\) and the conditional cylinder upper bound \(2^{-(1-\eta)g}\). At given \(u,v,g\) the suffix \(\rho\) must be the actual next \(g\) digits. Apply (AC6) after dropping the other requirements. The sum over listed \(v\) of the weights \(\nu[v]/M_u\) is one when the list is nonempty. The sum of \(\nu[u]\) over the allowed widths is \(O(1+g)\) by the same width range and bounded multiplicity. Consequently the expected normalized contribution at this \(g\), outside the removed set, is bounded by
\[
                      C_\epsilon (1+g)2^{-(c_2-2\eta-\kappa)g}.
\]
Summing over \(g\ge k/6\) and applying Markov proves (AC5) upon taking \(\eta,\kappa<c_2/10\) and then \(c_1\) small enough. The division by the local mass in this argument removes any dependence on the length of a competing list.

## 3. One good precursor always suffices

We explain why global separation (AC5) yields useful local spread. A direct partition at a single prescribed scale could discard the entire gain of (AC5).

For finitely many logarithmic distances \(k\) from the target, use the cuts at \(2^{-h+U_k}\), \(h=j-k\), with independent uniform \(U_k\in[0,1]\), independent of the input. At such a cut call the sampled word good when
\[
                       D_k(bk)\le 2^{-\alpha k} D_k(ak).         \tag{AC8}
\]
Each test is a function of the word at the cut. We will choose the absolute \(\alpha>0\) sufficiently small. All thresholds may use real exponents in powers of two.

### Propagating a small concentration scale backwards

Let \(k'=k+l\) and \(h'=j-k'=h-l\), with \(l\) growing and \(l\le\lambda k\) for a sufficiently small absolute \(\lambda>0\) depending on \(\delta\). We claim that except for probability \(O(2^{-k/3})\) over the phases, conditionally on any one input,
\[
                    D_k(bk)\le C 2^{4\eta l} D_{k'}(ak').       \tag{AC9}
\]
The ancestor at \(h'\) is obtained by stripping \(r\) terminal digits from the sampled \(w\) at \(h\), with
\[
           (l-C)/(1+\eta)\le r\le(l+C)/(1-\eta).
\]
For any \(w'\) in the ball defining \(D_k(bk)\), the last \(r+1\) digits agree with those of \(w\) by (F2), taking \(\lambda\) small. The lengths are at least \(k\) since \(j\ge3K+2,\ k\le K\).

Stripping \(i\le r+1\) of these digits changes the four-coordinate distance, expressed at scale \(h'\), to at most \(C_3^{i+1}2^{-bk}\), for an absolute \(C_3\). To see this, the angle pair has an inverse bound per digit by (F7). For each child sign its relative width and relative left endpoint are Lipschitz in the parent's angle pair by the same formula, and its relative width is bounded below. Recover the parent width by division, then the parent origin by subtracting its relative displacement times that width. Throughout \(i\) steps the rescaled widths are at most \(2\cdot 3^i\). More explicitly the coordinate errors in the origin and width therefore obey a recursion \(e_{i+1}\le C e_i+C(3C)^i 2^{-bk}\), which gives the asserted exponential bound. Passing from scale \(h\) to \(h'\) only reduces these two errors.

Choose \(\lambda\) so small that \(C_3^{r+2}2^{-bk}\le 2^{-ak'}\) and this bound is less than \(2^{-k/2}\). Apart from the stated phase exception, no true prefix width rescaled by \(2^{h'}\) lies within \(2^{-k/3}\) of the threshold \(2^{U_{k'}}\). Indeed only boundedly many true prefixes have rescaled width between \(1/2\) and 3, and the random threshold has bounded density. Thus the comparisons at the ancestor and its parent force \(w'\) to cross the \(h'\) threshold after stripping exactly \(r\) digits as well. Every such ancestor belongs to the coarse ball at \(h'\).

The stripping on this fine ball is injective since the removed suffix is fixed. Each probability at the finer cut is at most the corresponding ancestor probability times \(2^{-(1-\eta)r}\le C2^{-l+4\eta l}\). Accounting for \(2^h/2^{h'}=2^l\) proves (AC9). The phase device only avoids an artificial discontinuity of the stopping rule. No randomization of the observed grid has been used.

### The two ends of the comparison

At distance \(k=L\), uniformly in the phase,
\[
             D_L(aL)\ge 2^{-10L}2^j\mu(I)
                            \quad\text{except on probability }
                                                 O(2^{-5L}).   \tag{AC10}
\]
Indeed, for each fixed target cell \(I\), all words at this cut whose hulls meet \(I\) have parameters in a box of bounded side after translation. Cover by at most \(C2^{4aL}\) boxes of diameter \(2^{-aL}\). If one word violating (AC10) occurs in such a box, the sum of probabilities of all words in that box is at most \(2^{-10L}2^{j-h}\mu(I)=2^{-9L}\mu(I)\). Sum over boxes and then cells.

At distance \(k=K\), on \(E\) and the heavy-cell event \(2^j m(I)\ge B2^{40K}\), we have
\[
              D_K(aK)\le 2^{-c_1 K/2}2^j\mu(I)
                            \quad\text{except on probability }
                                        O_\epsilon(2^{-c_1K}). \tag{AC11}
\]
In fact (AC5) handles the other words. The sampled word \(w\) extends the retained \(u\) at \(h_*\), since its own stop threshold is at most \(2^{-h_*}/2\). Thus \(2^h\nu[w]\le 4B\), negligible compared with \(2^j\mu(I)\ge B2^{40K}\). We may take \(c_1<1\).

### Finding the cut

Choose \(A>80/c_1\), then a fixed integer \(r_*\) so large that \(A^{1/r_*}<1+\lambda/2\). Use
\[
            k_i=\lceil L A^{i/r_*}\rceil,\qquad 0\le i\le r_* .
\]
The successive increments grow with \(L\) and are at most \(\lambda k_i\) for large \(L\). There is a fixed \(C_4\) such that \(\sum_i k_i\le C_4 K\). Choose \(\alpha>0\) with \(C_4\alpha<c_1/16\), then \(\eta\) small enough for all previous estimates and \(4\eta<c_1/16\). This order is possible because \(c_1\) comes from (F1) and the long-suffix estimate for all sufficiently weak windows, while \(\delta,\lambda\) were fixed independently of \(\alpha\). All constants multiplying the small exponents can be absorbed by increasing the lower threshold of \(L\).

If all earlier tests fail (AC8), then at consecutive cuts (AC9) yields
\[
              D_{k_i}(a k_i)
                  \le C 2^{\alpha k_i+4\eta(k_{i+1}-k_i)}
                                              D_{k_{i+1}}(a k_{i+1}) .
\]
Iteration gives \(D_L(aL)\le 2^{c_1 K/4}D_K(aK)\) for large \(L\). This contradicts (AC10)–(AC11). Therefore
\[
     \Pr\{E,\ 2^j m(I)\ge B2^{40K},\
                         \text{no good cut}\}\le C_\epsilon 2^{-c_5L}
                                                               \tag{AC12}
\]
for some absolute \(c_5>0\), over input and phases. It suffices that all tests except possibly the one at \(K\) fail in this backward comparison. The good cut will be used in the opposite, chronological order.

## 4. Taking the first good cut proves the theorem

Choose phases for which (AC12) bounds the input probability, increasing the constant by a factor two. Starting at the largest \(k\), retain each input in \(E\) at its **first** good cut and remove it from subsequent tests. The successive cut levels are strictly nested because their gaps grow with \(L\). Membership in \(E\) is already decided at the earliest one. Thus the inputs retained at any given cut form a union of entire cylinders there. This point permits the exact use of the indicated conditional future laws in (AC2).

Fix such a cut \(h=j-k\), and partition its four-coordinate space into half-open cubes of side \(2^{-ak}\). For each cube \(Q\) use the benchmark
\[
                  M_Q=\sum_{w\in\mathcal W_h:\,P_h(w)\in3Q}\nu[w]
\]
with the concentric closed triple cube. The sum of the benchmarks is bounded by an absolute constant. Consider the mixture of just the retained words in \(Q\) with their original weights. Its mass is at most \(M_Q\). Any ball of radius \(2^{-bk}/4\) meeting these words contains only retained words within \(2^{-bk}\) of one such word, as far as this submixture is concerned. Its mass is at most \(2^{-\alpha k}M_Q\) by (AC8), since the coarse ball of that word lies in \(3Q\). This use of the benchmark avoids renormalizing a small selected class.

For each heavy \(I\), choose the sign of \(1_{I^+}-1_{I^-}\) giving a nonnegative integral against \(m\), and sum these functions, putting zero on all other cells. Call the resulting test \(f_j\). On the rescaled coordinate \(y\mapsto2^h y\) the test has mean zero on each parent of length \(2^{-k}\). The mixture maps are precisely \(2^h a_w+2^h W_w T_{\bar wq}\). Apply (AC2) with \(T=2^k\) and benchmark \(M_Q\), sum over \(Q\), then sum over the fixed number of cuts. This bounds the total absolute contribution of the assigned mixtures by \(C_\epsilon2^{-\sigma L}\). The unassigned contribution costs at most (AC12), since \(f_j\) vanishes off the heavy cells. Its integral against \(m\) is the left side of (AC1). This proves Theorem AC.

The mechanism in (AC9)–(AC12) uses a finite range of scales at fixed positive strength. If every precursor lacked the angular or translation spread required by the Fourier test, a packet of candidate mass in the first small ball would persist backwards with only a tiny exponential loss. The last ball would then contain too much mass in distinct words with long matching suffixes. The heavy-cell condition is used precisely to eliminate the contribution of the word itself in that comparison.

## 5. A weighted form for a rare retained event

For \(0\le t\le h_*\) let \(P_t(E)\) be the union of cylinders at the stop \(2^{-t}\) meeting \(E\). In particular \(P_0(E)\) is the full space for nonempty \(E\). There are absolute \(c>0\) and an absolute integer \(C_6\) such that the left side of (AC1) is at most
\[
 C_\epsilon\left[
       2^{-cL}\nu(E)+\sum_{g\ge K/6}2^{-cg}\nu(P_{t_g}(E))
                  \right],\qquad
                  t_g=\max(0,j-K-2g-C_6).                      \tag{AC13}
\]
The factor \(B\) in the hypotheses of (AC1) and (AC13) may in fact be any positive number. It was only used in comparing the diagonal term to \(2^j m(I)\).

To prove (AC13) use just the words in \(E\) throughout \(D_k\), (AC8), (AC9) and the cube benchmarks. All these cuts refine the defining cut of \(E\). Thus the stripping argument of (AC9) is unchanged, the benchmark sum is \(O(\nu(E))\), and the phase exceptions cost \(O(2^{-L/3}\nu(E))\). Use \(m(I)\) in place of \(\mu(I)\) at both ends of the comparison. The packing in (AC10) now costs \(O(2^{-5L}\nu(E))\).

For the long-suffix comparison at \(k=K\), fix \(g\ge K/6\) and put \(\widetilde\mu=(T_q)_*(\nu|_{P_{t_g}(E)})\). Each contributing \(u\rho,v\rho\) is in \(E\). The width upper bound on \(W_u\) and comparability with \(W_v\) show that both \(u,v\) have reached the \(2^{-t_g}\) stop, choosing \(C_6\) sufficiently large. The width distortion constants in this step are uniformly bounded throughout the weak window, by the geometric variation of the logarithmic child widths. Hence both cylinders \([u],[v]\) lie entirely in \(P_{t_g}(E)\). Retain only such \(u,v\) in the lists of §2, so \(M_u\le C\widetilde\mu(B(Y,C'W_u))\). In bounding a contribution we drop all subsequent restrictions \(E\) after these prefixes, as (AC6) requires the unconditioned future after \(u\).

Under the restricted input \(\nu|_E\), discard cells where \(m(I)<2^{-\kappa g}\widetilde\mu(I)\), at cost at most \(2^{-\kappa g}\nu(P_{t_g}(E))\). Apply (AC7) to \(\widetilde\mu\) at the relevant width bins, now paying \(O((1+g)2^{-\kappa g}\nu(P_{t_g}(E)))\). The same estimate for an unnormalized measure follows by scaling, and \(m\le\widetilde\mu\). For the remaining cells the normalized expectation at this \(g\), dividing by \(2^j m(I)\), is bounded by
\[
            C_\epsilon(1+g)2^{-(c_2-2\eta-2\kappa)g}
                                                  \nu(P_{t_g}(E)).
\]
Indeed the sum of the allowed \(\nu[u]\) is now at most \(C(1+g)\nu(P_{t_g}(E))\). Applying Markov at threshold \(2^{-c_1K}\) to the sum over \(g\) costs at most \(2^{6c_1 g}\) in each term. We take \(c_1\) sufficiently small in §2 for this additional factor. Thus (AC11) holds with total exceptional mass bounded by the sum in (AC13), reducing the absolute exponent \(c\) if necessary. This proves the weighted estimate.

If the defining event is decided much earlier than the last tested cut, the sum in (AC13) also carries \(\nu(E)\) up to an exponentially small remainder in that additional distance. More generally the ancestor probabilities retain the cost of reaching whatever constraints have already been enforced before a long common suffix begins.

## 6. A moving entropy threshold

There is a consequence for experiments varying with the requested block length. All alphabets and elementary sign spacings remain fixed. Take cosine parameters \((\epsilon_N,\rho_N)\) in the weak window tending to a **positive-strength** critical point \((\epsilon_*,\rho_*)\), with the actual input law \(\nu_N\), entropy \(h_N\) and width exponent \(\chi_N\). Assume
\[
                      \sqrt N\,(\chi_N-h_N)\longrightarrow d
                                  \quad\text{in }\mathbb R .     \tag{AC14}
\]
The sign of \(d\) matters. Positive \(d\) favors recovery. Let \(v^2>0\) be the variance rate of the mass-to-width sum at the limiting critical point. Write \(X(s)=vB(s)+ds\), \(M^a(t)=\max_{a\le s\le t}X(s)\), \(M=M^0\). Set \(H_d(u)=\max_{0\le s\le u}(vB(s)+ds)\).

**Theorem AD.** For \(0<a<t\) give the cell at mesh \(e^{-\chi_N Nt}\) in any deterministic translated grid and prescribe any sequence of initial charts \(q_N\). Write \(P_N\) for the posterior of the actual first \(\lfloor Na\rfloor\) signs. Then jointly with the rescaled input path,
\[
 \left(-N^{-1/2}\log P_N,\ P_N\right)
       \ \Longrightarrow\
   \left(M(t)-M^a(t),\,1_{\{\arg\max_{[0,t]} X>a\}}\right).       \tag{AC15}
\]
The first component also converges in first moment. The optimal success tends to
\[
         \Pr\{H_d(t-a)>\widetilde H_{-d}(a)\},                  \tag{AC16}
\]
where the two maxima are independent. One explicit evaluation uses
\[
  \Pr\{H_d(u)\le x\}=
       \Phi\!\left(\frac{x-du}{v\sqrt u}\right)
      -e^{2dx/v^2}\Phi\!\left(\frac{-x-du}{v\sqrt u}\right)
                                  \quad(x\ge0).
\]
At \(d=0\) this gives \(2\arccos\sqrt{a/t}/\pi\). At fixed \(a,t\) the curve increases strictly from zero to one as \(d\) ranges from \(-\infty\) to \(+\infty\). Indeed adding positive drift strictly increases the maximum on every positive interval almost surely since its maximizer is positive almost surely. The distributions have positive density at positive levels, and the limits follow from the positive-drift endpoint and the negative-drift hitting bound. Formula (AC16) follows by splitting the Brownian path at \(a\), reversing its left increments, and comparing the two maxima. The displayed distribution follows from reflection with the exponential drift weight.

### Uniformity of the estimates

Here are details of the uniformity needed to pass through the critical point. All constants in this section can be taken uniform for sufficiently large \(N\), allowed to depend on the limiting positive strength and a bound for \(\sqrt N|\chi_N-h_N|\). We use subscripts \(N\) only where needed.

1. The small per-step errors in the proofs of F and AC are fixed before the window is chosen. The remaining constants are uniform near any positive limiting strength. One can see the needed crude congestion bound directly. For any fixed large integer \(l\) choose the weak window so that a sibling overlap has relative size below \(3^{-2l-3}\) by [the transition estimates](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md). If a test interval of size \(r\) meets both children of a hull of width \(W>3^{2l+3}r\), the possible continuations on either side must remain within \(2\cdot3^{-2l-3}W\) of the inner endpoint of that child. For the next \(l\) choices they must follow the endpoint, since departing leaves distance at least \(3^{-l-2}W\) from it. Thus branching can occur only once per \(l\) digits up to a bounded number of last levels. The total depth is \(O(1+|\log r|)\) uniformly. This proves a uniform \(C_\eta r^{-\eta}\) bound with \(l\) large, with B2 following from the individual cylinder masses. This argument is sufficient in F, AC and [the stationary sibling bound B10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md), where all other estimates use uniform contractions, fixed positive powers and lower bounds depending on the strength away from zero.
2. The barrier [FB and (F17)](fourier.md) uses only AC, counting and bounded conditional likelihood ratios. Hence it applies uniformly under (AC14) with the actual \(R_i\) and widths in each experiment. The comparison uses the maximum of the actual log ratio, including its drift. In particular the normalized grid log density converges jointly with the input path to \(M(t)\) and the prefix-joint log density to \(M^a(t)\), for each \(a<t\). The same holds on compact intervals after the supplied prefix, using the simultaneous \(O(\log N)\) error for all dyadic indices.
3. For the input path use [the forward martingale decomposition C17–C18](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) on the centered observable. It gives
\[
             R_i=S_i^*+O(1),\qquad S_i^*=M_i^*+\Delta_N i,\qquad
                            \Delta_N=\chi_N-h_N ,
\]
where \(M^*\) is a martingale with uniformly bounded differences and a uniform positive lower bound on the conditional variance over a fixed block. The potentials, the two geometric cohomology sums in C17 and their normalized transfer operators vary continuously in a common Hölder norm, weakening that norm once if necessary. This follows from the uniform contracting chart recursions and the spectral gap at the limiting parameter. The block lower bound persists using the same finite positive-variance cylinder as in C18. For clarity, the conditional variance function of one difference is uniformly Hölder, so the variance of the sum of those functions over \(n\) consecutive indices is \(O(n)\) by uniform exponential mixing. Its mean per index tends to \(v^2\). Hence the rescaled predictable quadratic variation converges in probability to \(v^2s\) on compact time intervals by a finite grid and monotonicity. The bounded differences give the martingale functional central limit theorem, and adding the drift gives \(R_{\lfloor Ns\rfloor}/\sqrt N\Rightarrow X(s)\). The same centered maximal bound for the width sums gives uniform convergence of the normalized crossing depth to the grid time. These bounds also give the first moments in item 2, by the proof of (F18). They establish the first component of (AC15).

### Uniform excursions and marked records

We include the estimates needed to transfer actual posterior success, since a logarithmic error in the mass comparison does not control the unscaled posterior. For the drifted martingale \(S^*\) on every horizon \(n\le C N\), the upper survival estimate of C19 still holds:
\[
 \Pr\{\max_{1\le r\le n}(S^*_{i+r}-S^*_i)<H\mid\mathcal F_i\}
                             \le C'(1+H)n^{-1/2}\quad(H\ge0).   \tag{AC17}
\]
It holds at stopping times as well. To verify it, sample at the fixed block length \(b_0\) of C18. Write \(\delta_N=b_0\Delta_N\), so \(|\delta_N|\le D/\sqrt n\). Take \(b=\zeta\sqrt n\), with \(\zeta>0\) small depending on \(D\) and the conditional variance lower bound \(c\). By increasing a zero barrier to one if needed, assume \(0<H\le b\), since otherwise the assertion follows by increasing the constant. Stop the walk at exit from \((-b,H)\) or at \(\lfloor n/b_0\rfloor\) blocks. With a bounded overshoot constant \(C_*\), stop count \(J\) and stopped value \(Z\), all expectations below conditional on the starting information, we have
\[
 \mathbb E Z=\delta_N\mathbb E J,\qquad
 (c-2b|\delta_N|)\mathbb E J\le\mathbb E Z^2
       \le (b+C_*)(H+C_*)+b|\delta_N|\mathbb E J .
\]
The first inequality follows by conditional second-moment increments before exit. The second uses \((Z+b+C_*)(H+C_*-Z)\ge0\). Thus \(\mathbb E J\le C'(H+1)\sqrt n\), and both lower exit and survival without exit have probability \(O((H+1)/\sqrt n)\). Bounded small \(n\) are harmless. Apply the same argument to \(-S^*\). By reversibility and the reversal-invariant minor formula for widths up to bounded factors, the terminal drawdown over a block obeys the same upper bound with fixed added slack. These last estimates also hold conditionally on any preceding prefix by Gibbs domination.

For an observation interval strictly after a supplied prefix \(m=\lfloor bN\rfloor\) let \(G_i=\max_{m\le r\le i}R_r-R_i\). The expected number of visits \(G_i\le H\) through \(C N\) is at most \(C_H\sqrt N\), with \(C_H=O(1+H)\), by (AC17) for drawdowns. This expected count suffices below because all events used for a contradiction have positive limiting probability.

At such visits with \(i/N\) in a compact subinterval of \((b,1.1b)\), the two estimates of [Q54 and Q55](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md) hold with a total omitted expected count \(o_J(1)\sqrt N\) when the ancestor cutoff \(J\to\infty\). We give the uniformity argument. For \(0<\rho<1/6\) the bad backward test \(R_i-R_{i-l}\le l^\rho\) costs \(C_H(1+l^\rho)^3 l^{-3/2}\sqrt N\) at lag \(l\le i-m\). Indeed the earlier drawdown is at most \(H+l^\rho\), and the intervening block passes the three-block test Q53. The first and last block use (AC17) and its reverse. For the middle one the characteristic function of the centered Hölder sum on a small fixed interval of frequencies is bounded by \(C e^{-cn\xi^2}+C e^{-cn}\) by the same analytic transfer splitting as in Q53, uniformly by the positive limiting variance. Adding the drift merely rotates it. The unit-interval bound \(O(n^{-1/2})\) follows by the same squared-sinc majorant. The other bad test, the opposite-branch mass at an ancestor, costs \(C_{H,R}(1+l)^2e^{-l^\rho/2}\sqrt N\) for each fixed window factor \(R\). Use the \(\lceil1.5l\rceil\)-digit padding test (Q57) in both directions and B10 in item 1. If the preceding test starts after \(m\), an earlier visit at height \(H+O(1+l)\) is required, so the expectation follows by Gibbs domination and (AC17). If it reaches before \(m\), only \(O(1+l)\) terminal indices for that lag are possible and one may apply the padded test directly. There is always room for padding in the available history since \(i<1.1m+O(1)\). These bounds are summable in \(l\). They give the claimed tails, including the broad bound
\[
   (T_q)_*(\nu|_{[Z_m]})(B(Y,R W_{Z_{i-l}}))
                           \le C_{H,R,J} W_{Z_{i-l}}e^{R_i}
                                  \qquad(0\le l\le i-m).        \tag{AC18}
\]
Here \(Y=T_q(x)\); all inputs and maps use the current parameter. In a limiting scenery of a bounded-drawdown visit, the contribution on each compact window from ancestors beyond \(J\) is at most \(C_R\sum_{l\ge J}e^{-l^\rho/2}\), outside the stated exceptional visits. All estimates for the moving laws were made before any further event selection.

### Why vanishing normalized loss gives successful decoding here

Draw two inputs independently conditional on the measured cell at time \(t\). Each marginal is \(\nu_N\), and their outputs differ by at most \(e^{-\chi_N Nt}\). Include their input paths and the indicator of disagreement through \(\lfloor aN\rfloor\) in a subsequential limit. The two global running maxima agree on \([0,t]\). Indeed at any fixed time before \(t\) the two outputs occupy equal or adjacent cells at that coarser scale. The ratio of the sampled cell mass and its sum with its neighbors has a logarithmic tail \(O(e^{-u})\) for loss \(>u\), by summing neighbors. Item 2 and continuity of the limiting maxima give the assertion.

Suppose there is positive limiting probability of disagreement and of the first path having its global maximum strictly after \(a\). Its maximizer is almost surely unique, interior and atomless, by equivalence of Brownian motion with constant drift to Brownian motion on this finite interval. We can choose rational
\[
               a<b<s_0<s_1<s_2<\min(t,1.1b)
\]
and a fixed \(\zeta>0\) such that, on a set of positive probability with disagreement,
\[
             M(s_0)>M(b)+\zeta,\qquad
             M(s_2)>M(s_1)+\zeta .                              \tag{AC19}
\]
Take \(b\) just before the maximizer, \(s_0\) closer to it, and \(s_2\) just after it. These inequalities apply to both paths. At finite \(N\) select the two strict tests with slightly smaller margins on both paths, together with disagreement. Their joint probability is bounded below. We may cap both absolute input paths at \(C\sqrt N\) on the relevant symbolic horizon by increasing \(C\). Below, errors negligible on ordinary marginals remain negligible after this restriction.

Use independent uniform common grid translation and a second translation shifted by \(1/3\) as in [the saturation proof AS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/full-arcsine.md), keeping the original observed cell for the pair coupling. Up through the dyadic levels of \(s_2\), including each fixed number of additional levels, the two outputs share both grids with probability tending to one by the strict time margin. Denote the unconditional predictable fair-child entropy by \(b_j^0\) and that with \(Z_m\) supplied by \(b_j^m\), with \(m=\lfloor bN\rfloor\). This use of the letter \(b\) is local to §6. By (F17) and the first test, the supplied and unsupplied log densities differ by at most \(O(\log N)\) throughout \([s_0,s_2]\) outside vanishing probability on the selection. Indeed the two maxima over the actual width stopping interval coincide exactly there, by the strict gap and uniform width law. The same statement holds on both grids and for both paths.

The martingale and conditional entropy comparisons [CT2–CT7 and CT11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-tangents.md) apply without a parameter-uniformity issue. Their hypotheses on the deterministic window follow from (F17), the \(O(\sqrt N)\) expected absolute maxima, and the telescoping identities for conditional entropy. In particular on \([s_1,s_2]\), in units \(\sqrt N\), the observable and supplied entropy budgets are bounded from below by a positive constant and above by a fixed constant with selected probability tending to one. The sum of the conditional KL costs of supplying \(Z_m\), in the same units, tends to zero by the preceding log-density comparison. Thus
\[
             \sum_j |b_j^0-b_j^m|=o_{\Pr}(\sqrt N)              \tag{AC20}
\]
by CT14. The TV squares of the two supplied laws between any pair of fixed relative grid levels also sum to \(o_{\Pr}(\sqrt N)\) by CT6–CT7, on both grids. Enlarging a deterministic grid window by finitely many levels costs nothing at this normalization for the bounded TV tests.

For precision, the following details justify using the limiting sceneries of [CR §§3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-reading.md) here.

* On each side take successive first crossings of fixed-spaced levels of \(S^*-S_m^*\) starting at \(m\), with spacing larger than the bounded step size. Stop the construction at a deterministic symbolic horizon exceeding the grid window. The number landing in the grid interval \([s_1,s_2]\) is its actual symbolic running-maximum gain divided by the spacing, up to \(o_{\Pr}(\sqrt N)\), by uniform width convergence and path tightness. Map each crossing \(i\) to its grid level \(\lfloor-\log_2 W_{Z_i}\rfloor\). The supplied log density there equals the reached level plus \(S_m^*\) up to a fixed bounded error outside an arbitrarily small fraction in units \(\sqrt N\). For the upper error use (AC18) at \(l=0\). For the lower error, a uniform random grid translation puts the center away from the boundary by at least \(\xi W_{Z_i}\) except on an expected \(O(\xi\sqrt N)\) visits by (AC17). Then a whole descendant of bounded additional depth belongs to the cell. Take \(\xi\) small. All counts may first be capped at a large multiple of \(\sqrt N\).
* Choose a fixed large stride \(p\) after the error bounds are fixed. Among these crossings the expected number of waits of \(p\) levels longer than a fixed \(D\) is \(O((1+p)\sqrt N/\sqrt D)\) by (AC17) at reached levels. Allow the walk to continue for this fixed waiting test even if a terminal horizon was used to count the levels. Delete bad endpoints and long waits and take the best residue class modulo \(p\), as in CR. More explicitly, if \(q\) consecutive crossings are available and at most \(\alpha_1\sqrt N\) pairs fail, some residue has at least \((q-p-\alpha_1\sqrt N)/p\) good pairs. Their disjoint intervals have net supplied rises at least the stride height minus twice the endpoint error. CT11 bounds the total absolute martingale changes there by \(O(\sqrt N/\sqrt p)+o_{\Pr}(\sqrt N)\) on the capped budget. Thus all but arbitrarily little of the supplied budget, in these units, is on intervals of bounded waiting length. Throughout them the width crossing at \(2^{-j}e^{-u}\) has bounded drawdown \(H\), for every \(0\le u\le\log2\), since the symbolic increments are bounded. Applying (AC20) on both sides gives a common set of such grid levels with observable weight \(\sum b_j^0\ge c\sqrt N\) on positive selected probability.
* Keep also the broad bound (AC18) on the partner side at a fixed sufficiently large radius multiplier as required in (C12) of CR. This loses arbitrarily little weight by the summable tails, since a given symbolic terminal is used by only boundedly many grid levels and \(b_j^0\le\log2\). Weight the selected levels by \(b_j^0/\sqrt N\) on the capped event and average over the auxiliary \(u\) uniformly on \([0,\log2]\). At the width crossing \(i\) retain the actual reversed history, its future, and \(W_{Z_i}/(2^{-j}e^{-u})\), and likewise for the other input. These finite measures have positive mass in the limit. As in CR the uniform auxiliary phase makes the crossings strict almost surely for the limiting measure, by domination by Lebesgue measure in log scale.
* The limiting triples use exactly the fixed critical experiment at the limiting parameters. To justify the domination needed in CR, every eligible visit with a prescribed length-\(l\) past requires a visit with drawdown at most \(H+Cl\) just before that past. Apply (AC17) and Gibbs domination there to bound the expected count by \(C_H(1+l)\sqrt N\,\nu_N[\text{past word}]\), using reversal. For the law of the future, first dominate the selected counts by those of all eligible visits. This enlarged test is prefix measurable; conditional futures are bounded by \(C\nu_N\). Hence the limiting joint law is dominated by a constant times \(\Lambda(dp)\nu_*(dz)\), where \(\Lambda\) has the displayed polynomial past bound. One may attach a stationary past separately on each side, since the limiting finite windows are all internal. The backward growth and scenery-tail conditions follow from the lag estimates above, first testing fixed lengths and then summing their tails. The finite-ancestor approximants of [TS2 and TS10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-tangents.md) vary continuously with parameters, with uniform forgetting on each fixed window. The same tails show convergence of the full centered sceneries after normalizing by the terminal word masses.
* All fixed relative-level TV tests vanish on these measures by (AC20) and the CT6–CT7 comparison preceding it. The two-grid argument [CT §3.1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-tangents.md) therefore makes the two limiting sceneries proportional. The physical center displacement divided by either terminal width tends to zero by the strict margin to \(t\). Now [CR §§4–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-reading.md) applies literally at the fixed limiting critical point. In particular it uses the common uniqueness set under polynomial past domination in [Q §13.3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md). The two triples coincide, including the entire reversed histories.

It follows that for every fixed sufficiently large \(L'\), with probability bounded below uniformly in \(L'\) in the limit, there are at least \(c'\sqrt N\) **distinct first-side terminal indices** matched to partner terminals with at least \(L'\) identical final signs. Indeed finite-suffix equality is clopen in the limiting triples, the total selected measure per sample is bounded and a terminal index furnishes only bounded weight before division by \(\sqrt N\). The constants in the drawdown and broad mass tests are fixed before \(L'\). The words themselves are distinct by disagreement at depth \(\lfloor aN\rfloor\).

### Exclusion of the matches

Here the early list needed in [Q §11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md) has polynomial size, by the first test in (AC19). At the mesh corresponding to \(s_0\), retain all \(m\)-words of posterior at least \(N^{-C_0}\). For a large fixed \(C_0\) both actual words are retained outside vanishing selected probability by (F17). A first-side prefix through \(\lfloor s'N\rfloor\) for \(s_0<s'<s_1\) determines at most three possible cells there outside a vanishing width exception. The partner has the same cell. Thus a list of at most \(3N^{C_0}\) slots is available by this earlier index, and contains the partner's word.

First remove matches of length \(l\ge \xi_0 N\) for any small fixed \(\xi_0>0\). After removing the **longest** matching suffix from both terminals, their remaining prefixes have comparable widths by distortion. Their hulls meet within the scalar tolerance, which is smaller than either terminal width. With probability tending to one each partner prefix has mass at least \(e^{-\eta_1 N}\) times its width simultaneously, for any \(\eta_1>0\), by the maximal estimate. The first-side ambient mass of a fixed enlargement of each remaining prefix hull is at most \(e^{\eta_1 N}\) times its width with probability tending to one. This follows from (F17) on all coarser dyadic meshes and the neighboring-cell likelihood bound. Thus the number of possible earlier partners at a given start is at most \(C e^{2\eta_1 N}\), using bounded multiplicity of comparable-width words. The list filtered by the mass lower bound and by geometric comparability is a function of the first prefix only, so it may be capped at this size before the trial. For each pair the chance of a possible continuation of length \(l\) is \(O(2^{-c_2 l})\) by (AC6), which allows an extra scalar tolerance bounded by the terminal width. Indeed testing proximity for **some** completion of the common \(l\)-word gives the same required proximity up to a fixed width multiplier for every completion. The test is thus available by the end of the \(l\) digits. Union over \(O(N^2)\) starts and lengths and take \(2\eta_1<c_2\xi_0\log2\).

Take \(\xi_0\) so small that the remaining matched runs begin after the list cut \(s'N\) and after \(m\) on both sides. This follows from the width laws and the margin \(s'<s_1\). At a trial starting at a first-side prefix \(u\) of length \(i\), with proposed run length \(l\ge L'\), use only partner prefixes \(v\) extending one fixed list slot, with comparable widths, opposite last sign and hull within distance \(W_u\) of the first hull. Let \(D_i\) denote the scalar mass restricted to the slot of a larger fixed enlargement of the first hull containing every candidate hull. For an actual matched pair the broad mass bound (AC18) on the second side gives
\[
          D_i\le C W_u\frac{\nu_N[v\rho]}{W_{v\rho}}
                             \le C\, 2^{2\eta l}\nu_N[v],
\]
where \(\rho\) is the common suffix. The last inequality uses the weak per-step ratios and the comparable earlier widths. Increase the fixed multiplier in (AC18) once to cover the whole enlargement about the actual partner. The terminal discrepancy is harmless there. Discard candidates violating the displayed inequality, leaving at most \(C'2^{2\eta l}\) by bounded multiplicity. All tests so far use the prefix before the trial. Require also \(G_i\le H+C l\), necessary by bounded symbolic increments. Now (AC6) bounds the conditional chance of any successful trial by
\[
             C_7 e^{-2c_7l}\,1_{\{G_i\le H+Cl\}}
\]
with \(c_7>0\) by the earlier choice of \(\eta\). These are probabilities for the unselected first input, with the chosen slot determined before the trial.

For completeness let \(g_i=C_7\sum_{l\ge L'}e^{-c_7l}1_{\{G_i\le H+Cl\}}\), on the deterministic trial range. By (AC17),
\[
                     \mathbb E\sum_i g_i\le C_8\sqrt N\,e^{-c_7L'/2}.
\]
For each slot the sum of \(\exp(c_7\sum l)\) over disjoint collections of successful trials, including the empty one, multiplied by \(\exp(-\sum_i g_i)\), has expectation at most one. The backward induction in [Q §11.3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md) uses only the preceding trial estimate. At a start the skip and all trial choices have total conditional bound \(e^{-g_i}(1+g_i)\le1\), dropping intervening penalties and using the induction bound after the trial. Greedily take the latest matched terminal and its full longest matching run, remove all covered terminals and repeat. The resulting disjoint runs cover at least \(c'\sqrt N\) indices in total length for the event in question. With \(\sum_i g_i\le c_7c'\sqrt N/2\) this costs at most \(3N^{C_0}e^{-c_7c'\sqrt N/2}\) by the slot bound. The complementary cost tends to zero as \(L'\to\infty\) by Markov, with no slot factor. This contradicts the positive probability deduced from the limiting triples.

We have excluded disagreement when the first path maximizes after \(a\). When it maximizes before \(a\), the normalized log loss has a strictly positive limit, so agreement has zero limiting probability there. Indeed conditional on the first sample the probability of agreement is \(P_N\). Consequently the agreement indicator tends jointly to the indicated functional of the first path. Testing the same conditional identity against the first path and \(P_N\) shows that the posterior itself tends to that indicator in every joint limit. Optimal success is bounded below by the mean sampled posterior and above by \(\Pr\{P_N>\eta_2\}+\eta_2\) for every \(\eta_2>0\). This proves (AC15)–(AC16).

The moving-window conclusion uses the existence of a positive limiting strength. It does not assert uniformity as the critical variance degenerates at zero. The power-law information estimate (AC1), the barrier, and the older endpoint recognition play different roles. The first two control the logarithm on a growing scale. The last excludes finite posterior ambiguity when that logarithmic defect vanishes after normalization.

## 7. Both sides of the moving window and the entire decoded length

Under the same positive-strength critical convergence, extend the drift parameter in (AC14) to either infinity. The limits of the optimal success for every \(0<a<t\) are respectively one and zero for \(d=+\infty\) and \(d=-\infty\). Thus (AC16) extends continuously to the two ends. These assertions permit arbitrary divergence rates of \(\sqrt N|\chi_N-h_N|\).

For the proof set \(\Delta=\chi_N-h_N\) and \(Q=N|\Delta|\), so \(Q/\sqrt N\to\infty\) and \(\Delta\to0\). The martingale maximum bound gives \(R_{\lfloor Ns\rfloor}/Q\to\pm s\) in probability uniformly on compact intervals. By (F17) the normalized sampled log loss, now divided by \(Q\), converges to \(a\) on the negative side and zero on the positive side. The negative side follows immediately by the sampled posterior upper bound on success.

For the positive side we justify the modifications of §6, where actual recovery requires more than a small normalized loss. The rescaled limiting maximum is now \(M(s)=s\), so choose any \(a<b<s_0<s_1<s_2<\min(t,1.1b)\) in the disagreement test and a sufficiently small \(\zeta>0\). All the strict gaps in (AC19) hold with probability tending to one in units \(Q\). The capped total absolute maximum is \(O(Q)\) with high probability, and its expectation is \(O(Q)\). Use \(Q\) throughout in place of \(\sqrt N\) for budgets, rises and empirical weights.

The forward upper survival estimate (AC17) for \(S^*\) still holds since adding positive drift can only decrease the survival probability. For the opposite sign, use (AC17) up to \(\min(n,\lfloor\Delta^{-2}\rfloor)\) and ignore the rest. Thus the terminal drawdown estimate over \(n\) steps is
\[
             C(1+H)(n^{-1/2}+\Delta).
\]
The expected count through \(C N\) at height \(H\) is \(O((1+H)Q)\). All waiting tests use the forward bound. The opposite-branch estimates need only this new count and the same padded tests.

For the backward escape test in the three-block argument choose \(0<\rho<1/8\), \(A_l=1+l^\rho\). The first block survival cost is bounded by
\[
                   C_H A_l^{3/4}l^{-3/8} e^{-c\Delta^2 l}.
\]
Indeed it is bounded by \(C_H A_l/\sqrt l\) as before. If the drift over this block exceeds twice its allowed height, the terminal centered martingale has a downward deviation of order \(\Delta l\), costing \(C e^{-c'\Delta^2 l}\) by bounded increments. Otherwise \(\Delta^2 l=O_H(A_l^2/l)=O_H(1)\) so this latter bound still holds by enlarging the constant. Take the geometric mean with weights \(3/4,1/4\). The last block costs \(C_H(1+\Delta\sqrt l)/\sqrt l\), and the middle one \(C_H A_l/\sqrt l\) by the same uniform concentration. The product is at most \(C_H A_l^2 l^{-11/8}\). Multiplying by the earlier count \(C_H A_l Q\) gives a summable bound in \(l\) after division by \(Q\). Hence the full scenery-tail and broad estimates still apply. At every fixed lag the limiting law uses the same critical parameter and no drift.

For the entropy transfer the expected total costs on the deterministic window are \(O(Q)\) by the log-density bounds. The martingale variance in CT4 is \(O(Q\log N)=o(Q^2)\). The CT11 variation estimate on disjoint intervals also has the required scale. To see this directly for a martingale \(M\) with \(\mathbb E\sum(\Delta M)^2=O(Q)\), let \(Z_i\) start at \(M_0\) and at each step project \(Z_{i-1}\) onto \([M_i-L/2,M_i+L/2]\). Squaring the tracking error as in CT11 gives \(\mathbb E\sum|\Delta Z|\le C Q/L\). Hence the expected total absolute changes of \(M\) over any \(r\) disjoint intervals, including an anticipative selection, are at most \(L\mathbb E r+C Q/L\). Cap the number of ladder intervals at \(C Q/p\) and take \(L=\sqrt p\), which suffices by Markov. The fixed-scale TV and entropy comparisons therefore persist.

These are all the normalization changes in the marked-record argument. The earlier list is still polynomial by the strict gap and (F17). The exclusion of linear runs still uses the allowance \(e^{\eta_1 N}\), since \(Q=o(N)\). The disjoint-trial penalties now have expectation \(O(Q e^{-c_7L'/2})\) by the new visit count, while the required total matched length is at least \(c'Q\). Its exponential payout still beats the polynomial list. This proves the claimed positive-side success.

For all \(d\in[-\infty,+\infty]\), let \(J_N\) be the largest \(j\le\lfloor Nt\rfloor\) for which the sampled word of length \(j\) has posterior greater than \(1/2\) at the terminal mesh, including \(j=0\). The same assertions hold if \(J_N\) is instead the capped length of agreement of two independent posterior samples. Then
\[
 \frac{J_N}{N}\Longrightarrow
 \begin{cases}
    0,&d=-\infty,\\
    \displaystyle\arg\max_{0\le s\le t}\{vB(s)+ds\},&
                                             -\infty<d<+\infty,\\
    t,&d=+\infty.
 \end{cases}                                                      \tag{AC21}
\]
Indeed at each \(0<a<t\) the required tail probability is the strict-majority or agreement probability of that word, up to rounding. The posterior limit and its conditional-mean identity give those tails, which determine the distribution. For finite drift the convergence holds jointly with the rescaled input path by using a finite dense mesh of requested lengths, then refining.

Finally all finite values of \(d\) can be reached by varying the heat parameter alone at one fixed sufficiently weak positive strength. In the normalization \(r=1/2+\epsilon^2/2+\rho\epsilon^4\), the differentiable expansions in [the four-threshold calculation §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/overlap-law.md) give
\[
               \partial_\rho(\chi-h)|_{\rho_*}
                           =-2\epsilon^4+O(\epsilon^6)\ne0 .
\]
In fact \(h/\chi=1\) at the reference point and the derivative of \(h/\chi\) there is \(2\epsilon^4/\log2+O(\epsilon^6)\). Thus \(\rho_N=\rho_*+u/\sqrt N\) gives drift \(u\,\partial_\rho(\chi-h)|_{\rho_*}\). The crossover uses a fixed positive elementary scale and the actual stationary law of each experiment.

## 8. Simultaneous scalar losses with bounded absolute error

A refinement combines the drift estimates with [FC and the exit embedding, §§7–12](fourier.md). For this section assume \(\sqrt N|\Delta_N|\le D\), with the positive-strength critical convergence of §6. Let \(v_N^2\) be the asymptotic variance of the centered log-ratio sum for the current parameter. It tends to \(v^2>0\). The finite-\(N\) drift and variance are kept in the comparison.

For a prescribed finite family \(0\le a<t\) use \(k=\lfloor Na\rfloor\), \(n=Nt\), \(l=\chi_N n\), and write \(D_k(l)\) as in (F17) for the joint log density of the cell and the sampled prefix \(Z_k\), with the density factor \(e^l\). The grids need not be nested. There is a coupling with **one** standard Brownian motion \(B\) for the family such that
\[
 \mathbb E\left|D_k(l)
      -\max_{k\le s\le n}\{v_N B(s)+\Delta_N s\}
      +\tfrac12\log(1+\chi_N(n-k))\right|\le C .                \tag{AC22}
\]
The constant may depend on the finite family, \(D\) and the limiting positive strength, uniformly over charts and translations. The bound is in unscaled information units.

### The logarithmic correction under bounded drift

We spell out the use of [FC](fourier.md), which was stated there at exact criticality. At every width level \(J\le C N\), (F20) holds with uniform exponential tails for the current parameters. In §§7–11 of that proof, the uses of zero drift are the survival bounds (F23)–(F25) and the conditional rise bound for (F38). The two signs of (F23) hold through \(C'N\) by (AC17) and bounded distortion under restriction, for any fixed \(C'\). This gives (F24) by reversal at the stopping cut and (F25) by retaining the first fixed fraction of the remaining horizon. The maximal-weight Fourier argument (F27)–(F32) uses this survival estimate also after a fixed multiple of \(k\) additional digits, always through \(O(N)\) steps. Its other constants are uniform by §6. The conditional rise over \(C(1+l')\) steps in the proof of (F38), for \(l'\le J/2\), still has tail \(C e^{-c x^2/(1+l')}\) at height \(x\ge0\), since the added deterministic drift is \(O_D(\sqrt{1+l'})\). This proves the claimed uniform extension with unchanged penalty. The conditional form follows by the same bounded likelihood comparison as in FC.

Let \(\tau\) be the first depth with \(-\log W_{Z_\tau}\ge l\). If \(k<\tau\), the conditional FC estimate compares \(D_k(l)\) to \(\max_{k\le i\le\tau}R_i-\tfrac12\log(1+l+\log W_{Z_k})\) with bounded mean error. The logarithmic term differs from the deterministic one in (AC22) by bounded mean on this event. In fact \(n-k\) is a fixed positive fraction of \(N\) up to rounding, and the width deviation exceeding half the mean residual precision has probability \(O(e^{-cN})\). The event \(k\ge\tau\) itself costs \(O(e^{-cN})\), with bounded expected conditional cell information at the given word there since the hull meets at most two cells up to null endpoints. The remaining logs grow at most linearly on the relevant symbolic horizon. Thus (AC22) reduces to coupling the discrete maxima, taking the upper index to be at least \(k\) on the negligible exception.

### Two moving ends of a maximum

Use the Brownian exit construction of (F39)–(F42) for the centered martingale in §6. To distinguish it from a running maximum write
\[
         R_i=W(T_i)+\Delta_N i+O(1),\qquad
         \rho_x=\min\{i:T_i\ge v_N^2 x\}
\]
for a standard Brownian motion \(W\). Also write \(\ell_i=-\log W_{Z_i}\) here in **natural** units. The time increments have bounded uniform exponential moments conditionally on the signs, and their conditional means are the uniformly Hölder function in (F41), of stationary mean \(v_N^2\). Hence for every fixed large \(C_0\)
\[
            \mathbb E\max_{i\le C_0N}|T_i-v_N^2 i|\le C\sqrt N.  \tag{AC23}
\]
Indeed conditionally on the signs the centered elapsed times are independent, and the maximal \(L^2\) inequality gives this order. The same bound for the conditional mean sums is the uniform bounded martingale decomposition for centered Hölder sums. The unrestricted deviation probabilities for \(T_i-v_N^2 i\) and \(\ell_i-\chi_N i\) are at most \(C e^{-c\min(x^2/i,x)}\) at height \(x>0\) for \(i\ge1\), by the conditional exponential moments, the uniform pressure estimate and bounded distortion, exactly as around (F42).

First replace \(\tau\) by \(\rho_n\) in the maximum starting at \(k\). Put \(i_0=\lfloor(k+n)/2\rfloor\). Except with probability \(O(e^{-cN})\) the two terminal indices lie between \(i_0\) and \(C_0 N\), choosing \(C_0\) large. We may clamp them to this range at bounded mean cost by the stated exponential deviations and bounded symbolic increments, summing the tails beyond \(C_0N\). For \(i_0\le i\le C_0 N\), a rise on adjoining \(i+1\) requires
\[
                        R_i\ge\max_{k\le u\le i}R_u-C_1 ,
\]
where \(C_1\) bounds a single step. On this event either deviation just mentioned has joint tail
\[
                  \frac{C}{\sqrt N}\,e^{-c\min(x^2/i,x)}.        \tag{AC24}
\]
Here is the adaptation of (F40)–(F42) to the shifted start. By reversal the near-record condition forces survival above a fixed negative barrier through the first \(i-k\) reversed digits. Split the reversed \(i\)-word into the dyadic blocks of (F40). For a centered Hölder sum with absolute value exceeding \(x\ge\sqrt i\), one block with indices \((\lfloor i/2^{r+1}\rfloor,\lfloor i/2^r\rfloor]\) must exceed \(c x2^{-r/4}\) in absolute value. Conditional on its preceding reversed digits this costs \(C e^{-cx^2 2^{r/2}/i}\), by padding, Gibbs comparison and the uniform pressure bound. Only survival up to the smaller of the number of preceding digits and \(i-k\) is required in this estimate. Its probability is \(O(2^{r/2}/\sqrt N)\) by (AC17), since \(i-k\gtrsim N\). Sum the blocks. Below \(\sqrt i\) use the survival bound alone. This proves the estimate for the centered width and elapsed-time mean sums. Add the centered independent elapsed times as in (F42), conditioning on the signs, to get (AC24).

The tests for inclusion of the next step are \(\ell_i<l\) and \(T_i<v_N^2 n\). If they differ, one deviation exceeds \(c|i-n|\) up to a bounded slack. Thus the sum of expected absolute changes of the maximum in this replacement is bounded by
\[
                    C+C N^{-1/2}\sum_{i=i_0}^{\lfloor C_0N\rfloor}
                                   e^{-c(i-n)^2/N}\le C'.
\]

Now replace the lower endpoint \(k\) by \(\rho_k\). The case \(k=0\) is immediate. Otherwise let \(i_1=\lfloor(2k+n)/3\rfloor\). The event \(\rho_k>i_1\) costs exponentially little as above. Clamp the starting points to at most \(i_1\) and the upper point to at least \(i_0\). Deleting or adding an initial index \(i<i_1\) changes the maximum by at most a bounded step, and only when the remaining future through \(i_0\) never exceeds \(R_i\). This has conditional probability at most \(C/\sqrt N\) by (AC17) and the bounded martingale approximation. The conditioning here includes all past signs and the Brownian construction through \(T_i\). We index the martingale through the first \(i\) read signs as in CR. The next signs use fresh randomness with their ordinary conditional law, also at a zero elapsed time. In contrast, the mismatch of \(\{i<k\}\) and \(\{T_i<v_N^2 k\}\) is already known at this cut. Consequently the expected absolute changes total at most
\[
              C N^{-1/2}\mathbb E|\rho_k-k|
                      \le C' N^{-1/2}\sqrt{1+k}\le C'',
\]
by summing the unrestricted time deviations.

The resulting discrete maximum is taken from \(\rho_k\) to \(\rho_n\). On each Brownian exit interval the path stays within a bounded distance of both endpoint values. Every time in \([v_N^2 k,v_N^2 n]\) can thus be matched to a discrete index in that range of indices, and conversely, using the nearest interval endpoint in the allowed range. This includes the case of one interval spanning the whole window and uses the same value at consecutive zero-time exits. The drift discrepancy costs at most
\[
              C|\Delta_N|\left(1+\max_{i\le C_0N}|T_i-v_N^2 i|\right)
\]
when \(\rho_n\le C_0N\), with bounded expectation by (AC23). On the exceptional event use the exponential tail for \(\rho_n\), bounded discrete increments and the Brownian maximum second moment. The bounded error in the martingale representation of \(R_i\) adds only a constant. We have compared the maximum with that of \(W(s)+(\Delta_N/v_N^2)s\) over the deterministic Brownian time window. Taking \(B(s)=W(v_N^2s)/v_N\) proves (AC22) with the same Brownian motion for every indicated interval.

### Consequences for entropy and lists

For \(u\ge0\) define
\[
      F_N(u)=v_N\sqrt u\, G(\Delta_N\sqrt u/v_N),\qquad
      G(z)=\varphi(z)+z\Phi(z)+\frac{\Phi(z)-1/2}{z},
                 \quad G(0)=\sqrt{2/\pi},
\]
where \(\varphi\) is the standard normal density. Integrating the maximum law following (AC16) gives \(F_N(u)=\mathbb E\max_{s\le u}(v_NB(s)+\Delta_Ns)\). Thus, with \(I_l\) the sampled grid cell,
\[
 \begin{split}
     H(I_l)&=l-F_N(n)+\tfrac12\log(1+l)+O(1),\\
     H(Z_k\mid I_l)&=F_N(n)-F_N(n-k)-\Delta_N k\\
       &\qquad-\tfrac12\log\frac{1+\chi_N n}{1+\chi_N(n-k)}+O(1).
 \end{split}                                                    \tag{AC25}
\]
The second formula is for fixed interior fractions as above. Both follow by taking means in (AC22), using \(D_0(l)-D_k(l)=-\log P_N\). Keeping the current drift and variance matters at bounded absolute error.

Let \(S_N^{[r]}\) denote optimal success with a list of at most \(r\) candidate \(k\)-words per observed cell, \(r\ge1\) an integer. Use two independent Brownian motions for
\[
      Z_N=\left(
         \max_{s\le k/N}\{v_N B_1(s)-\sqrt N\Delta_N s\}
           -\max_{s\le (n-k)/N}\{v_N B_2(s)+\sqrt N\Delta_N s\}
                    \right)_+ .
\]
The joint coupling (AC22) gives the law of \(-\log P_N/\sqrt N\) within \(C/\sqrt N\) of this law in Wasserstein distance of order one. Indeed split the common Brownian motion at \(k\) and reverse the earlier increments. The difference of the logarithmic corrections is bounded. For \(0<a<t\) both lengths stay bounded below, so on the positive half-line \(Z_N\) has a density bounded uniformly by the reflection formula. Its atom at zero is precisely the Brownian success probability of (AC16) with the current parameters and rounded fraction.

Writing \(x=(\log r)/\sqrt N\) and \(p_N(x)=\Pr(Z_N\le x)\), we obtain
\[
 \begin{split}
      S_N^{[r]}&\le p_N(x)+C N^{-1/4}                    &&(r\ge1),\\
      S_N^{[r]}&\ge p_N(x)-C\big(N^{-1/4}+1/\log r\big)   &&(r\ge2).
 \end{split}                                                    \tag{AC26}
\]
For the upper bound, a list can succeed on entries below \(e^{-N^{1/4}}/r\) with probability at most \(e^{-N^{1/4}}\). Test the loss at \(x+N^{-1/4}\) and use Markov on the coupling error at distance \(N^{-1/4}\). The remaining interval of width \(2N^{-1/4}\) above \(x\) excludes the atom even for \(r=1\). For the lower bound all entries of probability at least \(1/r\) fit in a list of size \(r\). Test from the left at distance \(\min(x/2,N^{-1/4})\), keeping the atom. Markov and the bounded positive density give the second estimate. In particular the single-guess upper bound is quantitative throughout the bounded drift window, and for \(\log r\ge N^{1/4}\) the two-sided error is \(O(N^{-1/4})\). The matching single-guess limit uses §6; the coupling estimate alone would not exclude ambiguity at the atom.
