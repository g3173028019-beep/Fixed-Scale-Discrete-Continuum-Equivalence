# DC. Finite orders with uniform resource bounds determine the all-order free minimum

## 1. Statement

Use one nonconstant complete smooth heat band \(V\) through \(\Lambda\), with centered real orthonormal eigenletters \(f_p\). Assume the mixed positive-gap protocol of [F](../dcet2/lead_frame.md), separation \(a>0\), dimension \(n\ge1\), and one comparison for all words in each test. The freely chosen high-rank minimum \(s_\infty\) asks for all orders on some finite positive list of rational rank greater than the candidate dimension. Let \(N_i\to\infty\) be any sequence of finite orders.

**Theorem DC.** Existence at dimension \(n\) in this free question is equivalent to existence of comparisons through the orders \(N_i\) in \(n\) coordinates satisfying all the following bounds.

1. The lists may be chosen independently, each of rank greater than \(n\), or infinite. The **ratio of the largest jump to separation** is uniformly bounded.
2. At least one step per list is at most one fixed \(T<\infty\). No lower time bound, separation of times, upper bound on all times or preservation of rank in the limit is required.
3. Writing \(g_{i,p}\) for the transported probes, for some fixed \(M\) one has
\[
                  \pi_i\{x:\max_p |g_{i,p}(x)|>M\}\to0.           \tag{DC1}
\]
There is no common sup bound on the finite-order labels and no convergence-rate requirement in (DC1).
4. Even weak closed cutoffs are allowed, meaning the common unital band isometry has the prescribed actions and \(P_{i,t}|_{V_i^\perp}\le e^{-t\Lambda} I\) for the transported band \(V_i\). A hidden eigenvector at equality is allowed.

The converse supplies the exact full cutoffs, with a single all-order law and labels on a sufficiently late ray, positive semidefinite steps and a common finite jump bound on each compact subinterval. The free minimum is therefore the first integer \(n\) where the uniform finite-order condition holds. Taking the supremum of the separate unconstrained minima would omit the uniform resource quantifier. For example a torus has finite models on a line at every depth, whereas its nonconstant visible rank \(r\) gives minimum \(r+1\) at all orders.

There is also an assertion on the original models. Along a subsequence choose a convergent reference time per list as in part 2, with limit \(t>0\). A weak all-order model at that time exists with the original jump cap and with labels bounded by \(M\). For every sufficiently large **odd** integer \(m\), the full cutoff at \(mt\) is attainable on precisely these same sites, masses and labels with jump cap multiplied by \(m\). For positive semidefinite input steps all sufficiently large even integers also work, preserving positive semidefiniteness. If a common finite or arbitrary prescribed set of steps occurs in all the lists, one may retain them all in the weak conclusion and dilate them all by the same integer in the exact conclusion, with mixed observations. No conclusion at an unaltered prescribed early time with a possibly newly occupied hidden endpoint is implicit.

## 2. Passage to a limit without uniform bounds on products

Necessity follows by restricting the all-order comparison. For sufficiency take an independent sublist of size \(n+1\) or use the infinite-list interpolation. By [DF §1](depth_lower.md) the evaluation rows of the reached isometries \(J_i\) on \(W_{j_i}\), \(j_i=\lfloor N_i/2\rfloor\), have at most \(K\) distinct energies for one fixed finite \(K\), depending only on dimension and the jump ratio. This conclusion uses no lower bound on the determinants of interpolation matrices. [DS](depth_short.md) now bounds every listed time below by some \(\tau>0\) for all sufficiently large \(i\). Thus the chosen reference times have a subsequence tending to \(t\in[\tau,T]\). Use symmetric counting coordinates with \(\alpha_{i,x}=\sqrt{\pi_{i,x}}\).

For this reference step \(P_i\), the centered spectral upper bound is at most \(\theta=e^{-\tau\lambda_1}<1\) with \(\lambda_1\) the first positive energy. Put the atoms in decreasing order of mass, padding by zero. The [R2 concentration lemma](../dcet2/recognition.md) gives a uniform tail tending to zero. In detail, put \(D_k=\lceil(1+2kA)^n\rceil\) with \(A\) the uniform jump ratio and \(\eta=(1+\theta)/2\). For a fixed \(k_0\) with \(D_{k_0}\eta^{2k_0}\le1/2\) the largest mass is at least \(b=1/(2D_{k_0})\). The mass after the largest \(D_k\) slots is at most \(\eta^{2k}/b\). These follow by taking powers of the lazy step, whose centered norm is at most \(\eta\), comparing support size to the squared row norms, and applying the centered estimate from the largest atom to the indicator outside its radius-\(k\) ball.

Use diagonal extraction of amplitudes, matrix entries and all entries of the contractions \(J_i\Pi_{W_{j_i}}\) on a fixed orthonormal basis of finite spectral vectors of \(W=\overline{\bigcup_j W_j}\). Every such basis vector is in \(W_{j_i}\) eventually, by finite multiplicity and the increasing exhausted spaces. The same extraction may include all finite or countably many fixed steps. For arbitrary fixed time sets use a subnet in the compact product of the entry intervals. Limit statements below involve only finitely many named steps at a time. Then \(\alpha_i\to\alpha\) strongly by the mass tails, \(\|\alpha\|=1\). Retain the slots \(X\) of positive limiting mass. At each such slot the labels eventually satisfy the bound \(M\) by (DC1) and converge after extraction. Let \(J:W\to\ell^2(X)\) be the coordinatewise limit restricted to those slots. It is a contraction by finite partial sums and density, with \(J1=\alpha\) and \(J f_p=D_p\alpha\).

Each step has a symmetric entrywise nonnegative contraction limit on the retained slots. For a retained \(x\), the bound \(0\le P_i(x,y)\le\alpha_{i,y}/\alpha_{i,x}\) gives strong convergence of that row after zero extension. This remains true after multiplying it entrywise by a transported letter, which is the important extra issue here. In probability coordinates the fourth record and Jensen give
\[
    e^{-2t_i\lambda_p}g_{i,p}^2
         \le P_i^{\rm prob} g_{i,p}^2
         = U_i e^{-t_i L} f_p^2 ,
   \qquad
    \sum_y\pi_{i,y}|g_{i,p}(y)|^4
              \le e^{4T\lambda_p}\|f_p^2\|_2^2 .                 \tag{DC2}
\]
Here \(U_i\) is the half-space isometry in probability coordinates. For the second bound use only the reference step, so the same estimate controls the labels of every other named step. For every set \(E\) of slots,
\[
 \sum_{y\in E}|P_i(x,y) g_{i,p}(y)|^2
   \le \alpha_{i,x}^{-2}
       \big(\sum_y\pi_{i,y}|g_{i,p}(y)|^4\big)^{1/2}
       \pi_i(E)^{1/2}.                                           \tag{DC3}
\]
Consequently both the ordinary and marked rows converge strongly at a retained \(x\), losing no contribution from vanishing slots. The same proof works on a varying bounded reference time for any sequence of comparisons through four or more observations.


Pair these rows with the weakly convergent half columns. At a fixed finite spectral input \(v\), both \(v\) and \(f_pv\) belong to some fixed \(W_a\), with the latter allowed an additional level. Strong continuity of smooth heat and boundedness of \(J_i\) justify the varying time. The two limiting operator identities are
\[
              PJ=J K_t,\qquad P D_p J=J K_t M_p .
                                                                    \tag{DC4}
\]
They extend from the dense finite spectral vectors since the limit labels are bounded. Thus no assertion that all absolute path products have uniformly integrable tails is needed. In particular \(P\alpha=\alpha\). In (DC2) the low columns \(\alpha_i g_{i,p}\) have uniformly small squared tails by the same estimate as (DC3). They converge strongly. The weak spectral inequality therefore passes to the limit by testing finitely supported vectors and taking the strong limits of the finite band columns.

## 3. Automatic norm recovery and the geometry

There is no loss of Gram rank on the other limiting columns. Indeed \(G=J^*J\) commutes with \(K_t\) by the first identity in (DC4). Moving \(P\) across the second gives
\[
        K_t J^*D_p J=G K_t M_p=K_t G M_p .
\]
Injectivity gives \(J^*D_pJ=G M_p\). Symmetry gives \(M_pG=G M_p\). The stationary line is simple and \(G1=1\) by normalization. The propagated words are cyclic on \(W\), so \(G=I\). The same argument works over an arbitrary family of retained fixed steps using just the one reference. Since any \(K+1\) nonzero level entries at a fixed row would persist in sufficiently late approximants, the limiting support count remains at most \(K\).

The positive support of the reference step is connected by the centered upper gap. Every finite subgraph of the union of retained positive supports admits the old placement bounds by choosing one witnessing step for each edge and passing to a sufficiently late approximant. Rooted compactness as in R2 gives one simultaneous placement with the old bounds. The identities (DC4) and Gram rule now give the weak all-order model. [DP](depth_repair.md) repairs every stated dilated cutoff while keeping the labels and masses. Finally a single reference step and its row bound already give the signed test of F, with the absolute bound following from bounded limiting marks and \(P\alpha=\alpha\). This proves the full late-ray assertion at the same dimension. \(\square\)

## 4. When the mark condition is automatic

If the original band admits a positive definite quadratic form \(Q\) with \(F^\top Q F=1\) pointwise, the reference step gives \(P_i^{\rm prob}(G_i^\top QG_i)=1\). Jensen applied to this quadratic form gives
\[
           (D(t_i)G_i)^\top Q (D(t_i)G_i)\le1,\qquad
              D(t)=\operatorname{diag}(e^{-t\lambda_p}).
\]
Thus the reference upper bound on time implies a uniform mark bound automatically. More generally it suffices that \(F^\top Q F=c+b^\top F\) with \(Q\) positive definite, by completing the square in \(D(t_i)G_i\). For a homogeneous complete band the sum of the squared normalized letters is constant by invariance. For bounded-support atomic laws in the sense of (DC1) no polynomial relation is needed.

If there is a common upper margin below the complementary cutoff for each fixed step separately, or if no limiting model in the argument can have an endpoint eigenvalue off the band, the original undilated prescribed times work directly. A sufficient weaker uniform condition for a countable fixed list is tightness at the endpoint on every positive limiting slot in the following sense. For each step with cutoff \(\beta\) and rank projection \(Q_i\) off the measured band, require for each retained \(x\)
\[
    \lim_{k\to\infty}\limsup_{i\to\infty}
           \left\|\left(\frac{I+P_i}{1+\beta}\right)^k Q_i e_x\right\|=0 .
\]
The norm inside the limit passes for fixed \(k\) by strong convergence of columns at retained sites and contractions. Spectral convergence of these powers on the limiting complement gives precisely zero projection at \(\beta\), since all retained coordinate vectors are tested. This condition is necessary along any convergent subsequence yielding an undilated complete cutoff, though not required for the free minimum.
