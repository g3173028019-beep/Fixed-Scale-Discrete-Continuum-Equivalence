# Unknown lags, edit distance and a thin set of exceptional histories

Use the small positive window, newest-first indexing starting at zero, and \(A(z)\) of [deletion](deletion.md). Distances between binary histories are \(2^{-|x\wedge y|}\). The result below strengthens the almost-sure part of the inverse by giving a deterministic exceptional set independent of the input law. It applies also to a family of **word comparisons at every shift**, which is larger than the lag inverse alone.

**Theorem DL.** There are absolute constants \(\epsilon_0,\kappa>0\) such that for \(0<\epsilon<\epsilon_0,\ |\rho|\le1\), the set of remote histories \(x\) for which
\[
                     A(y)=A(x),\qquad A(vy)=A(ux)
                    \tag{DL1}
\]
for some two nonempty words \(u,v\) and some \(y\), with \((v,y)\ne(u,x)\), has packing dimension at most
\[
                     1-\frac{\kappa}{\log(2/\epsilon)}
                    \tag{DL2}
\]
in the binary metric. The same bound, decreasing \(\kappa\) if needed, holds for the scalar coordinates, the ambiguous reading pairs, and the current histories \(ux\) in the unknown-lag experiment. One may include the preimages under every finite shift in the history conclusions.

In particular the simultaneous two-reading inverse for all unknown positive integer lags holds for **every** stationary ergodic source with
\[
          h/\log 2>1-\kappa/\log(2/\epsilon),
\]
without a Gibbs assumption, a full-support assumption or a typicality condition on a competitor. Here the readout is still the specified cosine forecast function; changing the input law does not re-fit that function. The original stationary law is included. At small strength its conditional sign probabilities are \(1/2+O(\epsilon^2)\), hence \(h=\log2-O(\epsilon^4)\). For a stationary ergodic law the cylinder information theorem gives local dimension \(h/\log2\) in the binary metric, proving the assertion from (DL2). The bound makes no claim of optimality.

## 1. Checks on the plane and on the density argument

I found no gap in [deletion §§4–6](deletion.md). These points are important for the quantifiers.

* The normalized exterior-square map at zero strength is diagonal transverse to \(e_0\wedge e_1\), with top transverse ratio \(1/8\) and next bound \(1/16\). The first-order \(J\)-component comes only from the image of \(e_1\) toward \(e_2\). For a pair of nearby planes the projective secant is the derivative at the first endpoint multiplied by the ratio of the two normalizers. Their difference decays with each common symbol. Thus the multiplicative correction to the limiting direction product is \(1+O(\epsilon)\) **over the whole prefix**, as used in (D5).
* The bound on \(\epsilon\|\Delta a\|\) in (D5) only gives \(\|\Delta a\|=O(|\Delta B|)\). This is sufficient in (D6) because \(d=O(\epsilon^2)\), \(l_{\ge3}=O(\epsilon^2)\), and the only term of order \(\epsilon|\Delta B|\) in \(K_u/\tau_u\) is \(l_2\Delta B\). The prefactor \(\tau_u\) can be arbitrarily small. Its cancellation when comparing **ratios of distances for the same word** is essential.
* Compactness in the coincident case applies to equality of the fractional functions **and** (DL1). A countable exhaustion by a fixed finite discrepancy suffices when \(u=v\). A cylinder density point of a positive-mass projection has every sufficiently late sibling occupied under a uniform conditional lower bound. Comparing the distances in (D5)–(D6) gives synchronization, and only a countable union over initial words and offsets is needed. This proves the original assertion without a measure-preserving correspondence between the partners.

For a nonidentical pair of fractional functions there is a useful refinement. Separate roots of the cleared quadratic \(P\) into \(|P'|\ge1/j\) at a simple root, or \(P'=0\) and \(|P''|\ge1/j\) at a double root. Use the polynomial coefficients, which vary by \(O_{u,v,\epsilon}(t^\beta)\) on each pair of \(t\)-stopped cylinders by the normalized formula and (D5). On each fixed stratum the possible roots there lie in a bounded number of intervals of length \(O_{u,v,j,\epsilon}(t^\beta)\): for simple roots use the representative polynomial where its derivative has modulus \(\ge1/(2j)\), and for double roots use its linear derivative. This avoids the square-root loss at tangencies. Even a single stopping comparison suffices for (DL2), as seen in §4 below.

## 2. Exponential rarity of nearby words in edit distance

Write \(L=\log(2/\epsilon)\). Use the insertion-deletion distance between two length-\(n\) strings, equivalently twice \(n\) minus twice the length of a longest common subsequence. Let \(x|_n\) denote the first \(n\) digits.

**Lemma E.** For sufficiently small fixed absolute \(a,c>0\), at most \(2^n e^{-cn}\) words \(x|_n\) extend to a pair \(A(x)=A(y)\) with \(|x\wedge y|\le n/2\) and
\[
                  \operatorname{ed}(x|_n,y|_n)\le an/L.
                  \tag{DL3}
\]
The same bound holds with \(-y|_n\) in place of \(y|_n\) and no prefix-discrepancy requirement. The estimates are for all sufficiently large \(n\) at fixed parameters. The continuations of both strings are unrestricted.

### Uniform constants in the common-run estimate

Recall [P9 of the posterior argument](posterior.md) and the [January cross-ratio proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). We keep track of the weakening strength. If \(P,Q\) are two normalized charts, \(H=A_0+bP-dQ\), \(M=\|H\|_\infty\), there are absolute \(C<\infty,\ \omega<1\) with
\[
       \operatorname{osc}_{[w]} H\le C M\omega^{|w|},
            \qquad 4M\ge \max(|b|,|d|)\|P-Q\|_\infty .
            \tag{DL4}
\]
The second statement uses the common endpoint values. For the first, a detail is that a pullback coefficient difference of size \(t_0\) in the second Fourier direction gives a cross-ratio change comparable to \(\epsilon t_0\). Use the norm
\[
             \|h\|_*=\max\{|h_1|,\ \epsilon^{-1}\|h_{\ge2}\|_2\}.
\]
All states are in a fixed ball for this norm. Each update contracts on that ball by at most \(0.6\) for small strength: in coordinates \((v_1,v_{\ge2}/\epsilon)\) the leading first row has norm \(1/2+O(\epsilon^2)\), and the transverse row is bounded by \((1+1/\sqrt2)/16+O(\epsilon)\). These follow from the two scalar recurrences and the higher diagonal entries \(\le r^9\), with nearest-neighbor shifts of size \(O(\epsilon)\) on the transverse part. The derivative of the common normalizer adds \(O(\epsilon^2)\) on bounded balls.

In the notation of January §8, the difference in \(u\) has dual norm for \(\|\cdot\|_*\) at most \(C\epsilon t_0\), since it vanishes in the first coordinate. The difference in \(\beta_i\) at \(i=0\) is \(O(\epsilon^2t_0)\) already in ordinary norm. Thus both are bounded by \(C|\Delta R|\) in the weighted dual norm with an absolute constant. The fractional chart formula, its normalized endpoint difference bounded away from zero, and \(|\Delta R|+|\Delta d|\le C\|P-Q\|_\infty\) from (13) give a uniform Lipschitz bound for \((P-Q)/\|P-Q\|_\infty\) in this norm. Here the middle derivative in \(d\) is \(1/2+O(\epsilon^2)\), and the cross-ratio is tested at four uniformly separated values, so the last comparison is uniform in strength. Applying these estimates to \(A_0+(b-d)P+d(P-Q)\) proves (DL4), also when the two charts coincide.


Suppose the already prescribed prefixes have different last signs, or exactly one of them is empty. The reverse-prefix charts differ at their first digit, counting termination as a distinct digit. Suppose the next \(g\) signs in the two strings must agree, and \(j\le g\) of these signs have already been prescribed. For the difference of the two outputs evaluated on an identical remaining tail, (DL4) and January (12) give
\[
            M\ge c_0\epsilon^2 \theta^j\max(b,d)
\]
for absolute \(c_0>0,\ 0<\theta<1\), with \(b,d\) the current positive widths. The common-tail difference has modulus at least \(M/2\) throughout one cylinder of an absolute depth \(J\) by following a maximizer and using (DL4). Changing the second tail beyond the remaining \(g-j\) matched signs can change the output by at most \(d(2/3)^{g-j}\). Choose an absolute \(\alpha>0\) with \((2/3)^{1-\alpha}<\theta^\alpha\). For \(g\ge C_1 L\) with \(C_1\) large enough and \(j\le\alpha g\), this error is below \(M/2\). At each of the disjoint tests \(j=0,J,2J,\ldots\) in that range with \(j+J\le g\), some fixed \(J\)-letter continuation is therefore impossible.

For the reflected comparison use identical tails in the aligned strings \(x,-y\). In the actual forecasts the endpoint change in the difference is the **sum** of the positive widths, so \(M\ge (b+d)/2\). The same fixed-block exclusion follows simply from the child-width bound, including when both prefixes are empty. In either version the fraction of possible \(x\)-strings surviving a prescribed run of length \(g\), for fixed preceding prefixes, is bounded by
\[
                             \exp(-c_1g+C_2 L)
                             \tag{DL5}
\]
with absolute positive constants, including small \(g\) by increasing \(C_2\). These are counting estimates, obtained by assigning the unconditioned digits of \(x\) independent fair probabilities. No property of the stationary process is involved.

### A canonical alignment

For each proposed pair of strings use a longest common subsequence of the aligned strings. Among tied alignments maximize the list of matched index pairs lexicographically **from the end**, using the ordinary lexicographic order on each pair. Decompose into maximal runs where both indices advance by one. If a run starts at indices \(i,j>0\), the two preceding signs at \(i-1,j-1\) must differ. Otherwise insert their pair if both indices are free. If one was matched, the only match involving either index is the immediately preceding pair, and replacing it by \((i-1,j-1)\) improves the reverse lexicographic order. A match of these two indices to one another is already excluded by maximality of the run. This proves the assertion.

In the unreflected comparison only an initial run starting at \((0,0)\) need be omitted from (DL5). It costs at most \(n/2\) symbols by the assumed first discrepancy. For a reflected comparison no run is omitted. If there are \(s\) unmatched digits on each side, there are at most \(2s+1\) runs. Prescribe the unmatched positions and the values of the \(s\) unmatched digits of the second aligned string. There are at most \(\binom ns^2 2^s\) prescriptions. For each prescription scan \(x\) in order. At every run the prefix on the other side is already determined by the prescription and earlier digits of \(x\). Discard cases violating the preceding-sign condition when that condition is needed. In all remaining cases (DL5) applies conditionally, with no look-ahead. We get the bound
\[
        \sum_{s\le an/(2L)}\binom ns^2 2^s
                  \exp\{-c_1(n/2-s)+C_2 L(2s+1)\}
\]
on the fair fraction. Choosing \(a\) sufficiently small, the binomial entropy and the terms proportional to \(sL\) are absorbed into the negative exponent for all large \(n\). This proves Lemma E.

The same reasoning gives an almost-sure edit-distance separation from **every** early-splitting competitor, even without the second forecast, for the stated high-entropy inputs. Indeed the set of strings in Lemma E at infinitely many horizons has symbolic Hausdorff dimension at most \(1-c/\log2\) by summing the cylinder counts with any exponent strictly above that bound.

## 3. Coincident fractional maps: almost-full branching implies few edits

Fix \(u,v\) in (DL1) and restrict to equality of the two fractional functions in [deletion §5](deletion.md). First consider \(x\ne y\), fixing a finite upper bound \(p\) on \(|x\wedge y|\). Write \(E\) for this compact projected set of \(x\)'s. By (D5)–(D6) there is exactly one partner for each such \(x\), and the correspondence preserves or reverses order with fixed sign \(\omega=\operatorname{sign}(c_uc_v)\). This use of \(\omega\) is separate from the contraction constant in (DL4).

For a path \(x\) in the prefix tree of \(E\), call the level \(i\) occupied if there is another path in \(E\) splitting from it exactly there. For every occupied level choose such a path \(x^{(i)}\), let \(y^{(i)}\) be its partner and put \(j_i=|y\wedge y^{(i)}|\). Then
\[
 y_{j_i}=\omega x_i,\qquad
 j_{i'}>j_i\quad(i'>i),\qquad j_{i+1}=j_i+1
        \quad\text{when both levels are occupied}.             \tag{DL6}
\]
Indeed the two \(K\)-distances in the deletion proof have the same value, and at depth \(i\) their estimates have the form
\[
   C_u D_i(x)\theta_i = C_v D_{j_i}(y)\theta'_i,\qquad
       0.8\le \theta_i,\theta'_i\le1.2 ,
\]
with fixed positive \(C_u,C_v\). Successive one-step factors of \(D\) lie in \([0.11,0.14]\). Therefore an increase in \(i\) strictly decreases the corresponding split length scale and forces an increase of \(j_i\); an increase by one forces precisely one by the separated-ratio argument of deletion §6. The same inequalities give
\[
     j_{i'}-j_i\le C(i'-i),\qquad
     j_i\le Ci+C_{u,v,\epsilon}
                         \tag{DL7}
\]
for an absolute \(C\) and a finite additive constant for the first level. For example \(0.11^{i'-i}\le(1.2/0.8)^2\,0.14^{j_{i'}-j_i}\) gives the first assertion.

Suppose \(h\) levels among \(0,\ldots,n-1\) are unoccupied. The occupied pairs \((i,j_i)\) give matches of \(x,\omega y\). The excess of the last matched index over its original index is at most \(C' h+C_{u,v,\epsilon}\): the first index is at most \(h\), every unit gap contributes no change, and the sum of the nonunit gaps is at most \(2h\). Truncating also the second string to \(n\) therefore discards at most \(C'h+C_{u,v,\epsilon}\) additional matches, after increasing constants. In particular
\[
        \operatorname{ed}(x|_n,\omega y|_n)
                    \le C''h+C'_{u,v,\epsilon}.                 \tag{DL8}
\]

Choose an absolute \(a'>0\) so small that \(C''a'<a/2\). For large \(n\) the paths with \(h<a'n/L\) satisfy (DL3) or its reflected version. The initial discrepancy condition is automatic for \(n>2p\). These paths contribute at most \(2^n e^{-cn}\) length-\(n\) prefixes. All the remaining paths contribute at most \(2^{n-a'n/L}\) prefixes. Indeed give the tree unit mass, splitting it equally only where there are two children. A surviving prefix with \(h\) missing levels receives mass \(2^{-n+h}\), and the masses sum to one. Thus each fixed compact piece has upper box dimension bounded by (DL2), with an absolute \(\kappa>0\).

For \(x=y\), distinct \(u,v\) and \(A(ux)=A(vx)\), every common prefix appended to \(u,v\) leaves the two reversed charts distinct. The same-tail difference is never identically zero by the endpoint widths and the cross-ratio test. At every disjoint block of length \(J\), (DL4) excludes one continuation, with no error term since both tails are identical. This gives a stronger absolute dimension gap. If \(x=y,\ u=v\) there is nothing to exclude.


## 4. Completing the exceptional-set bound

For the distinct fractional functions use the fixed root strata in §1 and the uniform congestion estimate of [intervals](intervals.md). Let \(d=(S-1)_+=O(\epsilon^4)\), \(c_\pm=1/2\pm C\epsilon^2\) the width-ratio bounds, and \(\beta=\log(1/8+O(\epsilon))/\log c_-\) the exponent from deletion §5. By stopping both words at scalar width \(t\) and using a grid of mesh \(t\), at most \(t^{-1-2d-o(1)}\) parent pairs can have a common coordinate. The coefficients of the normalized fractional formulas vary by \(O(t^\beta)\) on each such pair, since its two stopping lengths are at least \(\log t/\log c_-\). By §1 the possible scalar values on each pair, with the root stratum fixed, have covers by boundedly many intervals at mesh \(r=t^\beta\). Thus at most \(r^{-(1+2d)/\beta-o(1)}\) intervals of this mesh cover the scalar projection.

Each such interval meets at most \(r^{-d-o(1)}\) stopped \(x\)-cylinders at width \(r\), again by uniform congestion. Taking \(r=c_-^n\) makes each stopping length at least \(n\), and hence the binary upper box dimension on each fixed stratum is at most
\[
           \frac{-\log c_-}{\log2}
              \left(\frac{1+2d}{\beta}+d\right)
               =\frac13+o_{\epsilon\to0}(1).
\]
No scale-independent constants in the root-stratum bounds are needed. This suffices for the common estimate (DL2). It is a deliberately single-scale argument. The simple/double stratification also permits the sharper repeated stopping estimate in the companion work.

There are countably many word pairs, discrepancy bounds and root strata. The estimates supply **countable covers by sets of the indicated upper box dimensions**, so they give the asserted packing bound. Prefixing a fixed finite word is a similarity in the binary metric. Each forecast, including after prefixing, is Hölder with exponent \(-\log c_+/\log2=1-O(\epsilon^2)\). The resulting factor in the dimension bound is absorbed by decreasing \(\kappa\) and the window size. This proves Theorem DL.

**Sharp qualitative limit.** Universal recovery of the unknown integer is impossible, even for parameters where the scalar map itself is one-to-one. Every periodic history of period \(p\) gives identical data at lags \(m\) and \(m+p\). Periodic histories are dense, so the exceptional current histories form a dense set of full binary upper box dimension despite the packing gap. The same argument gives distinct lag aliases in every finite prefix cylinder for arbitrarily large positive lags. This explains why the countable decomposition in the estimate is substantive.



## 5. Losing order and both signs

The same deterministic bound (DL2) holds for the exceptional histories in [deletion §7](deletion.md) with the **unordered pair of absolute forecast biases**, allowing the unavoidable simultaneous reversal of the whole history. To see this, align the remote sign of the candidate by a global reversal. In the extra preserved-order case the sum of the two fractional maps has positive derivative bounded away from zero for each fixed word pair. In the reversed-order cases the difference between the composed pair and either signed identity has derivative of modulus at least \(1-0.6^2\). Thus every contributing stopped pair restricts each scalar coordinate to intervals of length \(O(t^\beta)\). For the second coordinate in the reversed case use the inner map and its uniform variation on the parent. This gives the count and symbolic lift of §4, with the same uniform exponent.

More precisely the [repeated stopping refinement](deletion.md) improves the binary upper box dimension **per fixed stratum** in all the distinct-map and extra signed cases to
\[
                  2d\,\frac{-\log c_-}{\log2}.
\]
Indeed the number of eligible stopped **pairs** at width \(t^\beta\) is bounded by the number at width \(t\) multiplied by \(C_\eta(t^\beta/t)^{-2(d+\eta)}\), since both coordinates have been confined inside the two parents. Iterating down to arbitrary small widths as in deletion §2 gives at most \(t^{-2d-o(1)}\) pairs at width \(t\). Their prefixes already cover all the histories in question. Use \(t=c_-^n\) as before. If a separate global reversal distinction is needed, histories at a zero reading are covered directly by congestion at that single value. Thus it is only the coincident fractional functions that require the edit-distance and tree arguments.
