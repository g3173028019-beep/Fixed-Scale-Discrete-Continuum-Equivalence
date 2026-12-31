# Local spectral truncation and a short spherical projector

The upper bound in [Theorem 11, §4](jump-precision.md) holds, including at boundary frequencies. The same three jump orders hold on the round sphere. The key lower-bound step on a sphere is a degree-zero projector synthesized by words of length \(O(\sqrt m)\) on harmonics through degree \(2m\), with coefficient sum at most \(e^{O(\sqrt m)}\).

**Spherical jump theorem.** Use the first complete band of the unit \(S^d\), \(d\ge1\), with the fixed positive readout of [Theorem 9](precision.md), one time \(t>0\), the error criterion of [Theorem 10](approximation.md), and the exact structural requirements of Theorem 11. Write \(L=\log(1/\delta)\). The least jump cap in spacing units, interpreted as an infimum, satisfies
\[
 A_{\min}(\delta,n)\asymp
 \begin{cases}
    L^{(d/n-1)/3},&n<d,\\
    (\log L)^{1/d},&n=d,\\
    1,&n>d .
 \end{cases}                                                     \tag{S1}
\]
The upper bounds use \(O(L^{d/3})\) sites and diameter \(O(L^{d/(3n)})\) in spacing units. Absolute errors on finite word probabilities alone suffice for the lower bounds. For \(S^4\) the critical factor in four coordinates is \((\log\log(1/\delta))^{1/4}\). The circle already follows from the torus, so take \(d\ge2\) in the spherical proof.

## 1. Exact compressed action at every retained input

Take a real orthonormal Laplace basis \((\phi_i)\) with \(\phi_0=1\). Use the identity cover of [DGJ §§2–4](../dcet22/depth_labels.md), retaining a finite set \(I\) containing the full fixed low prefix through energy \(D\). Let \(\Pi_I\) be the orthogonal projection and \(K_I=K\Pi_I\), where \(K\) is the heat step. The construction gives an isometry \(J\), reversible stochastic step \(P\) and observed multipliers \(Y_p=J\phi_p\) satisfying
\[
      P M_{Y_p}J v=J K_I M_{\phi_p}v,\qquad PJv=JK_Iv
           \quad (v\in\operatorname{ran}\Pi_I).                  \tag{S2}
\]
Here \(p\) is a nonconstant observed basis index. Linear combinations include every likelihood. A fixed orthogonal change of coordinates on the observed space is permitted.

Write \(z\) for a cluster of type \(u\), \(w_i\) for a unit type profile and \(\alpha_i(z)=w_i(u)/\sqrt{p_u}\) for the amplitude. The fixed low prefix has \(\alpha_i=1\). Conditionally on a cluster the active nonconstant variables are centered and orthonormal. Each nonconstant input maps to \(\alpha_iY_i\), taken as zero when inactive. For a nonconstant output \(j\) the channel coefficient of the product at \(z\) is
\[
 {\bf 1}_{\{\alpha_j>0\}}(z)\ \alpha_i(z)
                 \frac{T_{pij}}{\langle w_i,w_j\rangle},
 \qquad T_{pij}=\int\phi_p\phi_i\phi_j .
\]
Read this as zero when \(T_{pij}=0\). Every nonzero entry has strictly positive denominator. For any low neighbor that denominator equals one. For a high pair this is the modified third test in [DZ (DZ2)](../dcet22/depth_size.md) with the perturbation of DGJ. Replacing the conditional high vector by finitely many outcomes in DZ preserves these tests since one conditions on the full low tuple, leaving only first and second high moments to preserve.

The output channel uses \(e^{-t\lambda_j}W_j\), where \(W_j\) is supported on the active clusters for \(j\) in both variables. It therefore ignores the displayed indicator. For each nonzero triple,
\[
                  W_j\alpha_i=\langle w_i,w_j\rangle\alpha_j .
\]
For the powered base motion both profiles are the common profile. During rotation the head mass at each location is \(p_0\), and neighboring amplitudes are constant separately on heads and nonheads. On a moving face \(A\), averaging with the proportions \(p_u/p_A\) and multiplying by \(p_A\) yields the inner product on \(\operatorname{supp} w_j=A\). These proportions survive the balancing split because all pieces are grouped by original base for face averaging, while location averaging uses their new locations. The intervening head plateau prevents a moving nonhead neighbor from entering the rotation average.

The constant coefficient is \(\alpha_i\delta_{ip}=\delta_{ip}\) and is preserved by the base step. Input \(1\) and the blank follow from the conditional first and second moments and \(W_i\alpha_i=\alpha_i\). The conditional orthogonal remainder is killed. Every output in \(I\) has now been accounted for. The proof uses no closure of \(I\) under multiplication.

For uniform parameters, the base and its power in [AP §§4–5](../dcet21/audit_patch.md) are chosen first, independently of \(R\). Their domination constant for \(W_i\) is uniform. Choose \(D\) by the summable heat tail and the positive kernel minimum. Then take the auxiliary low approximation parameter of DZ sufficiently small for positivity of the low kernel and also \(\epsilon\max_p\|Y_p\|_\infty<1\) in the actual observed basis. This simultaneous choice follows from the strict readout margin and (DZ3). The auxiliary parameter is distinct from the readout strength \(\epsilon\). Finally take a fixed long enough rotation to make the high perturbations \(O(\text{rotation length}^{-2})\) in operator norm as required by (DZ2). These choices ensure a positive semidefinite reversible step with the full upper cutoff. Indeed the centered base norm is strictly below the band threshold, each nonconstant channel is a contraction times its heat multiplier, and the low channels use the base step with a simple constant vector at its top. Conditional residual directions carry zero.

By induction from \(1\), (S2) identifies **every** finite word probability with that of the stationary continuous kernel \(K_I\). For large cutoffs \(K_I\) has common positive lower and finite upper bounds by uniform convergence. The estimates of [Theorem 10, §§3–4](approximation.md) apply to the continuous pair \(K,K_I\), so they require no positivity of spatial transitions across distant sites. For the torus box and spherical degree cutoff, if all omitted axes have cost \(t C_j\ge S\), one middle replacement has log error at most
\[
  O(1)\sum_{j\notin I} e^{-2t C_j+t\lambda_j+O(1+l_j)}
               \le e^{-2S+O(S^{2/3}+\log S)} .
\]
This uses the damping on both subwords and remains valid across arbitrarily many blanks by taking powers of the kernel. For unnormalized word probabilities, \(q\) nonblanks give at most \(q\) replacements across gaps and a factor at most \((\max a)^q\) in passing from log to absolute error. For normalized overlaps and next probabilities, exponential forgetting for each continuous kernel reduces each history to \(O(L)\) symbols at cost \(O(\delta^2)\). The remaining \(O(L)\) log errors suffice by the uniform bounds on the ratios. Take \(S\ge (1+\eta)L/2\) with fixed \(\eta>0\). Both cutoffs achieve this at height \(R=C L^{1/3}\) rounded up and \(C\) sufficiently large. On the torus an omitted coordinate alone costs at least \(\sum_{j=1}^R j^2\).

## 2. Upper bound on homogeneous spaces with a full set of labels

**Upper theorem.** In [Theorem HP](homogeneous-precision.md) work on the visible quotient of dimension \(d\). Suppose it admits the bounded-change eigenbasis of DGJ with \(h=d\), real or complex, with labels satisfying \(|z|\le C(1+\sqrt\lambda)\) on eigenvectors. Then the upper orders in (S1) hold with the same site and diameter orders. An auxiliary cover is unnecessary. This includes **all products in Theorem HC**, with arbitrary positive metric scales and any nonconstant complete finite cutoff, after discarding unseen factors.

Indeed take \(I=E_R\), the full spectral subspace through \(\sqrt\lambda\le R\), with \(R=C' L^{1/3}\). DGJ only needs all retained labels within the type cap, the fixed low prefix present, and the multiplication matrices restricted to retained rows and columns. The argument proving (S2) handles this shape of cutoff too. For a complex basis, realify **every** retained high eigenspace in full by the independent sign of DGJ §2. Then the real physical spectral subspace embeds as the sign-independent part. Compression onto the retained coordinates after multiplying a physical input by a real observed letter gives the physical spectral compression because whole high eigenspaces have been retained and omitted low sign directions are orthogonal to physical functions. A boundary cutting individual complex coordinates without preserving the real subspace would need a separate check.

By the additive frequency estimate of HP the pre-propagation tail on either side of a deleted middle propagation has norm at most \(e^{-tR^3/(3B_0)+O(R^2)}\), where \(B_0\) is the largest observed frequency. Its square divided by the kernel minimum bounds the log error. The same uniform-history argument as above applies with \(C'\) sufficiently large.

Here are the needed labels.

* On a sphere use the real harmonic basis for nested coordinate subspaces, labeled \(0\le l_1\le\cdots\le l_d=j\) at degree \(j\). Each label has at most two indices from the circle sine and cosine pair. At a slice of fixed last coordinate each lower harmonic is multiplied by a scalar radial factor. The last coordinate acts as a scalar on the slice, while a previous one acts by a scalar times its lower-sphere coordinate. Inducting from the circle and using the total degree change by one proves the bounded change of every label. See [D §7.2](../dimensions_20261227/duality_max.md) for the full construction including arbitrary band letters and the even-degree restriction for real projective spaces.
* For complex and quaternionic projective spaces, [P §§2–4](../dimensions_20261227/projective_labels.md) uses angular weights, partial harmonic degrees and, in the quaternionic case, partial right representation degrees. All are bounded by the top covering-sphere degree. For the Cayley plane, [HF §§2–3](../equivalence_20261227b/homogeneous_exact.md) supplies a complex orthogonal branching basis with 16 integer labels after lattice reduction and folding. Its label norm is \(O(1+\|\lambda_{\rm top}\|)\) in the top highest weight, hence \(O(1+\sqrt\lambda)\) in energy.
* Concatenating labels handles the product, since each band letter is a finite sum of product eigenfunctions and the product energy is additive. The real torus basis uses absolute component frequencies with multiplicity at most \(2^d\).

Each cluster has \(O(1)\) active indices and conditional atoms. For type cap \(T\asymp R\), AP gives location occupancy \(O(H)\) with \(H=T^{d-n},1+\log T,1\) in the three regimes of (S1), respectively. The cyclic side \(M\) has \(M^nH\asymp T^d\), and the cyclic displacement of one powered base move is bounded. Folding expands distances by at most a factor two. Filling each location by a block of side \(\lceil(CH)^{1/n}\rceil\) through proportional mass splitting preserves (S2) and adds only zero eigenvalues. This gives jumps \(O(H^{1/n})\), count \(O(T^d)\), and diameter \(O(T^{d/n})\). This proves the upper theorem and verifies the torus construction.

## 3. A degree-zero selector in square-root length

Let \(A_i=K M_{x_i}\) for the ambient coordinates of \(S^d\), and \(A_*=K\). A word here means a product of these operators. Its length counts each letter, including a blank. Call an operator radial if it acts by a scalar \(f_j\) on each degree \(j\). Put \(\lambda_j=j(j+d-1)\), \(\theta_j=e^{-t\lambda_j}\).

**Selector lemma.** For every sufficiently large integer \(m\) a real linear combination \(U_m\) of words of length \(O_{t,d}(\sqrt m)\), with sum of absolute coefficients \(e^{O_{t,d}(\sqrt m)}\), acts as the projection onto the unit on degrees through \(2m\).

For radial \(F\), the operation \(\sum_a M_{x_a}F M_{x_a}\) has scalars
\[
          b_j f_{j-1}+(1-b_j)f_{j+1},\qquad
                b_j=\frac{j}{2j+d-1}.
\]
Omit the first term for \(j=0\). Indeed the lower component of \(x_a H_j\) on the sphere is \(\partial_aH_j/(2j+d-1)\), by subtracting \(|x|^2\partial_aH_j/(2j+d-1)\) from the ambient product. Contracting with \(x_a\) and summing gives the formula by Euler's identity. In particular \(\sum_a A_a F A_a\) is radial, with scalars \(\theta_j[b_j\theta_{j-1}f_{j-1}+(1-b_j)\theta_{j+1}f_{j+1}]\).

Take \(k=\lceil\sqrt{2m}\rceil\), \(B=3k\), \(J=\lceil C k\rceil\), with a sufficiently large constant \(C=C(t,d)>2\). For each \(i=0,\ldots,2m-J\), construct a sum of nested words \(D_i\). The \(2k\) coordinate letters in chronological order have indices
\[
     a_1,\ldots,a_k,a_k,\ldots,a_1
\]
summed independently over the \(k\) indices. Insert \(k\) blanks at slots of depths \(0,\ldots,k\) on the inward leg, with sum of their depths \(i\). Repetition is allowed and \(i\le k^2\), so this is possible. A slot of depth \(h\) comes just after \(h\) inward letters. Each \(D_i\) has length \(B\). The recurrence above, with extra factors of \(K\) at the chosen slots, computes its scalar as a convex average over nested paths. The inward leg chooses \(j\mapsto j-1\) with weight \(b_j\) or \(j\mapsto j+1\) with weight \(1-b_j\) at each current degree. The outward leg retraces this choice. Each letter pays the heat factor at the arrival degree. In particular every scalar belongs to \([0,1]\).

At degree \(j\ge J\) the all-down path visits degrees \(j-h\) at depths \(h\), with depth sum \(k^2+i\) and sum of squared depths \(T_i\le 3k^3\). Its weight is \(c_j=\prod_{h=0}^{k-1} b_{j-h}\ge(d+1)^{-k}\). Every other path has degree at least the all-down degree at every step, and at least two more on some step. Its additional energy sum is at least \(4(J-k)\). Thus
\[
 \theta_j^{-B}D_i(j)
  =c_j\exp\!\big(q(j)(k^2+i)-tT_i\big)(1+E_{ji}),
 \quad q(j)=t(2j+d-1),\qquad
 0\le E_{ji}\le(d+1)^k e^{-4t(J-k)} .                           \tag{S3}
\]
Choose \(C\) so the error is \(O(e^{-k})\) and \(2C>3\).

Solve \(\sum_i a_i D_i(j)=\theta_j^B\) for \(J\le j\le2m\). To see the conditioning, set \(r=j-J\). Divide each row of the system normalized as in (S3) by \(c_j e^{q(j)k^2+t r^2}\), and take unknowns \(u_i=e^{q(J)i+t i^2-t T_i}a_i\). The matrix becomes
\[
              e^{-t(r-i)^2}(1+E_{ji}).
\]
The unperturbed finite sections have smallest eigenvalue bounded below by a positive constant depending only on \(t\). Indeed their quadratic forms integrate the squared modulus of a trigonometric polynomial against the symbol
\[
   \sum_{h\in\mathbb Z}e^{-th^2}e^{ihx}
        =\sqrt{\pi/t}\sum_{\nu\in\mathbb Z}
                              e^{-(x-2\pi\nu)^2/(4t)} ,
\]
as follows by integrating the Fourier coefficients of the periodized Gaussian. The positive continuous symbol has a positive minimum. The perturbation has operator norm \(O_t(e^{-k})\) by summing absolute rows and columns. The right side has Euclidean norm at most \(C_t(d+1)^k e^{-q(J)k^2}\) by the factor \(e^{-tr^2}\). Consequently
\[
 \sum_i |a_i|
 \le O_t(k)(d+1)^k e^{3tk^3-q(J)k^2}
 \le e^{-c k^3}
\]
for all large \(k\) and some \(c>0\).

The radial combination \(K^B-\sum_i a_iD_i\) therefore kills the desired high degrees and has scalar \(1+O(e^{-c k^3})\) on the unit. Normalize this scalar to one and multiply by
\[
              \prod_{j=1}^{J-1}\frac{K-\theta_j I}{1-\theta_j}.
\]
This kills the remaining positive degrees through \(2m\), adding \(O(k)\) letters. The polynomial coefficient sum is at most \(\prod_{j\ge1}(1+\theta_j)/(1-\theta_j)<\infty\). Each \(D_i\) has \((d+1)^k\) summands. In fact the coefficient sum with blanks available is \(O_{t,d}(1)\), even after expanding each coordinate in any fixed likelihood basis, since \(e^{-c k^3}\) absorbs any fixed exponential in \(k\). This proves the lemma.

## 4. Uniform row recovery and the critical logarithm

Index a real orthonormal basis of degrees through \(m\) by \(p\), writing \(|p|\) for its degree. As in [Theorem 9, §3](precision.md), for each \(p\) there is a real combination \(F_p\) of length-\(|p|\) words with \(F_p1=\phi_p\), at coefficient cost \(e^{t C_{|p|}+O(1+|p|)}\). Use the identity for \(p=0\). This follows from the pure harmonic powers \((x_1+i x_2)^j\), rotation, and the finite-dimensional frame formula there. All coordinate letters and blanks have fixed expansions in likelihoods.

For \(|q|\le s\le m\), form \(G_q=U_m K F_q^*\). The extra \(K\) makes the adjoint a legal word combination since \(K (A_{i_l}\cdots A_{i_1})^*=A_{i_1}\cdots A_{i_l}K\). Every intermediate degree in \(F_q^*\phi_p\) is at most \(m+s\). Hence
\[
              G_q\phi_p=\langle F_q1,\phi_p\rangle\,1
                           =\delta_{qp}1 .                         \tag{S4}
\]
The maximum length in \(G_q\) is \(b+s\) with \(b=O_{t,d}(\sqrt m)\), and the total coefficient sum is bounded by \(e^{O(m^3)}\).

Replace each letter by its discrete counterpart, decorating the resulting operators by a tilde. Put \(h_p=\widetilde F_p1\) and use the single row assignment \(H(y)=(h_p(y))_{|p|\le m}\) at every scale. All discrete coordinate marks are bounded by the readout constraints, so \(\sup_y\|H(y)\|\le e^{O(m^3)}\). The squared norm of \(\widetilde G_q h_p-\delta_{qp}1\) expands into word probabilities by reversibility and a central blank. The continuum squared norm vanishes by (S4). The absolute coefficient sum is \(e^{O(m^3)}\), even after expansion into the finite likelihood alphabet. Thus the squared norm is at most \(\delta e^{O(m^3)}\). With \(c_{xq}(y)=\widetilde G_q(x,y)\), we obtain
\[
 \left\|\sum_y c_{xq}(y)H(y)-{\bf e}_q\right\|
       \le \pi_x^{-1/2}e^{-L/2+O(m^3)},\quad
 |c_{xq}(y)|\le e^{O(m^3)}\pi_y/\pi_x,\quad
 \sum_y|c_{xq}(y)|\le e^{O(m^3)} .
\]
The last two estimates follow because the absolute kernel of each length-\(a\) word is dominated by a fixed exponential in \(a\) times \(P^a\), and \(P\) is reversible. The support is within \(b+s\) jumps.

These are the estimates required by [Theorem 11, §§2–3](jump-precision.md), with centered spectral upper bound \(e^{-td}\). The common target dimension now equals
\[
           D(s)=\binom{s+d}{d}+\binom{s+d-1}{d}.
\]
At \(n<d\) use \(m=\lfloor cL^{1/3}\rfloor\) and \(s=m\) at a largest-mass site. At \(n=d\) take \(m=\lfloor L^{1/4}\rfloor\), scales \(R_i=8^i R_0\) from \(R_0=32(b+d+1)\) up to \(m\), and \(s_i=\lfloor R_i/(8d)\rfloor\). Now \(D(s_i)-D(s_{i-1})\gtrsim R_i^d\), so the same heavy-set truncation and singular-value count give \(A^d\gtrsim\log L\). For \(n>d\) any nontrivial step needs a jump of at least one spacing. This finishes (S1).

**Exact finite depth.** As a separate consequence, the sharp bound [AP (AP1)](../dcet21/audit_patch.md) extends to the first complete spherical band with \(r=d\). At depth \(N\), take \(m=\lfloor N/8\rfloor\). The squared-norm tests of (S4) use at most \(4m+2b+1\le N\) symbols for large \(N\). Their errors vanish, giving exact common row spans at every site. The nested-cell rank count of AP §3 applies without a mass threshold, with \(D(s)\) as above. The DGJ upper construction through depth \(N\) supplies the reverse bound, also for all mixed gaps in a fixed compact positive time interval. This exact-depth corollary uses no positivity assumption on a finite readout when the measured band words themselves are given.
