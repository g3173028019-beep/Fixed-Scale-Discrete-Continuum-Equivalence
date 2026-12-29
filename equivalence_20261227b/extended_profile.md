# All smoothing thresholds on the explicit rank-two torus

This extends [EM](end_metric.md) from finite Lipschitz functions to arbitrary extended convex functions, including a discontinuous endpoint. It uses the original comparison class. A common positive lower bound on nonzero transition probabilities is not required there. The construction below does not give that stronger lower bound.

## 1. Classification

Fix the metric of [RX](focus_rank_metric_example.md), any of the indicated complete bands and any prescribed finite positive time list of rational rank two. For a comparison through five let
\[
 p(x)=2/(1-x)\quad(0\le x<1),\qquad p(1)=\infty,\qquad
 S_U(x)=\inf\{s\ge0: U e^{-sL}:\mathcal H_2\to L^{p(x)}(\pi)
                                  \text{ is bounded}\}
\]
with empty infimum \(+\infty\). Use the forced pair isometry of [FM](five_mixed_lower.md).

**Theorem XP.** The profiles of the three-dimensional comparisons are exactly the functions
\(S:[0,1]\to[0,\infty]\) satisfying
\[
 \begin{gathered}
       S(0)=0,\qquad S\text{ is convex in the extended sense},\\
       S(x)\ge c x\text{ for all }x\in[0,1]\text{ for some }c>0 .
 \end{gathered}                                                   \tag{XP1}
\]
All such profiles admit one comparison attaining boundedness at each finite threshold separately. Each uses the full cubic lattice at any fixed positive spacing, bounded jumps, all nearest neighbors and loops, positive masses, finite-valued observed labels and commuting positive semidefinite reversible transitions with the complete cutoffs. The least dimension remains three by RX. A single bound on all threshold norms is not asserted.

In particular \(S(x)=+\infty\) for all \(x>0\) is possible. So are the functions \(x\mapsto x\) on \([0,1)\) with any assigned \(S(1)\in[1,\infty]\). No lower semicontinuity at the upper endpoint of the finite domain is required. The necessity of all three conditions including a common positive lower slope is [EM §1](end_metric.md), which did not use an upper bound on the profile. We prove sufficiency.

## 2. Lines specifying the desired function

We need finite coefficients \(a_j,b_j\ge0\) with \(\ell_j(x)=b_jx-a_j\) satisfying
\[
 \limsup_{j\to\infty}\ell_j(x)=S(x),\qquad
 \ell_j(x)\le S(x)\text{ eventually at each fixed }x\text{ where }S(x)<\infty .
                                                                 \tag{XP2}
\]
If the finite domain is just \(\{0\}\), take \(b_j=j,\ a_j=0\). Otherwise let \(r>0\) be its supremum. Take supporting lines at a countable dense set of interior points in \((0,r)\), each repeated infinitely often in one sequence. The slopes are nonnegative by convexity and \(S(0)=0\), the intercepts are nonpositive, and the lines are below \(S\) at every point of its domain. They recover \(S\) at interior points by continuity and local boundedness of slopes. Include also the zero line infinitely often. Interleave one family of additional lines
\[
                b(x-r)+d_b,\qquad b\longrightarrow\infty ,
\]
where \(d_b=S(r)\) if finite and \(d_b=\sqrt b\) otherwise. Start with \(b\) sufficiently large that \(br\ge d_b\). At each fixed point less than \(r\) these lines are eventually negative. At and beyond \(r\) they give precisely the missing value in the limsup. This proves (XP2).

For each line we will choose a finite group of active eigenvectors in \([L_j,L_j+L_j^{2/3}]\), with \(L_j\) very large. A portion of each vector of order \(\exp(-a_jL_j-L_j^{3/4})\) will reach cells of inverse square-root mass of order at least \(\exp(b_j L_j)\). To obtain the low moments exactly, the projections of the finitely many prescribed low columns must be exponentially small throughout the region where that extra cost becomes large. This, rather than a size estimate for individual eigenvectors, is the purpose of the finite triangular changes below.

## 3. A variable mass law compatible with local reversible completion

Use the two positive generators \(\tau_1,\tau_2\) of [FMU §1](five_mixed_upper.md), so each measured time is a nonempty integer combination of these generators. Put \(\tau_*=\min\tau_a\). Retain the FE parameters of [EM §§2–3](end_metric.md) and the high cutoff \(R\) of [FE](five_max.md). Fix the small mean parameter \(t\), the low noises, angle and all fixed slack constants before \(R\) as in FE. Write
\[
 \rho=t^2/(3^3-1),\quad \gamma=-\tfrac12\log\rho,\quad
       \pi_z=\pi_0\exp(-2\gamma\|z\|_\infty-2H((-z_1)_+)),
                                                \quad z\in\mathbb Z^3 .
                                                                 \tag{XP3}
\]
Here \(H\) is a finite, nonnegative, nondecreasing function on the nonnegative integers with \(H(0)=0\), to be specified. The normalized root probability is at least \(1-t^2\), as in FE. The estimates for the root law in FE use this lower bound and the upper bound one.

Choose each nonroot parent by reducing every nonzero coordinate in magnitude by one. Its sup-norm distance to the origin decreases by one, and the mass ratio of child to parent is at most \(\rho\). Use the FE probabilities to the parent, the actual ratio times that probability to each child, and the same Metropolis formula for the other sup-distance-one edges, filling the rest by holding. Detailed balance holds. The parent pullback norm is at most \(\sqrt{(3^3-1)\rho}=t\) in the probability Hilbert space. The remaining off-diagonal part in symmetric counting coordinates has norm at most \(t\). The same holding estimates and the variational argument of FE give positivity as a quadratic form and norm at most \(9t\) off constants. For any edge or loop there is the lower bound in symmetric coordinates
\[
           \widehat B_{zz'}\ge c_t
          \exp(-|H((-z_1)_+)-H((-z'_1)_+)|) .                 \tag{XP4}
\]
Indeed the ratio cost from the base sup norm is bounded by \(e^\gamma\), and each symmetric transition across distinct sites is a fixed positive constant times the square root of the smaller mass divided by the larger. The mean step can have arbitrarily small positive entries. The conditional construction needs (XP4) only on edges carrying nonzero additional motion.

## 4. Main component and choice of the groups

Keep the complete auxiliary low part and the active high part as in RX and EM. Use the masks \(U_0,V_0\), the high secondary targets \(B^p\), the family \(\mathcal Z\) of prescribed inputs of (FE7), and the uniform rapid estimate (FE8). Use any positive integer upper bound \(q=O(R)\) on the number of nonzero prescribed vectors. All estimates below hold for every \(\pi_0\) in the stated range. As in EM §3, retain all auxiliary low inputs for the heat-density estimate. On inactive low inputs use their smooth primary third entries and set their secondary vectors to zero. Only active low inputs contribute to the cross list, giving the linear bound by (EM4) and RX §3. Choose a small fixed \(\epsilon>0\) within the stability margin of FMU.

Let \(D\) be diagonal, with value
\[
                    D_j=\epsilon e^{-a_j L_j-L_j^{3/4}}          \tag{XP5}
\]
on the selected group \(j\), and zero elsewhere. Let \(C_1=(I-D^2)^{1/2}\). As in EM, the main secondary map \(Q_1\) uses targets \(C_1^{-1}B^p C_1^{-1}\), a uniform \(O(\epsilon^2)\) perturbation, and inputs \(C_1 z\) for \(z\in\mathcal Z\). It occupies only cells with first coordinate at least one, with the ordinary exponential law there. Group its slots sufficiently coarsely that its contribution to every high transported eigenvector of energy \(\lambda\) has supremum at most
\[
                           C_{\rm mod} e^{c\lambda/2} .           \tag{XP6}
\]
Here \(c>0\) is any fixed slope in (XP1). This is the proof of (EM6), using the \(O(E)\) active count. All grouping constants can be chosen before \(R\). The extra component \(Q_2\) will act isometrically on the selected groups with zero secondary tuple. The secondary map
\[
                           Qh=(Q_1 C_1h,Q_2 D h)
\]
then has identity Gram and compression \(B^p\) for every measured multiplier.

The following instructions for group \(j\) use only \(q,\tau_*,b_j\) and a fixed \(R\) before choosing its lower energy \(L_j\). Write
\[
 \begin{split}
 K_j&\ge1,\quad K_j\tau_*/4>b_j+2,\qquad
 m_j=qK_j(K_j+1)/2,\\
 T_j&=\lceil 16(1+b_j)/\tau_*\rceil+1,\quad
 N_j=m_j+2T_j+4,\quad l_j=5(N_j+m_j+1) .
 \end{split}
\]
Take the \(K_j\) to be integers. Give this group the negative first-coordinate strip whose positive depth indices \((-z_1)\) are
\[
               [d_j-l_j,d_j+N_j+2]\cap\mathbb Z ,
\]
where \(d_j\) are chosen successively large enough for disjoint strips in the positive integers, with at least one unused index between strips. Let \(r_j=d_j+\lfloor m_j/2\rfloor\). On the \(T_j\) steps immediately after \(r_j\) increase \(H\) by \(b_jL_j/T_j\) per step, and keep it constant otherwise. Thus the total additional increase in this strip is exactly \(b_j L_j\). Put \(H_{j-1}=\sum_{i<j} b_i L_i\). The geometric indices of all strips depend on the chosen lines and \(q\), not on the energy positions.

By increasing \(L_j\) successively, choose \(N_j\) active eigenvectors from the family (EM4) at energies in \([L_j,L_j+L_j^{2/3}]\) above the finite primary taper. Their count is available by the positive linear leading term and \(O_R(\sqrt{L_j})\) counting remainder. Make the groups disjoint and increasing with \(L_j\ge j+R\). We can and do require
\[
       \gamma(d_j+N_j+2l_j+5)+H_{j-1}
             +\log(2+N_j)+j+R \ \le\ \tfrac14 L_j^{3/4}.        \tag{XP7}
\]
All further lower bounds on \(L_j\) below have only finitely many fixed constants for each \(j\). No uniform bound in \(j\) on \(N_j\) or \(b_j\) is needed. After the groups have been specified (XP3) is a well-defined law at every cell. The actual \(z\)'s and the coordinate maps can now be taken for its actual \(\pi_0\).

## 5. Finite paths and the small prescribed vectors

Within group \(j\), use two paths of the **same length** \(l_j\) on each of its \(N_j\) inputs. Write \(L=L_j,\ l=l_j,\ N=N_j,\ m=m_j,\ K=K_j\) in this section. Use the form (U3) of FMU with scalar factor \(\eta_j=e^{-\tau_*L/2}\), target \(\vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta_j\) and a common fixed profile \(p_v=e^{-v}\), \(v\ge0\). All \(\vartheta_{a,i}\le e^{-\tau_*L/2}\). The recurrence and endpoint formula of FMU apply since \(l\) is fixed before \(L\). Its triangular operator \(T\) from EM §4 obeys
\[
        \max_{a,i}\vartheta_{a,i}\|T\|_\infty
               \le C l e^{2l} e^{-\tau_*L/2}\le e^{-\tau_*L/3}
\]
after increasing \(L\). The normalized terminal factors \(F_i\) are bounded below by a fixed positive constant independent of \(j\). The tensor motions commute, are positive semidefinite of norm at most \(5\eta_j\), and intertwine both heat generators on the selected inputs.

Choose an orthogonal map \(O\) on these \(N\) indices by placing first the successive independent vectors
\[
      (F_i z_i\vartheta_{1,i}^h\vartheta_{2,i}^k)_{i\ {\rm in\ group}},
                   \qquad z\in\mathcal Z,\quad h+k<K ,
\]
with \(h,k\) nonnegative, under Gram–Schmidt and then completing with the coordinate basis in order. There are at most \(m\) initial vectors. The \(i\)-th column of \(O\) is supported through row \(i+m\). The adjacent eliminations of FMU §4.2 with prefix \(m\) and one output list isolate every column before \(l\). Use the frame after \(v=\max(v_1,v_2)\) layers on the depth pair \((v_1,v_2)\). The frame is square and all columns continue until the common last depth. The conjugated motions are local in row and depth, each changing by at most one. At final depth the nonconstant diagonal endpoint coefficients act in the isolated coordinates.

At any depth, expand the product of the two recurrence solutions to total degree less than \(K\) in the two \(\vartheta\)'s. All coefficients of the polynomial part depend only on the depth and the common profile. The remainder is bounded by \(e^{-K\tau_*L/4}\) uniformly by summing the two geometric series with parameter \(e^{-\tau_*L/3}\), increasing \(L\) if needed. After the frame rotations the polynomial part for any prescribed vector is supported on rows \(u\le m+v\). Thus the component of \(Q_2Dz\) on this group has at every slot the bound
\[
 |(Q_2Dz)_{u,v_1,v_2}|\le D_j\|z\|_2
 \begin{cases}
   1,&u\le m+v,\\
   e^{-K\tau_* L/4},&u>m+v .
 \end{cases}                                                    \tag{XP8}
\]
Use the row norm one of the moving orthogonal map and the normalized profile bounds. All constants here can be taken uniform by the successive choices of \(L_j\).

## 6. Placement, positivity and exactness

Place the slot at
\[
            \left(-d_j-\left\lfloor (u-v)/2\right\rfloor,
                                     v_1,v_2\right).             \tag{XP9}
\]
The first coordinate is in its prescribed strip. At most two slots of these groups share a cell, because the depths are the last two coordinates and the strips are disjoint. All jumps have sup distance at most one as the difference \(u-v\) changes by at most two. When \(u\le m+v\) the extra height is only \(H_{j-1}\). On all remaining slots it is at most \(H_{j-1}+b_j L_j\). Thus (XP5), (XP7), (XP8) and the choice of \(K_j\) give
\[
           \sup_z\frac{\|(Q_2 D z')_z\|}{\sqrt{\pi_z}}
                        \le C\|z'\|_2\qquad(z'\in\mathcal Z).
\]
In this formula \(z'\) is a prescribed input and \(z\) denotes a cell. The bound is uniform for large \(R\), so (FE14) follows from the rapid decrease of the prescribed input norms.

In a group strip the reciprocal loss in (XP4) is at most
\(\exp(\tau_* L_j/16)\) up to a fixed multiplicative constant. The additional motion norms are bounded by \(5e^{-\tau_*L_j/2}\). Thus their normalized contribution to the entry positivity test of FE §8 is exponentially small, uniformly after multiplication by the polynomial in \(R\) from the conditional labels. All other secondary edges and primary entries retain the original bounds. No extra motion couples the two sides or distinct groups. The low conditional law is unchanged. Consequently one sufficiently large auxiliary \(R\) works simultaneously for all choices made above.

For clarity, (FE16) uses only the cellwise diagonal target tuple and the actual normalized prescribed vectors, including the joint covariance correction. The new slots have zero tuple. The complete secondary isometry still intertwines both diagonal heats, since \(C_1,D\) commute with them. FE §§7–8 and FMU §4.3 therefore give the same killed square discrepancies and the same measured central compressions, with one common conditional law and commuting generators. The complement of the required band stays below each cutoff by the norm bounds on the mean complement and all high motions. The remaining low global levels have their exact heat values. As in FMU the nonempty integer products realize the prescribed list, with positive loops and nearest neighbors and fixed bounded jumps. The finite set of conditional outcomes per cell places the sites on the entire cubic lattice by (FE §8). No lower bound on the smallest positive transition was used.

## 7. Endpoint attainment and equality of profiles

In the final conditional law the contribution of the added component to any selected transported unit eigenvector of group \(j\) has \(L^2\) norm \(D_j\). Its supremum is at most
\[
                 C_{\rm mod} D_j\exp(b_j L_j+ L_j^{3/4}/4)
\]
by the bounded conditional labels and (XP7). For fixed \(x\) with \(S(x)<\infty\), interpolation and \(\lambda_i\ge L_j\) give after smoothing at \(S(x)\)
\[
 C_{\rm mod}\exp((\ell_j(x)-S(x))L_j-3L_j^{3/4}/4).
\]
By (XP2) this is square summable over the selected vectors, using (XP7) for the multiplicities \(N_j\). For \(x>0\) the main component is square summable at this time by interpolation of (XP6) with its \(L^2\) bound and the linear count. Cauchy–Schwarz gives the operator bound. At \(x=0\) it follows directly from the isometry.

Conversely at depths \((0,0)\) choose the last output row \(u=N_j\). Its cell has accumulated the entire \(b_jL_j\) increment because \(\lfloor N_j/2\rfloor\ge\lfloor m_j/2\rfloor+T_j\). Some column of the square orthogonal matrix has modulus at least \(1/\sqrt{N_j}\) in this row. That column has terminal coefficient of modulus at least \(c_0 D_j/\sqrt{N_j}\), since \(F_i\) is bounded below and the group is above the primary taper. Conditional orthogonality prevents cancellation. Hölder on this cell gives
\[
        \log\|Ue_i\|_{p(x)}
           \ge \ell_j(x)L_j-L_j^{3/4}-\tfrac12\log N_j-O(1).
\]
For any finite \(s<S(x)\), (XP2) supplies a subsequence with \(\ell_j(x)>s+\epsilon'\) for some fixed \(\epsilon'>0\). Since \(\lambda_i\le L_j+L_j^{2/3}\), the norm of the smoothed output on this subsequence is unbounded. This also works when \(S(x)=+\infty\). This completes XP. \(\square\)

The profile is a property of a comparison recovered from a fixed measured record. Its full range under (XP1) does not assert the existence of a cubic comparison on an arbitrary smooth source.
