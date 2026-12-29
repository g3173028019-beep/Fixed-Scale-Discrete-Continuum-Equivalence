# Compact-time dimension adds the largest visible exponents before rounding

Use the protocol of [P1](product.md). Products of existing comparators only give sums of their integral dimensions. Here one can add the underlying real exponents first, even at order five. An arbitrarily large number of factors can participate.

**Theorem PT.** Take \(k\ge1\) spheres of [PW](product_weights.md) with arbitrary real \(p_i\ge2\), and optionally \(l\ge0\) round circles as in [PS](product_sorted.md). Use a common choice of generic relative energy scales near one to separate all distinct sums of sphere energies on the active tensor lines. For \(m=1\) take the complete cutoff \(5/2\), and for \(m=2\) with \(k\ge2\) take the complete cutoff 5. Both embed the product. Write
\[
       p_{(1)}\ge p_{(2)}\ge\cdots\ge p_{(k)},\qquad
       P_m=\sum_{i=1}^m p_{(i)},\qquad N_m=\lceil P_m\rceil .
\]
For every infinite compact set of strictly positive times, with one comparison and a uniform jump bound,
\[
                         n_4=n_5=N_m .                           \tag{PT1}
\]
The same formula holds for every finite list of rational rank \(r\ge N_m\). For all finite lists,
\[
         \min(r,N_m)\ \le n_4\le n_5\le \min(r+m-1,N_m).         \tag{PT2}
\]
For \(m=2\) and \(2r<p_{(1)}\), the lower value at **five** improves to \(r+1\). The upper comparisons can have commuting positive semidefinite steps and full lattices at any positive spacing, with positive loops and nearest neighbors, a uniform positive floor on positive entries and finite-image observed labels.

For instance, \(k=2\) and \(p_1=p_2=2.4\) give compact-time minima 3 and 5 at the two cutoffs on one fixed four-manifold. Tensoring the two separate three-dimensional models would use six coordinates. Arbitrarily many further spheres with exponents \(\le 2.4\) leave these two minima unchanged. For \(m=2\), (PT2) leaves a one-coordinate ambiguity in the uncovered finite ranks.

## 1. Lower bounds and the relevant sectors

On each sphere use local states of types \(0,1,2\) for the constant, the first odd triple and a positive even eigenline, respectively. On a circle use the constant, first harmonic and second harmonic, assigning the same types. Denote by \(\mathcal H\) the span closed in \(L^2\) of tensor lines whose total type is at most \(2m\), using real orthonormal bases. It reduces every heat operator and contains all observed pair products. Indeed each nonunit occurrence costs one unit of support in one observed letter, and a local product of two first letters is of type 0 or 2. The complete band is exactly the products of first letters on at most \(m\) distinct factors, together with the unit, by the energy gap in [PS §1](product_sorted.md).

For the lower bound take the \(m\) spheres with largest exponents. The observed product of their first probes, squared, has separated spectral coefficients of magnitude at least \(e^{-CT}\) on \(\gtrsim T^{P_m}\) distinct energies for large \(T\). Indeed on sphere \(i\) take the first \(\lfloor T^{p_i}\rfloor\) high even lines using (PW2) and the linear eigenvalue count. Multiply their coefficients. Consequently (P3) fails at every positive integer \(n<P_m\), and [FTS](../equivalence_20261227b/five_mixed_four.md) gives the asserted four-observation lower bounds. The stronger small-rank five-observation bound is [PS §5](product_sorted.md) on the selected two factors. The \(r+m-1\) upper bound is PS §§2–3, which use only the fixed low-band and parity structure.

We give the common \(N_m\)-coordinate upper bound on an arbitrary compact interval \([t_*,t^*]\subset(0,\infty)\). For a large auxiliary cutoff \(R\), keep the entire ambient low rectangle in which every local energy is \(\le R\). A high tensor in \(\mathcal H\) has high sphere set
\[
                         A=\{i:\lambda_i>R\},\qquad 1\le |A|\le m .
\]
All high entries are positive even. Write \(j_i\ge1\) for the index of a high entry within the even list **above** \(R\). By (PW2) and linear counting, for all large \(R\) the coefficients of every local product of two first letters obey
\[
       |\langle \phi_{i,j_i},f_{i,a} f_{i,b}\rangle|
                  \le C e^{-c(R+j_i)^{1/p_i}} .                 \tag{PT3}
\]
All constants can be chosen uniform over the finitely many factors.

**Interaction bound.** If \(e,e'\) are tensor basis vectors in \(\mathcal H\), with high sets \(A,A'\), and \(b\) is a basis letter of the band, then
\[
        \langle e,b e'\rangle\ne0
               \quad\Longrightarrow\quad |A\cup A'|\le m.      \tag{PT4}
\]
On the common high coordinates the two lines must agree and \(b\) must be the unit locally, by parity and orthogonality. On each index differing in high status the other state must be a first odd letter, and \(b\) must have a first odd letter there. Thus for \(a=|A\setminus A'|,\ a'=|A'\setminus A|,\ h=|A\cap A'|\) one has
\[
       a+a'\le m,\qquad 2(a+h)+a'\le2m,\qquad 2(a'+h)+a\le2m .
\]
Adding the last two gives \(4|A\cup A'|\le4m+(a+a')\le5m\). For \(m=1,2\), integrality proves (PT4). This bound uses the type budget of the actual pair products.

## 2. A joint law with few occupied tuples

Give high indices on each sphere the marginal law
\[
              \pi_i(j)=Z_i^{-1}\exp(-\eta j^{1/p_i}),\qquad j\ge1 ,
\]
where \(\eta>0\) is fixed sufficiently small relative to (PT3). In particular dividing (PT3) by \(\sqrt{\pi_i(j_i)}\) still leaves \(O_M(R^{-M})\) for every \(M\), uniformly in \(j_i\). These laws concern coordinate indices only.

There is a probability law \(\omega_{\bf j}\) on tuples \({\bf j}=(j_1,\ldots,j_k)\) whose marginals on every subset of size at most \(m\) are the **independent products** of the prescribed laws, and for which
\[
 \begin{split}
   \#\{{\bf j}:\omega_{\bf j}>0,\ t({\bf j})\le T\}
      &\le C(1+T)^{P_m},\qquad t({\bf j})=\max_i j_i^{1/p_i},\\
   \omega_{\bf j}&\le C\exp(-\eta t({\bf j})).
 \end{split}                                                    \tag{PT5}
\]
For \(m=1\) take the inverse distribution functions of a single uniform variable on \([0,1)\). For \(m=2\) use two independent uniforms \(U,V\), feeding \(U+iV\bmod1\) to the inverse distribution function for coordinate \(i\). Every two inputs are independent uniform variables. For example a nonzero integer frequency pair pulls back to a nonzero frequency pair by the invertible real matrix with rows \((1,i),(1,i')\).

In the first construction, joining the partition cuts for indices \(j_i\le T^{p_i}\) gives the desired count. In the second, work in the unit square. For each coordinate \(i\) there are \(O_k(1+T^{p_i})\) parallel straight lines, including wrap cuts, needed to identify the selected indices, leaving values above the threshold undistinguished. The arrangement has at most a constant times
\[
                1+\sum_i(1+T^{p_i})+
                       \sum_{i<i'}(1+T^{p_i})(1+T^{p_{i'}})
\]
regions. Add lines successively, using that lines of a single family do not intersect. A positive-mass selected tuple occupies at least one such region, since boundaries are null. This proves the count. The probability of a tuple is at most that of each one of its entries, proving the second estimate.

## 3. A diagonal heat realization on sparse slots

Take the cell motion of [FE §2](../equivalence_20261227b/five_max.md) on \(\mathbb Z^{N_m}\), with its norm on the complement of the constants below \(e^{-t^*\Lambda}\). Write \(\nu_x\) for its stationary cell masses, so \(\nu_x^{-1/2}\le C e^{\gamma\|x\|_\infty}\). Enumerate the positive tuples in order of increasing \(t({\bf j})\), placing a fixed number \(L\) per nonroot cell in order of increasing radius. By (PT5),
\[
      \|x({\bf j})\|_\infty\le C_0\big(1+L^{-1/N_m}(1+t({\bf j}))\big).
\]
Choose \(L\) large enough, once, that
\[
                         \omega_{\bf j}/\nu_{x({\bf j})}\le C . \tag{PT6}
\]
Only an upper bound on the tuple mass is used. The cell masses are those of FE irrespective of how small a particular tuple mass may be.

At tuple \({\bf j}\), reserve one slot for each high tensor basis vector \(e\) of \(\mathcal H\) whose high entries equal \(j_i\) on \(A=A(e)\). The other coordinates of \(e\) range over the finite low rectangle. Each cell holds only polynomially many slots in \(R\), uniformly in its address. Pad with inactive slots as necessary. For \(\pi_A({\bf j}_A)=\prod_{i\in A}\pi_i(j_i)\), set
\[
                    Q e=\sum_{{\bf j}\text{ matching }e}
                       \sqrt{\omega_{\bf j}/\pi_A({\bf j}_A)}
                                      \,\delta_{{\bf j},e}.      \tag{PT7}
\]
This is an isometry into counting slots. Distinct \(e\)'s have disjoint slots, and the marginal on \(A\) gives squared norm one. Let \(S_t\) act on each copy of \(e\) by its exact heat scalar \(e^{-t\lambda_e}\), zero on padded slots. Then
\[
               S_tQ=QK_t,\qquad \|S_t\|\le e^{-t_*R}.
\]
In particular, no moves in the index tuple are required.

For each observed nonconstant basis letter \(b\) and active low basis vector \(u\in\mathcal H\), put \(z_{b,u}=\Pi_{\rm hi}(b u)\), with projection to the high part of \(\mathcal H\). For low basis vectors outside \(\mathcal H\) prescribe zero. At any nonzero coordinate of \(Q z_{b,u}\), the local pair \(b,u\) must be two first letters on **every** high index of \(e\), by parity and orthogonality. Consequently
\[
      \frac{|(Q z_{b,u})_{{\bf j},e}|}{\sqrt{\nu_{x({\bf j})}}}
       \ \le C\prod_{i\in A}
            \frac{C e^{-c(R+j_i)^{1/p_i}}}{\sqrt{\pi_i(j_i)}}   \tag{PT8}
\]
by (PT3), (PT6) and the bounded operator norms of the other local letters. The right side is uniformly smaller than every inverse power of \(R\). The same is true of the cellwise norms since the slot count is polynomial. This is the needed (FE14), including the cross entries with any active unobserved low states.

## 4. Exact simultaneous multiplication between the high slots

At a tuple \({\bf j}\) set, for each nonconstant measured basis letter \(b\),
\[
           D^b_{\bf j}(e,e')=\langle e,b e'\rangle
                  \prod_{i\in A(e)\triangle A(e')}\pi_i(j_i)^{-1/2}.
                                                               \tag{PT9}
\]
There are no entries connecting different tuples or involving a padded slot. On a cell use the direct sum of these matrices. We claim
\[
                  Q^* D^b Q=\Pi_{\rm hi}M_b|_{\rm hi}.          \tag{PT10}
\]
For entries with \(\langle e,be'\rangle=0\) this is immediate. Otherwise common high indices agree, so the relevant tuples are exactly those matching a single assignment on \(A\cup A'\). By (PT4) their mass is \(\pi_{A\cup A'}\). Multiplying the two amplitudes from (PT7) and the additional denominators in (PT9) gives the coefficient
\[
            \frac{\pi_{A\cup A'}}
                  {\sqrt{\pi_A\pi_{A'}\pi_{A\triangle A'}}}=1 .
\]
The entries are uniformly bounded as operators by the following argument, so the calculation proves the Hilbert-space identity.

For blocks with the same \(A\), (PT9) is the true smooth compression on the corresponding finite set of tensor states. Thus their direct sum has a representation by positive effects summing to the identity, with a common finite alphabet in \((1+\delta/4)\mathcal C\) whose convex hull contains \(\mathcal C\), the convex hull of the smooth vector of nonconstant letters. Indeed compress the multiplication operators of measurable barycentric coefficients as in [NM §6](../equivalence_20261227b/next_metric.md), and add a zero tuple for padded slots. When \(A\ne A'\), each changed high coordinate contributes the small divided coefficient of (PT8), again by the parity implication before (PT4). The other local entries cost a uniform constant. The sum \(Z^b\) of all these off-block entries at a cell has norm \(O_M(R^{-M})\) for every \(M\) by the polynomial dimension of a cell.

To realize the entire tuple, choose \(\kappa>0\) with \(\pm\kappa e_b\in\mathcal C\), possible by the linear independence and centering of the smooth letters. For \(s\) nonconstant basis letters and \(R\) large, \(\|Z^b\|\le\delta\kappa/(2s)\). Multiply each previous effect by \(1-\delta/2\) and divide its alphabet vector by the same number. Include the effects
\[
                \frac{\delta}{4s}I\ \pm\ \frac{Z^b}{2\kappa}
\]
with vectors \(\pm\kappa e_b\). These effects are positive, the new list sums to the identity, and its linear combinations are the required matrices. The common alphabet is still inside \((1+2\delta)\mathcal C\) for the fixed small margin in FE. This proves the condition for the cellwise realization of [RD §6](../equivalence_20261227b/focus_rank_dilation.md).

## 5. Completion

Apply the common low law of FE §§7–8, including the full low rectangle and no primary slots. Use the secondary construction of RD on the slots above. For observed \(b,u\) the coefficients of (PT8) are symmetric in the letters, since their true product belongs to \(\mathcal H\). The small norm estimate in (PT8) and the polynomial low and slot counts give the covariance slack required for the secondary law. Its conditional third moments with a measured letter are the correct low tensor, the cross entries of (PT8), and the cell matrices (PT9). The high-channel heat is the diagonal \(S_t\) of §3. On means and low channels use the common cell motion and its multiples by the low heat eigenvalues. Set remaining actions to zero.

For clarity, all estimates here are uniform on the chosen time interval. The smooth heat density has a positive minimum there. Every omitted ambient mode has energy above \(R\), so the absolute tail at \(t_*\) controls the low approximation error. The low-label cubature perturbation can be fixed small before \(R\), and the high part of the transition quotient is \(O(R^C e^{-t_*R})\) by polynomial slot and label bounds. Thus at one sufficiently large \(R\) the entries are stochastic and positive on the full allowed support with a uniform floor. The mean-complement norm choice, the unobserved low energies, and the high diagonal norm give the entire correct cutoff for each \(t\). All steps commute. The finite equal-size conditional outcome lists give the full lattice at fixed spacing as in FE.

Map the active low modes to their labels and the high ones via \(Q\) to the extra labels normalized by inverse square roots of cell masses. Orthogonality and (PT7) give a common isometry. The measured pair discrepancy lies in the common zero channels, since its mean, low and extra coefficients are exact. The fifth compression is exact by the low and cross moments and (PT10). Every positive mixed inward gap kills the discrepancy. Testing the two propagated pairs against a middle letter proves all the claimed words. This proves PT. \(\square\)

The torus in §2 supplies a probability law on indices for constructing a comparison. It is independent of the source's smooth points and of any placement of the microscopic sites. The decisive use of five observations is the union bound (PT4). Higher products could test additional joint marginals. The [finite diagnostic](product_checks.py) tests the sorted addresses and the marginal identities in an exact finite-field analogue with five factors, including nonuniform marginals and higher dependence. It does not test the spectral estimates.
