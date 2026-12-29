# A direct spectral test and the minimum dimension for sufficiently late observations

## 1. Measured quantities

Use the pair data \(H,T_s,z_{pi},A_p\) and the comparison hypotheses of [D2](dimension_arrays.md). This result concerns finite lists of rank \(r>n\), or infinitely many distinct times with a uniform jump bound. The necessary tests apply at arbitrary positive times. The converse constructs a comparison on an entire late ray, with bounded jumps on compact subintervals.

Write \(H_\lambda\) for a nonzero energy space of \(H\), \(\mathcal I\) for the set of its energies, and \(P_\lambda\) for its orthogonal projection. Each \(H_\lambda\) has dimension at most \(q=m^2\). Define the onto matrix \(Z_\lambda:\mathbb R^{m^2}\to H_\lambda\) by its columns \(P_\lambda z_{pi}\) over ordered pairs, and put
\[
\begin{split}
 w_\lambda&=\|Z_\lambda\|_{\rm HS},\qquad
 \sigma_\lambda=\sigma_{\min}(Z_\lambda^*:H_\lambda\to\mathbb R^{m^2}),\\
 \delta_\lambda&=\min\{1,\inf_{\mu\in\mathcal I,\ \mu\ne\lambda}|\mu-\lambda|\},
 \qquad a_\lambda=e^{-\lambda}\delta_\lambda\sigma_\lambda,\\
 B_{\lambda\mu}&=
     \left(\sum_{p=1}^m\|P_\lambda A_p P_\mu\|_{\rm HS}^2\right)^{1/2}.
\end{split}                                                       \tag{R1}
\]
The infimum of the empty set is \(+\infty\). All ingredients are intrinsic. In particular \(B\) is a symmetric matrix of nonnegative numbers, invariant under changes of basis within measured eigenspaces. Every entry is bounded by a common constant, while boundedness of \(B\) as an operator on \(\ell^2(\mathcal I)\) imposes a substantive condition. The scale one in the gap and exponential can be replaced by any fixed positive energy unit without changing the tests below.

For a finite or countable list of nonnegative numbers \(b\), write \(\mathcal D_n(b)\) for the condition
\[
      \#\{j:b_j>e^{-s}\}=O((1+s)^n)\qquad (s\ge0).              \tag{R2}
\]
For bounded lists this is equivalent to \(b_j^*\le C e^{-c j^{1/n}}\) after nonincreasing rearrangement and zero padding. Either form shows invariance under positive powers and constant factors. Ordered energy pairs are counted separately in a matrix test.

**Theorem D3.** In any smooth dimension and for any \(n\ge1\), the following implications hold.

1. Existence through five for any list in the stated range implies
\[
 B:\ell^2(\mathcal I)\to\ell^2(\mathcal I)\text{ bounded},\quad
 \mathcal D_n(w),\qquad
             \mathcal D_n\big((a_\lambda B_{\lambda\mu})_{\lambda,\mu}\big).
                                                                  \tag{R3}
\]
2. The conditions
\[
 B:\ell^2(\mathcal I)\to\ell^2(\mathcal I)\text{ bounded},\quad
 \mathcal D_n(w),\qquad
             \mathcal D_n\big((w_\lambda B_{\lambda\mu})_{\lambda,\mu}\big)
                                                                  \tag{R4}
\]
are sufficient for a common comparison on every sufficiently late compact interval. One law and labels work on the whole late ray. The steps commute on the entire atomic space, are positive semidefinite, have the entire cutoff and enjoy the lattice and support properties in D2.
3. If
\[
           a_\lambda\ge c\, w_\lambda^C
             \quad\text{for some }c>0,\ C\ge1,                   \tag{R5}
\]
then (R3) and (R4) are equivalent. Thus (R4) is necessary and sufficient for the four equivalent assertions in D2. In particular this test determines the least dimension supporting a list whose rank exceeds the placement dimension, with freedom to choose sufficiently late times. It is the least integer \(n\ge1\) passing the two counting tests in (R4), provided \(B\) is bounded. If \(B\) is unbounded or there is no such integer, this minimum is infinite.

For a fixed finite rational rank \(r\), if the resulting integer is \(k<r\), the minimum through five is exactly \(k\) for every rank-\(r\) list lying sufficiently far along the positive ray. If \(k\ge r\), even when infinite, the theorem excludes all \(n<r\) at every rank-\(r\) list. It does not determine the minimum at or above \(r\). Condition (R5) compares the decay of the measured weights to energy, isolation of levels and conditioning of the finite pair maps. It is an additional assumption, absent from parts 1 and 2.

## 2. Proof of necessity

In the given comparison let \(Q=U|_H\) be the counting-coordinate isometry obtained from the propagated pair data. Write \(u_{x,\lambda}=P_\lambda Q^*e_x\). By [D1 §2](dimension.md), each site \(x\) sees at most \(K\) distinct energies, with \(K\) uniform in \(x\). Let \(X_\lambda\) be the sites with \(u_{x,\lambda}\ne0\) and \(X_{\lambda\mu}=X_\lambda\cap X_\mu\). Define the rectangular nonnegative matrix \(C_{x\lambda}=\|u_{x,\lambda}\|\). Its rows have at most \(K\) nonzeros and
\[
                  \sum_x C_{x\lambda}^2=\dim H_\lambda\le q .
\]
Rowwise Cauchy–Schwarz gives \(\|C\|\le\sqrt{Kq}\). Since \(A_p=Q^*M_{g_p}Q\), the Hilbert–Schmidt triangle inequality on its rank-one terms gives the entrywise domination
\[
          B_{\lambda\mu}\le C_g\sum_{x\in X_{\lambda\mu}}
                              C_{x\lambda}C_{x\mu}.              \tag{R6}
\]
One can take \(C_g=(\sum_p\|g_p\|_\infty^2)^{1/2}\). Testing on absolute values proves the operator bound in (R3).

For the stationary mass \(\nu\), define \(b_\lambda=\nu(X_\lambda)^{1/2}\) and \(b_{\lambda\mu}=\nu(X_{\lambda\mu})^{1/2}\). The exponential stationary tail from [D2 §2](dimension_arrays.md) and packing imply
\[
                   \mathcal D_n((b_\lambda)),\qquad
                   \mathcal D_n((b_{\lambda\mu})).               \tag{R7}
\]
Indeed a ball of radius \(C(1+s)\) about a fixed site can be chosen with exterior mass below \(e^{-2s}\). It contains \(O((1+s)^n)\) sites, each meeting at most \(K\) of the first sets and \(K^2\) of the second. Every set above its threshold must meet this ball. The high component of each \(g_pg_i\) projects to \(z_{pi}\), so by contraction \(w_\lambda\le C' b_\lambda\). This proves \(\mathcal D_n(w)\).

To get the weighted matrix test, fix one time \(s_0>0\) from the list and write \(\theta_\lambda=e^{-s_0\lambda}\). At each \(x\) and each visible \(\lambda\), let \(\Sigma_x\) be the visible high energies at that site. Use the interpolation polynomial
\[
        p_{x,\lambda}(t)=\frac{t}{\theta_\lambda}
                    \prod_{\mu\in\Sigma_x\setminus\{\lambda\}}
                              \frac{t-\theta_\mu}{\theta_\lambda-\theta_\mu}.
\]
Its constant term is zero. The denominator factors satisfy
\[
              |\theta_\lambda-\theta_\mu|
                     \ge c_{s_0}\theta_\lambda\delta_\lambda
\]
by the mean-value estimate on gaps of size at most one and monotonicity beyond them. The sum of the absolute coefficients is at most \(C e^{s_0K\lambda}\delta_\lambda^{1-K}\).

The counting vectors \(d_{pi}\) in the necessity proof of D2 satisfy \(|d_{pi}(y)|\le C\sqrt{\nu_y}\), and every nonnegative integer power of the counting matrix of the step at \(s_0\) preserves this bound. Applying \(p_{x,\lambda}\) in that matrix to \(d_{pi}\) and evaluating at \(x\) gives precisely \(\langle u_{x,\lambda},P_\lambda z_{pi}\rangle\), by (S1) of D2 for positive powers. Taking all pair components and using \(\sigma_\lambda\) gives
\[
       C_{x\lambda}\le C e^{s_0K\lambda}\delta_\lambda^{1-K}
                                  \sigma_\lambda^{-1}\sqrt{\nu_x}
                    \le C' a_\lambda^{-M}\sqrt{\nu_x},          \tag{R8}
\]
for one finite \(M\ge\max(1,K,s_0K)\), since \(\sigma_\lambda\le w_\lambda\) is uniformly bounded. Thus every fixed active eigenvector has a bounded atomic representative in probability coordinates, with a possibly large, explicitly energy-dependent bound.

Apply (R8) on the first factor in (R6) and use Cauchy–Schwarz on the second. This yields \(B_{\lambda\mu}\le C a_\lambda^{-M} b_{\lambda\mu}\). Since \(B_{\lambda\mu}\) is uniformly bounded, it follows that
\[
                   (a_\lambda B_{\lambda\mu})^M
                                  \le C' b_{\lambda\mu}.
\]
Now (R7) proves all of (R3).

## 3. A two-energy construction for sufficiency

Assume (R4). The empty high list is immediate. Otherwise take \(c_0> \|B\|\) and form the positive vector
\[
                 h=\sum_{k\ge0} c_0^{-k}B^k w .
\]
The vector \(w\) is in \(\ell^2\) by the finite set of square-integrable products. Thus the sum converges in \(\ell^2\), \(h\ge w>0\), \(\|h\|_\infty<\infty\), and \(Bh\le c_0 h\). For each distinct pair with nonzero \(B_{\lambda\mu}\), set
\[
   r_{\lambda\mu}^2=\frac{B_{\lambda\mu}h_\mu}{2c_0 h_\lambda},
       \qquad
   r_{\lambda\lambda}^2=1-\sum_{\mu\ne\lambda}r_{\lambda\mu}^2
                                                      \ge\tfrac12 ,
\]
where zero off-diagonal entries give zero factors. All roots are nonnegative.

For every \(\lambda\), reserve a private block \(H_\lambda\). For every unordered edge with \(B_{\lambda\mu}>0\) and \(\lambda\ne\mu\), reserve a block \(H_\lambda\oplus H_\mu\). Embed each \(H_\lambda\) into its private copy by the scalar \(r_{\lambda\lambda}\) and into its incident copies by \(r_{\lambda\mu}\). This defines a real isometry \(Q\). All block sizes are at most \(2q\). On the private block take multiplier \(P_\lambda A_p P_\lambda/r_{\lambda\lambda}^2\). On the edge block take zero diagonal and off-diagonal operator
\[
                 \frac{P_\lambda A_p P_\mu}
                      {r_{\lambda\mu}r_{\mu\lambda}}
\]
together with its adjoint. The norm of this block is at most \(2c_0\), since \(r_{\lambda\mu}r_{\mu\lambda}=B_{\lambda\mu}/(2c_0)\). The resulting bounded block family \(\Delta_p\) has \(Q^*\Delta_p Q=A_p\) by testing each pair of input energy spaces.

Put \(d_{pi}=Qz_{pi}\). Its private block norm at \(\lambda\) is at most \(w_\lambda\). On the side \(\lambda\) of an edge the squared norm is at most
\[
       w_\lambda^2 r_{\lambda\mu}^2
           \le \frac{\|h\|_\infty}{2c_0} w_\lambda B_{\lambda\mu}. \tag{R9}
\]
The reversed orientation is included in (R4). Consequently the list of block upper bounds, taking both sides of each edge, satisfies \(\mathcal D_n\). Order by nonincreasing bounds and place blocks on \(\mathbb Z^n\) in nondecreasing sup radius, one block per cell. Padding by zero slots gives fixed slot count. The radius of the \(j\)-th cell is \(O((1+j)^{1/n})\), so the \(d_{pi}\) satisfy the pointwise exponential requirement of D2. On every \(H_\lambda\) copy take the diagonal heat multiplier \(e^{-t\lambda}\). This supplies (S1) at every \(t>0\).

Apply [D2 §§4–5](dimension_arrays.md) using these direct diagonal heats for \(S_t\) in (S3). Different high heats commute. All mean steps are polynomials in one matrix and the low steps are scalar multiples on each coefficient channel, proving commutation on the whole atomic space. The comparison realizes the full cutoff and every mixed word through five on the late ray.

## 4. When the two tests agree

Always \(a_\lambda\le w_\lambda\). Under (R5), boundedness of the entries of \(B\) gives
\[
               (w_\lambda B_{\lambda\mu})^C
                            \le C' a_\lambda B_{\lambda\mu}.
\]
The power invariance of (R2) proves the equivalence. For any fixed integer \(n\) violating (R4), necessity then rules out a rank greater than \(n\) at every choice of times. If \(k\) is the least passing integer, the construction at \(k\) works simultaneously for all sufficiently late finite lists. For rank \(r>k\), every smaller placement dimension fails by the necessary tests. This proves the minimum statements. \(\square\)

The weighted matrix count involves pairs of distinct energies as well as individual energies. Even excellent decay of the pair weights alone does not supply the two-energy construction unless the measured multiplication also satisfies the stated bounds. At the opposite extreme \(A_p=0\) for every \(p\) makes the counting test precisely the individual weight test in any dimension. The symmetry case in [D1](dimension.md) can then treat specified early times as well.
