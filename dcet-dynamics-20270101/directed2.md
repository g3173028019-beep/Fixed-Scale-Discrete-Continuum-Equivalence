# A sharp mixed-time dimension bound without a finite preparation

The [directed construction, §8](construction.md) attains placement dimension \(d\) on a flat \(d\)-torus, even for commuting steps with both band actions and a norm cutoff. Here is a matching lower bound for a class described by the **conditional moments of the hidden model**. It permits an infinite stationary preparation in both time directions. We also give examples in this class for which no finitely supported signed preparation exists in either direction.

The lower bound uses real analyticity and a growth estimate beyond the measured time interval. We do not know that the bare hypotheses of the directed problem imply them. All microscopic jumps used in the model take place at the original measured positive steps. The continuation in the proof need not consist of stochastic operators or even of one-step operators.

## 1. The condition and the bound

On the smooth side let \(K_s=e^{-s\Delta}\) be the heat steps on a compact connected manifold with normalized volume. Use a fixed finite list of bounded real marks \(f_i\), including the blank one. Suppose the joint law of \(d\) of their linear combinations dominates a positive multiple of Lebesgue measure on a box of positive volume in \(\mathbb R^d\). Independent differentials in one chart suffice.

On the hidden side let \(P_s\) preserve a common positive stationary probability \(\pi\) on a countable set, and let \(D_i\) denote multiplication by its bounded marks. Spacing is one and jumps are bounded by \(A\) in \(n\) coordinates, uniformly over a measured interval \(I\subset(0,\infty)\) of nonempty interior. Assume equality of stationary words at its positive gaps. It suffices to match equal-gap words. Fix \(T\in I\) and assume an exponential stationary spatial tail. A strict norm bound on centered functions for any one measured step suffices. Indeed, from a fixed site \(o\) the \(l\)-step law is supported within radius \(Al\) and the centered \(L^2(\pi)\) norm of its density is at most \(\|P_s|_{1^\perp}\|^l/\sqrt{\pi_o}\). On the exterior the centered density equals \(-1\). In particular the simple constant mode and the cutoff in (C12) of [the construction](construction.md) suffice.

For a word \(w=i_1\cdots i_r\) consider the conditional moment as a function of the starting site,
\[
       h_w(u)=P_T D_{i_1} P_u D_{i_2}\cdots P_u D_{i_r}{\bf1},
                          \qquad u\in I .                          \tag{A1}
\]
The anchored step \(P_T\) is fixed. Require an \(L^2(\pi)\)-valued real-analytic continuation of each \(h_w\) to \(u>0\). Set
\[
        H_m(u)=\max_{|w|=2m}\|h_w(u)\|_{L^2(\pi)}.
\]
Blanks can always pad short words on the right or occur as measured letters between other marks.

**Theorem A.** If \(n<d\), then for all sufficiently large \(m\) and all sufficiently small \(u>0\) depending on \(m\),
\[
                     \log H_m(u)\ge c m^{d/n}.                     \tag{A2}
\]
Thus a bound \(H_m(u)\le C^{2m}\) near zero forces \(n\ge d\). For \(d\ge2\), even \(\liminf_{u\downarrow0}\log H_m(u)=o(m^{d/(d-1)})\) suffices. For the separating torus experiments this dimension bound is attained, by §2 below. The result also holds if the condition is satisfied in the reverse orientation alone.

**Proof.** Degree-\(m\) polynomials in the \(d\) independent coordinates have dimension \(N=\binom{m+d}d\). An orthonormal basis for the actual law has monomial coefficient sums at most \(e^{Cm}\) per member. To see this, each such polynomial has bounded box \(L^2\) norm by domination. Expand it in tensor Legendre polynomials on the box. The one-variable coefficient sums grow at most exponentially by the three-term recurrence and a fixed affine coordinate change, and the number of terms is polynomial. Replacing the coordinates by their fixed linear combinations of marks preserves the exponential bound.

Represent these basis elements by formal lists of length-\(m\) words \(W_j\), taking one ordering per monomial and padding by blanks. Form the matrix
\[
       A_{jk}(u)=\pi h_{W_j^{\mathrm{rev}} W_k}(u)
\]
by linear expansion, and \(A_R(u)\) by replacing \(\pi\) at the left by its unnormalized restriction to the ball of radius \(R\). For measured \(u\), \(A_R\) factors through the sites reachable from this ball after at most \(m+1\) steps. Thus
\[
                \operatorname{rank}A_R(u)
                     \le C_n(1+R+A(m+1))^n .                       \tag{A3}
\]
The minors that vanish on the interval vanish throughout \(u>0\) by analytic continuation. No factorization of a continued operator outside the measured interval is required.

The full matrix agrees with the continuum one on \(I\), hence on all positive \(u\), since heat is analytic there and the marks are bounded. As \(u\downarrow0\), strong continuity on the smooth side gives \(A(u)\to I_N\) for each fixed \(m\). Take \(R=c_0m^{d/n}\) with \(c_0\) sufficiently small. Then (A3) is less than \(N\) for all large \(m\). For every sufficiently small positive \(u\), a unit null vector for \(A_R(u)\) gives
\[
       \tfrac12\le\|A(u)-A_R(u)\|
        \le N e^{Cm}\sqrt{\pi\{|x|>R\}}\ H_m(u).
\]
The tail bound and \(d/n>1\) prove (A2). This uses a rank identity at fixed positive spacing. The analytic variable estimates the cost of spatial truncation, with no change of lattice.

**Explicit torus scale.** With the generating characters and their conjugates available as fixed linear combinations, take the nonnegative multi-index characters of degree \(\le m\). Each is a single path of Fourier shifts padded to length \(m\). Conjugate the reversed word in the first argument. The continuum matrix is diagonal for every \(u\), with entries at least \(\exp(-C u m^3)\) since the intermediate frequencies are \(O(m)\). Thus (A2) already holds for all \(0<u\le m^{-3}\), with altered constants. More generally the cut gives
\[
             \log H_m(u)\ge c m^{d/n}-C(m+u m^3)
                         \quad(u>0).                               \tag{A4}
\]
For example, when a one-step continuation does exist and has polynomial norm growth in \(1/u\), this suffices for \(n\ge d\) by putting \(u=m^{-3}\). For growth \(\exp(Cu^{-\alpha})\), \(\alpha>0\), the choice \(u=m^{-2/(1+\alpha)}\) gives
\[
                         n\ge d\frac{1+\alpha}{1+3\alpha}.
\]
The conditional moment estimate can be much better than multiplying individual one-step norms.

## 2. Why the mixed-time construction satisfies the stronger estimate

Use the notation of [§§8.2–8.4](construction.md), including \(a=s_0/2\), the intermediate sites \(v\), stationary law \(\nu\), site lifting \(\mathsf L,Q_s\), and the indices \(j\in F\cup H_x\) in local orthonormal coordinates. On these coordinates let \(S_u\) be multiplication by \(e^{-u E_j}\) for \(u\ge0\), zero on the unused orthogonal complement.

Define \(Z_i\) by (C14) with both heat factors removed, retaining the scalar weights \(B_{xy},a_0(x),b_0(y),1\) in the four blocks. These are bounded operators on \(L^2(\nu)\) at the fixed construction parameters. In fact the numbers of local indices and incident positions are bounded, the band multiplication coefficients are bounded, and every interacting pair of positions has a common positive lower bound for \(B_{xy}\). Stationarity then gives a uniform upper bound on \(\rho_x/\rho_y\), which controls the change to normalized site coordinates. Thus the operator norms are bounded by a common finite \(C\).

On the measured interval (C14) reads
\[
           \mathsf M_{s,i}=S_a Z_i S_{s-a}.
\]
Since \(\mathsf L M_{g_i}Q_s=\mathsf M_{s,i}\) and \(Q_T{\bf1}={\bf1}\), the conditional moment (A1) is
\[
  h_w(u)=Q_T S_a Z_{i_1} S_u Z_{i_2}\cdots S_u Z_{i_r}{\bf1}.        \tag{A5}
\]
Here the last constant is on the intermediate sites. The product on the right is analytic for \(u>0\) and bounded by \(C^r\) there. The possibly large inverse heat factors in the individual site kernels have canceled. This verifies the sharp lower-bound hypothesis in the explicit dimension-\(d\) example. The calculation does not require the finite preparation used in §7 of the construction.

## 3. A queue with a detectable nonstationary preparation

We next show that the continuation hypothesis can hold even when both directions lack finitely supported preparations. The extra coordinates in this example serve only to establish independence from finite preparation.

On \(\mathbb N_0\) use the reflected nearest-neighbor kernel
\[
 (Rz)(l)=p z(l+1)+q z((l-1)_+),\quad q=1-p,\quad
 r=p/q<1,\qquad \omega_l=(1-r)r^l .
\]
It is reversible for \(\omega\). Its centered norm tends to zero as \(p\downarrow0\). In normalized coordinates the off-diagonal part has norm \(\le 2\sqrt{pq}\), and the only diagonal entry is \(q\) at zero. The projection onto the zero site differs from the constant projection in norm by \(\sqrt{r}\).

Let \(U z(l)=p[z(l+1)-z((l-1)_+)]\) and \(T_0=U^*\) in \(L^2(\omega)\). Then
\[
 |U|,|T_0|\le R\quad\text{entrywise},\qquad
 \omega T_0=0,\qquad T_0{\bf1}=c({\bf1}_{\{0\}}-\omega_0{\bf1}),
                   \quad c\ne0.                                  \tag{A6}
\]
The adjoint bound uses reversibility. The last identity follows by summing incoming signed weights. On positive sites the value is \(p(r^{-1}-r)\), and at zero it is \(-p(1+r)\).

If a signed probability row \(\lambda\) on this queue satisfies
\[
                 \lambda R^k T_0{\bf1}=0\quad(k\ge 0),              \tag{A7}
\]
then \(\lambda=\omega\). Indeed \(R^k{\bf1}_{\{0\}}\) vanishes beyond \(k\) and has value \(q^k\) at \(k\). These vectors span all finitely supported columns by triangular elimination. In particular (A7) is impossible for a finite-support signed row of mass one, even if one first applies a fixed finite number of \(R\) steps.


## 4. An exact model without finite preparations in either direction

**Theorem B.** On the square \(d\)-torus for \(d\ge2\), with complete first band and any compact interval of positive times, there is a directed model in \(d+2\) placement coordinates satisfying (C12), every stationary mixed word identity, exponential localization, and the estimate \(H_m(u)\le C^{2m}\) of Theorem A. No finitely supported signed row of mass one prepares the stationary future, even at a single fixed measured step. The analogous statement holds for the reverse chain. With only the forward obstruction one extra coordinate suffices.

### 4.1. The modification

Use the construction of §2 for the real sine and cosine first band, with the cutoff parameter \(m\) in (C14) large enough that every frequency used below lies strictly inside the low block, outside its boundary layer. For \(j=1,2\), write
\[
   b_j=e^{ix_j},\qquad f_j=\sqrt2\cos x_j,\qquad
   A_j=\{\sqrt2\cos(2x_j),\sqrt2\sin(2x_j)\}.
\]
Let \(\Pi_j\) be projection onto the two grid modes of \(A_j\), replicated at every scalar position and independent of the sign coordinates. These are low frequencies of energy four. Use two independent queues from §3 with
\[
        R_c=R\otimes R,\qquad
        T_1=T_0\otimes R,\qquad T_2=R\otimes T_0^* .
\]
Choose \(p\) small enough that the centered norm of \(R\) is strictly below \(e^{-s_1\Lambda}\). Give both site sets \(v,w\) these queue coordinates, with product stationary probabilities. In the site sign vector \(\eta\) include four fresh independent uniform coordinates \(\eta_{j,l}\) for \(l\in A_j\). The original kernels ignore these extra signs, with the uniform weights adjusted accordingly.

Write \(x,y\) for the source and target scalar positions and \(z,z'\) for the two-queue vectors. For small positive \(\delta_1,\delta_2\), replace (C16) by
\[
\begin{aligned}
 \widetilde L((v,z),(w,z'))={}&{\bf1}_{z=z'}
 \left[\mathsf L(v,w)+\delta_1{\bf1}_{x(v)=x(w)}
 \frac{w_\theta}{|\mathcal E|}
        \sum_{j=1}^2\sum_{l\in A_j}l(r)\eta_{j,l}\right],\\
 \widetilde Q_s((w,z),(v',z'))={}&Q_s(w,v')R_c(z,z')\\
 &+\delta_2 e^{-4s} B_{xy}\frac{w_{r'}}{|\Sigma|}
 \sum_{j=1}^2 f_{3-j}(\theta)T_j(z,z')
                   \sum_{l\in A_j}\eta_{j,l} l(r').
\end{aligned}                                                       \tag{A8}
\]
Here \(l(r)\) means evaluation of the indicated real trigonometric function at grid point \(r\). The extra signs average to zero. Centering of \(l\) also gives unit row sums and the two stationary marginal identities. Since \(|T_j|\le R_c\) entrywise and the old kernels have uniform positive lower bounds relative to their scalar and grid factors, these modifications preserve nonnegativity and support, uniformly on the measured interval, for sufficiently small fixed parameters.

For any first-band mark \(g\), use complex linear extension when convenient, and let \(\langle f,g\rangle=\int \overline f g\). Multiplying (A8) and integrating the fresh signs gives exactly
\[
 \widetilde M_{s,g}:=\widetilde L M_g \widetilde Q_s
  =\mathsf M_{s,g}\otimes R_c+
       \delta_1\delta_2 e^{-4s}
       \sum_{j=1}^2\langle f_{3-j},g\rangle
                   (B\otimes\Pi_j)\otimes T_j .                    \tag{A9}
\]
In this formula \(B\otimes\Pi_j\) means the scalar matrix \(B\) acting between positions and the same two-mode projection on the local grid and signs. Orthogonality comes from the original quadrature. In particular the blank operator is exactly \(\mathsf M_{s,0}\otimes R_c\).

### 4.2. Verification of the stated properties

Use the site transition \(\widetilde P_s=\widetilde Q_s\widetilde L\). Every stationary word expands by (A9). In a term using \(T_1\), the first occurrence on queue one has only \(R\) to its left, and \(\omega T_0=0\) kills the term. A term with \(T_2\) alone among the perturbations vanishes at its last occurrence because \(T_0^*{\bf1}=0\). Thus all unperturbed stationary mixed moments persist. This argument places no restriction on the lengths or order of the gaps.

Both band actions persist by (C18). In fact every extra term in the four identities is killed by sign centering or by the orthogonality of \(A_j\) to the first band. For commutation, the old identity \(Q_s\mathsf M_{t,0}=Q_t\mathsf M_{s,0}\) persists in the unperturbed term with the queue factor \(R_c^2\). In the added term of \(\widetilde Q_s(\mathsf M_{t,0}\otimes R_c)\) the factor from the receiving grid mode is exactly \(e^{-4t}\), giving time dependence \(e^{-4(s+t)}\) times a fixed map with queue factor \(T_jR_c\). Thus the two full steps commute. Commutation of \(T_j\) with \(R_c\) is unnecessary.

At zero perturbation the complementary norm is at most the larger of the old complement bound and the centered norm of \(R\), with a uniform positive margin below the prescribed cutoff. The fresh signs add only a zero block. Each change in (A8) is bounded in modulus by \(O(\delta_i)\) times its stochastic baseline. Jensen's inequality gives the same order of weighted operator norm change. This proves the full norm cutoff for small positive parameters. The support is the old one with simultaneous nearest-neighbor queue steps. The queues can wait at zero, so irreducibility and aperiodicity hold. Exponential localization and bounded jumps follow from the product placement.

Finally, (A9) still has the form \(S_a\widetilde Z_g S_{s-a}\), with \(S\) acting trivially on the queue coordinates. Indeed the new input and output grid modes have the same energy four, and the extra coefficients in \(\widetilde Z_g\) are bounded. Therefore (A5) and its bound persist. In reverse time, with transposes relative to stationary weights and complex-linear extension from real marks, the conditional word is
\[
 \widetilde L^{\,\top} S_{T-a}\widetilde Z_{g_1}^{\,\top}
        S_u\widetilde Z_{g_2}^{\,\top}\cdots S_u
               \widetilde Z_{g_r}^{\,\top}{\bf1}.
\]
Indeed the first reversed edge transfer has time \(T\), the rest time \(u\). Hence the bound holds in both directions.

### 4.3. Why a finite preparation is impossible

Fix any measured time \(s\). Use (A9) in the order
\[
             \bar b_1,\quad \bar b_1,\quad f_2,\quad b_1,\quad b_1 .
                                                                    \tag{A10}
\]
The product on the constant has the form
\[
               c_1 F_{f_2}\otimes{\bf1}
                  +c_2 {\bf1}\otimes
                         \big[(R^2 T_0{\bf1})\otimes{\bf1}\big],
                        \qquad c_2\ne0.                             \tag{A11}
\]
Here \(F_{f_2}\) is the intermediate grid evaluation. To check the identity, read from the right. Two ordinary shifts reach \(b_1^2\) up to a positive heat factor, with no dependence on the scalar position. At \(f_2\), the ordinary part creates frequencies \(2e_1\pm e_2\). The new part projects \(b_1^2\) onto itself, inserts \(T_1\) and keeps the frequency. The two returning shifts leave, respectively, a multiple of \(f_2\) and a nonzero multiple of the constant. The two signs of the \(e_2\) component have identical energies throughout the return, as required for the first term of (A11). The second perturbation cannot contribute, since no input frequency at any stage reaches \(\pm2e_2\). All modes used here are strictly inside the low block, where the scalar constant is preserved by \(B\). The single-letter word \(f_2\) on the constant equals \(e^{-a}F_{f_2}\otimes{\bf1}\). Subtract its suitable multiple from (A10) to isolate the second term in (A11). This difference has zero stationary expectation.

Suppose a finite signed row of mass one prepared the stationary future. Advance by one blank if necessary to move to the intermediate sites, using \(\widetilde Q_s\) on the row before reading the edge transfers. The resulting row is still finitely supported. For every \(k\ge0\), prepend \(k\) blank edge transfers to the isolated difference above. The initial marginal \(\lambda\) of queue one would obey
\[
                          \lambda R^{k+2}T_0{\bf1}=0.
\]
This contradicts (A7).

For the stationary reverse use the edge transfers \(\widetilde M_{s,g}^{\,\top}\) after moving the initial row through \(\widetilde L^{\,\top}\). The low heat split is interchanged, \(B\) becomes \(B^*\), and \(T_2\) becomes \(R\otimes T_0\). Use \(\bar b_2,\bar b_2,f_1,b_2,b_2\) in place of (A10). The same calculation forces the impossible marginal on queue two. Deleting the second queue and its perturbation gives the one-sided variant in \(d+1\) coordinates.

This separates the finite-preparation obstruction from Theorem A. The latter can still detect dimension when every finite candidate initial row fails. It does not yet give a lower bound of \(d\) for a single directed step under plain stationary word equality.


## 5. Sharp jump cost at finite precision

For this section fix a square \(d\)-torus and a strictly positive finite first-band likelihood experiment whose span contains the generating characters and their conjugates. Fix a compact interval \(I=[s_0,s_1]\subset(0,\infty)\) with nonempty interior. For absolute errors at most \(\epsilon\) on words through length \(N\), set
\[
          H=\min\{N,(\log(1/\epsilon))^{1/3}\}.
\]
Either entry may be infinite. For the lower bound it suffices to test consecutive words at each common gap \(s\in I\). For the upper bound one may use arbitrary gaps made by nonempty compositions of steps in \(I\).

**Theorem C.** With uniform constants in the two conditions
\[
 \pi\{|x|>R\}\le C e^{-cR/A},
 \qquad
 h_w(z)\text{ holomorphic for }\Re z>0,\quad
 \|h_w(z)\|_{L^2(\pi)}\le C^{|w|},                                \tag{A12}
\]
the sharp order of the jump cap in \(n\) placement coordinates at unit separation is
\[
                        A\asymp\max\{1,H^{d/n-1}\}.                 \tag{A13}
\]
Here \(h_w\) is (A1) for likelihood marks. The constants may depend on the fixed experiment, time interval and dimensions. For the upper bound the constants in (A12) are fixed once for the whole sequence. Its models have the two exact band actions, commutation, isometry and a uniform strict complement norm cutoff as in (C12). For \(n\ge d\) they can be exact. In particular there is no critical logarithmic loss at \(n=d\) in this directed class.

A second version of (A13) requires **neither** condition of (A12). At a single positive time assume that the stationary future of each approximating model can also be prepared on at most \(C_0\) sites, uniformly in the precision, with no requirement on their positions. The same sharp order holds. For this version it is enough that the prepared law itself satisfy the stated approximation. Both versions are conditional results. Without any such controls, the directed finite-cycle approximants of [the previous edition](../dcet-fractals-chaos/jump-review.md) behave differently.

### 5.1. Propagating the error to a short positive gap

A bounded holomorphic function on the right half-plane with \(|F|\le M\), \(|F(s)|\le\epsilon\) on \(I\), satisfies
\[
              |F(u)|\le M(\epsilon/M)^{c_I u},
                         \qquad 0<u<s_0/2 .                        \tag{A14}
\]
Assume \(0<\epsilon<M\), using the identity theorem if \(\epsilon=0\). To see the estimate directly, normalize
\[
       h(z)=c'\int_{s_0}^{s_1}\log\left|\frac{z+x}{z-x}\right|dx
\]
so that \(0\le h\le1\) in the half-plane. The integral is bounded and continuous across the slit, since the integrated log singularity is uniformly locally integrable. It is harmonic off the slit, vanishes on the imaginary axis, tends to zero at infinity and satisfies \(h(u)\ge c_I u\) on the indicated real interval. Apply the subharmonic maximum principle off the slit to
\(\log(|F|/M)+h\log(M/\epsilon)\), whose upper boundary limits are nonpositive. This proves (A14).

For each raw word of length \(2m\le N\), use the difference of the continued stationary moment and its target as \(F\). Its bound is \(e^{O(m)}\) by (A12) and heat contractivity in the right half-plane. Take the character tests of (A4) including the blank padding and set \(u=m^{-2}\). Expansion of the signed characters and blanks costs \(e^{O(m)}\). Thus the full matrix at \(u\) differs from the diagonal target by operator norm at most
\[
       \exp\{C_1 m-c_1m^{-2}\log(1/\epsilon)\}.
\]
The target entries are at least \(e^{-C_2 m}\). Taking \(m=\lfloor c_2H\rfloor\) with \(c_2\) sufficiently small makes the error less than one quarter of this lower bound for large \(H\). The cut at radius \(R=C_3 A m\) introduces error at most \(\exp(C_4m-c_4 C_3m)\), also below one quarter for fixed large \(C_3\). By (A3) the resulting full-rank matrix forces
\[
                       m^d\lesssim (1+A m)^n .
\]
For bounded jumps below the unit spacing every hidden state is fixed, so even the two-letter correlations at two distinct temporal separations cannot approach those of a nonconstant heat eigenletter. Equivalently compare adjacent observations and observations separated by one summed blank at a single measured step. Hence \(A\ge1\) for high precision.

In the finite-preparation version, stay at the single positive time. The target Gram entries are at least \(e^{-C m^3}\). The same choice of \(m\) makes the raw error and the signed expansion cost negligible. The matrix factors through the union of at most \(C_0\) balls of radius \(O(A m)\). This gives the identical lower bound.

### 5.2. A carrier with a finite ordinary lattice and one infinite ladder

For the upper bound we use a Fourier cube of radius \(M\), whereas the low block radius \(m_*\) in [the construction](construction.md) is a large **fixed** constant independent of \(M\). Put \(D=m_*+L\), with \(L\) the interaction range in absolute frequency coordinates. The ordinary positions here are all nonzero \(x\in\{0,\ldots,M\}^d\). We need the scalar return identity (C3), a centered norm below any prescribed \(\kappa>0\), and the ordinary edge probabilities needed in (C14)–(C16). A product of infinite coordinate ladders would cost extra space at finite precision. A single ladder suffices.

Use a root \(o=0\) and fix a small \(\delta>0\), setting \(s=1-\delta\). Give the ordinary sites weights \(w_x=r^{|x|_1}\) for small \(r>0\), and the root weight \(w_o=1\). For now prescribe symmetric edge masses among these sites. Put mass \(b\min(w_x,w_y)\) on every ordinary pair at sup distance at most \(L\), including loops, and on every root edge to \(0<|x|_\infty\le D\). Each ordinary site has boundedly many incident prescribed masses, with a bound independent of \(D,M\).

For every ordinary \(x\) choose one parent by reducing one positive coordinate by one. Add a further symmetric mass \(C_x\) to its parent edge. Starting from maximal \(|x|_1\) and descending, use
\[
            C_x=w_x-\sum_y \text{prescribed mass}(x,y)
                          -\sum_{z:\,\mathrm{parent}(z)=x} C_z .
\]
Then \(w_x/2\le C_x\le w_x\) for sufficiently small \(b,r\), by the degree bound and at most \(d\) children of weight \(r w_x\). Divide the resulting masses by the source weight to get transitions. All ordinary rows are stochastic. The outgoing root mass to ordinary sites is at most \(\sum_{x\ne0}w_x\le(1-r)^{-d}-1\). The killed ordinary matrix \(J\) is symmetric in its weighted space, and
\[
                    \|J\|\le C_{d,L} b+(d+1)\sqrt r .
\]
Indeed the normalized prescribed entries are at most \(b\), and a normalized added tree entry is at most \(\sqrt r\). Choose \(b,r\) so that the norm is below \(\delta\) and the sum of ordinary weights is at most \(s\delta/2\).

Set the root holding probability to \(s\). With \(e_x=P(x,o)\), ordinary excursions contribute first-return masses
\[
             v_k=\langle e,J^{k-2}e\rangle_w
                    \le \tfrac12 s\delta^{k-1},\qquad k\ge2.
\]
Use exactly the two lanes \(U_j,V_j\) of [§2 of the construction](construction.md) for the residual first-return masses \(q_k=s\delta^{k-1}-v_k\). Their combined outgoing root probability is the remaining mass since the killed ordinary block has norm less than one. The resulting chain has geometric first return, normalized root mass \(s\), normalized ordinary masses \(s w_x\), and positive-time return probabilities \(s\). These statements follow from root renewal and the ordinary balance equations.

To check the norm, kill the root and call the surviving matrix \(J'\). On the extra lanes the two surviving shifts have norms at most \(\sqrt2\,\delta\) because \(Q_{k+2}/Q_k\le2\delta^2\) for \(Q_k=\sum_{l\ge k}q_l\), and the lane masses are \(sQ_{2j},sQ_{2j+1}\). The crossing block is a contraction. Squaring that triangular block therefore gives norm \(O(\delta)\). Together with the ordinary estimate, \(\|(J')^2\|=O(\delta)\). The full transition differs from the root projection plus \(J'\) by at most \(\delta+2\sqrt{\delta}\) in operator norm, using the outgoing root probability \(\delta\) in either time orientation. The root projection differs from the constant projection by norm \(\sqrt{\delta}\). Thus the square of the full transition has arbitrarily small centered norm, uniformly in \(M,D\), by choosing \(\delta\) first.

Take that square, then split the root into the two copies of (C3) with \(p=s\) in that formula. The positive-time root return identities and the norm bound persist. Every needed ordinary edge has a holding step available at its endpoint. The resulting probabilities on ordinary interacting pairs are bounded below independently of \(M,D\), and those on the needed root pairs are at least \(e^{-C D}\), since \(w_x\ge r^{dD}\) there. No edge joins distant ordinary positions except through a root step of bounded frequency radius \(D\), and jumps along the ladder are bounded.

### 5.3. Realization and placement

For \(M\ge D\) restrict the continuum Fourier calculation to \(|k|_\infty\le M\), compressing every multiplication to that cube. Use real sine and cosine modes over their ordinary positions \(x=(|k_1|,\ldots,|k_d|)\). Implement (C14)–(C18) on this finite set of frequencies with the preceding carrier. All constants in that construction are uniform in \(M\). More explicitly, the grid and finite sign spaces are determined by \(m_*\) and bounded multiplicity alone. The low block and the quadrature are unchanged. The entries touching the high block are bounded by \(C e^{-c m_*^2}\) with both half times bounded below, while the baseline there is at least \(c' e^{-C'D}\) before the terminal grid and sign weights. The two sign perturbations can therefore be chosen uniformly small, fixing the same \(m_*\) for all \(M\). The norm cutoff persists with a uniform strict margin by §8.4 of the construction and the uniform carrier estimate. The block expansion gives exactly the **compressed** mixed word laws. Band actions, commutation and isometry remain exact. The same finite row \(\beta\mathsf L\) as in §8.4 prepares the stationary future, with cardinality independent of \(M\).

The site steps have a uniform centered norm below one. Consequently the required stationary tail in units of the jump cap holds, as shown in §1. The operators \(Z_i\) of §2 are uniformly bounded. For the low-low block use the carrier contraction. For the remaining terms use bounded incident counts and the lower edge bound, now fixed independently of \(M\). Thus (A5) gives the uniform holomorphic estimate in (A12).

When \(n<d\), let \(b_M=\lceil(M+1)^{(d-n)/n}\rceil\) and choose an injection \(c\) of the last \(d-n\) coordinates into \(\{0,\ldots,b_M-1\}^n\) sending zero to zero. Place \(x\) at
\[
   b_M(x_1,\ldots,x_n)+c(x_{n+1},\ldots,x_d).
\]
This is injective, and changing the original position by bounded sup distance moves it only \(O(b_M)\) in Euclidean distance. Place the ladder along the negative first axis, using separate slots for its two lanes. Replace every lattice point by a fixed-size block of integer slots for the finite labels. This gives unit separation and \(A=O(b_M)\). For \(n\ge d\) one can directly take the exact infinite construction.

### 5.4. Error on arbitrary positive gaps

Let \(\beta_0=\max_i\|f_i\|_\infty<1\). For a word of \(k\) nonblank letters, telescope the insertions of the Fourier projection at each multiplication, starting with the rightmost. Heat commutes with this projection and contracts on every intervening positive gap. Each multiplication costs at most \(\beta_0\) in norm and moves sup frequency by at most \(L\) (enlarge \(L\) to cover the signed Fourier shifts). To leak out of the cube, at least \(c M\) immediately preceding gap operations must have acted on frequencies of sup norm at least \(M/2\), or the leakage is zero. This follows by moving the final high-frequency projection back through the multiplications, lowering the threshold by at most \(L\) each time. Every such heat operation costs at most \(e^{-c'M^2}\) since its time is at least \(s_0\). Hence the error is at most
\[
                         k\beta_0^k e^{-c'' M^3}
                                 \le C e^{-c'' M^3}.
\]
For words of at most \(N\) nonblank letters it vanishes identically when \(M\ge LN\). Blanks only lengthen gaps. Choosing \(M\) of order \(H\), with the fixed minimum \(D\), gives (A13) and the asserted uniformity. The upper construction permits arbitrarily long gaps without weakening its constants.

The condition separating this result from the small-jump cyclic approximations is substantive. Those approximations are tested only on their stationary output. Theorem C either controls where the stationary law can be prepared or controls the continued conditional moments and the stationary spatial tails. Neither hypothesis follows here from output reversibility alone.
