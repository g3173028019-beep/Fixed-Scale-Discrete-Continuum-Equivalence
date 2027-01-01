# One sparse dimension curve with an unknown sampling pattern

A single scalar germ can recover the ordered observations **without a public list of the slots, their gains or the baseline probability**. The chosen protocol has distinct fractional orders of response. Their values need not be given. Both plotted axes may undergo unknown smooth coordinate changes. The result applies in particular to the heat chain of one normalized real eigenfunction, with no simplicity or prediction separation assumption.

## 1. Data and conclusion

Use one bounded stationary real process \(X_j\) with
\[
 \mathbb E X_j=0,\qquad \mathbb E X_j^2=1,\qquad
 \mathbb E X_jX_k=e^{-\ell|j-k|},\qquad \ell>0.
\]
Assume the finite sign reduction of [E1, Section 5](entropy.md) is K, meaning trivial remote past. Any stationary heat eigenletter as above at positive time has these properties. The process need not be Gaussian or Markov.

Use \(m\ge4\) distinct unknown integer ticks \(d_i\). At each of them make a conditionally independent observation
\[
         \Pr(Y_i=1\mid X)=p+c\,\tau^{\lambda_i}X_{d_i},\qquad
       0<p<1/2,\quad c>0,\quad 0<\lambda_i<1.
\]
Assume \(1,\lambda_1,\ldots,\lambda_m\) are linearly independent over \(\mathbb Q\). This holds for almost every choice. The restriction \(p<1/2\) fixes the complement convention. The strengths are small and positive.

Repeat the block after \(L\) ticks, with \(L\) longer than its span. The interval coding uses the independent bit lengths \(p,1-p\), as in [E4](entropy.md). Keep the information dimension of the Stieltjes measure of the conjugacy there. By (E1) and (E7) the sparse dimension loss is
\[
 D(\tau)=1-\lim_{L\to\infty}d_I(dF_{L,\tau})
          =1-\frac{H(Y_1,\ldots,Y_m)}{mH(p)}.                    \tag{U1}
\]
Thus the same quantity can be read with block entropy instead. The microscopic step remains fixed. The lengths used to make the curve are known to the experimenter, and need not be given to the observer.

Supply the germ of just one function
\[
                          R(u)=\Psi(D(\phi(u))),\quad u>0 .
\]
Here \(\phi,\Psi\) are unknown smooth functions up to zero, zero there, with positive first derivatives. Additive origins and the sign of the vertical axis can first be fixed by its limiting value and the side on which the curve lies. No probabilities, derivatives of the calibrations, branch names or individual time or strength labels are supplied.

**Theorem U1.** The germ determines

* \(m,p,c\), the unordered list of \(\lambda_i\) and their attachment to positions,
* the distance matrix \(\ell|d_i-d_j|\), hence the ordered positions up to translation, reversal and a common integer clock ambiguity,
* every signed moment \(\mathbb E\prod_{i\in A}X_{d_i}\) on these slots.

Normalize the integer positions by making their differences relatively prime. This fixes the primitive sampling step, with its corresponding decay factor. If the original differences already have gcd one, it gives the original \(\ell\). Even the two coordinate changes have determined Taylor series, although their flat parts need not be determined. The generalized power expansion of \(R\) through order \(4\) determines \(m\). Through order \(3m\) it gives the model conclusions above. The whole germ is used only for the full calibration series.

Translation and common clock changes preserve the experiment. Reversing time and reflecting the schedule also preserves the data, since entropy forgets the order in which the bits of a block are listed. The one chosen curve tests the indicated finite configuration. A family containing successively longer consecutive configurations recovers all words up to reversal. If an orientation is first distinguished by some finite word, every longer configuration containing that word can be oriented consistently. If no such word exists the process is reversible at the level of the tested words.

## 2. Recovering the slots from the exponents

Put \(a=\phi'(0)\), \(g_i=c a^{\lambda_i}\), \(v(u)=\phi(u)/(au)\), so \(v(0)=1\). Define
\[
 q(z)=\mathbb E\prod_i(1+z_i g_i X_{d_i}),\quad
 \mu_k=p^{1-k}+(-1)^k(1-p)^{1-k},\quad M=mH(p).
\]
Thus \(\mu_0=1,\ \mu_1=0\). With \(G(x)=x\log x\), write \(D_*(z)\) for the multivariate dimension loss using \(g_i z_i\) in place of the strengths. The bits have the baseline marginal, so (E2) gives
\[
             [z^\alpha]D_*=\frac{\prod_i\mu_{\alpha_i}}{M}
                                      [z^\alpha]G(q).              \tag{U2}
\]
Let \(R_*=\Psi(D_*)\) as a formal Taylor series. No multi-index occurring in \(R_*\) has an entry one. Each satisfies \(2\max_i\alpha_i\le\sum_i\alpha_i\), since \(q-1\) contains only squarefree monomials of degree at least two. The series starts in degree four. Its pair monomial at \(2e_i+2e_j\) is strictly positive since the covariance is nonzero.

Each nonzero term \(r_\alpha z^\alpha\) of \(R_*\) contributes
\[
         r_\alpha u^{\gamma_\alpha} v(u)^{\gamma_\alpha},
         \qquad \gamma_\alpha=\sum_i\alpha_i\lambda_i .
\]
The exponents occur in locally finite strings \(\gamma_\alpha+\mathbb N_0\). Distinct strings are disjoint modulo the integers. At any finite order these are genuine asymptotic expansions, by ordinary Taylor expansion to sufficiently high degree and \(\min_i\lambda_i>0\). They are unique by subtraction of successive lowest powers. Keep the least surviving exponent of each residue class modulo one, with its coefficient. This yields exactly the nonzero \((\gamma_\alpha,r_\alpha)\). For a finite truncation it yields the same list up to the truncation order.

There is a useful distinction between the real size of a frequency and its additive relations. Take the rational span of the retained frequencies through order four and extend scalars to \(\mathbb R\). Concretely choose a rational basis and work with coordinate vectors in that basis. Form the positive cone they generate. In the unknown \(\lambda_i\) basis it is exactly
\[
                         \operatorname{cone}\{e_i+e_j:i<j\}.        \tag{U3}
\]
Indeed every pair occurs at twice its vector, at frequency strictly less than four. These pair vectors span the whole space for \(m\ge3\). Each squarefree vector of size \(k\ge2\) is the sum of the pair vectors on its support divided by \(k-1\). Products add exponent vectors. This proves (U3). The extreme rays are precisely the displayed pairs, each extreme by its two-coordinate support. The first observed frequency on such a ray is \(2(\lambda_i+\lambda_j)\), since a smaller positive integer vector there would have entries one. Thus dimension of the rational span gives \(m\) and the rays give the unordered edge weights
\[
                               w_{ij}=\lambda_i+\lambda_j .
\]

Two distinct edges are disjoint exactly when their weights add to a number also represented by a different unordered pair of edges. This follows by comparing the coordinate counts. For \(m\ge5\) the maximal families of pairwise intersecting edges of size at least four are the stars at vertices. Indeed an intersecting family containing \(ij,ik\) either has common vertex \(i\) or is contained in the triangle \(ij,ik,jk\). This recovers the slots and their incidences.

For \(m=4\) a star and a triangle both have size three. For pairwise intersecting edges \(e,f,h\) test the two frequencies
\[
               (w_e+3w_f+3w_h)/2,\qquad w_e+w_f+2w_h .              \tag{U4}
\]
A star has neither. The first is nonintegral in the hidden basis and the second has two entries one. For a triangle, label \(e=12,\ f=13,\ h=23\) temporarily. The two multi-indices are \((2,2,3)\) and \((2,3,3)\). Write
\[
       A_{ij}=g_i g_j e^{-\ell|d_i-d_j|},\qquad
       b=[z_1z_2z_3]q .
\]
If \(b\ne0\) the first coefficient in \(G(q)\) is \(-bA_{13}A_{23}\). If \(b=0\) the second is \(A_{12}A_{13}A_{23}^2\). Neither can be suppressed by (U2). The nonlinear part of \(\Psi\) contributes nothing at these indices, since the only degree-eight products of two degree-four terms have all exponents even. Thus a triangle has at least one of the frequencies. This separates stars even in four slots.

Recover each \(\lambda_i=(w_{ij}+w_{ik}-w_{jk})/2\). All retained frequencies can now be attached to their unique multi-indices. The higher terms on a single retained residue class also give the Taylor series of \(v(u)\) by taking the corresponding power root after division by its leading term.

## 3. Removing vertical calibration and recovering the clock

Write \(\Psi(s)=K s+J s^2+\cdots\), \(K>0\). Use \(C_j(e)=[z_i^j z_k^j]R_*\) for an edge \(e=ik\), and \(C_{22}(e,f)=[z_i^4 z_k^2 z_l^2]R_*\) for \(f=il\). The relevant coefficients are
\[
\begin{aligned}
 C_2(e)&=\frac{K}{2M}\mu_2^2 A_e^2,&
 C_3(e)&=-\frac{K}{6M}\mu_3^2 A_e^3,\\
 C_4(e)&=\left(\frac{K}{12M}\mu_4^2+
                    \frac{J}{4M^2}\mu_2^4\right)A_e^4,&
 C_{22}(e,f)&=\left(\frac{K}{2M}\mu_4\mu_2^2+
                   \frac{J}{2M^2}\mu_2^4\right) A_e^2 A_f^2 .
\end{aligned}                                                       \tag{U5}
\]
For the last coefficient the exponent of \(i\) is half the total. Every factor of \(q-1\) must therefore be a pair containing \(i\). In the fourth power there are six ways to use each indicated pair twice. This excludes all higher moments from the calibration.

Let \(x=\mu_4/\mu_2^2=1/(p(1-p))-3>1\). Since \(\mu_3^2/\mu_2^3=x-1\),
\[
 \frac{C_{22}(e,f)/(C_2(e)C_2(f))-2C_4(e)/C_2(e)^2}
      {C_3(e)^2/C_2(e)^3}
              =9\,\frac{x-x^2/3}{(x-1)^2}.                         \tag{U6}
\]
The derivative is \(-3(x+3)/(x-1)^3<0\). This gives \(p\) uniquely. Then \(C_3^2/C_2^3=2M(x-1)^2/(9K)\) gives \(K\), and \(C_2\) gives all the positive \(A_e\).

On a single edge the full series of \(D_*\) is now known, since its restricted \(q\) is \(1+A_e z_i z_j\). Its leading coefficient at \((z_i z_j)^2\) is nonzero. The successive coefficients of \(\Psi\) follow by triangular substitution in its even powers of \(z_i z_j\), each time subtracting the earlier terms. Use a pair with the least \(w_{ij}\). Up to frequency \(B\) this recovers every required coefficient of \(\Psi\), since any \(j\)-th power has frequency at least \(2j\min w_{ik}\). Invert this formal series to get \(D_*\).

Next write \(s=\log a,\ b_0=\log c\). We have
\[
                 \log A_{ij}=2b_0+s w_{ij}-\ell |d_i-d_j| .        \tag{U7}
\]
The correct slope \(s\) makes all differences between the entries \(\log A_e-s w_e\) span a rational vector space of dimension at most one. There cannot be two such slopes. Otherwise the frequency differences \(w_e-w_f\) would span a rational space of dimension at most two. They span one of dimension \(m-1\) as they include every \(\lambda_i-\lambda_j\). This is where four or more slots and the single discrete clock matter. One can also solve (U7) over primitive integer configurations directly.

With \(B_e=\log A_e-s w_e\),
\[
               2b_0=\max_{i,j,k\ \mathrm{distinct}}
                        (B_{ij}+B_{jk}-B_{ik}).
\]
The triangle inequality gives the upper bound and a point between the other two gives equality. Thus \(c\), \(a\) and the distances \(2b_0-B_{ij}\) are all determined. The two extreme positions are the pair of maximal distance. Measuring from either gives the line order up to reversal. The additive group generated by the distances is \(\ell\,\gcd_{i,j}|d_i-d_j|\ \mathbb Z\), so its positive generator fixes the primitive clock.

Finally (U2) recovers the coefficients of \(G(q)\) with entries \(2,3\) on any chosen subset and zero elsewhere. Use the signed cubic formula (E3) on all subpatterns and divide the moments by the recovered products of \(g_i\). The empty and singleton terms were already fixed. All frequencies used in (U4) and (U5) are less than eight, and those for the signed inverse are bounded by \(3\sum_i\lambda_i<3m\). This proves U1.

**A consequence for heat data.** On a run of consecutive distinct positions the clock is primitive. When the underlying process is reversible the remaining order ambiguity changes no word. Thus a family of these one-variable germs on longer runs recovers every fixed-step binary observation law of the eigenletter by affine expansion. In any case where the resulting scalar letter separates in the sense of [I1](inverse.md), this also gives the corresponding minimal Riemannian quotient. Separation is an additional assumption here.

## 4. What precision of the curve is needed?

The inverse has no uniform modulus for unrestricted smooth coordinate changes and the uniform norm on a real curve. In fact, choose two different data sets and restrict their dimension losses \(D_1,D_2\) to a small interval on which both are strictly increasing, as follows from their positive leading powers and the analytic expansion away from zero. The function \(f=D_2\circ D_1^{-1}\) is smooth with positive derivative off zero and continuous at zero. For each small \(b>0\) choose an increasing smooth diffeomorphism \(f_b\) equal to the identity near zero and to \(f\) from \(b\) onward. To construct it, prescribe the positive derivative one near zero and \(f'\) near \(b\) on two sufficiently short strips. Smoothly join through a small positive constant so the integral is less than \(f(b)\), then add a nonnegative smooth bump in the middle to attain that integral. Then
\[
                      \|f_b\circ D_1-D_2\|_\infty\le f(b)\to0.
\]
Thus exact germ recognition and numerical stability with unconstrained axes are different claims.

A finite regularity bound restores a local inverse. The following formulation uses the ordinary uniform error in measured values, without observing derivatives or frequencies separately.

**Theorem U2.** Fix a target of U1, its primitive integer configuration and the indexing by increasing \(\lambda_i\). For competitors with this discrete configuration and \(\lambda_i\) close to the target, take \(p,c,\ell,a,K\) in compact subsets of their indicated open ranges. Bound the \(C^J\) norms of both coordinate changes on a common interval, with \(J\) sufficiently large depending on the target. For the two raw curves on a common sufficiently small interval, let \(\delta=\|R-R'\|_\infty\). There are \(C,\theta>0\) such that for sufficiently small \(\delta\)
\[
 |\Delta p|+|\Delta c|+|\Delta\ell|+|\Delta a|+|\Delta K|
 +\max_i|\Delta\lambda_i|
 +\max_{A\subseteq[m]}\left|\Delta\mathbb E\prod_{i\in A}X_{d_i}\right|
                      \le C\delta^\theta .                         \tag{U8}
\]
Assume common letter bounds. The same local conclusion allows any fixed finite list of primitive configurations, distinguishing them up to reflection and translation for small errors.

**Proof.** Choose \(T>3m\) different from every target exponent \(\alpha\cdot\lambda+j\) with \(\alpha\in\mathbb N_0^m\setminus\{0\}, j\in\mathbb N_0\). In a small parameter neighborhood, the finite list below \(T\) is unchanged, pairwise separated, and every larger exponent exceeds \(T+\sigma\) for some \(\sigma>0\). Here one may include terms with coefficient zero, and take common finite cutoffs by the lower bound on \(\min_i\lambda_i\). For \(J\) large, Taylor expansion to these cutoffs gives uniform remainders \(O(u^{T+\sigma})\), decreasing \(\sigma\) if necessary. Indeed expand \(\Psi\) and \(D_*\) beyond degree \((T+2)/\min_i\lambda_i\), and \(\phi(u)/u\) beyond order \(T+1\). The entropy series has uniform derivative bounds near independence by the letter and bias bounds.

Write the two lists as \(c_j u^{\gamma_j}\) and \(c_j' u^{\gamma_j'}\), now using \(j\) to enumerate all terms, including integer shifts. Evaluate on \(u=bv,\ 1/2\le v\le1\). Across the two lists use the basis formed by each \(v^{\gamma_j}\) and
\[
                  \frac{v^{\gamma_j'}-v^{\gamma_j}}{\gamma_j'-\gamma_j},
\]
continued by \(v^{\gamma_j}\log v\) when equal. Coefficients in this basis are bounded by a common constant times the uniform norm. For at the target these functions are linearly independent. After \(v=e^{-x}\), analyticity extends a zero combination to all \(x>0\), and successive least exponentials remove their linear polynomials. The lower bound on the unit sphere of coefficients persists in a small neighborhood.

It follows, with \(E_b=C(\delta+b^{T+\sigma})\), that
\[
 |c_j b^{\gamma_j}-c_j'b^{\gamma_j'}|\le E_b,\qquad
 |c_j' b^{\gamma_j'}(\gamma_j'-\gamma_j)|\le E_b .
\]
Interchanging the two lists gives the analogous bound with \(c_j\). Each pair's leading coefficient is nonzero at the target, hence each pair weight differs by \(O(b^{-T}E_b)\), controlling all \(\lambda_i\) by the triangle formula. This controls every exponent difference, even where the target coefficient vanishes. Set \(b=\delta^{1/(T+\sigma)}\). Dividing the first bound by \(b^{\gamma_j}\) shows that all coefficient errors are \(O(\delta^{\sigma/(T+\sigma)}(1+|\log\delta|))\).

The inversions (U5)–(U6) and the finite triangular substitutions are locally Lipschitz on these coefficients. For a fixed configuration (U7) is a linear system for \(b_0,s,\ell\) whose columns are independent by the frequency-difference argument. A wrong primitive configuration in a finite list cannot persist as \(\delta\to0\), by compactness and uniqueness in (U7). The moment induction takes finitely many real cube roots and polynomial operations on bounded lists, hence remains Hölder. Absorb the logarithm by reducing the positive exponent. This proves (U8).

## 5. Keeping the vertical scale, admitting hidden memory

A complementary result trades vertical calibration for weaker assumptions on the rival. Its slots still obey the one-clock pair law unconditionally and the same protocol conditions on \(m,p,c,\lambda_i\). Require only that the selected letters have zero conditional means given the remote past, in the common finite sign reduction. This holds, for example, on any stationary Markov realization with a bounded eigenletter of eigenvalue \(r\in(0,1)\). Conditioning the sign at time zero on the entire hidden past through time \(-n\) and the earlier sensor noise gives the conditional letter mean \(r^n X_{-n}\) after rescaling the sign. Passing to the remote past gives zero. No mixing of the remaining state is required.

**Theorem U3.** With the vertical calibration known, equality of the curves of the K target and such a rival forces all conclusions of U1 for the rival's configuration, and equality of its conditional signed words to the deterministic target values almost surely. Unknown smooth changes of the horizontal coordinate are allowed. Generalized expansions through order \(4m\) suffice.

By E4, the sparse dimension loss is now computed from the conditional entropy given the remote past. Thus (U2) holds with \(G(q)\) replaced by its expectation for the random conditional moment polynomial. The series still starts in degree four and the positive pair squares still give every edge, by the assumed unconditional pair law. In four slots, the star exclusions in (U4) hold for the rival also. Every detected triangle of the target must therefore be a triangle of the rival, and there are exactly four of them on each side. This identifies all slots as before.

For one edge let \(A\) denote its target coefficient \(A_{ij}>0\). Write \(A'\) for the rival's possibly random conditional coefficient including its unknown gains. For a bias \(p\), independently draw \(B_1,B_2\) with common law assigning masses \(p,1-p\) to \(1/p,-1/(1-p)\). Use the rival bias \(p'\) for \(B_1',B_2'\), independent of \(A'\). The coefficients along this ray, after removing the common nonzero Taylor coefficient of \(G(1+x)\), are the moments of order \(k\ge2\) of the finite measures
\[
       \frac{\operatorname{Law}(A B_1 B_2)}{mH(p)},\qquad
       \frac{\operatorname{Law}(A' B_1' B_2')}{mH(p')}.
\]
The target has three distinct support points \(v_1,v_2,v_3\), two positive and one negative. Apply equality of moments through order eight to \(x^2\prod_{j=1}^3(x-v_j)^2\). The second measure is supported on those three points and possibly zero. For almost every nonzero \(A'\), its three conditional values must be exactly the target triple. The signs force \(A'>0\), the positive ratio forces \(p'=p\), and the scale gives \(A'=A\). Equality of second moments then excludes any mass at zero. This argument works separately on each pair.

Consequently (U7) fixes the clock and gains. Apply the quadratic, cubic and quartic identities (E3) by induction to the random conditional polynomial, with the already identified bias. Their needed coefficients occur below frequency \(4m\), as do the eight pair coefficients since \(m\ge4\). This proves U3.

## 6. Why a common gain is substantive

If every slot has its own unconstrained gain, even complete multivariate entropy responses can fail to recover the positions. Take one normalized eigenletter of a stationary reversible Markov chain with eigenvalue \(r\in(0,1)\), and increase only the first gap by an integer \(k>0\). Multiply the strength coefficient of the first slot by \(r^{-k}\). Every word involving that slot and a later one picks up exactly the compensating factor \(r^k\) from the first gap, by the reversed eigenfunction conditional expectation. The singleton has mean zero. Thus every finite block sensor law, and for a K source its sparse entropy response, stays the same near zero strength. The primitive gap pattern can change. A shared gain, or a different restriction that controls endpoint rescalings, is needed for the self-calibration claimed here.

## 7. Uncalibrated axes against a Markov eigenletter rival

The vertical scale in U3 can itself be removed in a broad class. There is exactly one further ambiguity in the conditional words, and it disappears under ergodicity.

**Theorem U4.** Compare the target of U1 with a bounded, normalized, stationary real mark \(X'_j\) for which, with \(\mathcal F_i\) the hidden past through time \(i\),
\[
            \mathbb E(X'_j\mid\mathcal F_i)=
                   e^{-\ell'(j-i)}X'_i \quad(j>i),\qquad\ell'>0 .
\]
This includes a stationary Markov eigenletter of eigenvalue in \((0,1)\). The rival uses the same protocol class. Neither smooth axis calibration is supplied. No mixing or reversibility of the rival is required.

If the two curves agree through generalized order \(4m\), the bias, power labels, primitive clock, placement and horizontal derivative are identical up to the conventions in U1. There is an invariant event of probability \(\theta\in(0,1]\) on which the conditional signed words of \(\sqrt{\theta}X'\) equal the target words. Off it \(X'\) vanishes at every tick almost surely. The rival gain is \(c'=\sqrt\theta\,c\). In particular, for an ergodic rival \(\theta=1\), giving the full model conclusion of U1. With a common specified gain, the same holds even without ergodicity.

Here conditional words refer to the remote past of the sign reduction of Section 5. For equality of the entire germs the Taylor series of the two vertical calibrations obey \(\Psi_{\rm rival}(\theta z)=\Psi_{\rm target}(z)\). The silent-component ambiguity really occurs. Mix a K Markov eigenletter target rescaled by \(1/\sqrt\theta\) with the identically zero process, with respective probabilities \(\theta,1-\theta\), retaining the component in the Markov state. Use \(c'=\sqrt\theta\,c\). The entropy rate is the component average since revealing the component costs at most \(\log 2\). The sparse dimension loss is multiplied by \(\theta\), which an unknown vertical scaling absorbs.

**Proof.** The remote algebra \(\mathcal R\) of the rival's sign reduction is contained in the hidden past enlarged by the independent sensor noises through every time \(i\). Those extra noises do not affect the eigenletter relation. Conditional moments of the rescaled signs at distinct future ticks equal the corresponding conditional moments of \(X'\), by integrating the fresh noises. Write
\[
 W_i=\mathbb E((X'_i)^2\mid\mathcal R),\qquad
 \mathbb E(X'_i X'_j\mid\mathcal R)=e^{-\ell'(j-i)}W_i\quad(i<j).
\]
The \(W_i\) have a common law of mean one. The conditional means vanish as in Section 5. Hence U3's identification of slots by the support cone and triangle tests still works under smooth output changes. In particular on a star the exclusion in (U4) is unchanged.

Use the retained coefficients to compare the two formal univariate outer transforms of the multivariate losses as in Section 2. Equivalently the rival's **unnormalized** loss \(M'D_*'\) is a smooth formal function \(\Phi\) of the target's unnormalized \(M D_*\), with \(\Phi(0)=0,\ \Phi'(0)>0\), through the measured orders. This absorbs the two factors \(M,M'\) and the vertical transformations. Along any pair \(e\) the rival's conditional quadratic coefficient in \(q\) is \(A_e' W_i\), where \(i\) is the earlier tick and \(A'_e\) is given by the rival parameters as in Section 2. Comparing the leading pair squares gives a common ratio
\[
                    \frac{\mu'_2 A'_e}{\mu_2 A_e}=\rho>0           \tag{U9}
\]
for all edges, since \(\mathbb E W_i^2\) is constant.

Choose the earliest rival slot as center, and three others as leaves. Retain just those monomials whose exponent at the center equals the sum at the leaves, with no other slots present. This restriction commutes with multiplication because the center exponent is always at most that sum. As in (U5), only pairs through the center contribute. Denote the center variable by \(z_0\), the leaf variables by \(z_j\), and abbreviate \(\mu_2 A_{0j} z_0z_j\) by \(w_j\). Let \(B_0,\ldots,B_3\) be independent scores as in Section 5, divided by \(\sqrt{\mu_2}\) to give variance one. Put
\[
 t=\frac{\mu_3^2}{\mu_2^3}>0,\qquad
 P_t(w)=\mathbb E\,G\left(1+B_0\sum_{j=1}^3 B_j w_j\right).
\]
Use \(u>0\) for the rival squared skewness, locally in this proof. On the chosen monomials (U9) shows that the identity becomes
\[
         \mathbb E P_u(Yw)=\Phi(P_t(w)),\qquad Y=\rho W_0,           \tag{U10}
\]
where \(W_0\) means the conditional variance at the central tick. The **same** random scalar multiplies all three incident pairs. This is the benefit of the eigenletter relation.

We verify that the terms through degree six in \(w\) force \(t=u\). Their original frequencies are below twelve. Let \(S_j=\sum_{i=1}^3 w_i^j\), and denote the homogeneous parts of \(P_t\) by \(P_{t,j}\). Direct expansion gives
\[
\begin{aligned}
 P_{t,2}&=S_2/2,\qquad P_{t,3}=-tS_3/6,\\
 P_{t,4}&=(t+1)((t-2)S_4+3S_2^2)/12,\\
 P_{t,5}&=-t(t+2)((t-8)S_5+10 S_3 S_2)/20,\\
 P_{t,6}&=\frac{t^2+3t+1}{30}
 \big((t^2-22t+16)S_6+15(t-2)S_4S_2+10t S_3^2+15S_2^3\big).
\end{aligned}                                                       \tag{U11}
\]
Indeed \(B^2=1+\sqrt t B\) for either value of the normalized target score. This gives all the single-variable moments, and expanding the sum of the three independent scores gives (U11). The displayed power-sum products within each degree are linearly independent. In degree six successively use monomials of exponent types \(222,33,42,6\).

Write \(\Phi(s)=k(s+b s^2+\cdots)\), \(V_j=\mathbb E Y^j/k\). Comparing terms gives \(V_2=1,\ V_3u=t\). Comparing the two coefficients in degree four and eliminating \(V_4\), and doing the same in degree five, gives
\[
        b(u-2)=(t+1)(t-u),\qquad b(u-8)=3(t+2)(t-u).
\]
If \(t\ne u\), this forces \(u=(4-2t)/(2t+5)\) with \(0<t<2\). Degree six rules this out. Indeed the coefficients of \(S_4S_2,S_3^2\), with \(M_6(t)=t^2+3t+1\), give
\[
\begin{aligned}
 V_6 M_6(u)(u-2)&=M_6(t)(t-2)+b(t+1)(t-2)/6,\\
 V_6 M_6(u)u&=M_6(t)t+bt^2/12 .
\end{aligned}
\]
Eliminate \(V_6\), divide by \(t-u\) and use the degree-four identity to obtain
\[
 24(u-2)M_6(t)+(t+1)\{2u(t+1)(t-2)-(u-2)t^2\}=0 .
\]
At the proposed \(u\) the left hand side is
\[
             \frac{2(t+1)(t^3-63t^2-216t-80)}{2t+5}<0
                     \qquad(0<t<2).
\]
So \(u=t\), fixing the bias. It follows that \(b=0\) and \(V_2=V_3=V_4=1\). Thus \(\mathbb E[Y^2(Y-1)^2]=0\), giving \(Y\in\{0,1\}\) almost surely. Its positive mass is \(k=\theta\), and \(\mathbb E W_0=1\) forces \(\rho=\theta\).

Every \(W_i\) has the same two possible values. The zero events agree modulo null sets, since conditional Cauchy–Schwarz gives \(W_j\ge e^{-2\ell'(j-i)}W_i\) for \(j>i\) and their distributions agree. The common nonzero event is therefore invariant. If the source is ergodic then so is its product with the independent observation noise, by mixing of the iid noise, and the nonzero event has full measure. On the complementary event all marks vanish almost surely. Now (U9) means \(A'_e=\theta A_e\) on the unconditional level, so (U7) fixes the horizontal derivative, the distance matrix and the gain as stated.

On any pair coordinate, averaging over \(Y\) gives exactly \(\theta\) times the target loss. Triangular substitution on the least pair as in Section 3 forces \(\Phi(s)=\theta s\) to every required order. Thus the active conditional entropy coefficients, averaged only over the nonzero event, agree with the target coefficients. Apply (E3) inductively there as in U3. The active conditional moments with their gains agree almost surely, and removal of the gains gives precisely the asserted moments of \(\sqrt\theta X'\). This proves U4.
