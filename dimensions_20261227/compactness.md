# A finite feasibility criterion for the least Euclidean dimension

## 1. The problem in finite tests

The objective is to decide **existence in a spatial class** without presupposing a hidden frame or point identification. This complements [the earlier graph theorem](../reconstruction_20261226/graph_criterion.md). Use one positive step, a finite-dimensional real Hilbert space \(V\) with unit \(e\), and a self-adjoint band operator \(T_0\) fixing \(e\). Its eigenvalues on \(e^\perp\) lie in \([\beta,1)\), \(0<\beta<1\). Write \(b=\dim V\). The input is a finite or countably infinite list of stationary multilinear observations, given by entries on a common orthonormal basis beginning at \(e\). Each pattern uses finitely many arguments and integer waits, possibly zero. Examples include every positive-gap word of a smooth heat band and the finite order protocols of [FP1](finite_positive_lower.md). One may additionally require \(P\succeq0\).

Seek a countable positive-mass subset of \(\mathbb R^n\) of minimum separation at least \(a>0\), one reversible stochastic step with bounded Euclidean jumps and bounded real representatives of the basis, intertwining the actual band action and preserving every observation. The entire spectral projection on \([\beta,1]\) must be the given band. Finite subsets are allowed. The least such integer \(n\) or infinity is the Euclidean dimension in this question.

One can equivalently allow a subset of \(\mathbb Z^n\), with a common integer sup-norm jump bound \(J\), when asking for **some finite bound**. Round the separated points to cubes of side \(a/(2\sqrt n)\). Each cube contains at most one site, and finite Euclidean jumps become bounded integer jumps. Conversely multiply lattice coordinates by \(a\). Individual jump radii need recalibration in this equivalence.

**Theorem C1.** Suppose the complement of the observed subspace must satisfy \(P\le\gamma I\) for some uniform \(\gamma<\beta\). Then the following are equivalent for each fixed \(n\ge1\).

- One such model exists with the actual band action and all the stated data.
- There exist integers \(J\ge1,\ B\ge1\) and a rational \(0\le\gamma<\beta\) such that **every** finite test \(\mathscr P_N(n,J,B,\gamma)\) below is feasible.

The same holds with a fixed \(0\le\gamma<\beta\) on both sides. Each test is a finite system of real polynomial constraints. Thus if \(n\) is forbidden at fixed bounds, some finite test refutes it.

Use a fixed enumeration of the observation entries, including the basis Gram. For \(\omega\) write \(m_\omega,k_\omega,c_\omega\) for its length, total waiting steps and prescribed scalar. Put
\[
 \delta=1-\max(\gamma,\lambda_{\max}(T_0|_{e^\perp})),\qquad
 C=n(2+J^2/\delta).
\]
Omit the second term in the maximum for a constant-only band. Use \(Q_l=\{-l,\ldots,l\}^n\) and \(R=N+J(1+\max_{\omega\le N} k_\omega)\), with maximum zero for the empty list. On \(Q_R\) take variables
\[
 0\le w_x\le1,\quad F(x)\in[-B,B]^b,\qquad
                0\le P_{xy}\le1 \quad(\|x-y\|_\infty\le J).
\]
All longer entries are zero. A zero mass denotes an unused site. The first coordinate of \(F\) is identically one.

1. Require \(\sum_{Q_R}w_x\le1\), \(\sum_{Q_R}|x|^2w_x\le C\), and \(\sum_{Q_l}w_x\ge1-C/(l+1)^2\) for \(1\le l\le N\).
2. Impose detailed balance on pairs in \(Q_R\) and row sum one on \(Q_{R-J}\). For \(x\in Q_{R-J}\) require \(w_x(\sum_y P_{xy}F(y)-T_0F(x))=0\).
3. For \(v\) supported on \(Q_N\), with \(c(v)=\sum_{Q_N}w_xv_xF(x)\), impose
\[
 \sum_{x,y\in Q_N}w_xP_{xy}v_xv_y
 \le\gamma\sum_{Q_N}w_xv_x^2+c(v)^T(T_0-\gamma I)c(v).         \tag{C1}
\]
If operator positivity is required impose also that the left side be nonnegative. These universal vector inequalities are ordinary finite positive semidefinite matrix tests, equivalently principal minor conditions.
4. For the first \(N\) entries evaluate the weighted path expression \(c_\omega^{(N)}\) with starts restricted to \(Q_N\), using the indicated waits and multiplying the specified coordinates at the observation times. Every needed step is inside the available collar. Require
\[
              |c_\omega^{(N)}-c_\omega|
                  \le B^{m_\omega} C/(N+1)^2.                    \tag{C2}
\]
For a finite list always use all available entries up to index \(N\). The same tuple is used everywhere. A different frame of the abstract band only changes the bound \(B\) when optimizing. The allowances in (C2) account for the **unwritten starting probability**. They specify exact feasibility of all tests with one set of bounds. There is no approximation in the concluding equivalence.

## 2. Proof

The spectral gap gives \(\delta\operatorname{Var}_w u\le\tfrac12\sum_{xy}w_xP_{xy}(u(x)-u(y))^2\). A coordinate clipped at \(\pm L\) has variance at most \(J^2/(2\delta)\). For two independent samples the expected squared difference of the clipped coordinates equals twice this variance. Fatou gives the same bound on the full difference, hence a finite second moment by conditioning on one positive atom. Translate each coordinate by the nearest integer to its mean. Its new second moment is at most \(J^2/(2\delta)+1/4\), so their sum is at most \(C\).

On unused sites set the holding probability to one. Restricting the actual operator inequality to finitely supported vectors gives (C1). The omitted initial mass is at most \(C/(N+1)^2\), and each conditional word is bounded by \(B^{m_\omega}\). Thus the actual model passes every test.

Conversely choose one feasible array per \(N\), extending arbitrarily within the compact intervals to all missing indices. By compactness of the countable product take a coordinatewise convergent subsequence as \(N\) increases. Every local equation or inequality passes to the resulting array, including row sums, since \(J\) is common. The lower mass bounds on all fixed inner boxes give total mass one. There is no transition from a positive site to a zero site by detailed balance. Removing unused sites gives one reversible stochastic chain, a self-adjoint contraction by Jensen and stationarity.

For each fixed observation first take starts in a fixed \(Q_l\). The path expression now involves only finitely many coordinates, so passes exactly to the resulting array. The contribution from \(Q_N\setminus Q_l\) is bounded uniformly by \(B^{m_\omega} C/(l+1)^2\). The omitted tail in the final array has the same bound. As \(l\) grows, (C2) therefore gives exact equality with \(c_\omega\), including the Gram entries. The tuple is orthonormal and its row equations give exact invariant action. By density of finitely supported vectors (C1) proves the spectral upper bound on the orthogonal complement and similarly positivity if requested. This proves C1. \(\square\)

This compactness argument concerns a single infinite array on a fixed discrete set. No lattice scale, time or dimension changes. Finite boxes need not themselves be closed stochastic models. For algebraic input each fixed test is semialgebraic. There is no claim of a finite decision procedure for arbitrary infinite input.

## 3. Exact completeness without a spectral margin

There is also an entirely finite-box characterization of the case where the top of the invisible spectrum can accumulate at \(\beta\). Set \(\gamma=\beta\) in C1. An upper quadratic form bound alone might permit an additional eigenvector with eigenvalue exactly \(\beta\). This possible equality must be tested separately.

**Theorem C2.** Retain all requirements except the uniform upper margin. Use \(\gamma=\beta\) and require that for each integer \(j\ge1\) there is a positive integer \(m_j\) such that the following tests for all \(N\) are feasible with the same \(J,B,(m_j)\). Enlarge the collar to fit all powers through \(2m_j\) for \(j\le N\). For every \(x\in Q_j,\ j\le N\) impose
\[
  w_x\, p_{m_j}(P)_{xx}
       -w_x^2 F(x)^T p_{m_j}(T_0) F(x) \le 1/j,\qquad
                     p_m(z)=\left(\frac{1+z}{1+\beta}\right)^{2m}.       \tag{C3}
\]
Use the first tests only on their indicated interior boxes, and use the enlarged \(R\) in the other requirements. The extended tests are necessary and sufficient for the full closed cutoff to match.

**Proof.** For a genuine model satisfying (C1) at \(\beta\), the left side is the integral of \(p_m\) in the spectral measure of the projection of the site indicator \(\mathbf1_x\) to the orthogonal complement of the known band. This follows by subtracting the known contribution with coefficient vector \(w_xF(x)\). The polynomial is between zero and one on \([-1,\beta]\) and decreases to zero except at \(\beta\), where it stays one. By the spectral theorem the limit is precisely the squared mass of that site's projection to the hidden \(\beta\) eigenspace. With no such eigenspace one can choose \(m_j\) for the finitely many \(x\in Q_j\) simultaneously. Conversely take the same compactness argument as in C1. All (C3) pass for fixed \(j\), because their powers use only a finite collar. Any hidden projection of \(\mathbf1_x\) at \(\beta\) has squared norm \(\le1/j\) for every sufficiently large \(j\). Indicators span densely. Thus the hidden \(\beta\) eigenspace is zero. \(\square\)

**Full lattice and rate floors.** If every lattice site must have positive mass and every nearest-neighbor transition is at least a fixed \(\epsilon>0\), impose \(P_{xy}\ge\epsilon\) on those pairs. In the final array positivity of one mass forces positivity of all by connectivity and reversibility. Conversely a full such lattice can still be translated to meet the tightness bound. A fixed translation-invariant support with no common positive floor can use existential lower bounds \(1/M_j\) for every required allowed pair with endpoints in \(Q_j\), and optionally for every mass in \(Q_j\), with \(M_j\) integers. Forbidden entries are zero. If a prescribed inhomogeneous graph loses its identity under translation, quantify over a single common integer recentering and use that same translation in all tests, or replace \(C\) by an unknown common integer moment bound.

**Exact Euclidean radii.** If both a physical minimum separation \(a>0\) and a physical jump cap \(L<\infty\) are prescribed, lattice rounding must not be treated as an isometry. Introduce for each integer index a vector \(z_x\) in its closed real cube of side \(a/(2\sqrt n)\). For all pairs in the box impose
\[
 w_xw_y\big(|z_x-z_y|^2-a^2\big)\ge0\quad(x\ne y),\qquad
       w_xP_{xy}\big(L^2-|z_x-z_y|^2\big)\ge0 .
\]
Use \(J=\lceil 2\sqrt n L/a\rceil+1\). The variables are bounded separately on each fixed index. The same compactness proof applies. The cube translation used to control the second moments translates the real coordinates by the corresponding physical offset. Closed cell boundaries cause no collision since the actual lower distance is enforced on distinct occupied indices. Conversely each original configuration can be assigned to those cubes. This gives an exact necessity and sufficiency condition for a **fixed numerical jump cap**, even without a special harmonic basis.

## 4. What finite refutations can establish

At fixed \((J,B,\gamma)\) with \(\gamma<\beta\), lack of any model implies the failure of some finite system. Moreover augmenting each test by all its predecessors on the same variables leaves the equivalence intact and makes feasibility nested in the index. For the latter formulation include the earlier path truncations (C2) and all their collars literally. In particular when the smooth data in [the generic theorem](generic_growth.md) are used, for each fixed \(n,J,B,\gamma\) some finite list of observations already excludes that entire bounded class. This follows without a quantitative generic rate on the first witness. For a flat torus the explicit [FP1](finite_positive_lower.md) supplies a sharper order-dependent version independent of \(B\) and the hidden gap.

There is a useful further consequence. Suppose models of longer and longer finite lists have a common geometric jump bound and a common rate floor on each **positive** edge. If the band probes are uniformly bounded and the hidden spectral margin is uniform, a single model with the same bounds exists for all lists. Requiring \(P_{xy}\in\{0\}\cup[\epsilon,1]\) is closed. On the other hand a lower bound that vanishes with the test index cannot on its own be passed to a positive edge. The C2 hierarchy is needed when the spectral gap above the observed cutoff is lost. This is one precise way in which finite observation hierarchies and a fixed nonzero spacing can be combined without assuming an infinite moment transference principle.
