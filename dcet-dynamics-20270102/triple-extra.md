# The fourth-moment defect dissipates under heat

**Theorem TE.** Let \(M,N\) be closed connected smooth Riemannian manifolds with normalized volume and ordinary heat, in common time units. Let \(J:L^2(M)\to L^2(N)\) be a real unital linear isometry intertwining heat. Suppose
\[
                 \int_N Ju\,Jv\,Jw=\int_M uvw
\]
for all smooth \(u,v,w\). Suppose the unit is cyclic on \(M\) under heat and a tuple of bounded real likelihood multipliers that \(J\) intertwines with multiplication on \(N\). Then \(J\) is pullback by a unique minimal-fiber Riemannian submersion \(N\to M\).

**Proof.** Define
\[
                 B(u)=(Ju)^2-J(u^2).
\]
Heat intertwining preserves the domains of all Laplace powers, so smooth functions are sent to smooth functions. Triple equality gives \(B(u)\perp \operatorname{ran}J\), by pairing with \(Jw\). Since the range reduces the Laplacian, the same orthogonality holds for the Dirichlet form. For \(u_t=e^{t\Delta_M}u\), set
\[
           E(t)=\int_N (Ju_t)^4-\int_M u_t^4=\|B(u_t)\|_2^2.
\]
Differentiation and integration by parts give
\[
 \begin{split}
 E'(t)&=-3\left(\|\nabla (Ju_t)^2\|_{L^2(N)}^2
                      -\|\nabla u_t^2\|_{L^2(M)}^2\right)\\
      &=-3\|\nabla B(u_t)\|_{L^2(N)}^2\le0 .                    \tag{TE1}
 \end{split}
\]
Here the Dirichlet energy of \(J(u_t^2)\) equals that of \(u_t^2\), by the isometry and generator intertwining. Consequently if \(B(u)=0\), then \(B(u_t)=0\) for every positive time.

The energy argument extends to any bounded \(u\) with \(Ju\) bounded and zero defect, by continuity at \(t=0\) in both \(L^4\) spaces. Triple equality and the orthogonality calculation extend to such inputs by heat smoothing, with uniform bounds on both sides. Each source likelihood has zero defect. For any bounded \(u\) with bounded image and zero defect and any measured likelihood \(h\),
\[
            (J(hu))^2=(Jh)^2(Ju)^2=(Jh)^2J(u^2)=J(h^2u^2).
\]
Thus every word has zero defect, and so does every real linear combination. To justify the sum assertion, the fourth-order defect
\[
   \int_N Ju\,Jv\,Jw\,Jz-\int_M uvwz
    =\langle Ju\,Jv-J(uv),\,Jw\,Jz-J(wz)\rangle
\]
is fully symmetric. In particular \(\|Ju\,Jv-J(uv)\|_2^2=\langle B(u),B(v)\rangle\), so zero defect of \(u\) makes it a transported multiplier against every smooth \(v\). For each fixed positive \(s\), apply \(P_s^M\) to linear combinations of words converging in \(L^2\) to any given input. The smoothed functions and their images converge uniformly by heat smoothing, so every element of \(P_s^M L^2\) has zero defect. Every finite spectral sum belongs to that image. Smooth spectral approximation proves the assertion for all smooth functions.

For each \(y\in N\), \(u\mapsto Ju(y)\) is now a unital real character on \(C^\infty(M)\). Its kernel has a common zero, since otherwise finitely many members would have a strictly positive sum of squares, an invertible element in the kernel. The zero is unique by separation, so \(Ju=u\circ q\) for a map \(q:N\to M\), smooth by applying \(J\) to smooth embedding coordinates. The generator product rule gives
\[
                  \Gamma_N(u\circ q,v\circ q)
                       =\Gamma_M(u,v)\circ q .
\]
Thus \(dq\) is a coisometry everywhere, with surjectivity of \(q\) by compactness and connectedness. In the Laplacian of a pulled-back function the horizontal trace gives the base Laplacian, and the vertical trace is minus the pairing with the trace mean curvature of the fibers. The generator intertwining forces that curvature to vanish. This also proves uniqueness since the operator determines all evaluations. \(\square\)

## From a three-branch table

Start with all stationary word probabilities at one positive ordinary heat tick and the data of three independent branches conditional on the same root sampled from normalized volume. Each branch may begin with one or more blank ticks, and then contain any finite observation word. First assume the closed ordinary word span is all of \(L^2(M)\) on the source. The Gram construction of [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md) yields a unital isometry into \(L^2(N)\) intertwining the tick and mark multipliers. Equivalently use strict-future columns with at least one initial wait. Their inner products are read by reversal. Their span is dense in the word space since the heat tick has dense range there. Prefixing a mark and a positive wait intertwines the corresponding product, and injectivity of heat cancels the wait. A single positive tick also determines all positive heat operators by spectral calculus.

The triple data give the required trilinear equality on linear combinations of strict-future columns. To pass to every smooth input, first apply an additional fixed positive tick to \(L^2\)-approximating columns. This supplies uniform convergence in both models, hence equality for triples of smoothed vectors. Every finite spectral sum is one such vector. Approximation in all Sobolev norms gives the claim on smooth functions. This verifies all the hypotheses of TE without presupposing the dimension of the competitor or any dictionary.

Conversely any minimal-fiber Riemannian submersion with observations pulled back intertwines ordinary heat and preserves normalized volume on pushforward, by the same Laplacian formula and uniqueness of the stationary heat probability. It agrees for every number of branches. The pullback is unique by cyclicity. For measurable likelihoods the marking relation holds almost everywhere, and for continuous ones it holds everywhere. In equal dimensions the competitors are precisely the finite marked Riemannian coverings. Under cyclicity on both sides only marked isometries remain.

Three branches are necessary in general, since the two nonisometric cyclic models [SD](small-dual.md) agree on all single records and two-branch laws by reversal. Their explicit three-bit separation is [DR1](dual-readout.md).

## An intrinsic test even without a cyclic source

Suppose only that the table has some ordinary heat realization. Denote its abstract reached Hilbert space by \(\mathcal H\), with nonpositive generator \(\Delta\) and Dirichlet form \(\mathcal E(u)=-\langle u,\Delta u\rangle\). The triple table gives the compressed multiplication
\[
              \langle T(u,v),w\rangle=\int uvw .
\]
For smooth reached vectors this is defined by the preceding smoothing argument without any ambient cyclicity. In a realization \(T(u,v)=P(uv)\) with \(P\) the orthogonal projection onto \(\mathcal H\). The projection reduces heat and preserves smoothness. The abstract smooth domain is \(\bigcap_{j\ge1}\operatorname{Dom}\Delta^j\). Define
\[
        S(u)=4\langle T(u,u),T(u,\Delta u)\rangle
                                 +3\mathcal E(T(u,u)).             \tag{TE2}
\]

**Theorem TA.** The following are equivalent.

1. \(S(u)\ge0\) for every real smooth reached vector.
2. \(S(u)=0\) for every such vector.
3. In every realization the bounded reached vectors form a multiplication algebra. Equivalently the reached space is \(L^2\) of a sub-sigma-field of the realization.
4. In some realization the bounded reached vectors form a multiplication algebra.

In particular any cyclic source certifies this property for all competitors. For the one-sided inequality it suffices to test positive-time smoothings of rational combinations of ordinary word columns. Only the sign of a fourth-degree expression calculated from triples is needed.

**Proof.** For a real bounded reached vector \(u\), set \(u_t=P_tu\) in the realization, and \(A_t=(I-P)(u_t^2)\). Splitting the ambient Dirichlet energy and differentiating as above gives the exact identity
\[
                  \frac{d}{dt}\|A_t\|^2
                           =-3\|\nabla A_t\|^2-S(u_t).           \tag{TE3}
\]
Thus under condition 1 a square initially in the reached space stays there under heat. Continuity at time zero follows in \(L^4\). To pass to products one must justify common heat times. Let \(V_0=\operatorname{span}\{1\}\). For the measured tick \(\tau\) define \(V_{j+1}\) as the span of \(P_\tau M_i V_j\), including the blank \(M_i=I\). These spaces are nested, by padding at the unit. Their union is dense in \(\mathcal H\) by the strict-future construction.

Assume every pairwise product of elements of \(V_j\) belongs to \(\mathcal H\). This is true at zero. Every \(v\in\sum_i M_i V_j\) has \(v^2\in\mathcal H\), because the measured multipliers preserve \(\mathcal H\). Consequently (TE3) gives all squares in \(V_{j+1}\) and polarization gives all products there. This proves the induction. Now every bounded reached \(u\) can be approximated in \(L^2\) by elements of \(\bigcup V_j\), whose positive-time smoothings have squares in \(\mathcal H\) by (TE3). For fixed positive smoothing time pass to the limit uniformly. Then send the smoothing time to zero in \(L^4\), proving \(u^2\in\mathcal H\). Polarization gives condition 3. For the restricted sign test use rational approximation at fixed positive smoothing times and continuity in the smooth topology.

The bounded reached vectors are a unital algebra dense in the reached space by smoothing. Simple-function approximation or the bounded monotone class theorem identifies its \(L^2\) closure with \(L^2\) of the generated sigma-field. Finally, condition 4 makes \(A_t=0\) identically for every smooth reached input, so (TE3) gives condition 2. The other implications are immediate. \(\square\)

If the sign test fails, it fails strictly at a smooth reached point accessible by fixed positive smoothing of a finite signed word list, since those points are dense in the smooth topology. Conversely, in the algebra case all finite rooted trees of ordinary conditional branch experiments are forced by the triples. Compute recursively with heat along edges and \(T\) at binary joints. At higher-valence vertices iterate \(T\) in any order, since on bounded reached vectors it is now actual associative multiplication. A bounded input's compressed products are determined by smoothing all arguments and passing to the limit in the trilinear form using uniform \(L^\infty\) bounds. No claim of manifold structure for this measurable quotient is needed.

## An error identity

The energy step has a quantitative version. Keep the exact unital isometry and heat intertwining, but omit triple equality. Write
\[
       C(u)=J^*((Ju)^2)-u^2,\qquad B(u)=(Ju)^2-J(u^2).
\]
The function \(C(u)\) is the discrepancy measured against third-branch test functions. For real smooth \(u\) and \(u_s=P_su\),
\[
\begin{split}
 \|B(u_t)\|^2+3\int_0^t\|\nabla B(u_s)\|^2\,ds
   &=\|B(u)\|^2+2\langle C(u),u^2\rangle
                 -2\langle C(u_t),u_t^2\rangle\\
   &\quad+6\int_0^t\langle C(u_s),\Delta(u_s^2)\rangle\,ds .
\end{split}                                                       \tag{TE4}
\]
Indeed the fourth-moment difference is \(\|B\|^2+2\langle C,u^2\rangle\). Its derivative is \(-3\|\nabla B\|^2+6\langle C,\Delta(u^2)\rangle\) by integration by parts. In particular for an initially transported multiplier, if \(\|C(u_s)\|_2\le\delta\) up to \(t\), then
\[
        \|B(u_t)\|_2^2\le
               \delta\left(2\|u_t^2\|_2+
                            6\int_0^t\|\Delta(u_s^2)\|_2\,ds\right).
\]
This is a bound for the specified continuum triple discrepancy. It does not replace a stability estimate for extrapolating finitely many measured words to that discrepancy.

## An alternative to cyclicity for abstract embeddings

There is a separate rigidity criterion if the operator \(J\) on the whole source is given independently of observed words. It uses high-frequency equidistribution of its image, with no transported multipliers assumed.

**Theorem TQ.** Let the smooth-manifold, unital isometry, heat and triple assumptions of TE hold, without any condition on observation multipliers. For a real Laplace eigenbasis \(\phi_j\) of the source, of energies \(\lambda_j\), suppose along some \(t\downarrow0\)
\[
    d\nu_t(y)=\frac{\sum_j e^{-t\lambda_j}|J\phi_j(y)|^2}
                        {\sum_j e^{-t\lambda_j}}\,d\mu_N(y)
                       \ \rightharpoonup\ d\mu_N(y).             \tag{TE5}
\]
Then \(J\) is again pullback by a unique minimal-fiber Riemannian submersion. This applies in particular at equal dimension and equal total Riemannian volume, or for a range invariant under a transitive isometry group of \(N\).

**Proof.** For every fixed smooth \(u\), define the bounded map \(D_u v=(Ju)(Jv)-J(uv)\). By fourth-order symmetry and orthogonality as in TE,
\[
              \|D_u\phi_j\|^2
                       =\int_N B(u)|J\phi_j|^2 .
\]
The normalized heat-weighted average of these nonnegative quantities tends to zero by (TE5), because \(B(u)\) has zero mean. This applies also to \(u^2\). For any operator \(A\) on source inputs write
\[
       \|A\|_{t}^2=\frac{\sum_j e^{-t\lambda_j}\|A\phi_j\|^2}
                             {\sum_j e^{-t\lambda_j}}.
\]
We also have \(\|D_u M_u\|_t\to0\). Indeed the commutator \([P_{t/2}^M,M_u]\) has Hilbert–Schmidt norm \(o(\sqrt{\operatorname{tr}P_t^M})\). Its squared norm is the integral of the squared heat kernel times \((u(x)-u(y))^2\). Uniform continuity controls the part near the diagonal, while the complement is exponentially small. Thus commute \(M_u\) past \(P_{t/2}^M\) in the Hilbert–Schmidt formula for \(\|D_u M_u\|_t\), using boundedness of \(D_u\).

Now
\[
              M_{B(u)}J=M_{Ju}D_u+D_uM_u-D_{u^2}.
\]
Its norm \(\|\cdot\|_t\) tends to zero, whereas its squared norm in that convention is \(\int_N B(u)^2\,d\nu_t\). This proves \(B(u)=0\) everywhere. Polarization and the final argument of TE finish the proof.

Under transitive symmetry the density in (TE5) is constant at every time. For equal dimension and equal volume, each image diagonal is bounded above by the full heat diagonal on \(N\) divided by the source heat trace. This upper bound tends uniformly to one by the ordinary heat asymptotic, so the probability densities converge in \(L^1\). \(\square\)

**Geodesically ergodic target.** Equal dimension alone suffices if the unit geodesic flow on \(N\) is ergodic in Liouville probability. More generally require that each smooth mean-zero function on \(N\) have zero invariant projection after lift to the unit cosphere. For a smooth mean-zero test \(f\), average \(M_f\) under conjugation by the half-wave group on \(N\) over times \([0,T]\), obtaining \(A_T\). Each \(J\phi_j\) is an eigenfunction, so replacing \(M_f\) by \(A_T\) preserves every diagonal entry in (TE5). Cauchy–Schwarz and enlargement to the full target eigenbasis give
\[
           \left|\int f\,d\nu_t\right|^2
                   \le \frac{\operatorname{tr}(A_T^* A_T P_t^N)}
                                {\operatorname{tr}P_t^M}.
\]
For fixed \(T\), by Egorov and the local Weyl formula the limit of the right side is the volume ratio \(\operatorname{vol}(N)/\operatorname{vol}(M)\) times the squared \(L^2\) norm in Liouville probability of the time average of \(f\) along the unit geodesic flow. Indeed \(A_T\) is of order zero with precisely that time-average symbol and the heat trace weights are radial at leading order. The mean ergodic theorem gives zero as \(T\to\infty\). This proves (TE5), and TQ applies. Since any equal-dimensional resulting submersion is a finite Riemannian cover, the volume ratio is then an integer.

The abstract hypotheses in TQ require a triple-preserving heat isometry **defined on the whole source**. For observation laws without cyclicity only an isometry between reached subspaces is supplied automatically. TA applies directly to the latter setting.
