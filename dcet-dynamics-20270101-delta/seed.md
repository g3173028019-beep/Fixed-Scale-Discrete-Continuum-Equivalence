# A single rough germ class recovers nonlinear expanding dynamics

This note extends the scalar inverse of January chapter 8 in a different direction. There are no Fourier coordinates on the source, no conformality or arithmetic assumption and no rank condition on the competitor. The analytic randomness is spatial, as in chapters 6–7. The key is to test many increments **inside one shrinking inverse branch**. If the proposed substitution stretches that branch too much, its image supplies the test instead.

## E1. Statement

Let \(M\) be a closed connected Riemannian manifold of positive dimension and \(T:M\to M\) a fixed \(C^1\) map with
\[
 1<\Lambda\le m(DT_x)\le \|DT_x\|\le L
\]
everywhere, where \(m\) denotes the least singular value. Thus \(T\) is a covering. For one scalar \(f\), write
\[
 W_\lambda(x)=\sum_{j\ge0}\lambda^j f(T^j x).
\]
Fix a smooth embedding \(H:M\to\mathbb R^p\) and take
\[
 f=f_0+\sum_{\alpha\in\mathbb N_0^p} e^{-|\alpha|_1^2}\xi_\alpha H^\alpha,
 \qquad f_0\in C^1(M),
\]
with independent real standard normal coefficients. The perturbation is almost surely the restriction of an entire function of the embedding coordinates, by the summable Gaussian tail bound with thresholds \(e^{|\alpha|_1}\). It is real analytic for an analytic embedding.

**Theorem E.** Almost surely, simultaneously for every \(\Lambda^{-1}<\lambda<1\), every \(0<\mu<1\), and every \(C^r\) self-map \(S\) with integer \(r>\log L/\log\Lambda\),
\[
 W_\lambda-\mu W_\lambda\circ S\text{ is Lipschitz}
 \quad\Longleftrightarrow\quad
 \begin{cases}
   \mu=\lambda^m,\quad m\in\mathbb N,\ m\ge1,\\
   T^j\circ S=T^{j+m}\text{ for some }j\ge0 .
 \end{cases}                                                     \tag{E1}
\]
Almost surely each \(W_\lambda\) is nowhere locally Lipschitz, in fact nowhere differentiable. The simultaneous statements hold for a fixed source \(T\), hence for any prescribed countable list. The law does not use the source. They do not assert that a single draw works for all sources.

The reverse implication follows by cancellation after finitely many terms. If \(T\) is itself \(C^r\), the largest accepted \(\mu\) recovers the primitive discount. The accepted primitive maps are precisely the \(C^r\) lifts of \(T^{j+1}\) through \(T^j\), over all finite \(j\). Their ambiguity is real and completely described by the test. A single basepoint value determines each such lift at fixed \(j\) and also among all \(j\), by passing to a common larger level and using uniqueness of lifts. No oracle for that value is used by the test. The test uses only the scalar modulo Lipschitz functions and the smooth structure. On compact manifolds it transports under \(C^r\) coordinate changes.

The proof below also works with a residual Hölder exponent \(\gamma\le1\) in place of Lipschitz whenever \(\lambda\Lambda^\gamma>1\), using countably many rational exponents for the forward implication. The reverse implication still gives a \(C^1\) residual.

## E2. Uniform rank from two short paths

All constants in this section are uniform on compact parameter ranges with \(\lambda\Lambda>1\). Fix \(K\ge1\). Consider two paths of continuous maps \(A_i=T^i A_0, B_i=T^i B_0\) on a compact connected parameter domain \(V\). At some integer \(n\ge0\) suppose
\[
 \operatorname{diam} A_n(V)\ge b>0,\qquad
 \operatorname{diam} A_{n-j}(V)+\operatorname{diam} B_{n-j}(V)
   \le C_0\Lambda^{-j}\quad(0\le j\le n).                       \tag{E2}
\]
For a fixed \(v_*\in V\), let
\[
 D_v f=\lambda^{-n}\left[ W_\lambda(A_0v)-cW_\lambda(B_0v)
        -W_\lambda(A_0v_*)+cW_\lambda(B_0v_*)\right],
\]
where \(c>0\) ranges in a compact subset of the positive reals. We also allow just the first path, with \(c=0\). In the two-path case suppose either that \(c\lambda^s\ne1\) at every integer \(s\), uniformly away from equality on the parameter range, or that \(c\lambda^s=1\) at one fixed integer \(s\). In the latter case, if \(n+s\ge0\), require one of the following:
\[
 \inf_{v\in V}d(A_n v,B_{n+s}v)\ge\delta>0,
 \qquad\text{or}\qquad
 \operatorname{diam}B_{n+s}(V)\le b/16 .                       \tag{E3}
\]

**Rank lemma.** There exist \(v_1,\ldots,v_K\) such that the covariance matrix of \((D_{v_i}f)_{i=1}^K\) has least eigenvalue at least a positive constant independent of the paths, \(n\) and the parameters under these bounds.

**Proof.** On \(C^1\) all \(D_v\) have bounded norm by (E2) and the geometric future tail. Write \(i=n+j\) for a time in the sum. Choose \(D\) large enough that \(c\lambda^j\ge2\) for \(j<-D\) in the two-path case. Choose \(\eta>0\) smaller than \(1/4\) so that \(|1-c\lambda^j|\ge 4\eta\) at all nonresonant integers. This is uniform also on a compact exact-resonance family. Choose \(P\) large so that times \(j>P\) contribute less than \(\eta/(4K)\) on any test with sup norm at most one. We will use bumps of radius \(q=J^{-4}\), with \(J\) sufficiently large and fixed. The times \(j<-J\) then cost at most
\[
 C q^{-1}\sum_{l>J}(\lambda\Lambda)^{-l}<\eta/(4K)
\]
on tests of Lipschitz norm at most \(C'/q\). Negative absolute time indices are always omitted.

We need many centers \(z=A_n v\) pairwise more than \(10q\) apart, subject to the following exclusions.

* Remove the \(4q\)-neighborhoods of both paths at \(v_*\) for \(-J\le j\le P\). In the small-diameter alternative of (E3) remove the \(4q\)-neighborhood of \(B_{n+s}(V)\) as well.
* Fix \(J_0\) with \(\sum_{l\ge J_0}C_0\Lambda^{-l}< b/16\). Remove the \(4q\)-neighborhoods of \(A_{n-l}(V)\) for \(J_0\le l\le J\).
* Exclude centers with \(d(z,T^l z)\le C_* q\) for \(1\le l\le J_0+D+P+1\), where \(C_*\) is larger than \(10(1+L^{J_0+D+P+1})\). For these finitely many \(l\), the fixed sets of \(T^l\) are finite since expansion isolates every fixed point. The excluded sets therefore lie in finitely many balls of radii tending to zero.

To count available centers project by distance to one endpoint of a diameter of \(A_n(V)\). Its image contains \([0,b]\) by connectedness. The total interval length lost to the exclusions is at most \(b/8+O((J+P)q)+o(1)\). Thus at least a constant times \(1/q\) centers can be retained with the required separation. Choose one preimage \(v\) of each. The periodic exclusions forbid hits of the \(4q\)-ball about \(z\) by the **same** first path except at \(j=0\) in the retained window. For earlier times use \(T^l A_{n-l}v=z\). They also forbid two hits of that ball by the same second path at indices \(-D\le j\le P\). A resonant hit is impossible by (E3) for \(4q<\delta\) in its first alternative.

Join distinct candidate indices by an edge if one of their two paths in the window meets the other's \(4q\)-ball. Each sends at most \(2(J+P+1)\) directed edges by separation. The undirected graph, also on every induced subgraph, has a vertex of degree at most \(4(J+P+1)\) by averaging. Successively retaining such a vertex and deleting its neighbors gives \(K\) mutually noninterfering choices for large \(J\).

At each retained center take a smooth bump equal to one at the center, supported in its \(q\)-ball and between zero and one. Choose the final radius by checking second-path hits in the retained window, giving priority to an early hit so that partial cancellation in a transition annulus cannot occur.

1. If there is any hit at \(j<-D\) in the \(2q\)-ball, take the bump equal to one there, supported in the \(4q\)-ball.
2. Otherwise if there is a hit at \(j\ge-D\) in the \(q\)-ball, take the bump equal to one there, supported in the \(2q\)-ball.
3. Otherwise take the original bump.

In case 1 the early hit contributes at most \(-2\), and all other second-path terms have the same sign. In case 2 the only second-path term meeting the support lies on the plateau and is nonresonant. In case 3 the second path contributes zero. The resulting diagonal window entries are bounded away from zero by \(4\eta\), and off-diagonal entries vanish. All bumps have \(C^1\) norm at most \(C'/q\), with \(C'\) fixed before \(J\). The two tail bounds imply a uniform positive lower singular value for the full matrix.

These bumps may be taken from a compact family in \(C^1\) for fixed \(q\), using smooth radial cutoffs within the injectivity radius. Approximate the family to sufficiently small fixed \(C^1\) error by a finite list of polynomials in \(H\). One can extend a smooth function to a tubular neighborhood with a cutoff and use polynomial approximation with first derivatives on a containing box. The bound on \(\|D_v\|\) preserves the lower singular value. Cauchy–Schwarz on the finite list of coefficients, weighted by \(e^{|\alpha|_1^2}\), gives the asserted lower bound on the Gaussian covariance. The mean plays no role. \(\square\)

## E3. Which path to use

Work on compact discount ranges as above. For incompatible discounts take compact sets avoiding every resonance. For a compatible pair fix \(m\ge1\) with \(\mu=\lambda^m\). At a given \(N\ge m\) call a point bad if
\[
 d(T^N x,T^{N-m}Sx)>\delta .
\]
In the incompatible case call every point bad and use \(m=0\) **only for the time indices** below. Fix \(\delta>0\) small. Let \(\epsilon<\delta/8\) be so small that balls of radius \(3L\epsilon\) are strongly convex and simply connected. Cover \(M\) by finitely many closed geodesically convex coordinate balls \(V\) of diameter less than \(\epsilon/32\), of positive diameter and lying in simply connected convex neighborhoods. For each \(N\), all inverse branches \(g\) of \(T^N\) on these balls cover the source by their images, with at most \(C(\deg T)^N\) branches (unsigned sheet number). Their intermediate images satisfy
\[
 \operatorname{diam} T^i g(V)\le \Lambda^{i-N}\operatorname{diam} V
 \quad(0\le i\le N),
\]
taking geodesically convex balls. This follows by lifting short paths. More generally, if \(T^n A_0(V)\) has diameter at most \(L\epsilon\), its entire past lies in single lifted branches of a convex ball by connectedness. Hence the diameters at backward lag \(j\) are \(O(\Lambda^{-j})\).

Fix a branch with a bad point. There are two cases.

* If \(T^{N-m} Sg(V)\) has diameter less than \(\epsilon\), set \(A_0=g, B_0=Sg, n=N, c=\mu\). The previous paragraph proves (E2) for the second path up to \(N-m\). The remaining fixed number of times changes only its constant. In the compatible case all points of the branch have discrepancy at least \(\delta/2\), so (E3) holds at \(s=-m\).
* Otherwise take the **first** \(n\le N-m\) for which \(T^n Sg(V)\) has diameter at least \(\epsilon\). Set \(A_0=Sg,B_0=g,c=1/\mu\). For uniformly bounded \(C^r\) norm of \(S\) and large \(N\) this first time is positive, hence the terminal diameter is at most \(L\epsilon\). This gives (E2) with \(b=\epsilon\). At resonance \(s=m\), the second path at \(n+m\le N\) has diameter less than \(\epsilon/32\), giving (E3).

Consequently there are \(K\) increments of \(W_\lambda-\mu W_\lambda\circ S\) from one fixed point of the branch for which the covariance has least eigenvalue at least \(c_K\lambda^{2N}\). Indeed the second case multiplies the lemma's normalized vector by \(-\mu\lambda^n\). All constants are uniform for the stated ranges, even if the bad point is isolated inside the branch at the scale being tested.

## E4. Simultaneity over all substitutions

Write \(a=-\log\lambda, B=\log L, b_0=\log\Lambda\). The elementary estimate
\[
 |W_\lambda(x)-W_\lambda(y)|\le C\|f\|_{C^1} d(x,y)^{a/B}
\]
is uniform on the compact ranges in use. Split the series at \(\log(1/d(x,y))/B\), bounding the earlier differences by \(L^j d(x,y)\). Dependence in sup norm on \(\lambda\) is Lipschitz with constant \(C\|f\|_\infty\) there.

Fix integer bounds on the \(C^r\) norm of \(S\), the \(C^1\) norm of \(f\) and the residual Hölder norm of exponent \(\gamma\) (take \(\gamma=1\) for E1). Choose compact ranges with \(a<\gamma b_0\). There exists \(\tau>0\) such that throughout those ranges
\[
 \gamma b_0>a+2\tau,\qquad r b_0 a/B>a+2\tau .
\]
For each branch in E3, partition the deterministic class of triples \((S,\lambda,\mu)\) with a bad point on this branch into at most \(C e^{C_1N}\) cells. To do so quantize the two discounts and the degree \(r-1\) Taylor coefficients of \(H\circ S\) at the branch basepoint in a fixed finite source atlas to mesh \(e^{-QN}\), with \(Q>r b_0+2\). For large \(N\) the branch lies inside an ordinary coordinate ball with uniform room for Taylor's theorem, and two substitutions in one cell differ there by at most \(C e^{-r b_0 N}\), using local Lipschitz control of the inverse embedding. Choose one actual deterministic representative of every nonempty cell, before drawing the seed. No regularity of the representative selection as a function of the parameters is needed.

If any member of the cell has the asserted residual regularity, the \(K\) increments chosen for the representative in E3 all have size at most
\[
 C \exp[-(a_{\rm rep}+\tau)N].
\]
Indeed the original increments cost \(O(e^{-\gamma b_0 N})\) and replacement costs \(O(e^{-QN}+e^{-r b_0 N a_{\rm rep}/B})\) by the preceding modulus. The Gaussian density bound gives probability at most \(C_K e^{-K\tau N}\) for this deterministic box. Choose \(K\) so large that \(K\tau>C_1+\log\deg T+1\). The union bound over branches and cells is summable. It follows that almost surely **no** bounded admissible triple with bounded residual has a bad point for any sufficiently large \(N\). This argument bounds the possibly uncountable exceptional event by a countable limsup of measurable events.

For incompatible discounts this is impossible. For compatible discounts choose \(\delta\) below the uniform positive expansivity scale. Two points within \(\delta\) at all forward times coincide, since successive inverse branches contract their distances by \(\Lambda^{-1}\) whenever the two source points and their images are this close. Thus for a common sufficiently large \(N\), \(T^{N-m}S=T^N\) everywhere. Taking countable exhaustions of all bounds and discount classes proves E1.

For nowhere differentiability use the one-path lemma on every branch at \(n=N\), with \(A_0=g\). The same summable estimate, now with only the discount net, precludes oscillation \(O(\Lambda^{-\gamma N})\) on any such branch at arbitrarily large \(N\), whenever \(a<\gamma b_0\). Even a pointwise estimate \(|W_\lambda(y)-W_\lambda(x)|\le C d(x,y)^\gamma\) near one point would force exactly that oscillation on branches containing it. In particular the pointwise exponent at every point lies in
\[
 [a/\log L,\ a/\log\Lambda].
\]
This argument uses only a countable set of exponents approaching the thresholds.

## E5. Relation to the January results

No inference about entropy for arbitrary finitely differentiable maps is used here. January chapter 49 produces a sharp obstruction to such an inference from a large orbit-metric dimension. Uniform expansion here controls every inverse chart and excludes those long contracting returns. Chapter 7 covers analytic probes for the affine and conformal dimension formulas. The present inverse only needs uniform expansion and provides one fixed analytic scalar experiment even when no exact dimension formula for its graph is known. The source and any transported competitor can be nonlinear and nonconformal. A contraction direction, loss of the uniform inverse branches or the threshold \(\lambda\Lambda=1\) lies outside this proof.

## E6. What the scalar determines without a preferred lift

Every accepted substitute at \(\mu=\lambda^m\) has entropy \(m h_{\rm top}(T)\). Indeed \(F=T^j\) is a finite covering with \(F S=T^m F\), giving one inequality by projection. In reverse, choose \(\rho>0\) so that \(F\) is injective on all balls of radius \(2\rho\). For small \(t>0\), two points within \(t\) have \(S\)-images within \(\rho\). Two points within \(\rho\) whose \(F\)-images are within a sufficiently small \(u=u(t)\) are within \(t\), by compactness. Thus initial \(t\)-closeness and \(u\)-closeness of the projected orbits imply \(t\)-closeness throughout by induction. Refining a projected Bowen cover by a fixed initial cover gives the reverse entropy inequality. Consequently for a \(C^r\) source in E1, one can recover entropy from **any** accepted primitive substitution.

There is a second, direct way to use the scalar. For a sufficiently small fixed \(\epsilon>0\), put
\[
 \tau(x,t)=\min\{j\ge0:\operatorname{diam}T^j\overline B(x,t)\ge\epsilon\}.
\]
Then with the same almost sure quantifiers as E1,
\[
 \log\operatorname{osc}_{\overline B(x,t)}W_\lambda
     =-a\tau(x,t)+o(\tau(x,t)),\qquad t\downarrow0,                 \tag{E4}
\]
uniformly in the center, also uniformly over compact discount ranges. In particular the pointwise Hölder exponent, defined by comparison with the value at the center, equals
\[
 \frac{a}{\displaystyle\limsup_{t\downarrow0}
                    \frac{\log(1/t)}{\tau(x,t)}} .
\]

For the proof write \(n=\tau(x,t)\). This time is finite by expansion of local distances. The terminal diameter is in \([\epsilon,L\epsilon]\), so all past diameters are \(O(\Lambda^{i-n})\) at time \(i\) by the inverse lift argument. Summing gives the upper oscillation bound \(C\lambda^n\). For the lower bound the one-path lemma applies to the ball itself, with \(A_0\) the inclusion. For simultaneous control of all balls of escape time \(n\), partition centers and radii into cells at mesh \(e^{-Qn}\), choosing one genuine representative of escape time \(n\) in each nonempty cell. Two such balls have Hausdorff distance \(O(e^{-Qn})\) by the length metric. There are at most \(C e^{C_2 n}\) cells including the discount mesh. Given any small \(\sigma>0\), take \(Q\) so large that replacing the ball and discount changes oscillation by \(O(e^{-(a+2\sigma)n})\) on bounded seed classes, using the Hölder modulus in Section E4. Oscillation below \(e^{-(a+\sigma)n}\) would therefore force \(K\) representative increments in a box of that order. Its probability is \(O_K(e^{-K\sigma n})\). Choosing \(K\sigma>C_2+1\) and then letting \(\sigma\) decrease through a countable sequence proves (E4). Finitely many uniform initial times cause no issue since \(n\ge\log(\epsilon/(2t))/\log L\). The changes caused by adding a Lipschitz function are negligible since \(t=O(\Lambda^{-n})\).

**Conformal consequence.** Suppose \(DT_x\) is a similarity of factor \(e^{\psi(x)}\), still only \(C^1\) regularity of the map. Write \(S_n\psi(x)=\sum_{i<n}\psi(T^i x)\). Then
\[
 \operatorname{Hol}_x W_\lambda
   =\frac{a}{\limsup_n S_n\psi(x)/n}.
\]
Furthermore, the critical exponent for covering the manifold by arbitrarily small balls with cost \((\operatorname{osc}_B W_\lambda)^p\) is exactly
\[
 p_*:=\inf\left\{p>0:
  \lim_{r\downarrow0}\inf_{M\subset\bigcup B_i,\ \operatorname{rad} B_i\le r}
       \sum_i(\operatorname{osc}_{B_i}W_\lambda)^p=0\right\}
    =\frac{\log\deg T}{a}=\frac{h_{\rm top}(T)}a .                \tag{E5}
\]
Here the covers are countable and taken by closed balls of positive radius. No candidate substitution is needed to compute this ratio.

Indeed along any inverse branch of length \(n\) on a fixed small convex ball the sums \(S_n\psi\) differ by \(o(n)\) uniformly, by summing the modulus of continuity at radii \(C\Lambda^{-j}\). For any fixed small radius \(R>0\), the inverse image branch of \(\overline B(T^n x,R)\) containing \(x\) therefore contains and is contained in balls about \(x\) of radii
\[
 R e^{-S_n\psi(x)-o(n)},\quad R e^{-S_n\psi(x)+o(n)}
\]
respectively. The outer bound follows by lifting radial segments. For the inner bound map a shortest path to the branch boundary forward, using the conformal derivative bound until the first exit. Take \(R<\epsilon/3\) and denote a uniform inner radius above by \(r_n(x)\). Then \(\tau(x,r_n(x))>n\). At an actual escape time \(n\), the same argument on a ball of radius \(2L\epsilon\) about \(T^n x\) bounds the whole input ball from outside by the second radius estimate, while \(t>r_n(x)\). Hence \(\log(1/t)=S_n\psi(x)+o(n)\). The radii \(r_n(x)\) give the opposite inequality for the limsup in (E4), proving the pointwise formula.

For (E5) put \(D=\deg T\). A probability \(\nu\) stationary for uniform random choice of one inverse image exists by averaging the iterates of the associated continuous probability kernel and taking a weak limit. It gives mass at most \(D^{-n}\) to a ball of escape time \(n\), since \(T^n\) is injective there. Thus (E4) gives the lower critical bound by summing over a cover. For the upper bound cover by \(O(D^n)\) inverse branches of fixed small balls. On each branch the outer radius just obtained and the minimum of \(r_n(y)\) over its points differ by at most a factor \(e^{o(n)}\), by distortion. A Riemannian packing bound therefore covers each branch by \(e^{o(n)}\) balls centered on it of escape time greater than \(n\). On these balls the oscillation is at most \(C\lambda^n\). This proves the upper critical bound. Finally \(h_{\rm top}(T)=\log D\) follows directly by covering with inverse branches of arbitrarily small balls and separating the \(D^n\) inverse images of a single point at the uniform sheet separation scale.
