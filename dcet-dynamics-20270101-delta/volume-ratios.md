# Finite fibers with unequal weights and rational volume ratios

This addendum extends [HV](volume.md) past the singleton hypothesis. In this note both ordinary unweighted smooth heat realizations have the same dimension \(d\) and agree on all stationary measured words at one fixed tick. The measured tuples \(F\) and \(G\) are continuous. Put \(V=\operatorname{vol}M\), \(V'=\operatorname{vol}N\) in the common time units, and \(r=V'/V\).

Call a finite or countable list of atoms **attainable** on \(M\) if it is the positive atomic part of a weak limit \(\sigma\) of normalized nonnegative continuous weights in the measured tuple. An extra diffuse part is allowed. Write
\[
        m_\sigma(a)=\#\{x:V\sigma\{x\}=a\},\qquad a>0 .
\]
A point is distinguished in this test when its weight is positive and no other atom has the same weight. This is a condition on one attainable limit, not on all points having the same tuple value.

**Theorem HVR.** If one nonempty atomic part is attainable, the volume ratio is rational. Its reduced denominator divides every positive \(m_\sigma(a)\) for every attainable \(\sigma\). Each matched limit \(\tau\) in the second model has
\[
                       m_\tau(a)=r\,m_\sigma(a),\qquad a>0,
\]
using \(V'\) for its intensities. If the points distinguished by some such test are dense in \(M\), then \(N\) is an \(r\)-sheeted Riemannian cover of \(M\) with observations pulled back. In that case the condition is also sufficient for word equality. The cover is determined by the two realizations.

## 1. Size-biased recovery

Choose a sequence of such weights \(w_n\) and a subsequence giving simultaneous weak limits \(\sigma,\tau\), by compactness. Take \(m+1\) copies of \(w_n\) at consecutive times separated by \(\delta>0\), first sending \(n\) to infinity and next \(\delta\) to zero. These tests follow by the continuum continuation and coalescence in HD. Normalize by \((4\pi\delta)^{md/2}\). As in HV the diagonal limit equals
\[
      \int (V\sigma\{x\})^m\,d\sigma(x)
       =\int (V'\tau\{y\})^m\,d\tau(y),\qquad m=0,1,2,\ldots .
\]
The zeroth moment is one. These are the moments of the size-biased intensity distribution on a common compact interval. Its atom at \(a>0\) has mass \(a m_\sigma(a)/V\), giving the formula. Each positive multiplicity is finite. This proves rationality and all the divisibility requirements.

## 2. Isolating a weight by actual observations

It remains to justify that one distinguished point behaves like a singleton, even when no ordinary bump can single it out. Let \(a=V\sigma\{x\}\) be distinguished, and choose a continuous function \(p\) on \([0,\max(V,V')]\) taking value \(V/a\) at \(a\) and zero on every other intensity including zero. Such a function exists because the only possible accumulation of positive intensities is zero. Then
\[
 p(V\sigma\{\cdot\})\,\sigma=\delta_x,\qquad
 p(V'\tau\{\cdot\})\,\tau
               =\frac1r\sum_{y:V'\tau\{y\}=a}\delta_y .
\]
These new measures have matching heat tests with each other and with those produced by every other distinguished point. Specifically, choose finitely many positions with arbitrary fixed positive intervening waits. At position \(j\) insert a cluster of \(m_j+1\) copies of its own weight with internal gap \(\delta\). Keep the gaps between clusters fixed. Take weak limits independently for the weights at each cluster. The integrand is a finite product of continuous kernels at this stage. Include any additional continuous mark function at the outer end of any cluster by coalescence. Normalize each cluster as in §1. Dominated convergence preserves all the fixed-gap kernels and inserts the factor \((V\sigma_j\{x_j\})^{m_j}\) at its common point. Take finite linear combinations and uniform polynomial approximations to the corresponding \(p_j\). This gives exactly the cross-tests claimed above, without adding an unobserved letter.

Testing the squared deviation from \(F(x)\) at the same cluster now puts every selected \(y\) above the correct tuple value. Cross-testing two possible selections for the same \(x\) proves uniqueness by their atomic inner product as in HV. Thus each distinguished point produces a unique finite set \(Y_x\) of \(r\) matched points. If these \(x\)'s are dense, the two- and three-position argument of HV §§3–4 applies without change. It recovers the covering, and any other covering intertwining the observations must yield the same selected sets, since its uniform lift sends each distinguished atom to its full preimage with the mass divided by \(r\). This proves HVR. \(\square\)

## 3. A sharp denominator and an example beyond singleton points

Take two circles covering the same circle by degrees \(p,q\) and use the embedding tuple of the common base pulled back. The ratio is \(q/p\). Each positive atomic multiplicity on the first circle is a multiple of \(p\) by deck invariance, and \(p\) itself occurs over a single base value. Coprime degrees attain the denominator exactly. Either degree may be larger. Thus knowing that the observation fibers are all finite does not select the smaller covering.

For an example with **no singleton values** but dense distinguished points, take a circle with the following continuous observation and smooth length element.
\[
       F(t)=\cos(2t),\qquad
       ds=\big(1+c\sin t+b\cos t\big)\,dt ,
                   \qquad c,b>0,\quad b+c<1 .
\]
Its extrema have two preimages each. At a regular value there are four points, and a shrinking bump has masses proportional to \(1\pm c\sin t\pm b\cos t\), since the four absolute derivatives in angular coordinates agree. The four masses are distinct except at finitely many angles. Thus the law classifies all competitors of the same dimension up to finite covers, even though no state is singled out by the value of the mark. A small affine rescaling gives a binary observation with the same property.
