# LA. Local lift norms and positive early-time realizations without a box hypothesis

**Audit.** [Theorem L](lead_lift.md) passes. The box test is sufficient. It is stronger than needed even in the original finite-propagation correction step. Sections 2–3 give an exact characterization of that step in terms of local lifts of scalar affine functions, and a sufficient local frame estimate with no polynomial relations on the smooth image. Sections 4–6 allow a strictly larger set of scalar values at the **specified** lower time. The resulting condition works for every sufficiently late interval without any box or conditioning assumption. It also gives an explicit early-time test. There is no assertion here that every bounded lift can be made positive at every prescribed early time.

## 1. Audit of the correction and the noise law

Use [L](lead_lift.md) with the real reached space \(\mathcal H\), one-energy frame \(Q:\mathcal H\to\ell^2(X)\), bounded finite-propagation real symmetric lifts \(D_p Q=Q A_p\), and \(C=\operatorname{conv}F(M)\). The reached space reduces the observed multipliers, which are bounded. Since the lifts are self-adjoint their represented range and its complement reduce them. Thus each finite noncommutative polynomial relation or commutator vanishing on the represented range still vanishes there after multiplication on either side by any lift polynomial. The adjoint has the same property. This checks the annihilator-ideal step, including the order chosen for the monomials. One may equivalently take the closed complex ideal and then average an approximant with its matrix-entry conjugate and its adjoint. Both averages are norm contractions relative to a real self-adjoint target.

In the commutative quotient, the polynomial evaluation of approximate square roots of barycentric coordinates gives the required positive weights. If \(S=\sum_i R_i^*R_i\) approximates \((1-\epsilon)I\) there with error less than \(\epsilon/8\), then the clipping function of L is identically one on the quotient spectrum. On the true spectrum it gives a sum at most \((1-3\epsilon/4)I\). The polynomial approximation can be made sufficiently accurate after the full value of \(\|S\|\) is fixed. The small difference from \(D_p\) in quotient norm is represented by a small-norm **finite-propagation** operator with the exact required action, by subtracting an element of the algebraic ideal and leaving the small residual. At each signed reserve the norm expense is at most \(\delta/c<\epsilon/(16b)\), below the available \(\epsilon/(8b)\). The two signs for each letter spend exactly \(\epsilon/(4b)\) of the identity. The last zero effect therefore retains at least \(\epsilon I/4\). The reserve effects are strictly positive. The square effects need only be positive semidefinite.

Here is the direct check of the early-time noise. In L the finite list omits the unit, which is handled separately. Use \(u_i=Q^*e_i\), \(v_i=(I-QQ^*)e_i\) after low-coordinate deletion. All \(u_i\) are centered and the pure low ones are normalized true eigenfunctions. Write \(U_{ij}=\langle u_i,u_j\rangle\), \(H_l=(\langle v_i,N_l v_j\rangle)_{ij}\), and \(a_l\) for the outcomes of the effects. Set \(r=\mathbb E\alpha^2=1-\sigma^2\) using the variable \(\alpha\) of L. Before the correction, the three contributions to covariance are \(rU,r(I-U),\sigma^2I\). The physical third moment is the required integral by \(\mathbb E\alpha^3=1\). The term containing two hidden noises and one observed variable is \(\sum_l a_{l,p}H_l\) because the chosen conditional means are \(a_l/r\). Terms with a single hidden noise vanish by centering, including after the profile correction when independence is taken conditionally on the original observed signs and the cubature variables.

Put \(T^p_{ij}=\langle e_i,D'_p e_j\rangle\), and \(\Delta^p_{ij}=(\omega_{ij}-1)T^p_{ij}\) on relevant edges and zero on all others. Only high-high entries require correction. In the nonobserved noise covariance use \(I+\sigma^{-3}\sum_p V_p\Delta^p\), with symmetric signs transformed by its positive square root. The ordinary covariance remains \(I\) after averaging because the observed \(V_p\) are centered. Their covariance is the identity, so the added third term is exactly \(\sigma^3\sigma^{-3}\Delta^p=\Delta^p\). Mixed physical terms vanish by independence of the nonobserved sign draw conditional on the observed signs, and centering of the \(u_i\). If one or both other indices are observed the desired correction is zero and the noise contribution vanishes by centering or parity. The case of a pure-low unobserved coordinate has zero row and column in every \(\Delta^p\), so this coordinate is unchanged by the covariance square root. The absolute row-sum bound can be made below \(1/2\) after fixing \(\varepsilon,\gamma\) and the corrected lift degree by taking the profile precision sufficiently high. Thus the power series for the square root keeps the outcome bounds uniform. The admissible inflation of the observed means has first order in \(\varepsilon\), while \(1/r-1=O(\varepsilon^2)\), making the order of choices consistent.

The sum of the high error terms is controlled by the original heat kernel tail plus an exponential tail with two polynomial losses, one for the block supremum and one for the channel domination. The low kernel approximates the actual reached one. The low-high connections introduced by deleting the redundant low rows have uncorrected profile inner product one, since their high endpoints were adjacent to some old core index in the fixed enlarged graph. No uniform degree on the replacement low basis is needed. The operators on channels are diagonal heat values times fixed positive semidefinite motions. Their commutation and spectral cutoffs follow as in [S](../dcet2/lead_spectral.md), including the constant channel and the zero action on unused directions. For the ray version use the increasing integer powers of the same quotient motion from [AS](../dcet2/audit_spectral.md). That construction does not claim a uniform jump bound on the entire unbounded ray.


## 2. The exact test for the small-enlargement effect step

Write \(\mathcal F\) for the algebra of bounded real finite-propagation operators on the graph. Products and adjoints stay in \(\mathcal F\). Let \(\mathcal R_0\) be the unital star subalgebra consisting of operators preserving \(Q\mathcal H\) along with their adjoints, and acting on it as real continuous functions of the tuple \(A=(A_p)\) under the identification by \(Q\). Let \(\mathcal I_0\) consist of those with zero restriction. It is a two-sided star ideal. Take norm closures and complexify to get a unital \(C^*\)-algebra \(\mathcal R\) and a closed ideal \(\mathcal I\). The ideal still kills \(Q\mathcal H\). Every commutator of \(\mathcal R_0\) is in \(\mathcal I_0\), so \(\mathcal R/\mathcal I\) is commutative. For the joint spectrum \(K_{\rm loc}\) of the images of \(D_p\) there, each polynomial relation of the observed tuple vanishes on \(K_{\rm loc}\). Also \(F(M)\subset K_{\rm loc}\), since the ideal kills the represented range and the joint spectrum on it is \(F(M)\) by full support and the presence of the unit. The set \(K_{\rm loc}\) is independent of the chosen symmetric finite-propagation lifts, since their differences belong to \(\mathcal I_0\).

For \(a=(a_0,\ldots,a_b)\in\mathbb R^{b+1}\) put
\[
       A(a)=a_0 I+\sum_p a_p A_p,\qquad
       D(a)=a_0 I+\sum_p a_p D_p ,
\]
and use the one-sided lifting norm
\[
       \ell_Q(a)=\inf\{\|S\|: S\in\mathcal F,\quad S Q=Q A(a)\}.
\]
There is no symmetry requirement on \(S\).

**Theorem LA1.** The following conditions are equivalent.

1. For every \(\gamma>0\) there exist positive finite-propagation effects summing to the identity, with outcomes in \((1+\gamma)C\), whose compressed tuple in the form of (L2) acts **exactly** on the represented range, \(D'_p Q=Q A_p\).
2. \(K_{\rm loc}\subset C\).
3. \(\ell_Q(a)=\|A(a)\|\) for every real affine tuple \(a\).

When these hold all conclusions of L follow with its other stated assumptions. The criterion uses neither a polynomial description of the measured image nor any bound on its full real algebraic locus. In condition 3 a countable dense list of \(a\)'s suffices by the triangle inequality and the fixed bounded lifts.

**Proof.** The quotient norm of \(D(a)\) equals \(\ell_Q(a)\). One direction follows since the quotient norm is approximated by subtracting elements of the dense ideal \(\mathcal I_0\), taking self-adjoint real parts for this real self-adjoint element. Conversely let \(S\) be any one-sided lift. For \(W=D(a)-S\) we have \(WQ=0\), hence \(W^*W\in\mathcal I_0\) even if \(W\notin\mathcal R_0\). For each \(\eta>0\),
\[
         D(a)^*D(a)\preceq (1+\eta)\|S\|^2 I+
                                  (1+1/\eta) W^*W .
\]
Both sides are in \(\mathcal R\), and operator order passes to its quotient. Therefore the quotient norm is at most \(\|S\|\) by letting \(\eta\) decrease to zero. The same argument applies to each real polynomial in a single self-adjoint lift in place of \(D(a)\), using its corresponding one-sided restriction.

Consequently condition 3 says precisely that the supremum norm of every affine function on \(K_{\rm loc}\) is its supremum norm on \(C\). The equivalence with condition 2 follows by separation, adding a constant to make the affine functional nonnegative on both compact sets when necessary. In condition 1, each of the real self-adjoint operators \(D'_p\) is a lift and its difference from \(D_p\) lies in \(\mathcal I_0\). For every affine \(a\), the corresponding operator lies between the minimum and maximum values on \((1+\gamma)C\) times the identity, by summing the positive effects. Passing to the quotient and letting \(\gamma\) tend to zero proves 2 without needing individual effects to belong to \(\mathcal R_0\).

Under 2 run L Section 2 in \(\mathcal R/\mathcal I\), using polynomials in the tuple only to approximate the continuous barycentric weights on \(K_{\rm loc}\). There is no need for these polynomial functions to generate the whole larger quotient. The residual of small quotient norm can again be replaced by a small-norm real self-adjoint finite-propagation representative by subtracting an element of \(\mathcal I_0\). This is the only change in obtaining (L2) with strict signed reserves. The remaining probability and geometry arguments are unchanged. \(\square\)

Two immediate sufficient conditions are useful.

* If the finite-propagation lifts satisfy the joint affine upper and lower bounds of \(C\) in operator order, condition 3 follows by taking \(S=D(a)\). In particular, although such bounds alone do not imply an effect representation of the **given tuple** in general, they suffice for an exact action-preserving replacement on the same graph.
* If \(QQ^*\) has finite propagation then \(QQ^* D(a) QQ^*\) is a lift of norm \(\|A(a)\|\), proving 3. Uniformly bounded propagation of this projection was unnecessary in L and is unnecessary also in the next test.


## 3. An intrinsic local conditioning estimate

Write \(\chi_{x,j}\) for cut to the radius-\(j\) graph ball about \(x\), \(e_x\) for the coordinate unit vector, and \(R_D\ge1\) for a common integer propagation bound on the \(D_p\). For \(k\ge1\) and \(g\in\mathcal H\), set
\[
         m_{x,k}(g)=\inf\{\|v\|_2:
              \operatorname{supp}v\subset B_{R_D k}(x),\quad Q^*v=g\} .
\]
An empty feasible set gives infinity. These are just finite Gram problems when the indicated \(g\) belongs to the local span. Define \(c_k\) to be the supremum of \(m_{x,k}(g)\) over \(x\) and unit vectors in \(\operatorname{ran}(Q^*\chi_{x,R_D k})\), using zero for empty unit spheres. This is the supremum of the reciprocals of the smallest positive singular values of the synthesis on these balls.

**Corollary LA2.** If \(\liminf_{k\to\infty}c_k^{1/k}\le1\), the box hypothesis can be dropped. It suffices more generally that for each real affine functional \(a\) with \(A(a)\ne0\) there is an unbounded sequence of \(k\) with
\[
         \sup_x m_{x,k}\big(A(a)^kQ^*e_x\big)
                             \le \|A(a)\|^k e^{o(k)}.             \tag{LA1}
\]
A fixed radius factor larger than \(R_D\) in these bounds is harmless when the membership in the local span still holds. These conditions permit growing local condition numbers and do not require the global Gram to be sparse.

**Proof.** The vector \(A(a)^k Q^*e_x\) is represented by \(D(a)^k e_x\) supported on the indicated ball. Its norm is at most \(\|A(a)\|^k\), so the first condition gives (LA1). Choose each minimizing vector as a row of a matrix \(S_k\). Then \(S_k Q=Q A(a)^k\), and
\[
        \|S_k\|\le V_X(R_D k)^{1/2}
                            \sup_x m_{x,k}(A(a)^kQ^*e_x)
\]
by row Cauchy–Schwarz and the uniform bound on the number of balls containing any coordinate. The one-sided estimate of Section 2 for \(D(a)^k\) now gives
\[
               \|\overline{D(a)}\|^k
                \le\|S_k\|\le\|A(a)\|^k e^{o(k)}
\]
along the chosen sequence, since \(X\) has polynomial growth. The bar denotes the image in \(\mathcal R/\mathcal I\) and self-adjointness gives equality of the power norm with the power of the norm. This proves condition 3 there. If \(A(a)=0\), the zero operator is already an exact lift. \(\square\)

The same proof for the single **linear** functions \(a\cdot F\) with \(a\) ranging over the coordinate axes controls a larger centered box \(\prod_p[-\|f_p\|_\infty,\|f_p\|_\infty]\). Arbitrary real affine functions in LA2 are used to recover the actual convex hull. The condition is substantially weaker than a uniform condition number on all candidate Gram matrices, since only one prescribed right side is solved per center. It does not follow from the bound on \(\|D_p\|\) alone by the preceding estimates.

**Example where the original box test fails.** Take a flat Klein bottle with a simple first eigenfunction. On the \(2\pi\)-periodic two-torus use energies \(a^2+10b^2\) for \((a,b)\in\mathbb Z^2\), and quotient by \((\theta,\varphi)\mapsto(-\theta,\varphi+\pi)\). The involution is free and isometric. Its invariant spectral cutoff through one has the unit and only \(f=\sqrt2\cos\theta\). The reached space is the cosine space by the Chebyshev recurrence. Multiplication by \(f\) on its normalized cosine basis is bounded tridiagonal. Thus \(Q\) identifies this space with the half-line and \(QQ^*=I\). The local norm test passes and L applies via LA1 in two coordinates. Yet \(f\) has no nonzero polynomial relation and \(\|D\|=\sqrt2\). For every \(B>\sqrt2\) the original scalar box contains points outside the interval \(C\). The scalar-box requirement is therefore not necessary even on a smooth full-cutoff example.


## 4. Enlarging the admissible body at a given time

Here is a second route that also permits the small-enlargement criterion to fail. Fix a finite orthonormal list \(\phi_1,\ldots,\phi_m\) of nonconstant real reached eigenfunctions starting with the \(b\) observed ones. Write \(b_i(t)=e^{-t\lambda_i}\). Let \(Z\subset\mathbb R^m\) be any finite set satisfying
\[
 \begin{split}
    &1+\sum_{i\le m} b_i(t_0) z_i\phi_i(y)>0
                              &&(z\in Z,\ y\in M),\\
    &1+\sum_{i\le m} b_i(t) z_i z_i'>0
                              &&(z,z'\in Z,\ t_0\le t\le t_1).
 \end{split}                                                       \tag{LA2}
\]
The second condition may instead use the entire ray for the ray version. The first propagates to later times by applying the full ambient heat in the \(y\) variable. All positive margins are uniform by compactness and finiteness, and in the ray case also convergence to one. Write \(\operatorname{pr}Z\) for the projected observed vectors and
\[
                       C_Z=\operatorname{conv}(C\cup\operatorname{pr} Z).
\]

**Theorem LA3.** Assume the first two hypotheses of L and the positive reached kernel minimum. Replace the box condition by \(K_{\rm loc}\subset C_Z\) for a list obeying (LA2). Then all the conclusions of L on the indicated interval or ray follow. There is also a purely numerical sufficient condition without polynomial, quotient or local frame tests. With the Euclidean norm on the observed tuple let
\[
       R_*=\left(\sum_{p\le b}\|D_p\|^2\right)^{1/2},
         \qquad F_*=\max_{y\in M}|F(y)|,\quad
         \lambda_*=\min_{p\le b}\lambda_p .
\]
It suffices that
\[
                  e^{-t_0\lambda_*}\max(R_*^2,R_* F_*)<1 .      \tag{LA3}
\]
Thus an arbitrary bounded lift with the given graph and single-energy conditions supplies every dimension \(n>\rho\) on a sufficiently late ray, with commuting positive semidefinite steps and the logarithmic endpoint option in L. At an early time a more selective test is to check (LA2) only for corners of a box containing the joint spectrum, or for points needed in addition to \(C\). The auxiliary unobserved coordinates of \(Z\) may be used to satisfy these conditions but are not required.

For (LA3), simply take \(m=b\) and use all box corners \(z_p=\pm\|D_p\|\). Their Euclidean norms equal \(R_*\) and the box contains \(K_{\rm loc}\). Both estimates in (LA2) follow immediately from Cauchy–Schwarz. No size restriction is imposed at very late times since the reached heat kernel converges uniformly to one by spectral summability. We prove the general assertion next.

## 5. A rare-outcome law for the early-time transfer

**Proof of LA3.** Work with \(\varepsilon>0\) small, \(c_0,\alpha_0,\sigma_0\) the parameters of L Section 3 before any alteration. We use the common sign in \(\alpha_0\). Choose a small probability \(\eta>0\), for now depending on \(\varepsilon\). On a main event of probability \(1-\eta\) take \(\alpha=(1-\eta)^{-1/3}\alpha_0\). On the remaining event take \(\alpha=0\) and one of the rare vectors \(z^+=(1+c\varepsilon)z,\ z\in Z\) with any fixed positive conditional weights. Here \(c>0\) is small, say \(c=1/10\). The main event uses both signs of \(\alpha_0\) equally. Set \(r=\mathbb E\alpha^2,\ \sigma^2=1-r\). Then \(\mathbb E\alpha^3=1\), and \(1-r=O(\varepsilon^2)\) if \(\eta\le\varepsilon^2\). The largest value of \(\alpha\) is \(1+\varepsilon/\sqrt2+O(\varepsilon^2)\).

Use a vector \(U^0\in\mathbb R^m\) independent of the cubature point \(Y\), with \(U^0=z^+\) on the corresponding rare outcome. Choose its remaining law on the main event conditional on each value of \(\alpha\) to meet
\[
        \mathbb E U^0=0,\quad
        \mathbb E(\alpha^2 U^0)=0,\quad
        \mathbb E U^0(U^0)^\top=\sigma^2 I_m,\quad
        \mathbb E (U^0)^{\otimes3}=0 .                          \tag{LA4}
\]
Here is an exact construction, allowing sets \(Z\) without sign symmetry. At \(\eta=0\), use independent coordinates \(\sigma_0 V_i\), with each \(V_i^2\) equal to \(0,1,3\) with probabilities \(1/3,1/2,1/6\), and fair signs. This has all the displayed moments. Its probabilities on the five-point product grid are strictly positive. At each of the two main \(\alpha\)-values the map from these probabilities to the moments through degree three, including the constant, is onto as a linear map because a polynomial of degree at most three vanishing on the grid is zero by successive one-variable interpolation. Therefore small changes of all nonconstant moments, keeping the total mass fixed, are possible with positive probabilities. Choose the two conditional first moments by solving the two equations in (LA4). Their determinant is nonzero since the squared main \(\alpha\)-values are distinct. Choose the two conditional second and third moments equal to each other, compensating exactly for the rare contribution. These changes tend to zero as \(\eta\downarrow0\) with \(\varepsilon\) fixed. Take one sufficiently small positive \(\eta\), preserving positive probability also at the zero grid vector with the largest \(\alpha\). Main noise values remain \(O_m(\varepsilon)\). Nothing requires a uniform lower bound on these probabilities as the prescribed \(t_0\) changes. If \(Z\) is empty, use L directly.

The convex mean construction of L now extends to every point of \((1+\gamma) C_Z/r\) for sufficiently small \(\gamma>0\), say \(\gamma=c\varepsilon/4\) after decreasing \(\varepsilon\). Indeed the event with largest \(\alpha\) and \(U^0=0\) permits localized densities with means filling the desired enlargement of \(C\), and the normalized indicators of the rare states give the observed projections of \(z^+\). The factor \((1+\gamma)/r\) is strictly below \(1+c\varepsilon\). Taking convex combinations gives the assertion. Use a finite list of localized continuous densities on \(M\) and include their integrals and products against the observed letters in all cubatures. The same density choices apply to all clusters because all low coordinates are pure. The normalized indicator weights are bounded constants independent of the final energy cutoff.

Apply Section 2 with \(C_Z\) in place of \(C\) to obtain a finite-propagation positive effect correction with outcomes \(a_l\in(1+\gamma) C_Z\). Its proof uses only the quotient containment and the positive inner radius. Denote by \(W_l\) the corresponding nonnegative weights of mean one, with
\[
             \mathbb E[(\alpha f_p(Y)+U_p^0)W_l]=a_{l,p}/r.
\]
Place the fixed \(m\)-tuple inside the actual low prefix, selecting an orthonormal basis extending it. For all active nonconstant coordinates let \(u_i,v_i,H_l\) denote the data of Section 1. Set \(U_i=U_i^0\) for \(i\le m\). On all remaining coordinates take
\[
 U_{\rm rem}=\sigma\left(I+\sigma^{-4}
                  \sum_{p\le b} U_p^0\,\Delta^p_{\rm rem}\right)^{1/2}\xi ,
\]
where \(\xi\) consists of independent symmetric signs. All required correction entries have both indices high, so this includes the additional nonobserved low elements with zero correction. After choosing \(\varepsilon,\eta,\gamma\) and the fixed finite list of effects, take the profile precision sufficiently high that the perturbation has absolute row sum below \(1/2\) on every outcome. This is possible since the \(U_p^0\)'s are bounded independently of the growing energy prefix, and the old high-high graph has bounded degree. Thus \(|U_i|\le2\sigma\) on this remaining list.

Use the conditional labels
\[
                B_i=\alpha u_i(Y)+
                   \sqrt r\left(\sum_l\sqrt{W_l}H_l^{1/2}\omega_l\right)_i+U_i
\]
with independent centered sign vectors \(\omega_l\) as in L. They are centered, and \(\mathbb E U U^\top=\sigma^2 I\) by \(\mathbb E U_p^0=0\). This verifies orthonormality since the physical and hidden covariances sum to \(rI\). The three physical factors give the correct smooth triple, and two hidden terms paired with the observed variable give exactly the corrected-lift hidden term by the displayed weight identity. A single hidden factor always averages to zero. The two-physical one-noise terms vanish by \(\mathbb E(\alpha^2 U_i)=0\), using conditional centering on the remaining coordinates. A single physical factor times two noises has zero mean by centering of \(u_i\) and independence of \(Y\) from the noises. Finally in the pure noise terms involving an observed index the required additional moment is
\[
 \mathbb E(U_p^0 U_i U_j)
    =\sigma^2 \sigma^{-4}\sum_q
             \mathbb E(U_p^0 U_q^0)\Delta^q_{ij}
    =\Delta^p_{ij}
\]
on the remaining list. With two or three indices in the original \(m\)-tuple it vanishes by conditional centering and (LA4). Thus the full required third identity holds even after adding rare outcomes.


## 6. The kernels, including mixed pairs of outcomes

Finish the preceding construction by checking the entry signs before fixing the spectral threshold \(R\). On two main outcomes the constant and pure low part of the conditional density are a perturbation of the reached heat density bounded by
\[
              O_m(\varepsilon)\sum_i e^{-t_0\lambda_i}
                                \|\phi_i\|_\infty^2
                    +\sum_{\lambda_i>R}e^{-t_0\lambda_i}\|\phi_i\|_\infty^2 .
\]
All sums on the right use only the original physical space. On a main and a rare outcome the first \(m\) terms give the first line of (LA2), with error \(O_{m,Z}(\varepsilon)\). On two rare outcomes those terms give its second line with the same order of error. Every additional low coordinate on a rare outcome has magnitude at most \(2\sigma\) since \(\alpha=0\), all low coordinates are pure and the last signs there have zero perturbation. Therefore the tail of the additional low contributions in either mixed case is at most \(O_{m,Z}(\varepsilon)\) by absolute heat summability. These estimates are uniform in all the indicated times and all choices of clusters, including when individual cubatures differ. Fix \(\varepsilon\) sufficiently small compared with the three strictly positive margins. As in L, all high amplitudes have polynomial bounds in \(R,1+\lambda_i\), possibly multiplied by large constants depending on the chosen rare probabilities. The latter are fixed before \(R\). Thus the high contribution divided by the mean entry is uniformly small by the exponential tail. The remaining mass, cutoff and propagation calculations in L and S are unchanged. For the ray one uses [AS](../dcet2/audit_spectral.md) with its increasing powers on the mean and core channels, whose additional exponential entry cost is absorbed by sufficiently large \(R\). This proves LA3. \(\square\)

An equivalent direct use of this argument is to start with any bounded finite-propagation lifts admitting a finite effect decomposition with outcomes in the **interior** of \(C_Z\), even without testing \(K_{\rm loc}\). Conversely LA1 applied with \(C_Z\) characterizes the possibility of making such replacements in all arbitrarily small enlargements of \(C_Z\).

## 7. What the local norm hypothesis does and does not force

The regularity of the given smooth record by itself does not compel a particular bad extension to satisfy the small-enlargement criterion. For a concrete example use again the Klein-bottle cosine record in Section 3. Write \(J\) for its real tridiagonal multiplication on the normalized cosine basis \(e_n,\ n\ge0\). Its off-diagonal entries are \(1\) between 0 and 1 and \(1/\sqrt2\) thereafter. The following construction shows the difference between clipping in the algebra of a single lift and changing a lift by *any* local annihilator.

Enlarge the half-line by a second parallel copy with unit rungs, assign the old energies to both copies, take \(Qv=(v,0)\) in this basis and
\[
                              D=J\oplus cI,\qquad c>\sqrt2 .
\]
A polynomial \(p(D)\) agreeing with \(J\) on the represented first copy must have \(p(x)=x\) throughout the whole interval of spectral values and hence as a polynomial. It cannot shrink the second component even if its degree is arbitrarily large. The same applies to any polynomial decomposition into effects on this single lift, since the resulting operator is a polynomial. The allowed local annihilator \(0\oplus cI\) does remove it. Thus the relation ideal inside the polynomials of a given tuple can be too small even in a particularly simple geometry. This example satisfies LA1, and the failure of the original box test has no bearing on the existence of the stochastic model.

Finally the hypothesis of a polynomial count of **all** coordinates of bounded energy is convenient for L's proof, not a requirement merely for bounding a tail at one address. In the finite active list of size \(D_R\) the norm of a hidden sign term is at most \(C\sqrt{D_R}\) per coordinate, even if the total multiplicity at its energy is much larger. For the high **relative** entry bound it therefore suffices to use the maximum over active energies times \(D_R\), rather than summing over the entire enlarged spectrum. In particular the conclusions of L and LA3 still hold if the number of supplied rows of energies \(\le R\) is merely finite for each \(R\) and has logarithm \(o(R)\) on an unbounded sequence. Indeed along that sequence the number of active slots and the domination losses in S are fixed powers of the core count. The displacement coefficient in the anchored placement is independent of the core count, while its eventual local occupancy only needs to be finite for the selected \(R\). The mass-balance estimate uses normalization by the actual core size and the uniform polynomial volume of the graph, so the fixed constants there are unchanged. The supremum bound on an individual physical part uses only its own energy by elliptic regularity. On a compact time interval the new high relative correction is therefore bounded by
\[
     C(1+|{\rm core}|)^C
                    \sup_{\lambda>R}(1+\lambda)^C e^{-t_0\lambda}
                    = e^{-t_0R+o(R)} .
\]
The ray variant replaces the exponential by \(e^{-t(\lambda-c_*)}\) for a fixed \(c_*\) as in AS, which gives the same conclusion at large \(R\). No such row-count weakening for an infinite low core is asserted.
