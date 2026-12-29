# Recognition by finite matrices and the obstruction at a closed cutoff

**Theorem R2.** Take any prescribed positive separation, a dimension \(n\ge1\), and a common jump cap \(J\). A finite or countable record with a nonempty finite or countable collection of steps has a separated reversible realization with all specified **complete** cutoffs if and only if a certain countable tree survives deletion of dead ends. Every node is determined by finite real polynomial feasibility in finitely many input entries. There is no prescribed correspondence, lattice, auxiliary unitary, transition graph, uniform hidden spectral margin or endpoint schedule in the input. A finite cap left unspecified can be treated by a union over integers.

The finite matrices have \(O((1+JR/\delta)^n)\) rows at level \(R\), where \(\delta>0\) is the separation. They are restrictions to the largest masses. The allowed error on a fixed word decreases exponentially in \(R\). No spatial collar or enlarged matrix for arbitrarily high endpoint powers is needed. The matrices can also test any hereditary finite graph restrictions with the compactness property in Section 5.

Dead-end deletion may involve countable ordinals. This is an exact mathematical test, with no assertion of a finite algorithm, a bound on the deletion rank, or a simpler descriptive class than the earlier existential schedule. Section 6 proves that **no countable union of compact closed tests** can work for the general exact endpoint problem, even with a positive semidefinite step, uniform bounds and a line. [Theorem I2](recognition_invisible.md) proves the same impossibility within a compact family whose reached representations all pass the full cutoff. [The independent analysis](review_invisible.md) sharpens its descriptive complexity and removes the marking of the data.

For finite examples, see [H](recognition_hidden.md), [P2](recognition_positive.md), and [the reduction to a few fourth and fifth tensors](review_recognition.md). Section 7 adds a common positive transition floor to the fourth-order obstruction. [Theorem IF](recognition_floor.md) combines such a floor with an endpoint obstruction invisible on the reached space. For a condition under which the reached essential spectrum controls the full step, see [C2–C4](recognition_cone.md). For a necessary restriction on local holding probabilities for smooth records, see [H2](recognition_holding.md).

## 1. Data and quantitative constants

Use a real \(b\)-dimensional Hilbert band in orthonormal coordinates with first basis vector the unit. Each step \(s\) has a specified real symmetric matrix \(T_s\), fixes the unit, and has its other eigenvalues in \([\beta_s,1)\) with \(0<\beta_s<1\). The measured entries are scalars of stationary words on the basis, with a finite string of named steps between successive arguments. Empty strings can be allowed. The same band identification is required for every step. The steps on the ambient space need not commute. The desired models have positive atomic masses of sum one, bounded probe functions and reversible stochastic steps, each with full spectral subspace on \([\beta_s,1]\) exactly the designated band. A positive semidefinite step can be required separately. A change of the measured orthonormal frame simply transforms all data together.

Pick one reference step and let \(r<1\) be the greater of its cutoff and its largest nonconstant observed eigenvalue, omitting the latter for a one-dimensional band. Set
\[
   \tau=(1+r)/2,\qquad D_k=\lceil(1+2kJ/\delta)^n\rceil .
\]
Choose any \(k_0\) with \(D_{k_0}\tau^{2k_0}\le1/2\), and put
\[
    \alpha=(2D_{k_0})^{-1},\qquad
    h_k=\min(1,\tau^{2k}/\alpha).
                                                        \tag{R2.1}
\]
Only the weak bound by the cutoff on each complementary spectrum is needed for these estimates.

**Concentration lemma.** In decreasing order of the masses \(w_i\), padding by zeros when finite,
\[
                  w_1\ge\alpha,\qquad
             \sum_{i>D_k} w_i\le h_k .
                                                        \tag{R2.2}
\]
In particular the mass past index \(N\) has a stretched exponential upper bound with exponent \(1/n\) when \(J>0\).

**Proof.** The lazy reference step \(Q=(I+P)/2\) has norm at most \(\tau\) off constants. A radius \(k\) support ball has at most \(D_k\) points by packing. Consequently
\[
 \frac1{D_k}\le\sum_i w_i\sum_j Q^k(i,j)^2
     =\sum_j\|Q^k\chi_j\|^2
     \le\sum_j w_j^2+\tau^{2k}\bigl(1-\sum_j w_j^2\bigr).
\]
Here \(\chi_j\) is a singleton indicator. At \(k_0\) this gives the first assertion. For the complement \(E\) of a radius \(k\) ball around the largest atom, \(Q^k\chi_E(1)=0\). Subtract its mean and evaluate using that the norm of point evaluation there is \(w_1^{-1/2}\). Thus
\[
          w(E)\le \tau^k \sqrt{w(E)(1-w(E))/w_1}.
\]
The largest \(D_k\) masses contain at least as much mass as the ball. This proves (R2.2). \(\square\)

## 2. The finite test

Enumerate the observations and the pairs \((s,j)\) of a step and a positive integer. At level \(R\ge1\), use the first \(R\) observations and pairs, the first \(R\) steps and every step named in those observations and pairs. For finite lists use all available entries. Fix one positive integer \(M\) bounding each probe in this basis. At a node of length \(R\), each of the first \(R\) pairs is assigned one positive integer \(m\). Section 3 specifies how to test the tree of all these finite choices.

Use \(N=D_R\) slots and the following variables.

* Nonnegative amplitudes \(u_i\) in decreasing order, with \(u_1^2\ge\alpha\), \(\sum_i u_i^2\le1\) and
\[
                  \sum_{i\le D_k} u_i^2\ge1-h_k
                           \quad(0\le k\le R).
\]
* Probe values \(g_l(i)\in[-M,M]\) with \(g_0=1\), and the matrix \(V_{il}=u_i g_l(i)\). Write \(G_l=\operatorname{diag}(g_l(i))\). Require \(|(V^TV-I)_{lh}|\le M^2 h_R\) entrywise.
* For each included step a real symmetric entrywise nonnegative contraction \(A_s\), with \(A_s u\le u\) entrywise. Impose
\[
 \begin{split}
     \|A_s V-VT_s\|_{\rm F}^2&\le b M^2 h_R,\\
     A_s&\preceq\beta_s I+V(T_s-\beta_s I)V^T .
 \end{split}                                                   \tag{R2.3}
\]
The norm here is Frobenius. Require \(A_s\succeq0\) for steps where requested.

For the support, require that the following finite graph passes the separation and jump test. Its vertices are slots of positive amplitude. It has an edge between distinct \(i,l\) when some \(A_s(i,l)>0\). The graph test can be precomputed for each finite pattern. Equivalently choose a positive semidefinite Gram matrix \(B\) of rank at most \(n\), set \(d_{il}=B_{ii}+B_{ll}-2B_{il}\), and impose for \(i\ne l\)
\[
       u_i u_l(d_{il}-\delta^2)\ge0,\qquad
          u_i u_l A_s(i,l)(J^2-d_{il})\ge0 .                  \tag{R2.4}
\]
One may bound \(B_{ii}\le [4N(J+\delta)]^2\). Each connected component has diameter at most \(NJ\). Translate components apart along the first axis, using the sum of their individual size times \(J\) plus at most \(N\delta\) gaps. Unused slots can be placed at zero. These finite positions have no prior relation to the target continuum or to positions from another level.

For each included word of length \(l\), with a total of \(K\) individual steps, compute its scalar using \(u\) at both ends and the corresponding diagonal matrices \(G\) and step matrices \(A\) in their recorded order. The absolute error must be at most
\[
                      (K+1) M^l h_R .                         \tag{R2.5}
\]
Finally, for the integer \(m\) at each included pair \((s,j)\), set \(p_m(x)=((1+x)/(1+\beta_s))^m\). Require
\[
   \sum_i u_i^2\left[
        p_m(A_s)_{ii}-(V p_m(T_s)V^T)_{ii}
                  \right]\le 2^{-j}.                          \tag{R2.6}
\]
There is **no lower bound** on this finite difference. The compressed matrices need not themselves have the exact band. Nonnegative coefficients in the first polynomial are crucial.

All these conditions are finite real polynomial inequalities, using principal minors for matrix inequalities. At fixed finite numerical parameters and indices, the existential variables can equivalently be eliminated by real quantifier elimination. The resulting test is on finite portions of the data alone. No efficiency claim is made for this elimination.

## 3. Which finite tests to combine

For each \(M\) take the tree of finite strings of positive integers with the empty root. A nonempty string belongs exactly when the test of Section 2 passes for the string and for each nonempty prefix. Different prefixes need not use the same finite matrices. Remove all vertices with no remaining child, repeat at successors and intersect the remaining trees at limit ordinals.

**Recognition criterion.** For some \(M\) the root must remain after every countable stage. This is necessary and sufficient. If the upper complementary bound is prescribed as \(0\le\gamma_s<\beta_s\) instead, use \(\gamma_s\) throughout (R2.3), omit (R2.6), and require only feasibility of every level with the same \(M\). The same simplification applies to the weak complementary bound \(\beta_s\) if extra eigenvectors at the endpoint are allowed. To include negative \(\gamma_s\), replace \(\gamma_s I\) by \(\gamma_s\) times the diagonal projection on the positive slots, and set all entries touching unused slots to zero. This finite disjunction avoids imposing a negative upper bound on a padded zero block. The limiting upper inequality only needs to be tested on the ultimately occupied slots.

A countable tree stabilizes at a countable stage, since each strict successor change removes a new member of a countable set. At stabilization a remaining root gives an infinite branch by taking remaining children. Every infinite branch survives all deletions by induction. Thus no infinite schedule is an input to the test. This reduces the survival condition to deciding if a countable tree has an infinite branch. No matching lower bound on that complexity is asserted here.

## 4. Proof of the criterion

**Necessity.** Use decreasing order of mass, \(u_i=\sqrt{w_i}\), and counting coordinates \(A_s(i,l)=u_i P_s(i,l)/u_l\) at occupied slots. Compress to the first \(N\) slots and pad by zero. The concentration lemma gives (R2.1)–(R2.2). The Gram and intertwining errors follow by dropping columns or rows of total squared amplitude at most \(h_R\), using contractivity before restriction. The spectral upper estimate is a principal compression of the exact band inequality. Geometry is inherited. For (R2.5) the finite scalar is the stationary path expectation restricted to paths never leaving these slots. At each time the omitted probability is at most \(h_R\) by stationarity for every step. Use the union bound over \(K+1\) times.

On the full counting space, write
\[
          H_m=p_m(A_s)-V p_m(T_s)V^T .
\]
By spectral calculus \(H_m\) is positive semidefinite, decreases as \(m\) grows, and converges strongly to the projection on the complementary \(\beta_s\)-eigenspace. Hence \(\sum_i u_i^2(H_m)_{ii}\) decreases to zero under the full cutoff. Choose one \(m\) per pair to make this sum at most \(2^{-j}\). The diagonal entries of \(p_m\) on a compression are bounded above by the corresponding entries of the full polynomial, since the matrices are entrywise nonnegative and the polynomial has nonnegative coefficients. The subtracted terms at retained slots are unchanged. Omitted summands of the true difference are nonnegative. Therefore (R2.6) holds at every level containing the pair, including levels much smaller than \(m\). This single branch proves necessity.

**Sufficiency.** Along a surviving branch take any feasible arrays of growing level, extending by zeros outside their slots. Extract a simultaneous subsequence converging entrywise for the amplitudes, probe values and each step. The common tail bounds imply that the limiting \(u\) has norm one, with norm convergence of the amplitudes and the columns of \(V\). The matrices on the occupied slots are symmetric nonnegative contractions by finite restrictions. A positive slot cannot be coupled to a zero slot in the limit since \(A_su\le u\) and all entries are nonnegative.

Here entrywise convergence actually gives strong convergence on each fixed occupied vector. For a positive limiting slot \(i\), symmetry and the subinvariance inequality give, in every sufficiently large array,
\[
          \sum_{l>D_k} A_s(i,l)^2
                    \le \frac{\sum_{l>D_k}u_l^2}{u_i^2}
                    \le \frac{h_k}{u_i^2}\qquad(k\le R).
\]
The right side goes uniformly to zero as \(k\) grows. Thus the column at \(i\) converges in norm. Contractivity extends this to the full occupied space. Bounded diagonal multiplication has the same strong convergence there. Products of a fixed finite number of these matrices acting on converging vectors converge by the uniform norm bounds. This argument rules out a spurious return through arbitrarily many slots whose masses disappear.

The limiting \(V\) is isometric. The intertwining equations and upper bounds now hold exactly, and \(A_su=u\). Conjugating with the occupied amplitudes gives reversible stochastic steps with the stated probability. Equation (R2.5) implies exact prescribed data. For each fixed pair the polynomial in (R2.6) has a fixed degree along the branch. Its diagonal terms converge at each positive slot, and the tails are uniformly summable after weighting with \(u_i^2\) by (R2.1) and the norm bounds. Hence (R2.6) passes to the limit. The true difference is positive semidefinite by (R2.3) and the exact band. Its decreasing limit has weighted diagonal sum at most \(2^{-j}\) for every \(j\) at each step. Every occupied amplitude is positive, so the limiting complementary endpoint projection is zero.

Every finite subgraph of the limiting union of supports can be placed with the required separation and jump cap. Indeed its finitely many positive edges are positive in the approximants eventually, with one witnessing step chosen for each. Each individual step has simple stationary eigenspace by its upper bound and observed action. The support of the reference step is therefore connected. Exhaust the limiting graph by finite connected subgraphs, fixing the position of one root at zero. Each fixed vertex lies at bounded distance from this root along one fixed path, uniformly in every subsequent finite placement. Diagonal compactness gives a single simultaneous placement. The rank condition (R2.4) uses only the elementary Gram representation of a finite Euclidean distance configuration. This completes the proof. \(\square\)

## 5. Other graph constraints and dimension

Only two properties of the spatial class were used. First, an envelope \(D_k\) bounds the number of vertices in each reference ball and satisfies \(D_{k_0}\tau^{2k_0}\le1/2\) at some \(k_0\). Second, membership of a connected graph is equivalent to every finite subgraph passing its hereditary finite graph test. For any such class the same criterion works, with its envelope and its own finite test in place of (R2.4). In particular this tests exact support growth bounds \(|B_k|\le D_k\) for the union graph when \(D_k\) is nondecreasing and subexponential. A violation requires only finitely many paths. Polynomial envelopes, including integer and noninteger exponents, are examples.

For a fixed physical spacing, the minimum positive Euclidean dimension is the first \(n\) for which recognition succeeds at some jump cap. Larger dimensions work by padding. If none succeeds there is no finite Euclidean placement. The tests make no assertion that an arbitrary continuum dimension can be inferred from its measurements. They apply independently to any smooth or abstract source of the same record.

## 6. A sharp obstacle to a compact closed criterion

**Theorem J.** Even for one nonconstant observed function and every positive-gap tensor, the set of exact realizable records is not \(F_\sigma\) in the product topology of the scalar data. The same statement holds for the data through four observations. It holds for a fixed line, separation \(\delta\), jump cap \(2\delta\), uniform probe bound, and a positive semidefinite step, and also if these restrictions are all removed. Here and below the band action and complete threshold remain part of the question.

**Proof.** Fix \(0<h<\beta<b<c<1\). For each probability \(\rho\) on \([h,\beta]\), form the law
\[
                          \mu=c\delta_1+(1-c)\rho.
\]
In \(L^2(\mu)\) use orthonormal polynomials \(p_0=1,p_1,\ldots\) with positive leading coefficients, stopping in the finite-support case when they span. Polynomials are dense by uniform approximation on the support. Multiplication by the variable is a tridiagonal matrix \(A\) with positive first off-diagonal by leading coefficients and positive diagonal by the support interval. It is a positive semidefinite contraction. The eigenvector of the top atom is \(u_i=\sqrt c\,p_i(1)\), with \(u_0=\sqrt c\), unit norm and eigenvalue one. Its absolute value also attains the top Rayleigh quotient since all entries are nonnegative. Simplicity gives \(u\ge0\), and any zero would propagate by the neighboring positive entries. Thus \(u_i>0\).

Conjugation by \(u\) gives a reversible nearest-neighbor chain on an initial interval of the nonnegative integers, with stationary masses \(u_i^2\). Its root has mass \(c\), and its return probability after \(k\) steps is
\[
              R_k=c+(1-c)\int t^k\,d\rho(t).
\]
In particular \(R_1>b\). Split the root into two signs of equal mass. Every external arrival is divided equally, both departure rows to the exterior are unchanged, and the two-by-two internal block has diagonal \((R_1+b)/2\) and off-diagonal \((R_1-b)/2\). The symmetric subspace remains the former chain. The antisymmetric vector \(f=\pm c^{-1/2}\) on the split root, zero elsewhere, has norm one and multiplier \(b\). The new step is positive semidefinite. Put the two signs at positions \(-\delta,0\), and the other states at \(\delta,2\delta,\ldots\).

These full data vary continuously with \(\rho\) in the weak topology. Omit unit arguments by adding intervening waits. Odd words vanish by sign symmetry. For an even word with \(2l\) copies of \(f\) the value is
\[
        c^{1-l}\prod_{i=1}^{l} b^{k_{2i-1}}
                     \prod_{i=1}^{l-1}R_{k_{2i}} .
\]
This follows by alternating the antisymmetric vector and the split-root indicator. If \(\rho(\{\beta\})=0\), the constructed step has exactly the required complete band \(\langle1,f\rangle\). Conversely, any realization must reproduce
\[
      b^{-2} C(f,f,f,f;1,k,1)-1
       =\langle f^2-1,P^k(f^2-1)\rangle
       =\frac{1-c}{c}\int t^k\,d\rho(t),\qquad k\ge1 .
\]
The vector \(f^2-1\) is orthogonal to the band, since the three-point scalar with unit waits gives \(b^2\int f^3=0\). Its spectral measure on \([-1,1]\) is determined away from zero by the displayed moments. Indeed a signed difference with all positive moments zero annihilates every continuous function vanishing at zero, by polynomial approximation and subtraction of the constant term. Thus a positive atom of \(\rho\) at \(\beta\) forces additional endpoint spectrum in every realization.

In the compact metric space of probabilities on \([h,\beta]\), the zero-atom set at \(\beta\) is dense \(G_\delta\). The sets with atom at least \(1/j\) are closed with empty interior, by approximating mass at \(\beta\) from below. Their union is dense as well, by adding arbitrarily small mass at \(\beta\). If the zero-atom set were a countable union of closed sets, each would have empty interior. Both the set and its complement would then be meagre, contradicting the Baire theorem. Its continuous realization as the preimage of the admissible records proves Theorem J. \(\square\)

In particular, no choice of countably many fixed bounds followed only by all levels of closed compact finite feasibility can characterize exact completeness in general. For each bound the accepted data would be closed by compact projection and intersection. This argument does not exclude extra nonclosed scalar tests, such as the direct vanishing endpoint mass test on this Jacobi family. Theorem H shows separately why a test restricted to the reached endpoint is insufficient.

## 7. Positive floors, fixed masses and the fourth tensor

**Theorem J2.** The non-\(F_\sigma\) conclusion of Theorem J remains true on a compact family with one fixed support, fixed masses, fixed bounded probes, minimum separation \(\delta\), jump cap \(5\delta\), and *every* positive transition at least \(1/2500\). The full step is at least \(.30 I\) in spectral order. Use threshold \(\beta=1/2\), a three-dimensional band with two nonconstant multipliers \(b=5/8\), and the fourth tensors at gaps \((1,k,1)\), \(k\ge1\). The same conclusion holds with all positive-gap tensors. The obstruction is visible here, in contrast to [Theorem I2](recognition_invisible.md).

**Proof.** Use levels \(i\ge0\), fix \(s=1/16\), and put \(\Omega_i=\sqrt{1-s^2}\,s^i\) in counting coordinates. Take parameters \(r_i\in[1/2,1]\) for \(i\ge1\) and set \(h_0=1,\ h_i=r_1\cdots r_i\). Define the off-diagonal entries \(a_i\) as the unique bounded solution for \(i\ge1\) of
\[
          a_i=\frac{1-\beta+(r_{i+1}-s)a_{i+1}}
                        {s^{-1}-r_i^{-1}} .                    \tag{J2.1}
\]
Indeed the right hand side defines a contraction on bounded sequences, with Lipschitz constant at most \(1/14\). It preserves the interval \([1/30,1/25]\) in each slot by substitution. Starting from a constant in that interval and iterating proves continuity of each \(a_i\) in the product topology, by uniform geometric convergence.

Let \(K\) be tridiagonal with neighboring entries \(a_i\) between \(i-1,i\), and diagonal \(K_{ii}=\beta-a_i/r_i-a_{i+1}r_{i+1}\), omitting the first subtraction at zero. Then \(K\ge .30 I\) by row diagonal dominance, and
\[
         \langle x,(\beta I-K)x\rangle
                     =\sum_{i\ge1}(a_i/r_i)(x_i-r_i x_{i-1})^2 .
\]
Thus \(K\le\beta I\) and its endpoint eigenspace is nonzero precisely when \(\sum_i h_i^2<\infty\). By (J2.1), \(K\Omega=\Omega\) away from level zero. Define
\[
     u=1-\beta+a_1(r_1-s),\qquad Q=K+u e_0 e_0^T .
\]
Then \(Q\Omega=\Omega\), and it gives a reversible stochastic matrix after the usual conjugation by \(\Omega\). On \(\Omega^\perp\) its upper Rayleigh bound is strictly below \(\beta\) at each nonzero vector. Otherwise a violating vector and \(\Omega\) would span a plane with lower Rayleigh bound \(\beta\), meeting the subspace of sequences with zero initial entry. On that subspace \(Q\) has the quadratic form of \(K\), strictly below \(\beta\) by the displayed sum.

Double each level with two signs. On the symmetric combinations use \(Q\) and on the antisymmetric combinations use \(K\). This is an entrywise nonnegative counting matrix, since its same-sign and opposite-sign blocks are \((Q+K)/2\) and \((Q-K)/2\). The fixed amplitude is \(\Omega_i/\sqrt2\) on each sign. The two signs communicate only at level zero. Each root sign has holding probability
\[
                  d=K_{00}+u/2\ge .46+.25=.71 .
\]
Split each root sign once more into two equal internal signs of multiplier \(b\). This means keeping the old matrix on the normalized symmetric combinations and adding an independent antisymmetric eigenline of multiplier \(b\) on each pair. Its internal diagonal and off-diagonal entries are \((d+b)/2,(d-b)/2\). The cross-root entries are \(u/4\), and the links from level one have counting weight \(a_1/\sqrt2\). All positive counting entries are therefore at least \(1/50\), including the tail rows, with the same support for every parameter. For a reversible stochastic matrix the squared counting entry is the product of the two transition probabilities. Each positive probability is thus at least \(1/2500\). List the four root states and then the two signs of each successive level at spacing \(\delta\). This gives the jump bound and fixed masses. The step still dominates \(.30 I\).

The observed functions \(f_+,f_-\) are the two internal signs, each zero elsewhere and of magnitude \(\sqrt2/\Omega_0<2\) on its own pair. Their norms are one. The centered difference of squares \(v=f_+^2-f_-^2\) corresponds in the first antisymmetric channel to \((2/\Omega_0)e_0\). In every comparison, the four positive-gap words give
\[
    \langle v,P^k v\rangle=
      b^{-2}\sum_{\mu,\nu=\pm1}\mu\nu\,
            C(f_\mu,f_\mu,f_\nu,f_\nu;1,k,1)
       =\frac4{\Omega_0^2}\langle e_0,K^k e_0\rangle .
\]
The comparison labels are bounded. The positive moments determine the spectral measure off zero exactly as in Theorem J. Its endpoint mass at \(\beta\) is positive precisely when \(\sum_i h_i^2<\infty\), since any nonzero solution of the recurrence has a nonzero root entry. The specified band contains no eigenvalue \(\beta\), so that atom prohibits every full comparison, irrespective of geometry. When the sum diverges, the defining source itself satisfies the full cutoff.

The fixed labels, stationary masses, local support and continuity of the entries imply continuous dependence of all the records on the parameters by dominated convergence. The divergent-sum set is dense \(G_\delta\) with dense complement, exactly as in [I2, Section 7](recognition_invisible.md). This proves J2. \(\square\)
