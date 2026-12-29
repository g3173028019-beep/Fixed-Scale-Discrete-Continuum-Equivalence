# Infinite sets of heat times on a common bounded-degree graph

Fix a nonconstant complete finite band \(V\) through \(\Lambda>0\) on a closed connected smooth manifold of positive dimension, with probability volume. Let \(\mathcal T\) be an infinite set of distinct positive heat times. Require a common countable site set with positive stationary masses, a common identification of the entire band and a common bounded-degree union support. Each step is reversible and stochastic. Its complete cutoff through multiplier \(\beta_t=e^{-t\Lambda}\) must be exactly the observed space. Steps can optionally be required positive semidefinite. The steps need not commute on hidden directions. The measured words allow all finite compositions of steps from \(\mathcal T\) in every nonempty gap.

There is an intrinsic necessary and sufficient condition with **finite spectral rows**, **uniformly many adjacent rows**, and **scalar inequalities** testing their joint positive realization. The condition does not refer to any given graph, transition, site masses or correspondence of points. All the row data in each inequality involve finitely many energies. The condition allows eigenspace dimensions with no common bound. It distinguishes plain linear closure from the probability and cutoff requirements. A [constructive block theorem](degree_times_blocks.md) gives a geometric equivalence under an additional detection condition. When the time set may be chosen, [the single-step interval theorem](degree_times_interval.md) reduces the bounded-degree problem with a uniform holding floor to one positive step with finite spectral rows, by a symmetric local interpolation.

## 1. The two time endpoints

**Proposition DT0.** Existence implies
\[
                  0<\inf\mathcal T\le\sup\mathcal T<\infty .
\]
The lower bound uses the full positive-gap word comparison. The upper bound uses only the complete cutoffs, stationarity, reversibility and local finiteness on an infinite graph. Both hold even allowing negative spectrum.

Use the reached Hilbert space \(\mathcal H\), its observed multiplications \(A_f\), and its heat steps \(K_t\) as in [SG](../dimensions_20261227/spectral_graph.md). They are determined by the common records, with \(e\) the unit. The space reduces each step and is invariant under observed multiplication by injectivity. In particular it contains the powers of a nonconstant observed function and is infinite-dimensional. The joining of half words gives an isometry \(U\) into the stationary site Hilbert space, with
\[
          Ue=1,\qquad P_t U=U K_t,\qquad
          P_t M_{Uf}U=U K_t A_f .
                                                        \tag{DT1}
\]
For completeness the same reached space is obtained with just one of the times. Its step has the same energy projections as all the others, by injectivity of the scalar exponential on the energy axis. A space reducing that step reduces its spectral projections. The usual half-word construction of the isometry is consistent for mixed words since their pairings and norms are among the records after joining the two propagated terminal waits.

If \(t\downarrow0\) along a sequence, extract a subsequence converging in every entry on the common locally finite graph. Every row sum stays one, and reversibility passes to the limit \(P_0\). Point evaluation is continuous in the atomic Hilbert space. Finite row supports and (DT1) give \(P_0U=U\) and \(P_0M_{Uf}U=UA_f\). Every function fixed by \(P_0\) is constant along its positive edges by the nonnegative Dirichlet form. In particular \(Uf\) and \(Uv\), for every \(v\in\mathcal H\), are fixed on each such component. Their product is fixed too, giving \(M_{Uf}U=UA_f\). All moments of the bounded probe now agree with the smooth moments. Compact support gives equality of the one-variable laws. This is impossible since a nonconstant smooth probe has an open submersion patch on which the pushforward has a nonzero absolutely continuous part, whereas the atomic law is countably supported.

If \(t\to\infty\), extract a limit \(P_\infty\) in the same way. The spectral top on \(1^\perp\) tends to zero, since the observed nonconstant multipliers and the upper endpoint of the hidden spectrum do so. Testing first on finite vectors after removing the constant, or using the full inequality \(P_t\le\Pi_1+o(1)I\), gives \(P_\infty\le\Pi_1\), where \(\Pi_1\) projects onto constants. For distinct nonadjacent \(x,y\) put \(v=\mathbf1_x/\pi_x-\mathbf1_y/\pi_y\). Its quadratic form for \(P_\infty\) is
\[
              P_\infty(x,x)/\pi_x+P_\infty(y,y)/\pi_y\ge0.
\]
It must vanish. Positivity of \(\Pi_1-P_\infty\) gives \(P_\infty v=0\). For any two sites choose a third site nonadjacent to both, possible by infinitude and local finiteness. Thus every normalized column is identical. Stochasticity forces \(P_\infty=\Pi_1\), incompatible with local finiteness. \(\square\)

## 2. Spectral rows and their closure

All notation from now on is intrinsic to \(\mathcal H\). Take a real orthonormal basis \(f_0=e,f_1,\ldots,f_m\) of the observed space, with positive energies for the nonconstant basis members, and write \(A_i=A_{f_i}\), \(A_0=I\). The reached projections are \(\Pi_\lambda\). The following ingredients include no transition coefficients.

* Choose a countable Parseval family \(v_x\in\mathcal H\), so \(\sum_x v_x v_x^*=I\), with \(\alpha_x=\langle v_x,e\rangle>0\). Put \(g_i(x)=\langle v_x,f_i\rangle/\alpha_x\). Require bounded \(g_i\). In particular \(g_0=1\) and \(\sum\alpha_x^2=1\). Denote by \(U\) the analysis isometry in counting coordinates.
* Choose finite lists \(N(x)\) of indices, with \(y\in N(x)\) if and only if \(x\in N(y)\), and \(|N(x)|\le D\) for one integer \(D\). Self-incidence is allowed. Denote the resulting unordered pairs, including any loops, by \(\mathcal E\).
* Require \(|\{\lambda:\Pi_\lambda v_x\ne0\}|\le D\). In the column space \(\mathcal H^{m+1}\) write
\[
       F_y=(g_i(y)v_y)_{i=0}^m,\qquad
       W_{x,\lambda}=(A_i\Pi_\lambda v_x)_{i=0}^m,\qquad
       G_x(t)=\sum_\lambda e^{-t\lambda}W_{x,\lambda}.
\]
Require the simultaneous linear closure
\[
                 W_{x,\lambda}\in
                       \operatorname{span}\{F_y:y\in N(x)\}.
                                                        \tag{DT2}
\]
The same coefficients must work for all \(i\), including the unit, in this one vector inclusion. It forces each \(W_{x,\lambda}\) to have finite spectral support contained in the union of its neighbors' supports.

These conditions are necessary. Indeed for an actual comparison the row is \(v_x=U^*(\mathbf1_x/\sqrt{\pi_x})\) in stationary coordinates. In counting coordinates the symmetric matrix \(S_t\) of the step satisfies
\[
                  \sum_{y\in N(x)}S_t(x,y) F_y=G_x(t).
                                                        \tag{DT3}
\]
The unit slot bounds the span of \(K_t v_x\) over all listed \(t\) by \(D\). The exponential evaluation matrix on any two equal finite lists of distinct real energies and times is nonsingular. To see this, a nontrivial linear combination of \(k\) distinct real exponentials has at most \(k-1\) distinct zeros, by division by one exponential and induction with Rolle's theorem. Testing this first on any \(D+1\) nonzero spectral components proves the support bound. Interpolating on the actual support of \(v_x\) in all slots of (DT3) proves (DT2).

In particular the pure eigenvectors \(v_{x,\lambda}=\Pi_\lambda v_x\), omitting zeros, give a Parseval family on each eigenspace separately. For each \(i\),
\[
         A_i v_{x,\lambda}\in
             \operatorname{span}\{v_{y,\mu}:y\in N(x),\
                                            v_{y,\mu}\ne0\}.
                                                        \tag{DT4}
\]
There are at most \(D^2\) terms, and by symmetry a given term is available to at most \(D^2\) source labels. There is no required common bound on the number of frame vectors or on the dimension inside any one energy. For example this gives the intrinsic necessary bound that for every reached eigenspace there is a spanning family of vectors \(v\) with
\[
 \dim\operatorname{span}\{\Pi_{\lambda_k}A_{i_k}\cdots
        \Pi_{\lambda_1}A_{i_1}v:0\le k\le r\}
                    \le D\sum_{j=0}^r D^j .
\]
Indeed projections retain only the appropriate slots from the iterated neighborhoods. This bound is uniform over all eigenspaces. It is stronger than finiteness of the expansion for each individual vector.

## 3. Scalar test for a positive reversible closure

Here is an exact compatibility test for the frame and lists. It eliminates **all** the time-indexed transition variables, including their unobserved spectrum. Use
\[
  c_{xy}=\min(\alpha_x/\alpha_y,\alpha_y/\alpha_x),\qquad
  \mathcal V=UV\subset\ell^2,\qquad
  C_t=U K_t\Pi_V U^*+\beta_t(I-\Pi_{\mathcal V}).
\]
The first summand of \(C_t\) has finite rank. For a finite family \(\xi_x\in\mathcal H^{m+1}\) (zero off a finite list) write \(a_{xy}=\langle\xi_x,F_y\rangle\). Let \(B,L\) be arbitrary positive semidefinite real symmetric matrices supported on a finite square of indices. Use \(L=0\) throughout if the steps need not be positive semidefinite. For a real symmetric matrix \(M\) define
\[
 \begin{split}
  \mathcal J(\xi,M)
    ={}&\sum_{\{x,y\}\in\mathcal E,\ x\ne y}
            c_{xy}[a_{xy}+a_{yx}+2M_{xy}]_+\\
       &+\sum_{\{x,x\}\in\mathcal E}
                    [a_{xx}+M_{xx}]_+ ,
          \qquad [a]_+=\max(a,0).
 \end{split}                                             \tag{DT5}
\]
The nonsymmetric \(a_{xy}\) are evaluated only on the indicated incidences. For a rank-one addition to \(M\) from a vector of \(\ell^2\), the series is absolutely convergent by the common degree bound.

For each \(t\in\mathcal T\), require the following tests.

1. For all \(\xi,B,L\) as above,
\[
           \sum_x\langle\xi_x,G_x(t)\rangle-\operatorname{Tr}(B C_t)
                        \le \mathcal J(\xi,L-B).
                                                        \tag{DT6}
\]
2. For every unit \(z\in\mathcal V^\perp\), there is a scalar \(\epsilon>0\) such that for all the preceding tests and every \(\lambda\ge0\),
\[
 \sum_x\langle\xi_x,G_x(t)\rangle-\operatorname{Tr}(B C_t)
                    -\lambda(\beta_t-\epsilon)
            \le \mathcal J(\xi,L-B-\lambda z z^*).
                                                        \tag{DT7}
\]
The scalar may depend on \(z,t\). In the version with a prescribed uniform upper margin, replace \(\beta_t\) in \(C_t\) by a specified \(\gamma_t<\beta_t\) on \(\mathcal V^\perp\) and use (DT6) alone. In that version **each individual inequality has finite support** and uses only finite spectral coordinates. In (DT7) the extra rank-one direction can have infinite support. Its matrix sums are limits of finite sums in the ordinary absolute sense. A fixed uniform margin cannot simply be imposed on exact full-cutoff comparisons whose hidden spectrum can accumulate at the endpoint.

**Theorem DT.** For arbitrary finite multiplicities at individual reached energies, with no common bound, a common bounded-degree model with the stated mixed words and entire cutoffs exists if and only if a single family and lists of Section 2 satisfy (DT2), (DT6) and (DT7) for the indicated times. The upper-margin version has the corresponding equivalence with (DT6) alone. The band frame and the lists are existential and are common across the times. The tests are an infinite mathematical criterion, not a finite algorithm.

**Proof.** Consider the compact product of intervals \([0,c_{xy}]\) indexed by \(\mathcal E\), treating the variable at an edge as a symmetric entry \(S(x,y)\), and all other entries as zero. Every such matrix is a bounded self-adjoint operator of norm at most \(D\) by row and column sums. This box includes the actual counting-coordinate entries of any reversible chain with the indicated masses, since both directed probabilities are at most one. Its support function at the linear functional \(\sum a_{xy} S(x,y)+\operatorname{Tr}(M S)\) is exactly (DT5). For the rank-one test the tail of the sum converges uniformly on the compact box, by Cauchy–Schwarz and the degree bound.

The requirements on a matrix in this box are (DT3), \(C_t-S\ge0\), and, if desired, \(S\ge0\). Pairing the equality with the arbitrary \(\xi\), and the two inequalities with \(B,L\), gives (DT6). If the additional inequality \(\langle z,Sz\rangle\le\beta_t-\epsilon\) is required, its nonnegative multiplier is \(\lambda\) and gives (DT7). Conversely any finite set of the equality coordinates and quadratic inequalities has a simultaneous solution exactly when the corresponding linear tests hold. Indeed the image of the box under those finitely many continuous linear functionals is compact convex. Strict separation from the prescribed affine values times one-sided intervals, if disjoint, gives a violating linear combination, with nonnegative multipliers for the inequalities. This gives the stated tests after collecting the finite rank-one forms in \(B,L\). Testing the semidefinite inequalities on finitely supported vectors suffices by boundedness. The finite intersection property on the box gives one matrix for the full collection. The row equalities are finite-dimensional after (DT2), so arbitrary test vectors there can equivalently be restricted to the finite spans in that equality.

Thus (DT6) gives the closed convex set \(\mathcal S_t\) of solutions with the weak cutoff. On \(\mathcal V\), (DT3) in the unit slot already forces exactly \(UK_t|_V U^*\), and self-adjointness makes the orthogonal complement invariant. For each unit \(z\) in the complement, (DT7) gives a possibly different \(S\in\mathcal S_t\) with \(\langle z,(\beta_t I-S)z\rangle>0\). Each of these strict inequalities persists in a norm-open neighborhood of that vector on the unit sphere. The sphere is separable and metrizable, hence admits a countable subcover by such neighborhoods. Take a convex combination of the corresponding solutions with every coefficient strictly positive, for instance proportional to \(2^{-j}\). Since each summand has nonnegative complementary defect and some summand has strictly positive defect on any given unit vector of the complement, the resulting solution has no eigenvalue \(\beta_t\) there. If the complement is empty, any solution suffices. This proves exactly the full spectral projection condition, including possible accumulation from below. Necessity of (DT7) follows by using the original matrix at the given \(t\) and any strictly smaller positive defect at \(z\).

The positive vector \((\alpha_x)\) is fixed by the unit slot in (DT3). Transform \(S\) back by \(P_t(x,y)=\alpha_y S(x,y)/\alpha_x\). Then the transition is stochastic, reversible for masses \(\pi_x=\alpha_x^2\), and its band labels are \(g_i(x)\). Equation (DT3) is the adjoint form of (DT1). Select a solution for every \(t\) independently in this same box. The common row equations suffice to iterate every mixed word, regardless of whether two hidden actions commute. Every edge may be assigned the same positive length \(a\). The eigenspace at 1 has dimension one, so each step has connected support. This proves sufficiency and the converse was established above. \(\square\)

## 4. Entirely finite tests even for a closed cutoff

There is a countable replacement for the directions in (DT7) that also removes the infinite sums in that formula. Let \(P_\perp=I-\Pi_{\mathcal V}\) and let \(e_j\) now denote the \(j\)-th counting-coordinate vector. For each \(t\in\mathcal T\), each \(j\) and positive integer \(l\), require **some** rational \(\epsilon>0\) such that (DT6) holds for all its tests with two simultaneous upper bounds, the original \(C_t\) and
\[
      C_{t,j,l,\epsilon}
           =C_t-\epsilon P_\perp(e_je_j^*-l^{-2}I)P_\perp .
                                                        \tag{DT8}
\]
Explicitly, use independent finite positive semidefinite matrices \(B_0,B_1\), the left upper penalties \(-\operatorname{Tr}(B_0 C_t)-\operatorname{Tr}(B_1 C_{t,j,l,\epsilon})\) and the right argument \(L-B_0-B_1\). These are finite-support scalar inequalities. Only the finite entries of the displayed matrices in the squares supporting \(B_0,B_1\) are ever used, determined by \(\alpha_x,g_i(x)\) and the observed multipliers. This simultaneous test is equivalent to the exact cutoff version of DT.

Indeed given a solution \(S\) with the exact cutoff, the positive operator \(D=(\beta_t I-S)|_{\mathcal V^\perp}\) has no kernel. The weakly compact set
\[
      \{z\in\mathcal V^\perp:\|z\|\le1,\quad |z_j|\ge1/l\}
\]
does not contain zero. If nonempty, the weakly lower semicontinuous function \(\|D^{1/2}z\|^2\) attains a strictly positive minimum there. Take \(\epsilon\) smaller than that minimum. On unit vectors outside the set the requested lower bound \(\epsilon(|z_j|^2-l^{-2})\) is nonpositive, and on the set the minimum suffices. The empty case needs no restriction. This proves (DT8) by the same support function calculation.

Conversely, for each \(j,l\) obtain a solution \(S_{j,l}\le C_{t,j,l,\epsilon},C_t\) by separation. Then every solution has nonnegative complementary defect, and for each unit vector some \(j,l\) satisfy \(|z_j|>1/l\), giving strict positivity for the corresponding solution. The countable convex combination from Section 3 gives exact completeness. This argument needs no common margin in the spectrum.

## 5. Testing a whole interval

With a common proportional upper margin \(\gamma_t=(1-\delta)\beta_t\), fixed \(0<\delta<1\), each (DT6) for a fixed finite test is an upper bound on a finite real exponential polynomial in \(t\). Its right side is independent of time. On a compact interval it suffices to test the endpoints and the interior zeros of its derivative. Unless the derivative vanishes identically, there are at most one fewer such zeros than the number of distinct nonconstant exponents, by the same Rolle argument. For a closed subset of that interval, take the endpoints of the portions of the set within each monotonicity interval. This removes a time-indexed search for transitions even when the given record includes uncountably many steps.

The criterion is a sparse spectral-frame specialization of the [graph test G](../reconstruction_20261226/graph_criterion.md). It eliminates the hidden operators by local edge bounds rather than by a fixed graph's hidden spectral completion. The distinction between (DT2) and its positive realization matters. A purely algebraic sparse family cannot by itself answer the unrestricted time-set question: even a torus has a bounded-valence orthonormal frequency basis closed under the observed shifts, while either forbidden time endpoint of DT0 excludes a common graph. For times in a compact positive interval the scalar test supplies an exact compatibility condition. It does not assert that an arbitrary algebraic spanning family as in (DT4) alone implies that condition.

Even on a compact positive interval the **same frame** can pass the algebraic closure and compression tests but fail the positivity test. Take the unit circle with \(f_1=\sqrt2\cos x,\ f_2=\sqrt2\sin x\), heat eigenvalue parameter 1, and the large-time construction in [DB, part 1](degree_times_blocks.md). Use the constructed family for an interval of distinct sufficiently large times. It satisfies (DT2) by interpolation and satisfies \(U^*M_{g_i}U=A_i\) by (DT1), self-adjointness and injectivity. Its low labels have outcomes at which both observed auxiliary variables vanish and \(\alpha=r>4\). There \(g_1^2+g_2^2=2r^2\). Any positive transition at time \(s\) on these **same** labels would have
\[
    P_s(g_1^2+g_2^2)=U K_s(f_1^2+f_2^2)=2,\qquad
    2\ge (P_s g_1)^2+(P_s g_2)^2=e^{-2s}(g_1^2+g_2^2).
\]
Thus \(s<\log r\) is impossible for this frame, independently of degree. The circle itself admits a different model on any compact positive interval. This example separates the probability requirement at a specified frame from the unresolved sufficiency of bare existential algebraic sparsity in complete generality.
