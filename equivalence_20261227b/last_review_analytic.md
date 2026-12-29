# Review of LAH and L6, with a third family of independent translates

**Verdict.** [LAH](last_analytic.md) and its uses in [L6](last_six.md) pass the analytic and parity checks. The nonanalyticity test concerns the original harmonic law, and the heat argument recovers analyticity in precisely the fixed round analytic structure. Neither the second smoothing time nor a nonzero odd slice in (L66) can evade the argument.

**Theorem L6-T.** On a probability-one subset of the [NO](next_octaves.md) law, make the product choice of [LD](last_density.md). For every finite list of positive times of rational rank \(r\ge1\), every comparison through **six** with the hypotheses of L6, and every site \(o\),
\[
                         \lim_{D\to\infty}
                    \frac{|B_D(o)|}{D^{3r}}=+\infty .            \tag{AT1}
\]
In particular six or seven insertions require at least \(3r+1\) separated bounded-jump Euclidean coordinates, hence at least seven at rank two. No existence claim at this dimension is made. The additional probability-one event is independent of the clocks. The result retains the five-insertion upper comparison and the eight-insertion exponential obstruction.

The extra translation comes from the sector \(\mathcal O_1\otimes\mathcal F_2\). Initially its second factor can supply only three directions. To generate arbitrarily many inputs we use first-factor odd products \(f\phi_j\) at fixed positive even lines \(\phi_j\). A quantitative test involving low-degree polynomials of the **output** energy avoids a need for good condition numbers of the unfiltered products on narrow windows.

## 1. The analytic and order-six audit

For the nowhere-analytic assertion take the countably many pairs \(p,e\) of LAH. The real part of \(((p+\mathrm i e)\cdot\omega)^{B^2}\) is an admissible even polynomial. Its norm is at most one, its restriction to the selected great circle is \(\cos(B^2 t)\), and its \(B\)-th derivative there at zero has absolute value \(B^{2B}\). Conditioning on every other block simply translates the linear functional. The projected-ball ratio costs \(O(B^2e^{8\log^2 B})\). Thus at each fixed pair and integer \(C\), the bad probabilities are at most \(\exp(-B\log B+O_C(B)+O(\log^2 B))\). The derivative evaluation is continuous separately at each finite order on the fixed space of NO. Borel–Cantelli and countable intersection apply. Analyticity on a round open patch would imply the one-variable derivative bounds at one of the selected points, giving a contradiction. No independence of derivatives or choice of a random chart is involved.

The sign of the positive Laplacian product rule gives \(2\langle df,du\rangle_{g_0}=\rho(\lambda f u+fLu-L(fu))\). In a round stereographic chart \(g_0=s\,g_{\rm e}\) the recovered coefficient is \(s\rho=2\nabla_{\rm e}f\cdot\nabla_{\rm e}u/b\). There are no first-order terms when the surface Laplacian is written \(-\Delta_{\rm e}=s\rho L\). The denominator uses only \(V_0\), including the first heat derivatives. Regularity of this coefficient yields regularity of the original density since \(s\) is positive and real analytic.

For (LAH5) the time split bounds the zeroth and first spatial orders uniformly over \(l\), with a slightly enlarged \(H\) for the \(l+1\) component. For the reciprocal in (LAH6) each internal Leibniz split gains \(1/A\). For the two gradients the \(i\)-th derivative uses weight \(\delta^{i+1}\) and the factorial \((i+1)!/(i+2)^3\le i!/(i+1)^2\). Only a single gradient can carry the as yet unknown order \(k+1\). This is why (LAH7) needs just one term proportional to \([V_0]_{k+1}\). In the gradient estimate for \(D^k V_l\) the source weight is \(\delta^{k+2}\), exactly the total weight required by the product. For \(j<k\) the factorial quotient after canceling \(j!\) is at most one and the weight sum is \(O(k+1)\), canceled by the radius factor. At \(j=k\) the coefficient of \(z_0\) uses
\[
                  \frac{(k+1)!(l+1)!}{(k+1)(k+l+1)!}\le1 .
\]
All constants in this last coefficient precede the choice of the small interior radius parameter. Absorption first at \(l=0\) is legal since all fixed-order seminorms are finite on the compactly contained disk. No supremum of the unknown order over the tower has to be finite in advance. The resulting factorial bounds give the Taylor remainder estimate on smaller round disks. The quotient formula then forces a nonempty analytic patch if the gradient pairing is nonzero anywhere.

For one real letter with finitely many critical points, the forward gradient flow of the round metric has a subsequence approaching a critical point by the bounded time integral of \(|df|^2\). The function \(u\) is constant along every trajectory and hence has finite image. Connectedness suffices. Near the round metric the three normalized eigenfunctions are individually \(C^2\)-close to suitably rotated linear coordinates. The gradient is bounded away from zero outside the two polar caps and the Hessian is definite on each cap. They therefore have the required finite critical sets. Complex heat vectors split into real and imaginary parts.

In L6 the six-insertion isometry is on the full propagated triple space. The central multiplication identity with one propagation acts initially only on pair inputs. In particular (L64) follows from the full parity identity \(\Pi_{\mathcal E_1} M_f=M_f\Pi_{\mathcal O_1}\). In (L66) every partial inner product against a second-factor eigenfunction preserves first-factor heat range and oddness. Its product with \(f\) is the entire corresponding multiplied slice. Thus LAH makes this slice constant and odd, hence zero. The same argument works with the second factor restricted to the finite triple. The common time may be taken to be the lesser of two positive times. The cancellations of the smallest heat times use only smooth injectivity. At eight, evaluation in the spectator variable after its positive heat is a bounded functional on the preimage. The two single-letter conclusions therefore imply the product test for \(f\otimes h\). The initial three independent column images and the intersection bound one give the claimed exponential recurrence. None of these arguments requires commutation on the hidden space.

## 2. Polynomial tests on narrow odd windows

Fix \(k\ge1\). Use the first \(k\) positive even lines on a single random sphere, with normalized real eigenfunctions \(\phi_j\), energies \(\mu_j\) and the first odd \(f\) of energy \(\lambda\). Use the unnormalized weight \(\rho\,d\sigma\) in this section. Normalization at the end only changes fixed nonzero factors. Put
\[
                A_j=\langle df,d\phi_j\rangle_{\rho g_0},
                  \qquad (L_\rho-\lambda-\mu_j)(f\phi_j)=-2 A_j .
                                                               \tag{AT2}
\]
The functions \(A_j/\rho\) are linearly independent. A relation makes a linear combination of the \(\phi_j\)'s constant on the gradient trajectories of \(f\), hence constant by Section 1. Orthogonality to the constant and to one another forces zero coefficients.

For dyadic \(B\) let \(W=B^{3/2}\), \(m=\lceil100\log B\rceil\), and take the grid of centers \(E=B^2+5iW\) for integers \(i\ge1\) with \(E+2W\le2B^2\). Use the \(m\) Chebyshev roots \(x_l=\cos((2l-1)\pi/(2m))\) on \([-1,1]\) and their cardinal polynomials \(p_l\) of degree \(<m\). Take a smooth \(0\le\psi_m\le1\) equal to one on \([-1,1]\), zero outside \([-1-m^{-2},1+m^{-2}]\), by rescaling a fixed smooth transition. Set \(\Psi_l=p_l\psi_m\).

Every fixed \(C^a\) norm of \(\Psi_l\) is bounded by a fixed power of \(m\), uniformly in \(l\). One verification uses
\[
          p_l(x)=\frac{T_m(x)-T_m(x_l)}
                              {(x-x_l)T_m'(x_l)} .
\]
Here \(T_m\) is the Chebyshev polynomial, \(|T_m'(x_l)|\ge m\), and \(|T_m|\le C\) on the enlarged interval by the hyperbolic cosine formula. The Markov polynomial inequality there bounds each fixed derivative by \(C_a m^{2a}\), and the divided difference is the integral of the derivative on the connecting segment.

Define the column map, in fixed round \(L^2\) output coordinates,
\[
       Z_\rho(c)=B^2 \sum_{l=1}^m\sum_{j=1}^k
              c_{lj}\,\Psi_l\big((L_\rho-E)/W\big)(f\phi_j).
                                                               \tag{AT3}
\]
The domain is real Euclidean of dimension \(n=mk\). The measurable assertion below is independent of all eigenfunction signs.

**Lemma AT.** Almost surely, for each fixed \(k\), at all sufficiently large dyadic \(B\) and every indicated grid center,
\[
                    \sigma_{\min}(Z_\rho)
                           \ge \varepsilon_B B^{-6},\qquad
                        \varepsilon_B=e^{-8\log^2 B}.            \tag{AT4}
\]

We prove this on a small neighborhood of any density with the relevant simple low lines. Work first in a slightly larger neighborhood where their gaps and normalized derivatives of every needed fixed order are uniformly controlled and signs can be continued. The uniform smooth bounds of the support of NO are used throughout. By (AT2), there are \(k\) points, distinct modulo antipodes, at which the evaluation matrix of the \(A_j/\rho\) has full rank. Choose small patches about them and shrink the neighborhood of densities. There is a fixed \(c_0>0\) such that for each real unit vector \(v\in\mathbb R^k\), one of the patches has
\[
                   \left|\sum_j v_j A_j/\rho\right|\ge c_0
                         \quad\text{everywhere on that patch} .  \tag{AT5}
\]
The same holds on its antipode by oddness. This follows by the least singular value at the centers and uniform continuity. The patches can be taken inside uniform local coordinates with a smooth phase of unit gradient for each background in the neighborhood, as in [NO, (NO6)](next_octaves.md). Here \(m^C\) denotes a fixed power with constants allowed to depend on the neighborhood and \(k\).

Condition on all blocks except that at \(B\). Write \(\rho_0\) for the center of the remaining ball and assume it belongs to the larger neighborhood with the above margins. It suffices to consider such centers when testing outcomes in the original smaller neighborhood, since the norm of the whole varying block tends to zero in the fixed topology. All estimates within the conditional ball below hold uniformly.

## 3. Proof of Lemma AT

Fix a real unit coefficient vector \(c\), and choose \(l_0\) with \(\|c_{l_0,\cdot}\|\ge m^{-1/2}\). Choose the patch of (AT5) for its normalized row at \(\rho_0\). There is a subspace \(H\) of dimension \(m^2\) of the even polynomial block for which, for every \(h\in H\),
\[
 \begin{split}
   \|h\|_\infty&\le C m^C\|h\|_2,\\
   \|(L_{\rho_0}-E-Wx_{l_0})((A_j/\rho_0) h)\|_2
                           &\le C Bm^C\|h\|_2 ,\\
   \left\|\left(\sum_j c_{l_0 j} A_j/\rho_0\right)h\right\|_2
                           &\ge c_1 m^{-1/2}\|h\|_2 .
 \end{split}                                                     \tag{AT6}
\]
Coefficients in these formulas are at the center. To construct \(H\), place \(m^2\) disjoint equal coordinate disks of radius \(c'/m\) within the patch. In each use a rescaled smooth bump of \(L^2\) size comparable to one times \(\cos(\sqrt{E+Wx_{l_0}}\,\phi)\) with the common unit-gradient phase \(\phi\). Add its antipodal reflection. The resulting vectors have norms uniformly bounded below by one integration by parts of the double-frequency term, which costs \(O(m^C/B)\). Their supports are disjoint. The energy errors after any of the smooth amplitudes in (AT6) are \(O(Bm^C)\) by the product rule and the phase identity. For each fixed \(s\) the \(H^s\) norms are \(O_s(B^s m^{C_s})\). Projection to the even polynomials of degree at most \(B^2\) changes these vectors in \(H^2\) by \(O(B^{4-s}m^{C_s})\) by the round eigenvalues. Taking fixed \(s\) sufficiently large makes even the operator error from all \(m^2\) vectors negligible. This proves (AT6), including the last estimate by (AT5) and the small projection error.

We use the following finite-difference formula for \(\rho,\rho'=\rho+h\) in the conditional ball with \(h\in H\):
\[
   Z_{\rho'}(c)-Z_\rho(c)
        =\mathcal D_c h +O_{L^2}\!\left(B^{-1/2}m^C\|h\|_2\right),
       \qquad
   \mathcal D_c h=
      \frac{2B^2}{E+Wx_{l_0}}
                    \left(\sum_j c_{l_0j} A_j/\rho_0\right) h .   \tag{AT7}
\]
The principal operator is fixed on all parallel slices of the conditional ball.

For verification, write (AT3) by (AT2) as a sum of \(-2c_{lj} q_{lj,\rho}((L_\rho-E)/W) A_j\), where
\[
          q_{lj,\rho}(x)=
              \frac{B^2\Psi_l(x)}{E+Wx-\lambda-\mu_j}
\]
is defined as zero off the cutoff support. The denominator there is comparable to \(B^2\). These smooth functions have all fixed derivative bounds \(O(m^C)\), hence also \(\int |t\widehat q(t)|\,dt=O(m^C)\) by integration by parts. Changes of the two low energies cost \(O(m^C B^{-2}\|h\|_\infty)\) in the multiplier sup norm. For a fixed such multiplier the difference of the two spectral operators on \(a\in H^2\) has round norm at most
\[
             C m^C W^{-1}\|h\|_\infty\|L_\rho a\|_2 .
\]
This follows by the group integral of (NO4) with \(W\) as window width, using equivalence of the weighted norms.

The variations of each fixed simple low eigenfunction in \(H^2\) are \(O(\|h\|_2)\), by subtracting the two eigenvalue equations, pairing with the original line, and using the uniform gap and normalization, as in [NG, (NG8)](next_review_gevery.md). Thus the change of \(\langle df,d\phi_j\rangle_{g_0}\) in \(H^1\) is \(O(\|h\|_2)\) by the uniform \(C^2\) bounds. Its contribution after the multiplier costs \(O(B^{-1}m^C\|h\|_2)\) by the energy form. The explicit reciprocal-density change gives \(-(A_j/\rho_0)h\) at the center to within \(O(B^C\varepsilon_B\|h\|_2)\) in \(L^2\). Indeed the whole conditional ball varies in each fixed \(C^s\) norm by \(O_s(B^{C_s}\varepsilon_B)\) and the same holds for the fixed simple low modes by elliptic estimates. Replacing the spectral operator on this new term by its central version costs at most \(O(B^C\varepsilon_B\|h\|_2)\) by the preceding group estimate and the degree cut. All polynomial losses multiplying \(\varepsilon_B\) here are negligible.

Finally by (AT6) and the derivative bound on \(q\), its spectral action on \((A_j/\rho_0) h\) differs from \(q(x_{l_0})(A_j/\rho_0)h\) by \(O(m^C B/W)\|h\|_2\). At \(x_{l_0}\) the cardinal factor is exactly \(\mathbf1_{\{l=l_0\}}\), and dropping the two low energies in the denominator costs \(O(B^{-2})\). Summing polynomially many terms in \(m\) proves (AT7).

Let \(J\) project in the fixed round output space off the entire range of \(Z_{\rho_0}\). Impose on \(H\) the at most \(n\) linear conditions \(\mathcal D_c h\perp\operatorname{ran} Z_{\rho_0}\), retaining a space of dimension \(d'\ge m^2-n\). On every parallel slice of this subspace the map \(\rho\mapsto J Z_\rho(c)\) expands distances by at least \(c_2/\sqrt m\) by (AT6)–(AT7). Put \(\gamma_B=\varepsilon_B B^{-6}\). On each slice the subset where \(\|JZ_\rho(c)\|\le2\gamma_B\) therefore has diameter at most \(C\sqrt m\,\gamma_B\). It is contained in a ball of that radius in the slice. Projecting the original ball to the perpendicular space and using the successive unit-ball volume ratios from NO bounds its conditional probability by
\[
       \left(C\sqrt m\, B^2\,\gamma_B/\varepsilon_B\right)^{d'}
                           \le (C\sqrt m\,B^{-4})^{m^2-n} .      \tag{AT8}
\]
The ambient dimension is \(O(B^4)\). This bound uses only the Euclidean volume estimate in the changing slice.

The projection \(J\) is common to all \(c\). Crucially \(\|JZ_\rho\|\le B^{C_3}\varepsilon_B\) uniformly in the full conditional ball. This follows from \(JZ_{\rho_0}=0\), the degree-cut bound \(\|\rho-\rho_0\|_\infty\lesssim B^2\varepsilon_B\), the fixed low-mode estimates and the group estimate above, or by applying that estimate directly to (AT3). Consequently an ordinary \(B^{-C_3-7}\)-net of the real unit sphere in \(\mathbb R^n\) suffices. Its size is \(\exp(O(n\log B))\), whereas (AT8) has negative log of order \(m^2\log B\). For fixed \(k\) the union over the net and all grid centers is summable in dyadic \(B\). The projection onto the complement of the central range removes any dependence on the size of the original high coefficients. In particular the net need not have exponentially fine resolution.

These bounds apply for each fixed conditional center to the volume of the original measurable event of small singular value. There is no measurable selection requirement on the packet directions. By the simple-prefix assertion of NO, countably many of the local neighborhoods suffice up to a null set, and one intersects the probability-one events over the positive integers \(k\). Borel–Cantelli gives (AT4). Changing to probability volume changes the bounds by fixed model constants only. This proves the lemma. \(\square\)

## 4. Initial rank in the odd-by-finite sector

Fix a sample satisfying Lemma AT for every \(k\), LAH and the hypotheses of LD. Let \(\mathscr R_Z(D)\) be the projected row space of [L6](last_six.md), and abbreviate tensor products of parity or triple sectors by juxtaposition. Let \(h\) be the first odd eigenfunction of the second sphere. For each fixed \(k\) use the smooth inputs
\[
                       v_j=\phi_j\otimes h,\qquad 1\le j\le k .
\]
They belong to \(\mathcal H_2\). Each \(Uv_j\) has an exponentially small stationary \(L^2\) tail in the ball radius. Indeed \(f^2\otimes h=(f\otimes h)(f\otimes 1)\) has nonzero projection on every such line, with all occupied sum energies distinct. For any one listed step with target multiplier \(b_j>0\) and pair coefficient \(a_j\ne0\), apply
\[
                \frac{z}{a_j b_j}\big(1-(z-b_j)^2/4\big)^l
\]
to the corresponding bounded atomic pair. The zero constant term gives precisely the transported smooth polynomial. Its error relative to \(Uv_j\) is exponentially small in \(l\) by isolation of the target multiplier within the smooth pair spectrum. The sup norm costs at most \(C_j e^{C_j l}\) by Markov contraction and the coefficient sum. The stationary mass tail is exponentially small by the lazy gapped step. Taking \(l\) a sufficiently small positive multiple of \(D\) proves the assertion simultaneously on the fixed finite list.

For the observed letter \(f\otimes1\) write \(g\) for its representative and set
\[
     y_j=\Pi_{\mathcal O_1\mathcal F_2}
                   U^*\mathbf1_{B_D(o)}M_g Uv_j.
\]
By (L63) these vectors in \(\mathscr R_{\mathcal O_1\mathcal F_2}(D)\) approximate \(f\phi_j\otimes h\) to error \(C_k e^{-c_kD}\). Here (L63) applies on \(\mathcal H_2\) and gives a vector in the **full triple space**. In particular the odd first-factor result is not compressed to the first triple. Take \(r\) independent times \(t_i\) from the list. Let
\[
       J_D=\binom{D+r}{r},\qquad s_\alpha=\sum_i\alpha_i t_i,
                \quad \alpha\in\mathbb N_0^r,\quad |\alpha|\le D .
\]
For every sufficiently large integer \(D\), the \(kJ_D\) translates \(K_{s_\alpha}y_j\) are linearly independent. It suffices to prove real independence. Suppose a dependence exists. Take the partial inner product with \(h\) in the second factor and write \(y'_j\) for the resulting first-factor vectors. They approximate \(f\phi_j\) with the same tolerance. Absorbing the nonzero factors \(e^{-s_\alpha\lambda_h}\) into the coefficients gives
\[
       \sum_j b_j(L_1)y'_j=0,\qquad
       b_j(\lambda)=\sum_\alpha d_{j\alpha} e^{-s_\alpha\lambda},
                                                            \tag{AT9}
\]
where \(b=(b_j)\) is not identically zero by rational independence. Use the unit vector \(u(\lambda)=b(\lambda)/|b(\lambda)|\) wherever it is defined.

Choose dyadic \(B\in[D^{8(r+1)},2D^{8(r+1)})\) and \(m,W\) as in Section 2. On an interval free of the common zeros, the numerator of the \(a\)-th derivative of each component of \(u\), with denominator \((\sum b_j^2)^{a+1/2}\), is a polynomial of total degree at most \((2a+1)D\) in the \(r\) exponentials. This follows by induction, since differentiation preserves polynomial degree and each derivative increases numerator degree by at most \(2D\). A nonzero such expression has at most \(\binom{(2a+1)D+r}{r}-1\) real zeros by Rolle induction on distinct real exponentials. Count the common zeros using one nonzero component of \(b\), then all nontrivial derivative numerators for \(a=m+1\). There are \(O_{k,r}((mD)^r)=o(B^{1/4})\) exceptional points. Thus one grid center \(E\) has the whole interval \([E-B^{7/4},E+B^{7/4}]\) inside \([B^2,2B^2]\) and free of exceptions. Indeed there are \(\asymp B^{1/2}\) centers spaced by \(5B^{3/2}\), and each exception or endpoint eliminates at most \(O(B^{1/4})\) of them.

Each \(u_j^{(m)}\) is monotone on the selected interval, including the case of a constant derivative. On its central half
\[
                    |u_j^{(m)}|\le (4m/B^{7/4})^m .
\]
At a given point take the forward or backward difference of order \(m\) with step \(B^{7/4}/(2m)\) on the side where the derivative has the same sign and at least its current magnitude. Its iterated integral is bounded below by the step to power \(m\) times that magnitude. Its absolute value is at most \(2^m\) since \(|u_j|\le1\). Hence on \(|x|\le2\) the Taylor polynomial \(P_j(x)\) of degree \(m-1\) about zero of \(u_j(E+Wx)\) has error at most
\[
             (8eW/B^{7/4})^m\le e^{-20\log^2 B}                 \tag{AT10}
\]
for all large \(B\). This high-order bound is needed because a first-variation estimate would leave a polynomial error, larger than the packet lower bound.

Take \(c_{lj}=P_j(x_l)\). Its Euclidean norm is at least \(1/2\) by (AT10) and \(|u|=1\). The exact relation (AT9), divided energy by energy by \(|b|\) on this window, gives \(\sum_j \psi_m u_j\, y'_j=0\) in spectral calculus, where \(\psi_m\) uses \((L_1-E)/W\) and the \(u_j\) use \(L_1\). Replacing \(y'_j\) by \(f\phi_j\) costs \(O_k(e^{-c_k D})\), since the scalar multipliers are bounded. Replacing the directions by the \(P_j\)'s costs \(O_k(e^{-20\log^2 B})\). The Chebyshev interpolation identity therefore gives
\[
           \|Z_\rho(c)\|_2
                \le C_k B^2\big(e^{-c_k D}+e^{-20\log^2 B}\big).
\]
This contradicts (AT4), since \(B\) is a fixed power of \(D\) up to bounded factors. Smooth normalization has only fixed costs. Thus for every fixed \(k\), eventually at every \(D\),
\[
                \dim\mathscr R_{\mathcal O_1\mathcal F_2}(2D)
                                      \ge k J_D .                \tag{AT11}
\]

## 5. Two further transfers and the projection between them

On any ball with finite rows, adjoint (L62) on \(\mathcal E_1\mathcal F_2\subset\mathcal H_2\) for the letter \(f\otimes1\). The identity
\[
 \Pi_{\mathcal E_1\mathcal F_2} M_{f\otimes1}
             =M_{f\otimes1}\Pi_{\mathcal O_1\mathcal F_2}
\]
gives
\[
        M_{f\otimes1} K_t\mathscr R_{\mathcal O_1\mathcal F_2}(2D)
                     \subset\mathscr R_{\mathcal E_1\mathcal F_2}(2D+1).
\]
As in (L66), a nonzero vector on the left cannot be a positive-time heat vector. In fact for any nonzero input on the right of \(K_t\), one of the three partial coefficients in the second triple gives a nonzero odd first-factor heat vector. Its product with \(f\) cannot belong to any positive heat range by LAH. This also proves injectivity of the displayed map. Consequently the \(J_D\) translates of its image form a direct sum, by canceling the smallest time successively in a putative dependence. Therefore
\[
          \dim\mathscr R_{\mathcal E_1\mathcal F_2}(3D+1)
                                      \ge k J_D^2 .
\]
Now use **only dimension** in enlarging the spectator sector. The orthogonal projection onto \(\mathcal E_1\mathcal F_2\) maps \(\mathscr R_{\mathcal E_1\mathcal O_2}(3D+1)\) onto \(\mathscr R_{\mathcal E_1\mathcal F_2}(3D+1)\), because both are projections of the same site-row span. Hence the former has dimension at least \(kJ_D^2\). There is no assumed inclusion in the reverse direction between these projected row spaces.

Apply (L62) now on \(\mathcal E_1\mathcal E_2\) with the letter \(1\otimes h\). The parity identity on the second factor gives
\[
        M_{1\otimes h} K_t\mathscr R_{\mathcal E_1\mathcal O_2}(3D+1)
                         \subset\mathscr R_{\mathcal E_1\mathcal E_2}(3D+2).
\]
The same odd-slice argument, this time taking partial inner products against first-factor even eigenfunctions, gives injectivity and a direct sum of \(J_D\) translates. This proves
\[
                 |B_{4D+2}(o)|\ge k\binom{D+r}{r}^{\!3}
                     \qquad(D\text{ sufficiently large for }k).
\]
An infinite ball makes the eventual bound automatic. For finite balls take \(D=\lfloor(R-2)/4\rfloor\) and then let the fixed integer \(k\) be arbitrarily large. This proves (AT1) with no quantitative dependence on a growing prefix of odd or even gaps. The full-probability event was specified before the time list, and the zero count for the actual sums requires no Diophantine lower bound. \(\square\)
