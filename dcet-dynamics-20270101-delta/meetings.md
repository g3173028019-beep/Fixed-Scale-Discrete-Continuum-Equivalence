# Stable meetings are an iterated dimension calculation

This note continues [Theorem Z](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/stable.md). Throughout, compact spaces are metrizable, maps are continuous, and dimension is covering dimension. No entropy hypothesis enters the calculation. The January proof of Theorem Z, including the separation of repeated uses of one observable on compact patches, checks out. In its truncated fan example the bottom interval may be fixed at any one angle. All intervals used for earlier choices can be taken with radii between one half and one, where the collapse is constant along a radius. This justifies the uniform signs and disjoint closed ends used there.

## 1. A recursion without measurements

For a countable union of compact sets \(A\subset X\) put
\[
 E_r^T(A)=\{y:\dim(A\cap T^{-1}y)\ge r\},\qquad r=0,1,\ldots .
\]
Thus \(E_0^T(A)=T(A)\). Let \(D_m(A)\) be the largest number of independently perturbed scalar slots forcing a common zero for some starting point in \(A\), allowing times \(0,\ldots,m\). Use a supremum if unbounded. Each observable is continuous on all of \(X\). Use \(-\infty\) for the empty source, including its dimension, in sums and maxima.

**Theorem M.** For a nonempty compact system \((X,T)\),
\[
 \boxed{\quad D_0(A)=\dim A,\qquad
 D_{m+1}(A)=\sup_{r\ge0}\bigl(r+D_m(E_r^T(A))\bigr),\qquad
 D_*(T)=\sup_{m\ge0}D_m(X).\quad}                                      \tag{M1}
\]
Equivalently maximize \(r_0+\cdots+r_m\) over finite chains
\[
  A_0=A,\qquad A_{i+1}=E_{r_i}^T(A_i),\qquad \dim A_m\ge r_m.
\]
Every admissible chain supplies a forced list with precisely those multiplicities. The converse concerns the **optimum total**. For a given list the proof may have to move some earlier tests to later times. The formula also holds for a finite chain of maps between different compacta, using the relevant map at each step. Thus one can restrict the allowed time set by taking the appropriate powers as transition maps and moving the source to the first allowed time.

By Theorem Z and [the sharp smoothing argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-light.md), at finite entropy this purely topological calculation gives the infimum of compatible Hausdorff dimensions making the dynamics Lipschitz. In particular finite-dimensional state space alone does not bound the number of steps needed in the supremum.

### 1.1. Two countable stability facts

For a fixed list of times, the space of tuples of continuous observables with the uniform norm is separable and complete. The condition of having a common orbit zero from a **compact** source is closed. For a countable union of compact sources the condition is a countable union of these closed conditions. If that union has interior, one of the compact sources already forces a meeting by Baire, possibly for a smaller ball of tuples. In particular \(D_m(\bigcup_j A_j)=\sup_j D_m(A_j)\) for countably many sigma-compact sources. The same argument with a fixed schedule also applies. At time zero the standard stable-value characterization of covering dimension and Tietze extension give \(D_0(K)=\dim K\) on compacta. The countable closed sum theorem gives the claim on sigma-compacta. In detail, \(\dim K<r\) is equivalent to density of the maps \(K\to\mathbb R^r\) missing the origin.

Each \(E_r^T(A)\) is again sigma-compact, and \(E_r^T(\bigcup_j A_j)=\bigcup_j E_r^T(A_j)\) for such sources by the countable closed sum theorem on fibers. For a compact source \(K\), fix \(r\) and take all balls from a countable base of the space of \(r\)-tuples. For each ball \(B\), the set of points \(y\) where **every** tuple in \(B\) has a common zero in \(K\cap T^{-1}y\) is compact. It is the intersection, over the tuples, of the images under \(T\) of their zero sets in \(K\). These compacta cover \(E_r^T(K)\) by the same stable-value criterion, including \(r=0\) by the empty test. This description provides a uniform forcing test on each piece.

### 1.2. Dimension lowering with varying fiber sizes

For a map \(f:Z\to Y\) of compacta one has
\[
          \dim Z\le \sup_{q\ge0}\{q+\dim E_q^f(Z)\}.                \tag{M2}
\]
We include a proof because separating the layers by **exact** fiber dimension and using a closed sum theorem on their differences would be unjustified.

Only the case of a finite right side \(b\) matters. Restrict to the actual image. Ordinary Hurewicz dimension lowering gives \(\dim Z<\infty\), since the image and all fibers have dimension at most \(b\). We use the [Alexandroff theorem and Hurewicz theorem](https://arxiv.org/pdf/1112.1974) for compacta, the standard agreement of sheaf and Čech cohomology on paracompact Hausdorff spaces, and [proper base change for topological spaces](https://stacks.math.columbia.edu/tag/09V4).

For a sheaf \(\mathcal F\) of abelian groups on a compact metric space, \(H^p(Y,\mathcal F)=0\) for \(p>\dim E\) if every nonzero stalk lies in \(E\). Indeed, take an alternating Čech cocycle on a finite open cover, shrink the cover with closures in the original members, and take the union \(K\) of the supports of its components on the corresponding intersections of the shrunken closures. Each support is closed there because the zero germ condition is open. Hence \(K\) is compact and contained in \(E\). Refine the shrunken cover near \(K\) to order at most \(p\) on \(K\), extending a finite relative refinement to ambient open sets, and complete the refinement away from \(K\) by the shrunken members minus \(K\). No \((p+1)\)-fold intersection of distinct refined members meets \(K\), so the pulled back cocycle is zero. The empty-support case is immediate.

Apply Leray
\[
 H^p(Y,R^qf_*\mathcal F)\ \Longrightarrow\ H^{p+q}(Z,\mathcal F)
\]
to any abelian sheaf on \(Z\). The stalk of \(R^q f_*\mathcal F\) at \(y\) is the cohomology of the compact fiber with restricted sheaf. It vanishes when the fiber dimension is below \(q\), by refinements of order at most \(q\). The preceding support argument therefore kills the displayed terms for \(p+q>b\). Taking for \(\mathcal F\) the kernel of the restriction from the constant integer sheaf to its restriction pushed forward from any closed subset computes the corresponding relative integer Čech cohomology. All such groups vanish above \(b\), proving (M2) by Alexandroff.

### 1.3. Proof of the recursion

By countable stability we can start with a compact \(A\). For the lower bound choose a tail meeting on \(E_r^T(A)\). Section 1.1 allows us to restrict the tail to one compact piece carrying a uniform ball of \(r\) tests on the source fibers. First solve the perturbed tail there, then solve the \(r\) initial tests on that point's fiber. This also proves sufficiency schedule by schedule.

For the reverse, suppose \(k\) initial tests and \(l\) later tests force a meeting, the latter now viewed as a tail schedule with times reduced by one. For some \(0\le r\le k\), we claim that this tail schedule **augmented by \(k-r\) fresh time-zero tests** forces a meeting on \(E_r^T(A)\) for some choice of observables. Otherwise for each \(r\) the tuples missing a simultaneous zero there form a dense \(G_\delta\), by Section 1.1. By the residual-section theorem, choose one tail tuple in the original forcing ball for which all the sections in the fresh tests are dense. Let \(C\) be its compact set of solutions in the time-one space. On every compact piece of \(C\cap E_r^T(A)\) the fresh tests generically miss a common zero. Consequently
\[
                 \dim(C\cap E_r^T(A))<k-r
                  \qquad(0\le r\le k).
\]
This follows by the stable-value criterion, Tietze extension and countable closed sums. At \(r=k\) it means the set is empty, so all higher strata are empty too. Apply (M2) to the restriction of \(T\) to \(A\cap T^{-1}C\), whose strata are exactly these intersections. Its source has dimension below \(k\). We can now choose the original \(k\) tests inside their ball missing all common zeros on this source, a contradiction. If \(k=0\), the empty intersection already gives the contradiction. The claim implies the upper bound in (M1) and completes the proof.

## 2. Products with sharp universal bounds

Write \(D=D_*(T)\), \(F=D_*(S)\). For nonempty compact systems,
\[
 \max(D,F)\le D_*(T\times S)\le D+F.                            \tag{M3}
\]
The lower bound follows by fixing an initial point in the other factor and restricting each slot perturbation at the corresponding state of its orbit. For the upper bound in a finite horizon, start with any pair of compact or sigma-compact sources \(A,B\). Then
\[
 E_r^{T\times S}(A\times B)
 \subseteq\bigcup_{i+j=r} E_i^T(A)\times E_j^S(B)
\]
by the product inequality for covering dimension on compacta, extended by countable closed sums. Induct on the horizon using (M1), monotonicity and countable stability, starting with that same inequality at horizon zero. This proves subadditivity with no entropy restriction.

**Theorem MP.** Suppose \(D,F\) are positive finite integers. Prescribe upper bounds \(d,e\ge1\) on the covering dimensions of the two phase spaces. Write \(c=\min(d-1,e-1)\). Then the possible product integers are precisely **all integers from \(L\) to \(D+F\)**, where
\[
 L=\min_{\substack{\lceil D/d\rceil\le u\le D\\
                   \lceil F/e\rceil\le v\le F}}
         \max\{D+v,F+u,D+F-c\min(u,v)\}.                           \tag{M4}
\]
The minimization is over integers. All values already occur at zero entropy, with both maps eventually constant. If either cost vanishes or is infinite, (M3) suffices.

In particular there is additivity whenever one ambient dimension is at most one. Without ambient restrictions the full interval is \([\max(D,F)+1,D+F]\) for positive finite costs. For \(d=e=2\), \(D=F=2N\), the minimum is \(3N\). Thus the deficit can be arbitrarily large even in a fixed pair of covering dimensions.

### 2.1. Input from classical product dimension theory

We use [Dranishnikov and Levin, §2, especially Theorems 2.1–2.6](https://arxiv.org/pdf/1112.1974). For nonempty finite-dimensional compacta of dimensions \(r,s\), a lower bound for their product is
\[
 w(r,s)=r+s-\min((r-1)_+,(s-1)_+)
 =\begin{cases}\max(r,s)+1 & r,s>0,\\r+s& rs=0.\end{cases}      \tag{M5}
\]
Here \(z_+=\max(z,0)\). For clarity, every positive-dimensional compactum has dimension at least one over every nonzero coefficient group, since two points in one nondegenerate component witness the obstruction to extending distinct degree-zero classes. Suppose \(r\ge s>0\). If a field detects \(r\), the field product formula gives at least \(r+1\). Otherwise the first type has a prime with decoration \((r-1)^+\), meaning mod-prime dimension \(r-1\) and localized dimension \(r\). At that prime, mod-prime dimension at least two in the second factor suffices by the field formula. If its value is one, it cannot have a minus decoration since this would give zero Prüfer dimension. A regular or plus decoration preserves the plus in the product, giving localized dimension at least \(r+1\). This proves (M5), including by symmetry and the trivial zero-dimensional case. It extends to sigma-compact sets by choosing compact pieces attaining their dimensions.

Fix two different primes \(p,q\). Simultaneous equality in (M5) is possible for all pairs of positive dimensions. Use compacta \(K_r\) of rational dimension one and type \(r^-\) at \(p\) for \(r\ge2\), regular of value one at all other primes. Use the everywhere regular type of value one for \(r=1\). For the second family \(J_s\) use \(q\) instead. These are realized by the cited realization theorem, and the product type has ordinary dimension \(\max(r+1,s+1)\). More generally vary the type of \(K_r\) at \(q\) alone, from regular of value one to \(t^-\) for \(2\le t\le r\). Writing \(t=1\) for the starting type gives
\[
             \dim(K_{r,t}\times J_s)=\max(r+1,s+t)
                            \quad(r,s\ge1).                      \tag{M6}
\]
Indeed at \(p\) the mod-prime dimension is \(r+1\), at \(q\) it is \(s+t\), and every singular decoration of the product is minus. The rational dimension is two and the localized dimensions add no further cost. The ordinary dimension of \(K_{r,t}\) stays \(r\).

### 2.2. The lower bound and synchronization

Optimal chains for the two maps can be taken at a common horizon. The finite integers are attained and the optima are nondecreasing in the horizon, so take either horizon sufficiently large and apply (M1) again. Denote their entries by \(r_i,s_i\), their positive-entry counts by \(u,v\). Their product admits the chain of entries \(w(r_i,s_i)\). Indeed, inductively the product chain's current source contains the product of the two current sources. Apply (M5) to the two fibers over each pair of next states, or to the sources themselves at the terminal step. The function \(w\) is nondecreasing in each coordinate. Summing (M5) shows that the loss from \(D+F\) is at most
\[
        \min\big(D-u,F-v,c\min(u,v)\big).
\]
Since the nonzero entries are bounded by \(d,e\) respectively, this proves (M4)'s lower bound.

### 2.3. Realizing the whole interval

Take minimizing counts \(u,v\). Choose nonincreasing positive integer lists \(r_1,\ldots,r_u\le d\) and \(s_1,\ldots,s_v\le e\) of sums \(D,F\) attaining the largest overlap of their excesses. Explicitly, begin with ones, and on both lists distribute
\[
            M=\min(D-u,F-v,c\min(u,v))
\]
extra units identically, greedily from the left with cap \(c\) extra per place. Distribute the remaining extras independently, again greedily from the left up to the individual caps. Both lists remain nonincreasing and their excess overlap is at least \(M\), hence exactly \(M\).

Make a finite disjoint union of layers \(C\times K_{r_i,1}\) followed by a terminal singleton, with \(C\) a Cantor set. Each nonterminal layer maps onto the next by a surjection of its Cantor coordinate alone. Fix the terminal point. Do likewise for \(C\times J_{s_i}\). A layer has dimension that of the displayed compactum, and each fiber onto the succeeding layer contains a copy of it. Thus the individual costs are the list sums, by backward forcing in (M1) and the elementary upper bound from the dimensions of the successively visited layers. More explicitly the choices of starting layers are finite, and on one such choice a forced schedule cannot have more tests at a time than the dimension of that time's layer. This follows by retaining only that time's tests. The terminal point contributes zero however often visited.

The identical argument for the product gives exactly the maximum, over starting layers, of the sum of the successive product-layer dimensions. Indeed each paired transition again has all those dimensions in each of its fibers. At \(t=1\) the dimensions are (M5) with lists padded at the end by zeros. Starting both lists at the top maximizes the sum by monotonicity and the nonincreasing lists. This realizes \(L\).

Now vary one first-family layer at a time from \(K_{r_i,1}\) up through \(K_{r_i,r_i}\), taking integer steps. This is a sequence of constructions, with no continuity in the parameter required. By (M6), each starting pair's sum can increase by at most one per step, since it visits a given layer at most once. Its maximum obeys the same bound. At the end simultaneous starts give \(D+F\), proving there are no missing values. All dynamics terminate in bounded time.

## 3. A transfer to entropy bounds

For a continuous factor \(\pi:(X,T)\to(Y,S)\), define
\[
 B_k=\{y:\sup_m D_m(\pi^{-1}y)\ge k\}.
\]
The sets are sigma-compact. As in Section 1.1, take all schedules and countably many balls of tuples. The set of \(y\) where all tuples in one ball admit an orbit zero from the corresponding fiber is an intersection of compact images under \(\pi\). The union of these sets is \(B_k\).

For every compatible metric making \(T\) Lipschitz, each such fiber has Hausdorff dimension at least \(k\) by Lipschitz approximation and small constant shifts in the slots, restricted to starting points of the fiber. Hence [the proof of IP5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-interval.md) gives
\[
             Q_T(a)\ge ak+h^B(S,B_k)\quad(B_k\ne\varnothing).
\]
Equivalently, any definition of robust zero entropy taking the supremum over schedules and balls of the infimum of the Bowen entropy of their common zeros gives at least \(h^B(S,B_k)\) at order \(k\). Each zero set projects onto the corresponding compact piece of \(B_k\), and Bowen entropy is countably stable. For a product over a shift with an eventually constant tower as the other factor, the gain over using only covering dimension of the fibers can be arbitrarily large. The shift factor supplies its full entropy for every order through the tower's entire cost.
