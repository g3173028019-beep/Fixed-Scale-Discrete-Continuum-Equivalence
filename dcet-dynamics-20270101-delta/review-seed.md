# First derivatives suffice for affine and bunched sources

## ER1. Review and extension

I checked the rank, branch choice, finite-jet argument and the universal-competitor quantifier of [Theorem E](seed.md). In its second branch case the scale gained is \(\mu\lambda^n\), bounded below by a constant times \(\lambda^N\). Choosing the representatives from the deterministic bad-point class **before** drawing the seed avoids any measurability assumption for the whole substitution class. Taylor error in \(H\circ S\) is \(O(e^{-rN\log\Lambda})\) on the branch, hence the Hölder error of the substituted series is exponentially smaller than \(\lambda^N\) precisely under the stated strict inequality. These arguments work even if the derivative of the competing map vanishes everywhere.

There is a different proof that removes the competitor regularity threshold in two important cases. It uses normalized local charts of inverse branches and, to exclude a substitution singular everywhere, a branch at which the source has **maximal derivative norm**.

**Theorem ER.** Keep the manifold, expansion bounds, seed, and discount ranges of E. Suppose either

* \(T\) is an affine expanding map of a flat torus, with no restriction on its anisotropy, or
* \(T\in C^{1+\alpha}\), \(0<\alpha\le1\), and
  \[
            \theta=\max_x\frac{\|DT_x\|}{m(DT_x)^{1+\alpha}}<1 .
                                                            \tag{ER1}
  \]

Then the full equivalence (E1) holds almost surely simultaneously for **all \(C^1\) competitors** \(S\), including those of deficient rank. The residual may be Hölder of any order \(0<\gamma\le1\) with \(\lambda\Lambda^\gamma>1\). For example, the result applies to every \(C^{1+\alpha}\) expanding conformal map. The affine case includes arbitrary Jordan blocks whenever the fixed metric has the stipulated expansion.

The affine conclusion also transfers to \(C^1\) conjugates with the original discount condition in affine coordinates: the proof only needs a random seed law with bounded \(C^1\) samples almost surely and full finite-test covariance as in E2. For the transported law, approximation of compact bump families in \(C^1\) by finite linear combinations of the transported Gaussian functions follows by pulling back the bumps and using the same polynomial approximation. Here boundedness means each sample has finite norm.

## ER2. Normalized inverse charts

Use normal coordinates with orthonormal frames at both endpoints. They are chosen smoothly on finitely many slightly enlarged patches, allowing all choices from the finite atlas. Fix a small terminal radius \(R>0\). For \(z=T^n u\) let \(g_n\) be the inverse branch sending \(z\) to \(u\), and let \(G_n\) be its coordinate version centered at both points. Write
\[
             P_n=DG_n(0),\qquad \Phi_n=P_n^{-1}G_n .
\]
Use \(G_j,\Phi_j\) for the final \(j\) steps of this same history, all with terminal center \(z\). The derivative factors are taken in compatible frames. In the affine case every \(\Phi_j\) is the identity. In the bunched case,
\[
 \|D\Phi_n-I\|_\infty\le 1/4,\qquad
 \|\Phi_n-\Phi_j\|_{C^1}\le C\theta^j\quad (0\le j\le n).
                                                            \tag{ER2}
\]
Indeed let \(l_i=m(DT_{T^{n-i}u})^{-1}\), \(b_i=\|DT_{T^{n-i}u}\|\). A single inverse step \(F_i\) in centered normal coordinates satisfies
\[
       \|DF_i(0)\|=l_i,\quad \|DF_i(0)^{-1}\|=b_i,\quad
       \|DF_i(w)-DF_i(0)\|\le C|w|^\alpha .
\]
The input of step \(i\) has size at most \(R\Lambda^{1-i}\) by radial lifting. As \(l_i\ge L^{-1}\), multiplication of these bounds gives
\(\|DG_j\|_\infty\le C\prod_{i\le j}l_i\), with a summable logarithmic correction. Differentiating
\[
 \Phi_{j+1}-\Phi_j
  =P_j^{-1}\big(DF_{j+1}(0)^{-1} F_{j+1}(G_j)-G_j\big)
\]
therefore costs at most \(CR^\alpha\prod_{i\le j} b_i l_i^{1+\alpha}\le CR^\alpha\theta^j\). Summing and shrinking \(R\) proves (ER2). In either case \(\Phi_n^{-1}\) is uniformly Lipschitz on the ball of radius \(R/2\), by the derivative bound and the contraction mapping theorem.

Two consequences will be used. First, throughout each such inverse branch over the terminal \(R\)-ball,
\[
         \|DT^n_{u'}\|\asymp\|DT^n_u\|                             \tag{ER3}
\]
by inverting \(DG_n=P_nD\Phi_n\) and using uniformly controlled normal charts. Second, if the source displacement at \(u\) is \(P_n E v\) in these coordinates, where \(\|E\|\le R/4,\ |v|\le1\), the terminal point is exactly
\[
                A_n(v)=\exp_z(\Phi_n^{-1}(Ev)).
                                                            \tag{ER4}
\]
Here and below the orthonormal frame is implicit. Its past is obtained by the same inverse lifts.

## ER3. A uniform lower bound for normalized increments

Take two paths of the form (ER4) at the same depth \(n\) with independent histories and matrices. Use the closed unit ball of parameters \(v\), with reference \(0\). Write \(A_0,B_0\) for their source points as functions of \(v\), and consider the continuous function
\[
 \mathcal Df(v)=\lambda^{-n}
 \left[(W_\lambda(A_0(v))-cW_\lambda(B_0(v)))
              -(W_\lambda(A_0(0))-cW_\lambda(B_0(0)))\right].
\]
Assume \(\operatorname{diam}A_n\ge b>0\). Take compact discount ranges with \(\lambda\Lambda>1\) and \(c>0\) bounded above and away from zero. Require either the uniform nonresonance condition of E2 or \(c=1\) and \(d(A_n(v),B_n(v))\ge\delta>0\) throughout.

**Lemma ER3.** Almost surely the infimum of \(\|\mathcal Df\|_\infty\) over this whole class, including all depths, is positive.

For the proof, regard \(\mathcal D\) as operators from \(C^1(M)\) into continuous functions of \(v\). Their covering numbers at precision \(\varepsilon\) in operator norm are at most \(C\varepsilon^{-C_1}\). Here are details to account for the arbitrary lengths. Truncate times relative to \(n\) to \([-J,J]\), with \(J=C_2\log(1/\varepsilon)\) rounded up. The tail norm is \(O(\sup\lambda^J+\sup(\lambda\Lambda)^{-J})\) by the geometric inverse bounds. Terms of negative absolute time are omitted. Retain the last \(k=\min(n,C_3J)\) history steps with an integer \(C_3\ge1\). Replace \(\Phi_n\) by \(\Phi_k\) in (ER4). When \(k<n\) this costs \(O(\theta^k)\) in terminal position by (ER2), zero in the affine case. Backward lifts contract, forward steps cost at most \(L^J\), and discount weights in the retained window cost at most \((\inf\lambda)^{-J}\). Choosing \(C_2\) and then \(C_3\) sufficiently large makes the combined error less than \(\varepsilon/4\).

For fixed \(k\), cover terminal centers by fixed small patches with larger simply connected neighborhoods over which all sheets are defined. There are at most \(C(\deg T)^k\) choices of sheets per path and at most exponentially many choices of frames from the finite atlas. Within such a choice the approximating path depends on the terminal center with Hölder exponent \(\alpha\) and constant at most \(C^k\) in sup norm. Indeed the lifted centers move by at most a constant times the initial displacement, by lifting short segments. Normal charts vary smoothly, and the product of \(k\) forward derivatives in \(P_k^{-1}\) varies by at most \(k C^k\) times the displacement to power \(\alpha\), by telescoping. This controls \(\Phi_k\), and its inverse by (ER2). The same estimate holds with exponent one for affine maps. The matrices enter Lipschitzly. Including the retained forward and backward steps and the discount coefficients still gives at most exponential cost in \(J\), so meshes \(e^{-C_4J}\) of the bounded finite-dimensional parameters suffice. Depths beyond \(C_3J\) require no further parameter. This proves the covering bound, choosing actual representatives of nonempty cells in the class and adjusting constant factors.

By the rank lemma E2, for each representative and any chosen \(K\), there are \(K\) parameter points where the joint Gaussian density is bounded by a common \(C_K\). The inverse diameter bounds verify (E2) uniformly. On \(\|f\|_{C^1}\le H\), occurrence of any \(\|\mathcal D f\|_\infty<\varepsilon\) forces one representative into a box of radius \((1+H)\varepsilon\). Its union probability is at most \(C_{K,H}\varepsilon^{K-C_1}\). Take \(K>C_1\), use dyadic scales and then exhaust \(H\). This proves the lemma, simultaneously for countable exhaustions of the parameters and positive lower bounds.

## ER4. Testing a first derivative and excluding singular competitors

Work on the probability-one event just established. If \(\mu=\lambda^m\), set \(P=T^m,\ Q=S,\ c=1\). Otherwise set \(P=\operatorname{id},\ Q=S,\ c=\mu\). In either case the assumed residual implies
\[
                      W_\lambda\circ P-c W_\lambda\circ Q
                         \text{ is }\gamma\text{-Hölder},
\]
by subtracting the first \(m\) smooth terms and dividing by \(\lambda^m\) in the compatible case.

For any sequence of centers \(x=x_n\) let
\[
        D_n=\max(\|DT^n_{Px}\|,\|DT^n_{Qx}\|),\qquad
        r_n=\rho/D_n .
\]
Consider the ball \(\exp_x(r_nv)\), \(|v|\le1\). The two centered coordinate displacements after \(P,Q\) are \(r_nDP_xv+o(r_n)\) and \(r_nDQ_xv+o(r_n)\), uniformly by compactness for each fixed pair of maps. Multiplying by the respective \(P_n^{-1}\) of ER2, the linear parts become the matrices
\[
       E_P=\rho DT^n_{Px}DP_x/D_n,\qquad
       E_Q=\rho DT^n_{Qx}DQ_x/D_n
\]
in the chosen frames, and both remainders become \(o(1)\). For sufficiently small fixed \(\rho\), the matrices have norm at most \(R/4\). The actual terminal paths are consequently uniformly \(o(1)\) close to (ER4) with these matrices, using the inverse on the \(R/2\)-ball. The same replacement in the normalized increments costs \(o(1)\): truncate to any fixed relative time window, use uniform continuity there, then use the uniform geometric tails on both paths. The original normalized increments are
\[
           O(\lambda^{-n}r_n^\gamma)=o(1).
\]

It follows that along **any** such sequence on which
\[
   \max(\|DT^n_{Px}DP_x\|,\|DT^n_{Qx}DQ_x\|)\ \ge\ \kappa D_n,
                      \qquad \kappa>0,                           \tag{ER5}
\]
nonresonance is impossible. At resonance one must have \(d(T^n Px,T^n Qx)\to0\). Otherwise restrict to a subsequence with center separation bounded below and choose \(\rho\) small enough to retain half this separation throughout the terminal paths. One matrix has norm at least \(\rho\kappa\), hence its path has a positive diameter lower bound by (ER2). Put it first, exchanging the paths and inverting \(c\) if necessary, and apply Lemma ER3. The contradiction uses only a fixed \(o(1)\) error for this competitor. There is no common modulus of continuity imposed on competitors' derivatives.

To obtain (ER5) choose \(u_n\) maximizing \(\|DT^n_u\|\) on \(M\). Since \(P\) is a covering, the inverse branch of \(T^nP\) centered at any preimage with \(Px=u_n\) is defined on the terminal \(R\)-ball about \(T^n u_n\), shrinking \(R\) if necessary. Throughout that branch (ER3) gives (ER5) with a common \(\kappa>0\) since \(DP\) is uniformly invertible. This excludes nonresonance. At resonance, writing \(h_n\) for this branch, it forces
\[
                 \sup_z d(T^nQ h_n(z),z)\longrightarrow0
\]
on these balls by the arbitrary choice of centers. The image of \(T^nQh_n\) must therefore contain the concentric ball of radius \(R/2\) for large \(n\). In normal coordinates this follows from the degree of the identity on the boundary, unchanged relative to any point of the smaller ball by the straight-line homotopy. If \(DQ\) were singular everywhere this would contradict the equal-dimensional \(C^1\) Sard theorem. Hence the regular set of \(Q\) is nonempty.

On each compact subset of this regular set (ER5) holds uniformly by the lower bounds on both least singular values. Thus the two projected orbits become uniformly close there for all sufficiently large times. Positive expansivity gives \(T^jP=T^jQ\) on the compact set for some fixed \(j\). In particular this holds locally throughout the regular set. On a connected component a single such identity propagates from one neighborhood to the entire component. Indeed if \(T^jP=T^jQ\) at a point and \(T^kP=T^kQ\) on a connected neighborhood there, take \(k\ge j\) by increasing it if needed. Uniqueness of lifts through \(T^{k-j}\) gives the identity at level \(j\) throughout that neighborhood. Thus equality at the chosen level is both open and closed within the component.

At every point in the closure of this component the differentiated identity still holds by continuity. It forces \(DQ\) to be invertible there since \(T\) and \(P\) are local diffeomorphisms. The component is therefore closed in \(M\), and connectedness gives the desired identity everywhere. Finite cancellation proves the converse, completing Theorem ER.

This proof does not settle the critical discount \(\lambda\Lambda^\gamma=1\) or all unbunched nonlinear sources. The summable past tail and the compact family of normalized inverse charts are separate requirements.
