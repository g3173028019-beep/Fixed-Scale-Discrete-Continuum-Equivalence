# Exponential cuts for infinite-spectrum circle sensors

This note checks [RH](review-heat-infinite.md) and extends its ordinary-heat estimate beyond the single geometric Fourier sequence. The base step is \(K e_j=q^{j^2}e_j\), \(0<q<1\), on the circle with Haar probability, and \(e_j(\theta)=e^{ij\theta}\). A measured real alphabet includes the blank and is used through signed linear combinations. The symmetric transfers are \(K^{1/2}M_fK^{1/2}\). We count one **positive** time per transfer, with the same step throughout. \(V(N)\) denotes the measured model's maximum jump-ball size in the undirected support graph. The stationary concentration assumption is \(\log N_\pi(e^{-u})=o(u)\), with the notation of RH. The unrestricted model is treated separately. CE2–CE4 give exponential bounds for explicit sensors. CE5–CE6 give generic bounds for every prescribed subexponential envelope, including the single real binary sensor in CE6. CE7 treats rectangular tori.

## CE1. Audit of RH

I found no blocking issue with the ordinary heat result, including its positive-time implementation, linear independence, relative truncation and cyclic cut. I also checked the strict fractional range used in RH and the rate transfers in §7. The following are the substantive points.

**Cyclic estimate.** For fixed \(L\) and the real orthonormal word basis \(B_j\) the tensor \(T=\sum B_j\otimes B_j\) is compact and self-adjoint. Closure of the *span* under adjoints suffices since changing an orthonormal basis orthogonally does not change the sum. On the real Hilbert–Schmidt space this is the operator \(\Phi(H)=\sum B_j H B_j^*\). A projection \(Q\) onto finitely many prepared columns approximates a near-extremal unit vector by cyclicity, even when \(T\) has no finite spectral support. Squaring the real traces of alternating products gives \(\operatorname{tr}((Q\otimes Q)T^{2k})\). Its lower bound follows from positivity of the even power and scalar Jensen on that unit vector. The ordinary norm of the scalar matrix is at most one by the tensor-leg permutation, since the \(B_j\)'s are Hilbert–Schmidt orthonormal and \(Q\) is a contraction. One can first do the contraction in finite coordinates and pass to the limit for each fixed \(k\).

In hidden words put the seam immediately before each next block. In the stationary scalar pairing an \(X_i\) transfer can be counted as its letter and one adjacent whole tick. The common leading or trailing half powers disappear at the unit. One does not ask the hidden model for square roots. The first cut is kept in a stationary core. With the endpoint label of \(Q\) fixed, later seam sites have at most \(V(L)\) choices per internal block. On a fixed tuple of sites the row and column labels factor separately, including when summands have different elapsed lengths. The discarded Frobenius norm is exponentially small after fixing the basis lists, \(Q\) and then the core exponent. There are \(2k-2\) internal transitions, giving the norm bound \(V(L)\) after the \(2k\)-th root. Complexification and extension to a full orthonormal basis give (RH2) by summing nonnegative squared projections. The operator inequality itself only needs the norm bound before applying the hidden cut.

**Gaussian independence.** On the field \(\mathbb C(q^n,q^{n^2})\) the shift is an automorphism in the eventual sequence sense. Eventual nonvanishing of denominators follows from the lexicographically dominant monomial. The comparison of Laurent coefficients in \(y\) gives constant invariants, and the rational equation for the \(r\)-th coefficient of a putative telescoper has no poles off zero by finite-orbit exclusion under dilation. The highest and lowest powers then force the right side to vanish. In the minimal-relation argument the order is first by word length and then lexicographic. A shifted relation minus itself reduces the largest word even when other words have the same length. The maximal prefix relations therefore force every coefficient at maximal length to vanish. This proves **linear** independence over the field. No algebraic independence of products of sums is being used. At the column \(j=0\), strict assignments to \(0,\ldots,n-1\) contribute the ordered nested sum once. Ties lower the length, the correction for the initial index zero leaves a shorter sum and assignments at \(n\) only introduce scalar powers of \(D_n\). This justifies the triangular comparison in §6.2.

**Fractional check.** For \(1<\gamma<2\) a strict offset list different from its minimal one incurs at least \(c n^{\gamma-1}\) times total excess displacement by convexity. Summing a product geometric series gives the claimed relative error for each fixed list. The normalized analytic expansion has powers \(u+(2-\gamma)v\), locally finite even if two pairs give the same power. Group equal exponents before using the first nonzero one. Continuation around \(-j\) multiplies the common term of each fixed \(r_j\) by the corresponding exponential factor. The maximal \(r_j\) has strictly greater real exponential rate, and after division its normalized **original** subsum is exponentially small. The same locally convergent expansion forces that subsum to vanish, enabling induction on the group size. This applies to both initial offsets zero and one. It does not apply at \(\gamma=1\).

**Ordered paths and cut comparisons.** Equal-index blocks in (RH9) use the extra factor \(2^{-p}\) for endpoint blocks. A strict internal index with block weight \(v\) consumes \(v-1\) blanks in addition to its two adjacent half heats. Thus no negative waits occur, including at \(v=1\). For a word of weight \(m\), the full cost is \(1+b+m\). In (RH7) the unwanted upper entries use transpose and the omitted negative triangle uses reflection in the antidiagonal. Each map of index pairs is injective separately. Both ratios are at most \(1/4\), so even possible double charging costs at most \(2/16\) of the squared norm. The argument holds for every linear combination, which is needed after orthonormalization. The rectangles for the cut at weight \(p\) commute by nesting on each side. Their sum dominates projection onto their joint span. The counts \(2^p\) and \(2^{m-p}\) include the empty words. Even-length compositions and reversal leave at least \(2^{m-3}\) independent matrices. Hence the rate \(\frac12\log 2\) in (RH1) survives the \(m+1\) cuts without any condition-number assumption.

**Unconcentrated consequences.** In §7 take the word length \(L\) fixed first. The significant-singular-value count follows from the cyclic Frobenius lower bound and norm one after removing at most \(p^k e^{-2c_L k}\) in squared norm. The ensuing inverse singular normalization is exponential in \(k\) for those fixed lists. A prefixed polynomial of at most \(2q\) steps with \(q\asymp_L k^{1/(\gamma+1)}\) suffices for the centering because one actual exterior half-heat maps \(L^2\) to bounded functions, and stationarity preserves the unit pairing. The backward statistic uses the same prefix in the reversed time order. The hidden first-seam neighborhood costs a subexponential factor when \(V\) is polynomial, and the \(2k-2\) inner factors give precisely the rate subtraction \(\log V(L)/L\). The empirical cross substitution uses opposite filtrations for the two innovations as in [N](no-decay.md). At fixed \(L\) the spatial table window length is \(4AkL+O_Q(1)\). The monomial loss from truncating at degree \(\alpha k\) is \(O_{L,Q}(\alpha\log(1/\alpha))\) per repetition in the logarithm and the radius can then be reduced to beat the singular threshold. This gives the stated \(\log2/(4A)\) hull entropy. These are necessary conditions and do not supply an unconditional exclusion of all unconcentrated directed realizations.


## CE2. The same exponential rate for polynomial and exponential-polynomial tails

Use the complex span of the measured real alphabet. Suppose it contains the blank and
\[
          F(\theta)=\sum_{n\ge1} a^n P(n)e^{in\theta},
           \qquad 0<a<1,\qquad P(-n)=\epsilon P(n),
                    \quad \epsilon\in\{1,-1\}.
                                                        \tag{CE1}
\]
Allow any nonzero polynomial \(P\) of the indicated parity with complex coefficients. More generally let
\[
                 P(n)=\sum_{\rho\in R}\rho^n p_\rho(n)
\]
be a nonzero exponential polynomial of the same parity with a finite set of **positive real** bases \(\rho\) and nonzero complex polynomial coefficients. Assume \(a\max R<1\). Let \(\mathcal D=\{\rho/\rho':\rho,\rho'\in R\}\). Choose \(r_0\ge1\) so that whenever \(r\ge r_0\), distinct \(\beta,\beta'\in\mathcal D\) satisfy
\[
                          \beta/\beta'\notin q^{2r\mathbb Z}.
                                                        \tag{CE2}
\]
Such a threshold exists since the list is finite. For an ordinary polynomial \(r_0=1\) always. For each fixed collection of bases the same is true outside at most countably many heat times.

**Theorem CE.** Let \(\kappa>1\) be the unique solution of
\[
               \sum_{r\ge r_0}\kappa^{-r}=1,
              \qquad\text{or}\qquad \kappa^{r_0-1}(\kappa-1)=1.
\]
Under (AC2) every exact stationary directed realization has
\[
                       V(N)\ge c\,\kappa^{N/2}/(N+1)           \tag{CE3}
\]
for every large \(N\). Thus each of the sensors with \(P(n)=n^k\), any \(k\ge0\), has the **same** \(2^{N/2}/(N+1)\) lower rate as RH. This includes all positive-order angular derivatives of the analytic coordinate, up to scalar factors. Finite symmetric sums of reciprocal bases also give explicit examples, such as \(P(n)=\cosh(\tau n)\) or \(\sinh(\tau n)\) for \(a e^{|\tau|}<1\). The pure polynomial case needs no arithmetic condition on \(q\).

### Cyclicity without point separation

The closed cyclic span at the unit for the symmetric letters reduces \(K\) and the mark multiplications, by the argument of RH. Write \(c_n=a^nP(n)\). All sufficiently large \(c_n\) are nonzero by dominance of the largest positive base and the leading polynomial coefficient. Hence \(e_n\) and \(e_{-n}\) for all sufficiently large \(n\) belong to the cyclic span, by applying \(F,\bar F\) at the unit and projecting onto the frequency pairs. For \(k>0\) project \(\bar F e_N\) and \(F e_{-N}\) onto the pair \(\pm k\) for large \(N\). The two-by-two matrix has determinant up to sign \(|c_{N-k}|^2-|c_{N+k}|^2\), nonzero for some such \(N\) since equality for all large \(N\) would imply an eventually periodic nonzero absolute tail tending to zero. Thus the whole circle space is reached. This argument does not assume the mark map is injective.

### The Gaussian difference calculation with weights

Choose a multiplicatively independent basis \(b_1,\ldots,b_s>0\) of the multiplicative group generated by \(q\) and the bases \(R\). This finitely generated subgroup is free abelian since positive reals have no nontrivial finite-order elements. Write \(x_j=b_j^n,\ y=q^{n^2}\) and use the field
\[
               \mathcal F=\mathbb C(n,x_1,\ldots,x_s,y).
\]
Here \(n\) is itself a variable. The evaluation is faithful on eventual sequences. For any nonzero polynomial first select the least power of \(y\), then the largest real exponential base in the \(x\)'s and finally the top degree of its polynomial in \(n\). This gives an eventually dominant nonzero term. The shift \(\sigma\) maps \(n\) to \(n+1\), \(x_j\) to \(b_jx_j\) and \(y\) to \(q x^{2v}y\) where \(q=b^v\) for a nonzero integral vector \(v\). Its only invariant elements are constants, since a shift-invariant eventual sequence is constant.

For letters \((r,\beta,k)\) with \(r\ge r_0,\ \beta\in\mathcal D,\ k\ge0\) set
\[
           a_{r,\beta,k}(n)=y^r\beta^n n^k .
\]
There is no solution in \(\mathcal F\) to \(\sigma H-H=\sum c_{r,\beta,k}a_{r,\beta,k}\) for a nonzero finite complex linear combination. Indeed at any nonzero right-side coefficient in the Laurent expansion in \(y\), the rational function \(h(n,x)\) on the left must satisfy
\[
       q^r x^{2rv}h(n+1,bx)-h(n,x)
                        =\sum_{\beta} p_\beta(n)x^{w_\beta},
                 \qquad b^{w_\beta}=\beta .                    \tag{CE4}
\]
Any nonunit irreducible pole in the Laurent polynomial ring \(\mathbb C[n,x_1^{\pm1},\ldots,x_s^{\pm1}]\) would require an entire finite orbit of pole factors, by cancellation in (CE4) and invertibility of the shifted monomial coefficient. But a Laurent polynomial returning to an associate after a positive shift has finite exponent support unchanged under an integer translation, so the translating monomial must be trivial. Its polynomial coefficients then satisfy \(p_w(n+l)b^{lw}=c\,p_w(n)\) for fixed \(l>0,c\ne0\). Comparing leading terms forces one exponent \(w\) by multiplicative independence and its polynomial must be constant by periodicity. This is a unit. Thus \(h\) is a Laurent polynomial in \(x\) with polynomial coefficients in \(n\).

Along any coset of \(2rv\mathbb Z\) in its exponent support a nonzero finite list of coefficients contributes at least two distinct terms on the left, from its first coefficient and the shifted last one. By (CE2) there is at most one right-side exponent per coset. This proves the obstruction. The ordinary minimal-word proof now gives independence over \(\mathcal F\) of the strict nested sums
\[
           H_\varnothing(n)=1,\qquad
           H_{w l}(n)=\sum_{0\le j<n}a_l(j)H_w(j).
\]
Indeed normalize the leading word of a minimal relation, ordered by length then lexicographically in any well-order of the alphabet. Subtract it from its shifted relation. All coefficients at maximal length must be invariant. At each one-shorter prefix the telescoping equation for the extending letters forces those constants to vanish by (CE4).


## CE3. Finite matrix factors at every cut

Take row vectors \(r(i)\) and column vectors \(c(j)\) of a fixed size \(D\) such that
\[
                       P(i-j)=r(i)c(j)
                           \qquad(i,j\in\mathbb Z).
\]
These exist by expanding each polynomial in the difference and separating exponential factors. Their entries grow at most exponentially on the two-sided integer line. For fixed total weight cutoff \(m\) use the truncated noncommutative word algebra with letters \(e_s\) of weight \(s\), \(r_0\le s\le m\), now with \(D\)-by-\(D\) matrix coefficients. Put \(D_j=q^{j^2}\) and
\[
 B_j=\exp\left(c(j)r(j)\sum_{s=r_0}^m D_j^s e_s\right),\qquad
 S(i)=B_i^{1/2}\prod_{u<i}^{\leftarrow}B_u .
\]
The arrow means decreasing order, the largest index on the left. The matrix series \(S(i)\) and their inverses have bounded coefficients uniformly in \(i\) at fixed \(m\), by summability of the Gaussian times the exponential growth of the fixed factors. For a word \(w\) write \(\bar w\) for its reversal, \(\ell(w)\) for its letter count and \(|w|\) for its weight. Define
\[
           A_w(i,j)=r(i)\big([\bar w]S(i)S(j)^{-1}\big)c(j).
\]
For \(i>j\) the middle product is \(B_i^{1/2}B_{i-1}\cdots B_{j+1}B_j^{1/2}\). Thus with letters \(s_1,\ldots,s_l\) the coefficient is a sum over \(j\le u_1\le\cdots\le u_l\le i\) of
\[
             \prod_{v=1}^l D_{u_v}^{s_v}
                   \prod_{v=0}^{l} P(u_{v+1}-u_v),
               \qquad u_0=j,\quad u_{l+1}=i ,
\]
times the block factorials and half weights of RH9. In particular a repeated index contributes a factor \(P(0)\) for each resulting zero difference. This may vanish and causes no difficulty.

For any fixed right padding \(b\ge1\),
\[
            M_w(i,j)={\bf1}_{i>j}\,a^{i-j}
                    \sqrt{D_iD_j}\,D_j^b A_w(i,j)             \tag{CE5}
\]
is a word combination through length \(1+b+|w|\). On every strict increase use the symmetric transfer of \(F\). Each internal occupied index of total weight \(v\) uses \(v-1\) blanks in addition to its neighboring transfers. Use the full block weight in blanks at occupied endpoints, and retain all zero-difference factors \(P(0)\) as numerical coefficients, not as filters. This proves implementability with exactly the same time count as RH10. The proof does not divide by \(P(0)\) or use intermediate spectral projections.

For nonempty words the diagonal \(A_w(i,i)\) vanishes. Reversing the order of the positions or inverting the product gives
\[
 A_w(-j,-i)=A_{\bar w}(i,j),\qquad
 A_w(j,i)=(-1)^{\ell(w)}\epsilon^{\ell(w)+1}A_{\bar w}(i,j).
                                                               \tag{CE6}
\]
The first formula uses \(D_{-j}=D_j\) and leaves the signs of the differences unchanged. The second changes every letter sign and reverses all \(\ell(w)+1\) differences, including possible zeros. Keep even lengths and symmetrize each reversal pair as in RH. Reflection is then exact and transposition gives just the common sign \(\epsilon\), which is harmless for squared norms.

### No loss of independence from the matrix factors

In \(A_w(n,0)\) the assignments to strictly increasing indices \(0\le u_1<\cdots<u_l<n\), initially ignoring the half weight at zero, give strict nested sums of the new alphabet after expanding
\[
       P(u_1)P(u_2-u_1)\cdots P(n-u_l).
\]
Indeed every interior exponent is a ratio \(\rho/\rho'\) from neighboring differences, and polynomial expansion gives a nonnegative integral power of each index. The remaining factors at the outer endpoint lie in \(\mathcal F\). At least one coefficient of this maximal-length expansion is nonzero. Otherwise the displayed product would vanish for all sufficiently large integer choices, contradicted by taking every difference sufficiently large, where \(P\) has no zeros. Correcting the weight at index zero, using a final index \(n\), or merging any tie leaves strictly fewer nested letters. Forced endpoint indices supply elements of \(\mathcal F\), and at each merged index the two surviving neighboring exponential bases still give a ratio in \(\mathcal D\). Terms beginning at one instead of zero are reduced by subtracting assignments with first index zero and continuing inductively.

Distinct original words of the same maximal length have disjoint maximal-length expanded lists because the first coordinate \(s_i\) of every expanded letter remains unchanged. The field independence in CE2 proves that all the \(A_w(n,0)\) are linearly independent over \(\mathcal F\). Consequently the selected reversal sums of (CE5) are independent already in column zero, after removing the common nonzero scalar row factor there.

### Size of the two endpoint spaces

Let \(c_m\) count compositions of \(m\) with parts at least \(r_0\), including \(c_0=1\). Then \(c_m\asymp\kappa^m\) for all sufficiently large \(m\), by the recurrence \(c_m=c_{m-1}+c_{m-r_0}\) for \(m>r_0\), positivity for \(m\ge r_0\), and \(\kappa^m=\kappa^{m-1}+\kappa^{m-r_0}\). The number through weight \(p\) is \(O(\kappa^p)\). At least \(c_{m-2r_0}\) even-length words of weight \(m\) are obtained by prefixing a single letter \(2r_0\) to each odd-length word of weight \(m-2r_0\) and two letters \(r_0,r_0\) to each even-length one. The operation is injective by the first letter. Reversal costs at most a factor two.

Choose \(b\) with \(q^b/a^2\le1/4\). For a combination of the selected matrices replace the triangle cutoff in (CE5) by \({\bf1}_{i\ge0}\). Equation (CE6) gives exactly the two estimates of RH7, so the squared error is at most \(1/8\) of the squared norm on the whole selected span. This unmasked matrix is Hilbert–Schmidt by Gaussian decay. For every split \(\bar w=uv\) its endpoint factors are
\[
          {\bf1}_{i\ge0} a^i\sqrt{D_i}\ r(i)\, [u]S(i),
          \qquad
          a^{-j}D_j^{b+1/2}\ [v]S(j)^{-1}c(j).
\]
There are just \(D\) coordinates in each, **not** a factor growing with the number of letters. Taking the span of all first factors through weight \(p\), and the conjugates of the second factors through weight \(m-p\), gives the nested endpoint projections of ranks at most \(C D\kappa^p\) and \(C D\kappa^{m-p}\). The conjugation accounts for the complex Hilbert-space convention. The same commuting-rectangle argument as in RH12 gives
\[
             c_1\kappa^m \ \le\
                C D (m+1)\kappa^{m/2} V(1+b+m).
\]
This proves (CE3) for every sufficiently large length, including at resonant times where the finite \(r_0\) restriction was used. Before imposing the stationary-tail bound it gives the same lower estimate for \(\|\Phi_{\mathcal U_{1+b+m}}\|\). Thus for polynomial jump growth the conditional directional exponent of RH13 is at least \((\log\kappa)/2\), and on a line of bandwidth \(A\) the probability-table hull has entropy at least \((\log\kappa)/(4A)\), by the same fixed-length repetition, smoothing and conditional arguments. The half-step and likelihood hypotheses for the corresponding posterior variants remain as in RH §7.


## CE4. Any rational circle sensor with the first harmonic pair

Suppose the measured real span contains \(1,\cos\theta,\sin\theta\) and one additional real rational function \(p(z)\) of \(z=e^{i\theta}\) with no pole on the circle. If \(p\) is not a Laurent polynomial, the conclusion is again exponential growth at **every** fixed positive ordinary heat time. There is no parity, pole multiplicity or real-root restriction here. In particular, adjoining one nontrigonometric rational mark to the first harmonic pair rules out all finite-dimensional concentrated placements. The rate below depends on \(p\).

### Multiplication by finite Fourier masks at positive cost

For a Laurent polynomial \(C\) of degree at most \(D\) in absolute frequency, a measured scalar \(p\), and \(s=3D\), the operator
\[
                K^{s+1/2} M_{Cp} K^{s+1/2}
                  \quad\text{belongs to}\quad
                    \mathcal U_{2s+1}.                       \tag{CE7}
\]
The span uses the **original** one-step transfers. This is not an assumption that \(Cp\) is itself measured.

It suffices to take \(C=z^u\). Put \(s\) unit or signed first-harmonic shift transfers on the left of \(X_p=K^{1/2}M_pK^{1/2}\), and \(s\) blanks on its right. Read the left path backwards from an output frequency \(i\). Its displacements \(d_1,\ldots,d_s\) at the internal heat slots can be chosen to start from displacement zero, end at \(-u\), change by at most one per step and sum to zero. For \(u>0\) take the final \(u\) steps with displacements \(-1,\ldots,-u\). Precede them by a positive return excursion of \(2u\) steps of area \(u(u+1)/2\). The tent reaches area \(u^2\), and lowering one positive maximum at a time reaches every smaller nonnegative integer area. Pad at zero and reflect for negative \(u\). The \(p\)-entry at input \(j\) is then \(\widehat p(i-j-u)\). Its internal left heat factor is
\[
               q^{\sum_v(i+d_v)^2}=q^{s i^2}q^{\sum_v d_v^2}.
\]
The last nonzero constant is divided out. The exterior half steps and the right blanks give precisely (CE7). This uses the quadratic energy, and is not a claim for arbitrary fractional clocks.

### Isolating a single pole

A real non-Laurent rational function without poles on the circle has an outer finite pole \(\zeta\), \(|\zeta|>1\). Indeed reality on the circle gives the rational identity \(p(z)=\overline{p(1/\bar z)}\), so finite nonzero poles occur in reciprocal conjugate pairs. Multiply by a polynomial canceling every finite nonzero pole except for **one order** at \(\zeta\). Subtract a Laurent polynomial and rescale the nonzero residue. Thus for Laurent polynomials \(C,R\) one has
\[
               Cp+R=\frac{z/\zeta}{1-z/\zeta}.
\]
Take \(D\) bounding both degrees and use (CE7) also for \(R\) by taking the blank as the scalar. At the coarse step \(\widetilde K=K^c\), \(c=6D+1\), the transfer of the geometric mark on the right, and its conjugate, are exact lists of at most \(c\) original transfers. A rotation of the Fourier coordinate makes the geometric ratio real positive. RH therefore applies at \(\widetilde K\) on the continuum.

No inference that the hidden model emits a new pole mark at a coarser step is needed. Every product of at most \(m\) of these synthesized transfers belongs to \(\mathcal U_{cm}\). For nested word spans the Hilbert–Schmidt rectangle sums only increase upon extending an orthonormal basis. Thus the RH rectangle proof at the coarse step and the actual fine-step cut give
\[
     V(N)\ \ge\ c_p\, 2^{\,N/(2c)}/(N+1)
                     \qquad\text{for every sufficiently large }N ,
                                                        \tag{CE8}
\]
with the positive constant also depending on the fixed heat time. In fact the same lower estimate holds for the fine-step cyclic norm \(\lambda_N=\|\Phi_{\mathcal U_N}\|_{\rm HS\to HS}\) before the cut. This follows either by applying the rectangle bound with \(\lambda_N\) to the coarse family or by taking the cyclic norm on the entire fine-step space. The argument also works when the source span already contains a complex rational function with a single available outer pole after applying the masks, without the reality assumption used to guarantee that pole.

In the absence of concentration, for any polynomial jump bound and the same readout conventions as RH §7, the resulting lower rates are \((\log 2)/(2c)\) in (RH13) and \((\log 2)/(4Ac)\) in (RH14). These follow by using the fine-step cyclic norm for the repetition argument. The coefficient costs of (CE7) are finite at the chosen positive time before those repetitions begin.

## CE5. Generic smooth additional marks, simultaneously in the positive time

Keep the first harmonic pair and let \(p\) vary in the smooth real functions on the circle, or in the open probability range in that space. Let \(g:\mathbb N\to[1,\infty)\) be any **specified** subexponential envelope, \(\log g(N)=o(N)\). There is a residual set of additional marks for which
\[
       \limsup_{N\to\infty}
             \inf_{1/j\le t\le j}\frac{\lambda_N(t,p)}{g(N)}
                            =\infty\qquad(j=1,2,\ldots).      \tag{CE9}
\]
The same holds in each \(C^r\) space for \(r\ge0\), with its own residual set. Consequently for every positive sampling time, every stationary concentrated realization of these marked laws satisfies \(\limsup V(N)/g(N)=\infty\). In particular taking \(g(N)=\exp(N/\log(N+2))\) excludes every finite placement dimension. The quantifier on \(g\) also allows countably many such envelopes at once, not every subexponential envelope on the same residual set by this argument.

For proof, \((t,p)\mapsto\lambda_N(t,p)\) is lower semicontinuous. At a given pair choose word combinations forming a Hilbert–Schmidt basis for the actual span there. The finitely many operators vary continuously in Hilbert–Schmidt norm for \(t>0\) and uniform changes of \(p\). Their independence persists, so their smaller varying span admits a continuous orthonormal basis locally. Its rectangle estimates do not by themselves prove cyclic norm monotonicity for abstract tensors, so here is the needed order argument. If \(\Phi_1\) is the sum over a subfamily and \(\Phi_2\) the sum over the extended family, then for positive \(Z\in{\rm HS}\)
\[
              0\le\Phi_1(Z)\le\Phi_2(Z)
              \quad\Longrightarrow\quad
              \|\Phi_1(Z)\|_{\rm HS}\le\|\Phi_2(Z)\|_{\rm HS}.
\]
The full norm of each completely positive sum is its supremum on positive Hilbert–Schmidt inputs of unit norm. To see this, use the singular expansion \(Z=\sum_i s_i u_i v_i^*\) and expand the squared Hilbert–Schmidt norm of \(\Phi(Z)\). Cauchy–Schwarz over the two basis indices and the two singular indices gives
\[
         \|\Phi(Z)\|_{\rm HS}^2
           \le\|\Phi(|Z^*|)\|_{\rm HS}\ \|\Phi(|Z|)\|_{\rm HS}.
\]
Finite-rank approximation justifies the expansion. Norm monotonicity and lower semicontinuity follow. Equivalently one can use the cyclic tensor on real Hilbert–Schmidt space and the same positivity proof.

Non-Laurent rational marks without circle poles are dense in each indicated sensor space. Approximate by a real trigonometric polynomial and add an arbitrarily small real Poisson mark. For every one of these rational marks (CE8) holds for the cyclic norm uniformly on a compact positive-time interval. Indeed the cost \(c\) depends only on the pole isolation, and the padding integer in RH7 is chosen uniformly using the smallest time there. Every other counting constant in RH12 is numerical, independent of the coefficients and their conditioning. Thus for fixed positive integers \(j,B,N_0\) the set
\[
        \bigcup_{N\ge N_0}
        \{p:\inf_{1/j\le t\le j}\lambda_N(t,p)>B g(N)\}
\]
is dense. It is open by lower semicontinuity and compactness of the time interval. Intersect these sets to obtain (CE9).

There is also a concentration-free consequence. For any given polynomially bounded realization and any given positive time choose **one finite** \(N\) with \(\lambda_N>2V(N)\), possible by (CE9) for the displayed superpolynomial choice of \(g\). The proof of RH §7 with this \(N\) fixed then gives a strictly positive directional dimension rate, at least
\[
                    \frac{\log(\lambda_N/2)-\log V(N)}{N}>0 .
\]
On the line it also gives a strictly positive table-hull entropy bound, the displayed rate divided by \(2A\). These positive lower bounds may depend on the realization. The Baire argument does not give a uniform positive exponent for every such smooth mark.


## CE6. A residual result for one real mark alone

The extra first harmonics in CE5 can be removed for the generic placement obstruction. Fix a subexponential envelope \(g\) as in CE5. In \(C^\infty(S^1,\mathbb R)\), and separately in every \(C^r\) for \(r\ge0\), a residual set of **single real sensors** \(p\) satisfies
\[
       \forall t>0,\qquad
               \limsup_{N\to\infty}\lambda_N(t,p)/g(N)=\infty .
                                                               \tag{CE10}
\]
The blank remains available. The order of the quantifiers here permits different successful lengths for different positive times. One may restrict to the open probability range. In particular a single generic smooth binary sensor with ordinary circle heat rules out every finite-dimensional concentrated directed placement. For polynomial jump growth without concentration it gives the strictly positive realization-dependent directional rate of CE5 and the stated positive line-hull entropy consequence. We prove (CE10) by an operator limit near trigonometric sensors. No closure of the class of hidden realizations is assumed.

### Step 1. The positive-time operator algebra at a finite background

Fix a centered real trigonometric polynomial \(p_0\) of degree \(D\ge2\) with every coefficient \(c_s\ne0\) for \(1\le|s|\le D\), \(c_{-s}=\bar c_s\), and
\[
                          c_1^2\bar c_2\notin\mathbb R .
\]
These conditions are dense after subtracting the mean, which is always available by the blank. In this step use only \(X_0=K^{1/2}M_{p_0}K^{1/2}\) and \(K\). Write \(\mathcal A_0\) for their complex nonunital polynomial algebra. With \(Z_{nn}=q^{2n}\), the following operators belong to \(\mathcal A_0\) for each integer \(a\), and all sufficiently large integers \(H\) depending on the desired operators:
\[
                     K^H Z^a,\qquad
                     K^{H+1/2}M_{e_a}K^{H+1/2}.                \tag{CE11}
\]
All statements with unbounded diagonal symbols refer to the damped operators, not to using undamped inverses.

Here is the proof. In a path of \(L\) sensor occurrences let \(d_i\) be an intended increment in the frequency index, \(s_i\) the successive displacements with \(s_0=0\), and \(x\) the initial frequency. At each slot write \(H_i=q^{(x+s_i)^2}\), \(R_i=H_i/H_{i-1}\). Laurent polynomials in these ratios can be used as path filters after multiplying by a common monomial with high enough heat powers in all the slots. The unmodified product has one heat power at internal slots and a half power at each endpoint. Choose the added powers so every resulting monomial has at least these amounts. The ratios have total degree zero, so every term then has the same elapsed length. This is a finite signed word expansion with positive times throughout.

Choose a target loop starting with \(R>2D\) successive increments \(+D\), staying strictly positive until the last return, with
\[
                    s_{j-1}+s_j>D
                      \quad\text{on every interior edge}.
\]
The first and last edges step between zero and \(D\). Use two such loops. At the high top insert \(+1,-1\) in the first and \(+1,+1,-2\) in the second. Descend by \(-D\)'s to height \(D\), then visit \(D+1,1,D+1,D,0\) in that order. Their coefficient products \(c^{(1)},c^{(2)}\) are respectively positive real and a positive real multiple of \(c_1^2\bar c_2\). Each includes a slot at height one.

A competing path with prescribed nonzero increments \(u_i\), \(|u_i|\le D\), has log-ratio vector in base \(q\) lying on a real affine line with integer direction, by allowing a real initial input. That line cannot meet the target line at target input \(x\ge0\) unless the competing path is the entire target or its negative. Indeed among the first \(R\) competing increments two at positions \(i<j\) must be the same \(u\). Subtract their log ratios. Equality requires
\[
                    (j-i)D^2=u\sum_{l=i}^{j-1}u_l .
\]
Equality of the upper bounds forces \(|u|=D\) with all intervening signs the same. Comparing the log ratio at \(i\) gives actual frequency at that slot's input equal up to sign to \(x+(i-1)D\). Equal squared differences then give equality of absolute frequencies at **every** slot. A change of sign between consecutive positive absolute values would require a jump exceeding \(D\) by the chosen height sums. At a zero endpoint the sign does not change the label. This proves the claim.

Use an integer normal of the competing line to make a Laurent binomial in the ratios which vanishes there. If the two lines are disjoint take the normal perpendicular to both direction vectors but not to the difference of their constant offsets, possible by rational linear algebra. If they meet only at a negative target input take a normal not perpendicular to the target direction. On the target the binomial is then a nonzero constant or a Laurent monomial in \(z=q^{2x}\) minus a constant, with all its nonzero complex roots of modulus **greater than one**. This follows by taking absolute values, since the intersection occurs at \(x<0\). Multiply over all undesired paths and clear with the heat slot powers. On the target loop the resulting multiplier, apart from the mark coefficient, is \(K^h P(z)\) for a nonzero ordinary polynomial \(P\) with the same nonzero-root property. Indeed each cleared monomial has nonnegative exponents on the nonnegative heights and the endpoints have height zero. On its negative it is \(K^h P(z^{-1})\). Extra waits at height one and zero give, after scalar normalization and padding, every
\[
      K^H\big(c^{(i)}P_i(z)F(z)
                   +\bar c^{(i)}P_i(z^{-1})F(z^{-1})\big)
\]
for an arbitrary complex polynomial \(F\), using the \(i\)-th loop, \(i=1,2\). Here and below \(z\) denotes the diagonal variable \(q^{2x}\).

Take the common polynomial \(P=P_1P_2\) by supplying the other factor in \(F\). The two coefficient vectors are independent by the phase assumption. Thus separately \(P(z)\mathbb C[z]\) and \(P(z^{-1})\mathbb C[z^{-1}]\) are available up to a sufficiently large heat power. Their products give the full ideal \(P(z)P(z^{-1})\mathbb C[z,z^{-1}]\). In the Laurent ring the two factors are coprime, by their disjoint root moduli. Modulo \(P(z)\) every residue has a representative \(P(z^{-1})F(z^{-1})\), since the reciprocal factor is invertible there and every residue is polynomial in \(z^{-1}\). Likewise modulo \(P(z^{-1})\) use the positive powers times \(P(z)\). Subtract these representatives to leave a multiple of the product. This proves the diagonal assertion of (CE11).

Left and right diagonal factors of matched heat degree can now weight an entry of \(X_0\) by any Laurent polynomial in \(q^{2(i-j)}\). Interpolate on its finitely many diagonals to select just one shift, including either first harmonic, and divide by its nonzero coefficient. Products give any other integer shift with extra interior heat factors, which are monomials in the endpoint variables since the shift is fixed. Equivalently, along a path of first shifts insert enough waits on a return excursion to balance the total area as in CE7, now on the coarser clock. This proves the second assertion of (CE11). Each instance costs a finite number of original letters. It also proves that \(1\) is cyclic at \(p_0\), since the selected first shifts have no zero entries along their respective diagonals.


### Step 2. An identity whose first variation exposes an infinite tail

Fix a compact heat-time interval in \((0,\infty)\) and choose \(a\) with \(\max q<a<1\) there. Perturb the background by a real Poisson tail,
\[
               p_\delta=p_0+\delta p_1,\qquad
               \widehat p_1(k)=a^{|k|}\quad(k\ne0),\qquad
               \widehat p_1(0)=0 .
\]
The original constant baseline may be kept fixed. At a given heat time, call an operator available in the limit if it is a Hilbert–Schmidt limit as \(\delta\to0\) of word combinations for \(p_\delta\) of uniformly bounded length. The coefficients may depend on \(\delta\). These operators form an algebra by continuity of multiplication in Hilbert–Schmidt norm and include \(\mathcal A_0\). We will use only explicit limits also continuous jointly at the chosen heat time, as explained in Step 4.

For a product with two sensor occurrences use the three heat slots \(H_0,H_1,H_2\) and ratios as in Step 1. Put \(S=\{-D,\ldots,-1,1,\ldots,D\}\) and
\[
           \Psi(R_1,R_2)=
            \prod_{s,t\in S}
                      (R_1^t R_2^{-s}-q^{-st(s+t)}).
\]
This vanishes identically on two background shifts since the difference \(t\log_q R_1-s\log_q R_2\) is \(-st(s+t)\) when those are the shifts in chronological order. Clear by the monomial \((H_0 H_2)^{A+1/2}H_1^B\), taking \(A\) sufficiently large and then \(B\) arbitrarily large so that every exponent is allowed. The resulting list vanishes at \(p_0\) for all heat times. Divide its evaluation at \(p_\delta\) by \(\delta\) and take the limit. The resulting operator \(Y_0\) has one background shift and one infinite-tail shift, in either position.

At output \(i\), input \(j\), use the Laurent variables
\[
                U=q^{2i},\quad V=q^{2j},\quad X=q^{i^2},\quad Y=q^{j^2},
          \qquad \mathcal R=\mathbb C[U^{\pm1},V^{\pm1},X^{\pm1},Y^{\pm1}].
\]
After removing the exterior factor \(\sqrt{XY}\), the entries of \(Y_0\) have the form
\[
       \begin{cases}
                 a^{i-j} P_+(U,V,X,Y),&i-j>D,\\
                 a^{j-i} P_-(U,V,X,Y),&j-i>D ,
       \end{cases}                                            \tag{CE12}
\]
for Laurent polynomials \(P_+,P_-\). On each remaining diagonal they are also Laurent polynomials. In fact a first background shift \(s\) gives \(H_1=Y V^s q^{s^2}\) and a last background shift \(t\) gives \(H_1=X U^{-t}q^{t^2}\). In either case the other Fourier coefficient is \(a^{|i-j-s|}\) or \(a^{|i-j-t|}\), except for its zero-frequency omission.

For sufficiently large \(B\), \(P_+\ne0\) as a polynomial. The contributions with first background shift \(s\) have the factors \(Y^B V^{sB}\) up to a nonzero constant and the common exterior factors, and those with last background shift \(t\) have \(X^B U^{-tB}\). Their remaining Laurent supports are fixed independently of \(B\), so the contributions separate for large \(B\). Each first-shift contribution is nonzero because substituting \(R_1=V^s q^{s^2}\), \(R_2=X/(Y V^s q^{s^2})\) gives a nonzero Laurent polynomial from every factor of \(\Psi\), using \(s\ne0\). This proves the claim. In particular the first-order signal has not vanished with the background.

### Step 3. Exact tail extraction in the limit algebra

We give details of the heat bookkeeping. Say a pair of Laurent polynomials is attainable if the corresponding two tails (CE12), outside some finite diagonal strip, represent the entries of an available operator after removing \((XY)^{H+1/2}\) for some integer \(H\ge0\), and entries on every remaining diagonal after that removal are Laurent polynomials. The attainable pairs form an \(\mathcal R\)-module. Indeed different paddings are matched by multiplying by heat on each side, and every Laurent monomial is implemented by the left and right diagonal operators of (CE11), increasing the common padding as necessary to absorb even negative formal exponents. These products are genuine bounded operators. Finite sums give the assertion.

Let \(\sigma_i\) act by \(U\mapsto q^2 U,\ X\mapsto q U X\) and fix \(V,Y\), and use \(\sigma_j\) analogously on \(V,Y\). Attainability is preserved under the two operations
\[
 (P_+,P_-)\longmapsto(a\,\sigma_i P_+,a^{-1}\sigma_i P_-),
 \qquad
 (P_+,P_-)\longmapsto(a^{-1}\sigma_j P_+,a\,\sigma_j P_-).
                                                        \tag{CE13}
\]
These are translations by one of the row or column index. For example left multiplication by \(K^{l+1/2}M_{e_{-1}}K^{l+1/2}\) gives exterior row factors \(X^{l+1/2}(qUX)^{l+H+1}\) on the translated entries. The remaining column factor is \(Y^{H+1/2}\). Thus all excess powers relative to the old half shells are integral Laurent monomials, removable under the module rule. The right translation works identically. Translations also preserve the asserted finite-strip condition.

The module contains a nonzero pair \((P,0)\). If \(P_-=0\) in Step 2 this is immediate. Otherwise eliminate the second component between that pair and its first translate in (CE13). The first component cannot vanish too, since the ratio \(h=P_+/P_-\) would satisfy \(\sigma_i h=a^{-2}h\). In its Laurent expansion at \(X=0\) the first nonzero power \(X^k\) has rational coefficient \(c(U,V,Y)\) with
\[
                 q^k U^k c(q^2 U,V,Y)=a^{-2}c(U,V,Y).
\]
Comparing orders at \(U=0\) first forces \(k=0\), then \(a^{-2}=q^{2r}\) for an integer \(r\). This is excluded by \(q<a<1\).

The ideal of polynomials \(P\) attainable as \((P,0)\) now contains 1. Here is an elementary argument avoiding any quantitative algebraic inversion. It is invariant under the two forward shifts. Pick an element with the fewest distinct \(X\)-exponents. For an exponent \(k\) with coefficient \(P_k(U,V,Y)\), the element
\[
           P_k\,\sigma_i P - q^k U^k(\sigma_i P_k) P
\]
has fewer such exponents and so is zero. A second exponent \(l\ne k\) would force \(q^{l-k}U^{l-k}\sigma_i(P_l/P_k)=P_l/P_k\), impossible by the order at \(U=0\). Multiply by a Laurent unit to obtain an element independent of \(X\). Among those choose one with the fewest \(U\)-exponents. Subtract a suitable scalar multiple from its shift to eliminate any one chosen exponent. The other exponent multipliers \(q^{2r}\) are distinct, so by minimality only one was present. Remove that unit too. The identical two operations on \(Y,V\) leave a nonzero constant. The argument uses only finite operations.

The resulting available operator has, after removing the exterior padding, exactly \(a^{i-j}\) on the far positive diagonals and zero on the far negative ones. On the finitely many remaining diagonals the discrepancy from \(a^{i-j}{\bf1}_{i>j}\) is Laurent polynomial. Correct it exactly using the fixed shifts and diagonal factors of (CE11), allowing extra common heat padding. Thus for some **finite** \(H\) we have in the limit algebra
\[
              K^{H+1/2} M_{\sum_{k\ge1}a^k e_k} K^{H+1/2}.
                                                        \tag{CE14}
\]
Its adjoint and \(K^{2H+1}\) are also available. In contrast to an inverse-heat construction, no negative powers remain in any actual word and the common length bound is independent of the number of later repetitions.


### Step 4. Returning from the operator limit to exact sensors at every positive time

Fix \(t_0\) in the compact interval. Let \(C\) be a common finite word length for synthesizing the three limiting letters at the end of Step 3 at \(t_0\). The length-\(m\) geometric system at the coarse time \((2H+1)t_0\) then has a whole operator space available in the fine-step limit at length \(Cm\). By RH12 its cyclic norm is at least \(c\,2^{m/2}/(m+1)\). For any prescribed \(B,N_0>0\), choose \(m\) sufficiently large with \(N=Cm\ge N_0\) and this lower bound strictly above \(2B g(N)\). This choice uses only subexponential growth of the prescribed envelope.

For this fixed finite witness the limiting operators are approximated by word combinations for the **same** perturbed real sensor \(p_\delta\). Select a Hilbert–Schmidt basis of the coarse space and use these combinations on its finitely many elements. The Gram matrix and thus the cyclic norm of the resulting span converge to the claimed values. Moreover the approximation works in a neighborhood of \((t_0,0)\) for the purpose of this strict inequality. Indeed all background words in Step 1 are evaluated as fixed lists with their coefficients at \(t_0\), and hence vary continuously under both parameters. For the single divided list of Step 2 use instead its displayed \(q\)-dependent filter, whose constant term in \(\delta\) is identically zero for **all** \(q\). After division the list has a jointly continuous Hilbert–Schmidt extension to \(\delta=0\) for \(t>0\), by its finite polynomial expansion. Every remaining operation is a finite algebraic combination of these generators with coefficients fixed at \(t_0\). The intermediate identities need only be exact at \(t_0\) in the limit. Hence for every nearby \(t\) and every sufficiently small \(\delta\ne0\) the actual word space satisfies \(\lambda_N(t,p_\delta)>B g(N)\) by norm monotonicity from CE5.

Cover the compact interval by finitely many such neighborhoods. The single \(a\) was chosen at the beginning to work throughout it. Taking \(\delta\) small enough works in every neighborhood, using its own finite witness length. This proves density of the sets
\[
 \left\{p:\ \forall t\in[1/j,j]\quad
                \exists N\ge N_0:\ \lambda_N(t,p)>B g(N)\right\}.
\]
They are open by joint lower semicontinuity and compactness, even though \(N\) may vary with \(t\). Intersect over positive integer \(j,B,N_0\) to obtain (CE10).

Finally impose cyclicity. At one time this is a countable intersection of open conditions, approximating a fixed countable dense list in \(L^2\) to all rational precisions by finite word columns. These conditions are dense by Step 1. A closed cyclic span reduces the step and thus every spectral projection onto a Fourier pair, and reduces the sensor multiplier by canceling the injective half-steps. It is therefore independent of the positive time. This gives the simultaneous cyclicity required in the hidden cut. For smooth sensors one may intersect also with the residual gradient-separation condition of [J2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md).

The perturbation limit here takes place entirely in the proof of density at a fixed finite operator length. On each resulting sensor the cut is applied to the exact measured laws with a fixed positive microscopic step. There is no claim that a sparse trigonometric background itself has exponential cyclic growth, or that (CE10) is an exponential lower bound at every large length.



## CE7. Exact tensor growth and higher-dimensional generic marks

Two consequences apply on rectangular flat tori. They concern the measured continuum alphabet and make no product assumption on the hidden model.

**Additive exponents under simultaneous measurements.** Let \(K=\bigotimes_{i=1}^d K_i\) with \(K_i e_n=q_i^{n^2}e_n\), and let the measured span contain every product of one-coordinate letters in CE2, allowing the blank independently in each factor. Write \(\kappa_i\) for their growth constants. Then
\[
              V(N)\ \ge\ c\,
             \frac{\exp\big((N/2)\sum_i\log\kappa_i\big)}
                  {(N+1)^d}
\]
under (AC2). For four polynomially weighted geometric profiles this gives \(c\,4^N/(N+1)^4\).

Indeed each factor's selected space has a basis of combinations of **one common length** \(1+b+m\). Use a single padding \(b\) large enough for all coordinates. The tensor products of the factorwise orthonormal bases belong to the measured space of that length since the products of simultaneous letters are supplied. The sum of their squared projections on the \((m+1)^d\) product rectangles is at least \((7/8)^d\) times their cardinality, by factoring each squared norm and its sum. On each product rectangle the square root of the product of ranks is at most \(C\prod_i\kappa_i^{m/2}\). The same cyclic inequality gives the claimed bound. Cyclicity follows from reduction by the step and all coordinate multipliers. In more detail, power projections on a single-coordinate vector isolate the two members of its Fourier pair as in CE2. On a known pure tensor of basis modes, vary just one coordinate and subtract the fixed energy of the others when selecting its new frequency pair. This repeats the same cyclicity proof with every other coordinate unchanged, and reaches the full Fourier basis.

**A generic extra scalar in any dimension.** Suppose the real measured span contains the first sine and cosine in each coordinate, and one extra real smooth scalar \(p\). For every specified subexponential \(g\), the residual assertion (CE9) holds at all positive times with a fixed rectangular metric. Approximate the sensor by a real trigonometric polynomial plus a small real Poisson kernel in the first variable. The latter's outer pole can be isolated by adding or multiplying finite Fourier polynomials as in CE4, with the initial multivariable polynomial first subtracted. The mask construction (CE7) applies in each coordinate by concatenating the corresponding zero-total-area excursions, taking care of all previously used coordinates. For clarity an arbitrary shift \(u\in\mathbb Z^d\) can be achieved by first specifying any bounded coordinate path from displacement zero to \(-u\). Its area is an integral vector. Prepend closed one-coordinate excursions, each of prescribed opposite area by making sufficiently many height-one loops. These begin and end at zero and therefore contribute independently to the area. Pad to a common finite length. Expansion of the quadratic form shows the residual multiplier is a scalar independent of the input frequency.

The resulting one-coordinate geometric transfer at the coarser clock has the untouched heat in all other coordinates. Each RH family of common length is thus tensored with a **single** power of the complementary heat operator. Its Hilbert–Schmidt norm is bounded above uniformly over positive powers and over compact positive-time intervals, and its compression to the constant has norm one. Tensor the two endpoint projections with the constant projection there. After normalizing the common complement, the RH count loses only a bounded positive factor. Cyclicity of the full experiment follows already from the measured first harmonics and the blank. CE5 now applies verbatim for the generic residual conclusion. Unlike the simultaneous-product bound, this does not multiply the growth exponent by the dimension.
