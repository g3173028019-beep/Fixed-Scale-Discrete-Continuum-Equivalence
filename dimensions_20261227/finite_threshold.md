# A sharp change of dimension at four insertions

27 December 2026. This example isolates the effect of the declared observation order. Keep the same smooth target, the same complete cutoff, positive definite reversible steps, uniformly bounded degree, uniformly positive nonzero transition entries, comparable masses, and even a point-separating band. The possible microscopic exponents still change when one more insertion is admitted.

## 1. The classification

Use either the first complete nonconstant band of a square flat \(d\)-torus or that of a round \(d\)-sphere, \(d\ge2\). Normalize the smooth metric so the first positive eigenvalue is 1. Write \(q\) for its multiplicity, respectively \(2d\) or \(d+1\). Fix \(H\) large, step \(t=H^{-2}>0\) and cutoff multiplier \(\beta=e^{-t}\). With physical lengths scaled by \(aH\) the time is \(a^2\), the positive microscopic edge length \(a\) being fixed. Compare all stationary words through order \(m\), including simultaneous products and arbitrary nonnegative integer waits, with a single unital identification preserving the inner product and complete band action.

**Theorem F6.** In finite connected graphs with diameter comparable to \(H\) and ball counts comparable to \(r^n\) at every center through that diameter, the following are exactly the exponents admitting such realizations at every sufficiently large specified \(H\), uniformly in the constants.

| Observation order | Admissible real growth exponents |
|---|---|
| \(m=2\) or \(3\) | \(n\ge1\) |
| Any fixed \(m\ge4\) | \(n\ge d\) |

All constructions can satisfy positive definiteness, uniformly bounded degree, uniform lower bounds on all positive transition entries, stationary masses comparable to \(H^{-n}\), point separation by the band, and evaluation displacement between \(c/H\) and \(C/H\) on every nonloop edge in orthonormal band coordinates. No hypothesis about evaluation displacement is needed for the lower bounds. Each statement has a single-size version. A diameter path gives \(|B(x,r)|\ge r+1\) at its end through the diameter. For \(m\ge4\) the first phases or sphere coordinates give \(|B(x,r)|\ge c\min(r,H)^d\) at every center by [F2](finite_growth.md), using just the static fourth and central-gap fourth tensors at gaps 1 and 2. Thus these lower exponents have explicit meaning with fixed constants at a finite radius. Sufficiency for \(m\ge4\) follows from [F3](finite_lifts.md), since products through any fixed degree have finite spectral support and the bands are embeddings.

For \(d=4\), the change at order four is from every \(n\ge1\) to every \(n\ge4\). Point separation and observation for arbitrarily long waits through order three do not prevent the collapse. The third-order model will generally have evaluations outside the continuum band image. The observation specification supplies no such image constraint. Requiring the additional fourth identities would change the problem.

## 2. A one-dimensional growth base

Use the cross-polytope vertices \(\{\pm e_i:1\le i\le q\}\subset\mathbb R^q\). Join all pairs with distinct coordinate indices. Replace each original edge by a path of \(L=\lfloor H/2\rfloor\) edges, with disjoint new interiors. The simple random walk \(W\) has stationary masses proportional to degrees, all comparable to \(1/L\). Interpolate the vertex vectors along each subdivided original edge \(v,w\) by
\[
          F_j=v\cos(j\theta)+w\sin(j\theta),\qquad
               0\le j\le L,\qquad \theta=\pi/(2L).
\]
These are distinct points of the unit sphere when common endpoints are counted only once. Their coordinates are eigenvectors of \(W\) at \(\cos\theta\). Interior averaging is the cosine recurrence, and the other endpoint contributions at a hub cancel in opposite pairs.

This is the entire first nonconstant eigenspace. For an eigenvalue \(\cos\gamma\), \(0<\gamma\le\theta\), the value at position \(j\) between two hubs is forced to be
\[
        \frac{\sin((L-j)\gamma)f(v)+\sin(j\gamma)f(w)}
             {\sin(L\gamma)} .
\]
The hub equation thus requires the hub values to be an eigenvector of the original normalized adjacency at \(\cos(L\gamma)\). That adjacency has eigenvalues \(1,0,-1/(q-1)\), respectively on constants, the \(q\)-dimensional antipodally odd subspace, and centered antipodally even vectors. A solution vanishing at all hubs is zero by the same interpolation formula. Hence nothing lies strictly between \(\cos\theta\) and 1 and the claimed multiplicity is exact.

Define the step
\[
       Q=(1-\eta)I+\eta W,\qquad
       \eta=(1-\beta)/(1-\cos\theta).
\]
For all sufficiently large \(H\) this \(\eta\) lies between \(1/8\) and \(3/8\) by the elementary sine and exponential expansions, its leading constant being \(2/\pi^2\). The step is positive definite, with least eigenvalue at least \(1/4\). Its first nonconstant eigenvalue is exactly \(\beta\). Antipodal symmetry preserves the masses and negates the whole vector \(F\). Thus every cubic moment of this first eigenspace vanishes. This is precisely the centered cubic tensor for the round sphere or square torus, using the antipodal map or translation by \(\pi\) in every angular variable. An arbitrary orthonormal identification therefore matches the first three static tensors, including constants. Every three-factor observation with waits \(j,k\) is the static pairing of \(Q^j f,g,Q^k h\) by reversibility. This proves all requested waits.

The graph diameter is comparable to \(L\). Every ball has size comparable to \(r\) through that diameter, since there are a fixed number of subdivided paths and each contributes at most \(O(1+r)\) sites. The hub vectors and all interior vectors have adjacent distance \(2\sin(\theta/2)\). Their Gram matrix is \(I/q\) under the stationary law by signs and permutations. Thus the construction already proves all upper assertions at \(n=1\).

## 3. Every larger real exponent

Write \(\alpha=n-1>0\). Use the binary label blocks of [F3, Section 3](finite_lifts.md), \(b_j=\lfloor\alpha j\rfloor-\lfloor\alpha(j-1)\rfloor\). Here \(1\le j\le J\), with \(J\) maximal for \(s_J=2^J\le\delta L\), where \(\delta<1/8\) is fixed small. On each path mark level \(j\) at those vertices whose distance to the nearest hub equals \((k+1/2)s_j\), \(s_j=2^j,\ k\ge0\) an integer. The marked sets are disjoint, are preserved by inversion of all hub signs, and meet every path within distance \(s_j\) of every one of its vertices. Indeed on either half of the path the nearest-hub distance runs through all integers up to the midpoint.

Use the transition (F7) of F3 over \(Q\), resampling the marked bits at either end of every nonloop base move and leaving the lifted holds unchanged. As there, this is a reversible positive definite transition, diagonalized in the binary labels into principal compressions of \(Q\) plus diagonal blocks. To check the upper gap here directly, for any function vanishing on the marked set of one level \(j\), telescope from each site on its path to a marked site within \(s_j\) edges. Each edge is used by at most \(2s_j+2\) such starting sites on that path. Cauchy–Schwarz, the masses comparable to \(1/L\) and the positive edge probabilities yield
\[
               \|f\|^2\le C s_j^2\langle f,(I-Q)f\rangle .
\]
Count hubs on incident paths with their bounded multiplicities. Thus any nontrivial character has eigenvalues at most \(\max(1-c/(\delta L)^2,1-\eta)<\beta\) after choosing \(\delta\) small. The pulled-back band remains complete.

For a ball of radius \(r\), nearest-hub distances lie in an integer interval of length at most \(2r\). Of the levels above \(j_0=\lceil\log_2(2r+2)\rceil\) at most one can be encountered, since their marked heights are multiples of \(2^{j_0}\). The upper label count is consequently \(O(r^\alpha)\). Every prescribed block through level \(l\le J\) can be changed by a round trip to its mark and a two-edge trip there, costing at most \(C2^l\) steps for all those blocks together. Thus all \(2^{\lfloor\alpha l\rfloor}\) labels combine with any base vertex in the remaining ball. Taking \(C2^l\le r/2\) and using \(2^J\asymp L\) gives the lower count \(\gtrsim r^{1+\alpha}\) through the diameter \(\asymp L\), with the trivial adjustment at small radii. The masses are comparable to \(L^{-1-\alpha}\). Every nonloop edge still moves the base to a distinct nearest neighbor.

## 4. Exact radial perturbation removing repeated values

The following identity is useful even without the particular graph. Write \(P\) for the lifted step, \(w_i\) for its masses, \(c_{ij}=w_iP_{ij}\) for \(i\ne j\), and \(F_i\) for the pulled-back vector. It satisfies
\[
          \sum_{j\ne i}c_{ij}F_j
                    =\left(\sum_{j\ne i}c_{ij}-(1-\beta)w_i\right)F_i .
\]
Take any positive numbers \(\gamma_i\) sufficiently close to one. Put \(F_i'=\gamma_i F_i\), \(c_{ij}'=c_{ij}/(\gamma_i\gamma_j)\) and set
\[
 (1-\beta)w_i'=\sum_{j\ne i}c_{ij}'
       -\frac{\sum_{j\ne i}c_{ij}-(1-\beta)w_i}{\gamma_i^2}.
 \tag{F13}
\]
Restore the loops by \(c_{ii}'=w_i'-\sum_{j\ne i}c_{ij}'\), and normalize all masses and flows by the same total. Since \(\sum_{j\ne i}c_{ij}'F_j'=\gamma_i^{-1}\sum_{j\ne i}c_{ij}F_j\), this gives **exactly** \(P'F'=\beta F'\). At \(\gamma=1\) one recovers the original system. For each fixed size, take displacements small enough to preserve all strict signs, the uniform mass and transition bounds within fixed factors, positive definiteness and the strict complementary spectral gap, by continuity in symmetric coordinates. No uniform perturbation radius is asserted.

Choose the \(\gamma_i\) equal on each antipodal pair (same binary label) and distinct between different pairs, with \(|\gamma_i-1|<L^{-2}\). The new vectors separate every site, since the old vectors had unit length and each antipodal pair has opposite signs. All adjacent differences remain comparable to \(1/L\). The antipodal automorphism preserves the new masses and reverses the vectors, so the centered cubic tensor is still zero. Whiten the covariance by an invertible linear map, uniformly bounded above and below since the original covariance was \(I/q\) and the perturbation can be arbitrarily small. This finishes the third-order comparison and all the other requirements of F6. The construction deliberately leaves the common radius constraint when multiplicities are split. The radius constraint is a fourth-order observation.

At \(n=1\), even without the perturbation one sees a specific fourth-order failure. For \(q\ge3\), take distinct coordinate indices \(i,j,k\). At every site \(F_iF_jF_k=0\), as at most two components are nonzero. More directly, in orthonormal coordinates \(Z=\sqrt q F\), let \(D=\sum_i E Z_i^4\). In the subdivision model \(D=3q^2/4\) for \(L\ge2\). Indeed on each edge the stationary weights are trapezoidal with half endpoint weights, and the mean of \(\cos^4(j\theta)+\sin^4(j\theta)\) is \(3/4\). For the round sphere \(D=3q^2/(q+2)\) in every orthonormal basis by rotational invariance. For the square torus each unit linear probe has fourth moment at most 3, by expanding a sum of independent phase coordinates of variances summing to one. The sharper bound is \(3-3/(2d)\) by Cauchy–Schwarz on their variances. Hence \(D\le q(3-3/(2d))<3q^2/4\) for \(q=2d,\ d\ge2\). No choice of band identification repairs the fourth form.

## 5. Even arbitrarily high static order can leave only one growth dimension

**Theorem F7.** For the square \(d\)-torus in F6, \(d\ge2\), append **any fixed finite order of static moments** to the observations through three factors at arbitrary waits. Microscopic growth one remains attainable with all the regularity requirements in F6. Every evaluation lies on the actual joint phase image and distinct evaluations have continuum separation at least \(c/H\) on the reference torus. A particular delayed fourth entry at one gap fails by an exact positive amount.

Choose an even integer \(M>\max(4,m_0)\), where \(m_0\ge4\) is the requested static order. Write \(\varphi=2\pi/M\). The finite group of hubs is
\[
         A=\{i\in(\mathbb Z/M)^d:\ \text{all coordinates have the same parity}\}.
\]
Join \(i\) to every \(i+\sigma\) with \(\sigma\in\{-1,1\}^d\). The signs generate \(A\), since differences yield \(2e_j\) and the all-ones vector is available. The normalized adjacency has eigenvalue
\[
                       \prod_{j=1}^d\cos(\varphi k_j)
\]
on the character indexed by \(k\) restricted from the ambient group. Two such characters coincide exactly when their difference is \(M/2\) in an even number of coordinates and zero elsewhere, by testing \(2e_j\) and the all-ones vector. These restrictions exhaust the characters by counting. The largest nonconstant eigenvalue is \(\cos\varphi\) with multiplicity \(2d\). Indeed every factor of modulus below one has modulus at most \(\cos\varphi\), and a positive product attaining this bound has precisely one such factor. All minus signs can be removed by the even-coordinate equivalence, leaving a single index \(\pm1\).

Subdivide each edge into \(L=\lfloor\varphi H/\sqrt{10}\rfloor\) steps. Assign to the \(j\)-th point on the edge \(i\to i+\sigma\) the phase tuple
\[
           U_l=\exp\bigl(\mathrm i\varphi(i_l+\sigma_l j/L)\bigr),
                          \qquad 1\le l\le d.
\]
This assignment identifies no distinct sites. For interior fractions \(s,s'\) in two edge descriptions of the same point, equality in each coordinate requires \(s=s'\) for agreeing signs, and \(s+s'=1\) for opposite signs. A mixture would require both fractions to be \(1/2\), with hub differences odd in just the opposite-sign coordinates, contradicting the common parity rule. The unmixed cases give the same oriented edge or its reversal. Endpoints are exactly the hubs. The points lie on the finer angular grid of mesh \(\delta=\varphi/L\), and thus have mutual distance at least \(\delta\).

By the sine interpolation argument in Section 2 the simple random walk \(W\) on the subdivision has first nonconstant eigenvalue \(\cos\delta\), with eigenspace the real and imaginary parts of the \(U_l\). It suffices there to consider \(0<\gamma\le\delta\), so that \(L\gamma\le\varphi<\pi\). Set
\[
           P=(1-\eta)I+\eta W,\qquad \eta=(1-\beta)/(1-\cos\delta).
\]
The leading constant of \(\eta\) is \(1/5\), and the same strict bounds as in Section 2 hold for sufficiently large \(H\). Again there are a fixed number of subdivided paths, giving growth exponent one through diameter \(\asymp H\). This time all nonloop steps have continuum length \(\sqrt d\,\delta\).

Stationary masses proportional to degree are invariant under translations by \(A\). A product of phases and conjugates of total degree through \(m_0\) can have nonzero average only if its integer frequency belongs to the annihilator of \(A\). The least nonzero one-norm there is \(M\), by the preceding parity test including multiples of \(M\). Thus all such static tensors agree exactly with Haar integration. As before, all three-factor waits follow. This works with evaluations on the genuine torus and no collapse of the spectral gap.

To compute the failure put \(v=U_1U_2,\ c=\cos\delta\). In stationary directed nonloop moves the two signed coordinate increments agree half the time and differ half the time, since all original directed edge signs occur equally often and each contributes \(L\) oriented subedges. Consequently
\[
    \langle v,Pv\rangle
     =1-\eta(1-c^2)
     =\beta^2+\eta(1-\eta)(1-c)^2>\beta^2 ,
\]
where \(\beta^2\) is the smooth value. This is a four-factor statistic with only the middle gap positive. An alternative exact identification cannot repair it. In the complexified first eigenspace of the smooth torus the only unit-modulus functions are single character lines, up to a unit scalar. To see this, project the finite frequency support onto a generic line and compare the extreme difference coefficient of the squared modulus. It has only one contributing pair and cannot vanish if the support has at least two terms. A proposed identification transports \(|U_j|=1\) to the smooth side by the static fourth identity. Orthogonality and conjugation force the two phases to correspond to distinct axes, so their product must have the same smooth multiplier \(\beta^2\).

For example the values \(d=4,\ M=8,\ L=8,\ H=32\) obey the same strict estimates with this chosen subdivision count (one need not round by the displayed formula). They give 512 hubs, 4096 original edges, 29184 sites and exact static tensors through degree seven. The [finite check](finite_checks.py) verifies the combinatorics, frequency cutoff, absence of static aliases and strict delayed difference. The lower growth obstruction in F6 genuinely uses the delayed tensors when the measured band lacks its pair products.
