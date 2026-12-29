# An exact spectral-tail test for four insertions below the time rank

**Theorem FTS.** Let \(Y\) be a closed connected smooth manifold with probability volume, and \(V\) its complete finite Laplace band through \(\Lambda\), including nonconstants. Fix a finite list of heat times of rational rank \(r\) and a positive integer \(n<r\). Use the common mixed protocol of [FM](five_mixed_lower.md) with bounded observed representatives and an identification of the **entire** corresponding atomic cutoff for each prescribed step, at any fixed spacing \(a>0\).

Choose a real orthonormal eigenbasis \(1,f_1,\ldots,f_m\) for the band. For each distinct energy define
\[
             w_\lambda^2=
                \sum_{p,q=1}^m\|\Pi_\lambda(f_p f_q)\|_2^2 .
\]
Let \(w_j^*\) be the nonincreasing rearrangement of the nonnegative square roots \(w_\lambda\), omitting zero entries, padded by zeros in the finite case. Then a common reversible bounded-jump comparison through four observations on an \(a\)-separated subset of \(\mathbb R^n\) exists **if and only if**
\[
                w_j^*\le C\exp(-c j^{1/n})
              \quad(j\ge1),\qquad c>0,\quad C<\infty .            \tag{T1}
\]

The condition is basis independent. The same ordered-pair sum is the squared Hilbert–Schmidt norm of the projected product map on the tensor square of the centered band. It can be read from the stationary words, even at one time, as a scalar spectral measure away from multiplier zero. No correspondence to microscopic sites is used.

The sufficient direction holds in every positive integer dimension \(n\) satisfying (T1), with no restriction on the time rank. In fact it realizes every time in any prescribed compact interval of positive times, on all of \(a\mathbb Z^n\), by commuting positive semidefinite steps with common support, a uniform probability floor and all nearest-neighbor pairs. Conversely a common comparison for infinitely many distinct times with a uniform jump bound also forces (T1) in every finite dimension. Thus the condition is exact for a compact interval of positive times. A common model need not satisfy a semigroup law on hidden channels.

## 1. Necessity and intrinsic meaning

For the four-letter data at a single base time \(t_0>0\), use outer gaps \(t_0\), place \(f_p,f_q\) in the first two slots and \(f_q,f_p\) in the last two, and divide by \(e^{-2t_0\lambda(f_p)}\). The resulting value for central gap \(k t_0\), \(k\ge1\), is
\[
                  \langle f_pf_q,K_{t_0}^k(f_p f_q)\rangle .
\]
Summing over ordered pairs gives all positive moments of \(\sum_\lambda w_\lambda^2\delta_{e^{-t_0\lambda}}\), determining the measure on \((0,1]\) by ordinary polynomial approximation. An unidentified atom at zero has no effect on (T1). One may choose the eigenbasis from the measured band operator, with arbitrary orthonormal choices inside multiplicity spaces.

Apply the pair Gram construction in [FM, Section 2](five_mixed_lower.md) to all products \(f_p f_q\), using the same mixed central gaps. It gives a common isometry on the orthogonal sum of the spans of \(\Pi_\lambda(f_p f_q)\), with \(P_tU=UK_t\) and \(U^*(g_p g_q)=f_p f_q\). Indeed mixed Gram entries include all pairs of products by removing the two outer eigenvalues. Equality on positive propagations determines the unpropagated compression by injectivity. Each product therefore admits a truncation \(U^*\mathbf1_{B_R}g_p g_q\in E_R\) with error \(O(e^{-c'R})\) by the stationary gap and bounded representatives. A single complete nontrivial cutoff yields the required gap.

Euclidean packing gives \(|B_{2R}|=O(R^n)\). For \(n<r\), Section 3 of FM gives an entire union of at most \(C'R^n\) energy levels supporting \(E_R\). The argument only needs \(r\) independent times. In the infinite-time case use \(J>\dim E_{R+1}\) distinct single times directly on any \(v\in E_R\), and use exponential interpolation and the common jump bound to reach the same conclusion. Removing the same at most \(C'R^n\) levels from all products therefore leaves
\[
                   \sum_{j>C'R^n}(w_j^*)^2\le C''e^{-2c'R}.
\]
Choosing \(R\) a sufficiently small multiple of \(j^{1/n}\), rounded down, proves (T1), changing constants for small \(j\). The same proof uses only \(L^{4+\varepsilon}\) control of each probe and \(\sup\sigma(P_{t'}|_{1^\perp})<1\) for one step, together with the measured eigenprobe identities, if completeness is not assumed.

## 2. Low channels and cell masses

Assume (T1), fix \(0<t_0\le t_1<\infty\), and write \(b_i(t)=e^{-t\lambda_i}\) for the multipliers of a real Laplace eigenbasis \(1,\phi_i\) extending the observed list. Set \(\beta=e^{-t_1\Lambda}\), and let \(c_*>0\) be the minimum of the heat density over the compact space-time range. The sum \(\sum_i b_i(t_0)\|\phi_i\|_\infty^2\) is finite.

Take the mean motion \(B\) of [FE, Section 2](five_max.md) on cells \(\mathbb Z^n\), choosing its parameter small enough that \(\|B|_{1^\perp}\|<\beta\). It has \(\pi_x=\pi_0 \rho^{\|x\|_\infty}\), \(0<\rho<1\), a uniform positive floor \(b_*>0\) on the allowed entries of both \(B\) and its symmetric counting matrix, and loops and all sup-distance-one edges. Write \(\pi_x^{-1/2}=\pi_0^{-1/2} e^{\gamma\|x\|_\infty}\).

List the cells by increasing sup norm, breaking ties arbitrarily. Give each cell \(L\) energy slots, and assign the positive high \(w_\lambda\) in nonincreasing order to these slots, proceeding through the cells. Here high means above an auxiliary energy cutoff \(E>\Lambda\), to be increased later. Within each slot reserve \(D=m(m+1)/2\) real labels, padding with zeros as coefficients as necessary. The actual multiplicity needed is at most \(D\), since it is just the dimension of the span of the projected unordered pairs at that energy. Thus every cell has the same number \(D L\) of labels. The \(j\)-th high energy in this ordering occupies a cell of radius at most \(C_n(1+(j/L)^{1/n})\), by the size of the preceding sup-norm boxes.

Fix \(L\) so large that \(\gamma C_n/L^{1/n}<c/2\). Since the high rearrangement is bounded by the full rearrangement, uniformly over \(E\) the assigned values satisfy
\[
                  w_\lambda/\sqrt{\pi_x}\le C_1 e^{-c j^{1/n}/2}.
\]
At any fixed rank \(j\) the high rearranged value tends to zero as \(E\) increases, by square summability of all \(w_\lambda\). Taking the supremum first over a finite prefix and then the tail proves
\[
           \sup_{\text{assigned }(x,\lambda)}
                             w_\lambda/\sqrt{\pi_x}=o(1)
                               \qquad(E\longrightarrow\infty).   \tag{T2}
\]
All choices up to this point are independent of the final cutoff. In the finite-support case unused labels may all be left inactive.

## 3. Conditional moments

Let the low list include all nonconstant modes through \(E\). Choose one positive finite cubature on \(Y\) for all products of up to three low modes. Use the low labels \(Y_i\) of [FE, (FE15)](five_max.md), with independent symmetric signs for unobserved low auxiliaries, the same three-point observed auxiliaries and common sign. Choose their parameter \(\epsilon>0\) in advance with \(12\epsilon\sum b_i(t_0)\|\phi_i\|_\infty^2<c_*/4\). Then \(1,Y_i\) are orthonormal and their third moments agree exactly with those of the smooth modes. The coefficient \(\sigma>0\) of the independent auxiliary in (FE15) is independent of \(E\).

Choose a real orthonormal basis \(\psi_{x,a}\) of the projected pair span in each assigned energy slot, indexing its members by the corresponding labels \(a\) in cell \(x\). For a missing slot or a padded coordinate use zero coefficients. For \(1\le p\le q\le m\), define
\[
              d_{pq,x,a}=
                    \langle f_p f_q,\psi_{x,a}\rangle/\sqrt{\pi_x}.
\]
Independently of the low law take \(D L\) independent symmetric signs \(C_a\). At cell \(x\) tilt the product law by the density
\[
                1+\sigma^{-2}\sum_{p\le q,a}
                                    d_{pq,x,a}T_{pq}C_a ,
                                                                  \tag{T3}
\]
where \(T_{pq}\) are the centered orthonormal auxiliary pair variables of FE. This density lies in \([1/2,3/2]\) by (T2) for large \(E\), since the number of terms is fixed. It has mean one, preserves the complete low law, and leaves all \(C_a\)'s centered, mutually orthonormal and orthogonal to the low labels. Indeed first auxiliary moments against \(T_{pq}\) and all third moments of the independent signs vanish. Also
\[
                         \mathbb E_x Y_pY_q C_a=d_{pq,x,a},
\]
since the only surviving low term contains the two auxiliary factors. The conditional probabilities \(\nu_x\) have a common positive floor for the fixed cutoff.

## 4. One family of steps

Use site probabilities \(\pi_x\nu_x(z)\). On cell means take \(B\), on each low coefficient take \(b_i(t)B\), and on the normalized extra label coefficients \(\sqrt{\pi_x}\mathbb E_x C_a G\) take the diagonal multiplier \(e^{-t\lambda(x,a)}\) of the assigned energy or zero if unused. Act by zero on the orthogonal complement. This defines commuting self-adjoint positive semidefinite steps \(P_t\) fixing the unit.

On a permitted cell pair \(x,y\), divide a transition entry by \(B_{xy}\nu_y(z')\). The result is
\[
       1+\sum_{i\ {\rm low}} b_i(t)Y_i(z)Y_i(z')+
       \mathbf1_{\{x=y\}}\,B_{xx}^{-1}
                      \sum_{a\ {\rm active}} e^{-t\lambda(x,a)}C_a(z)C_a(z').
\]
The first terms approximate the positive smooth heat density to error less than \(c_*/2\) uniformly in time for large \(E\), by the choice of \(\epsilon\) and the summable tail at \(t_0\). The last term is bounded by \(D L e^{-t_0 E}/b_*\). Fix one sufficiently large \(E\). Every allowed transition is positive with a common floor, there are no other entries, and the complementary spectrum is strictly below the complete observed cutoff for every \(t\). The equal finite numbers of outcomes in all cells allow exactly the lattice placement of FE Section 8.

Map the low modes to \(Y_i\), the unit to the unit, and \(\psi_{x,a}\) to \(\mathbf1_{\{{\rm cell}=x\}} C_a/\sqrt{\pi_x}\). This is an isometry on the span containing the entire band and every pair product, and intertwines all the steps on its domain. The computed low and high pair coefficients imply
\[
                  (Uf_p)(Uf_q)-U(f_p f_q)\ \in\
                                      \bigcap_{t\in[t_0,t_1]}\ker P_t.
\]
A nonempty mixed central gap kills this defect. Pairing the two propagated outer products gives the four-insertion word. Shorter words follow by unit padding. This proves FTS. \(\square\)

In particular no bound \(n\ge r\) holds for **every** smooth source at order four. Finite pair spectra already permit a line for a whole compact time interval. The generic lower bound of FM specifically uses the failure of (T1).
