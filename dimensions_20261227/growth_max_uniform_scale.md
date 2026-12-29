# Sharp order of the jump radius under a spatial smoothness bound

27 December 2026. Companion to [GU](growth_max_uniform.md) and [GU1–GU5](growth_max_uniform_obstructions.md). The earlier equal-slot proof supplies a positive rate floor but allows a very large range as the neighboring variation decreases. Here a smooth system of overlapping averaging weights permits the optimal order in that tradeoff. The phase quadrature below is exact for each finite subdivision, including for the nonuniform weights in the channel inner products.

## 1. Quantitative theorem

**Theorem GUS.** Fix the torus or finite free affine quotient, band, time interval, \(a>0\), \(n\ge d+1\), and finite derivative order \(m\) of GU. There are constants \(c,C>0\), independent of the positive integer \(M\) below, such that at every sufficiently large \(M\) in a fixed arithmetic progression of multiples, there is a model on the **full lattice** \(a\mathbb Z^n\) with all the observational, spectral, commutation and irreducibility conclusions of GU and the following estimates in lattice units.

* The maximum jump has Euclidean length at most \(CM\). Every displacement of sup-norm at most \(M\) has probability at least \(cM^{-n}\). Every nonzero entry has probability at least \(cM^{-n-2}\), and every entry is at most \(CM^{-n}\). These bounds hold uniformly over all starting sites and times.
* Neighboring log masses differ by at most \(C/M\). For neighboring sites, the two probability vectors of their **displacements** have \(\ell^1\) distance at most \(C/M\). The analytic extension with stochasticity and detailed balance in GU (38) has summed derivative bounds \(C/M\) as in (39) through order \(m\).
* The observed tuple has finite image for each fixed \(M\). The one-step covariance lies between \(cM^2 I\) and \(CM^2 I\) in lattice units. This assertion does not concern asymptotic diffusivity.

For every sufficiently small prescribed variation bound \(\delta>0\) we can thus choose one finite \(M\asymp1/\delta\). With a required positive spectral gap, GU1 forces jump radius \(\Omega(1/\delta)\) under the same adjacent log-mass constraint. This proves the optimal order, allowing constants depending on the fixed comparison. There is no passage to a limit to define an equivalence. One countable model realizes all requested words at each chosen \(M\).

The proof has two ingredients. Slowly varying spatial masks replace individual slots of GU. A single smoothly varying phase provides exact conditional moments despite the simultaneous presence of several averaging weights.

## 2. A weighted phase lemma

**Lemma GUS1.** Let \(\mathcal W\) be a finite-dimensional real space of Lipschitz functions on \([0,1]^n\) and \(J\) a positive integer. For every sufficiently large integer \(M\) there exists a real Lipschitz function \(\Theta_M\) on \([0,1]^n\) agreeing on the boundary with \(Kt_1\) for one fixed integer \(K\) and with a Lipschitz bound independent of \(M\), such that
\[
       \frac1{M^n}\sum_{h\in\{0,\ldots,M-1\}^n} w(h/M)
                    e^{2\pi i j\Theta_M(h/M)}=0
             \quad(w\in\mathcal W,\ 0<|j|\le J).                  \tag{65a}
\]
The periodic extension of the exponential of \(2\pi i\Theta_M\) is consequently uniformly Lipschitz.

**Proof.** Use a basis \(w_s\) and \(\psi(t)=\prod_i t_i(1-t_i)\). The matrix \(G_{st}=\int_{[0,1]^n}\psi(u) w_s(u)w_t(u)\,du\) is positive definite by continuity and independence. Start with a large integer \(K\) and a function
\[
  \Theta_c(t)=Kt_1+\sum_{s,\,1\le l\le J}\psi(t)w_s(t)
       [c_{sl}\cos(2\pi l Kt_1)+d_{sl}\sin(2\pi lKt_1)] .
\]
Regard all real coefficients as one vector \(c\). Take as equations the real and imaginary parts of (65a) for the basis and \(1\le j\le J\). At \(c=0\), the corresponding integral equations have residual tending to zero as \(K\) increases. Their Jacobian approaches the matrix with nonzero blocks \(-\pi j G\) from the sine coefficients to the real rows, \(\pi j G\) from the cosine coefficients to the imaginary rows, at matching \(l=j\). All these facts follow by expanding products of sines and cosines and integrating the Lipschitz coefficients against nonconstant harmonics; the latter integrals tend to zero by integration by parts. Thus the limiting Jacobian is invertible. Every second derivative in the coefficients is bounded by a constant independent of \(K,M\), since the frequencies \(j\) in the equations are bounded and all perturbation functions have bounded sup norm.

For fixed large \(K\), the finite sums and their Jacobians at zero converge to the corresponding integrals as \(M\) increases. Thus one can first fix \(K\) and then a lower bound on \(M\) such that the finite Jacobian \(A\) at zero has inverse norm at most a fixed \(B\), and the residual is as small as desired. To make the choices explicit in terms of bounds, take a radius \(r>0\) with \(Br\) times the common Jacobian Lipschitz bound below \(1/2\), and require the residual norm below \(r/(2B)\). For the finite equation vector \(F\), the map \(c\mapsto c-A^{-1}F(c)\) is a contraction of the closed radius-\(r\) ball into itself. Its fixed point gives exact zeros. Endpoints are preserved by \(\psi\), and the resulting Lipschitz bound depends on the fixed \(K,J,\mathcal W,r\) only. \(\square\)

In particular every trigonometric polynomial of degree at most \(J\) evaluated at \(\Theta_M(h/M)\) averages against \(w\) as its constant term times the average of \(w\). Oscillation in the first coordinate in the proof suffices because the integral of every Lipschitz coefficient against a nonconstant harmonic in that coordinate tends to zero by Fubini and one-dimensional integration by parts.

## 3. Spatial averaging and masks

Use the cells \(y\in Y=\mathbb Z^n\) and the \(S=2^{n+d}+1\) slot assignments of GU §2. Thus the clusters of a type \(u\) are indexed by \(z=F_u(x)\) for leaves \(x\in Y\). They occupy slots in cells \(y=h(z)\); use index 0 for the head. A cell containing an unmarked slot has no high type assigned there. We use \(\mu(y)\) in (40) of GU at \(b=1/2\), and the same cell transition \(K_N=(D_b^{\otimes n})^N\). Its norm off constants is at most \(\theta_b^N\), with \(\theta_b<1\). Every pair of cells at sup-distance at most \(N\) has probability at least \(8^{-nN}\). The integer \(N\ge d+2\) will be chosen below, independently of \(M\).

For \(s=y+t\in\mathbb R^n\), \(y=\lfloor s\rfloor,\ t\in[0,1)^n\), write \(q(t_i)=\max(0,2t_i-1)\). For a single uniform \(U_0\in[0,1]\), increment each coordinate of \(y\) for which \(U_0<q(t_i)\). The probabilities of the possible resulting cells \(\ell=y+\xi\), \(\xi\in\{0,1\}^n\), are
\[
         \beta_{y+\xi}(y+t)=b_\xi(t)=
           \left(\min_{i:\xi_i=1}q(t_i)-
                       \max_{i:\xi_i=0}q(t_i)\right)_+,
\]
with empty minimum 1 and empty maximum 0. They are zero on the other indices. These compactly supported translated functions are continuous and uniformly Lipschitz across cell boundaries since \(q(0)=0,\ q(1)=1\) and the common threshold gives the same distribution on the other indices on either side. They satisfy
\[
          \sum_\ell\beta_\ell(s)=1,\qquad
          \sum_{y\in Y}\beta_\ell(y+t)=1
                           \quad(\ell\in Y,\ t\in[0,1)^n).
\]
Let \(w_0(s)=\sum_\ell\mu(\ell)\beta_\ell(s)\), and give lattice site \(j\) probability \(w_j=M^{-n}w_0(j/M)\). This is normalized by the second identity. On a cell \(w_0(y+t)\asymp\mu(y)\) uniformly, with \(\log w_0\) uniformly Lipschitz. Indeed
\[
       w_0(y+t)=\mu(y) d_{\mathbf r}(t),\qquad
       d_{\mathbf r}(t)=\sum_\xi b_\xi(t)\prod_i r_i^{\xi_i},
                 \qquad r_i\in\{b,b^{-1}\}                         \tag{66}
\]
by the product geometric law.

Define \(T:L^2(w)\to L^2(\mu)\) by \((Tf)(\ell)=M^{-n}\sum_j\beta_\ell(j/M)f(j)\); it is a conditional expectation under the joint measure \(M^{-n}\mu(\ell)\beta_\ell(j/M)\). The positive semidefinite stochastic mean motion \(B=T^* K_N T\) has entries, at \(s=j/M,\ s'=j'/M\),
\[
        B(j,j')=M^{-n}\sum_{\ell,\ell'}
           \frac{\mu(\ell)\beta_\ell(s)}{w_0(s)}
                     K_N(\ell,\ell')\beta_{\ell'}(s').              \tag{67}
\]
If \(\|j-j'\|_\infty\le M\), every contributing pair of cell indices is within sup-distance 2, so \(B(j,j')\ge 8^{-nN}M^{-n}\). Conversely \(B>0\) requires \(\|j-j'\|_\infty\le (N+2)M\). Every positive \(\beta\) on this grid is a positive integer multiple of \(1/M\). Thus every positive entry of \(B\) is at least \(c_N M^{-n-2}\) by (66), and all entries are at most \(M^{-n}\). Also the expression \(M^nB\) in (67) extends to a bounded uniformly Lipschitz function of \(s,s'\) with bounds independent of \(M\). The normalized factors in the sum have this property on each cell by (66), and agree at its boundaries. Only boundedly many terms occur locally.

Place \(S\) closed subcubes \(C_\nu\), \(0\le\nu<S\), of side \(1/L_0\) with disjoint interiors strictly inside \((0,1/2)^n\), aligned to the \(1/L_0\) grid, where \(L_0\) is a sufficiently large fixed integer. On subcube \(C_\nu\) put
\[
        H_\nu(t)=(2L_0/3)^{n/2}
                          \prod_{i=1}^n(1-\cos(2\pi L_0 t_i)),
\]
and put zero elsewhere. The functions are Lipschitz, zero at subcube boundaries, and periodically extended to all cells. For \(M\) a multiple of \(L_0\) with \(M/L_0>2\), the uniform grid means of \(H_\nu^2\) and \(H_\nu\) are respectively 1 and \(h=(2/(3L_0))^{n/2}\). This follows by evaluating a single full period in each coordinate for the degree-two polynomial and the degree-one polynomial. On any of these masks, \(\beta_y=1\) and \(w_0=\mu(y)\). A slot now means this entire subcube of the corresponding cell.

## 4. Frequency profiles

Use the invariant norm \(\lambda\), coordinates \(\varphi\), constant \(A_*\), positive heat coefficients \(b_v(\tau)\), density \(k_\tau\), and finite visible set \(\mathcal L=\{0<\lambda(v)\le L\}\) of GU §4. Denote \(l=|\mathcal L|\ge1\). Use \(H\ge2L\), \(T_0\ge1\) integers to be chosen. Write \(h'=H+L+T_0,\ g_0=h'+L\).

Call \(\lambda(v)\le g_0\) the global indices. Put \(\gamma=\arccos h\) and take \(\alpha_v=0\) up to \(H+L\), increasing linearly to \(\gamma\) at \(h'\), then staying constant. Use the profile
\[
            a_v(t)=\frac{\sin(\gamma-\alpha_v)}{\sin\gamma}
                     + \frac{\sin\alpha_v}{\sin\gamma} H_0(t).
                                                                    \tag{68}
\]
These are unit vectors for the uniform grid measure on \(t\), since the scalar product of 1 and \(H_0\) is \(h\). Their inner products are \(\cos(\alpha_v-\alpha_m)\). The low profiles are constant 1, and the last \(L\) units of the global interval have profile \(H_0\).

For \(\lambda(v)>g_0\), called sparse indices, use
\[
      w(v)=\bigotimes_{i=1}^d
               \xi\!\left((\varphi_i(v)-A_*(g_0+L))_+/T_0\right)
\]
with \(\xi\) as in GU §4. The first \(L\) units of this interval give exactly \(w(v)=e_0\), the pure head type. Each \(w(v)\) is supported on a unit cube of types, with nonnegative entries and unit norm. At each type \(u\), the active list \(\mathcal I_u\) consists of all global indices plus those sparse \(v\) with \(w_u(v)>0\). As in GM §6 there is a finite bound \(K_*\) for all these counts. We use also a list containing just the global indices.

For \(\lambda(m-v)\le L\) let \(\omega_{mv}\) be the reciprocal inner product of the corresponding profiles for two global or two sparse indices. At a crossing between the two classes the profiles are both pure head, interpreted by \(H_0\) and \(e_0\), and we put \(\omega_{mv}=1\). For \(0<\epsilon\le1/8\) take \(c,\kappa\) as in GU §4. By increasing \(T_0\) require
\[
          1\le\omega_{mv}\le1+\kappa/l^2.                          \tag{69}
\]
The bounds of GM (8)–(11) prove this with the new endpoint angles. All data and the classes are invariant under the frequency group and negation. In particular a group orbit is wholly global or wholly sparse. The profile bounds and mask norms used below are independent of \(H,\epsilon,T_0,M\).

## 5. Conditional labels as trigonometric polynomials

For the global list and for each \(\mathcal I_u\) we need complex labels \(A_v\) with \(A_0=1\), \(A_{-v}=\overline{A_v}\). The global labels must be **the same functions** in every list. On a fixed finite product of independent uniform circle phases we construct trigonometric polynomials with
\[
 \begin{split}
       &|A_v|\le2,\qquad
         |A_v-\chi_v(\theta)|\le3\epsilon\quad(\lambda(v)\le H),\\
       &\mathbb E\overline{A_m}A_v=\mathbf1_{m=v},\\
       &\mathbb E\overline{A_m} A_p A_v
                   =\mathbf1_{m=p+v}\,\omega_{mv}
                                   \quad(p\in\mathcal L).
 \end{split}                                                       \tag{70}
\]
In the last line only resonant weights are used. The number of phase variables and the Fourier degrees of the polynomials are bounded independently of the type and \(M\). The following modification of GM §§7 and 10 achieves this without a phase-dependent matrix square root.

**Bounded phase exponents.** Inside one active list join indices at positive \(\lambda\)-distance at most \(g_0\). The component containing zero contains all global indices; it is invariant under negation. Negation permutes all the components. Assign code 0 to the self-opposite components and opposite distinct codes in \([-K_*,K_*]\) to the other pairs. Write \(k(v)\) for this code. On code 0 set \(b(v)=v\), and in any other component choose a base point \(v_*\) with the opposite choice in its negative component and set \(b(v)=v-v_*\). The exponents are uniformly bounded because component diameters are at most \((K_*-1)g_0\), and in a self-opposite component \(2\lambda(v)\) is bounded by that same number. With independent Haar phases \(\theta\in\mathbb T^d\) and \(z\in S^1\), use \(\chi_{b(v)}(\theta) z^{k(v)}\) as the phase factor. Equal codes force either the same component or two unchanged exponents. Thus a triple involving a visible \(p\) has phase mean 1 exactly when \(m=p+v\), and zero otherwise. The same applies to orthogonality with \(p=0\). Global exponents and codes are unchanged in every list.

**Finite polynomial amplitudes.** Declare a nonzero sign positive if the first nonzero coordinate is positive. Choose independent Haar variables \(V_p\) for positive visible \(p\in\mathcal L\) and extend by \(V_{-p}=\overline{V_p}\). Call the remaining nonzero indices high for this construction. For each unordered pair of distinct high indices \(v,m\) with \(m-v\in\mathcal L\) and \(\omega_{mv}>1\), put \(a_{vm}=(\omega_{mv}-1)/\kappa\). It is at most \(1/l^2\), and there are at most \(l\) such neighbors per index. No pair joins a high index to its negative, and there are no nonzero pairs across the global/sparse boundary by the pure-head intervals.

For each pair of opposite edges \(\{v,m\},\{-v,-m\}\), choose an order \(v,m\) on the first, and one new independent uniform phase \(Z_e\). Assign the edge variables
\[
            L_{v,m}=Z_e,\qquad L_{m,v}=V_{m-v}Z_e,\qquad
            L_{-v,-m}=\overline{L_{v,m}},\quad
            L_{-m,-v}=\overline{L_{m,v}} .
\]
Give every pair of opposite high indices another independent phase \(\sigma_v\), with \(\sigma_{-v}=\overline{\sigma_v}\). Define
\[
          V_v=\sqrt{1-\sum_m a_{vm}}\,\sigma_v
                         +\sum_m\sqrt{a_{vm}}\, L_{v,m}.
\]
All the sums here are over incident nonzero pairs. By (69), \(|V_v|\le1+l/l=2\). Conditional on the visible phases, the high vector is centered, has diagonal covariance 1 and has off-diagonal covariance \(a_{vm}\overline{V_{m-v}}\) on the stated edges and zero elsewhere. This follows by independence and the vanishing nonconjugated second moment of each edge phase, also when two high indices use conjugated versions of the same variable. Hence unconditional signed covariance is identity and on a resonance \(p+v=m\) of three nonzero indices one has
\[
          \mathbb E V_p V_v\overline{V_m}=(\omega_{mv}-1)/\kappa .
\]
If one more index besides \(p\) is visible, every index lies in \(\lambda\le2L\) and the right side vanishes, as does the left by conditional centering or sign symmetry. The global high assignments are independent of the active list because the nonzero correction edges do not cross the boundary. The sparse assignments can use a finite extra pool of independent variables, reused between lists. Only within-list moments are needed.

Take a new independent Haar phase \(Z\). For positive \(v\) use the amplitude
\[
             R_v=\frac{1+\epsilon(\sqrt c Z+\sqrt{1-c}V_v)}
                         {\sqrt{1+\epsilon^2}},
\]
and take conjugates on negative indices. The label is its phase factor times \(R_v\), with \(A_0=1\). The two opposite-sign pairs of a nonzero resonant triple give the quadratic contribution \(2c\epsilon^2\), and the third moment contributes \(\kappa\,\mathbb E V_p V_v\overline{V_m}\) after normalization. Since \((1+2c\epsilon^2)/(1+\epsilon^2)^{3/2}=1\), this proves (70), exactly as in GM §7. The estimates on \(V_v\) give the stated bounds on \(A_v\).

**Reduction to one phase.** The labels and their products of degree at most three, including conjugates, have a common finite bound \(J_0\) on coordinate exponents in the independent phases, by the exponent and active-count bounds. Replace the phases by successive integer powers \(1,B_0,B_0^2,\ldots\) of one uniform phase, where \(B_0>2J_0+1\). No nonzero exponent vector in the given box then has zero dot product with this power list, by its last nonzero coordinate. Thus all moments in (70) agree exactly with the constant terms of the resulting one-variable trigonometric polynomials. Denote by \(J\) a uniform finite degree bound on their needed products. For fixed choices of \(H,\epsilon,T_0\) all resulting labels have a common Lipschitz bound in the scalar angle. This follows either by the finite degree bound and \(|A_v|\le2\) or directly from their formulas. We write \(A_v\) for the global polynomials and \(A_v^{u}\) for the local ones in the list of type \(u\).

## 6. A single exact phase rule on the spatial grid

Apply Lemma GUS1 with this \(J\). For its weight space take the real span of 1, all \(H_\nu\) and their products of at most two factors, including repeats, and also each of these functions multiplied by
\[
                   b_\xi(t)b_{\xi'}(t)/d_{\mathbf r}(t)
            \quad(\xi,\xi'\in\{0,1\}^n,\ r_i\in\{b,b^{-1}\}).
\]
All these functions are Lipschitz since \(d_{\mathbf r}\) is uniformly positive. By (66) and (68) the resulting space contains the dependence on \(t\) of
\[
         a_m(t)a_v(t)
               \frac{\beta_\ell(y+t)\beta_{\ell'}(y+t)}
                                   {w_0(y+t)}
\]
for any two global indices, every \(y,\ell,\ell'\), and also the single or paired masks, profiles and their products. Factors that depend only on the cell index are scalar coefficients.

From now on evaluate every label at the scalar phase \(e^{2\pi i\Theta_M(t)}\), with the same choice for all cells. The terms in (70) average on the finite grid **exactly** against any of these weights, giving the constant term in (70) times the mean of the weight. This applies both over all grid points of a cell and with the slot masks that restrict to its inner subcubes. For products of global labels and global profiles alone one may also use
\[
     (Tf)(\ell)= M^{-n}\sum_{t\in\{0,\ldots,M-1\}^n/M} f(t)
       \quad\hbox{if } f(y+t)=f(t)\text{ is periodic in the cells},   \tag{71}
\]
by the second partition identity in §3. These are identities for each single allowed \(M\). The use of integral estimates in GUS1 proves existence of exact finite zeros and introduces no approximated moment.

## 7. Channels on the weighted lattice

All channel maps below have codomain \(\mathscr A=L^2(\mu)\), the cell space. For a global index \(v\) define
\[
         \mathcal T_v f=T(\overline{A_v}a_v f),\qquad
         U_{\rm tor}\chi_v=\mathcal T_v^*1=a_v A_v.               \tag{72}
\]
Its norm is bounded by a constant \(C_0\ge1\) depending only on the mask and \(n\). For a sparse \(v\) and a type \(u\) used by \(w(v)\), use \(R_u:L^2(\mu_u)\to\mathscr A\) from GU (41), where \(\mu_u=(F_u)_*\mu\). Define an isometry \(J_{u,v}:L^2(\mu_u)\to L^2(w)\) on a slot \(\nu\) assigned to the cluster \((u,z)\) in cell \(y\) by
\[
         (J_{u,v}f)(j)=
                   \sqrt{\frac{\mu_u(z)}{\mu(y)}}\,
                    H_\nu(t) A_v^u(t) f(z),
                   \qquad j/M=y+t,\quad t\in C_\nu .              \tag{73}
\]
It is zero off the union of slots of type \(u\). The isometry follows from \(w_j=M^{-n}\mu(y)\) on the subcube and the weighted orthogonality in (70) with weight \(H_\nu^2\) of mean 1. For different types the supports are disjoint, and at equal type the ranges at different indices are orthogonal by the same identity. Set
\[
          \mathcal T_v=\sum_u w_u(v) R_u J_{u,v}^*,
          \qquad U_{\rm tor}\chi_v=\mathcal T_v^*1
                                   =\sum_u w_u(v) J_{u,v}1 .      \tag{74}
\]
This is a contraction by Cauchy–Schwarz and orthogonality of the slot subspaces.

The ranges of \(\mathcal T_m^*\) and \(\mathcal T_v^*\) are orthogonal whenever \(m\ne v\), including the following two nontrivial checks.

* If both indices are global, the \((\ell,\ell')\) entry of \(\mathcal T_m\mathcal T_v^*\) is the sum over \(j\) of
\[
          M^{-n}\mu(\ell')\,
          \frac{\beta_\ell(s)\beta_{\ell'}(s)}{w_0(s)}
                  a_m(t)a_v(t)\overline{A_m(t)} A_v(t).
\]
  It is zero by §6, cell by cell. This is the reason the rational weights in (66) were included in the phase lemma.
* For a global and a sparse index, \(\beta_y=1\) and the other memberships vanish on the sparse support in cell \(y\). The factors in the cell sum are \(H_\nu a_m\) times two distinct labels from the same active list. Their weighted average vanishes by §6. The two sparse case follows directly from (73).

We next check exactly the only compressions needed to transport positive-gap words:
\[
 \begin{split}
            \mathcal T_m U_{\rm tor}\chi_v&=\mathbf1_{m=v}1,\\
   \mathcal T_m M_{U_{\rm tor}\chi_p}U_{\rm tor}\chi_v
                               &=\mathbf1_{m=v+p}1\quad(p\in\mathcal L).
 \end{split}                                                       \tag{75}
\]
For two global indices apply (71) and (70). The mean of \(a_m a_v\) is precisely the profile inner product that cancels \(\omega_{mv}\) on a resonance. The squared profile has mean one. For two sparse indices, the product in (73) at the same type gives zero unless resonant, and on a resonance its weighted coefficient is exactly \(\omega_{mv}\) on each shared type. Applying \(R_u1=1\) and summing the factors \(w_u(m)w_u(v)\) cancels this weight. With no insertion the same calculation gives the first line. For a global and a sparse index all nonresonances vanish slot by slot since the global profile times the slot mask is among the allowed weights. A crossing resonance requires both profiles to be pure head by §4. The sparse head slot has \(z=F_0(y)\), \(\mu_0(z)=\mu(y)\), and \(R_0\) simply identifies it with the cell \(y\). Both profiles are then \(H_0(t)\), and the weighted mean of \(H_0^2\) times the resonant labels is one, in either direction. The claims for an index 0 use the zero-index convention of (70).

In particular (75) gives a unital conjugation-preserving isometry \(U_{\rm tor}\) by its first line. Writing \(\mathcal T f=(\mathcal T_v f)_v\) gives a bounded map into \(\ell^2(\mathbb Z^d)\otimes\mathscr A\), since the adjoint ranges are orthogonal and all channel norms are bounded by \(C_0\).

## 8. Heat action, group projection and the complete spectrum

Use \(E_G\) for the orthogonal projection on invariant torus functions in Fourier coordinates. It averages the pullbacks \(\chi_v\mapsto e^{iv\cdot t_g}\chi_{M_g^\top v}\). Define
\[
    P_\tau=\mathcal T^*(E_G\otimes I)
              \left(\bigoplus_v b_v(\tau)D_v\right)\mathcal T,
      \qquad
      D_v=\begin{cases}
               K_N &\text{global},\\
               I &\text{sparse}.
           \end{cases}                                             \tag{76}
\]
The middle operators commute because the global/sparse assignment and the heat weights are constant on orbits. Thus \(P_\tau\) is self-adjoint, positive semidefinite and real by conjugation. The operators at different times commute: the contribution of each frequency orbit is one fixed operator multiplied by its common \(b_v(\tau)\), and contributions from distinct orbits have orthogonal ranges and annihilate one another by §7. No action on physical lattice sites is needed to take this group projection.

By (75), \(P_\tau U_{\rm tor}=U_{\rm tor} E_G K_\tau^{\rm tor}\), and for any visible frequency \(p\),
\[
     P_\tau M_{U_{\rm tor}\chi_p}U_{\rm tor}
                          =U_{\rm tor} E_G K_\tau^{\rm tor} M_{\chi_p}.
\]
In particular \(P_\tau1=1\). Restrict \(U_{\rm tor}\) to invariant functions to obtain \(U\) on the quotient. The product of two invariant functions is invariant, and the covering heat action restricts to the quotient action. This proves exactly (37), so every positive-gap word is transported.

To check completeness put \(\beta=e^{-\tau_1\Lambda}\). Choose \(N\ge d+2\) with \(C_0^2\theta_b^N<\beta\). The constant \(C_0\) depends only on the fixed masks and label bound 2, independently of \(N,H,\epsilon,T_0,M\). For \(f\perp\operatorname{ran}U_{\rm tor}\) one has \(\mathcal T_v f\perp1\) for every \(v\). On the global channels the cell operator has norm at most \(\theta_b^N\) there. On sparse channels take \(H\) sufficiently large that \(C_0^2\sup_{\lambda(v)>H} b_v(\tau_0)<\beta\). Orthogonality of the adjoint ranges makes the norm of (76) on this complement strictly less than \(\beta\). Within the torus image the noninvariant directions are killed. This proves the full spectral claim, including every smaller cutoff.

For infinite nullity use a fixed subcube inside \((0,1/2)^n\) away from the slots. There all sparse maps vanish and the global maps test at most the fixed number of global indices in one cell. For \(M\) sufficiently large this leaves a nonzero kernel vector supported there in each cell. For noncompactness take a sufficiently high frequency with trivial stabilizers modulo pure translations and trivial phases on those translations, as in GM §9. At a fixed active type \(u\), use arbitrary normalized inputs in \(L^2(\mu_u)\) through (73), averaged over this frequency orbit with the invariant coefficients. Orthogonality and \(R_u^*R_u=I\) give the common positive quadratic expectation \(b_v(\tau)w_u(v)^2\). The type has infinitely many clusters, so taking an orthonormal sequence of inputs precludes compactness. The observed tuple is finite valued for each \(M\), since it depends only on a finite set of internal grid coordinates.

## 9. Positivity, locality and spatial derivatives

We verify an entrywise bound independent of \(M\). In the orbit projection of (76), each input channel \(v\) couples only to group translates \(m\), with coefficient phases of unit modulus averaged over \(G\). For global indices the kernel of \(\mathcal T_m^*K_N\mathcal T_v\) is
\[
             B(j,j')\,a_m(t)A_m(t)
                             a_v(t')\overline{A_v(t')}.
\]
Its modulus is at most a fixed multiple of \(B\). For sparse \(m,v\) related by the group, assume \(j,j'\) lie respectively in slots of type \(u,u'\), anchors \(z,z'\), masks \(H_\nu,H_{\nu'}\) and cells \(y,y'\). The kernel of \(\mathcal T_m^*\mathcal T_v\) at this pair is
\[
 \begin{split}
 & M^{-n}\,H_\nu(t)A_m^u(t)\,
           H_{\nu'}(t')\overline{A_v^{u'}(t')}
      \,w_u(m)w_{u'}(v)\sqrt{\mu(y')/\mu(y)}\\
 &\hspace{15mm}{}\cdot
       \frac{\mu\{x:F_u(x)=z,\ F_{u'}(x)=z'\}}
                    {\sqrt{\mu_u(z)\mu_{u'}(z')}} .                 \tag{77}
 \end{split}
\]
It is zero off the indicated active slot pairs. Formula (77) follows by inserting (73) and the conditional expectation \(R_u^*R_{u'}\); the joint-mass ratio is at most one. A nonzero term requires a shared leaf and two types from the support of the **same** \(w(v)=w(m)\). Thus \(\|y-y'\|_\infty\le d+1\) by GM (3). On the slots \(B(j,j')=M^{-n}K_N(y,y')\ge M^{-n}8^{-nN}\), and the geometric mass ratio in (77) is bounded. Every contribution before the heat factor is therefore at most \(C_1 B\) in modulus, with \(C_1\) independent of \(H,\epsilon,T_0,M\).

For the low block \(\lambda(v)\le H\), all profiles are 1. The phase approximation in (70) gives, after division by a positive entry of \(B\), an error at most \(9\epsilon\sum_v b_v(\tau_0)\) from the corresponding terms of the invariant heat density. With \(\theta,\theta'\) denoting the two auxiliary angle vectors, this density is the average of \(k_\tau(g\theta-\theta')\) over \(g\in G\), hence at least \(c_*>0\). The omitted ordinary terms and the actual higher terms together cost at most \((1+C_1)\sum_{\lambda(v)>H} b_v(\tau_0)\). After choosing \(N\) as in §8, increase \(H\) and then decrease \(\epsilon\) to make the sum of these errors below \(c_*/2\). Next take \(T_0\) for (69), the fixed bounded-degree label system, the phase lemma and finally sufficiently large multiples \(M\) of \(L_0\). All entries vanish off the support of \(B\), and on its support
\[
                         c B(j,j')\le P_\tau(j,j')\le C B(j,j').   \tag{78}
\]
This proves stochasticity, all the probability bounds of §1 and the nearest-neighbor support.

For spatial variation, \(M^n B\) is uniformly Lipschitz in \(s,s'\) by (67). The global terms in (76) multiplied by \(M^n\) have the same property by periodicity and the uniform phase Lipschitz bound. For (77) work first within two fixed slots. Their coefficient outside the masks and labels is bounded after multiplying by \(M^n\), and the labels in all lists have one common Lipschitz bound. Across slot or cell boundaries these contributions are continuous and vanish when leaving either mask. The same piecewise estimates give a global Lipschitz bound by subdividing the segment at the boundaries. This bound holds individually for each pair of sparse orbit-related indices with constants independent of their magnitudes. Summing over the heat factors preserves a uniform bound since \(\sum_v b_v(\tau_0)<\infty\). Therefore
\[
        |P_\tau(j+e,j'+e)-P_\tau(j,j')|
                        \le C M^{-n-1}\qquad(|e|_1=1).
\]
Only \(O(M^n)\) displacements are possible for either row, proving the claimed summed \(O(M^{-1})\) estimate. The log mass bound follows from (66). Apply GU §7 to obtain the real analytic derivative estimates through the fixed order \(m\). These use no bound on the size of the displacement list.

The conditional variance in any unit direction \(\xi\) is bounded below by
\[
         c M^{-n} \min_{u\in\mathbb R}
                 \sum_{\|z\|_\infty\le M}|\xi\cdot z-u|^2
                  =cM^{-n}(2M+1)^n M(M+1)/3.
\]
The upper bound follows from the jump radius. This completes GUS. \(\square\)

## 10. A sharp order for the floor over all nonzero entries

The smallest entry in the preceding proof can occur where two interpolations between cells both have small weights. We now correlate these interpolations for one additional mean motion. This is useful even at a single prescribed step.

**Theorem GUS2.** Retain the hypotheses and conclusions of GUS with one change: for several prescribed times no commutation assertion on the hidden sector is made. Mixed-time words and one common realization still hold, and at a single step nothing is lost. The model can have every nonzero entry at least \(cM^{-n-1}\), while retaining the stronger interior lower bound \(cM^{-n}\) for every displacement of sup-norm at most \(M\). It satisfies
\[
        \sup_{j,z,\ |e|_1=1,\tau}
                |p_{\tau,z}(j+e)-p_{\tau,z}(j)|\le C M^{-n-1}.     \tag{79a}
\]
For finite-image first phases at the sharp dimension \(n=d+1\), the exponent \(n+1\) in the floor over **all** positive entries is optimal under (79a). The proof of optimality also holds when only one of the visible complex phases takes finitely many values on the unit circle.

**Proof.** For \(u\in[0,1]\) let \(\ell_u(y+t)=y+\xi_u(t)\), where \((\xi_u(t))_i=\mathbf1_{\{u<q(t_i)\}}\) as in §3. Define
\[
             (T_u f)(\ell)=M^{-n}\!\!
                     \sum_{\{j:\ell_u(j/M)=\ell\}} f(j).
\]
For each fixed internal grid position \(t\), there is precisely one cell \(y\) contributing to the sum at \(\ell\). In particular \(T_u1=1\). These operators from \(L^2(w)\) to \(L^2(\mu)\) are bounded uniformly since \(\mu(\ell_u(s))/w_0(s)\) is bounded by (66). Their mean over \(u\) equals \(T\).

Use the same threshold at the two ends of a new mean motion:
\[
             B_{\rm sh}=\int_0^1 T_u^* K_{N+2} T_u\,du .          \tag{79b}
\]
For this grid the integral is just an average of \(M\) operators since all \(q(t_i)\) are multiples of \(1/M\). It is self-adjoint positive semidefinite, entrywise nonnegative and fixes 1 by \(\int T_u^*1\,du=T^*1=1\). Its entries are \(M^{-n}\) times the integral of
\[
         \frac{\mu(\ell_u(s))}{w_0(s)}
                              K_{N+2}(\ell_u(s),\ell_u(s')).
\]
Every positive entry is therefore at least \(c M^{-n-1}\), by the length \(1/M\) of a threshold interval and the bounds in §§3–4. Moreover \(B_{\rm sh}(j,j')\ge cM^{-n}\) wherever \(B(j,j')>0\): if some pair of indices at the two ends is within sup-distance \(N\), any other choice moves each end by at most one in sup-norm. In particular every common threshold gives an allowed pair for \(K_{N+2}\). The upper jump radius and upper probability bounds still have orders \(M\) and \(M^{-n}\), respectively. The integral expression above is uniformly Lipschitz as a function of \(s,s'\); changing one of them by a small amount changes the assigned index for a set of thresholds of measure at most \(2\) times the one-norm change, and the remaining normalized mass ratio changes by a bounded Lipschitz factor. Across a cell boundary the threshold assignment agrees on the two faces up to a set of thresholds of measure zero.

For the designated vectors, (71) holds for \(T_u\) separately, since each internal position contributes once. For the sparse inputs and products with one visible insertion, every contributing slot lies where the assignment is \(y\) independently of \(u\), except at endpoints of measure zero. Thus
\[
       T_u U_{\rm tor}\chi_v=\mathbf1_{v=0}1,\qquad
       T_u M_{U_{\rm tor}\chi_p}U_{\rm tor}\chi_v
                                     =\mathbf1_{p+v=0}1
\]
for \(p\in\mathcal L\), by exactly the zero-output component of (75). Consequently \(B_{\rm sh}\) has the same action as \(B\) on all these inputs. In (76) replace the zero-frequency term \(B\) by
\[
                         (1-\zeta)B+\zeta B_{\rm sh}
\]
for a fixed small \(\zeta>0\). This preserves positive semidefiniteness since the zero-frequency term is an independent positive summand. It preserves (37) and all positive-gap words. The complementary bound in §8 is separated from \(\beta\) by a fixed margin independent of \(M\). The perturbation has norm at most \(2\zeta\), so a fixed sufficiently small \(\zeta\) preserves the entire cutoff. Also choose \(\zeta\) below half the lower comparison constant in (78), ensuring that subtraction of \(\zeta B\) leaves at least half the old positive lower comparison. The new support equals that of \(B_{\rm sh}\). All its entries meet the stated floor, and the Lipschitz estimates prove (79a) and the summed bounds of GUS. The null vectors in the unused inner region of a cell still have zero \(T_u\) for every \(u\) by their zero mean and the constant membership there. Noncompactness persists since the old high-frequency quadratic expectations are preserved or increased on the test vectors of §8, which are annihilated by the old zero channel.

Finally, [GU6](growth_max_uniform_stencil.md) excludes a common displacement set in the stated sharp-dimensional finite-image case. Hence some displacement is present at one site and absent at an adjacent site, by connectedness of the lattice. At this edge the positive probability is at most \(CM^{-n-1}\) by (79a). This proves optimality with precisely the pointwise hypothesis (79a); the summed bound alone is weaker. The shared term need not have range orthogonal to all hidden nonzero-frequency channel ranges. No commutation on those ranges is used to transport the mixed words. \(\square\)
