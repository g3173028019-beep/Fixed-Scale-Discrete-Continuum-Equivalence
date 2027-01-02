# Dense exceptional fibers and the packing optimum

The all-scale bound in [Theorem A](allscale.md) passes the checks in §4. There is a sharp obstruction to substituting countably stabilized upper capacity entropy for Bowen entropy in the [deletion theorem](review-caps.md). The exceptional set may consist of only countably many wandering cubes, each of zero upper capacity entropy, and yet force the full additive packing cost. The obstruction persists for topologically mixing homeomorphisms. A countable compact cover of the **whole space** sees costs invisible on a countable cover of the deleted set.

Throughout, \(Q_H,Q_P,Q_-,Q_+\) denote \(a\) times the respective infima of Hausdorff, packing, lower box and upper box dimensions at Lipschitz cap \(e^a\). Write \(h_U\) for upper capacity entropy and \(h_c\) for its countable-cover stabilization as defined in [PB](review-box.md).

## 1. A general lower bound that retains neighborhoods

Let \(T\) be a continuous map of a compact metric space \(X\). For a compact \(K\subset X\) let \(J_k(K)\) be the supremum over schedules and open perturbation balls in (C1) of the infimum of
\[
                      h_U(K\cap Z_t(g)).
\]
Use \(J_0(K)=h_U(K)\), assigning entropy \(-\infty\) to empty sets. All sets have orbit complexity for the original system, regardless of invariance. Then
\[
 Q_P(a)\ \ge\
   \inf_{X=\bigcup_i K_i}\ \sup_{i,k}\{ak+J_k(K_i)\},              \tag{K1}
\]
with the infimum over countable covers by compact subsets. To prove this, take any admissible metric \(\rho\). For fixed \(K\) of finite upper box dimension \(p\), approximate a tuple in any prescribed ball by Lipschitz functions. Their sampled vector is Lipschitz. Almost every small translation gives a fiber in \(K\) of upper box dimension at most \(p-k\), empty if negative. Indeed the dyadic integral estimate of [PB, §1](review-box.md) applies directly to this one compactum, without passing to countably many pieces. The upper capacity entropy of the fiber is at most \(a(p-k)\) when nonempty. Take the supremum over schedules and balls. Finally packing dimension is the infimum of the suprema of upper box dimensions over countable covers. Closures preserve upper box dimension, so compact pieces suffice here.

There is an equivalent local formulation of the right side. For \(J(K)=\sup_k(ak+J_k(K))\), it is
\[
       \sup_{\varnothing\ne F\subset X\ {\rm closed}}
       \ \inf_{\varnothing\ne U\subset F\ {\rm relatively\ open}}
                          J(\overline U).                          \tag{K2}
\]
Baire gives one direction by restricting each compact cover to \(F\). Conversely take any number strictly above (K2). Let \(O\) be the union of all open sets coverable by countably many compacta of cost below that number. The union itself has such a cover by second countability. If \(F=X\setminus O\) is nonempty, take the indicated relative open set of \(F\) with closure of small cost. Some ambient open set cuts it out and is covered by that closure together with the cover of \(O\), contradicting maximality. Only monotonicity of \(J\) was needed here.

## 2. A family where (K1) is sharp

Fix \(b\ge2\), \(h=\log b\), \(D\ge1\) an integer and \(0\le w\le v\le h\).

**Theorem K.** There is a topologically mixing homeomorphism \(T\) of a compact space of covering dimension \(D\), of entropy \(h\), with
\[
 \begin{array}{ll}
 Q_H(a)=\max(h,Da),& Q_P(a)=\max(h,Da+v),\\
 Q_-(a)=\max(h,Da+w),& Q_+(a)=\max(h,Da+v).
 \end{array}                                                       \tag{K3}
\]
For each \(a\) one metric achieves all four optima. For every \(1\le k\le D\), the minimum \(h_c\)-cost of deleting a set to make the covering dimension below \(k\) is zero. The same is true for any order-positive coefficient through \(D\) defined by independent slots and \(h_c\) in place of \(h_B\) in (C1).

### 2.1. The exceptional labels

Let \(S\) be the two-sided full shift on \(b\) symbols, with space \(Y\). Choose \(z\in Y\) having dense orbit and a negative tail that is not eventually periodic. One may concatenate all finite words on the right and use isolated ones separated by strictly increasing gaps on the left. Fix a subset \(P\subset\mathbb N_0\) with counts \(A(n)=|P\cap[0,n)|\), satisfying
\[
 \limsup_n hA(n)/n=v,\qquad
 \liminf_n hA(n)/n=w,\qquad
 hA(l)\le wl+o(n)\quad(0\le l\le n)
                                                               \tag{K4}
\]
along a subsequence \(n\to\infty\) for the last inequality, uniformly in \(l\). Alternate blocks of densities \(w/h,v/h\) using differences of floors within each, with preceding total length negligible relative to the new block. At the ends of the lower-density blocks the last inequality holds by bounding the entire preceding prefix by its length times \(h\).

Let \(E\) be the countable set containing \(z\) and all sequences obtained from \(z\) by arbitrary replacements on
\[
                       P\cap[\lfloor\sqrt l\rfloor,l)
                                      \quad(l=1,2,\ldots).
\]
It is compact, with only possible accumulation point \(z\). The shifts \(S^jE\) are pairwise disjoint by the common non-eventually-periodic negative tail. At length \(n\) the number of initial words on \(E\) lies between \(b^{A(n)-\sqrt n}\) and \(b^{A(n)}\). Every neighborhood of \(z\) contains all choices from \(l=n\) for large \(n\). Thus in every open shift cylinder containing \(S^jz\) the set \(S^jE\) still realizes at least \(b^{A(n)-\sqrt n-O_j(1)}\) initial words, where only a bounded prefix or suffix can be lost by the shift.

### 2.2. The graph and its dynamics

Choose nested clopen neighborhoods \(U_k\) of \(E\) in \(Y\), starting with \(U_0=Y\), such that for \(k\ge1\)

* every point of \(U_k\) agrees with some point of \(E\) on \([-k^4,k^4]\),
* \(U_k\cap S^j U_k=\varnothing\) for \(1\le |j|\le 10k^4\),
* \(U_k\setminus U_{k+1}\) meets every cylinder on \([-k,k]\) meeting \(E\).

For the last condition exclude at the next stage one point outside \(E\) from each such cylinder inside \(U_k\). These points exist since \(E\) is countable and the shift has no isolated points. The other requirements permit arbitrarily small clopen neighborhoods by compactness and the disjointness of the indicated finite list of translates of \(E\). The intersection of the neighborhoods is exactly \(E\).

On each annulus \(U_k\setminus U_{k+1}\) set \(f(y)=v_k\in[0,1]^D\), taking a sequence every tail of which is dense in the cube. This defines \(f\) continuously on \(Y\setminus E\). Let \(G=Y\setminus\bigcup_{j\in\mathbb Z}S^jE\). In \(Y\times([0,1]^D)^{\mathbb Z}\) take
\[
           X=\overline{\{(y,(f(S^jy))_{j\in\mathbb Z}): y\in G\}} .
\]
Use the simultaneous left shift \(T\), a homeomorphism, and project to \(Y\) by \(\pi\). Over \(G\) the graph is single-valued and homeomorphic to \(G\). Above \(S^j E\) precisely coordinate \(-j\) is free, taking all values in \([0,1]^D\). Indeed all other entries are continuous at that label, and the annulus condition near each point of \(E\) realizes every limit of the dense tail. The approximating points can be chosen in \(G\) because it is dense. This proves the fiber description. The Hurewicz dimension-lowering theorem and the zero-dimensional base give \(\dim X=D\), with equality witnessed by a fiber.

Every nonempty open subset of \(X\) contains \(\pi^{-1}V\) for a nonempty open cylinder \(V\) of \(Y\). Take a regular graph point in the open set by definition of the closure and use compactness of the projection of the complement. Thus \(T\) is topologically mixing, by mixing of the full shift. Every invariant probability projects to a probability giving zero mass to the countable exceptional set since its points have infinite orbits. The factor map is therefore an isomorphism modulo null sets for every invariant probability. Entropy is \(h\) by the variational principle and the shift factor. In particular the added fibers are invisible to invariant measures even though they change the cost of packing.

Each individual exceptional cube has zero upper capacity entropy. Its only varying coordinate travels left, and a fixed finite grid on the cube works for all horizons at each fixed tolerance. Deleting the countable union of those cubes leaves a zero-dimensional space. This proves the asserted deletion bound, with equality since the deletion cannot be empty. For the corresponding slot assertion use invertibility to move all tests to time zero. The direction-extension construction of [RC, §1.2](review-caps.md) perturbs them to avoid the entire residual zero-dimensional set. The reverse inequality follows from stable meetings on one cube.

### 2.3. Lower bounds on every open patch

Consider a nonempty open set \(O\subset X\). Choose \(\pi^{-1}V\subset O\) as above and choose one fixed \(j\) with \(S^jz\in V\). Over \(V\cap S^jE\), all the free cubes live in the same coordinate \(-j\). Take its \(D\) component tests centered at \(1/2\). Every small perturbation has a simultaneous zero on **every one** of these cubes by the multidimensional intermediate value theorem. Distinct initial words distinguish orbit names at a fixed tolerance. By (K4) and §2.1 the joint zero set in \(\overline O\) has upper capacity entropy at least \(v\). Hence \(J_D(\overline O)\ge v\). Also \(J_0(\overline O)=h\) by projection onto the cylinder \(V\). Taking \(F=X\) in (K2) gives the packing lower bound \(\max(h,Da+v)\).

For the lower box bound fix any compatible metric \(\rho\) with \(\operatorname{Lip}_\rho T\le e^a\) and let \(\delta>0\) be below the separation of distinct index-zero symbol classes. Inside \(\pi^{-1}E\), the two opposite face unions of each free coordinate are disjoint compact sets, with common positive separation bound \(c\). The clipped distances to the lower faces give a 1-Lipschitz surjection of every full fiber onto \([0,c]^D\) by the multidimensional intermediate value theorem. At diameter \(\delta e^{-an}\), distinct initial words require disjoint subfamilies of a cover, and each selected fiber requires at least \((ce^{an}/\delta)^D\) members. Thus
\[
 n^{-1}\log N_\rho(\delta e^{-an})
       \ge \max\{h,Da+hA(n)/n\}-o(1).
\]
This gives the lower box assertion by interpolation of the geometric radii, and also a direct upper box lower bound. The Hausdorff lower bound \(\max(h,Da)\) comes from entropy and one cube.

### 2.4. A metric attaining all four bounds

On the ambient pair of shifts use the maximum of symbol disagreement and cube distance at each position, multiplied by
\[
               w_j=\begin{cases}e^{-aj}&j\ge0,\\e^{-j^2}&j<0,\end{cases}
\]
and take the supremum over positions. This compatible metric satisfies the cap by its weight ratios. At radius \(e^{-an}\) only the window
\[
              I_n=[-\lceil\sqrt{an}\rceil,n)\cap\mathbb Z
\]
is needed. Put \(K=\lceil(2n)^{1/4}\rceil\). In this window a shift label visits \(U_K\) at most once by the disjointness property. Call its time \(t\) if it occurs.

Here is the label count, including the intermediate annuli whose defining clopen words might be arbitrarily long. For fixed \(s\), specify the symbols on \(I_n\) enlarged by a fixed margin \(c_s\) on each side sufficient to determine \(U_1,\ldots,U_s\) membership throughout the window. For \(k=s,\ldots,K-1\) encode which visits to \(U_k\) persist into \(U_{k+1}\). Their positions are already known, so this costs at most \(1+|I_n|/(10k^4)\) bits at level \(k\). The total extra log count is
\[
              O(K)+O(n)\sum_{k\ge s}k^{-4}=o(n)
\]
by first taking \(n\) large and then \(s\) large, or choosing \(s\to\infty\) so slowly that \(c_s=o(n)\). The cube entries off the possible single visit are determined exactly. This proves a bound \(\exp(hn+o(n))\) for the number of pieces of diameter \(e^{-an}\) needed in the absence of a visit.

If the visit occurs, put \(t_+=\max(0,t)\), \(l=n-t_+\). Membership of \(S^t y\) in \(U_K\) restricts the suffix of length \(l\) of the nonnegative word to at most \(b^{A(l)+O_a(\sqrt n)}\) choices. Indeed its positions relative to \(t\) start at \(t_+-t\le\lceil\sqrt{an}\rceil\), within the window of agreement with \(E\) since \(K^4\ge2n\). Other symbol positions cost at most \(\exp(ht_++o(n))\). The free cube entry at this one visit needs at most \((2e^{al})^D\) bins by the metric weights. The \(O_a(n)\) possible times do not change the exponential rate. Consequently
\[
   \log N_\rho(e^{-an})\le
       \max_{0\le l\le n}\{h(n-l)+hA(l)+Dal\}+o(n).                \tag{K5}
\]
The limsup bound follows from \(hA(l)\le vl+o(n)\) uniformly for \(l\le n\). Along the subsequence in (K4) replace \(v\) by \(w\). This proves the upper and lower box optima and the packing upper bound.

To verify the smaller Hausdorff cost in the **same** metric, take \(n_k=\lfloor k^4/2\rfloor\) for large \(k\), giving \(K=k\). Each regular label has infinitely many such windows with no visit. Otherwise the visits at stages \(k,k+1\) are both visits to \(U_k\), separated in absolute time by less than \(10k^4\), so must agree. The time would eventually be fixed, yielding a visit to \(E\), impossible. Thus the regular part lies in the limsup of the no-visit covers, each costing \(\exp(hn_k+o(n_k))\) sets at diameter \(e^{-an_k}\). Their summed cost at every dimension above \(h/a\) has a vanishing tail. The remaining countably many cubes have dimension \(D\) in this metric. This proves the Hausdorff assertion and finishes Theorem K.

## 3. Consequences for detection and realization

Taking \(v=h\) shows that the packing lower bound from \(h_c\)-deletions can miss the true optimum by \(\min(h,Da)\), the largest possible discrepancy allowed by [Theorem A](allscale.md) and the entropy and dimension bounds. Taking \(v=0\) gives the opposite extreme, with the same \(h,D\), the same mixing property, the same full shift as a measure-theoretic model simultaneously for **every** invariant measure, and the same robust spectrum \((h,0,\ldots,0)\). In fact the refined lower bound (K1) is sharp throughout (K3).

There is a complementary obstruction to a formula using only \(h_U(K)+aD_*(K)\) on compact covers, if \(D_*(K)\) counts meetings from \(K\). At the full two-branch tent map every nonempty open subinterval has full upper capacity entropy \(\log2\) because a subinterval maps onto the whole interval in finite time. It also forces a one-slot meeting. Thus every compact cover by countably many members has one of these costs at least \(\log2+a\), by Baire. At \(a=\log2\) the usual interval metric has packing dimension one and is optimal by covering dimension. Observation order and entropy cannot always be added on the same patch without restricting where the zeros lie.

For integer \(b\ge2\) all four optimum intercepts can be prescribed subject only to the dimension inequalities in the following family. For
\[
       0\le u\le\min(v,w)\le\max(v,w)\le z\le h=\log b
\]
one obtains
\[
 Q_H=\max(h,Da+u),\quad Q_P=\max(h,Da+v),\quad
 Q_-=\max(h,Da+w),\quad Q_+=\max(h,Da+z).
\]
When \(v\le w\) this is [PB2](review-box.md). If \(w<v\), take a finite disjoint union of the following systems.

* Theorem K with lower density zero and upper density \(v/h\).
* An uncountable-label tag of [PB2](review-box.md) with constant density \(u/h\).
* A countable-label tag of (B2) with lower and upper densities \(w/h,z/h\).

Use the masks of (K4) in the first and third components **with the same block endpoints and lower-density blocks**. At those endpoints (K5) gives cost at most \(\max(h,Da)\) on the first component. On the second component the scales all have exponent at most \(\max(h,Da+u)\), and on the third the same endpoints give \(\max(h,Da+w)\). This synchronizes the required lower box subsequence. The remaining upper bounds and all the lower bounds follow from the component results, using restriction in one direction and the disjoint union of bounded attaining metrics in the other. One may normalize diameters to at most one by contraction before assigning unit distance between components. No mixing assertion is made for this disjoint union.


## 4. Independent proof check of the all-scale theorem

I found no gap in [A, AW or AR](allscale.md). These are the points on which the passage from sparse scales to every scale depends.

1. The initial compactness argument bounds the number of **indices** with a near contact throughout an extended block. The actual and frozen versions agree outside that list because both obey the same forced signs. The delayed smoothing argument uses a second, joint count for all real parameters. These two statements have distinct roles. The first prevents the number of grid offsets from growing, and the second yields the factor \(M_{j+1}^D\).
2. On reduction modulo \(r_j\), the old grid multiples disappear exactly since \(r_{j-1}/r_j\) is integral. Each approximate residue forbids at most one of the separated shift positions, including for residues near zero on the circle. For the new coordinate the same input precision is supplied by its independent preliminary smoothing. Thus the weights (A4) sum to one on both true and substituted arrays.
3. For an output block of length \(2m\) the raw-bit window of length \(3m\) contains every required sliding maximum. Its upper level sets have complements that are intervals on each half block. Ties can use the first name in a fixed order. Clipping input approximations is harmless. A changed strict comparison has exactly zero weight even in the substituted formula. This applies even if the old integer cell changes. Using (A6) with the approximate input therefore saves a factor of the grid width in the error without multiplying the incoming error.
4. The list of substitutions is finite in form, independently of the number of new coordinates and of the block horizon. Within a fixed list and order the grid for at most \(D\) real parameters gives the stated accuracy with representatives chosen from the attainable set. Polynomial growth in the block length costs only \(O_D(j)\) in logarithm per block. The primitive coordinate introduced at a new level need not be encoded when refining earlier coordinates. Its influence on their weights is already in the sliding maxima. The last excess \(D\log M_{J+1}\) is \(O_D(J^2)=o(R')\).
5. For AW the cost of breaking one positive path at a prescribed time is at most \(KM\) because only one jump can straddle that time. The adjusted charges in (A10) pay this once at every concatenation. The initial diameter requirements for each of the finitely many weighted covers are imposed before enlarging \(B_s\), and enlarging these exponents does not change the observables. The slowly growing finite lists control the factor \(1/m_i\) in the error term of (A8). For the infinite test list the constraint on each \(\delta_j\) is finite because \(K_s\to\infty\), even if the approximating tuple index is not monotone. This verifies the order of choices at all resolutions.
6. In AR every restricted compactum participates in the generic contact conditions, but only finitely many impose a common positive tolerance at a given stage. The restricted count governs the one block that starts in the specified compactum. Whenever there are subsequent blocks, the entire corresponding level belongs to the negligible short-block sum. Thus no invariance of the compactum was used. The interval example in §3 distinguishes this valid upper bound from an equality.


## 5. Simultaneous sharp realization inside one mixing system

The disjoint union in §3 can in fact be dispensed with. The refinement explains why the countable compact cover in (K1) matters even in mixing dynamics.

**Theorem KM.** For \(h=\log b\), \(b\ge2\) an integer, and \(D\ge1\) an integer, prescribe
\[
                  0\le u\le\min(v,w)\le\max(v,w)\le z'\le h.
\]
There is a single mixing homeomorphism with
\[
 \begin{array}{ll}
 Q_H(a)=\max(h,Da+u),&Q_P(a)=\max(h,Da+v),\\
 Q_-(a)=\max(h,Da+w),&Q_+(a)=\max(h,Da+z').
 \end{array}                                                       \tag{K6}
\]
At each cap all four optima are attained by the same metric. Its robust spectrum is \((h,u,\ldots,u)\) through order \(D\). All these systems project isomorphically modulo null sets to the full shift for every invariant measure.

### 5.1. Three label sets

In §2 replace \(E\) by the union of three compact sets \(E_1,E_2,E_3\). In the following prescriptions the negative tails of the three seed labels \(z_i\) have ones only at positions \(-n^p\), \(n\ge1\), with powers \(p=3,2,4\), respectively. Otherwise take zeros on the negative side. No pair of these tails is eventually equal up to a shift, by the growth rates of the counts of ones. No individual tail is eventually periodic. Thus all translates of the union are pairwise disjoint for distinct translating indices, and the three sets have disjoint saturation. In particular the union still has empty interior and every invariant probability gives it mass zero.

* \(E_1\) uses a seed \(z_1\) with dense orbit from its positive tail. Take the countable replacements of §2.1, with lower and upper entropy densities \(u,v\).
* \(E_2\) uses the seed \(z_2\) with nonnegative entries all zero. Take the countable replacements with lower and upper densities \(w,z'\). Use the same block endpoints and order of low and high blocks as for \(E_1\).
* \(E_3\) uses nonnegative symbols zero except for arbitrary independent replacements on a fixed set of nonnegative positions of density \(u/h\), using differences of floors. Here replacements are allowed on the **entire** set simultaneously. This gives a compact set with \(\exp(un+O(1))\) initial words. The independent uniform probability gives each such word mass \(\exp(-un+O(1))\), with the singleton convention if \(u=0\).

Use the graph construction and neighborhoods of §2, now choosing excluded points off the closed nowhere dense union. Its countable saturation has dense complement by Baire. The proof of mixing still applies, as does the measure-theoretic claim since the saturation is a union of pairwise disjoint translates of a wandering Borel set. For the metric replace \(e^{-j^2}\) at negative coordinates by \(e^{-j^4}\). Thus only \(O_a(n^{1/4})\) past positions need to be encoded. This does not affect admissibility or any of the previous upper estimates.

### 5.2. Global box and Hausdorff estimates

The lower box and upper box lower bounds come from \(E_2\), using the same uniform family of cube faces. The packing lower bound comes from \(E_1\) exactly as in §2.3. The lower bound on Hausdorff cost is now \(\max(h,Da+u)\). A deletion leaving dimension below \(D\) must project onto \(E_3\), which has Bowen entropy \(u\) by the uniform cylinder probability. Apply the static formula (RC3) for homeomorphisms. The identical argument gives a lower bound \(u\) for every positive coefficient through \(D\).

For upper box, use (K5), taking the maximum over the three choices of \(hA(l)\) for the single deep visit. For a compact-label visit of the third kind the same count holds with \(hA(l)=ul+O(1)\). The largest upper density is \(z'/h\). At the simultaneous low endpoints all three suffix log counts are bounded by \(wl+o(n)\) uniformly, using \(u\le w\). This proves the two box assertions.

The no-visit limsup argument on the regular graph still gives Hausdorff dimension at most \(h/a\). Over the first two exceptional saturations there are only countably many cubes. Over \(S^jE_3\) for fixed \(j\) there is a visit to \(U_K\) at time \(-j\) for every sufficiently large \(n\). The projected words in the coding window including its slowly growing margin cost at most \(\exp(un+o(n))\) by the fixed density. The annulus cost is subexponential and a single cube coordinate costs at most \(\exp(Dan+O(1))\). This gives the required Hausdorff bound, even an upper box bound on each such fixed piece. The same symbolic and annulus counts, now at a fixed orbit resolution through \(n\) ticks, bound the upper capacity entropy over each \(S^jE_3\) by \(u\). Indeed only a fixed extra window at each end is then needed and the free cube coordinate requires only a fixed number of bins. Deleting all exceptional fibers leaves a zero-dimensional space and costs Bowen entropy at most \(u\). This proves the spectrum assertion.

### 5.3. Keeping the second label set out of the packing maximum

Let \(Q\) be the orbit closure of \(z_2\). It has zero entropy. At word length \(n\), windows beginning farther left than \(-4n^2\) see at most one nonzero symbol by the increasing square gaps, and there are only \(O(n^2)\) other starts to check before the constant positive tail. Closure adds no words. Over \(Q\) the same annulus code thus needs only \(\exp(o(n))\) choices for the base and the intermediate annuli. At most one deep coordinate costs \(\exp(Dan+O(1))\). Hence \(\pi^{-1}Q\) has upper box dimension at most \(D\).

Exhaust \(Y\setminus Q\) by countably many compact sets \(C\) disjoint from \(Q\). For each such \(C\), some fixed central window \([-c,c]\) of every \(y\in C\) differs from that of every point of \(Q\), by compactness. Consider the deep visit in (K5) over \(C\) if its matching label in \(E\) is from \(E_2\). Its time satisfies
\[
       -\lceil(an)^{1/4}\rceil\le t<n,\qquad
       S^t y\text{ agrees with }e\in E_2\text{ on }[-K^4,K^4].
\]
For large \(n\) this agreement includes the indices \([-c-t,c-t]\), so \(e\) must differ from \(z_2\) at some index in this last interval. If \(e\) was obtained by replacements with length parameter \(l'\), this forces
\[
             \lfloor\sqrt{l'}\rfloor\le c-t,\quad
             t\le c,\quad l'=O_{a,c}(\sqrt n).
\]
There are only \(\exp(o(n))\) possible such labels. They specify the entire required symbolic window apart from at most \(o(n)\) extra positions, since the agreement radius is at least \(2n\) and \(t\) lies between \(-O_a(n^{1/4})\) and \(c\). Thus such a visit costs only \(Da\) in upper exponential rate. Visits attributed to the first and third sets cost at most \(\max(h,Da+v)\) by the global upper estimate restricted to these two kinds. No visits cost at most \(h\).

This proves the packing upper bound on the countable compact cover consisting of \(\pi^{-1}Q\) and the \(\pi^{-1}C\). It completes (K6). The lifted uniform Bernoulli probability has full support since each nonempty open set contains the preimage of a nonempty cylinder. In particular full support and topological mixing do not eliminate the distinction between local upper capacity entropy of forced zeros and the countably stabilized entropy of the exceptional set. These constructions establish sharpness of (K1) in this family. I do not know whether (K1) is an equality for arbitrary compact systems.
