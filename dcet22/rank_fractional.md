# RQ. A sharp four-dimensional obstruction after changing the generator

## 1. Exact result and its scope

On \(\mathbb T^4=\mathbb R^4/(2\pi\mathbb Z)^4\) with normalized Haar probability write \(P=-\sum Q_{ij}\partial_i\partial_j\) for a constant-metric nonnegative Laplacian. Let \(P_0\) project to the constants. We use the same through-five, positive mixed gaps, fixed positive separation, bounded-jump, complete spectral cutoff and unknown unital band identification protocol as [U4+](../dcet2/upper_four.md). The sole change is that the smooth semigroup can have a nonlocal generator.

**Theorem RQ.** For every \(0<\alpha<1\) one can choose \(Q\) arbitrarily close to the identity, any sufficiently small \(\varepsilon>0\), and a real orthogonal \(U\) fixing the constants and all first angular phases, with \(U-I\) having a smooth kernel, such that
\[
              L=U^*P^\alpha U+\varepsilon(I-P_0)
                   =P^\alpha+\varepsilon(I-P_0)+S              \tag{RQ1}
\]
has the following properties.

1. The kernel of \(S\) is smooth and can be arbitrarily small in any prescribed finite collection of smooth norms. The operators \(e^{-tL}\) form a conservative symmetric Markov semigroup with smooth strictly positive densities for all \(t>0\).
2. There is one complete embedding cutoff with the nine functions \(1,\sqrt2\cos\theta_j,\sqrt2\sin\theta_j\), \(1\le j\le4\). All simultaneous moments and the action on this band coincide with those for the unrotated \(P^\alpha+\varepsilon(I-P_0)\).
3. At **every finite time list of rational rank \(r\ge2\)**, the least separation dimension through five is exactly
\[
                                    n_5=r+2 .                   \tag{RQ2}
\]
In particular the two-independent-time value is four. The lower bound allows arbitrary hidden spectra and no commutation on unobserved directions. It gives \(|B_D(o)|\gtrsim D^{r+1}\log D\) along unbounded radii. The upper models have positive semidefinite reversible steps, a common positive transition floor on positive entries, bounded representatives on a full lattice at prescribed spacing, and complete cutoffs.
4. For the unrotated generator the same observation order and cutoff have minimum one. The same \(U\) in (RQ1) can be used for all \(\alpha\) in any fixed interval \([\alpha_0,1)\), \(\alpha_0>0\), with \(Q,\varepsilon\) fixed. The lower bound through five then holds in every such system separately. At \(\alpha=1\) the construction below gives only the upper bound, without a logarithmic excess.

This is a counterexample to extending a universal three-coordinate assertion at rank two from ordinary four-dimensional heat to all smooth conservative semigroups on that same dimension. It does **not** decide the original Laplace–Beltrami question. The increase of the energy counting exponent above two is explicit here. The result gives comparison of generators with identical measured band and arbitrarily close positive-time transitions while all spacings stay fixed.

## 2. A fixed metric and three disjoint Fourier lists

Choose real symmetric \(Q\) with eigenvalues in \((.99,1.01)\), with independent entries linearly independent over \(\mathbb Q\) in a fixed real number field. For example add independent distinct powers \(\theta^j\), \(1\le j\le10\), of the real root of \(X^{11}-2\), in the ten symmetric positions of the identity, times a sufficiently small positive rational. Irreducibility is Eisenstein at two. For \(k,l\in\mathbb Z^4\setminus\{0\}\), \(k\ne\pm l\), \(Q(k)=k^\top Qk\) differs from \(Q(l)\), as equality of every integer coefficient would give \(kk^\top=ll^\top\). Clearing a fixed denominator, their difference is a nonzero algebraic integer divided by that denominator. All other conjugates of the numerator have polynomial growth in \(|k|+|l|\). The nonzero integer norm proves polynomial separation. The same conclusion for \(Q(k)^\alpha+\varepsilon\) follows by the mean value theorem, also uniformly for \(\alpha\in[\alpha_0,1]\).

Use one real cosine \(c_k=\sqrt2\cos(k\cdot\theta)\) and sine per sign pair. Put \(b=c_{e_1}\), where \(e_j\) are the coordinate vectors. Define:
 
* \(A\) consists of \(2e_2\) and all integer tuples with each coordinate at least eight, the first divisible by four.
* \(C\) consists of the sign pairs of \(k+e_1,k-e_1\), \(k\in A\). All pairs are distinct. They have odd first coordinate, and none equals the pair of \(v=e_1+e_2\).
* \(Z\) is a list of reserved high cosine indices with first coordinate \(2\bmod 4\), to be chosen in Section 3. None is a pair frequency of the nine functions.

These three lists are disjoint. For each \(k\in A\),
\[
                 M_b c_k=(c_{k+e_1}+c_{k-e_1})/\sqrt2=:w_k .   \tag{RQ3}
\]
Thus the \(w_k\) are orthonormal. Of all pair frequencies of the nine functions the only one in \(A\) is \(2e_2\), and there is none in \(C\). The vectors \(c_{2e_2}\) and \(c_v\) are linear combinations of observed products, by the double-angle and addition formulas. Sine coordinates will be left fixed.

The \(A\) frequencies on the energy octave \([E,2E]\) for \(Q(k)^\alpha+\varepsilon\) satisfy
\[
        N_E\asymp E^h,\qquad
        \#\{k\in A: Q(k)^\alpha+\varepsilon\in I\}
                \le C E^h(|I|/E+E^{-1/(2\alpha)}),\qquad
                            h=2/\alpha>2,                        \tag{RQ4}
\]
for \(I\subset[E,2E]\). The lower estimate uses a box in the positive orthant of side comparable with \(E^{1/(2\alpha)}\) within the fixed rescaled annular region, with the congruence restriction. For the upper estimate surround all lattice points by disjoint unit cubes. On the relevant region the energy changes by \(O(E^{1-1/(2\alpha)})\) within each cube by the gradient bound. The enlarged interval's volume is \(O(E^h)\) times its relative width by ellipsoid scaling. This proves the bound even on very short intervals.

## 3. Smooth rotations with exact output windows

Use large dyadic frequencies \(B\). In each band reserve \(m_B=\lfloor B^{1/2}/100\rfloor\) disjoint groups indexed by \(j\). Take their first coordinates \(l_j\) congruent to two modulo four in \([B,5B/4]\), separated by at least \(B^{1/2}\), and the three remaining coordinates positive through \(\lfloor B^{1/4}\rfloor\). In each group assign one such tuple \(z(k,j,B)\) to each \(k\in A,\ |k|\le B^{1/8}\). There are at most \(C B^{1/2}\) requests and order \(B^{3/4}\) choices. The union of these assigned tuples is \(Z\). Within one frequency stage the energy ranges of the different groups are disjoint and ordered. Indeed \(Q(l_j,u)=Q_{11}l_j^2+O(B^{5/4})\) and the main terms differ by \(\gtrsim B^{3/2}\). Monotonicity of the positive power preserves the ordering. Only separation in order, not a uniform positive gap, is used below.

Take \(a_B=\eta e^{-10\log^2 B}\), with fixed small \(\eta>0\), and define
\[
      t_k=\sum_{B: B^{1/8}\ge |k|}\sum_{j=1}^{m_B}
                                  a_B c_{z(k,j,B)} .
\]
All sums start beyond the same sufficiently large dyadic threshold. Distinct \(t_k\)'s are mutually orthogonal, and one can take \(\sup_k\|t_k\|<1/4\). Define a real orthogonal rotation \(R\) on each of the mutually orthogonal planes of \(w_k,t_k\), sending
\[
                   w_k\ \longmapsto\
                        (1-\|t_k\|^2)^{1/2} w_k+t_k .
\]
Use the orientation-preserving rotation with positive cosine there, and identity elsewhere. In particular \(R c_v=c_v\). The kernel of \(R-I\) is smooth. In fact every double Fourier coefficient with indices \(k',l'\) is bounded by \(C_N\eta(1+|k'|+|l'|)^{-N}\) for every \(N\). The mixed terms follow from the coefficients of \(t_k\), the \(w_k\)-diagonal corrections from the rapid squared tail, and the \(t_k\)-diagonal corrections from
\((1-\sqrt{1-\|t_k\|^2})/\|t_k\|^2\le1\). The sums include only polynomially many entries per stage. This proves the assertion with constants independent of small \(\eta\).

On the closed span of \(A\) make a second small rotation \(S_A\) sending \(c_{2e_2}\) to its positive unit perturbation with coefficients \(\eta e^{-|k|^{8/3}}\) at all the other \(A\)-indices. That is, the original coefficient is adjusted to the positive square root for normalization. Likewise on the span of \(C,Z,v\) make a rotation \(S_v\) sending \(c_v\) to the corresponding vector with these coefficients on \(C\cup Z\). In each case rotate in the plane of the initial vector and its orthogonal tail, and fix its complement. These two changes from identity have rank two and are \(O(\eta)\) in every fixed smooth kernel norm. Finally set
\[
                                U=S_v R S_A .
\]
All three rotations are identity on the original band. In the smooth spectral coordinates for \(L\), multiplication of a physical smooth function by \(U\) gives its list of unrotated Fourier coefficients. In particular \(U c_{2e_2}=S_A c_{2e_2}\), \(U c_v=S_v c_v\), and every other initial pair basis frequency is unchanged. Hence the pair space contains all \(U^*c_k\) on \(A,C,Z,v\), by distinct energy projections. Because the two input functions are pure cosine sums in spectral coordinates, coincidences with sine energies are harmless.

For the unit sphere of the spectral space on \(A\) through shifted energy \(D^2\) take \(B\) to be the first dyadic number \(\ge D^{C_1}\), with \(C_1\) large enough that \(B^{1/8}\gg D^{1/\alpha}\). Let \(Q_j\) be the measured projection onto the spectral coordinates assigned to group \(j\). Every vector \(v_0\) in this subspace is physically a combination of \(c_k,\ k\in A\), with norm beyond \(B^{1/8}\) bounded by \(C e^{-c B^{1/3}}\|v_0\|\). This follows from the plane formula for \(S_A^*\), since the unrotated input has no frequency there. Formula (RQ3) and the definition of \(R\) now give
\[
          (1-o(1))a_B\|v_0\|\ \le\
             \|Q_j M_b v_0\|\ \le\ (1+o(1))a_B\|v_0\|
              \qquad(1\le j\le m_B).                            \tag{RQ5}
\]
Indeed before \(S_v\) the output is \(a_B\) times the original physical coefficient list restricted through \(B^{1/8}\). The change due to \(S_v\) projected onto that group has norm \(O(e^{-c B^{8/3}})\), since its range is spanned by \(c_v\) and the rapid tail. The true product lies in the pair space. We can make \(m_B\gg D^r\) for any required fixed \(r\) by increasing \(C_1\).

## 4. Positivity and the closed band

All Fourier kernel estimates above persist when either argument is differentiated through any fixed order. Thus \(S=U^*P^\alpha U-P^\alpha\) is smoothing with each fixed norm \(O(\eta)\), by expanding in \(U-I\) and using \(Q(k)^\alpha\le C(1+|k|)^2\). These identities first hold on smooth functions and give equality on the full domain by bounded perturbation and the smoothing invariance of that domain. Also \(S1=0\). Choose \(\eta\) so small that its kernel supremum is at most \(\varepsilon/2\). Then
\[
                      L=P^\alpha+\varepsilon I-J,
       \qquad J=\varepsilon P_0-S
\]
with \(J\) a smooth nonnegative kernel bounded below by \(\varepsilon/2\).

For clarity \(e^{-tP^\alpha}\) is Markov. The scalar identity \(x^\alpha=c_\alpha\int_0^\infty(1-e^{-ux})u^{-1-\alpha}\,du\) follows by scaling, with positive finite normalization. Truncate the integral to a compact subinterval of \((0,\infty)\). The exponential of the negative truncated generator is a convex mixture of products of ordinary flat heat kernels by the exponential series. Passage to the full integral by the spectral theorem gives a positive contraction fixing the unit. Its kernel is smooth by Fourier decay for \(t>0\). The bounded perturbation expansion in \(J\) now has nonnegative summands. Its one-insertion term alone bounds the kernel below by \(e^{-\varepsilon t}t\varepsilon/2\), using constant preservation on both sides. The complete kernel is smooth by the conjugation formula and polynomial decay of differentiated eigenfunctions times exponential damping. This argument works unchanged for \(\alpha=1\). The top zero line is simple, and the energy gap between the eight first phases and the subsequent modes is strict by \(Q\) near the identity.

In the unrotated system all products needed through any one fixed order stay in a finite Fourier prefix. Enlarge this prefix until the truncated kernels for the given finite list are uniformly positive by their uniform tail bounds. Positive cubature for all pairwise products of the prefix basis makes the sampled basis orthonormal and the sampled kernels stochastic with exactly that action, hence positive semidefinite. Products needed in the words agree by finite Fourier support. Label the finite set on a separated line. This proves the unrotated assertion.


## 5. The supercubic lower bound

Let \(q\to\infty\) run through convergent denominators for the ratio of two independent listed times and put \(D=q^2\). Choose
\[
           \alpha/2<\beta_-<\beta_+<\min(3\alpha/4,1/2).
                                                                    \tag{RQ6}
\]
This interval exists exactly because we are on the subquadratic power side of ordinary heat here. Take geometric energy octaves of fixed large ratio \(A_0\) between \(D^{\beta_-}\) and \(D^{\beta_+}\). For each octave choose \(k=\lfloor cD\rfloor\) distinct \(A\)-energies by uniform stride in their ordered list, possible by (RQ4). Their normalized logarithmic gap products satisfy
\[
         \sum_{l\ne i}\log^+\frac E{|\lambda_i-\lambda_l|}
                     \le C k
\]
by integrating (RQ4) after the stride as in [U44](../dcet2/upper_four.md). The normalized minimum gap is inverse polynomial. The coefficients of \(U c_{2e_2}\) on these energies cost at most \(\exp(C E^{4/(3\alpha)})=\exp(o(D))\) in reciprocal size, uniformly by (RQ6).

On an octave of scale \(E\) use times of size \(T=D/E\). One has \(T\gg q\) and \(E\ll q\). For the independent pair \(\tau,\tau\xi\), take the second coefficient from \(0,\ldots,\lfloor q/4\rfloor\), and first coefficients positive so the times fall in a fixed comparable range \([c_0T,C_0 T]\). Sorting in units of \(\tau\), the residues of the second multiples are at circular distance at least \(c/q\), by the error \(<1/q^2\) from the convergent of denominator \(q\). Indeed a difference of second coefficients at most \(q/4\) has distance at least \(1/q\) for the rational multiple, losing at most \(1/(4q)\). Thus a list of \(\asymp Tq\) times at gaps \(\gtrsim1/q\) is available. Uniform stride to \(k\) selected times gives gaps \(\gtrsim T/k\), since \(Tq\gg D\).

The deleted-minor estimate of [JI](../equivalence_20261227b/five_joint_filters.md) therefore gives minimal singular value at least \(e^{-CD}\) on the corresponding \(k\)-by-\(k\) exponential matrix with unweighted rows, with constant independent of the octave and its ratio. Impose the first \(\lfloor k/2\rfloor\) ordinary vanishing moment conditions on the coefficients in each group. Cross-octave values of the resulting exponential sums are bounded by \(O(\sqrt k)e^{-c A_0D}\) in the higher energy direction and by
\[
          O(\sqrt k)\,(C D/A_0)^{\lfloor k/2\rfloor}/\lfloor k/2\rfloor!
\]
in the other direction, by the Taylor remainder on the positive axis. Taking the fixed \(A_0\) sufficiently large defeats the inverse cost and the polynomial number of columns and tests. See [AK, Section 5](../dcet21/audit_rk.md). Restoring the nonzero row weights loses only \(e^{o(D)}\) once. We obtain a subspace \(W_D\) of dimension at least \(cD\log D\), on the spectral \(A\) space, of genuine combinations of propagated \(c_{2e_2}\). Every unit vector has a representation of coefficient one-norm \(\le e^{C D}\), and tail above energy \(D^2-1\) of size \(\le e^{-cD^2}\).

Now let \(V\) be the reached isometry of an arbitrary discrete comparison, with \(\widehat b\) its measured letter and \(\chi_R\) the support-ball projection about a fixed site. Each element of the unit sphere of \(V W_D\) has sup norm \(\le e^{C'D}\), because a positive composition applied to the actual bounded pair products gives the corresponding lift exactly. The upper cutoff gap gives an exponential stationary tail by lazifying one step. Thus, with \(d_0=\lceil C_3D\rceil\) for fixed sufficiently large \(C_3\),
\[
                  Y=V^*\chi_{d_0} M_{\widehat b} V|_{W_D}
\]
approximates \(M_b|_{W_D}\) in operator norm to error \(\le e^{-c'd_0}\). Here the true products belong to the pair space, as verified above. By (RQ5), every window on this \(Y\) still has least singular value at least \(a_B/2\) and norm at most \(2a_B\), since \(\log B=O_r(\log D)\).

Take all \(\binom{d_0+r}{r}\) distinct times using at most \(d_0\) copies of an independent sublist of length \(r\), including time zero as a linear test. The translates of these columns lie in \(V^*\ell^2(B_{2d_0})\). A linear dependence gives an exponential polynomial with coefficients in \(W_D\) annihilated by the corresponding energy projections of \(Y\) when evaluated at each energy. The zero count is less than the number of rates. The variation of unit directions on any ordered finite set of nonzero samples is bounded by \(\pi\) times that count bound, by scalar Gaussian testing and Rolle induction. There are \(\gg d_0^r\) disjoint ordered windows, so one avoids zeros and has variation less than \(1/8\). Telescoping against the spectral tail projections on that window bounds the image of the first unit direction by \(2a_B/8<a_B/2\), impossible. This is the [U48](../dcet2/upper_four.md) argument. Thus
\[
              |B_{2d_0}(o)|\ge
                  (\dim W_D)\binom{d_0+r}{r}
                           \gtrsim D^{r+1}\log D .
\]
The observed closed band was fixed before the choice of any lists. Separated packing excludes every \(n\le r+1\).

## 6. A general upper criterion by a radial fold

We give the upper argument in a reusable form. Assume the following data of the smooth comparison, beyond a nonnegative generator with compact resolvent and a finite complete band on a compact probability space.

* The count through shifted energy \(R\) and eigenfunction sup norms are polynomially bounded. The heat has continuous kernel with a positive minimum at every fixed positive time.
* For the high-high matrix of each observed multiplication, entries coupling shifted energies differing by a factor at least two are \(O_N(\max(1+\lambda_i,1+\lambda_j)^{-N})\) for every \(N\). Observed-by-observed products have tails with the same rapid decay in energy.
* In the full real eigenbasis in order of increasing energy, the coefficients of each product of observed functions satisfy
\[
                    |z_i|\le C e^{-c i^{2/3}} .                 \tag{RQ7}
\]

Under these assumptions there is a dimension-\((r+2)\) model through five observations at every prescribed finite rank-\(r\) list, \(r\ge2\). This criterion allows full dense high-high multipliers, and does not require linear or quadratic spectral growth.

Use the overlapping primary masks, complementary high multipliers and low-high prescribed vectors \(z_{pi}\) of [MD, Section 2](../equivalence_20261227b/mixed_device.md) and [FE, Sections 2–3](../equivalence_20261227b/five_max.md). Keep all modes through a large auxiliary shifted cutoff \(R\) and use all higher coordinates. The first two assumptions give precisely those estimates. In particular separated high blocks have Hilbert–Schmidt norm \(O_N(R^{-N})\), and all \(z_{pi}\) have Hilbert norm \(O_N(R^{-N})\). For observed \(i\) one has \(z_{pi}=V_0\Pi_H(f_pf_i)\) with a diagonal bounded mask. By geometric averaging with (RQ7), in the newly restarted high indexing,
\[
               \|\mathbf1_{j\ge b}z_{pi}\|
                            \le C_N R^{-N} e^{-c' b^{2/3}}.       \tag{RQ8}
\]
For unobserved low \(i\), only rapid decay in \(R\) is needed.

Take \(h\ge1\) with spectral count \(O((1+E)^h)\) and let \(q\le C R^h\) bound the number of prescribed low-high vectors. Then \(\lambda_j\ge c(R+j^{1/h})\) on the restarted high index. The radial lemma of [MD](../equivalence_20261227b/mixed_device_radial.md) applies with \(p_l=\epsilon \exp(-\gamma l^{1/h})\) for positive indices and \(p_0=1\) in place of the square-root exponent. For clarity, in its proof the sequence is positive nonincreasing and square summable as required in (D3)–(D6). The only exponent-sensitive bound thereafter is
\[
        \log\delta_m^{-1}\le
           2\gamma(L_j+1)^{1/h}+2\log(L_j+1)+O_\epsilon(1),
       \qquad m\le L_j=B_0 q+(B_0+1)j .
\]
Here \(L_j^{1/h}\le C(R+j^{1/h})\). Choosing \(\gamma\) small after the fixed \(B_0\), then \(\epsilon\) small, makes the (D9) and (D12) estimates valid with \(R+j^{1/h}\) in the exponent and yields the same invertible terminal diagonal \(F\) uniformly near the identity. The finite terminal alphabet and its effects are those of MD2. In choosing the isometry \(O\) for these effects, use the lifts of \(F^{-1}z_{pi}\) for **unobserved** low \(i\) as the initial list, followed by all the high basis vectors. Thus their images are supported through \(Cq\) and the image of the \(j\)-th high basis vector through \(B_0(q+j)\). The adjacent elimination at shared depth \(m\) in MD3–4 applies with precisely the displayed lengths. The constant \(B_0\) depends only on the number of effects and fixed multiplicities, so is chosen before the radial parameters. This gives a high isometry \(\mathcal Q\) with terminal map \(OF\), the bounded local multiplier tuple and small symmetric high motions on raw indices \((u,m,\ell_r,\ldots,\ell_2)\) of bounded multiplicity. Here \(u\) can be the original row before recentering. All edge displacements are bounded and \(0\le\ell_j\le m\). An input \(j\) contributes to a slot only if \(u,m\le C(q+j)\), by column support and the one-step row changes.

For \(i\) observed prescribe \(d_{pi}=\mathcal Q z_{pi}\) in the extra coordinates. Every such slot has norm at most \(C_N R^{-N}\exp(-c'(\max(u,m)-Cq)_+^{2/3})\), by (RQ8) and the isometry. For all other low \(i\) use only the terminal rows \(d_{pi}=J_{\rm term} OF^{-1} z_{pi}\), with \(J_{\rm term}\) the inclusion. They are supported in \(u\le C q,\ m=0\), and still satisfy \(\mathcal Q^*d_{pi}=z_{pi}\). These two choices suffice by [CW3](../dcet21/cubic_weights.md). Only the product of two observed letters is needed before a further propagation. All other low-high tests occur solely in the final compression.

Divide all raw coordinates by a sufficiently large fixed multiple of \(1+q\) and take floors. Apply [UF](../dcet2/upper_tensor.md) with \(h=2,k=3\) to the divided indices \((u,m)\). Retain the \(r-1\) divided angular coordinates. To control placement of the latter, the following detail is necessary. The full displacement bound for the angular radius is proportional to \(\ell=\ell_r\), since the remaining angular indices are at most \(\ell\). The radial lemma (D12) gives an additional factor \(\exp(-c(R+j^{1/h})\ell)\) on the unrotated angular evaluation at input \(j\) for \(\ell>0\). For the rotated slot take a unit-norm functional on those inputs and use the same bound by Cauchy–Schwarz, together with (RQ8). Thus the combined decay is
\[
              C_N R^{-N}
                   e^{-c'[(\max(u,m)-Cq)_+^{2/3}+\ell]} .
\]
After UF a further fixed grouping and a translation away from the root give jumps through neighboring cells, polynomial slot counts per cell, and inverse square-root mass cost absorbed by the displayed decay by increasing the fixed grouping. The heat norm estimate and finite-alphabet conditional law of MD7 now give the positive realization including the full required cutoffs. The final adjoint products implement the original list. This proves the upper criterion.

## 7. Verifying the upper hypotheses

For (RQ1) the eigenbasis is obtained from the trigonometric one by \(U^*\) and is uniformly bounded. The count is \(O((1+E)^{2/\alpha})\). Every original letter is a finite trigonometric polynomial. In spectral coordinates its multiplier differs from the original finite-shift matrix by a smoothing operator, since \(U-I\) has a smooth kernel. Thus comparable-shift restrictions and rapid separated-energy bounds hold. Products of the fixed band in these coordinates have the finite support and the two explicit rapid tails computed in Section 3. Since the index of a frequency is \(O((1+|k|)^4)\), the tail \(\exp(-|k|^{8/3})\) gives (RQ7). This verifies all upper hypotheses and completes RQ. \(\square\)
