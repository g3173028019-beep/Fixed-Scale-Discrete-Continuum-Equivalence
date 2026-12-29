# A complete scalar band can defeat every finite five-insertion test on a line

## 1. Statement

**Theorem F5d.** Let a closed connected smooth Riemannian manifold have a simple first positive Laplace eigenvalue \(\lambda\), with normalized real eigenfunction \(f\) on probability volume. For every fixed \(\tau>0\), put \(K=e^{-\tau\Delta}\), \(b=e^{-\tau\lambda}\), and choose the complete band through \(\lambda\). Fix \(a>0\).

There is a sequence of reversible positive semidefinite stationary models on the **whole** lattice \(a\mathbb Z\) with a common finite jump bound, all nearest-neighbor pairs communicating, and a common positive lower bound on nonzero transition probabilities. Each has a bounded mean-zero normalized eigenprobe \(g\) of eigenvalue \(b\), and the entire spectral subspace through the cutoff \([b,1]\) is exactly \(\operatorname{span}\{1,g\}\). The complementary spectral tops are bounded uniformly strictly below \(b\). All strictly positive integer gap words through five insertions converge to the smooth data. The probes have uniformly bounded fourth moments.

In fact, keeping the same smooth target through four, one can prescribe an arbitrary real symmetric array \(T_{ij}\), \(i,j\ge1\), in place of the smooth fifth data reduced by the two outer eigenvalue factors. Thus one can arrange
\[
           \langle P^i g^2,\,g P^j g^2\rangle\ \longrightarrow\
                         T_{ij}\qquad (i,j\ge1).                  \tag{E1}
\]
Choosing \(T_{ij}=\langle K^i f^2, f K^j f^2\rangle\) gives the assertion above.

For the generic metrics of [F5](five_lower.md), \(d\ge2\), no single such line model matches all these words exactly. Hence even with a fixed jump bound and a complete scalar cutoff there need not be a finite list and positive tolerance excluding all candidates. The common amplitude bound in F5b cannot simply be omitted. The stronger complementary bound in F5c is substantive. The proof below varies only the microscopic transition, masses and probe while preserving \(a,\tau\) and the smooth data through four in the limit.

## 2. The reference and the growing segment

We construct a reversible entrywise nonnegative transition \(Q\) with eigenprobe multiplier \(\beta=\sqrt b\), and take \(P=Q^2\). Thus positive semidefiniteness is required only of the final transition. Compare at the original fixed time \(\tau\) throughout.

Use [CF](../dimensions_20261227/curvature_four.md) at time \(\tau/2\). Recall its mean transition \(B_0\) on cells \(j\in\mathbb Z\), with
\[
         0<s\le\beta/32,\quad \rho_0=s^2,\quad p_0=(1-4s)/(1+\rho_0),
         \quad \pi_j=c_0\rho_0^{|j|},\quad c_0=(1-\rho_0)/(1+\rho_0).
\]
At a nonzero cell it moves toward the origin with probability \(p_0\), away with \(p_0\rho_0\), and holds with \(4s\). At 0 it moves each way with probability \(p_0\rho_0\). CF takes \(s=\beta/32\), but its proof works for every smaller fixed \(s>0\). Indeed the nonconstant mean norm bound \(6s<\beta\) persists, the positive entries in symmetric counting coordinates still have lower bound \(s/2\), and one chooses the high truncation only after fixing \(s\).

On the normalized cell functions \(1,A_1,\ldots,A_m\) the channels are \(B_0,\beta B_0,\beta_2 B_0,\ldots,\beta_m B_0\). Here \(m\) is the finite low truncation of CF, \(A_1\) is the scalar probe, and all \(\beta_i\), \(i\ge2\), are strictly below \(\beta\). The additional high block is supported on nonnegative \(j\), has norm below \(\beta\), and the unused part is killed. The values of \(A_1\) have absolute value at most \(2\|f\|_\infty\). Every allowed entry divided by the destination conditional probability and the corresponding \(B_0\)-entry is at least one quarter the minimum smooth heat density at \(\tau/2\), independently of \(s\). The squared reference transition realizes the desired four-insertion data by using even waits in CF.

Fix integers \(N\ge2\) and \(L\ge3\), to be chosen later. Write \(k=-j-N\), so the junction \(k=0\) is far on the negative side of the reference. Keep the conditional labels of CF at \(k\le0\), called the core, with \(Y=A_1\). Use the fixed-size law of Section 4 at \(1\le k\le L\), followed by one outcome per cell for \(k>L\). Compress the channels \(\beta_i B_0\) for \(i\ge2\) to the core, and retain the whole high block there. They remain positive semidefinite and below the desired cutoff.

Fix \(0<h<\beta\). For \(0<\rho<1\), set \(p=(1-h)/(1+\rho)\), \(r=\rho^{-2/9}\). Choose \(\rho\) so that
\[
        \eta=h+2p\sqrt\rho<\beta<h+p/r+p\rho r,\qquad
        c=\frac{\beta}{h+p/r+p\rho r}<1 .
\]
This is possible since \(\eta\) increases from \(h\) to 1, and at its crossing of \(\beta\) the right endpoint is strictly larger by \(r<\rho^{-1/2}\). Take \(\rho\) slightly below that crossing. Fix \(0<\omega<1\) sufficiently small that \(c\omega^2r<\beta\) and \(4c\omega\|f\|_\infty<1/2\). Use amplitudes
\[
       a_k=\begin{cases}1&k\le0,\\ \omega r^k&1\le k\le L,\\ 0&k>L.\end{cases}
\]
These are distinct from the spacing \(a\). The crucial inequalities are
\[
                \rho r^4=\rho^{1/9}<1,\qquad
                \rho r^5=\rho^{-1/9}>1.                        \tag{E2}
\]
We prescribe the \(Y\)-channel \(C\) so that \(C(a_k)_k=\beta(a_k)_k\). Thus \(G(k,z)=a_kY(z)\), set to zero on \(k>L\), will be an exact eigenprobe before scalar normalization.

## 3. Transitions through both ends

Set \(p_e=p(1-\rho r)>0\). The mean channel \(B\) is tridiagonal with the following rows, written in function coordinates. Choose \(s\) and \(\delta>0\) sufficiently small as specified below.

* On \(k\le0\) retain the rows of \(B_0\), including the move from 0 to 1 with probability \(p_0\rho_0\).
* On \(1\le k<L\) move inward to \(k-1\) with probability \(p\), outward to \(k+1\) with \(p\rho\), and hold with \(h\).
* At \(L\) move inward with \(p_e\), outward with \(\delta\), and hold with \(1-p_e-\delta>0\).
* On \(k>L\) move inward with \(p_0\), outward with \(p_0\rho_0\), and hold with \(4s\).

Use unnormalized reversible masses \(w_k=\pi_{-k-N}\) on the core,
\[
 w_1=w_0 p_0\rho_0/p,\qquad
 w_k=w_1\rho^{k-1}\ (1\le k<L),\quad
 w_L=w_{L-1}p\rho/p_e,\quad
 w_{L+j}=w_L(\delta/p_0)\rho_0^{j-1}\ (j\ge1).
\]
Their sum \(W\) equals \(1+O(\rho_0^N)\) uniformly in \(L\). Normalize by \(W\). The common rescaling of core masses leaves all its counting-coordinate actions unchanged.

Use the following \(Y\) channel \(C\) on \(k\le L\). Within the core take \(\beta B_0\) compressed to that region, adding \(p_0\rho_0(\beta-c\omega^2 r)\) at entry \(00\). Across bond \(01\) take \(c\omega\) times the corresponding entries of \(B\). Within \(1,\ldots,L\) take \(cB\) compressed to that segment with the diagonal at \(L\) increased by \(c\delta\). No \(Y\) is used for \(k>L\).

These rows are reversible. At the junction the diagonal change exactly compensates for replacing \(\beta a_1^{\rm old}=\beta\) by \(c\omega a_1=c\omega^2r\) in the outgoing term. At \(k=1\) the incoming term divided by \(a_1\) is \(cp/r\), as it is throughout the interior. The interior eigenvalue is \(c(h+p/r+p\rho r)=\beta\). At \(L\) the eigenvalue is also \(\beta\), using
\[
             1-p_e+p_e/r=h+p/r+p\rho r.                       \tag{E3}
\]
This proves the claimed eigen-equation for \(G\).

### Absolute bounds on the hidden spectrum

On \(1,\ldots,L\) consider the compression of \(B\) with the last holding probability restored to \(1-p_e\). Its norm is at most \(\eta\). Indeed its entrywise action on the positive vector \(v_k=\rho^{-k/2}\) is bounded by \(\eta v\). The first row drops an inward term. In the interior the ratio is \(h+2p\sqrt\rho\), and at the last row it is
\[
        1-p_e(1-\sqrt\rho)<
           1-p(1-\sqrt\rho)^2=\eta
\]
by \(\rho r<\sqrt\rho\). The norm claim follows by the weighted row bound on this finite matrix, which is self-adjoint in its masses. The corresponding compressions of \(B,C\) thus have norms at most \(\eta,c\eta\), respectively.

The exterior \(k>L\) has compressed norm at most \(6s\) in \(B\), by counting-coordinate row sums. In the core both original compressed channels are positive semidefinite. Their Rayleigh quotients on vectors vanishing at the original root \(j=0\) are at most \(6s\) by the same row bound, before the nonnegative diagonal correction of at most \(s^2\) in \(C\). In symmetric counting coordinates the norm cost of the bonds connecting the three regions is at most
\[
             \sqrt{p_0\rho_0 p}+\sqrt{\delta p_0}
                     \le s+\sqrt\delta.
\]
This uses the geometric mean of the opposite entries at a bond, and \(c\omega<1\). Fix \(s,\delta\) small enough that \(\max(6s+s^2,\eta)+s+\sqrt\delta<\beta\), with further smallness allowed in Section 4. Consequently the negative spectrum of each channel is uniformly above \(-\beta\), and the upper Rayleigh bound on the root-vanishing subspace is uniformly below \(\beta\). Each channel therefore has just its indicated simple eigenvalue at or above \(\beta\), namely 1 for \(B\) and \(\beta\) for \(C\). This controls both signs before squaring.

## 4. Two local labels for the fifth words

Take a small \(0<\epsilon<1/2\) such that \(c(1+\epsilon)<1\). In each cell \(1\le k\le L\) take independent symmetric signs \(X,H,\xi_1,\xi_2\). Write \(\xi=(\xi_1,\xi_2)^{\mathsf T}\) and use
\[
   Y=X\sqrt{1+\epsilon H},\qquad
   \gamma=(1/4,1/4)^{\mathsf T},\quad
   S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
   Z=\gamma H+(I-\gamma\gamma^{\mathsf T}+\mu_k Y S)^{1/2}\xi,
                  \qquad |\mu_k|\le1/8 .
\]
The covariance inside the square root is uniformly positive definite and \(|Z_i|\le3\). The sixteen outcomes have fixed probabilities. The labels \(1,Y,Z_1,Z_2\) are orthonormal. The identities
\[
    \mathbb E Y^3=0,\quad \mathbb E Y^2 Z=\epsilon\gamma,\qquad
                   \mathbb E YZZ^{\mathsf T}=\mu_k S             \tag{E4}
\]
follow by symmetry and by conditioning on \(X,H\), using \(Y^2=1+\epsilon H\).

Give \(Z_1,Z_2\) diagonal channels \(u_k,v_k\) in a common small interval \((0,u_*)\), with no communication to other cells in these channels. All unused conditional labels have zero action. The resulting direct sum \(Q\) is self-adjoint and fixes 1. To check nonnegativity of its entries divide by the destination conditional probability and the corresponding positive \(B\)-entry as in CF.

* With two core cells, the only change in the quotient is within junction cell 0, of magnitude at most \((2\|f\|_\infty)^2 p_0\rho_0\beta/(4s)=O(s)\). Choose \(s\) small enough that the positive margin in CF persists.
* Across the junction the quotient is \(1+c\omega Y Y'\), uniformly positive by the choice of \(\omega\). Between distinct segment cells the quotient is \(1+cY Y'\), bounded below by \(1-c(1+\epsilon)>0\).
* Within each segment cell the \(Y\) term has coefficient \(c\) except at \(L\), where it is \(c(1-p_e)/(1-p_e-\delta)\). Choose \(\delta\) small enough that even the latter times \(1+\epsilon\) is strictly below 1. The two \(Z\) terms together have magnitude at most \(18u_*/\min(h,1-p_e-\delta)\). Choose \(0<u_*<\beta\) small enough to retain a positive uniform margin.
* At any edge or loop touching \(k>L\) the quotient is 1.

No entry lies outside the indicated support of \(B\). All parameters through \(u_*\) are fixed before varying \(N,L\) or the local choices within the prescribed intervals. This proves stochasticity and a common positive probability floor on all allowed entries. By Section 3 and the other channels' bounds, the spectrum of \(P=Q^2\) at or above \(b\) consists of the unit and \(G\) only, with a uniform margin to the rest. Number the cells consecutively on \(a\mathbb Z\) and their outcomes consecutively within each cell. The number of outcomes per cell is uniformly bounded. The support of \(Q\) includes all nearest neighbors and loops, and jumps have a fixed finite bound. Thus \(Q^2\) has the same required properties, with at most twice the jump bound and the square of the probability floor.

## 5. Independent correction of a finite fifth matrix

For \(k\ge1\) the total \(G^4\) integral is \(O(\rho_0^N)\) uniformly in \(L\), by (E2) and the mass formulas. The same is true of lower absolute powers. Hence \(\|G\|_2\to1\) and the fourth moments stay bounded. The first three words converge to the reference values, using \(PG=bG\). The fourth words reduce, after removing the two outer eigenvalue factors, to \(\langle G^2,P^iG^2\rangle\) with \(i\ge1\). At any fixed \(i\) the core summands with \(k<-2i\) coincide with the squared reference up to \(W^{-1}\). Those at \(-2i\le k\le0\) tend to zero with their masses since all reachable amplitudes are bounded by a constant depending on \(i\) alone for the fixed parameters. The replacement portion is \(O(\rho_0^{N/2})\) by Cauchy–Schwarz against \(P^i G^2\), whose \(L^2\) norm is uniformly bounded. The omitted reference tail also tends to zero. Thus the fourth data converge, uniformly in \(L\).

Fix \(M\ge1\) and consider the reduced fifth matrix with \(1\le i,j\le M\), initially for \(G\). Its part from \(k\le2M\) converges to the entire reduced reference matrix \(F_{ij}\) for each fixed \(M\), uniformly in \(L>2M\). Indeed \(k<-2M\) is unaffected apart from \(W^{-1}\). For \(-2M\le k\le2M\) the values and propagated second powers are bounded by constants depending on \(M\) and the fixed parameters, while the masses tend to zero. For \(2M<k\le L\) all paths of length at most \(2M\) avoid the core. On that side the only nonzero initial coefficients of \(G^2\) surviving one step are the means and the two local \(Z\) coefficients. Equations (E4) and \(P=Q^2\) give
\[
       (P^iG^2)(k,z)=(B^{2i} a_{\bullet}^2)_k+
             \epsilon a_k^2(\gamma_1 u_k^{2i} Z_1(z)+\gamma_2 v_k^{2i} Z_2(z)).
\]
The mean part has no fifth contribution, including mixed terms, by \(\mathbb E Y=\mathbb E Y Z_i=0\). The entire contribution of this cell to entry \(i,j\) is exactly
\[
          W^{-1}w_k a_k^5\epsilon^2\gamma_1\gamma_2\mu_k
                          (u_k^{2i} v_k^{2j}+v_k^{2i} u_k^{2j}). \tag{E5}
\]
Cells beyond \(L\) give zero since \(G=0\) there.

Choose \(M\) distinct positive numbers \(t_1,\ldots,t_M<u_*\). The vectors \((t_h^{2i})_{1\le i\le M}\) form a basis by Vandermonde inversion. Their symmetrized pair tensors, including the diagonal pairs, form a basis of real symmetric matrices. Express \((T_{ij}-F_{ij})_{i,j\le M}\) in this basis. Assign one cell \(2M<k<L\) to each pair \((h,l)\) using \(u_k=t_h,v_k=t_l\). For \(k<L\),
\[
            w_k a_k^5=w_1\omega^5\rho^{-1}(\rho r^5)^k .
\]
This can be made arbitrarily large for fixed \(N\), by choosing these finitely many cells deep enough and then \(L\) large enough. The bound on \(W\) is uniform in \(L\). Set \(\mu_k\) to the corresponding coefficient divided by \(W^{-1}w_k a_k^5\epsilon^2\gamma_1\gamma_2\). This ensures \(|\mu_k|\le1/8\) even for arbitrarily large interpolation coefficients. Set \(\mu_k=0\) elsewhere. Equation (E5) sums exactly to the required correction on the entire finite square.

Finally divide \(G\) by \(\|G\|_2\). The fifth matrix is multiplied by a common factor tending to 1, and its unnormalized entries for this fixed \(M\) already converge to the prescribed finite values. Since \(G\) is bounded for each fixed \(L\), all words are defined. Choose \(N=N(M)\) sufficiently large for error below \(1/M\) on this square and on the first \(M\) fourth waits and lower data. Choose the correcting cells and \(L\) as just described. Letting \(M\) increase proves (E1) and convergence on every finite set of the requested words. All outer waits only introduce the common factors \(b^{n_1+n_{k-1}}\) for orders \(k\ge3\), and the unit can be deleted by adding adjacent waits. \(\square\)

Each candidate separately has exact stochasticity, the same complete scalar cutoff and the original fixed spacing. No bound on the largest probe value is uniform along this sequence. The correction exploits a signed odd-order quantity. Uniform fourth moments alone do not make that fifth quantity continuous in the compactness argument of F5b.

## 6. Simultaneous control of all absolute moments below five

One can arrange a single sequence as above with a common bound for each fixed \(0<q<5\) on the absolute \(q\)-th moments. Indeed repeat the construction with \(r=\rho^{-1/5}\) in place of \(\rho^{-2/9}\). The strict inequality \(r<\rho^{-1/2}\) needed for the choice of parameters and the spectral bound persists. Now \(\rho r^q<1\) for all \(q<5\) and \(\rho r^5=1\). The estimates on lower moments use the same geometric sum separately for each such \(q\), and the correction needs one change. At fixed \(N\), each available interior cell has exactly the same positive factor \(w_k a_k^5=w_1\omega^5/\rho\) independent of \(k\). Assign a finite block of sufficiently many such cells to each basis coefficient instead of one cell. Choose \(L\) beyond all these blocks, then split each coefficient equally among the cells assigned to it, using the now fixed \(W\) in (E5). The uniform upper bound on \(W\) allows the block lengths to be chosen before \(L\), with \(|\mu_k|\le1/8\). Thus (E1) still holds without any claim of a uniform fifth absolute moment.

The [finite diagnostic](five_lower_checks.py) tests the junction and cutoff calculations of Sections 2–4 using a finite reflected two-outcome core in place of the full smooth reference, and checks (E5) with two signs of \(\mu_k\) and nine pairs of waits. The four half-step multipliers tested are \(0.05,0.4,0.9,0.995\). The largest row-scaled matrix residual is \(2.1\cdot10^{-15}\) or less. The unscaled eigenvector residual reaches \(2.3\cdot10^{-9}\) or less with the largest probe entries of order \(10^8\). The eighteen local fifth identities have relative error below \(10^{-95}\) in decimal arithmetic. The diagnostic does not test the infinite smooth reconstruction, the Baire argument or the asymptotic interpolation.
