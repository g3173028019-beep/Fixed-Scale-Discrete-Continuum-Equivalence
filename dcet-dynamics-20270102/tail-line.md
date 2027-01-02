# Rooted return tests and the tails of line models

A stationary placement can be tested using only loops based at one microscopic site. For a smooth heat table each loop has a probability cap independent of the stationary mass at the root. The optimization variable is the mean first-return time. This removes the stationary array from the box tests and gives sharp occupancy tradeoffs even when no stationary tail bound is available.

Three further results concern possible reductions below the visible dimension.

* Sections 4–6 bound the nonlocal part of any commuting family of line steps by a fixed codimension. Sufficiently many distinct heat controls require disjoint finite invariant spaces and high local rank in every logarithmic interval along at least one long side.
* Sections 7–10 treat **one clock** on a generating torus. A fixed finite list of commuting continuum loops must lift to hidden operators with positive exponential algebra growth, even after quotienting by compact operators and passing to every fixed depth of the derived Lie series. Many products containing a positive density of elementary commutators retain substantial norm.
* Sections 11–12 exclude arbitrarily long stretches approaching a homogeneous centered increment law, even an asymmetric one, when hidden likelihoods approach a finite set of colors. This uses spatial prediction and entropy. It excludes a whole line with slowly varying increment rows and finitely many limiting colors.

The general one-clock directed line problem with arbitrary transition rows and arbitrary likelihoods remains open.

## 1. Exact root optimization

Use a stationary ergodic finite-alphabet word law \(P\). Fix the microscopic address graph with a distinguished root \(o\), countably many vertices and finite balls in the underlying undirected graph. The allowed directed edges prescribe the jump constraint, with at least one legal outgoing edge per vertex. The principal example is \(\mathbb Z^n\) with sup-norm jumps at most \(J\). A translated positive-mass site can then always be taken as root. A hidden model has a row stochastic matrix \(T\) supported on these edges and site likelihoods \(\ell_x\). Use
\[
       M_i(x,y)=T(x,y)\ell_y(i),\qquad
       M_w=M_{i_1}\cdots M_{i_m}.
\]
Thus the word is read on arrivals. Let \(X_0=o\), \(\tau=\inf\{j\ge1:X_j=o\}\), and
\[
                 U(w)=(M_w)_{oo}.
\]
This is the probability of the indicated word and return at its last tick, allowing earlier visits. For a given \(b\ge1\) the following are equivalent.

**Theorem TL.**

1. There is an exact stationary placement with \(\pi_o\ge 1/b\).
2. There is a rooted model with
\[
             \mathbb E_o\tau\le b,\qquad U(w)\le b P(w)
                         \quad\text{for every nonempty word }w.           \tag{TL1}
\]
3. Every finite radius test below passes for the same \(b\).

No stationary distribution is an input in the second and third conditions. One may restrict attention throughout to the communicating class reached from the root. At unreachable vertices arbitrary legal rows may be supplied or the vertices omitted.

For the test at depth \(R\), use the radius-\(R\) ball and all rows with starting vertex strictly inside it, with stochastic row sums and the same edge constraint. Include likelihoods throughout the ball. Impose the finitely many word inequalities in (TL1) through length \(R\), and
\[
                  \sum_{j=0}^{R-1}\Pr_o(\tau>j)\ \le b.                  \tag{TL2}
\]
These are finite polynomial tests. All probabilities involved are sums over complete paths from the root, which cannot leave the ball in the tested horizon.

**Proof.** Necessity of the loop inequality follows by retaining the contribution starting and ending at \(o\) to \(P(w)\). The normalized occupation measure of the root-return excursion gives
\(1/\mathbb E_o\tau\) as the root mass in its own stationary class. This is at least its original mass. For a direct verification, positive stationarity gives recurrence at the positive-mass atom by recurrence of the shift, so all its reachable vertices communicate back to it. Summing the disjoint stationary events of last visit to the root at time \(-j\) yields \(\pi_o\mathbb E_o\tau\le1\). Conditions 2 and 3 are equivalent by restriction and diagonal compactness on the stochastic rows and likelihoods. The truncated expectations increase to the full mean.

For sufficiency put \(p=1/\mathbb E_o\tau>0\) and normalize the expected occupations in the first cycle by \(p\). The measure is invariant by telescoping and gives mass \(p\) to the root. Every reachable vertex communicates with the root, since otherwise some first excursion would fail to return with positive probability. The Cesàro mean of the return probabilities tends to \(p\), by the strong law for independent return cycles and bounded convergence. The same holds from every reachable start by first hitting the root almost surely. More generally the Cesàro averages of expectations of any bounded state function converge to its integral against the normalized occupation measure by applying the same cycle law to the rewards. The unfinished last cycle is negligible since successive cycle lengths divided by their index tend to zero for integrable independent lengths.

Fix any word \(u\) and sum \(U(uv)\le bP(uv)\) over all continuations of length \(l\). The left side is the probability from the root of prefix \(u\) and return at time \(|u|+l\). Cesàro averaging in \(l\) thus gives
\[
                     p\Pr_o(Y_{1:|u|}=u)\le bP(u).
\]
Consequently the whole rooted observation law is dominated by \((b/p)P\), first on cylinders and then on all events. This domination persists after every forward shift since \(P\) is stationary. Cesàro averaging now gives the same domination for the normalized stationary observation law by the bounded state-function assertion. A stationary probability absolutely continuous with respect to an ergodic stationary law agrees with it. For instance the pointwise frequencies of each cylinder equal those of \(P\) almost surely and one can integrate them under the dominated probability. This proves TL.

**Optimizing the tests.** Let \(b_R\) be the minimum feasible \(b\) at level \(R\), with value \(+\infty\) if none exists. A finite minimum is attained by compactness after restricting \(b\) to any feasible upper bound. The sequence is nondecreasing. The maximal possible stationary root mass is exactly
\[
                       A_o(P)=\frac1{\lim_R b_R},                        \tag{TL3}
\]
using zero for the supremum of the empty family and \(1/\infty=0\). If positive the maximum is attained in one irreducible class. This is a decreasing approximation to the exact optimum from finite tests. No stopping rule for recognizing zero is implicit.

## 2. The exact loop bound from the word table

Suppose in addition that \(P(uv)\le C P(u)P(v)\) for all words with a fixed \(C\ge1\). For a finite nonnegative linear combination \(Q\) of nonempty words extend \(P,M,U\) by linearity and multiply the expressions by concatenation. Define the observable growth rate
\[
             r_P(Q)=\lim_{k\to\infty}P(Q^k)^{1/k}
                    =\inf_{k\ge1}(C P(Q^k))^{1/k}.
\]
Indeed \(C P(Q^k)\) is submultiplicative. Zero terms give the same formula. For ordinary stationary heat at a fixed tick on a closed connected manifold one can take \(C\) to be the maximum of the heat density with respect to normalized volume. The connecting heat step between \(u\) and \(v\) gives the estimate directly. In fact the two-sided comparison holds with the minimum heat density as the lower constant.

**Theorem TP.** The loop inequalities in TL can be replaced by
\[
                    U(w)\le r_P(w)\qquad\text{for every }w.              \tag{TP1}
\]
The only remaining dependence on \(b\) is then the first-return budget (TL2). One can equivalently use \(U(Q)\le r_P(Q)\) for all the nonnegative polynomial tests. A version evaluating only finite table entries uses \(U(w)^k\le C P(w^k)\) for \(|w|k\le R\) at level \(R\). It has the same limiting optimum (TL3).

**Proof.** In an exact model with positive root mass one has
\[
              U(Q)^k\le (M_Q^k)_{oo}
                            \le P(Q^k)/\pi_o
\]
by retaining the visits to \(o\) at each join on the left and including all stationary paths on the right. Taking \(k\)-th roots proves necessity without the factor \(1/\pi_o\). Conversely (TP1) gives \(U(w)\le C P(w)\), sufficient by the domination part of TL with \(C\) replacing the loop coefficient there. The finite version follows by diagonal compactness and the infimum formula.

For any finite set \(F\) of positive-mass hidden sites one also has
\[
              \operatorname{spr}\big((M_Q)_{F,F}\big)\le r_P(Q).          \tag{TP2}
\]
Indeed the sum of entries of its \(k\)-th power times \(\min_{x\in F}\pi_x\) is at most \(P(Q^k)\). Thus the all-site test (TP2) is equivalent when paired with positive recurrence at one root and restricted to its reachable class. Restricting (TP2) just to the one-by-one root tests for individual words suffices.

For the heat table, put \(X_i=K^{1/2}M_{\ell_i}K^{1/2}\) in continuum notation and \(X_Q=\sum_w Q_w X_w\). Then \(r_P(Q)=\operatorname{spr}(X_Q)\). Indeed \(P(Q^k)=\langle1,X_Q^k1\rangle\le\|X_Q^k\|\). Conversely the kernel of \(X_Q\) is nonnegative and bounded by some \(H_Q\), so \(\|X_Q^k\|\le H_Q^2 P(Q^{k-2})\) for \(k\ge2\) by bounding the two boundary kernels. The spectral radius formula proves the claim even for a nonsymmetric \(X_Q\).

## 3. Occupation costs and the speed of box optimization

Use the level tests of TP with no \(b\) in their loop constraints, and denote the minimal truncated mean (TL2) by \(a_R\). Write \(a=\lim_R a_R\), so the optimal root mass is \(1/a\). Assume \(a<\infty\). In any exact irreducible realization with root mass \(1/m\) we have
\[
 \begin{split}
  \mathbb E_o(\tau-R)_+&\le m-a_R,\\
  \pi\{x:\operatorname{dist}(o,x)\ge R\}&\le (m-a_R)/m .                 \tag{TO1}
 \end{split}
\]
The distance here counts graph jumps. Indeed the first \(R\) terms of the integrated survival probability sum to at least \(a_R\). A visit at distance at least \(R\) cannot occur in the initial \(R\) ticks \(0,\ldots,R-1\) of a root excursion. This proves (TO1) by normalized cycle occupations.

In particular every optimizing model has the **same certified upper envelope** \(1-a_R/a\) on its stationary spatial tails. For any sequence of irreducible models with root masses tending to \(1/a\), the first return times are uniformly integrable. For the sequence tail use (TO1) with \(m\) arbitrarily close to \(a\), then take \(R\) large, and handle any finite initial segment separately. This also applies to optimizers from the finite tests with increasing horizon if their return times are truncated at their respective horizons. For these, the integrated survival after \(R\) up to the testing horizon is at most \(a-a_R\).

Every converging subsequence of the local arrays of such horizon optimizers gives a full optimizer. The corresponding truncated expected cycle occupations converge in \(\ell^1\) to its occupation vector. Indeed up to any fixed time the entries are finite polynomials in a finite set of coordinates, and the omitted total occupation is uniformly small by the preceding estimate. Thus one recovers stationary probabilities in total variation along such subsequences.

### 3.1. Additional occupation requirements

For each vertex \(x\) put
\[
        c_x=\mathbb E_o\sum_{j=0}^{\tau-1}{\bf1}_{\{X_j=x\}}
                       =\pi_x/\pi_o
\]
in the irreducible root class. Restrict to that class for objectives involving these ratios. Simultaneously impose any countable list of upper bounds on continuous nondecreasing functions of finitely many \(c_x\). Use the first \(R\) requirements at horizon \(R\) and replace the cycle by its truncation at \(R\). These tests are exact, by monotone exhaustion and the same compactness argument as TL. For a fixed smaller time horizon, each of its upper bounds still holds after restriction from any later test. Polynomial or semialgebraic costs retain finite polynomial feasibility tests. In particular one can minimize mean return subject to any of the following constraints.

* Expected visits per excursion to each of several prescribed regions. Include all finite partial sums for an infinite region.
* Spatial moments \(\sum f(x)\pi_x/\pi_o\) for arbitrary prescribed nonnegative \(f\).
* Summability costs \(\sum_x(\pi_x/\pi_o)^\alpha\), \(0<\alpha<1\), or sums of the masses outside the \(k\) largest sites. The latter functional is increasing in every coordinate and is the supremum of its finite-set versions.

The same argument applies to nondecreasing functions of \(\tau\) by truncating \(\tau\) before evaluation. These constraints and (TO1) do not presume sampling the hidden path. They are optimization tests on possible stationary realizations of the given table.

### 3.2. A forced slow convergence of finite occupancies

Suppose there is a strict selector surplus as in [the alternating word argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). Explicitly assume a fixed family of alternating tests with \(D^k\)-square matrices of least singular value at least \(e^{-Ck}\), with all expanded costs at most exponential in \(k\), and at most \(V_*<D\) choices for each cut position given the preceding one. Then in every exact model
\[
                 \pi(F^c)\ge c(2+|F|)^{-b_0}                              \tag{TO2}
\]
for all finite \(F\), with common constants. Indeed retaining the first cut only on \(F\) gives rank at most \(|F|V_*^{k-1}\), while the operator norm error is at most \(C_1^k\pi(F^c)\) by stationarity and bounded likelihoods. Taking the first \(k\) with \(|F|V_*^{k-1}<D^k\) gives (TO2).

If the prescribed geometry has \(|B(o,R)|\le C(1+R)^n\), the optimizing realization in TL and (TO1)–(TO2) imply
\[
                 a-a_R\ge c\,a(2+R)^{-n b_0}.                            \tag{TO3}
\]
Thus the finite test estimates for optimal occupancy cannot converge superpolynomially whenever the dimension deficit is genuine and any placement exists. Conversely, either a finite inconsistency or a certified faster rate for these tests would rule out placement. Formula (TO3) applies in particular to a hypothetical line model of a generating flat torus of dimension at least two, with arbitrary fixed bandwidth.

## 4. Commuting steps on a line leave only finitely many nonlocal directions

The next argument concerns the common-control version of the placement question. It uses no probabilistic assumptions in its algebraic part. Let \(A_s\) be any family of pairwise commuting complex matrices on a subset of \(\mathbb Z\), with bandwidth \(J\ge1\), and let \(\mathscr A\) be their unital algebra. Each acts both on finitely supported columns and on finitely supported rows. Call a row or column **local** if its orbit span under \(\mathscr A\) is finite dimensional. Equivalently all its products have supports in a fixed finite set depending on that vector. In particular a finitely supported common eigenvector is local.

Let \(\mathscr L\) consist of those \(Q\in\operatorname{span}\{A_s\}\) for which every row and every column is local. The row action is on the right and the column action on the left.

**Theorem TS.** The codimension of \(\mathscr L\) in the step span is at most \(4J(2J+1)\). For rows alone or columns alone the bound is \(2J(2J+1)\). The set of controls need not be finite, countable or measurable. In particular all but finitely many linearly independent combinations of the steps, in the sense of this finite codimension, act through finite supported invariant spaces on every finitely supported input, in both orientations. The sizes and the locations of the local spaces are not assumed uniform.

### 4.1. Reducing the local test to one generator

First use only \(m<\infty\) of the matrices, \(A_1,\ldots,A_m\). A generic real linear combination \(P=\sum_i c_i A_i\) has the following property:
\[
 r\mathscr A \text{ is finite dimensional}
        \quad\Longleftrightarrow\quad
 \operatorname{span}\{rP^k:k\ge0\}\text{ is finite dimensional}             \tag{TS1}
\]
for all finitely supported rows \(r\) at once, and likewise for all finitely supported columns. The coefficients can be taken strictly positive and summing to one.

For a finite address interval \(I\), quotient \(\mathbb C[z_1,\ldots,z_m]\) by the polynomials \(f\) such that \(e_x^\top f(A)=0\) for every \(x\in I\). This is an ideal because the matrices commute. The degree-\(\le l\) part has dimension at most \(|I|(|I|+2Jl)\), taking \(|I|\) to count all integer addresses of the interval. Indeed all the tested rows are supported in the enlarged interval. Thus for every pair of different variables a nonzero polynomial relation in just that pair exists, by quadratic monomial growth. Select one such relation per pair and let \(H_{ij}\) denote its highest homogeneous part.

The common projective zero set of the \(H_{ij}\) is finite. In the chart \(z_i=1\) each other coordinate is constrained by a nonzero univariate polynomial, since the corresponding two-variable homogeneous polynomial does not vanish identically after that substitution. For \(m=1\) the projective space is already a point. Choose a real linear form \(\ell=\sum c_i z_i\) not vanishing at any of these projective points, doing so simultaneously for all integer intervals and for the analogous column ideals. Only countably many proper linear exclusions arise. The coefficients can thus be taken in the positive orthant and rescaled as claimed.

For detail, the polynomial quotient by the original relations is a finite module over \(\mathbb C[\ell]\). In each chart the quotient by the dehomogenized \(H_{ij}\) is finite dimensional, by those univariate relations. The dehomogenized \(\ell\) is invertible there, since a nonunit would vanish in a maximal-ideal quotient, a finite extension of \(\mathbb C\) and hence \(\mathbb C\) itself. Homogenizing the resulting identity for 1 shows that a power of each \(z_i\) belongs to the homogeneous ideal generated by the \(H_{ij}\) and \(\ell\). All monomials of sufficiently high degree therefore belong to that ideal. Write such a monomial as a homogeneous combination of the generators, then replace each highest part by its difference from the full relation in the original quotient. This reduces total degree apart from terms \(\ell\) times smaller monomials. Induction gives finite generation over \(\mathbb C[\ell]\).

Any row supported on \(I\) is annihilated by the interval ideal. If its \(P\)-powers span a finite space, its orbit is therefore in the sum of finitely many images of that space under fixed polynomials in the steps. This proves (TS1) including arbitrary complex coefficients of the input row.

### 4.2. Counting nonlocal directions

The finitely supported row module over \(\mathbb C[P]\), meaning the polynomial action of an indeterminate by \(P\), has rank at most \(2J\). Indeed for \(r\) independent rows over the polynomial ring their first \(l+1\) powers under \(P\) give \(r(l+1)\) complex-independent vectors in a common interval of length \(O(1)+2Jl\). This bounds \(r\). Select a maximal independent list of coordinate rows, of size at most \(2J\), allowing the empty list. A step combination \(Q\) vanishing on these rows is subject to at most \(2J(2J+1)\) scalar linear equations. For every other coordinate row there is a relation expressing a nonzero polynomial in \(P\) applied to that row as a polynomial combination of the selected rows. Multiply the relation on the right by \(Q\) and use commutation. A nonzero polynomial in \(P\) kills the resulting row of \(Q\). By (TS1) that row is local. The column proof is identical. Adding the two bounds proves the claim for finite families.

For an arbitrary family, fix any finite-dimensional span \(W\) of finitely many steps. For every finite subsystem containing these steps, require both local conditions on elements of \(W\) relative to that subsystem. These are linear subspaces of codimension at most \(4J(2J+1)\) in \(W\), and enlarging the subsystem decreases the subspaces. Their intersection still has this codimension bound by finite dimensionality.

For each address \(x\), finitely many steps suffice to span all \(e_x^\top A_s\), since those rows are supported within \(J\) addresses of \(x\). Every product row \(e_x^\top A_{s_1}\cdots A_{s_l}\) is a linear combination of products of those same finitely many steps. Commute any factor to the first position and substitute the row relation, repeating until all factors belong to that finite collection. The argument works just as well with a fixed \(Q\) on the right. Thus for \(Q\) in the intersection above the full orbit of its row at \(x\) is finite dimensional. The column argument is identical. Since \(W\) was arbitrary, TS follows.

## 5. Observable directions must occur near almost every site

The algebraic decomposition in TS acquires a spatial constraint from the word law. First consider any exact model for a finite family of distinct positive heat gaps \(s_1,\ldots,s_m\) on a closed connected manifold. The likelihood tuple is fixed. A larger control family may be restricted to these gaps. Each transition \(A_i\) preserves the common stationary probability \(\pi\). Let \(\mathcal H\) be the closed span of continuum conditional observation columns beginning at the current state, with arbitrary words using these controls. The blank is included. This space reduces every heat step, since it is invariant under each self-adjoint heat step by prepending an unobserved tick. Assume \(\mathcal H\) is infinite dimensional.

For a real unit vector \(c\in\mathbb R^m\) set \(Q_c=\sum_i c_i A_i\). Distances below count undirected jumps in a graph allowed to contain extra edges. For each \(x\) write \(B_R(x)\) for its radius-\(R\) ball. There are constants \(\kappa,\delta,C>0\), independent of the actual hidden realization, with
\[
 \pi\left\{x:\ \inf_{\|c\|_2=1}\max_{y\in B_R(x)}
                    \sum_z |Q_c(y,z)|<\kappa\right\}
                           \le C e^{-\delta R}.                           \tag{TN1}
\]
Empty addresses can be treated by using just positive-mass sites in the maximum. The same estimate holds for the common stationary reversals. Neither commutation nor a dimension deficit is assumed.

**Proof.** The continuum combinations \(\sum_i c_i K_{s_i}\) are linearly independent on \(\mathcal H\) in the sense that only \(c=0\) gives the zero operator. This follows from the infinite sequence of distinct reached energies tending to infinity. Multiply a linear dependence of \(e^{-s_i\lambda}\) by the exponential of the smallest gap and let \(\lambda\to\infty\) through these energies, then repeat. Compactness of positive heat steps and their injectivity guarantee that sequence of energies.

Pair the combinations against prepared columns on both sides. By reversibility, these are scalar observed probabilities with the varied gap at one specified position. The blank handles an empty side. Since the columns span a dense space, a finite list of these tests already detects all \(c\), by finite dimensionality of the coefficient space. Include both overall signs of every test. For every unit \(c\) some test has stationary mean at least \(4\kappa_0>0\), uniformly by compactness of the sphere.

Implement the selected test by drawing the gap index \(i\) uniformly at the indicated position and multiplying the cylinder indicator by \(\pm m c_i\). Its absolute value is at most \(m\). The conditional hidden expectation given the starting site \(x\) is at most
\[
                 \max_{y\in B_l(x)}\sum_z|Q_c(y,z)|
\]
in absolute value, with \(l\) the number of transitions in the prefix, by summing the common prefix and bounding every suffix probability by one.

Repeat that trial with a fixed number of unused transitions before each new trial, including the first. Use any one gap there. By uniform mixing of heat on the compact connected source, conditionally on the smooth history through the preceding trial the expectation is at least \(3\kappa_0\) after sufficiently many unused transitions. Indeed the positive minimum of the chosen heat kernel gives uniform geometric contraction of total variation. Choose the number of unused transitions once for this finite set of tests. Successive bounded martingale differences show that the probability the empirical mean is below \(2\kappa_0\) is at most \(C e^{-\delta N}\) for \(N\) trials.

On the hidden side, condition just before each measured trial. If the initial radius-\(R\) ball has all those row norms below \(\kappa_0\), every trial within the first \(R\) transitions has conditional mean at most \(\kappa_0\). This holds pathwise on the event, since all prefix neighborhoods lie in that initial ball. Thus the probability of this event together with empirical mean at least \(2\kappa_0\) has the same exponential bound by the forward martingale inequality in the hidden process. The joint law of trial results and independently sampled indices agrees in the two models by the mixed word identities. Taking \(N\) a fixed positive fraction of \(R\) proves the estimate for fixed \(c\).

Use a finite \(\kappa_0/(2\sqrt m)\)-net of the sphere, since \(\|Q_c(y,\cdot)-Q_{c'}(y,\cdot)\|_1\le\sqrt m\,\|c-c'\|_2\). This gives (TN1) with \(\kappa=\kappa_0/2\). Reversing the hidden transitions and reversing each controlled word gives the same continuum experiment, proving the adjoint assertion.

## 6. A line must carry the local directions throughout long intervals

Now assume bandwidth \(J\) in integer addresses and the mixed placement deficit of [the moving-window theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/heavy.md). Use a finite set of controls witnessing the deficit, sampled independently with fixed positive weights as there. Extra controls used in (TN1) need not be in this sampling. In particular the argument applies to a generating \(d\)-torus in dimension \(d\ge2\) at one fixed control for the deficit, together with any other tested positive controls.

**Theorem TD.** Fix a positive-mass root and translate it to 0. For every sufficiently large integer \(R\), at least one of the half intervals \([-R,0]\), \([0,R]\) has the following property. Every subinterval of length \(C\log R\) contains enough rows to detect **all** \(m\) specified control directions simultaneously:
\[
        \inf_{\|c\|_2=1}\max_{x\text{ in the subinterval}}
                        \sum_y|Q_c(x,y)|\ge\kappa .                        \tag{TD1}
\]
There is also the corresponding reversed-row bound on every such subinterval of the very same half interval. Constants may depend on the finite list of controls, root mass, jump bound and experiment, but the length is logarithmic in the distance scale.

**Proof.** For any finite address set \(F\) containing the root, the moving-window estimate gives
\[
      \Pr\{X_0,\ldots,X_N\in F\}\le\pi_0/2
            \quad\text{for some }N\le C_1(2+|F|)^{b_1}.
\]
Indeed it suffices to check membership at the prescribed block times in that result, taking a fixed multiple of \((2+|F|)^b\) blocks of logarithmic length. Since \(\pi(F)\ge\pi_0\), stationarity and a union bound imply that the one-step exit flux from \(F\) is at least \(c(2+|F|)^{-b_1}\). This uses no reversibility. In particular the \(\pi\)-mass near the two endpoints of any integer interval containing 0 is at least that large, counting only the \(J\) addresses just inside each endpoint.

Consequently on one of the two half intervals, every slab of \(J\) consecutive addresses strictly to that side of 0 has mass at least \(c'(2+R)^{-b_1}\). Otherwise choose one deficient slab on either side and take the interval having those slabs as its two inner boundaries, contrary to the flux estimate for sufficiently small fixed \(c'\). In each such slab there is a site of at least \(c'(2+R)^{-b_1}/J\) mass. By (TN1) and its reverse, the ball of \(C_2\log R\) jumps around every such site satisfies both tests, choosing \(C_2\) sufficiently large. The ball stays within \(J C_2\log R\) addresses of the site, so centering a slab sufficiently far inside any subinterval proves (TD1).

### 6.1. Density of finitely supported invariant rows

Assume in addition that the full step family commutes. Put \(d_0=4J(2J+1)\) and take \(m>d_0\) distinct controls. The step span has dimension \(m\) by the observed tests in Section 5. By TS there is a subspace of coefficients of dimension at least \(m-d_0\) whose corresponding matrices have both local rows and local columns under **the whole family**, including controls outside the list. Work over the reals by taking real and imaginary parts, since the steps are real.

Let \(\mathcal D\) be the vector space of local rows. The selected matrices on any subinterval in TD have all their rows in \(\mathcal D\), supported in the subinterval enlarged by \(J\) addresses on either side. Restriction to these rows is injective by (TD1). In particular each such interval contains an address \(x\) with a nonzero element of \(\mathcal D\) supported inside \([x-J,x+J]\). The same statement holds for local columns using the reversed-row bound and stationarity. We may restrict to the support common to all positive-mass sites. In that case stationary conjugation by the positive site weights is an invertible diagonal transformation on finite supports and identifies reversed rows with columns.

Taking disjoint enlarged subintervals gives at least \(c R/\log R\) independent such local rows and as many local columns in \([-R,R]\). The original support of each vector has width at most \(2J+1\). The supports of its subsequent orbit are only known to lie in some common finite set depending on that vector. This last distinction matters for long finite transient channels.

### 6.2. Disjoint packets and directional pivots

In fact there are infinitely many pairwise disjoint finite supported invariant row spaces, and likewise for columns. For a nonzero selected combination \(Q\), (TD1) gives nonzero rows arbitrarily far out. For a finite set \(F\), the columns \(Q e_y,\ y\in F\), have finite-dimensional orbit spans and hence all their orbits together have support in a finite set \(F'\). For any \(x\notin F'\) and \(A\in\mathscr A\),
\[
                  (e_x^\top Q A)(y)=(A Q e_y)(x)=0\quad(y\in F).
\]
Thus the orbit of any such nonzero row avoids \(F\). Iterate with \(F\) the union of all earlier supports. The column proof is the transpose. Each packet has a nonzero common eigenvector over \(\mathbb C\), by restricting to eigenspaces of nonscalar members until all remaining restrictions are scalar. In particular the model is impossible if any single step has all its finitely supported left eigenvectors in a fixed finite region. This conclusion requires neither normality nor a bound on eigenvalue multiplicities.

There is also a spatial restriction on the extreme diagonals independent of packet lengths. In any of the intervals of (TD1), suppose \(h\) addresses \(x\), among those used to recover a later row \(x+J\) of that interval, have no positive extreme edge \(x\to x+J\) for any step, counting missing addresses as holes. Then
\[
                             m\le (2J+h)(2J+1).                          \tag{TD2}
\]
Indeed take the first \(2J\) rows in the interval as seeds. To recover the row \(x+J\) of any tested combination \(Q\), take a step \(A\) having the extreme edge, and use
\[
    A(x,x+J)e_{x+J}^\top Q
         = (e_x^\top Q)A-\sum_{x-J\le y<x+J} A(x,y)e_y^\top Q .
\]
All rows on the right have been recovered. At a hole take the unknown row as another seed. Each seed has at most \(2J+1\) coordinates. Since (TD1) gives injectivity of restriction, the dimension count follows. The same argument works towards the left, and for both reversed directions.

## 7. A stationary state supported at infinity

The next argument applies to a single clock, including directed chains with no commuting hypothesis. It gives an exact comparison at infinity that will be used to study hidden lifts of the commutative continuum loop algebra.

Let the graph have polynomial ball growth from a root, contain the support of the step \(T\), and let \(\pi\) satisfy
\[
                    \pi\{\operatorname{dist}(o,x)>R\}
                                 \ge c(1+R)^{-\beta}.                    \tag{TA1}
\]
This is automatic under (TO2). One may equally impose (TA1) with a proper address radius \(r(x)\ge0\) having finite sublevel sets and \(|r(y)-r(x)|\le1\) on permitted jumps, such as a rescaled Euclidean or line address. Write \(p_R=\pi\{r>R\}\). The observation law at a single positive heat tick has exponential concentration for empirical frequencies of any fixed word. More generally assume this concentration.

**Theorem TA.** There are radii \(R_j\to\infty\) for which the normalized tail vectors \(v_j={\bf1}_{\{r>R_j\}}/\sqrt{p_{R_j}}\) converge weakly to zero in \(L^2(\pi)\), satisfy
\[
     \|(T-I)v_j\|_2+\|(T^*-I)v_j\|_2\longrightarrow0,
\]
and recover the entire ordered stationary table:
\[
                \langle v_j,M_w v_j\rangle\longrightarrow P(w)
                               \qquad\text{for every word }w.             \tag{TA2}
\]
Any subsequential limit on the unital \(C^*\)-algebra generated by the step, the finite likelihood tuple and the compact operators is a state annihilating the compacts and satisfying (TA2). Such a subsequence exists by separability. Neither the \(C^*\)-algebra with adjoints nor the state on that whole algebra is determined by the observed words.

**Proof.** Choose the radii so that
\[
            p_{R_j-\sqrt{R_j}}/p_{R_j+\sqrt{R_j}}\longrightarrow1.        \tag{TA3}
\]
Indeed inside \([R,2R]\) take disjoint intervals of width \(4\sqrt R\). The sum of log mass ratios across these intervals is \(O(\log R)\) by (TA1). At least one of order \(\sqrt R\) intervals has log ratio \(O((\log R)/\sqrt R)\). Take its midpoint. The weak convergence is immediate. Both transition matrices move the normalized indicators only on the width-one boundary strip, so (TA3) gives the two approximate invariances.

For any bounded function of a fixed finite hidden and observed window, expectation with weight \({\bf1}_{\{r(X_0)>R_j\}}/p_{R_j}\) changes by \(o(1)\) when the window is translated forward by at most \(\sqrt{R_j}/2\) ticks, uniformly in that translation. By stationarity one only moves the weighting event, and bounded jumps charge this change to the boundary strip in (TA3). Call this property asymptotic stationarity of the tail expectations.

Apply it to a word indicator and average over the first \(\lfloor\sqrt{R_j}/2\rfloor\) translates. Any fixed deviation from the observed word frequency has exponentially small probability in \(\sqrt{R_j}\), so it remains negligible after division by the polynomially bounded inverse tail mass. For heat this estimate follows by splitting the word occurrences into finitely many separated subsequences with enough unused steps that the conditional expectations differ from the stationary frequency by less than half the tolerance, and applying bounded martingale concentration on each subsequence. This proves convergence of the tail expectation to \(P(w)\). Enforcing that the endpoint is in the same tail changes this by \(o(1)\) using (TA3), giving (TA2).

In particular for any fixed finite-propagation operator \(D\) built from bounded site multipliers, \(T,T^*\), linear combinations and products,
\[
         Dv_j-\frac{{\bf1}_{\{r>R_j\}} D1}{\sqrt{p_{R_j}}}
                              \longrightarrow0\quad\text{in }L^2(\pi).  \tag{TA4}
\]
Both sides agree away from a bounded-width boundary strip and the unnormalized entries have a common bound. Thus for a finite family of such operators, the Gram matrices of the images of \(v_j\) can be computed by ordinary tail averages of their rows applied to 1.

If (TA1) is imposed for a common address radius and several controls, (TA2) holds for each finite prescribed control list when the corresponding experiment has exponential concentration for periodic repeats of that list. Average over the translates by multiples of the period and use the same strip argument. Positive heat times have the required block concentration.

## 8. Exponentially many commutators invisible in every observed word

We turn to one fixed positive ordinary heat tick on a flat \(d\)-torus. The generating quadratures are read through a finite spanning likelihood alphabet. Work with the visible lattice \(\mathbb Z^d\), and use a finite symmetric generating set \(\mathcal V\) of its measured frequencies, including 0. Let \(e_p\) be the corresponding characters, \(K e_p=e^{-Q(p)}e_p\) with \(Q\) positive definite, and let \(B_Q\) denote its polar form. Write
\[
         A_a=K M_{e_a},\qquad B_a=T D_a,\qquad a\in\mathcal V ,
\]
where \(D_a\) is multiplication by the same linear combination of the hidden likelihoods. Use \(A_0=K,\ B_0=T\). Products \(A_w,B_w\) correspond to actual stationary word tests with one reading on each arrival. Hidden \(D_a\) need not obey any character identities.

A frequency word \(w=a_1\cdots a_l\) is closed when its total shift is zero. Write \(v_j=\sum_{h=j}^l a_h\), \(s(w)=\sum_{j=1}^l v_j\), and \(t(w)=\sum_{j=1}^l Q(v_j)\). On every closed word the continuum action is diagonal:
\[
            A_w e_p=\exp\big(-lQ(p)-2 B_Q(p,s(w))-t(w)\big)e_p.          \tag{TC1}
\]
In particular all these operators commute. At fixed length their linear span has dimension \(O((1+l)^{2d})\), since \(|s(w)|=O(l^2)\).

For each attained \(s(w)\) among closed words of length \(l\), choose a representative \(w_*\) minimizing \(t\) in its class. Define two types of hidden operators
\[
       R_w=B_w-e^{t(w_*)-t(w)}B_{w_*},\qquad
       C_w=R_wT-TR_w .                                                     \tag{TC2}
\]
The corresponding continuum operators are identically zero, hence every insertion of either relation in an ordered word vanishes in stationary expectation. Each relation compares only two paths for \(R_w\), with coefficient at most one. The commutators use only an extra blank.

**Theorem TC.** Suppose the hidden placement has a strict one-tick selector surplus, in particular a separated bounded-jump model in dimension \(n<d\). No assumption on its stationary tails is imposed. There is a single state \(\omega\) annihilating all compact operators and matching the stationary word table, and constants \(c,C>0\), such that for each sufficiently large \(l\) both Gram matrices
\[
           \big(\omega(R_w^*R_v)\big)_{w,v},\qquad
           \big(\omega(C_w^*C_v)\big)_{w,v}                              \tag{TC3}
\]
over the closed words of length \(l\) have at least \(e^{cl}\) eigenvalues at least \(e^{-Cl}\).

Here and below the strict surplus case assumes polynomial ball growth as in Section 3.2, to ensure (TA1). In particular the spaces spanned by the hidden commutators of the closed paths with the single blank step must have exponential dimension even after quotienting by the compact operators. A model in which these lifted loops commute modulo compact operators is impossible. The same holds if all failures of the two-path identities (TC2) are confined to subexponentially many operator directions modulo compacts. The adjoints in (TC3) use the actual stationary hidden Hilbert space. The ordinary word table does not itself include those adjoint measurements.

### 8.1. A square selector with zero total shift in every entry

Take \(D>V_*=V(2L+1)\) character labels \(p_i\) and two families of common-length \(L\) halves \(T_i,W_i\) with
\[
                       T_i W_j1=\delta_{ij}1
\]
on the continuum. Here \(T_i\) denotes a selector half, not the hidden blank \(T\). Every term in the first half shifts by \(-p_i\), and in the second half by \(p_j\). To recall the construction, a box \([-m,m]^d\) gives \(D=(2m+1)^d\). A path of length \(O(m)\) prepares each character from the unit after scalar normalization. The first operation applied in \(T_i\) shifts back by \(-p_i\), normalized for the corresponding input. Apply next a diagonal filter equal to one at zero and zero at all other frequencies in the difference box. For each \(a\) in this box a zero-shift loop with \(s=-a\) is obtained from \(O(m)\) elementary pairs of opposite increments and padded to common length. Formula (TC1) gives the interpolation matrix \(e^{2B_Q(p,a)}\) up to nonzero row and column factors. It is invertible since removing the factors \(e^{Q(p)}e^{Q(a)}\) gives the strictly positive definite Gaussian matrix \(e^{-Q(p-a)}\), by integrating the squared modulus of a trigonometric polynomial against the strictly positive Fourier density. All lengths can be equalized to \(L=O(m)\) by blanks, inserted at the input of \(W_i\) or the output of \(T_i\). The volume bound for \(n<d\) supplies a surplus by fixing a sufficiently large box once.

Concatenate \(k=\lfloor l/(2L+1)\rfloor\) pairs, with a blank after each pair and final blank padding to exactly \(l\). Index the rows and columns by lists of \(k\) labels, interchanging the two labels on alternate pairs. Keep just one common class of lists for both indices, with a fixed alternating sum \(\sum_{j=1}^k(-1)^j p_{i_j}\). Choose a largest class. It has size
\[
                       s\ge D^k/(C(1+k)^d).
\]
Every entry of this retained square is a linear combination of **closed words**, and applied to the continuum constant its value is the identity matrix. The polynomial loss for retaining the same sum is the reason the commutative loop algebra can be tested.

Let \(\Gamma_l\) be the coefficient map sending a vector indexed by these closed words to its \(s\)-square matrix in the test. Its Euclidean-to-Frobenius norm is at most \(e^{C_1 l}\) since every half uses a fixed finite list. The observed statistic is the matrix of the same combinations of products of the signed letter readings, minus \(I_s\). Write \(S_j\) for that statistic on the next \(l\) ticks after \(j\). Its Frobenius norm is bounded by \(M=e^{C_2 l}\). On the smooth model its conditional mean given the starting state is zero. In particular its stationary mean and all products between entries in \(S_0,S_l\), with either entry conjugated if desired, have expectation zero.

On the hidden model put
\[
       F(x)=\mathbb E[S_0\mid X_0=x]
             =\Gamma_l\big((B_w1(x))_w\big)-I_s,\qquad
       G=(I-T)F .
\]
At each site the conditional matrix \(I_s+F(x)\) has rank at most \(r=V(L)V_*^{k-1}\). Indeed fix the hidden cut between each pair of halves. Given the starting site, there are at most \(V(L)\) choices at the first cut, and at most \(V_*\) at each subsequent one. Contributions for a fixed sequence of cuts are outer products as in Section 3.2. Thus \(s/r\ge e^{c_1 l}\) for large \(l\).

### 8.2. Hidden drift must be large in many independent directions

Use a subsequential state from TA, applicable by (TO2). Write \(\mathbb E_j\) for expectation of the stationary hidden and observed process conditioned on \(r(X_0)>R_j\) in the notation of Section 7. Here \(r(x)\) is the address radius, distinct from the rank bound. Keep \(l\) fixed when taking these limits. We have \(\mathbb E_j F(X_0)\to0\), the observed cross expectations of \(S_0,S_l\) tend to zero, and all fixed-window expectations are asymptotically stationary.

Let \(E\) be a complex linear subspace of the matrix space of dimension \(p\) with \((2p+2)r<s\), and let \(\Pi\) project onto \(E^\perp\). Then
\[
            \liminf_j\mathbb E_j\|\Pi F(X_0)\|^2\ge1.                    \tag{TC4}
\]
Indeed match the means of the projection of \(F\) onto \(E\) and the scalar \(\|\Pi F\|\) by a convex combination of at most \(2p+2\) points of the compact closure of its range, using real coordinates. The mean of \(I_s+F\) in this combination has rank less than \(s\), so its Frobenius distance from \(I_s\) is at least one. Its distance is at most \(\|\mathbb E_j F(X_0)\|+\mathbb E_j\|\Pi F(X_0)\|\). This proves (TC4) by Jensen.

Set \(H=\Pi F\). Since the conditioning concerns only \(X_0\), the forward Markov property gives
\[
 \begin{split}
 \mathbb E_j\langle H(X_0),S_0\rangle&=\mathbb E_j\|H(X_0)\|^2,\\
 \mathbb E_j\langle H(X_l),S_0\rangle&=\mathbb E_j\langle\Pi S_l,S_0\rangle
                                                    \longrightarrow0.
 \end{split}
\]
Subtract and use Cauchy–Schwarz and (TC4). Consequently
\[
 \liminf_j\mathbb E_j\|H(X_l)-H(X_0)\|^2\ge M^{-2}.
\]
Telescoping the \(l\) increments and using asymptotic stationarity bounds the left side above by \(l^2\liminf_j\mathbb E_j\|H(X_1)-H(X_0)\|^2\). The last expectation is
\[
             2\operatorname{Re}\mathbb E_j
                       \langle H(X_0),\Pi G(X_0)\rangle+o(1).
\]
Therefore
\[
           \liminf_j\mathbb E_j\|\Pi G(X_0)\|^2
                        \ \ge\ (4l^4M^6)^{-1}.                           \tag{TC5}
\]
This use of two adjacent observed blocks is what detects the commutator. A large collection of hidden conditional forecasts with almost stationary individual values would not suffice.

### 8.3. Removing all continuum directions

Let \(u(x)=(R_w1(x))_w\), \(v(x)=(C_w1(x))_w\). In \(F(x)-\Gamma_l u(x)\) only the fixed identity and the coefficient vectors of the polynomially many reference classes occur. Denote their span by \(E_0\), of dimension \(O((1+l)^{2d})\). Since \(C_w1=(I-T)R_w1\), also \(G(x)-\Gamma_l v(x)\in E_0\).

Take any subspace \(L'\) of the closed-word coordinate space of dimension at most \(e^{c_2 l}\), with \(c_2>0\) sufficiently small. Use \(E=E_0+\Gamma_l L'\) in (TC4)–(TC5), which satisfies the required strict rank inequality at large \(l\). The exponential bound on \(\|\Gamma_l\|\) now gives
\[
 \liminf_j\mathbb E_j\operatorname{dist}(u(X_0),L')^2\ge e^{-C_3l},
 \qquad
 \liminf_j\mathbb E_j\operatorname{dist}(v(X_0),L')^2\ge e^{-C_3l}.
\]

By (TA4) the limiting second-moment matrices are the complex conjugates of (TC3), with the same eigenvalues. Choose \(L'\) to span the leading \(\lfloor e^{c_2 l}\rfloor\) eigenvectors of the respective second moment. The sum of the remaining eigenvalues is at least \(e^{-C_3l}\). There are at most \(|\mathcal V|^l\) of them. This proves TC with adjusted constants.

For a concrete interpretation, for each such \(l\) there is a complex coefficient subspace of dimension at least \(e^{cl}\) such that **every** unit vector \(a\) in it satisfies
\[
            \left\|\sum_w a_w [R_w,T]\right\|_{\rm ess}\ge e^{-Cl}.
\]
Indeed use the corresponding spectral subspace of the second matrix in (TC3) and that the state vanishes on compact operators. The same assertion holds with the first matrix and the uncommuted relations, with the two subspaces possibly different. In particular the map from the noncommuting hidden operators modulo compact operators to the visible closed-word operators must have exponentially many independent zero relations at length \(l\), even after comparing paths of exactly the same length, total displacement, and sum of intermediate displacements.

## 9. A fixed finite family with exponential algebra growth at every commutator depth

The controls in Section 8 were closed paths of increasing lengths. There is a stronger finite-generator obstruction. The entire construction here uses only a single ordinary heat tick and the same finite spanning alphabet.

**Theorem TE.** In the setting of TC there is a **fixed finite list** \(H_1,\ldots,H_g\) of hidden linear combinations of closed words of one fixed length. Their continuum versions belong to a commutative diagonal algebra. Let \(\overline H_i\) denote their images modulo compact operators on \(L^2(\pi)\), and \(\mathcal A_k\) the complex span of products of at most \(k\) such images, including the identity. Then
\[
 h=\lim_{k\to\infty} k^{-1}\log\dim\mathcal A_k>0 .                        \tag{TE1}
\]
Moreover the Lie algebra \(\mathfrak g\) generated by the same images has the same upper exponential growth rate, as does every term of its derived series. Explicitly, if \(\mathfrak g_k\) denotes the span of iterated brackets of at most \(k\) generators and \(\mathfrak g^{(r+1)}=[\mathfrak g^{(r)},\mathfrak g^{(r)}]\), \(\mathfrak g^{(0)}=\mathfrak g\), then for every fixed \(r\)
\[
 \limsup_{k\to\infty}\frac1k
       \log\big(1+\dim(\mathfrak g^{(r)}\cap\mathfrak g_k)\big)=h.          \tag{TE2}
\]
Thus even a solvable Lie algebra of any fixed derived length modulo compact operators cannot lift these finitely many commuting continuum tests. This concerns the lifted tests, not the raw letter generators.

### 9.1. Fixing the generators before taking long products

Choose the retained square in Section 8.1 once, with an even number \(b\) of pairs and no extra padding beyond the blank after each pair. Its size \(s\) can be made larger than
\[
                    r=V_*^b
\]
since the surplus is strict. Take as generators the \(s^2\) scalar operator entries \(H_{ij}\) of this square. All are combinations of closed words. Their continuum versions take the constant to \(\delta_{ij}1\).

Concatenate \(k\) copies, indexing the resulting \(s^k\)-square matrix by the \(k\) row and column labels. The even choice preserves alternation at every join. For each starting site the conditional matrix \(Y_k(x)\), obtained by applying the operator entries to 1, has rank at most \(V(L)V_*^{bk-1}\le r^k\). Its mean under the normalized tails of TA tends to \(I_{s^k}\). This holds entry by entry at fixed \(k\), since these are measured products.

Let \(d_k=\dim\mathcal A_k\). Each of the \(s^{2k}\) operator entries lies in a fixed \(d_k\)-dimensional span of operator lifts plus a compact operator. Choose the lifts from actual products so all terms, including the compact differences, have finite propagation and bounded sums of absolute row entries. By (TA4), the tail mean square of a compact difference applied to 1 tends to zero, since \(v_j\rightharpoonup0\). Consequently \(Y_k(x)\) approaches, in tail mean square, a fixed matrix subspace of dimension at most \(d_k\). Its values are bounded for fixed \(k\). Passing to a subsequential limit of the matrix distributions, one gets a probability on that subspace supported on matrices of rank at most \(r^k\), with mean \(I_{s^k}\). Finite-dimensional convexity gives
\[
                         (2d_k+1)r^k\ge s^k.
\]
This proves positivity in (TE1), with \(h\ge\log(s/r)\). The limit exists by submultiplicativity of \(d_k\).

### 9.2. The Lie obstruction

We give the dimension argument to include the unbounded sequence of derived depths. In a Lie algebra generated by \(g\) elements let \(a_j\) count the number of independent new bracket directions at length \(j\), choosing a basis compatible with the length filtration. In any associative representation, products of generators of length at most \(k\) are spanned by ordered monomials of weight at most \(k\) in these basis vectors. Indeed commuting an inverted pair adds its bracket, of weight no larger than the sum of the weights and with one fewer factor. Induction on factor count and inversion count suffices. Hence the count through degree \(k\) is bounded by the partial sums of coefficients of
\[
                         \prod_{j\ge1}(1-z^j)^{-a_j}.                     \tag{TE3}
\]

For \(0<z<1\) below the convergence radius of \(\sum_j a_j z^j\), (TE3) is finite by taking logarithms. Ordered monomial growth therefore has upper exponential rate at most the upper exponential rate of the cumulative Lie dimensions (or zero in finite dimension). Since \(\mathfrak g_k\subset\mathcal A_k\), (TE1) proves (TE2) for \(r=0\).

We also need that every finitely generated Lie algebra of fixed finite derived length has subexponential growth. It suffices to verify this on the formal Lie words \(F\) on \(g\) generators with only antisymmetry and Jacobi imposed, graded by length, modulo \(F^{(r)}\). The first quotient \(F/F^{(1)}\) is abelian and finite dimensional. Suppose \(F/D\) has subexponential growth, with \(D=F^{(r)}\) and \(J=F^{(r-1)}\), \(r\ge1\). The space \(D/[D,D]\) carries the adjoint action of \(F/D\). Take homogeneous representatives in \(J\) of a homogeneous basis of \(J/D\).

As an \(F/D\)-module, \(D/[D,D]\) is generated by brackets of pairs of these representatives, with the total weights respected. Indeed a homogeneous element of \(D\) is a sum of brackets of two homogeneous elements in \(J\). Write each of the latter as a combination of representatives plus an element of \(D\) of smaller degree than the bracket. Two residual terms bracket to zero in the quotient. A single residual term is handled by induction on degree and the adjoint action. The number of necessary generating brackets through degree \(k\) is at most the square of the cumulative dimension of \(F/D\). Products of adjoint actions have the ordered bound (TE3) for \(F/D\), also subexponential. Multiplication of these two bounds proves subexponential growth of the module and then of \(F/[D,D]\).

Apply this to \(\mathfrak g/\mathfrak g^{(r)}\). It contributes subexponential dimension at every fixed depth. Subtracting that contribution from the upper exponential growth of \(\mathfrak g_k\) proves (TE2).

## 10. A quantitative cost for reordering the hidden loops

There is a norm version of the preceding obstruction. Work with the fixed finite list in TE and count each individual generator with weight one, each elementary commutator \([H_i,H_j]\) with weight two.

**Theorem TF.** There are \(\eta,c,C>0\) such that at every sufficiently large weight \(k\) there are at least \(\exp(ck)\) independent directions modulo compact operators among products with at least \(\eta k\) elementary commutators. The products may be taken in the form
\[
           S_0[H_{i_1},H_{j_1}] S_1\cdots
                           [H_{i_b},H_{j_b}]S_b,\qquad b\ge\eta k,         \tag{TF1}
\]
where each \(S_l\) is an ordered monomial, possibly empty. At least one such product has essential norm at least \(e^{-Ck}\). More precisely the Gram matrix in the same state \(\omega\) indexed by these products has at least \(e^{ck}\) eigenvalues at least \(e^{-Ck}\). All these products vanish in the continuum operator algebra.

**Proof.** Inserting generators successively into the last ordered segment of a monomial, move the new letter left across the larger ones using \(H_iH_j=H_jH_i+[H_i,H_j]\). In each summand containing the new commutator, the segment to its left is finished and future insertion takes place only in the sorted suffix to its right. This gives (TF1), now with \(b\ge0\), with no more than \(4^k\) terms counted with multiplicity for each original word of length \(k\). Indeed a branch of the computation is specified by the subset of insertion times producing commutators and the lengths of the completed sorted segments. Given these, each swap position is fixed since the new letter moves from the right. There are at most \(2^k\) choices for the subset and at most \(2^k\) for the nonnegative segment lengths at fixed \(b\) with total \(k-2b\).

The number of distinct possible terms with \(b<\eta k\) is at most
\[
      \sum_{0\le b<\eta k} g^{2b}
             \binom{k-2b+g(b+1)-1}{g(b+1)-1}.
\]
The binomial counts exponents in the \(b+1\) ordered segments. Its total exponential rate tends to zero as \(\eta\downarrow0\), by the elementary bound \(\binom{n}{m}\le(en/m)^m\). Fix \(\eta\) so this rate is strictly below \(\tfrac12\log(s/r)\) with the notation in TE.

Let \(u(x)\) collect the values on 1 at \(x\) of all terms with \(b\ge\eta k\). Their number is at most exponential in \(k\), by the same count. The conditional test matrix \(Y_k(x)\) from Section 9.1 equals the sum of a vector in a fixed subspace of dimension at most the small-\(b\) count and a linear image of \(u(x)\) of norm at most \(e^{C_0 k}\) as a map from Euclidean to Frobenius space. The insertion bound and the matrix size give this estimate.

For any subspace of the \(u\)-coordinates of dimension \(\lfloor e^{c_0 k}\rfloor\), add its image and \(I_{s^k}\) to that fixed matrix subspace. For small enough \(c_0>0\) the total dimension \(p\) satisfies \((2p+2)r^k<s^k\). Apply the convexity argument of (TC4) to \(Y_k-I_{s^k}\), whose mean tends to zero. It follows that the limiting squared distance of \(u\) from the chosen subspace is at least \(e^{-2C_0 k}\). By (TA4) and the eigenvalue argument in Section 8.3 this gives the asserted Gram estimate for (TF1). Since there are only exponentially many entries on the diagonal, at least one diagonal entry is at least \(e^{-C'k}\). Its product has the claimed essential norm. This proves TF.

In particular one cannot account for the placement deficit by a fixed number of exceptional noncommuting operations interspersed with ordinary commutative propagation. The required number of elementary failures grows linearly in the length of these hidden products, even though their continuum versions are exactly zero.

## 11. An unrestricted obstruction on directed homogeneous stretches

The preceding algebraic growth does not presume any regularity of the transition rows. We now exclude a class of genuinely asymmetric rows even when the spatial sequence of site likelihoods is completely arbitrary within a finite alphabet. The argument uses recurrence of a centered walk, a singularity of its Fourier symbol, and spatial entropy. It needs neither a tail estimate nor detailed balance.

**Theorem TH.** Use a fixed heat experiment with a strict one-tick selector surplus for the line of bandwidth \(J\), in particular a generating \(d\)-torus with \(d\ge2\). Write the positive-mass hidden sites in consecutive integer addresses. There cannot be arbitrarily long intervals of these addresses on which both of the following approximations hold uniformly, with errors tending to zero:

1. The row of probabilities of increments in \([-J,J]\) approaches a fixed probability \(p\) with \(\sum_a a p_a=0\).
2. The site likelihood vector approaches a fixed finite set of vectors.

Neither the order nor the complexity of the approximating likelihood colors is restricted. Centered increments can be asymmetric and can have directed edges with no reverse edge. For example \(p(-1)=2/3,\ p(2)=1/3\) is covered. The intervals can have arbitrarily small stationary mass. They do not have to be entire ends.

For this theorem one may use any process with exponential concentration of its ordinary word frequencies, exponential decay of its single-letter centered correlations, and the strict finite selector surplus above. The concentration constants may depend on the finite word and tolerance.

### 11.1. Every invariant scenery law must give the specified word law

Suppose the intervals exist. Take limits about their centers by diagonal compactness. The limiting likelihood coloring is a two-sided sequence on a finite set of colors. Let \(X\) be its compact shift orbit closure under the bilateral shift \(U\). Every fixed finite patch in any element of \(X\) occurs to arbitrary accuracy in the original chain, jointly with the prescribed homogeneous transition rows on the patch. Indeed first approximate it by a translated patch of the limiting sequence, then go far enough along the original interval sequence.

We recall the finite-control comparison used in [the time-reversal test](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/rigiditycuts.md). If a stochastic kernel \(B\) supported on finitely many of the original sites has invariant probability \(\nu\), and
\[
       I=\sum_x\nu_x\sum_y B(x,y)
                     \log\frac{B(x,y)}{T(x,y)}
\]
tends to zero along a sequence of such controls, their stationary observations with the original site likelihoods converge to the heat table on each fixed word. In fact the observation relative entropy for \(N\) steps is at most \(\operatorname{KL}(\nu\Vert\pi)+NI\) by the chain rule and data processing. A deviation of the empirical frequency by a fixed tolerance has target probability at most \(C e^{-c N}\). Its probability under the control is at most
\[
           \frac{\operatorname{KL}(\nu\Vert\pi)+NI+\log2}{cN-\log C}
\]
by testing that event in the relative entropy. First take \(N\) large at fixed control and use stationarity of the expected frequencies. Then take \(I\) to zero and the tolerance to zero. In particular no bound is needed on the initial entropy cost.

For the homogeneous walk itself make such controls on an interval of \(m\) consecutive addresses. A centered finite-support probability \(p\) is a convex combination of the zero increment and two-point centered probabilities on one negative and one positive increment. This follows for example by taking the extreme points of the polytope cut out by unit mass and zero mean. A pair \(-a,b\), \(a,b>0\), is implemented by a directed closed path with \(b\) steps of size \(-a\) and \(a\) steps of size \(b\). For zero use a self-loop. Each such path has bounded length and diameter depending only on \(J\).

Use normalized edge counts on each closed path as a stationary flow. Average its translates with the translating origin uniform over a common interval of \(m-O_J(1)\) interior sites, placing all paths entirely in the given interval. Mix the flows with the preceding convex weights. Incoming and outgoing marginals coincide exactly. In the interior away from a boundary strip of bounded width, every site has marginal \(1/(m-O_J(1))\) and outgoing increment probabilities \(p\), by counting each translated edge separately. The omitted strip has total mass \(O_J(1/m)\). Divide the edge counts by their row marginals on the support to obtain \(B\).

For any \(\xi\in X\), approximate this interval of \(\xi\) and its transition data to error \(o(1)\) in the original chain, choosing each successive approximation separately. Only increments of positive \(p\)-weight are used. For large \(m\) their true transition probabilities have a common positive lower bound. Thus the conditional entropy cost in the interior tends to zero and in the boundary strip it is bounded, giving \(I=o(1)\). For any fixed word its controlled probability differs by \(o(1)\) from the average of the homogeneous-walk probability over the \(m\) translates of \(\xi\) in the interval. Indeed starts further than the word length times \(J\) from the strip have the exact increment probabilities until the word ends and their likelihoods are close. The other starts have total mass \(O(1/m)\). These averages therefore converge to the prescribed table.

Integrate the conclusion under any \(U\)-invariant probability \(\mu\) on \(X\). By invariance and bounded convergence, the model with initial scenery \(\mu\), independent increments of law \(p\), and readings at the successively visited colors has exactly the prescribed stationary word law. This holds for **every** invariant probability on this compact set. In the degenerate case \(p_0=1\), initial colors alone would describe a finite mixture of independent records, impossible by the exponential rank test in Section 11.4 below. Assume henceforth that the variance is positive.

### 11.2. A Fourier cusp forces linear prediction

Let \(f\) be any centered scalar component of the likelihood vector at the origin under an invariant \(\mu\). On \(L^2(\mu)\) also write \(U\) for the unitary induced by the shift, and put
\[
            T_p=\sum_a p_a U^a,\qquad
            \varphi(\theta)=\sum_a p_a e^{ia\theta}.
\]
If \(\sigma\) is the positive circle spectral measure of \(f\) for \(U\), then
\[
       \int\varphi(\theta)^l\,d\sigma(\theta)
              =\langle f,T_p^l f\rangle,\qquad
       |\langle f,T_p^l f\rangle|\le C e^{-c l}\qquad(l\ge1).              \tag{TH1}
\]
The second bound is exactly the exponential decay of the stationary letter correlation at distinct times, by Section 11.1. No independence assumption on the colors under spatial translation was made.

In fact (TH1) implies, for small \(\epsilon>0\),
\[
                 \sigma\{|\theta|\le\epsilon\}\le C e^{-c/\epsilon}.      \tag{TH2}
\]
For real \(z>1\), expand the inverse power in the following integral and use (TH1), with the zeroth moment bounded by increasing \(C\):
\[
 \left|\int(z-\varphi)^{-k}\,d\sigma\right|
  \le C\sum_{l\ge0}\binom{l+k-1}{k-1}z^{-l-k}e^{-cl}
  = C(z-e^{-c})^{-k}\le C_1^k.                                           \tag{TH3}
\]
Let \(d(\theta)\) be distance on the circle to the finite set where \(\varphi=1\). At every such point all positively weighted increments have phase one. Thus the Taylor expansion there is the expansion at zero. Positive variance and zero mean give
\[
      1-\operatorname{Re}\varphi\ge c_2 d(\theta)^2,\qquad
      |\operatorname{Im}\varphi|\le C_2 d(\theta)^3
\]
globally by compactness. Also \(1-\operatorname{Re}\varphi\le C_2 d(\theta)^2\). Hence the argument of \(z-\varphi\) is bounded in absolute value by \(C_3 d(\theta)\), uniformly for \(z>1\).

On \(d(\theta)\le c_4/k\) the real part of the integrand of (TH3) is at least half its absolute value, for fixed small \(c_4>0\). Outside this region the absolute value is at most \((C_4 k^2)^k\). For \(0<\eta<c_4\) choose \(z=1+\eta^2/k^2\). In the smaller region \(d(\theta)\le\eta/k\), the absolute value of \(z-\varphi\) is at most \(C_5\eta^2/k^2\). Comparing positive and remaining contributions in (TH3) yields
\[
                  \sigma\{d(\theta)\le\eta/k\}\le C_6(C_7\eta^2)^k .
\]
Fix small enough \(\eta\), and round \(k\) down from \(\eta/\epsilon\) to obtain (TH2).

### 11.3. Every invariant color law has entropy zero

We include the prediction argument since the use of a finite set of limiting colors occurs here. Suppose \(f\) has nonzero orthogonal residual \(e\) after projection onto the closed span of \(U^{-1}f,U^{-2}f,\ldots\). Normalize the residual to norm one. The vectors \(U^j e\), \(j\in\mathbb Z\), are orthonormal by the past orthogonality. The projection of \(f\) onto their closed span uses just \(j\le0\) and has a nonzero constant coefficient. That span reduces \(U\). In its bilateral Fourier representation the projected spectral measure is therefore \(|H(e^{-i\theta})|^2 d\theta/(2\pi)\) for an analytic square-summable power series \(H\) with \(H(0)\ne0\), and is dominated by \(\sigma\).

Such a series satisfies \(\int\log^-|H(e^{i\theta})|\,d\theta<\infty\). Indeed the integral means of \(\log|H|\) on circles of radius less than one are bounded below by \(\log|H(0)|\) by Jensen's formula. The positive logarithm has bounded integral by the uniform squared norm. Take radii approaching one with almost everywhere convergence of the boundary values, available by \(L^2\) convergence, and apply Fatou to the negative part. But on every sufficiently small dyadic annulus \(\epsilon/2<|\theta|<\epsilon\), concavity of the logarithm and (TH2) give an upper bound for the integral of \(\log |H(e^{-i\theta})|\) of the form
\[
          \frac{\epsilon}{2}\log\big(C e^{-c/\epsilon}/\epsilon\big),
\]
bounded strictly below zero by a fixed amount. Summing over disjoint annuli contradicts integrability. Thus every scalar likelihood component lies in the closed linear span of its own strict spatial past, after centering.

In particular the color vector is determined almost surely by its strict spatial past. Equal vectors are treated as one color. Since the colors here form a finite alphabet, the conditional entropy of the present color given increasingly long finite pasts tends to zero. The entropy rate of every invariant color law on \(X\) is zero.

### 11.4. Selector complexity gives the contradiction

A finite-alphabet shift space all of whose invariant measures have entropy zero must have subexponential word complexity. To see this directly, let \(b_N\) count its length-\(N\) patterns. Choose one point for each pattern at the origin and give the representatives equal weights, a probability \(\nu_N\). Average its first \(N\) translates and pass to a subsequential weak limit \(\mu\) along maximal growth of \(N^{-1}\log b_N\). The limit is invariant. For fixed \(l\), splitting the \(N\)-word into disjoint \(l\)-blocks at each of the \(l\) offsets and averaging gives
\[
       \frac{\log b_N}{N}
       \le \frac1l H_{\bar\nu_N}(\text{first }l\text{ colors})
                          +\frac{2l\log|\mathcal C|}{N},
\]
where \(\mathcal C\) is the finite color set and \(\bar\nu_N\) is the translate average. This uses entropy subadditivity and concavity. Pass to the limit for fixed \(l\), then let \(l\) grow.

For any invariant \(\mu\) supplied by this compactness argument, Section 11.1 gives the exact target. Yet a starting scenery determines the conditional matrix of the \(k\)-pair selector test through its colors within \(O(k)\) sites of the origin, by finite propagation. For each scenery this matrix has rank at most \(V(L)V_*^{k-1}\) using the positions of the walk at the cuts. Its average is the \(D^k\)-square identity. Consequently \(b_{C k+C}\ge D^k/(V(L)V_*^{k-1})\) for an integer constant \(C\). This is exponential, a contradiction. It proves TH.

The linear prediction conclusion before the last entropy step holds even for arbitrary compact sets of limiting likelihoods. For a continuous alphabet, determination by the entire past does not by itself imply zero entropy of the shift. The finite-color restriction in TH is substantive.

## 12. Slowly varying rows and finite auxiliary channels

### 12.1. A whole-line consequence of TH

Suppose in either unbounded end the increment row vectors \(p_x=(T(x,x+a))_{|a|\le J}\) vary slowly in the sense that
\[
                  \|p_{x+1}-p_x\|_1\longrightarrow0
\]
there. Suppose the hidden likelihoods approach a finite set of colors at that end, with no condition on their ordering. If the outward mean increment has zero as a cluster value, compactness gives a subsequence of rows converging to a centered \(p\). Slow variation then gives intervals of increasing length with uniform convergence to the same \(p\), contrary to TH. The mean must therefore eventually have constant sign by slow variation, and its absolute value must be bounded away from zero.

Orient the end towards positive addresses. A uniformly positive outward mean contradicts positive recurrence. Indeed for some \(\gamma>0\), \(e^{-\gamma X_j}\) is a nonnegative supermartingale until departure from the end by the uniform Taylor estimate for bounded increments. From a sufficiently far site the probability of reaching the fixed lower boundary is strictly less than one by stopping. More directly, if the class of that site does not reach this boundary, the same stopped estimate forbids almost sure recurrence to every lower site in that class. The positive drift supplies an edge to a higher site. On the positive stationary support that edge has a return path, and the probability of returning from its upper endpoint to the lower one or below is strictly less than one.

For a uniformly negative outward mean, \(V(x)=e^{\gamma x}\) satisfies \(TV\le(1-c)V\) beyond a fixed boundary for small \(\gamma>0\), again by bounded increments. Integrate the drift of \(\min(V,N)\) against stationarity. Where \(V>N\) the drift is nonpositive, and below the fixed boundary its positive part is uniformly bounded. Thus \(\sum_x\pi_x e^{\gamma x}<\infty\) by increasing \(N\). The reverse orientation gives the corresponding left-end bound.

It follows that **a line with slowly varying transition rows on all unbounded ends and likelihoods approaching finite sets there is impossible** under the one-tick surplus. Otherwise both tails are exponentially bounded, contradicting (TO2). This proof permits the limiting rows to change continually along either end and arbitrary relative rates of convergence. The finite colors can be deterministic.

### 12.2. Independent finite phase evolution

An extension allows a strip \(\mathbb Z\times\{1,\ldots,q\}\) with vertical-coordinate jumps at most \(J\) in the integer variable and arbitrary moves among the \(q\) phases. The selector surplus uses the resulting strip ball count. Suppose on arbitrarily long full strips the transition probabilities approach
\[
               T((x,i),(x+a,j))=p_a B_{ij}
\]
uniformly, where \(p\) is centered and the fixed finite phase kernel \(B\) is irreducible and aperiodic with stationary probability \(\rho\). Suppose the vector of likelihoods across phases at each address approaches a fixed finite set \(\mathcal C\) of such tuples. Require that the weighted phase average
\[
                      c\longmapsto\sum_i\rho_i c_i
\]
be injective on \(\mathcal C\). This holds, for example, for a generic positive phase probability at any fixed finite set of distinct tuples. Then the same impossibility conclusion holds.

Indeed use the product of the finite stationary interval control of Section 11.1 with \(B\) and the product initial distribution with \(\rho\). Its entropy cost tends to zero by the same boundary estimate. Every invariant law of the limiting tuples, with independently initialized phase \(\rho\), gives the target words. On this stationary limiting system the operator is \(T_p\otimes B\). Decompose each scalar likelihood into its phase average and its complement of zero average in each fiber. The two spaces are orthogonal and invariant under both the transfer and its adjoint. On the complement the powers decay exponentially in norm by finite-state mixing of \(B\). Thus the phase average alone satisfies (TH1), since its covariances differ from the observed ones by an exponentially decreasing term. By the Fourier argument every invariant law of the finite phase-average alphabet has entropy zero. Injectivity transfers this to the tuple alphabet. Section 11.4 again gives the contradiction, allowing the \(q\) choices at the initial site and the finite phase multiplicity in each jump ball.

One need not have injectivity if the tuple process is determined by the two-sided sequence of phase averages under every invariant law on the limit hull. That condition suffices by entropy monotonicity for a measurable factor.
