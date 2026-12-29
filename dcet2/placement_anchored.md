# Anchored placement with a variable height

Let \(C\) be a locally finite graph, \(d\) its graph metric, \(m:C\to\mathbb N_{\ge1}\) a 1-Lipschitz function and \(f:C\to\mathbb R^n\) a Lipschitz seed map. Use the maximum norm in the target. Let \(A\ge2\) be a fixed constant and \(\Psi\) one of the profiles below. Assume
\[
 \begin{split}
 |B_C(x,H)|&\le A\Psi(H)
              &&(H\ge1,\ m(x)\ge AH),\\
 \#\{x:R\le m(x)\le T,\ f(x)\in z+[0,R]^n\}
      &\le A(T/R)^A\Psi(R)
              &&(z\in\mathbb R^n,\ 1\le R\le T).
 \end{split}
 \tag{PA1}
\]
In particular the second bound counts only an annulus of heights. We impose no local growth estimate at vertices of small height relative to \(H\).

**Theorem PA.** For each of the following choices there is a Lipschitz map \(F:C\to\mathbb Z^n\) with at most a constant number of vertices per unit cube and
\[
                   \|F(x)-f(x)\|_\infty\le K m(x).
                   \tag{PA2}
\]
Write \(\ell(t)=\log(2+t)\), \(\ell_2(t)=\log(2+\ell(t))\).

1. \(\Psi(t)=t^q\) for any \(q<n\).
2. \(\Psi(t)=t^n/\ell(t)^b\) for any \(b>n+1\).
3. \(\Psi(t)=t^n/[\ell(t)^{n+1}\ell_2(t)^B]\) for any \(B>1+(2+\log_2 5)n\).

**Uniform anchoring.** In (PA2) one may always take \(K=1/2\) in maximum norm for integer output, independently of \(A,q,b,B\), the seed Lipschitz bound and any other coefficients. For real output one may instead prescribe **any** \(K>0\). In fact, for every \(\zeta>0\) one may require both \(\|F(x)-f(x)\|_\infty\le\zeta m(x)\) and \(\operatorname{Lip}(F-f)\le\zeta\) with bounded unit-cube occupancy. The bottom cutoff, occupancy bound and any resulting separation can depend on the coefficients, including the size of any finite core used to obtain (PA1). A smaller displacement may require larger occupancy.

For each fixed choice the estimates are uniform over **arbitrary finite subsets with the ambient metric**, with constants depending at most on the parameters, the seed Lipschitz bound, the requested displacement tolerance and any exponents selected below. The same conclusion holds if the second estimate of (PA1) is given only for \(T=2R\). By a bounded further displacement one obtains a separated real placement. Integer injectivity while retaining (PA2) would generally be too strong.

In case 1, for every \(\max(q,0)/n<\gamma<1\), the correction \(E=F-f\) can satisfy
\[
      \|E(x)-E(y)\|_\infty\le K_\gamma d(x,y)^\gamma,\qquad
      \|E(x)\|_\infty\le K_\gamma
                       \big(m(x)/\ell(m(x))\big)^\gamma .
      \tag{PA3}
\]
For \(0<q<n\) the pointwise bound can be improved, for every \(\xi>0\), to
\[
      \|E(x)\|_\infty\le K_\xi
          \big(m(x)^q\,\ell(m(x))\,\ell_2(m(x))^{1+\xi}\big)^{1/n}.
      \tag{PA4}
\]
The latter construction also has a Hölder correction for each \(\gamma>q/n\) below one. In cases 2–3 one can achieve \(\|E(x)\|_\infty=o(m(x)/\ell(m(x)))\) uniformly as the height tends to infinity.

Sections 1–3 give the short proof of the power case, including (PA3), and suffice also for \(b>2n+2\). Section 4 uses [the smooth placement estimate AP](audit_placement.md) for the sharper conclusions.

## 1. The general admission rule

Fix a nonempty finite \(Y\subset C\), keeping distances in \(C\) even when shortest paths leave \(Y\). If different components have infinite distance, take independent seed lists in them and omit centers at infinite distance in the local fields. All target counts and simultaneous choices below still involve the entire finite set \(Y\).

For \(R_s=2^s\) choose increasing admission heights \(M_s\) at all sufficiently large integer levels, with
\[
                2\le M_s/M_{s-1}\le C_0,\qquad
                M_{s-1}\ge 3 R_s .
                \tag{PA5}
\]
Let \(D_s=\{x\in Y:m(x)\ge M_s\}\). Start at a level \(S\) with \(M_S>2\max_Y m\) and \(f_S=f|_Y\). Descend by
\[
 \begin{split}
  \omega_s(x)&=\min(1,\max(0,\,2m(x)/M_s-1)),\\
  f_{s-1}(x)&=f_s(x)+R_s\omega_s(x) U_s(x),
                   \qquad U_s(x)\in[0,1]^n .
 \end{split}
 \tag{PA6}
\]
The field needs to be defined only where \(\omega_s>0\). It may be constructed on a larger finite set. For the moment, assume a bound at level \(s\) on the density of \(f_s\) restricted to \(D_s\). We will use either the number of points in a sliding closed cube divided by \(R_s^n\), or the smooth density of Section 4. In both cases the inductive cap \(A_s\ge1\) starts at \(A_S=1\), since \(D_S\) is empty.

At level \(s\) use the full displacement to control the old set \(D_s\) at the new radius \(r=R_{s-1}\). The new vertices are
\[
                   D_{s-1}\setminus D_s
                      =\{x\in Y:M_{s-1}\le m(x)<M_s\}.
\]
They still have \(f_s(x)=f(x)\). In fact, at every earlier step \(i>s\), the taper vanishes because \(M_i/2\ge M_s\). Their new displacement in (PA6) is at most \(R_s\).

Thus for each new counting test their seed positions lie in a translate of a cube of side at most \(2r+R_s\le M_{s-1}\). Here \(2r\) allows the full support of the smooth kernel, and the displacements are coordinatewise nonnegative. The second bound of (PA1) with \(R=M_{s-1},T=M_s\) bounds their added density by
\[
                  \Delta_s=C_1\Psi(M_{s-1})/R_s^n .
                  \tag{PA7}
\]
If given only at \(T=2R\), split into a bounded number of successive dyadic height ranges starting at \(M_{s-1}\). Their seed test cubes may be enlarged to the respective lower height. All profiles here have bounded ratios over fixed factors of the argument for large arguments. This proves the same estimate. In particular no growing power of \(M_s/R_s\) occurs in (PA7).

If the full-displacement estimate on \(D_s\) at radius \(r\) has cap \((1+\epsilon_s)A_s\), use \(A_{s-1}=(1+\epsilon_s)A_s+\Delta_s\). In each application both nonnegative error sequences are summable. The caps are bounded by
\[
           \overline A=(1+\textstyle\sum_s\Delta_s)
                                  \prod_s(1+\epsilon_s).
\]
Fix this cap using the full series from any valid initial lower index. The bottom level can subsequently be increased to meet the uniform estimates with this cap. For an empty old set use zero displacement if desired. Stop at a fixed bottom level \(s_0\). Vertices with \(m<M_{s_0}\) have never moved. Their unit-cube occupancy is bounded by (PA1) with \(R=1\), or by the finite dyadic splitting just described. For the other vertices the final cap controls unit cubes. No count of low vertices over a growing seed box was needed.

A second consequence of (PA6) is a pointwise bound. At a site of height \(h\), only the levels with \(M_s<2h\) can contribute. If the largest such contributing index is \(s_*\), then
\[
                   \|f_{s_0}(x)-f(x)\|_\infty\le 2 R_{s_*}.
                   \tag{PA8}
\]
If there are none the displacement is zero. For two sites the taper has slope at most \(2/M_s\). If one endpoint is inactive, the displacement difference costs at most \(2R_s d(x,y)/M_s\). If both endpoints are active, add the full-field difference. In all cases the difference is at most \(R_s\).

## 2. Power saving and the elementary logarithmic bound

Use \(q_0=\max(q,0)\) in case 1 and choose \(\gamma\) as in (PA3). For this section take
\[
                H_s=s R_s^{1/\gamma},\qquad M_s=8 A H_s .
\]
These satisfy (PA5) for all sufficiently large \(s\). Put \(Y_s=\{x\in Y:m(x)>M_s/2\}\). Uniformly over \(Y\) the \(2H_s\)-ball count in \(Y_s\) is at most \(C H_s^{q_0}\) by (PA1). By [Lemma P1](placement.md) there is a vector field \(U_s\) on \(Y_s\) with uniform unit-cube marginals, depending at each site only on independent seeds in its \(H_s\)-ball, and with deterministic Lipschitz constant at most
\[
                    4\log(1+C H_s^{q_0})/H_s .
\]
For clarity the construction in each coordinate takes the maximum of rate-one exponentials truncated at \(\log(1+N)\) minus \(\log(1+N)d(x,z)/H_s\), where \(N\) bounds the \(H_s\)-ball count. Its distribution function has density bounded by two as proved in P1. Applying that distribution function gives the required field. Use independent coordinate lists.

Only the old points of \(D_s\) enter the simultaneous tests. Write \(R=R_s,\ r=R/2\), and let \(\delta=s^{-2}\). Test cubes of side \((1+\delta)r\) based on \(\delta r\,\mathbb Z^n\). They cover every translate of a closed \(r\)-cube by inclusion. For such a test cube \(Q\), the expected count from the old points after full displacement is at most
\[
  R^{-n}\int_Q
    \#\{x\in D_s : f_s(x)\in v-[0,R]^n\}\,dv
              \le A_s(1+\delta)^n r^n=:L .
\]
There are only finitely many relevant cubes. Put \(B=\lceil C H_s^{q_0}\rceil\), increasing \(C\) if necessary. A greedy coloring of \(D_s\) using at most \(B\) colors separates by more than \(2H_s\) within each color. The indicators are jointly independent within a color.

By Hölder's inequality over the colors, the exponential moment of the count \(Z\) satisfies \(\mathbb E e^{u Z/B}\le\exp((e^u-1)L/B)\) for \(u>0\), as in [P, Section 3](placement.md). Hence
\[
       \Pr(Z>(1+\delta)L)
          \le \exp(-\delta^2 L/(3B))
          \le \exp\big(-c s^{-4-q_0} R_s^{\,n-q_0/\gamma}\big).
\]
An event has \(O(A_s R_s^n)\) candidate old vertices, by covering the enlarged old counting cube by \(2^n\) cubes of side \(R_s\). Each such vertex can share seeds with at most \(B\) old vertices, and each appears in \(O(\delta^{-n})\) counting tests. No independence between nearby tests is assumed. Events with disjoint seed sets have the joint independence required for the local lemma, and the log of the degree plus one in this dependency graph is \(O(s)\) for bounded caps. The displayed exponent dominates \(s\) since \(n-q_0/\gamma>0\). The symmetric local lemma gives the desired choice of all seeds simultaneously.

Thus \(\epsilon_s=(1+\delta)^{n+1}-1\), and (PA7) gives \(\Delta_s\le C s^{q_0}R_s^{q_0/\gamma-n}\). Both series converge. The cap recurrence and the treatment of the last low points are justified by Section 1. The correction between vertices at distance \(t\ge1\), prior to rounding, is bounded by
\[
       C\sum_s\min(R_s,\ t R_s^{\,1-1/\gamma})\le C_\gamma t^\gamma ,
\]
using the field bound and the taper. Split at \(R_s=t^\gamma\). Also \(M_{s_*}<2h\) implies \(R_{s_*}\le C_\gamma (h/\ell(h))^\gamma\) by inversion of \(s\,2^{s/\gamma}\). This proves (PA3) on finite sets up to rounding.

**Short logarithmic variant.** For \(b>2n+2\) instead choose \(\eta>0\) with \(p_0=b-(2+\eta)n>2+2\eta\), and take
\[
        H_s=R_s s^{2+\eta},\qquad
        M_s=8 A H_s,\qquad \delta=s^{-1-\eta}.
\]
The \(2H_s\)-ball bound is \(C R_s^n s^{-p_0}\), and \(\Delta_s=O(s^{-p_0})\). The deterministic Lipschitz cost including taper is \(O(s^{-1-\eta})\). Thus \(f_s\) has a uniform Lipschitz bound on \(Y\), including on pairs whose shortest paths leave \(Y\). Two cubes whose events share a seed have candidate old sites within \(2H_s\) of each other, so their grid corners differ by \(O(H_s+R_s)\). The degree of the dependency graph is now at most \(C(H_s/(\delta r))^n\), polynomial in \(s\). The probability exponent is at least \(c s^{p_0-2-2\eta}\), which beats the logarithm of this degree. This gives the same argument with summable errors.

## 3. Integer maps, separation and compactness

**Control independent of the growth constants.** In every schedule here \(M_s/R_s\to\infty\). Given \(\zeta>0\), raise the fixed bottom level as far as necessary to ensure
\[
                    4\sup_{s>s_0}R_s/M_s\le\zeta .
\]
At an active vertex \(M_{s_*}<2m(x)\), so (PA8) bounds the displacement by \(\zeta m(x)\). Inactive vertices keep their exact seed. Every bound on the Lipschitz cost used here has a tail tending to zero uniformly over the finite subset and pair of vertices, by the geometric sums of Section 2 or the explicit partial-sum estimates in Section 4. Raise \(s_0\) further to make that tail at most \(\zeta\). The price is a potentially larger finite occupancy bound for the bottom cubes and for the low heights. This works with the same \(\zeta\) for any finite-core size when the constants in (PA1) depend on the core.

For integer output use \(\zeta=1/4\) before rounding. At heights \(m\ge2\), rounding to the nearest integer in each coordinate costs at most \(1/2\), giving total displacement at most \(m/4+1/2\le m/2\). At \(m=1\) the vertex has never moved. Hence \(K=1/2\) in maximum norm, or \(\sqrt n/2\) in Euclidean norm. A single height-one seed at \((1/2,\ldots,1/2)\) shows these constants are sharp.

If \(f\) itself is integer-valued, arbitrary \(K>0\) also works for an integer output in (PA2). Use tolerance \(K/2\) before rounding and raise the cutoff until all moved vertices have height at least \(1/K\). Rounding costs at most \(K m/2\) there and leaves all other vertices fixed.

On the finite set take this nearest-integer rounding with a fixed tie rule. Its point fibers have a common cardinality bound \(N_0\) by the unit-cube estimate, and a unit cube meets at most \(2^n\) lattice points. Rounding adds a bounded error to the displacement and at most a fixed additive term to the correction difference. This preserves (PA3) after a constant change since distinct graph vertices have distance at least one. The same applies to the stronger estimates of Section 4.

The whole graph is countable by (PA1), even with infinitely many components. Indeed use integer unit seed cubes and bounded dyadic height ranges, enlarging the seed cube in each range as needed. Exhaust by arbitrary increasing finite subsets. For any fixed vertex the possible integer images lie in one finite box about its prescribed seed by (PA2). A diagonal subsequence stabilizes at every vertex with all estimates preserved. Translating the maps at a root would risk destroying the anchor and is unnecessary.

For real output with both prescribed tolerances, take the diagonal subsequence of the unrounded maps in the compact boxes about the seeds. A fixed unit cube in the limit has occupancy at most \(3^n\) times the previous unit-cube bound. Indeed every finite list of points mapping there eventually belongs to its concentric triple, a union of \(3^n\) unit cubes. This extraction leaves exactly fixed any low vertices that were never moved.

In each fiber of an integer value assign different residues \(j/(2N_0)\), \(0\le j<N_0\), on the first coordinate. This gives a real placement of separation at least \(1/(2N_0)\) with the same estimates up to fixed constants. The anchor does not generally permit integer injectivity. For example, take two copies of the entire \(n\)-grid with corresponding vertices joined, let \(m=1\) and let \(f\) be projection onto the grid. These satisfy (PA1) for \(A\) sufficiently large. A bounded perturbation cannot inject both copies into the integer lattice, by counting images of large boxes.

## 4. The critical logarithmic estimates and the sharper pointwise bound

We give the one-scale modification of [AP, Sections 4–7](audit_placement.md) explicitly so that neither a global ball bound on \(C\) nor a density estimate on the whole seed map is needed. Let
\[
   0<\epsilon<1,\quad \tfrac12<\theta<1,\quad
   D=5+2\epsilon,\quad p=\frac{\log D}{\log(1/\theta)},\quad
   L_s=\log s,\quad
   J_s=\left\lceil\frac{\log(3L_s)}{\log(1/\theta)}\right\rceil .
\]
Choose \(\eta>0\) small and use \(\delta_s=1/(s L_s^{1+\eta})\). Let \(H_s\) and \(M_s\) be linked by
\[
                    M_s=K_0 H_s L_s^p .
\]
Here \(K_0\) is a sufficiently large fixed constant so that \(D^{J_s+1}H_s\le M_s/(4A)\) and \(2H_s\le M_s/4\) at all tested levels. This is possible by the definition of \(J_s\). Take the finite set
\[
                Y_s=\{x\in Y:m(x)\ge M_s/4\}.
\]
The taper in (PA6) moves only vertices with \(m(x)>M_s/2\), providing a buffer on both sides of the local-cost estimate.

We use schedules satisfying (PA5) and
\[
  V_{Y_s,x}(D^{J_s+1}H_s)\le V_*:=C_2 R_s^n/(s L_s^a),\qquad
  \Psi(M_{s-1})\le V_*,\qquad a>1+2\eta .
  \tag{PA9}
\]
Here \(V_{Y_s,x}(u)\) denotes \(\#(Y_s\cap B_C(x,u))\) and the first bound is for all \(x\in Y_s\). All these assertions are only required at sufficiently large levels.

### 4.1. One step on a selected set

Use the density \(\sup_v R^{-n}\sum_{x\in D_s}\Phi((v-f_s(x))/R)\) with the compactly supported smooth kernel \(\Phi\) from AP. Each factor is the density of a sum of independent uniforms on \([0,1]\) with coefficients \(1,1/2,1/4,\ldots\). Thus \(0\le\Phi\le1\), its support is in \([0,2]^n\), and it has a positive lower bound on \([1/2,3/2]^n\). Its bound controls all sharp \(R\)-cube counts up to a fixed factor. Take the old smooth cap \(A_s\) only on \(D_s\).

Construct the field of AP on the finite **buffered** metric \(Y_s\), using \(H_s\) in place of its \(H_0\). The center nets use the radii \(D^iH_s\), \(0\le i\le J_s\), and compare volumes no farther than \(D^{J_s+1}H_s\). The cap (PA9) suffices. The following points verify that the proof with test sums restricted to \(D_s\) retains its conclusion.

* The use of the independent field of [RP1](recognition_placement.md) at scale \(H_s/8\) and the truncated maximum in AP gives uniform vector marginals. At \(R=R_s,\ r=R/2\), (AP2) bounds each unconditional expected new count by \(A_s r^n\), since all vertices of \(D_s\) move with weight one. There is no term from the taper region.
* The conditional count vectors used for rounding in AP are now summed only over \(D_s\). In class \((i,l)\) a center still affects at most \(C V_*e^{-\theta l}\) sites, and each site still depends on at most one seed in any batch. The per-vertex coefficient norm bound of (AP3) is uniform. With at most \(C e^{(1-\theta)l}\) batches in the class, the discrepancy bound (AP8) is \(O(V_*(J_s+1))=o(\delta_s R_s^n)\), since \(a>1+2\eta\).

* The remaining field has dependence radius \(H_s/4\) and acts randomly only on sites with \(V_{Y_s,x}(H_s)<V_*/s^3\). The color count is at most \(\max(1,\lceil V_*/s^3\rceil)\). The old smooth cap on \(D_s\) bounds the number of candidate sites of each monitored event by \(O(A_sR_s^n)\). Only sites in \(D_s\) are candidates, even though their field seeds can lie elsewhere in \(Y_s\). Each candidate can share seeds with at most \(V_*\) other sites, each contributing to \(O(\delta_s^{-n})\) tests. Thus the logarithm of the dependency degree plus one remains \(O(s)\). The probability exponent in (AP9) is at least \(c s^2 L_s^{a-2-2\eta}\), which dominates \(s\). The grid-to-all-translates step again uses only the old bound on \(D_s\).

The resulting relative loss is \(\epsilon_s=C_n\delta_s\). The new vertices contribute at most (PA7) since \(\Phi\le1\) and its rescaled support has side \(2r\). Therefore \(\Delta_s\le C/(s L_s^a)\), summable as required.

The deterministic field estimate **before** substituting the special radii of AP is
\[
 \|R_s U_s(x)-R_s U_s(y)\|_\infty
   \le C\frac{R_s}{H_s}
       \big(L_s+\lambda^{Y_s}_{H_s/8}(x)+\lambda^{Y_s}_{H_s/8}(y)\big)
       d(x,y).
       \tag{PA10}
\]
Indeed the center functions in the maximum have slopes at most \(C L_s/H_s\), the separate field satisfies (RP2) at \(H_s/8\), and the final marginal distribution functions have density bounded by three. This derivation uses only the field radii, independently of the schedule linking \(H_s\) and \(R_s\).

For a moving vertex \(x\) the balls of radii at most \(2H_s\) about \(x\) in \(Y\) lie in \(Y_s\), by the buffer and the height Lipschitz bound. Hence
\[
 \lambda^{Y_s}_{H_s/8}(x)=
       1+\log\frac{|Y\cap B_C(x,2H_s)|}{|Y\cap B_C(x,H_s/128)|}.
       \tag{PA11}
\]

This equality permits telescoping in the **fixed** set \(Y\). For the schedules below \(H_{s+1}/H_s\ge2\) eventually and \(\log H_s=O(s)\). For fixed \(x\), the sum of (PA11) over the moving levels through \(s=t\) is \(O(t)\) uniformly. The ratio intervals overlap at most nine times, and at the last moving level \(i\le t\) the top ball count is polynomial in \(H_i\) by (PA1). If one endpoint is inactive only the taper slope is needed, as noted in Section 1. Thus no log-volume estimate at an inactive point enters the bound.

### 4.2. Choice of schedules

For case 3 choose \(\epsilon,\theta,\eta\) so that
\[
         a=B-n(2+\eta+p)>1+2\eta .
\]
This is possible since \(p\) approaches \(\log_2 5\) from above. Take \(H_s=R_s s L_s^{2+\eta}\). Then \(M_s=K_0R_s s L_s^{2+\eta+p}\). At every \(x\in Y_s\) the first hypothesis of (PA1) applies through radius \(D^{J_s+1}H_s\). Since this radius is comparable to \(M_s\) with fixed constants, and \(\ell(M_s)\asymp s,\ \ell_2(M_s)\asymp L_s\), the resulting bound is \(O(R_s^n/(s L_s^a))\). The same estimate for \(\Psi(M_{s-1})\) proves (PA9). In (PA10) the \(L_s\) term costs \(O(1/(sL_s^{1+\eta}))\). The log-volume terms are summable by the partial-sum estimate for (PA11) and dyadic grouping of the levels. The taper contributes the summable cost \(O(R_s/M_s)\). This proves uniform Lipschitz control and (PA8) gives
\[
      \|F(x)-f(x)\|_\infty\le C\left(1+
        \frac{m(x)}{\ell(m(x))\ell_2(m(x))^{2+\eta+p}}\right)
\]
after rounding. Every profile of case 2 is dominated up to a constant by a profile of case 3, so the same conclusion holds.

For \(0<q<n\), choose \(0<2\eta<\xi\), put \(a=1+\xi\), and take
\[
          H_s=R_s^{n/q}s^{-1/q} L_s^{-a/q-p},\qquad
          M_s=K_0 R_s^{n/q}s^{-1/q}L_s^{-a/q}.
\]
The successive ratios tend to \(2^{n/q}>2\), and (PA5) holds at all large levels. Now \(M_s^q=K_0^q R_s^n/(s L_s^a)\), proving (PA9). In (PA10) even the individual log-volume costs are \(O(s)\) at moving vertices. For every \(q/n<\gamma<1\),
\[
     sR_s/H_s=O_\gamma(R_s^{1-1/\gamma}),
\]
since the strict power difference absorbs the logarithmic factors. Thus the same two geometric sums as in Section 2 give the Hölder bound. Inverting \(M_{s_*}<2m(x)\) in (PA8) gives (PA4), since \(s_*\le C\ell(m(x))\). This completes PA. \(\square\)

**Heights comparable to core distance.** A distance \(m(i)=1+d_\Gamma(i,E)\) to a nonempty finite core is 1-Lipschitz in the ambient graph. Its restriction remains so for any graph on those vertices whose edges are ambient edges. If one instead has a fixed finite Lipschitz constant \(L_m\) for the height, multiply the taper slope bound by \(L_m\) and increase the constants in \(M_s\) so that \(2L_m H_s\le M_s/4\) in (PA11). Nothing else changes. When a cell has size at least \(c_0 m(i)\), the real-map conclusion with \(\zeta=c_0\epsilon\) controls displacement by \(\epsilon\) times the cell size independently of \(|E|\). Uniformity in the growth constants concerns this relative displacement. It does not supply a common occupancy cap for an unbounded family of cores.

## 5. Bounds on what can be improved

For \(1\le q<n\), the exponent \(q/n\) in the displacement cannot be lowered, even on connected graphs. At the heights \(h_j=2^j\) of an integer ray attach a finite graph with \(\asymp h_j^q\) vertices and uniform ball bound \(C(1+r)^q\), identifying one point with the ray vertex. For integral \(q\) take a grid box of side \(h_j\). For \(q=s+\alpha\), \(s\) a positive integer and \(0<\alpha<1\), use a ray of length \(h_j\) with \(s\)-dimensional boxes of side \(h_j\) at the heights \(\lceil l^{1/\alpha}\rceil\le h_j\), \(l\ge1\). A height interval of length \(2r\) has \(O((1+r)^\alpha)\) attachments by concavity of \(t^\alpha\). This gives the displayed ball bound and the required total size.

Let \(m\) be the height on the original ray, starting at one, and the constant \(h_j\) throughout its attached graph. Take \(f=0\). The total size up to height \(T\) is \(O(T^q)\), giving the second bound of (PA1) for \(A\) large enough. A ball of radius \(H\) contains at most \(O(H^q)\) sites from blocks with \(h_j\le H\), and its interval on the original ray meets at most a bounded number of larger attachments. A ball centered inside a block has at most one further such contribution. This gives the first bound. At height \(h_j\), uniform occupancy forces maximum displacement at least \(c h_j^{q/n}\) by packing. For \(0<q<1\) the same lower bound on general locally finite graphs follows from isolated cohorts of \(\lfloor h_j^q\rfloor\) sites at those heights.

For the critical profiles take the negative examples of [PX](placement_examples.md), with \(m(x)=1+d_C(x,o)\) and \(f=0\). For \(n\ge2,\ 0\le b<n\) their uniform bound \(C H^n/\ell(H)^b\) gives both estimates of (PA1). For the second, count all sites up to height \(T\) and use \(T^n/\ell(T)^b\le(T/R)^n R^n/\ell(R)^b\). The linear-growth example covers \(n=1,b=0\). They have no Lipschitz placement of bounded occupancy in \(\mathbb R^n\) even without the displacement constraint, by the residue argument in Section 3. Thus merely replacing \(q<n\) by \(q=n\) in case 1 fails.
