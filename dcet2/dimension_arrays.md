# A dimension criterion for late five-observation lists below the time rank

## 1. The equivalence

Use the source, protocol and pair space \(\mathcal P\) of [D1](dimension.md). There is no assumption on the geodesic flow. Split \(\mathcal P=V\oplus H\), so that \(H\) contains only energies strictly above \(\Lambda\). Define
\[
 T_s=e^{-sL}|_H,\qquad z_{pi}=\Pi_H(f_pf_i),\qquad
                  A_p=\Pi_H M_{f_p}|_H\quad(1\le p,i\le m).
\]
These data are specified by the tensors through five up to orthogonal identification. Indeed the fourth tensors specify the pair Gram measure and the reached isometries. The middle fifth insertions test \(A_p\) on all propagated high pairs, a dense set. Fix a positive integer \(n\).

**The signed matrix condition \(\mathcal S_n\).** Choose an integer \(l\ge1\), with counting slots \(X=\mathbb Z^n\times\{1,\ldots,l\}\). Zero padding is allowed. Seek the following data.

1. A real isometry \(Q:H\to\ell^2(X)\), each row supported on at most \(K\) distinct energies, for some finite \(K\).
2. Bounded block diagonal real symmetric matrices \(\Delta_p\), with one block on each cell's \(l\) slots, such that \(Q^*\Delta_p Q=A_p\).
3. Symmetric-in-the-indices vectors \(d_{pi}=d_{ip}\) with \(\|(d_{pi})_x\|\le C e^{-c\|x\|_\infty}\) at each cell \(x\), where \(c>0\).
4. A bounded real symmetric matrix \(S\) of finite propagation in the cell coordinates, and a single number \(s>0\), such that
\[
                  S Q=Q T_s,\qquad S d_{pi}=Q T_s z_{pi}.       \tag{S1}
\]

There are no stationary probabilities, entry signs, holding constraints, spectral cutoffs or low label equations to solve in this test. In particular neither \(S\) nor the \(\Delta_p\) need be positive semidefinite. The vectors \(d_{pi}\) are allowed to differ from \(Qz_{pi}\). Equation (S1) implies \(Q^*d_{pi}=z_{pi}\) by symmetry and injectivity.

**Theorem D2.** For any smooth dimension \(d\), the following four statements are equivalent.

* Some finite list of rational rank greater than \(n\) has a common comparison through five in \(n\) dimensions.
* Some infinite list of distinct times has a common comparison through five in \(n\) dimensions with a uniform jump bound.
* \(\mathcal S_n\) holds.
* For some \(T<\infty\) there is one comparison through five on every \(t\ge T\), with common law, labels and band identification. The common support has bounded jumps on each compact interval. The steps may be taken positive semidefinite with all loops and nearest-neighbor pairs positive, with a positive lower bound on every positive transition probability on each compact interval. The sites may be the whole \(a\mathbb Z^n\) for any prescribed \(a>0\).

The first assertion asks for some list, without prescribing the numerical times. In particular, for a specified \(n\) and any finite list of rank greater than \(n\) whose smallest member is sufficiently late, \(\mathcal S_n\) is necessary and sufficient. The earlier-time implication is necessity only. The threshold may depend on a witness for the signed matrix condition. At a fixed \(n\) these quantifiers are distinct from taking a limit in the elementary spacing.

## 2. Necessity

Use the isometry \(U\) of [D1 §2](dimension.md) in counting coordinates and restrict it to \(H\) to obtain \(Q\). Uniform spectral row sparsity follows exactly as there for either list. Partition Euclidean space into unit cubes, with origin at a fixed site. Separation gives a uniform bound on the number of sites per cube, so the stated slots suffice after padding. Set \(\Delta_p=M_{g_p}\) for the bounded atomic labels, \(S=\widehat P_s\) for one listed step in counting coordinates, and
\[
 d_{pi}(y)=\sqrt{\nu_y}\left(g_p(y)g_i(y)-\delta_{pi}
                   -\sum_{j=1}^m\langle f_pf_i,f_j\rangle g_j(y)\right)
\]
for a site \(y\) of stationary mass \(\nu_y\). Extend everything by zero on the padding. The propagated pair identity \(\widehat P_s (\sqrt\nu\,g_pg_i)=U K_s(f_pf_i)\) gives (S1). The fifth tests yield \(Q^*\Delta_p Q=A_p\).

The complete cutoff gives \(\sup\sigma(P_s|_{1^\perp})<1\). In probability coordinates \((I+P_s)/2\) therefore has norm \(\delta<1\) off constants. Its \(j\)-th power applied to the mass-normalized indicator of the origin site \(o\) differs from one in \(L^2\) by at most \(\nu_o^{-1/2}\delta^j\) and vanishes beyond \(j\) jumps. A bounded jump length implies an exponential stationary tail outside Euclidean balls. The bounded labels give the required cellwise bound on \(d_{pi}\).

## 3. Small symmetric matrices for all late times

Suppose \(\mathcal S_n\) holds. The empty high space allows all the following high operators to be zero. Otherwise put
\[
  \lambda_*=\min\sigma(L|_H)>\Lambda,\qquad \eta=e^{-s\lambda_*}<1 .
\]
Let \(D_0\) bound the number of closed neighbors for \(S\), including the slot itself, and \(M=K D_0\), increasing \(K\) to at least one if needed.

We use the algebraic interpolation of [DI1](../equivalence_20261227b/degree_times_interval.md) for a signed matrix. In detail, for real \(f\in C^{2M}([0,\eta])\) there is a real symmetric \(Z_f\) of propagation bounded independently of \(f\), satisfying
\[
                     Z_f Q=Q f(T_s),\qquad
           \|Z_f\|\le C_S\|f\|_{C^{2M}([0,\eta])}.               \tag{S2}
\]
For each slot \(x\), take the scalar Hermite interpolation polynomial \(q_x\) matching \(f,f'\) on the union of reached multipliers of its closed neighbors. This union has size at most \(M\). Empty unions give the zero polynomial. Newton divided differences bound all coefficients uniformly by the displayed norm, with no spectral spacing estimate. The directed matrix \(X\) with rows \(e_x^*q_x(S)\) has \(XQ=Q f(T_s)\).

For completeness, set \(H_x(z,r)=(q_x(z)-q_x(r))/(z-r)\). For \(S_{xy}\ne0\) let \(K_{xy}(z,r)\) be the remainder of \(H_x-H_y\) modulo the monic product \(\prod_{\alpha\in\Sigma_x}(r-\alpha)\) in \(r\), where \(\Sigma_x\) is the reached multiplier support of row \(x\). It agrees with \(H_x-H_y\) for \(r\in\Sigma_x\) and vanishes identically in \(r\) at any \(z\in\Sigma_y\). The latter follows by interpolation on the grid \(\Sigma_y\times\Sigma_x\), including the diagonal via the derivative. For an empty \(\Sigma_x\) the remainder is zero. If \(K_{xy}=\sum k_{ab}^{xy}z^a r^b\), define
\[
             Y=\sum_{x,y,a,b} S_{xy} k_{ab}^{xy} S^a e_y e_x^*S^b.
\]
Writing \(Q_r=Q\mathbf1_{\{r\}}(T_s)\), the divided difference identity gives
\[
 (X^*-X)Q_r
    =\sum_x H_x(S,r)(S-rI)e_x e_x^*Q_r
    =\sum_{x,y}S_{xy}(H_x-H_y)(S,r)e_y e_x^*Q_r=YQ_r.
\]
The vanishing property gives \(Y^*Q_r=0\). Therefore \(Z_f=(X+X^*-Y-Y^*)/2\) has the claimed action. Polynomial long division involves bounded degrees and nodes in \([0,1]\). Every coefficient of every displayed polynomial is \(O_M(\|f\|_{C^{2M}})\). The finite support degree and bound on \(S\) bound all entries and both absolute row and column sums of the indicated matrix products by \(C_S\|f\|_{C^{2M}}\). Thus (S2) holds for signed \(S\), and all sums define bounded matrices of uniform propagation.

For \(t\) sufficiently large, take \(f_t(r)=r^{\,t/(2s)-2}\) on \([0,\eta]\) and set
\[
          B'_t=S Z_{f_t} S,\qquad S_t=(B'_t)^2 .
\]
The rightmost \(S\) ensures the correct action on \(d_{pi}\) even if \(d_{pi}\ne Qz_{pi}\). Indeed \(B'_t Q=Q T_{t/2}\) and \(B'_t d_{pi}=Q T_{t/2}z_{pi}\). Consequently
\[
 \begin{split}
 S_t&\ge0,\qquad S_t Q=Q T_t,\qquad S_t d_{pi}=Q T_t z_{pi},\\
 \|S_t\|&\le C(1+t)^{4M}e^{-\lambda_*t}.                       \tag{S3}
 \end{split}
\]
For the estimate differentiate \(f_t\) at most \(2M\) times and use \(\eta^{t/(2s)}=e^{-\lambda_*t/2}\). These \(S_t\) have a common finite propagation bound for the entire ray.

## 4. A conditional probability law with the required third tensor

Use the strongly biased mean motion \(B\) on \(\mathbb Z^n\) of [FE §2](../equivalence_20261227b/five_max.md). It fixes a probability \(\pi_x=\pi_0\alpha^{\|x\|_\infty}\) with \(0<\alpha<1\), is positive semidefinite and has norm \(\delta_0<1\) off constants. Every loop and every sup-distance-one edge is positive with a fixed lower bound both in probability and symmetric counting coordinates. Regroup slots into cubes of one fixed sufficiently large integer side \(J\) using coordinatewise floors. This makes the propagation of every \(S_t\) at most one and makes \(\|(d_{pi})_x\|/\sqrt{\pi_x}\) uniformly bounded, by choosing \(cJ>\log(1/\alpha)/2\) in the original exponential bound. Each enlarged cell has a fixed finite number \(l'=lJ^n\) of slots. The \(\Delta_p\) remain block diagonal.

In each cell \(x\) take a finite probability law for a centered real vector of labels \(Y_1,\ldots,Y_m,Z_1,\ldots,Z_{l'}\) with identity covariance and
\[
 \begin{split}
  \mathbb E_x Y_pY_iY_j&=\int f_pf_if_j,\\
  \mathbb E_x Y_pY_i Z&=(d_{pi})_x/\sqrt{\pi_x},\\
  \mathbb E_x Y_p ZZ^{\mathsf T}&=\Delta_p(x).
 \end{split}                                                      \tag{S4}
\]
The remaining \(ZZZ\) entries may be zero. These are consistent symmetric third tensors of fixed dimension and uniformly bounded norm. One explicit construction, as in [DH §3](../equivalence_20261227b/analytic_holding.md), chooses a basis of symmetric cubes \(u_j^{\otimes3}\) and writes the tensor as \(\sum a_j u_j^{\otimes3}\). The coefficients are uniformly bounded. Choose \(\epsilon>0\) so small that \(\epsilon\sum u_j u_j^{\mathsf T}\le I/2\). Use independent centered scalar variables \(\xi_j\) of variance \(\epsilon\) and third moment \(a_j\), taking the values \(A,-B\) with \(AB=\epsilon,\ A-B=a_j/\epsilon,\ A,B>0\) and probabilities \(B/(A+B),A/(A+B)\). Add to \(\sum \xi_j u_j\) independent symmetric signs transformed by the positive square root of the remaining covariance. All label values are uniformly bounded. The outcome count is identical in every cell and the conditional probabilities \(\nu_x\) have a uniform positive lower bound. None of these laws depends on \(t\).

## 5. Stochasticity, cutoff and the measured words

For \(\beta_t=e^{-t\Lambda}\) take \(\epsilon_t=\beta_t/8\) and an integer \(k_t\ge1\) with \(\delta_0^{k_t}\le\epsilon_t\), choosing the least such integer. Define the mean step
\[
                  B_t=(1-\epsilon_t)B^{k_t}+\epsilon_t B .
\]
Its norm off constants is at most \(2\epsilon_t\). On the support of \(S_t\) each entry of the symmetric counting matrix \(\widehat B_t\) is at least \(c_0\epsilon_t\) for a fixed \(c_0>0\).

Use site probabilities \(\pi_x\nu_x\). Let the atomic step act by \(B_t\) on conditional means, by \(e^{-t\lambda_i} B_t\) on each conditional \(Y_i\) coefficient, by \(S_t\) on normalized coefficients \(\sqrt{\pi_x}\mathbb E_x Z G\) of a site function \(G\), and by zero on the orthogonal complement. Orthogonality makes this a self-adjoint positive semidefinite operator fixing one. For \(B_t(x,x')>0\) the ratio of a transition entry to \(B_t(x,x')\nu_{x'}(z')\) is
\[
     1+\sum_i e^{-t\lambda_i}Y_i(x,z)Y_i(x',z')
             +\frac{Z(x,z)^{\mathsf T}(S_t)_{xx'}Z(x',z')}
                          {\widehat B_t(x,x')} .
\]
The low sum tends uniformly to zero. The last term is bounded by \(C(1+t)^{4M}\exp[-(\lambda_*-\Lambda)t]\) by (S3), or is identically zero for the empty high space. All ratios thus exceed \(1/2\) beyond a fixed threshold. There are no other transitions. On any compact interval of this ray the integers \(k_t\) stay bounded, so there is a common jump bound and a uniform positive probability floor on all positive entries. Off the cell-independent unit and \(Y_i\)'s the norm is strictly below \(\beta_t\) by (S3) and the mean estimate. This proves the complete cutoff.

Send \(1,f_i\) to \(1,Y_i\) and \(h\in H\) to \(\langle Z,(Qh)_x\rangle/\sqrt{\pi_x}\) in cell \(x\). This gives the common isometry and intertwines all the steps. By (S4), the mean and low parts of \(Y_pY_i\) are the desired cell-independent coefficients and its normalized high component is \(d_{pi}\). The discrepancy with the isometric image of \(f_pf_i\) is killed by every step by (S3). Compression of \(Y_p\) to the image of \(V\oplus H\) gives the measured low-low entries by the first equation of (S4), the cross entries by \(Q^*d_{pi}=z_{pi}\), and the high-high entries by \(Q^*\Delta_p Q=A_p\). Pairing two propagated products across the middle multiplication now proves every five-insertion word. Unit padding gives all shorter words.

For \(M_0\) conditional outcomes indexed by \(0\le j<M_0\), put site \((x,j)\) at \(a(M_0x_1+j,x_2,\ldots,x_n)\). This gives every lattice point exactly once, with loops and all nearest-neighbor transitions positive. Restricting the resulting ray to a compact subinterval or to a finite list there of rank \(>n\) proves both converse implications. \(\square\)

The signed condition remains an infinite feasibility test. The [absolute matrix criterion](dimension_regular.md) gives a direct test with no array variables under an explicit quantitative hypothesis on the measured pairs.
