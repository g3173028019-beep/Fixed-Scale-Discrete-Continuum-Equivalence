# Sharp rank bounds for simultaneous affine central inputs

**Theorem NA.** For every closed connected smooth four-manifold, finite nontrivial complete Laplace band and fixed finite list of positive times of rational rank two, there is a common comparison through five at all positive mixed gaps with the following properties.

* The model is on the full lattice of dimension **five**, at any prescribed nonzero spacing, and the steps commute on the entire space. They are positive semidefinite, reversible and stochastic, with common stationary masses, bounded jumps, positive loops and nearest-neighbor probabilities, a common floor on positive entries and the required complete cutoffs. The observed labels have finite image.
* Let \(U\) be the full smooth isometry, \(g_1,\ldots,g_m\) the real nonconstant observed basis labels and \(g_0=1\). Fix any \(A,L>0\). For \(D\ge1\) consider the entire set
\[
  \mathcal C_D=\left\{\sum_{j=0}^m M_{g_j} U v_j:
                 v_j\in L^2(Y),\
            \left\|\sum_{j=0}^m M_{g_j} U v_j\right\|_\infty
                                                \le e^{AD}\right\}.
                                                                    \tag{N1}
\]
A single subspace of dimension \(O_{A,L}(D)\) approximates every member in stationary \(L^2\) to error \(e^{-LD}\). Only the final affine sum is required bounded. There is no bound on the coefficients, the norms of the separate inputs or the number of different lifts tested. The same assertion holds for the preimages \((v_j)\) in the smooth direct sum, up to inclusion of the fixed finite low space.
* The set of all \(P_\alpha w\), \(w\in\mathcal C_D\), for **all** words \(\alpha\) in the time list, including the empty word, admits a common approximation of dimension \(O_{A,L}(D^3)\) with error \(e^{-LD}\). These bounds persist after any common physical restriction, including an arbitrary exterior region. The first bound also holds for the four-coordinate construction [FA](focus_rank_smooth_amplitudes.md) with a permissible choice of conditional probabilities there. For that model the second bound holds if one uses two chosen steps in a fixed block order, without assuming that arbitrary reorderings agree off the measured space.

**Sharpness for the actual lifted columns.** For each time list one can take the smooth four-torus source of [TX](focus_rank_lower_exact.md), and the globally commuting model of NA for this same source. Take \(g=g_1\) for the first mode. At arbitrarily large \(D\) there are \(O(D)\) actual inner sums \(s\asymp\sqrt D\) and \(O(D^2)\) actual outer words \(u\) of length \(O(D)\) such that for the uncompressed column operator
\[
                       \mathscr W_D=(P_u M_g P_s g^2)_{u,s}
\]
and constants \(0<a<b,\ c,C>0\),
\[
        s_{\lfloor cD^3\rfloor}
           \left({\bf1}_{B_{\lceil bD\rceil}(o)\setminus B_{\lfloor aD\rfloor}(o)}
                           \mathscr W_D\right)\ge e^{-CD}.        \tag{N2}
\]
Here \(s_k\) denotes singular value, counting multiplicities. The same lower bound holds with \((I-UU^*)\mathscr W_D\) in place of \(\mathscr W_D\), after changing constants. The projected columns \(UU^*\mathscr W_D\) themselves have only \(O_{C'}(D^{3/2})\) singular values above \(e^{-C'D}\) for any fixed \(C'>0\).

These estimates identify a limitation of the proposed dimension test. Even the family of **all** bounded affine central lifts can have only linear stable input rank. Its two-clock physical orbit can saturate cubic stable rank before projection, including at distances of order \(D\). The rank at exponential accuracy of these columns or of their Gram matrix cannot by itself give a universal supercubic lower bound. The result does not construct a three-coordinate comparison. It leaves open whether that geometry imposes further restrictions on the unmeasured components.

## 1. A commuting realization with an unfolded terminal row

We use the two generating times \(\tau_1,\tau_2\) of [FMU, Section 1](five_mixed_upper.md). The original times are nonnegative integer combinations of these generators, and we take the corresponding products of the commuting steps. Use the auxiliary low cutoff \(R\), fixed eventually, masks \(U_0,V_0\), \(q=m|I|=O(R^2)\) prescribed vectors \(z\in\mathcal Z\), and high indices \(i\ge1\) of FMU Section 4 and [FE, Sections 2–3](five_max.md). The multiplier tuple on the secondary space has the prescribed high compressions \(B^p\) of (FE6). The lower bound \(V_0\ge(\sin\theta_0) I\) holds and \(V_0=I\) outside a fixed finite prefix of the high space.

Use FMU's product of two orthogonal paths at input \(i\), with common ending depth
\[
         l_i=Bq+(B+1)i,\qquad
         p_0=1,\quad p_v=\epsilon_0 e^{-\alpha\sqrt v}\quad(v\ge1),
         \qquad b_v=p_v/p_{v-1}.
\]
The integer \(B\) for the row schedule below is chosen sufficiently large using only the size of the fixed alphabet and the packet count. Use the two commuting coordinate matrices \(\eta\) times (U3) of FMU. Their individual norms are \(\le5\eta\) and their input eigenvectors in direction \(a=1,2\) have coordinates
\[
       F_{a,i}p_v y_v(\vartheta_{a,i}),\qquad
                \vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta ,
                         \qquad F_i=F_{1,i}F_{2,i}.
\]
Here \(y_0=1\), \(F_i\) are uniformly bounded below and can be fixed arbitrarily close to one as in (U4). All statements about positive endpoint corrections and the common infinite auxiliary paths of FMU still apply for these lengths, which satisfy \(l_i=O(q+i)\).

Use the finite alphabet and positive effects of FMU Section 4.1. Choose each effect's output coordinates by adapting to the following list after applying its square root. Include \(e_i\) at score \(i/q\), \(Fz\) at score one, and
\[
                (F_i z_i e^{-(k_1\tau_1+k_2\tau_2)\lambda_i})_i
                   \qquad(k_1,k_2\ge0,\ n=k_1+k_2\ge1)
\]
at score \(n^2\) for each \(z\in\mathcal Z\). Order by score, skip dependencies and interleave the finitely many effect outputs. Since \(\sum_{n\le\sqrt T}(n+1)=O(T)\), the resulting terminal isometry \(O\) has the three support properties
\[
            Oe_i:\ u\le B(i+q),\qquad
            OFz:\ u\le Bq,\qquad
            O(\text{degree }n\text{ packet}):\ u\le Bq n^2 .
                                                                    \tag{N3}
\]
Write \(F=\operatorname{diag}(F_i)\). The score count fixes \(B\) before the path parameters and the final cutoff. The effect estimates apply unchanged since only coordinates have been chosen. Let \(\mathcal D_p\) be the diagonal alphabet at the terminal, zero on other depths. One useful quantitative consequence of the two signed coordinate effects of FMU is
\[
                    \|\mathcal D_p O x\|^2
                         \ge \frac{\kappa^2\delta}{2m}\|x\|^2 .    \tag{N4}
\]
Indeed those two effects add to \(\delta I/(2m)\) and carry values \(+\kappa,-\kappa\) in coordinate \(p\).

At depth \({\bf v}=(v_1,v_2)\) use \(v=\max(v_1,v_2)\), the successive adjacent row rotations \(W_v\) of [MD, Section 3](mixed_device.md), and remove ended rows. The recentered index is \(u'=u-\#\{i:l_i<v\}\). This is the change of rows of FMU Section 2, with the same unitary extension on the infinite auxiliary paths when \(O\) is not onto. The isolated column \(i\) has reached row \(i\) by depth \(l_i\). The displacement of \(u'\) at any step is at most two and each depth displacement at most one. Both steps undergo one common unitary conjugation, so commutation is exact. Denote the resulting secondary input isometry by \(Q\).

We need stronger localization than (U6) to place the row without folding it. At the active positions,
\[
            |(Qz)_{u',{\bf v}}|
                     \le C\|z\|\exp[-c(\sqrt v+u'/q)]
                                       \quad(z\in\mathcal Z).    \tag{N5}
\]
Here is the path calculation. The recurrence in (U4) shows that \(y_v(\vartheta)\) is a polynomial of degree at most \(v\), with constant term one. For \(v\ge1\), the coefficient of degree \(k\) in every \(y_j\) through depth \(v\) has absolute value at most
\[
                   \big(C_{\epsilon_0} v e^{2\alpha\sqrt v}\big)^k.
\]
In fact summing the recurrence gives
\[
 y_j=1-\vartheta\sum_{r<j}p_{r+1}^{-2}
                                    \sum_{s\le r}p_s^2 y_s ,
\]
and induction on \(k\) gives the bound using \(\sum_s p_s^2<\infty\). On an active input \(v\le l_i\) and \(\vartheta_{a,i}\le e^{-c_0(R+\sqrt i)}\). Taking \(\alpha\) small and then \(R\) sufficiently large after \(\epsilon_0\), the sum of the absolute degree-\(n\) terms of
\(y_{v_1}(\vartheta_{1,i})y_{v_2}(\vartheta_{2,i})\) is at most \(e^{-c_1 n(R+\sqrt i)}\) for \(n\ge1\). The factor \(n+1\) is absorbed by decreasing the fixed exponent.

An active row of \(W_vO\) has norm at most one and vanishes on every ended input. By (N3) and (MD4), its contributing indices satisfy \(u'\le C(i+q)\). Thus
\[
                  R+\sqrt i\ge c_2\sqrt{1+v+u'/q}.
\]
A degree-\(n\) term at this row is the corresponding packet times a scalar, evaluated by the moving row, with no need to omit ended indices in using its support estimate. Hence for \(n\ge1\) it vanishes unless \(u'/q\le C(1+n^2)\). Cauchy–Schwarz against the absolute row entries bounds the sum at that degree by \(\|z\|e^{-c_3 n\sqrt{1+v+u'/q}}\). The constant term, multiplied by \(p_{v_1}p_{v_2}\), is supported on \(u'\le Cq\) by (MD4) and costs \(O(e^{-\alpha\sqrt v}\|z\|)\). Summing the remaining exponential estimates proves (N5).

Use cells in five coordinates with raw addresses
\[
             \left(\lfloor(u'-1)/q\rfloor,\,
                         \gamma_2(v_1),\,\gamma_2(v_2)\right),
\]
where \(\gamma_2\) is the injective nested traversal of FE Section 6 with norm \(\le3\sqrt{1+v_a}\) and unit displacements. Divide by a sufficiently large fixed integer \(J\), take floors and translate the first coordinate by one to avoid the root. Each cell has at most \(qJ^5\) slots, and all secondary motions have cell displacement at most one in sup norm. The exponential mass cost in (FE5) is absorbed by (N5) by taking \(J\) large enough. The remaining polynomial loss in \(R\) is paid by (FE8). This gives (U7).

Complete the commuting stochastic construction exactly as in FMU Section 4.3. The diagonal multipliers vanish off the terminal and satisfy the exact high compression there because the terminal input is \(OF\). The low, primary and secondary split is common, with the same mean motion at both generators. The conditional estimates use the rapid cross-coefficient bound just proved and the secondary operator norms \(\le5\eta\). The positive heat-density margin and the uniform bound below the cutoff on the complementary channels are unchanged. This gives the stated full lattice and step properties and the fifth identities. In the secondary conditional law make the additional permissible choice in Section 2 below.

## 2. Affine cancellation cannot enlarge the stable seed dimension

Use [FE, Section 7.2](five_max.md). Since zero is interior to the full-dimensional convex hull of the \(v_l\) in (FE3), choose the coefficients \(\gamma_l\) representing zero strictly positive for every \(l\). Indeed first allocate a sufficiently small equal positive mass to all the points, then represent the small residual target with the remaining mass. Increase the fixed cutoff until the covariance error \(G_x\le\delta I/2\) on every secondary cell. The conditional matrices of that section then obey
\[
                        H_{l,x}\ge \gamma_l\delta I/2 .
\]
Let \(Y_j=g_j\), \(Y_0=1\). The secondary label vector at cell \(x\ne0\) is the sum of a term \(F_x\) and
\(\sum_l\sqrt{W_l} H_{l,x}^{1/2}\omega_l\), with independent centered sign vectors \(\omega_l\). They are independent of the low labels, \(W_l\) and \(F_x\). The weights have expectation one and
\(\mathbb E(W_l Y_j)=r(v_l)_j\) for \(j\ge1\), with \(r\) from FE.

For a tuple in (N1) let \(t_{j,x}=(Q V_0 v_j^{\rm high})_x\) be its normalized secondary coordinates. Write \(w=\sum_j Y_j Uv_j\). Conditional variance in just the independent signs, followed by Jensen for each probability weight \(W_l\), gives
\[
 \begin{split}
    \pi_x\,\mathbb E_x |w|^2
        &\ge \sum_l\mathbb E_x\left[W_l
              \left\|H_{l,x}^{1/2}\sum_{j=0}^m Y_j t_{j,x}\right\|^2\right]\\
        &\ge c\sum_l\left\|t_{0,x}
                    + r\sum_{j=1}^m(v_l)_j t_{j,x}\right\|^2
         \ \ge c'\sum_{j=0}^m\|t_{j,x}\|^2 .                    \tag{N6}
 \end{split}
\]
The last inequality uses the affine spanning of the finite vectors \(v_l\). Terms involving only low labels are independent of these signs, so arbitrary cancellations with them cause no loss. This argument works for complex coefficients as well.

At the terminal depth the slots of these vectors are precisely \(O F V_0 v_j^{\rm high}\). All rows beyond \(u>N\) there lie in cells with first coordinate at least \(cN-C\), with all constants now for one fixed completed model. The total mass of these cells is \(\le C'e^{-c'N}\) by the geometric stationary law. Summing (N6) over these whole cells gives
\[
            \sum_{j=0}^m
              \|{\bf1}_{u>N} O F V_0 v_j^{\rm high}\|^2
                                  \le C e^{2AD-c'N}.             \tag{N7}
\]
Take \(N=\lceil K_{A,L}D\rceil\) sufficiently large. The map \((F V_0)^{-1}O^*\) is a bounded left inverse of \(O F V_0\). Apply it to the first \(N\) terminal entries of each input and retain all low modes. This gives a fixed \(O_{A,L}(D)\)-dimensional smooth input space approximating the entire tuple with any required \(e^{-LD}\) accuracy. The sum map \((v_j)\mapsto\sum M_{g_j}Uv_j\) is bounded from the Hilbert direct sum, proving the assertion before projection.

Exactly this proof applies in [FA](focus_rank_smooth_amplitudes.md), where the terminal row is also unfolded. The extra choice of positive \(\gamma_l\) and the smaller covariance error leave all the moment and norm inequalities there intact.

For the translates in NA, the two commuting generator steps have a common strict contraction bound \(\rho<1\) off constants by their cutoffs and positivity. Any product of generator length more than \(C_{A,L}D\) maps \(w\in\mathcal C_D\) to within \(e^{-LD}\) of its mean, since \(\|w\|_2\le e^{AD}\). The other words give \(O_{A,L}(D^2)\) distinct exponent pairs. Sum the images of the same \(O_{A,L}(D)\)-dimensional approximating space under these contractions, adding the constants. For FA and a fixed block order, there are again only \(O_{A,L}(D^2)\) such words and the same contraction estimate applies to the two listed steps. No physical projection to the smooth subspace is used in either count.

For a polynomial-size matrix of these translated columns, a uniform column error costs only the square root of the column count in operator norm. In particular the upper bound also controls the rank of simultaneous matrix-valued Gram tests at exponential tolerance. It continues to hold after taking linear combinations of translated columns with coefficient \(\ell^1\) cost at most \(e^{C D}\), by increasing \(L\) in the estimate. There is no such coefficient requirement **within** the affine lifts (N1).

## 3. Actual smooth inputs that saturate the linear count

Use [TX](focus_rank_lower_exact.md) at \(D=K^4\), and the two independent listed times fixed in that proof. Write \(f=f_1\), \(g=Uf\). The actual inner matrix \(V_{\rm in}=(K_s f^2)_s\) has \(\gtrsim D\) singular values above \(e^{-C D}\) along this sequence. For completeness, TX gives \(cD^{3/2}\) stable directions at inverse cost \(e^{C_0D}\) among columns \(K_u M_f K_s f^2\) with \(O(D^{1/2})\) distinct outer sums. Replacing \(V_{\rm in}\) by a truncation at rank \(c'D\) gives rank \(O(c'D^{3/2})\) on the larger matrix, and error at most \(O(D^{1/4})\|f\|_\infty\) times the inner operator error. The asserted lower bound follows by taking \(c'\) small and the exponent constant sufficiently large. There are \(O(D)\) actual inner sums in this argument. Their lengths are \(O(\sqrt D)\).

Discard the fixed low and primary input components by taking a kernel in the stable input space, losing only a fixed dimension. Hence we have a smooth subspace \(V_D\) of dimension \(\ge c_0D\) entirely beyond that prefix, with \(V_0=I,\ U_0=0\) on it. Its inclusion is implemented by a coefficient map of norm \(\le e^{C D}\) from \(V_D\) into the original \(s\)-index space, using the singular inverse. In the atomic model the corresponding lifts are \(Uv=\sum_s d_s P_s g^2\), with \(\|Uv\|_\infty\le e^{C'D}\|v\|\) by the exact positive pair identities. In particular these are true input combinations at the known fixed increments.

On such an input \(v\), the orthogonal projection of \(M_g Uv\) onto the full secondary channels in normalized coordinates is
\[
                  \mathcal D_1 O F v\quad\text{at }{\bf v}=(0,0),
                           \qquad 0\quad\text{elsewhere}.        \tag{N8}
\]
Indeed the conditional covariance identity (FE16) gives the diagonal multiplier \(\mathcal D_1\) there, and this tuple was set to zero off the terminal. Other low or unused channels are orthogonal to the secondary system and cannot affect its propagation. By (N4), the terminal map in (N8) is bounded below uniformly on \(V_D\).

## 4. The uncompressed cubic rank and its annular form

Undo the common row changes on the secondary space only. In the coordinates of the product of paths the terminal space is the sum of the scalar input coordinates \(i\) and the auxiliary multiplicity space \((\operatorname{ran}O)^\perp\), with terminal depth zero. Choose \(T=\lfloor c_1D\rfloor\) with \(c_1>0\) sufficiently small. Impose that (N8) in this frame has zero components on labels with \(l_i\le T\). Since \(l_i\) grows linearly, this costs \(O(c_1D+1)\) dimensions. There remains a subspace \(V_D'\) of dimension \(\ge c_0D/2\). Write \(J_0:V_D'\to\mathcal K\) for the transformed terminal map into the surviving multiplicity space, including the infinite auxiliary paths. It has least singular value bounded below by a fixed \(c_2>0\).

For each surviving label the two scalar tridiagonal steps, up to degree \(T\) from the terminal, have identical coefficients for that generator across all labels. This follows from (U3), since any endpoint change is past depth \(T\). The adjacent entries have absolute values \(\eta b_v\) with a strictly positive lower bound for the one fixed model, since \(b_v\ge\epsilon_0 e^{-\alpha}\). Diagonals and off-diagonals are bounded. Thus for each generator, the matrix sending coefficients of the powers \(0,\ldots,T\) to the corresponding path vectors from depth zero has least singular value at least \(e^{-C T}\). Indeed recursively express the coordinate \(e_{v+1}\) as
\[
           e_{v+1}=\frac{(S-d_v)e_v-a_v e_{v-1}}{a_{v+1}}
\]
with \(S\) the scalar step, \(d_v\) its diagonal, \(a_v\) the last coupling and \(e_{-1}=0\). The coefficient sums of the polynomials in \(S\) on \(e_0\) grow at most geometrically by the uniform bounds. These polynomials supply an inverse on the first \(T+1\) coordinates. The two-direction matrix is their tensor product, still bounded below by \(e^{-C'T}\).

Take nonempty words formed with the two independent **listed** times, with each listed exponent between 1 and \(\lfloor c_3D\rfloor\). Fix \(c_3>0\) sufficiently small that both resulting generator exponents are at most \(T\). Rational independence of the selected times makes the integer map of exponent pairs injective. Restriction to these \(\asymp D^2\) columns preserves the least singular value bound just proved. The secondary projection of the propagated column operator on the orthogonal direct sum of the corresponding copies of \(V_D'\) is, in the original path coordinates, exactly this restricted tensor matrix tensored with \(J_0\). It has at least \(c_4D^3\) singular values \(\ge e^{-C_4D}\). This is a lower bound on the physical matrix before projection to the measured space.

To locate these directions spatially, return to the actual moving rows and recentered addresses. All the secondary output slots considered have \(0\le v_1,v_2\le T\) because the two path powers each have degree at most \(T\). On each depth slice, at most \(C(1+aD)\) row slots can be in whole cells meeting \(B_{\lfloor aD\rfloor}(o)\). This follows from the unfolded first address, fixed grouping and bounded spatial jumps. Hence deleting the secondary slots of all such cells costs at most
\[
                    C(1+aD)(T+1)^2
\]
in rank. For \(a\) sufficiently small this is below \(c_4D^3/2\) for large \(D\). The remaining normalized slot functionals are orthonormal on whole outside cells, so the lower singular bound there is also a lower bound for the restriction of the full physical operator to the exterior. No cancellation with other channels inside a cell can invalidate this restriction argument.

The transition from the original \(s\)-columns to \(V_D'\) uses the same coefficient map in each outer block and has norm at most \(e^{C D}\). Removing it by the singular-value product bound therefore proves the exterior version of (N2) on the actual raw matrix. Each raw column has supremum at most \(\|g\|_\infty^3\). The lazy gapped-step tail estimate of [FM](five_mixed_lower.md) makes the norm of all these columns outside \(B_{\lceil bD\rceil}\) at most \(C D^{3/2}e^{-c bD}\). Take \(b\) large enough to obtain (N2).

Finally, \(\Pi\mathscr W_D=U(K_u M_f K_s f^2)_{u,s}\) with \(\Pi=UU^*\). The uniform upper bound of [TR, Section 1](focus_rank_lower_fourier.md) gives a rank \(O_{C'}(D^{3/2})\) approximation to this matrix at any error \(e^{-C'D}\), including after physical restriction. Subtract this approximant from (N2), using \(C'>C+1\). The rank loss is negligible compared with \(D^3\). This proves the asserted hidden annular bound. \(\square\)

## 5. Where the obstruction applies

The Gram matrix of the raw three-factor lifts uses sixth observations. Its compression is forced by five observations, and the difference is positive semidefinite by (LP1) of [LP](focus_rank_lower.md). The construction above realizes cubic stable rank in the unmeasured part with commuting, positive semidefinite Markov steps. Thus a larger family of affine starting columns does not force the uncompressed rank past cubic order. An exact pointwise bound on the affine starting sum is already allowed, even if separately normalized constituents were enormous.

An argument using an unbounded coefficient budget **after** different translations, extra information on common spatial boundary flux, or identities beyond the fifth array would concern a different test. Also, positive semidefinite Gram order alone cannot bound the hidden discrepancy above. The statement here is a sharp failure of this simultaneous stable-rank strategy, with no decision on unrestricted realizability in dimension three.
