# A finite test of exact dimension from one output stream

Fix a proposed positive integer \(n\), a prescribed spacing \(a>0\), and the complete nonconstant smooth band of [Theorem 13](word-closure.md). The target question is existence of one all-order DCET comparison in \(n\) coordinates at freely chosen high-rank times. By [F](../dcet2/lead_frame.md) it is equivalent to existence for all sufficiently late compact positive time intervals. The test below uses only probabilities of **one** sampled output stream at a time. It permits unknown emissions and hidden states.

For positive integers \(s,B\), take the continuum time \(s\) in fixed time units and alphabet
\[
        a_{i,\pm}=(1\pm f_i/B)/(2b)
\]
with \(B>\max_i\|f_i\|_\infty\). Its stationary word probabilities are obtained by affine expansion in the positive-gap record. All parameters in the question are ordinary real numbers. Rounding to integral time and reciprocal integral strength costs no generality because the conclusion of F is a late ray with bounded marks.

## 1. The criterion

**Theorem 16.** The target dimension is attainable if and only if there are common positive integers \(s,B,C,K\), \(C\ge2\), such that the following finite test passes for every positive integer \(j\). It even suffices that it pass along an unbounded sequence of integers.

* Choose an arbitrary nonempty subset of \(a\mathbb Z^n\cap[-aCj,aCj]^n\), positive masses \(\pi_x\) summing to one, a stochastic matrix \(P\) reversible for them, with jump at most \(Ca\), and emission probability vectors \(p(x)\) on the given alphabet. All consecutive output words of length at most \(j\) must have stationary probabilities within \(2^{-j}\) of the target.
* Require the mass expansion
  \[
      \pi(N_{Ca}(U)\setminus U)\ge C^{-1}\pi(U)
                   \quad (0<\pi(U)\le1/2)                         \tag{39}
  \]
  in the ambient site metric. Equivalently, after changing \(C\), require an auxiliary reversible jump matrix with the same masses, jump cap \(Ca\), and centered upper spectral gap at least \(1/C\).
* At a site \(x\) let \(H_x(k,w)\) be the conditional probability, starting at \(x\), of the consecutive string \(w\) beginning **after** \(k+1\) transitions. Use \(0\le k\le j\), all \(|w|\le j\), and \(H_x(k,\varnothing)=1\). Write \(R_x\) for the largest absolute \((K+1)\)-rowed square minor of this finite matrix, zero if none exist. Require
  \[
                           \sum_x\pi_x R_x\le 2^{-j}.                \tag{40}
  \]
  This bounds the rank of the local waiting-time test. The global word matrix can have infinite rank.

Each test is a finite real feasibility problem using at most \((2Cj+1)^n\) sites. The equivalent auxiliary condition uses positive semidefiniteness of
\[
      (1-1/C)\operatorname{diag}\pi + C^{-1}\pi\pi^\top
                                -\operatorname{diag}(\pi) B_{\rm aux}.
\]
All entries of the waiting matrices are polynomial expressions in the stochastic and emission variables. Absolute values and maxima in (40) can use upper variables and inequalities. The ambient subsets, or equivalently their lattice addresses, are finite choices. This is a countable necessary-and-sufficient hierarchy. A universal stopping depth is not claimed.

There is a useful variant: replace (40) by the **maximum** over sites in any fixed central box of radius \(c j\) with \(c\ge1\) fixed, after anchoring a site of maximal mass at zero and allowing a larger \(C\). The averaged version is independent of an anchor.

## 2. From exact comparisons to finite data

Choose an exact late model from F at an integer \(s\), on the same sites for the interval \([s,s+1]\). Its reached rows have at most \(K\) energies by the interpolation in F. Pick \(B\) large enough that the microscopic likelihoods are probabilities too. Each stationary word agrees by expansion, and every future word starting one step away is \(Jv_w\) for a propagated smooth vector. At \(x\) the waiting matrix has entries
\[
                \langle w_x,K_s^k v_w\rangle .
\]
Its rank is at most \(K\), since the row has only that many different energies.

Round the occupied positions onto a sufficiently fine lattice, then rescale so the spacing is \(a\), and translate a site of maximal mass to zero. All these operations increase jumps by at most a fixed factor. The reference step has a centered upper gap and bounded jumps, so mass outside a box of radius \(aR\) is \(O(e^{-c_0R})\) by lazy powers as in [the concentration lemma](../dcet2/recognition.md). Clamp the lattice coordinates to the box of radius \(aCj\), pushing forward stationary masses, symmetric edge flows and joint site-emission probabilities as in [CS](closure-review.md). The auxiliary gap is retained by pullback, so (39) follows by enlarging \(C\).

Let the actual rounded jump ratio be \(A\), independent of the box size. Every site in the box of radius \(a(C-3A-1)j\) has the original finite waiting matrix, since all tested paths from it have length at most \(2j\) and the fibers of the clamping map are singletons in the interior. The exceptional stationary mass is \(O(e^{-c_0(C-3A-1)j})\). Every minor is at most \((K+1)!\) by the entry bound one. The exceptional starting mass also bounds the error in each tested stationary word by coupling. Taking \(C\) large gives the desired \(2^{-j}\) for every \(j\). For the anchored variant the box can be enlarged so that even aggregated boundary masses are below the original maximum, and all tested central paths stay interior.

## 3. From finite data to exact comparison

The expansion condition is equivalent up to constants to the auxiliary gap by [CS](closure-review.md). Translate largest sites to zero. The expansion of successive balls and packing give a common strictly positive lower bound on the largest mass and a uniform exponential tail outside graph-independent Euclidean boxes. Pass to coordinatewise limits of masses, emissions and both kernels on the lattice. Bounded jumps make each row finite. Positive limiting sites have no transition to discarded sites by reversibility. Tightness gives total mass one and exact agreement of the output process at every finite word. The auxiliary gap persists on finitely supported tests, hence everywhere. Every finite minor in (40) now vanishes on every positive-mass site, since it passes to the limit in a bounded neighborhood and the corresponding summand was bounded by \(2^{-j}\). The anchored maximum variant has the same implication.

The all-order word identities and reversibility give the isometry \(J\) and (29) at this **single time**. Every finite future word starting one step away is \(Jv_w\) for its continuum counterpart. The span of \(v_w\) is dense in the reached space, since the alphabet spans the band and summing symbols gives every blank. For the bounded evaluation row \(w_x\), the waiting tests are the pairings of \(K_s^k w_x\) against this dense family. Thus the linear span of all these translates has dimension at most \(K\). Otherwise \(K+1\) independent vectors could be distinguished by finitely many word columns with a nonzero minor. The Vandermonde determinant on any \(K+1\) occupied energies now bounds the number of distinct energies of \(w_x\) by \(K\).

This is precisely the input needed for the last step of [CS](closure-review.md). Its auxiliary-gap correction preserves the two signed identities, and F constructs one exact comparison in the original dimension \(n\) for every sufficiently late compact interval. This proves Theorem 16, without multiplicity, transition-rank, or gradient assumptions.

## 4. When the waiting test is automatic

If the observed model includes a second time \(s'\) known through its full mixed word law to implement \(K_{s'}\) and \(n=1\), irrational \(s'/s\) suffices for (40) in the exact limit by interpolation. In general \(n+1\) independent times suffice as in Theorem 13. For one time the waiting test supplies exactly the missing spectral information. The criterion may choose different numerical times in the final comparison. The question of prescribed early steps with fully aligned spectral endpoints has the additional difficulties in [R2](../dcet2/recognition.md).

The integer appearing in the size of the finite box is the proposed microscopic placement dimension. The exponent of the minimal number of prediction directions at precision \(2^{-j}\) is instead \(d/3\) in the classes of [HP](homogeneous-precision.md). Thus locality and linear prediction complexity can be tested separately from the same observed law.
