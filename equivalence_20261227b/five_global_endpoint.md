# The individual-record endpoint at the fifth-moment threshold

## 1. Result

Write \(p=5/2\), and fix an observed multiplier \(0<b<1\) and a lower spectral bound \(-1\le\ell\le0\). We use the sharp number \(\kappa=K_p^\ell(b)\) of [SPF](review_spectral.md). Thus
\[
   \kappa=
   \begin{cases}
     D_p(b),&\ell\le-D_p(b),\\
     \ell+(1-\ell)S_p((b-\ell)/(1-\ell)),&\ell\ge-D_p(b).
   \end{cases}                                                   \tag{1}
\]
Here \(D_p,S_p\) are defined in [F5c](five_lower.md) and [PS](lead_spectral.md). In particular \(S_p(b)=D_p(\sqrt b)^2\). Let \(f\) be the normalized real smooth first eigenfunction with simple first energy, \(K=e^{-\tau\Delta}\), \(Kf=bf\). Write
\[
    m=\int f^3,\quad X_i=\langle f^2,K^i f^2\rangle,\quad
             W_{ij}=\langle K^i f^2,f K^j f^2\rangle,\quad i,j\ge1 .
\]
Let \(w_2\) be the top spectral multiplier of \(f^2-1-mf\), taken as zero for the zero vector. For a generic metric with a cyclic square, \(w_2=b_2\) is the second positive-energy multiplier.

**Theorem IE.** Suppose a sequence of stationary reversible probability models on positively separated lines with common separation and jump bounds has unit real eigenprobes \(P_n g_n=b g_n\), steps \(P_n\ge\ell I\) and complementary upper bounds \(P_n|_{\{1,g_n\}^\perp}\le\kappa I\). Assume convergence to the given smooth record through five at all strictly positive integer gaps. Individual probes may be unbounded if all the tested words are absolutely integrable. Then, after translation and passage to a subsequence, the limiting line is an exact comparison through five, with \(g\in L^{5+\epsilon}\) for some \(\epsilon>0\). In particular convergence of the signed fifth array does not leave a nonzero escaping summand at the endpoint.

Consequently in the generic classes of [GE](five_genuine_entropy.md), [GEA](five_genuine_angular.md), [GEB](five_genuine_bundle.md), and the subsequent [GU](five_global_unified.md), with their respective time quantifiers, the set of common upper complementary bounds \(\theta<b\) admitting exact fitting on every finite list of one fixed complete first-band record is precisely
\[
                 \boxed{\theta\ge b_2,\qquad\theta>\kappa .}       \tag{2}
\]
The same holds for arbitrary approximation on each finite list. The family uses common geometry, which may be chosen for the given bound and step. Thus when \(b_2\le\kappa\) the infimum \(\kappa\) is unattained, including equality \(b_2=\kappa\). If \(b_2>\kappa\), the infimum \(b_2\) is attained. This concerns matching each finite list by a possibly different model.

For necessity, \(\theta\ge b_2\) follows from the observed fourth measure by the even-to-odd moment ratio, as in [GBF](review_bundle.md). If \(\theta\le\kappa\), passing through an exhaustion of finite lists gives the sequence of IE, which contradicts the actual fifth-array exclusion in GE. Its proof only requires some \(L^{5+\epsilon}\) bound on the single resulting chain. Sufficiency in (2) is [EP5](lead_endpoint.md), whose stronger conclusion permits free finite prescription of the fifth array. The new step here is necessity at equality for a specific smooth array, whose entries are already bounded.

## 2. Compactness up to the fourth record

Each candidate in IE belongs to \(L^5\). Indeed, conditioning on the two inner neighbors removes the outside eigenvalue factors for the fifth word at unit waits. The absolute word bounds from below \(b^2\int |g_n|(P_n g_n^2)^2\), which is at least \(b^6\int |g_n|^5\) by Jensen. This needs no common fifth absolute moment bound. For an exhaustive sequence it suffices to include that one word from the start. The fourth word at waits \((1,2,1)\) bounds \(b^6\|g_n\|_4^4\) by the same calculation.

Choose \(2<q<5/2\). We have \(K_q^\ell(b)>\kappa\) since the sharp constants decrease strictly in \(q\), as is also immediate from the maximum of the two monotone lower bounds in SPF. The spectral splitting used in [GBF](review_bundle.md) gives
\[
    (K_q^\ell(b)-\kappa)\|g_n\|_{2q}^{2q}
       \le(1-\kappa)\big(\|g_n\|_q^{2q}
                      +\|g_n\|_4^2\|g_n\|_{4q/3}^{2q}\big).
\]
All right-hand terms are uniformly bounded by the fourth estimate. Thus the fourth absolute powers are uniformly integrable.

Order each separated line by consecutive integer coordinates. Reindexing the occupied points this way keeps an integer jump bound equal to the integer part of the original jump-to-spacing ratio. The gap below the unit is at least \(1-b\). Center at a median index. Applying the variance inequality to the clipped distance coordinate with its sign gives uniformly bounded second position moment, as in [LC](five_line_criterion.md). The masses are tight. Extract coordinatewise limits of masses and transition rows by finite bandwidth. At every surviving positive-mass index the probe values are bounded by their second moment and the local mass, so can be made convergent too. Discard zero-mass indices, which no positive-mass row can reach by reversibility. The limit has total mass 1, detailed balance, the same jump bound and a normalized \(g\), with its eigenrelation obtained from the first two positive two-factor waits and the norm. The spectral floor and complementary upper bound pass on finitely supported functions via
\[
   \ell\|v\|^2\le\langle v,P_n v\rangle\le
       \kappa\|v\|^2+(1-\kappa)\langle1,v\rangle^2
                          +(b-\kappa)\langle g_n,v\rangle^2 ,
\]
then by density. Word convergence through four follows by clipping and uniform integrability, using stationarity. All such limiting words are therefore exact. Fatou gives \(g\in L^{2q}\).

For the limiting chain put \(F=g^2-1-mg\). The positive waiting moments of \(g^2\) determine its spectral measure except for an atom at zero. Indeed the signed difference on \([-1,1]\) annihilates all positive powers. Polynomial approximation tests every continuous function vanishing at zero. At the unit and \(b\), projection onto \(1,g\) accounts for the full masses 1 and \(m^2\). It follows that the spectral measure of \(F\) is supported in \([0,w_2]\), with finitely many points above every positive threshold, and \(w_2\le\kappa\).

## 3. Why the limit gains a moment beyond five

If the critical exponent \(2s=\sup\{r:g\in L^r\}\) is finite, it exceeds 4. For every \(2\le r<s\) and \(w_2<\rho<1\), [FT, Section 2](five_tails.md) gives
\[
                         \|P^kF\|_r\le C_{r,\rho}\rho^k.         \tag{3}
\]
The estimate follows by isolating each fixed positive spectral line in these \(L^r\) spaces and then interpolating the remaining arbitrarily small \(L^2\) spectral radius with a slightly higher moment. In particular the exponential rate can be fixed independently of \(r\). When \(s=\infty\) the same proof works for every finite \(r\).

Suppose for contradiction \(2s\le5\). If \(\ell\le-D_p(b)\), FT gives \(w_2\ge H_s(b)\ge H_p(b)>D_p(b)=\kappa\), since \(H_p\) has the additional factor \(\cosh((p-2)t)>1\) in its defining formula. Otherwise use the positive semidefinite stochastic step
\[
               P_+=\frac{P-\ell I}{1-\ell},\quad
               b_+=\frac{b-\ell}{1-\ell},\quad
               w_+=\frac{w_2-\ell}{1-\ell}\le S_p(b_+).
\]
The transformed square spectrum may accumulate at a positive value. One must therefore justify the use of [PFT](five_tails_psd.md) here. In FT and PFT the only use of compactness of the square spectrum was to obtain (T4), the estimate (3) above. Since \(P_+\) is a convex combination of \(I,P\), the binomial formula gives
\[
             \|P_+^k F\|_r\le C_{r,\rho}
                               \left(\frac{\rho-\ell}{1-\ell}\right)^k .
\]
Thus (T4) holds at every rate above \(w_+\). The positive supersolution in FT, Section 3, and the reversible weighted pair estimate in PFT, Section 2, now give
\[
     w_+\ge H_s(\sqrt{b_+})^2\ge H_p(\sqrt{b_+})^2
                                    >D_p(\sqrt{b_+})^2=S_p(b_+),
\]
again impossible. Consequently \(g\in L^{p_0}\) for some \(5<p_0<6\). This argument concerns the limit only. There need be no uniform \(L^5\) estimate along the approximants.

## 4. A localized version of the endpoint estimate

Here work on one model \(P,g\) satisfying [EP](lead_endpoint.md) with \(\|g\|_4\le C,\ g\in L^5\). Constants below depend only on \(b,\ell,C\) and, where indicated, on fixed delays. They are independent of the fifth moment and of the threshold \(T\ge1\). Write \(a=|g|,\ \sigma=\operatorname{sgn}g,\ A=\{a>T\}\), and
\[
          \epsilon_T=T\int_A a^4\,d\pi,\qquad
          m_T=\int_A a^5\,d\pi,\qquad
          s_T=\int_A \sigma a^5\,d\pi .
\]
Use \(u,r,h,a_0,\rho,L_j,\gamma\) from [EP, Section 1](lead_endpoint.md). Thus
\[
       L_j=h+a_0(r^{-j}+\rho r^j),\qquad
       L_0=L_5=1,\quad L_1=b,\quad
       L_{5/2}=\kappa,\quad L_2=L_3=\gamma>\kappa .
\]
The strict last inequality follows from \(r>1\) and symmetry about \(5/2\). For the stationary trajectory \((X_0,\ldots,X_{i+j})\), put \(Z_{ij}=g(X_0)^2g(X_i)g(X_{i+j})^2\).

**Lemma IL.** For each fixed \(i,j\ge1\),
\[
      \left|\mathbb E\left[Z_{ij}\mathbf1_{\{\max_{0\le k\le i+j}
                       |g(X_k)|>T\}}\right]
                         -\gamma^{i+j}s_T\right|
                                     \le C_{i,j}\epsilon_T .    \tag{4}
\]
The maximum includes the intermediate states of the trajectory. This avoids an uncontrolled error from an excursion across the truncation boundary.

### 4.1. Edge deficits on the high set

Use \(d=|g(Y)|\) and \(\sigma'=\operatorname{sgn}g(Y)\) on a stationary one-step pair \((X,Y)\), with \(a=|g(X)|\). Write \(AA\) for the event of both endpoints in \(A\). Take \(H=\mathbf1_A a^p\), \(J=\sigma H\). The squared norms of the projections of \(H,J\) on \(1,g\) are \(O(\epsilon_T)\). Indeed the relevant inner products are bounded by \(\int_A a^p,\int_A a^{p+1}\), each bounded uniformly and at most \(\int_A a^4\) for \(T\ge1\). Thus
\[
                       \langle H,PH\rangle\le
                                   \kappa m_T+O(\epsilon_T).     \tag{5}
\]
The same upper bound holds for \(J\). To get a lower bound and the deficits we apply the scalar majorant from [EP, Section 2](lead_endpoint.md) to these truncated weights. The exact identities needed on \(AA\), with \(x=p\log(d/a)\), are
\[
\begin{split}
 \mathbb E_{AA}(ad)^p\cosh x
     &=m_T-\mathbb E_{A A^c} a^5,\\
 \mathbb E_{AA}(ad)^p\cosh((1-1/p)x)
     &=b m_T+\mathbb E_{AA} a^4 d(1-\sigma\sigma')
                           -\mathbb E_{A A^c} a^4d\sigma\sigma'.
\end{split}
\]
Here \(\mathbb E_E\) denotes expectation with the event indicator, without dividing by its probability. The last cross term has magnitude at most \(\epsilon_T\) by \(d\le T\). The identities use symmetry and \(Pg=bg\).

For the unshifted case \(\ell<-D_p(b)\), the majorant has the form
\[
       \cosh((1-1/p)x)=A_0+B_0\cosh x-W(x),
\]
with \(A_0,B_0>0,\ A_0\kappa+B_0=b\). The same computation for \(\ell\ge-D_p(b)\) uses \(P_+\), the eigenvalue \(b_+\) and shifted cap \(S_p(b_+)\), with the additional term \(-C_0\cos(\pi x/u)\) on the right. This term has nonpositive mean with the truncated pair weights by operator positivity, testing \(H\exp(i\pi p\log a/u)\) on \(A\) and zero elsewhere. The added holding part of \(P_+\) incurs no deficit, and all cross terms are the old ones divided by \(1-\ell\). The scalar deficit \(W\) is nonnegative, vanishes only at \(\pm u\) or at \(0,\pm u\), has a quadratic lower bound at these zeros and dominates a positive multiple of \(\cosh x\) near infinity, as proved in EP. Substitution into (5) in both cases gives
\[
\begin{split}
    \langle H,PH\rangle&=\kappa m_T+O(\epsilon_T),\\
    \mathbb E_{A A^c} a^5+
    \mathbb E_{AA}a^4d(1-\sigma\sigma')+
    \mathbb E_{AA}(ad)^p W(x)&=O(\epsilon_T).                    \tag{6}
\end{split}
\]
No estimate here uses the untruncated norm \(\|g\|_5\) as a constant.

Call an edge good if both endpoints belong to \(A\), their signs agree and \(|x|\le u+1\). Let \(Q\) be the symmetric-in-measure subkernel of \(P\) on good edges, with zero rows outside \(A\). From (6) and symmetry one obtains
\[
\begin{split}
   \mathbb E\big[(a^5+d^5)\mathbf1_{\rm not\ good}
                              \mathbf1_{\{X\in A\ {\rm or}\ Y\in A\}}\big]
                      &=O(\epsilon_T),\\
   \mathbb E_{\rm good}\,a^5
                       \operatorname{dist}(x,\{0,u,-u\})^2
                      &=O(\epsilon_T).                          \tag{7}
\end{split}
\]
For opposite signs and bounded log ratio use the middle term in (6). For large log ratio use \(W\), and for a crossing edge the larger endpoint is the one in \(A\). Along any fixed-length path with some vertex in \(A\) and at least one nongood edge, choose a vertex of maximum amplitude. Follow the path in a direction meeting a nearest nongood edge. Before that edge every ratio is bounded by a fixed constant, and the nearer endpoint is still in \(A\). Thus the fifth power of the maximum is bounded by a constant depending on path length times the sum of the endpoint fifth powers of nongood edges touching \(A\). Such paths have total contribution \(O_{i,j}(\epsilon_T)\) to (4). The remaining paths are precisely those governed by \(Q\) throughout.

### 4.2. Signed averages on the good edges

On \(A\) use the finite measure \(d\mu=a^5d\pi\). Set
\[
                 T_s v=a^{-s}Q(a^s v),\qquad e_s=T_s1-L_s .
\]
Then \(T_s^*=T_{5-s}\) on \(L^2(\mu)\), and all commute with \(\sigma\). Both row sums are uniformly bounded for \(0\le s\le5\) by the log ratio bound. The Schur test therefore gives uniform \(L^2(\mu)\) operator bounds. We need
\[
 \|e_s\|_{L^2(\mu)}^2=O(\epsilon_T),\qquad
      \int \xi e_s\,d\mu=O(\epsilon_T)
     \quad(s=0,1,p,2,3,\quad \xi=1\ {\rm or}\ \sigma).           \tag{8}
\]
For \(s=0\) this follows by the discarded row sums and (7). For \(s=1\) use \(Pg=bg\) and matching signs on retained edges. The squared error is at most the expectation on discarded edges starting in \(A\) of \(a^3 d^2\), by conditional Jensen. The absolute mean costs at most the corresponding expectation of \(a^4d\). Both are \(O(\epsilon_T)\) by (7).

For \(s=p\), first \(\|(P-\kappa)H\|_2^2=O(\epsilon_T)\). On the complementary spectrum use \((\kappa-P)^2\le(\kappa-\ell)(\kappa-P)\) in quadratic form, and then (6) and the low projection bounds. The switch to \(Q\) costs \(O(\epsilon_T)\) in squared norm by Jensen and (7). This gives the squared estimate in (8). Also \(\langle J,PJ\rangle=\langle H,PH\rangle+O(\epsilon_T)\) by the sign estimate (7). Thus the nonnegative form of \(\kappa-P\) on the complement is \(O(\epsilon_T)\) on both high projections of \(J,H\). Cauchy–Schwarz there and the low projection bounds give \(\langle J,(P-\kappa)H\rangle=O(\epsilon_T)\). Discarding nongood edges in either signed or unsigned pairing costs \(O(\epsilon_T)\) by (7), proving the mean estimate for \(p\).

For \(s=2,3\) interpolate \(z^s\) by a combination of \(1,z,z^p\) at \(z=r^{-1},1,r\), possible by strict convexity. The same combination of \(L_0,L_1,L_p\) gives \(L_s\) by the three-point formula defining these constants. On good edges, the scalar error at \(z=d/a\) is bounded by a fixed multiple of \(\operatorname{dist}(x,\{0,u,-u\})\). Conditional Jensen with (7) gives the squared estimate.

For the signed averages, symmetry on good edges instead gives
\[
     \int \xi T_s1\,d\mu
              =\mathbb E_{\rm good}\xi(X)(ad)^p
                                  \cosh((1-s/p)x).
\]
Interpolate the common even function \(\cosh(x/5)\) for \(s=2,3\) by a combination of \(1,\cosh((1-1/p)x),\cosh x\), matching at 0 and \(u\) and matching the derivative at \(u\). The matrix is invertible since the map \(y\mapsto \cosh((1-1/p)\operatorname{arcosh} y)\) is strictly concave, so its secant slope from 1 differs from its tangent slope at \(\cosh u\). The error vanishes quadratically at all three log nodes and its integral is \(O(\epsilon_T)\) by (7). The same combination of \(L_p,L_1,L_0\) equals \(\gamma\), by the identity \(L_s=h+2a_0\sqrt\rho\cosh((1-s/p)u)\). This completes (8).

Telescoping gives \(T_s^i1-L_s^i=O_i(\sqrt{\epsilon_T})\) in \(L^2(\mu)\) for \(s=2,3\). The signed mean for \(s=2\) is \(O_i(\epsilon_T)\), since
\[
   \int \xi T_2^k e_2\,d\mu
       =\gamma^k\int \xi e_2\,d\mu
                        +\int \xi(T_3^k1-\gamma^k)e_2\,d\mu
       = O_k(\epsilon_T).
\]
Expand \(\int\sigma(T_2^i1)(T_2^j1)\,d\mu\). The two linear terms use this signed mean bound, the quadratic term uses Cauchy–Schwarz, and the constant term is \(\gamma^{i+j}s_T\). With the discarded-path estimate this proves (4). \(\square\)

## 5. Removing the only possible defect

Apply (4) to the approximants in IE. For \(T\ge1\) with \(\pi\{|g|=T\}=0\), the contribution from paths entirely at amplitude at most \(T\) converges to the corresponding expression of the limiting chain. For any fixed path length the initial sites are tight, the possible destinations from a finite central set are finite and the products on this event are bounded by \(T^5\). Paths touching a zero limiting mass disappear by stationarity. The same convergence at the single time marginal, with uniform integrability of the fourth powers, gives
\[
                \lim_n\epsilon_{T,n}
                        =T\int_{\{|g|>T\}}|g|^4\,d\pi .
\]
By Section 3 this tends to zero as \(T\to\infty\), even just by \(g\in L^5\). We can take \(T\) through a sequence of continuity levels. The entire limiting fifth word is absolutely integrable by the fifth moment and stationarity.

In the approximants subtract \(\gamma^{i+j-2}\) times the entry with delays \(1,1\) from that with delays \(i,j\). The scalar \(s_{T,n}\) in (4) cancels exactly. Let \(n\to\infty\) at fixed \(T\), then \(T\to\infty\). The result is
\[
           \Delta_{ij}=\gamma^{i+j-2}\Delta_{11},\qquad
           \Delta_{ij}=W_{ij}-\langle P^i g^2,g P^j g^2\rangle . \tag{9}
\]
No tightness of the original fifth absolute powers has been used.

For fixed \(j\), subtract the constant and first-mode terms from \(K^i f^2\) and \(P^i g^2\). Their contributions to each reduced fifth entry are the same, namely \(mb^j+mb^i X_j\). The smooth remainder is \(O_j(w_2^i)\). For the limiting chain \(g P^j g^2\in L^{p_0/3}\) by Markov contraction and Hölder. The conjugate exponent \(p_0/(p_0-3)\) lies strictly between \(2\) and \(p_0/2\). Therefore (3) bounds the remaining pairing by \(O_j(\rho^i)\) for any \(w_2<\rho<1\). Take \(w_2\le\kappa<\rho<\gamma\). Then (9) forces \(\Delta_{11}=0\) by taking \(j=1\) and sending \(i\to\infty\).

Thus the limiting chain matches the actual fifth matrix. Its exact eigenprobe condition and its already matched lower orders give every stated word through five. This proves IE and (2). \(\square\)

The proof does not settle individual records for which exclusion of a single \(L^{5+\epsilon}\) line law is still unknown. It shows that, at the endpoint, this single-law exclusion is sufficient. The stronger universal claim based only on the fourth orbit would contradict the examples [UG](five_critical_smooth.md) and [UF](five_critical_finite.md). Here the final exclusion uses the genuine smooth fifth array.
