# Uniformly positive finite-range laws on the full lattice

27 December 2026. This strengthens [GM](growth_max.md). A slot used by a very high frequency can be as probable as the neighboring slots. Its large normalization factor is assigned to the **unobserved** Fourier amplitude. The transition on the corresponding coefficient space remains a contraction, so its entries are controlled by the local comparability of the new masses.

## 1. Statement

**Theorem GU.** Let \(X\) be a flat \(d\)-torus or its quotient by a specified finite group of free affine isometries. Fix a finite complete spectral cutoff \(\Lambda\), \(0<\tau_0\le\tau_1<\infty\), \(a>0\), and \(n\ge d+1\). For every finite integer \(m\ge1\) and every \(\delta>0\) there are a probability \(w\) of full support on \(a\mathbb Z^n\), a common unital isometry \(U\) on \(L^2(X)\), and a commuting family of reversible positive semidefinite stochastic transitions \(P_\tau\), \(\tau_0\le\tau\le\tau_1\), with these properties.

1. The identities
\[
       P_\tau U=UK_\tau,\qquad
       P_\tau M_{Uf}U=UK_\tau M_f,\qquad K_\tau=e^{-\tau\Delta_X}    \tag{37}
\]
   hold for every \(f\) in the cutoff. The entire spectral space at multipliers at least \(e^{-\tau\Lambda}\) is the designated cutoff, simultaneously for all smaller cutoffs. All positive-gap words agree, including mixed times. The observed tuple can have only finitely many distinct values. The steps have infinite nullity and are noncompact.
2. Some \(R<\infty\), \(\epsilon_0>0\) work for **all** times and sites. All jumps have length at most \(Ra\), every nearest-neighbor bond and every loop is present, and **every nonzero transition entry is at least \(\epsilon_0\)**. The support is the same at all times. Neighboring mass ratios lie in \([e^{-\delta},e^\delta]\).
3. In lattice units there are real analytic functions \(\widehat w(t)>0,\ p_{\tau,z}(t)\ge0\) of \(t\in\mathbb R^n\), indexed by the finite list \(z\in\mathbb Z^n,\ |z|\le R\), with
\[
 \begin{split}
   \widehat w(j)&=w(aj),\qquad
     p_{\tau,z}(j)=P_\tau(aj,a(j+z)),\\
   \sum_z p_{\tau,z}(t)&=1,\qquad
   \widehat w(t)p_{\tau,z}(t)=\widehat w(t+z)p_{\tau,-z}(t+z).
 \end{split}                                                       \tag{38}
\]
   At every real \(t\), holding and all nearest-neighbor probabilities are at least \(\epsilon_0\). For every multi-index \(\alpha\) with \(1\le|\alpha|\le m\),
\[
       \sup_{t,\tau}\left(
        |\partial^\alpha\log\widehat w(t)|
           +\sum_z|\partial^\alpha p_{\tau,z}(t)|\right)<\delta .    \tag{39}
\]
   Thus one can demand slow variation in the sum over the whole row, with any prescribed finite derivative order. The analytic extension is a statement of regularity in space; the spectral comparison is on the lattice.

No uniform bound on \(R\) or positive lower bound on \(\epsilon_0\) as \(\delta\) decreases is claimed. In particular the off-lattice extension in (38) does not assert a uniform lower bound on every longer displacement at a real point close to a zero. The uniform floor in part 2 applies to every positive entry of the actual countable chain. Its proof also gives uniform comparison of the weighted Dirichlet form with the nearest-neighbor form and positive definite one-step covariance bounds. The irreducible chain is positive recurrent and has zero asymptotic diffusivity, a distinction developed in [the converse estimates](growth_max_uniform_obstructions.md).

The Euclidean threshold \(n=d+1\) for full-rank torus phases is therefore unchanged under these requirements. Necessity already holds without them by C6, and [GC](growth_max_cosines.md) explains the version for independent real cosines. For a full torus band of generated frequency rank \(r<d\), apply GU on the induced \(r\)-torus as in GC §1.

## 2. Constant occupancy and a comparable mass on every slot

We retain only the geometric maps of GM §2, the frequency coordinates of §5, and the conditional moments in §§7 and 10. GM's small nonhead masses, reset transport and tree walk are no longer used.

Let \(u\in\mathbb N_0^d\) index a type, \(x\in\mathbb Z^n\) a leaf. Use the integer anchors \(F_u(x)\) of (2) in GM and \(h(z)=\lfloor(z-\mathbf1)/2\rfloor\). Thus \(F_0(x)=2x+\mathbf1\). Each anchor has at most \(2^d\) types. A cluster \((u,z)\) for a distinct value \(z=F_u(x)\) occupies one slot in cell \(h(z)\). There are at most \(2^{n+d}\) clusters per cell because \(h\) has fibers of size \(2^n\). The head at type 0 is unique there. With \(S=2^{n+d}+1\), put exactly \(S\) slots in each cell, assigning surplus slots as unmarked. Use the same slot index for the head in every cell. All unmarked slots are members of the nonhead class but have no high type. Two clusters sharing a leaf at types of sup-distance at most one are in cells at sup-distance at most \(d+1\) by GM (3).

Choose \(b\in[1/2,1)\) close to one as specified later and put
\[
      \mu(y)=\left(\frac{1-b}{1+b}\right)^n b^{|y|_1},
      \qquad \pi(y,s)=\mu(y)/S,\quad 1\le s\le S.                  \tag{40}
\]
Every slot, including one with a high type and an unmarked one, has this actual probability. Let \(\mathscr H=L^2(\pi)\), \(\mathscr A=L^2(\mu)\). For each type \(u\), denote by \(\mu_u\) the pushforward of \(\mu\) under \(F_u\), and use the isometries
\[
 \begin{array}{ll}
   J_u:L^2(\mu_u)\to\mathscr H, &
     (J_u f)(u,z)=\displaystyle\sqrt{\frac{\mu_u(z)}{\pi(u,z)}}f(z)
                        \quad\hbox{in the assigned slots, zero elsewhere},\\
   R_u:L^2(\mu_u)\to\mathscr A,&
                        (R_u f)(x)=f(F_u(x)).
 \end{array}                                                       \tag{41}
\]
Here \(\pi(u,z)\) abbreviates the mass of the one slot assigned to this cluster. The ranges of the \(J_u\) are orthogonal. The numbers \(\mu_u(z)\) help define amplitudes, not site probabilities. For a fixed type the ratio in (41) is bounded above: the possible leaves lie within a bounded radius depending on \(|u|_1\) by (3) of GM, and \(\mu\) has bounded ratios on that radius. A bound uniform over all types is unnecessary.

Let \(H_0=J_0 R_0^*:\mathscr A\to\mathscr H\), so \(H_0 f\) is \(\sqrt S f(y)\) on the head and zero elsewhere. Let \(H_1 f\) be \(\sqrt{S/(S-1)} f(y)\) on every nonhead slot and zero on the head. These are orthogonal isometries. Two families of contractions \(V:\mathscr H\to\mathscr A\) will be used:
\[
 \begin{split}
       V(\alpha)&=\cos\alpha\, H_0^*+\sin\alpha\, H_1^*,
                         \qquad 0\le\alpha\le\gamma=\arccos(1/\sqrt S),\\
       V[w]&=\sum_u w_u R_u J_u^*,\qquad
                         w\ge0,\quad\|w\|_{\ell^2}=1,
                         \quad w\text{ finitely supported}.
 \end{split}                                                       \tag{42}
\]
They are contractions by orthogonality for the first family and Cauchy–Schwarz followed by the orthogonality of the \(J_u\) ranges for the second. For either define \(a_V=V^*1\) and \(W_V=V^*V\). In the first family
\[
        V(\alpha)V(\alpha')^*1=\cos(\alpha-\alpha')1 .
\]
In the second,
\[
             V[w]V[w']^*1
            =\sum_u w_u w'_u R_u R_u^*1
            =\langle w,w'\rangle 1 ,
\]
since \(R_u^*1=1\) and \(R_u1=1\). Consequently \(\|a_V\|=1\), \(W_V a_V=a_V\), and within either family
\[
             W_V a_{V'}=\langle a_V,a_{V'}\rangle a_V .             \tag{43}
\]
The families agree at \(V(0)=V[e_0]\), the pure head. Also \(V(\gamma)^*1=1\) on every slot. Formula (43) allows a transition from the constant profile through the heads into sparse high types without an identity between the actual slot masses and a geometric type law.

In the second family use only \(w\)'s whose positive coordinates are on a single unit cube of types. The matrix \(W_V\) has nonnegative entries. Its blocks in the second family are \(w_u w_{u'}J_u R_u^*R_{u'}J_{u'}^*\), which couple only pairs of clusters sharing a leaf. Its blocks in the first family remain within a cell. Every such \(W_V\) is thus supported on cell pairs of sup-distance at most \(d+1\). Since it is a contraction, the normalized coordinate-vector bound gives
\[
            |W_V(c,c')|\le
                   \sqrt{\pi(c')/\pi(c)}\le b^{-n(d+1)/2}         \tag{44}
\]
on its support, independently of the type or the size of either amplitude. Here \(c,c'\) label slots.

## 3. A positive mean motion with a tunable drift

On \(\mathbb Z\) take the reversible walk \(D_b\) with geometric probability proportional to \(b^{|j|}\). Put \(p=1/4\). At \(j\ne0\) take the step toward zero with probability \(p\), away from zero with probability \(pb\), and otherwise hold. At zero take each neighboring step with probability \(pb\) and otherwise hold. Each allowed probability is at least \(1/8\) and holding is at least \(1/2\), so the step is positive semidefinite by writing it as half identity plus half a self-adjoint stochastic contraction.

For \(f(0)=0\), write \(Vf(j)=f(j-\operatorname{sgn}j)\) off zero and zero at zero. Then \(\|Vf\|^2=b\|f\|^2\); the double contribution at the root vanishes. The Dirichlet form is \(p\|f-Vf\|^2\), so such \(f\) has Rayleigh quotient for \(D_b\) at most \(\theta_b=1-p(1-\sqrt b)^2<1\). If any mean-zero vector exceeded this value, its span with 1 would give a nonzero vector vanishing at zero with strictly larger quotient. This proves the same bound on the mean-zero subspace.

Let \(D^{\rm cell}=D_b^{\otimes n}\), \(K_N=(D^{\rm cell})^N\), and use the mean matrix on slots
\[
                 B((y,s),(y',s'))=K_N(y,y')/S .                   \tag{45}
\]
Tensor decomposition into constants and their complements gives \(\|B\|_{1^\perp}\le\theta_b^N\). Choose
\[
       N\ge d+1,\qquad \theta_b^N<\beta=e^{-\tau_1\Lambda},
\]
with the option of further increasing \(N\) for spatial regularity. Every pair of cells of sup-distance at most \(N\) has a path of length exactly \(N\) using steps of sup-distance at most one, so \(B\ge 8^{-nN}/S\) on its entire support, and it vanishes on other pairs. It is a positive semidefinite reversible stochastic matrix. By (44), entrywise
\[
                   0\le W_V\le C B,\qquad
             C=S\,8^{nN} b^{-n(d+1)/2}.                           \tag{46}
\]
This is the only entry estimate needed for the channel construction.

## 4. Observations and conditional probabilities

We give details of the adaptation of GM to the new amplitudes so that the two normalizations are not conflated. On the covering torus let \(b_v(\tau)=e^{-\tau v^\top A v}\) for the cometric \(A\), let \(\lambda(v)=\max_{g\in G}\|M_g^\top v\|_\infty\) for the finite affine action \(g\theta=M_g\theta+t_g\), and use the invariant coordinates \(\varphi_i(v)\) of GM (8). Include the trivial group. Choose integral \(L\ge1\) so that all \(b_v(\tau_0)\ge\beta\) have \(\lambda(v)\le L\), and enlarge it to make \(\mathcal L=\{0<\lambda(v)\le L\}\) nonempty. Write \(l=|\mathcal L|\). Denote the torus heat density by \(k_\tau\), its uniform positive lower bound by \(c_*\) and its uniform upper bound by \(c^*\).

Given an auxiliary \(0<\rho<c_*/2\), choose \(H\ge2L\) and \(0<\epsilon\le1/8\) so that
\[
          (1+4C)\sum_{\lambda(v)>H} b_v(\tau_0)
                 +9\epsilon\sum_v b_v(\tau_0)<\rho.                \tag{47}
\]
Choose \(c,\kappa,T\) as in (9)–(11) of GM, with the new \(\gamma\) from (42). More explicitly let
\[
      c=\frac{(1+\epsilon^2)^{3/2}-1}{2\epsilon^2},
      \qquad
      \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}} .
\]
Use the following assignments for the slot profile \(a_v\) and channel \(W_v\).

* For \(\lambda(v)\le H\), let \(a_v=1\), \(W_v=B\).
* Up to \(\lambda(v)\le H+L\) continue the profile 1, using \(V(\gamma)\) for \(\lambda(v)>H\). Over the next \(T\) units of \(\lambda(v)\) rotate the angle linearly from \(\gamma\) to zero. Use \(a_v=a_V\), \(W_v=W_V\) from (42).
* Starting at \(h'=H+L+T\), use \(V[w(v)]\) in the tensor part of GM (10). Thus
\[
            w(v)=\bigotimes_{i=1}^d
               \xi\big((\varphi_i(v)-A_*(h'+L))_+/T\big),
\]
   where \(A_*\) is the constant in GM (8) and \(\xi(t)\) rotates from \(e_j\) to \(e_{j+1}\) through angle \((t-j)\pi/2\) for \(j\le t\le j+1\). This is the pure head through \(h'+L\).

The constant interval and the pure-head interval have width \(L\). Thus for \(\lambda(m-v)\le L\), either the indices lie within a common rotation family of (42), or the low output \(W_m=B\) sees the constant input. By (43) and the Lipschitz bounds of GM (8)–(11), choosing \(T\) sufficiently large gives
\[
    W_m a_v = \omega_{mv}^{-1}a_m,\qquad
           1\le\omega_{mv}=\langle a_m,a_v\rangle_\pi^{-1}
                                      \le 1+\kappa/(2l).           \tag{48}
\]
All assigned amplitudes and channel operators are invariant under signs and the frequency action of \(G\). Each slot has only finitely many active indices \(v\), defined by \(a_v>0\), with a common integer bound \(K_*\). For the initial interval there are finitely many indices in all. On a marked slot the tensor bound follows from GM (8) and (10), since \(a_v>0\) there is equivalent to \(w_u(v)>0\) for its type \(u\). Unmarked slots have no tensor indices. In particular every \(W_v\) vanishes off its active support in both arguments.

Use the uniform finite conditional law of GM §§7 and 10 at each slot. The number of outcomes can be made exactly the same across slots. Take
\[
     Q>(K_*-1)H+L,\qquad
     B_0=4(2K_*+1)(2l+2)(4K_*+2).
\]
Use the torus grid of order \(Q\) and the sign-opposite component codes of GM §10. Use one common fourth root, one root of order \(2l+2\) for the low signed covariance list, and one of order \(4K_*+2\) for the variable high list. Truncate the successive odd exponents of the high root to the required number; distinct signed exponents, identity covariance and sign symmetry still hold. Keep even an unused root in the outcome set. Before adjoining the group element this gives \(Q^d B_0\) equally weighted outcomes. The resulting labels \(A_v\) after (18) of GM have conditional mean zero for \(v\ne0\), are orthonormal, \(A_0=1\), \(A_{-v}=\overline{A_v}\), \(|A_v|\le2\), and for \(\lambda(v)\le H\),
\[
                  |A_v-\chi_v(g\theta)|\le3\epsilon .
\]
For \(p\in\mathcal L\) and active \(v,m\),
\[
             \mathbb E[\overline{A_m} A_p A_v]
                         =\mathbf1_{m=v+p}\,\omega_{mv},           \tag{49}
\]
where only the resonant weight is used and it equals one in the zero-index cases. To recall why the amplitude changes cause no problem, the signed covariance correction (16) of GM uses only the scalar numbers \(\omega_{mv}\), their reality, sign symmetry and the upper bound (48). With conditional covariance \((\omega_{mv}-1)\overline{V_{m-v}}/\kappa\) for the high pair, the common-root perturbation contributes exactly the third moment \(1+(\omega_{mv}-1)\) on resonance. It never uses the individual slot masses. The code on the active set suppresses nonresonances identically. In particular the rotation through a common nonhead class in (42) is compatible with the proof of (49).

For a site function \(F\) write \(F_v=\mathbb E(\overline{A_v}F\mid\text{slot})\), read as zero when inactive. On the covering space put
\[
    U_{\rm tor}\chi_v=a_v A_v,\qquad
                P_\tau^{\rm tor} F=\sum_v b_v(\tau) A_v W_v F_v .  \tag{50}
\]
This is the orthogonal sum of the channel contractions multiplied by \(b_v(\tau)\) and zero on the unused conditional directions. The normalized \(a_v\)'s give a unital conjugation-preserving isometry. The steps are positive semidefinite, mutually commuting, self-adjoint and fix 1. They intertwine on the entire Fourier basis. For a multiplication by \(A_p\), \(p\in\mathcal L\), only output \(m=v+p\) survives conditional projection, with coefficient \(\omega_{mv}a_v\) by (49). Its projection vanishes on inactive inputs and (48) leaves exactly \(a_m\) after applying \(W_m\). This gives (37) by linearity and continuity. Each low channel has complementary norm at most \(\theta_b^N<\beta\) by (45); all \(\lambda(v)>H\) have norm uniformly below \(\beta\) by the choice of \(L\) and Gaussian decay. Thus the complete cutoff is exactly the designated one.

For a pair of slots with \(B>0\), divide the transition entry by \(B\) and the destination conditional probability. By (46)–(47) and the low-phase estimate, the difference of this quotient from \(k_\tau(g\theta-g'\theta')\) has modulus less than \(\rho\), just as in GM §8. All other entries vanish. Thus the transition is stochastic and every conditional pair on the allowed slot pairs has strictly positive entry. Restrict to the group invariants by summing over the destination orbit, taking \(g=1\) at the source. Equivariance is as in (18) of GM; every orbit has size \(|G|\) since \(g\) is an independent uniform group variable with the free left action. The conditional count after passage to the quotient is exactly \(Q^d B_0\). Formula (37) and spectral completeness descend. Words follow by propagating from the right as in GM §9. For noncompactness use a high frequency with trivial linear stabilizer apart from translations and with phases trivial on those translations, as in GM §9. At one active type \(u\), the \(u,u\) block of (50) in this frequency is \(b_v(\tau)w_u(v)^2\) times identity on its slot space by \(R_u^*R_u=I\). There are infinitely many such slots. Normalized invariant label sums supported at their separate slots form an orthonormal sequence with diagonal expectations \(b_v(\tau)w_u(v)^2>0\), proving noncompactness.

## 5. Placement with equal physical weights inside every cell

Enlarge \(Q\) if desired. Take \(M\) a sufficiently large multiple of \(S Q B_0\). Replicate each post-quotient outcome by the same integer
\[
                      D_{\rm cp}=M^n/(S Q^d B_0)\ge2 .
\]
Split each incoming probability equally over the copies and give them the same row. This is the isometric replication and compression described in GM §9 and supplies infinite nullity. Every cell \(y\) now contains \(M^n\) sites, each of actual mass \(\mu(y)/M^n\). Put them at \(a j\) for \(j\in My+\{0,\ldots,M-1\}^n\), with the **one** assignment convention that the conditional grid angle is
\[
               \theta(j)=2\pi(j_1,\ldots,j_d)/Q\bmod 2\pi.
\]
This is possible since \(Q\) divides \(M\) and every grid angle occurs \(M^n/Q^d\) times per cell. Both \(Q\) and \(M\) can be increased after choosing \(H,\epsilon,T\). No equality of site evaluations with these angles is used. Each actual observed tuple takes only finitely many values, and the conditional phases are auxiliary.

For \(j\in\mathbb Z^n\) write \(y(j)=\lfloor j/M\rfloor\) coordinatewise. Define
\[
  L(j,j')=\frac{K_N(y(j),y(j'))}{M^n},\qquad
  F_\tau(j,j')=|G|^{-1}\sum_{g\in G}
                  k_\tau\big(\theta(j)-g\theta(j')\big).
\]
Then the ratio estimate after (50) gives the exact bound
\[
   \big|P_\tau(aj,aj')-L(j,j')F_\tau(j,j')\big|<\rho L(j,j')
                       \quad\text{on the support of }L,           \tag{51}
\]
with both sides zero away from that support. In particular every nonzero entry is at least
\[
               \epsilon_0=(c_*/2)8^{-nN}/M^n>0 .
\]
The support is all pairs of sites in cells at sup-distance at most \(N\). This contains every nearest-neighbor pair and every loop, and one can take \(R=\sqrt n M(N+1)\). Adjacent mass ratios are \(1,b,b^{-1}\), since the number of cell coordinates changed at a unit step is at most one. Taking \(b\) sufficiently close to one gives the desired comparability. These facts settle parts 1 and 2 of GU.

## 6. Slow variation of the transition as a probability vector

Use the \(\ell^1\) distance on row vectors, twice the total variation distance. Fix a desired \(\sigma>0\), to be chosen from \(\delta,m,n\) in §7. We can achieve
\[
  \sup_{j,\tau,\ |e|_1=1}
      \sum_z |P_\tau(a(j+e),a(j+e+z))-P_\tau(aj,a(j+z))|
             <\sigma,\qquad -\log b<\sigma.                        \tag{52}
\]

First the sensitivity of \(K_N\) to moving its starting cell by one is small. Write \(D_1\) for the one-dimensional lazy walk with probabilities \(1/4,1/2,1/4\). For all \(q\ge1\),
\[
      \sup_y\|D_b^q(y,\cdot)-D_1^q(y,\cdot)\|_1\le q(1-b).
\]
Indeed the single-step difference is at most \(4p(1-b)=1-b\) even at zero, and telescoping gives the displayed estimate. The row of \(D_1^q\) is a translate of the centered binomial distribution of \(2q\) fair bits, so the distance between adjacent rows is twice its largest atom, \(2{2q\choose q}4^{-q}\), which tends to zero. For example the central atom is \(\prod_{i=1}^q(1-1/(2i))\). Hence by contraction for the remaining \(N-q\) steps and the product structure,
\[
 \sup_{y,\,|e|_1=1}\|K_N(y+e,\cdot)-K_N(y,\cdot)\|_1
       \le 2q(1-b)+2{2q\choose q}4^{-q}=:\zeta
                          \qquad(N\ge q).                         \tag{53}
\]
Choose \(q\) large and then \(b\) sufficiently close to one to make \(\zeta\) as small as required. Increase \(N\) to meet both conditions in §3 and \(N\ge q\). Equation (53) imposes no upper bound on \(N\).

For the mean matrix \(L\), moving its source one lattice step changes the source cell either by zero or by one. Holding the source fixed and moving the destination one step changes only the cell faces. For a row uniform within each cell the resulting \(\ell^1\) difference is at most \(2/M\), because a face occupies a fraction \(1/M\) of its cell. Consequently
\[
        \sum_{j'}|L(j+e,j'+e)-L(j,j')|\le\zeta+2/M .
\]
The heat densities have uniformly bounded first derivatives on the interval by their convergent Fourier derivative series. Every fixed group action has finite linear norm and a simultaneous lattice step changes each of the grid angles by at most \(2\pi/Q\) in the torus metric of the angle box. Hence \(|F_\tau(j+e,j'+e)-F_\tau(j,j')|\le C_G/Q\) with \(C_G\) independent of the parameters being tuned. Applying (51) on both rows and using \(\sum_{j'}L(j,j')=1\) gives the upper bound
\[
                        2\rho+c^*(\zeta+2/M)+C_G/Q                 \tag{54}
\]
for the row difference in (52). Thus choose \(\rho\) small, choose \(q,b,N\) by (53), make the finite choices in §4, and finally take \(Q,M\) large. This proves (52) with a common bound for every time. In the trivial group case \(F_\tau(j,j')\) already depends only on the displacement.

## 7. Reversible real analytic interpolation

Here is a general interpolation fact in lattice units. Suppose \(w_j>0\) is a summable lattice law and the finite list of displacement probabilities \(p_z(j)\) satisfies detailed balance. Suppose in addition
\[
     |\log w_{j+e}-\log w_j|\le\sigma,\qquad
     \sum_z |p_z(j+e)-p_z(j)|\le\sigma\quad (|e|_1=1),\qquad
                                    0<\sigma\le1.                 \tag{55}
\]
The constants below depend only on \(m,n\), independently of the size of the displacement list. Use the nonnegative cardinal function
\[
       \phi(t)=e^{-|t|^2}\prod_{i=1}^n
               \left(\frac{\sin\pi t_i}{\pi t_i}\right)^2,\qquad
       D(t)=\sum_{j\in\mathbb Z^n}\phi(t-j),
\]
reading each quotient as 1 at zero. The periodization is positive and \(\mathbb Z^n\)-periodic, bounded below by the minimum of \(\phi\) on the closed half-unit cube. Define
\[
 \begin{split}
       \widehat w(t)&=D(t)^{-1}\sum_j w_j\phi(t-j),\\
       p_z(t)&=\frac{\sum_j w_j p_z(j)\phi(t-j)}
                          {\sum_j w_j\phi(t-j)} .
 \end{split}                                                       \tag{56}
\]
The same symbols for a displacement probability and its interpolation agree on the lattice by cardinality of \(\phi\). These are real analytic. Indeed the numerators and denominators before division have normally convergent entire extensions on compact subsets, using the entire continuation of the sinc and Gaussian factors. The denominators have no real zeros. The interpolated probabilities are convex averages with common weights, hence sum to one and retain every common lower bound on a given displacement. The unnormalized conductance numerator for \(z\) at \(t\) equals that for \(-z\) at \(t+z\) by substituting \(j+z\) in the sum and applying detailed balance. The divisor \(D(t)\) is unchanged. This gives exactly (38).

For the derivative estimate let \(k\) be a nearest integer vector to the real point \(t\) under consideration, fixed while evaluating derivatives there. The real derivatives of \(\phi\) through order \(m\) are bounded by \(C_{m,n} e^{-|u|^2/2}\) at \(u\), by differentiating the real integral representation \(\sin(\pi u_i)/(\pi u_i)=\int_0^1\cos(\pi u_i v)\,dv\) and the Gaussian. For \(d_j=|j-k|_1\), (55) implies
\[
     |w_j/w_k-1|\le \sigma d_j e^{d_j},\qquad
     (w_j/w_k)\sum_z|p_z(j)-p_z(k)|\le\sigma d_j e^{d_j}.
\]
The sums of these majorants times the derivative bounds on \(\phi(t-j)\) are at most \(C'_{m,n}\sigma\), by the uniform Gaussian tail estimate on each half-unit cube. It follows that every derivative through order \(m\), including order zero, of \(\widehat w(t)/w_k-1\) is bounded in modulus by \(C''_{m,n}\sigma\). Indeed subtract the periodization before dividing by it. Also \(\widehat w(t)/w_k\) is bounded below independently of \(\sigma\) by the term at \(k\) and the upper bound on \(D\). Taking log derivatives gives \(O_{m,n}(\sigma)\) at all positive orders through \(m\). For the row, subtract the constant vector \(p_z(k)\) in (56), then divide numerator and denominator by \(w_k\). All numerator derivatives have **summed** modulus \(O_{m,n}(\sigma)\) by the second estimate, and all reciprocal denominator derivatives are uniformly bounded. The product rule gives the same \(O_{m,n}(\sigma)\) summed derivative estimates for the resulting probability vector. Applying this argument with (52) and sufficiently small \(\sigma\) proves (39).

The interpolation is fixed once for each positive spacing. In physical coordinates \(x=at\) each derivative gains the factor \(a^{-|\alpha|}\), which can be absorbed by choosing the initial \(\sigma\) smaller if physical-coordinate bounds are preferred. No limiting law or small-spacing approximation is used for any equality in (37).

## 8. Two consequences of the probability floor

In lattice units write \(\mathcal E_P(f)=\tfrac12\sum_{j,z}w_jp_z(j)|f(j+z)-f(j)|^2\) and \(\mathcal E_{\rm nn}(f)=\sum_{j,i}w_j |f(j+e_i)-f(j)|^2\). Reversibility and the rate floor give
\[
                 \epsilon_0 \mathcal E_{\rm nn}(f)
                  \le\mathcal E_P(f)
                  \le C_{R,n,\sigma}\mathcal E_{\rm nn}(f).
\]
For the upper estimate use a fixed nearest-neighbor coordinate path for each displacement \(z\), with length at most \(\sqrt n R\). Cauchy–Schwarz bounds the squared difference by that length times the sum along the path. Each 1-step origin weight along the path is comparable to \(w_j\) by \(e^{\sigma\sqrt n R}\). After summation over \(j\), each fixed path position is a translate of a lattice edge and the finite list of \(z\)'s gives a finite common constant. This is uniform ellipticity of the form relative to the specified stationary weights.

For any unit vector \(\xi\), the conditional variance of \(\xi\cdot z\) at a site is the minimum over \(c\in\mathbb R\) of \(\sum_z p_z(j)|\xi\cdot z-c|^2\). The contribution of the \(2n\) nearest neighbors alone is at least \(2\epsilon_0\), using \(\sum_i[(\xi_i-c)^2+(-\xi_i-c)^2]\ge2\). The upper bound is \(R^2\). Thus all eigenvalues of the one-step covariance lie in \([2\epsilon_0 a^2,R^2 a^2]\) in physical units. This also holds for (56) at every real starting point. These are local and one-step facts. They do not imply a positive large-time diffusion constant. \(\square\)
