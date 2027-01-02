# Reading a history from two scalar forecasts

Let \(\pi(z)\) be the actual next-plus probability for the stationary cosine experiment, \(z\) newest first, and let \(\sigma\) delete the newest sign. Throughout the sufficiently small positive window
\[
                r=1/2+\epsilon^2/2+\rho\epsilon^4,\qquad |\rho|\le1 ,
\]
write \(A(z)=(2\pi(z)-1)/\epsilon^2=v_1(z)\). We study two ordinary readings
\[
                        (\pi(z),\pi(\sigma^m z)).
 \tag{D1}
\]
Only the gap \(m\) is specified. No intervening signs are observed.

**Theorem D.** At every parameter in this window, including **every critical strength**, the following hold.

* At \(m=2\) the pair (D1) determines **every** history. The same holds for all integers \(2\le m\le 4\log_2(1/\epsilon)-C\) with an absolute constant \(C\).
* At \(m=1\) it determines the history almost surely for the stationary sign law. Its ambiguity set in the reading plane has upper box dimension at most \(2(S-1)_+/\Lambda\), where \(P(S\phi)=0\) and \(\Lambda=\inf_z \xi(z)/\phi(z)>1\) in the negative potential convention of [January](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). Here one can use any equivalent representatives with \(\Lambda=4+O(\epsilon^2)\) from the uniform contractions. In particular the bound is \(O(\epsilon^4)\). Some histories are ambiguous at lag one whenever the scalar support is an interval, so the minimal lag for a universal two-reading inverse there is exactly two.
* **Two readings alone suffice even when the positive integer gap is arbitrary and unknown.** Almost surely, simultaneously for every \(m\ge1\), the ordered pair (D1) determines both \(m\) and the whole history, with no competing history or positive integer gap. Sections 4–6 prove this stronger assertion. Section 3 gives a shorter three-reading argument.
* Section 7 removes the time order as well. Even the two **unordered absolute forecast biases** recover the time order, gap, and history modulo simultaneous sign reversal almost surely.

The [earlier finite-horizon result](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md) supplied injectivity from the current forecast together with the response after two **specified** signs. The chronological pair here also recovers the signs that intervened. The almost-sure assertion at lag one removes the extra newest-sign label in [January (C24)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).

## 1. Recovering the missing word and the remote history

Suppose \(z=ux\), \(z'=vy\) with \(|u|=|v|=m\), \(A(x)=A(y)\) and \(A(ux)=A(vy)\). We first exclude \(u\ne v\) in the stated logarithmic range, including \(m=1\).

Remove the common prefix of \(u,v\) by the exact affine restriction to its normalized chart. The remaining length \(l\) is at most \(m\). Suppose the first remaining sign of \(u\) is plus, that of \(v\) minus. In the normalized chart the two child hulls overlap by at most \(C_1\epsilon^4\), by [the uniform inner-endpoint expansion (T2)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md). Hence equality requires that the sum of distances from the respective inner endpoints is at most \(C_1\epsilon^4\). Child width ratios are at least \(c_- =1/2-C_2\epsilon^2\). Each restricted \(l\)-word hull lies inside its first child, so this sum of distances is at least
\[
    c_-^l\big(T_{\bar u}(x)+1-T_{\bar v}(y)\big)
                             \ge c_-^m(1-C_3\epsilon^2).
\]
Here \(\bar u,\bar v\) are the full reversed words. The final inequality uses \(T_\varnothing(x)=T_\varnothing(y)\) and uniform \(O(\epsilon^2)\) proximity of the charts to the binary coordinate, by [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). At \(m\le4\log_2(1/\epsilon)-C\) the lower bound is at least \(2^{C-1}\epsilon^4\) for small strength, a contradiction for sufficiently large fixed \(C\).

**Known continuation of any length at least two.** Once \(u=v\), the pair \(A(x),A(ux)\) determines \(x\) whenever \(|u|\ge2\), with no upper length bound. Here are details of this extension of the two-step calculation. If \(x,y\) share their first sign, [January (D4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) gives separation on each empty-chart fiber by every distinct normalized chart, including \(T_{\bar u}\). The state itself is injective on each first-sign piece by (D3). If the signs differ, use the orientation plus first and write \(v(x)-v(y)=\Delta+h\) as in [January (C25)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Equality of first entries forces \(h_1=O(\epsilon^4)\), \(\|h_{\ge2}\|=O(\epsilon^5)\), with \(\Delta_2=0\), \(\Delta_3=4C_4\epsilon^2+O(\epsilon^4)\), \(C_4>0\), and \(\|\Delta_{\ge4}\|=O(\epsilon^4)\).

By [the projective identity (T5)–(T6)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md), the pullback functional at \(y\) normalized at its first entry has third entry \(\epsilon^2 S(\bar u)/2+O(\epsilon^4)\), second entry \(O(\epsilon)\), and higher norm \(O(\epsilon^3)\). The signed sum \(S(\bar u)\) here is the interaction sum from (T5), unrelated to the pressure root. Its magnitude is bounded below for every word of length at least two: the term for the first two letters has size \(1/8\), while the sum of absolute values of all terms including it is at most \(256/1785<1/4\). The pairing is therefore \(2C_4\epsilon^4 S(\bar u)+O(\epsilon^6)\ne0\). This completes the first part of D. The inverse on the compact image is continuous.

## 2. The size of the ambiguity at lag one

The intervening sign \(s\) is known from the pair by §1. The exact recurrence
\[
   A(sx)= r\frac{v_1(x)+s+s\epsilon v_2(x)/\sqrt2}{1+s\epsilon^2v_1(x)}
\]
identifies the pair with \(P(x)=(v_1(x),v_2(x))\) by a bi-Lipschitz change at fixed positive strength and fixed \(s\). In each newest-sign cylinder \(P\) is injective by [January (D3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). Write \(E_\pm=P([\pm])\). The only possible collisions come from \(E_+\cap E_-\).

**Opposite slopes.** For a nonempty word \(w\) use the scalar width \(W_w\) in a fixed normalized empty chart and second width \(B_w=\exp S_{|w|}\xi\) up to bounded distortion. Then \(P([w])\) lies in a strip
\[
            |v_2-\alpha_w-\beta_w v_1|\le C B_w,\qquad
            c\epsilon\le w_0\beta_w\le C\epsilon .
 \tag{D2}
\]
In fact the [thin-cylinder proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/state-dimension.md) takes the long direction from the derivative of the word on \(e_1\). Normalize at first entry after each step. On vectors \(h\) with \(h_1=1\) and \(h_{\ge2}=O(\epsilon)\), differentiation of
\[
       v'_2=r^4\frac{v_2+s\epsilon(v_1+v_3)/\sqrt2}{1+s\epsilon^2 v_1}
\]
and of the first-coordinate recurrence gives the normalized second entry
\[
                   h'_2=(h_2+s\epsilon/\sqrt2)/8+O(\epsilon^2).
\]
The transverse cone \(h_{\ge2}=O(\epsilon)\) persists by the strict heat gap. Summing uniformly from \(e_1\) gives
\(\beta_w=(\epsilon/\sqrt2)\sum_{j<|w|}8^{-j-1}w_j+O(\epsilon^2)\), proving the sign claim.

Thus two opposite-sign cylinders of scalar width comparable to \(t\) have common planar part of diameter \(O_\epsilon(t^\Lambda)\). Indeed \(B_w\le C W_w^\Lambda\) by the chosen ratio of negative potentials, and the angle of their two strips is bounded below at fixed strength.

**Counting across separated scales.** Set \(d=(S-1)_+\). Stop in scalar width at \(t\), with widths between \(t/3\) and \(t\). Let \(K(t)\) count pairs of such opposite-sign stopped words whose planar sets intersect. The intersection for each pair lies over an interval of length \(O_\epsilon(t^\Lambda)\) by (D2). Stop again at \(t^\Lambda\). Inside either parent the exact affine restriction and [uniform congestion (1)](intervals.md) bound the number of possible children meeting that interval by \(C_{\epsilon,\eta}(t^\Lambda/t)^{-d-\eta}\) for any \(\eta>0\). This bound uses the actual normalized child chart, including at a finite prefix. Covering the test interval by boundedly many stopping-mesh intervals absorbs its constant. Hence
\[
                 K(t^\Lambda)\le C_{\epsilon,\eta}
                    (t^\Lambda/t)^{-2(d+\eta)}K(t).
\]
For any small \(t\) write \(t=t_0^{\Lambda^j}\) with \(t_0\) in a fixed compact subinterval of \((0,1)\) sufficiently close to zero. The initial counts there are bounded. Iterating gives \(K(t)\le t^{-2(d+\eta)-o(1)}\), since \(j=O(\log\log(1/t))\). Each pair contributes a piece of diameter \(O_\epsilon(t^\Lambda)\). Thus
\[
            \overline{\dim}_B(E_+\cap E_-)
                          \le 2(S-1)_+/\Lambda .
 \tag{D3}
\]
The same bound holds in the lag-one reading plane and for the first-coordinate projection of the ambiguity. By [the pressure expansion](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/overlap-law.md), \(P(\phi)=O(\epsilon^4)\), hence \(S-1=O(\epsilon^4)\) by the uniform derivative bound away from zero. The scalar law has exact dimension \(\min(1,h/\chi)\) by [January (D1)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md), tending to one as the window weakens. It assigns zero mass to this projection. Thus the ambiguity is null even without a newest-sign label. The same proof applies to every stationary ergodic input with \(\min(1,h/\chi)>2(S-1)_+/\Lambda\).

If the scalar support is an interval, it contains the symmetry center \(A=0\). For a past \(x\) attaining that center, sign reversal negates its first entry and preserves its second. Thus \(sx\) and \(s(-x)\) give the same two readings for either \(s\). This proves the stated sharp worst-case lag.

## 3. An unknown gap

For a fixed typical remote tail \(x\), all values \(A(ux)\), indexed by finite words \(u\) including the empty word, are pairwise distinct. To see this, for each pair \(u\ne v\) apply the common-run argument in [P4](posterior.md) to the difference \(A(ux)-A(vx)\). After any further common prefix \(w\), the normalized charts indexed by the reversals of \(uw,vw\) are distinct by [the cross-ratio theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). Thus the supremum of the restricted difference is strictly positive. At every successive block of a fixed length \(J\), (P9) therefore excludes one continuation from equality, independently of all later signs. The Gibbs lower bound for that block gives probability zero of perpetual equality. Take a countable union over pairs.

Now the second and third readings recover \(x=\sigma^m z\) almost surely by §2. Test its countable list of finite continuations against the first reading. The unique matching word recovers \(z\) and its length gives \(m\). All these tests and the inverse on each compact newest-sign piece are Borel. By stationarity one full-measure set works for every positive integer gap.

## 4. A projective line attached to each history

To dispense with the third reading it suffices to prove the following assertion for each two nonempty words \(u,v\), possibly of different lengths. For almost every \(x\) there is no \(y\) with
\[
               A(y)=A(x),\qquad A(vy)=A(ux)
 \tag{D4}
\]
unless \(x=y\) and \(u=v\). There is no typicality requirement on \(y\).

Use the unsymmetrized density letters \(N_s=K(1+s\epsilon f)\) acting on the orthonormal basis \(e_0=1,e_1,e_2,\ldots\). The unscaled density is \(e_0+\epsilon v(x)\). The normalized action on two-planes uses \(E=e_0\wedge e_1\), \(J=e_0\wedge e_2\) and
\[
        {\cal F}_s(Z)=\frac{(\wedge^2 N_s)Z}
                        {\langle E,(\wedge^2 N_s)Z\rangle}.
\]
On the affine slice of leading entry one this maps a fixed large \(O(\epsilon)\)-ball about \(E\) into itself and contracts by \(1/8+O(\epsilon)\). At zero strength its derivative is diagonal on \(E^\perp\), with eigenvalue \(1/8\) on \(J\) and norm at most \(1/16\) on the remaining directions. Operator norm perturbation and bounded denominator give these assertions uniformly, including for all derivatives through order two. Denote the limiting normalized plane by \(Z_x={\cal F}_{x_0}(Z_{\sigma x})\). It contains \(e_0+\epsilon v(x)\), since at every finite stage the plane is the span of the word images of \(e_0,e_1\). Equivalently, the graph over the leading two coordinates is obtained continuously from the entries of its normalized two-vector.

Write this plane in its unique basis
\[
             e_0+\epsilon a_x,\quad e_1+b_x,
              \qquad a_x,b_x\perp e_0,e_1 .
\]
Then \(v(x)=a_x+A(x)(e_1+b_x)\). Put \(B(x)=\langle b_x,e_2\rangle=\langle Z_x,J\rangle\). We record the following uniform geometry, including the separation between consecutive size classes. For \(x\ne y\) splitting after \(n\) signs, there are numbers \(D_n(x)>0\), with \(D_0(x)=1\), \(D_{n+1}(x)/D_n(x)=1/8+O(\epsilon)\), such that
\[
 \begin{split}
  &\operatorname{sign}(B(x)-B(y))=x_n,\qquad
   |B(x)-B(y)|=\frac{2\epsilon}{8\sqrt2}D_n(x)
                         (1+\eta_{xy}),\quad
           |\eta_{xy}|\le 1/7+C\epsilon,\\
  &\|b_x\|+\|a_x\|=O(\epsilon),\qquad
   \|(b_x-b_y)_{\ge3}\|+\epsilon\|a_x-a_y\|
                         \le C\epsilon|B(x)-B(y)|.
 \end{split}                                                    \tag{D5}
\]

**Proof of (D5).** At first order only the \(J\)-coordinate is forced, by the \(1\)-to-\(2\) entry of \(N_s\), giving
\[
       Z_x=E+\frac{\epsilon}{8\sqrt2}
                     \sum_{j\ge0}8^{-j}x_j J+O(\epsilon^2).
\]
The uniform remainder follows by contraction. This gives the split-at-zero estimates, since the remaining series after its first term has absolute sum at most \(1/7\) in the normalized difference. The \(e_1\wedge e_j\) entries of \(Z_x\) are \(-\epsilon(a_x)_j\), and the \(e_0\wedge e_j\) entries are \((b_x)_j\).

For the propagation, the cone of vectors \(J+h\) with \(h\perp E,J\), \(\|h\|\le C\epsilon\), is preserved after applying \(D{\cal F}_s\) and normalizing at the \(J\)-entry, for a sufficiently large fixed \(C\). This normalized direction map contracts by \(1/2+O(\epsilon)\), by the two derivative bounds above. Thus along each \(x\) there is a limiting normalized direction \(H_x=J+O(\epsilon)\) obeying the derivative recursion with positive one-step factor \(\rho_x=1/8+O(\epsilon)\). Set \(D_n(x)=\prod_{j<n}\rho_{\sigma^j x}\).

For two input planes the exact projective secant equals the derivative at the first plane applied to their difference times the ratio of the first and second normalizers. This ratio is positive and \(1+O(\|\Delta Z\|)\). After \(i\) common maps applied from the split, \(\|\Delta Z\|\le C\epsilon (0.14)^i\), and the normalized secant direction differs from its limiting one by at most \(C\epsilon(0.6)^i\). The leading multipliers therefore differ from the corresponding \(\rho\)'s by relative errors \(O(\epsilon(0.6)^i)\), including the normalizer ratio. Their product is within \(1+O(\epsilon)\) of \(D_n(x)\) uniformly in length. This proves the first line and propagates the transverse cone estimate, proving (D5).

## 5. The two possible kinds of intersection

For each nonempty word \(u\), let \(\mathcal M_{u,x}(t)\) be the first coordinate after applying \(F_u\) to the starting state \(a_x+t(e_1+b_x)\). It is a fractional linear function of \(t\) with
\[
                   \mathcal M_{u,x}(A(x))=A(ux).
\]
Use a fixed bounded \(t\)-interval containing all first coordinates and zero in its interior. Denominators can be normalized to be one at zero and are bounded away from zero there and throughout this interval.

We need two properties. First, on any prefix of length \(n\), the sup variation of \(\mathcal M_{u,x}\) in \(x\) is \(O_\epsilon((0.14)^n)\) by (D5) and smooth dependence on the plane. Second, for \(K_u(x)=\mathcal M'_{u,x}(0)\) and fixed nonzero constants \(c_u\),
\[
       K_u(x)-K_u(y)
           =c_u (B(x)-B(y))(1+O(\epsilon)).
 \tag{D6}
\]
The relative error in (D6) is uniform in the length of \(u\).

To verify this, use [the fractional formula in January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) at starting state zero, before normalizing endpoints. The scalar map on a starting vector \(w\) has the form
\[
       A(F_u w)=A(F_u0)+\tau_u\,
                   \frac{\langle e_1+l,w\rangle}{1+d(w)} ,
\]
where \(\tau_u>0\), \(l_1=0\), \(|l_2|\asymp\epsilon\), \(\|l_{\ge3}\|=O(\epsilon^2)\), \(d\) is linear with \(\|d\|=O(\epsilon^2)\). The lower bound on \(|l_2|\) holds for every nonempty word by the first term dominance in (T5). Differentiating on the line gives
\[
  \frac{K_u(x)}{\tau_u}=
       \frac{1+l(b_x)}{1+d(a_x)}
       -\frac{l(a_x)d(e_1+b_x)}{(1+d(a_x))^2}.
\]
By (D5) the variation of all terms except \(l_2 B(x)\) after removing the constant is \(O(\epsilon^2)|B(x)-B(y)|\). Thus \(c_u=\tau_u l_2\) works. The same formulas justify uniform sup continuity on the chosen interval.

**Distinct fractional maps.** Consider the solutions of (D4) where \(\mathcal M_{u,x}\ne\mathcal M_{v,y}\). Clearing the normalized denominators of their difference gives a nonzero polynomial of degree at most two. Exhaust these pairs by subsets where the maximum absolute coefficient is at least \(1/j\), \(j\) fixed.

Stop both histories in common scalar width at \(t\). In these two cylinders the sup variations of the maps are \(O_\epsilon(t^\beta)\) for some \(\beta>2\) arbitrarily close to three from below in the weak window. Indeed the normalized plane contracts by at most \(b_0=1/8+O(\epsilon)\) and width ratios are at least \(c_-=1/2-O(\epsilon^2)\). Take \(\beta=\log b_0/\log c_-\). The number of pairs of cylinders that can meet at equal first coordinate is at most \(t^{-1-2d-o(1)}\) by [uniform congestion](intervals.md) over a grid of \(O(1/t)\) cells, where \(d=(S-1)_+\).

For each contributing pair fix one representative solution from the exhausted subset. The common scalar coordinates of all solutions in that pair belong to the \(O_\epsilon(t^\beta)\) sublevel of the absolute value of the representative polynomial. On the fixed interval this set is covered by a bounded number of intervals of length \(O_{j,\epsilon}(t^{\beta/2})\). Indeed it has boundedly many components, and interpolation at the two ends and midpoint of a component of length \(s\) bounds the coefficient norm by \(C_\epsilon t^\beta/s^2\). Hence the common scalar set has Hausdorff dimension at most
\[
                          2(1+2d)/\beta <1
\]
uniformly separated from one in a sufficiently weak window. The stationary scalar dimension tends to one. This excludes such collisions for almost all \(x\), after the countable exhaustion.

**Sharper estimate.** In fact the scalar set in this distinct-map case has Hausdorff dimension at most \(2d/\beta\). To see this, exhaust the simple roots of the cleared polynomial by the condition that the first derivative at the root has magnitude at least \(1/j\). Exhaust the double roots by the analogous lower bound for the second derivative. The normalized fractional coefficients, hence the polynomial coefficients, vary by \(O_\epsilon(t^\beta)\) on the cylinder pair, by the same smooth formulas used above. For simple roots the first derivative of the representative is bounded below in magnitude by \(1/(2j)\) throughout the common cylinder interval at small \(t\). At each other solution coordinate in the pair the representative polynomial is \(O_\epsilon(t^\beta)\). Thus the common coordinates in this stratum lie in an interval of length \(O_{j,\epsilon}(t^\beta)\). For double roots apply the same argument to the polynomial derivative, which vanishes at each corresponding root of its own polynomial. As in §2, descend to width \(t^\beta\) within each parent, use uniform congestion on both sides, and iterate. Countable stability gives the sharper estimate.

## 6. Coincident fractional maps force synchronized symbol tails

It remains to exclude (D4) on a positive-measure set when \(\mathcal M_{u,x}=\mathcal M_{v,y}\) as functions. This entails
\[
                              K_u(x)=K_v(y).
\]
Both functions are strictly monotone in the lexicographic order by (D5)–(D6), with orientation the sign of \(c_u,c_v\). Thus each \(x\) in the projected solution set has a unique corresponding \(y\), and the correspondence has the fixed orientation \(\omega=\operatorname{sign}(c_uc_v)\). The full equality set including the trivial solutions is compact. If needed restrict to a compact subset excluding the trivial solutions by requiring a fixed finite discrepancy.

Suppose such a nontrivial projected set \(E\) has positive \(\nu\)-mass. Fix a cylinder density point \(x\in E\) and write \(y\) for its partner. At every sufficiently large \(n\), the sibling of the sampled length-\((n+1)\) cylinder inside the sampled length-\(n\) cylinder meets \(E\), by the positive conditional lower bound on each child. Choose \(x^{(n)}\) there, with partner \(y^{(n)}\), and put \(m(n)=|y\wedge y^{(n)}|\).

By (D5)–(D6), successive distances
\[
        |K_u(x)-K_u(x^{(n)})|
\]
have ratio, next divided by previous, strictly between \(1/16\) and \(1/4\). Indeed each distance is a fixed factor times \(D_n(x)\) times a factor in \([0.8,1.2]\), and the one-step ratios of \(D_n\) lie in \([0.11,0.14]\) for sufficiently weak strength. The distances are identical for the paired points using \(K_v\). In that system a nonincreasing split index would give ratio at least \(0.8/1.2\), and an index increase of at least two gives ratio at most \(1.2(0.14)^2/0.8<1/16\). Necessarily
\[
              m(n+1)=m(n)+1,\qquad y_{m(n)}=\omega x_n .
\]
The sign identity follows from the orientation at the first differing symbol. Hence the paired histories have identical or sign-reflected tails after a fixed index shift. No measure preservation for the correspondence was assumed.

Almost surely the first-coordinate equality in (D4) excludes all these alternatives except \(x=y\). For identical tails this is the countable comparison of finite prefixes in §3, applied at every shift. For reflected tails one must exclude \(A(a z)=A(b(-z))\) for fixed words \(a,b\). On every further common cylinder of \(z\), the difference has endpoint change equal to the **sum** of the two positive restricted widths. Its maximum absolute value is at least half that sum, and its oscillation on each further \(J\)-cylinder is at most the sum times \((2/3)^J\). Thus one fixed-depth continuation is forbidden at every stage, giving probability zero by the same argument as in §3. With \(x=y\), §3 again forces \(u=v\) almost surely. This contradicts the positive mass of the nontrivial set.

We have proved (D4) is trivial almost surely in \(x\) for every fixed pair of nonempty words. Take the countable intersection and its preimages under all shifts. This gives the asserted simultaneous unknown-gap conclusion. Measurability follows, for example, by testing compact images of each candidate word and each finite tail prefix for the two readings. Uniqueness determines the sole surviving word and all symbols of its tail.

## 7. Unordered observations and absolute biases

The time order is redundant almost surely. In fact the data can be reduced to the unordered pair
\[
                  \big\{|2\pi(z)-1|,\ |2\pi(\sigma^m z)-1|\big\}.
\]
The remaining ambiguity is precisely global sign reversal. It cannot be removed from these data, since \(A(-z)=-A(z)\). We take the same full-measure quantifier over all positive gaps as above.

For the proof, every nonempty-word map \(\mathcal M_{u,x}\) has positive derivative bounded above by an absolute constant less than one on a common compact interval such as \([-2,2]\), which all these maps send into itself for sufficiently small strength. Indeed on the line in §5 the input state has first coordinate \(t\) and transverse norm \(O(\epsilon)\). Each step has first coordinate \(r(t+s)+O(\epsilon^2)\) and transverse norm \(O(\epsilon)\), with a common invariant bound by the heat gap. The normalized derivative has transverse norm \(O(\epsilon)\) by the cone used in §2 and the leading multiplier is \(r+O(\epsilon^2)\). Thus one may use \(0.6^{|u|}\) for the derivative upper bound and \(0.4^{|u|}\) for the lower bound.

Fix nonempty words \(u,v\). In a proposed match of absolute readings use the global reversal on the competitor if needed so that its remote coordinate has a specified sign. For preserved time order this reduces to
\[
       A(y)=A(x),\qquad A(vy)=\pm A(ux).
\]
The positive case was proved already. In the negative case the sum of the two representative fractional maps is strictly increasing with derivative bounded below for these fixed words. The argument of §5 now confines each representative collision pair to an interval of length \(O_{u,v,\epsilon}(t^\beta)\), by the mean value theorem. The scalar dimension bound improves to \((1+2d)/\beta\).

For reversed time order one must exclude
\[
        A(y)=A(ux),\qquad A(vy)=\pm A(x).
\]
Stop \(x,y\) at scalar width \(t\) as before. The number of stopped pairs that can satisfy the first equation is at most \(O_{u,\epsilon}(t^{-1-2d-o(1)})\). Indeed there are at most \(t^{-1-d-o(1)}\) choices of the first word by congestion, and applying the fixed outer word \(u\) to its states gives a scalar interval of length \(O_{u,\epsilon}(t)\) by the thin-cylinder estimate. Congestion counts the second words. For each pair the representative map
\[
                  s\longmapsto\mathcal M_{v,y}(\mathcal M_{u,x}(s))\mp s
\]
has derivative of fixed sign with magnitude at least \(1-0.6^2\). Its value at the first coordinate of any solution in the pair is \(O_{u,v,\epsilon}(t^\beta)\), by the sup approximation of §5 and the derivative bound on the outer map. The same dimension bound excludes reversed matches almost surely. It excludes equal absolute readings as a special case. The countable intersection argument finishes the proof. Retaining signed values also removes the global reversal, since the scalar has no atom at zero.

Both sign-mismatched and reversed cases also admit the sharper \(2d/\beta\) bound by the iterative argument of §5. In the reversed case the second coordinate is confined to an interval of length \(O_{u,v,\epsilon}(t^\beta)\) by the first matching equation and the variation bound on the inner fractional map.

## 8. An exact arcsine law from two readings at every critical strength

Now impose \(h=\chi\) and use the stationary sign law. Write \(\theta=\chi/\chi_2\in(0,1)\), and denote by \(v_*>0\) the asymptotic standard deviation of \(U=\psi-\phi\). Quantize both actual forecasts at mesh \(\delta_N=e^{-\chi N}\), allowing arbitrary fixed translations of the grids. The task is to recover the \(k\) newest signs of the later history \(z\).

**Theorem D2.** For every fixed positive integer gap, every fixed small critical strength and \(k/N\to a\ge0\), the limiting optimal probability of exact recovery is
\[
 \boxed{\quad
      \begin{cases}
        1,& 0\le a\le\theta,\\[1mm]
        \displaystyle\frac2\pi\arccos\sqrt{\frac{a-\theta}{1-\theta}},
                         &\theta<a<1,\\[2mm]
        0,& a\ge1 .
      \end{cases} \quad}
 \tag{D7}
\]
One sequence of decoders can attain these limits while also recovering the gap and time order, without being told either one. This is simultaneous pointwise optimality for every fixed gap, with no uniformity in a growing gap. For unordered absolute biases at the same mesh the profile holds for word recovery modulo global sign. For ordered signed observations at fixed gap and \(0\le a<1\), the conditional entropy is
\[
   v_*\sqrt{\frac{2N}{\pi}}\,
      \left(\sqrt{1-\theta}-\sqrt{1-\max(\theta,a)}\right)
                    +o(\sqrt N).
 \tag{D8}
\]
The plateau is an effect of the second contraction exponent. The two readings identify the slow information in the state as well as the positions at the faster transverse scale. This changes the effective starting depth in the arcsine law.

### 8.1. From the reading plane to the two widths

Fix a nonempty intervening word \(u\) of the given length and the first symbol of \(x=\sigma^{|u|}z\). Give both to the decoder temporarily. Write \(Z_j=x|_j\). The tail law \(\mu\) is uniformly comparable on this symbol cylinder to \(\nu\) restricted there. For \(x,x'\) with this symbol and split depth \(l\ge1\),
\[
  \|(\pi(x),\pi(ux))-(\pi(x'),\pi(ux'))\|
       \asymp_{u,\epsilon} \|v(x)-v(x')\|
       \asymp_\epsilon |T_p(x)-T_p(x')|+B_{Z_l}
 \tag{D9}
\]
for every normalized chart \(p\).

The last comparison is [January (D3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). For the first use the corrected output \(G_{\bar u}=(e_1+l')/(1+\beta')\) in functional notation from that paper. The output change from \(A(ux)\) is bi-Lipschitz at fixed \(u,\epsilon\). In comparison with the empty chart, \(|l'_2|\asymp\epsilon\), \(\|l'_{\ge3}\|\le 2\epsilon|l'_2|\), \(\|\beta'\|=O(\epsilon^3)\). For \(H=v(x)-v(x')\) we have \(\epsilon\|H_{\ge3}\|\le\|P_2H\|/4\) by [January (C25)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Subtract the two fractional values. Bounding the contribution of the higher entries after division by \(|l'_2|\) gives
\[
      |H_2|\le C_\epsilon (|\Delta G_{\bar u}|+|H_1|)
                       +(1/2+O(\epsilon))\|P_2H\|.
\]
This yields the lower comparison for small strength. The reverse is Lipschitz continuity.

Let \(J\) and \(\tau\) be the first positive depths where \(B_{Z_j}=\exp S_j\xi(x)\) and \(W_j=\exp S_j\phi(x)\) respectively are at most \(\delta_N\). The notation here fixes the actual sample as the continuation. Bounded distortion allows this convention inside every cylinder. Both depths are \(O(N)\), \(J<\tau\) for large \(N\), and \(J/N\to\theta,\ \tau/N\to1\) almost surely. Define \(M(k)\) as the \(\mu\)-mass in the sampled two-dimensional grid cell and the sampled prefix \(Z_k\), allowing \(k=0\). Put \(R_j=S_j U(x)\).

At every fixed strength, except on events of probability \(O(N^{-4})\), uniformly for \(0\le k\le\tau\),
\[
    \log\frac{M(k)}{\delta_N}
                 = \max_{\max(k,J)\le l\le\tau}R_l+O(\log N).
 \tag{D10}
\]
For some fixed integer \(C_5\), \(M(0)=M(k)\) when \(k\le J-C_5\). For \(J-C_5<k\le\tau\),
\[
   M(0)-M(k)
      \le \delta_N N^{C_6}
                     \exp\!\left(\max_{J-C_5\le l<k}R_l\right).
 \tag{D11}
\]

For the upper estimates, (D9) forces every point of the same cell with a different code to split at depth \(l\ge J-C_5\), since \(B_{Z_l}\lesssim\delta_N\) and \(\xi\) is uniformly negative. The same comparison places its \(T_p\) value within \(C_{u,\epsilon}\delta_N\) of the sampled value **for every chart \(p\)**. Couple \(x\) to a stationary history \(p\). For each \(l=O(N)\), under the stationary joint sample the expected \(\nu\)-mass of codes splitting there and passing this latter scalar test, divided inside the expectation by \(\delta_N e^{R_l}\), is \(O(N)\). Indeed divide the target radius by the chart width of the prefix. Group this width in \(O(N)\) dyadic bins. In each bin use the upper endpoint for the width factor in \(\nu[Z_l]\asymp W_l e^{R_l}\), the lower endpoint in the radius denominator, and discard the bin condition. Apply [the averaged sibling estimate (B10)](bridges.md) in the shifted chart, with both future laws bounded by fixed multiples of \(\nu\). This is the stationary comparison of [arcsine §1](arcsine.md), now valid from the **actual** second-width stopping time instead of a strict deterministic margin. The comparison persists under the bounded input change to \(\mu\). A union bound and Markov's inequality give a polynomial majorant at all \(O(N)\) split depths with the stated exception probability. The remaining code mass in \(Z_\tau\) is \(O(\delta_N e^{R_\tau})\). The finite shift by \(C_5\) in the maximum changes its log cost by \(O(1)\), giving (D11) and the upper half of (D10).

For the lower half, whenever \(J\le l\le\tau\) the cylinder \(Z_l\) meets at most \(C(1+W_l/\delta_N)\) cells. This is the thin-cylinder estimate, or follows by subdividing the first-coordinate range into \(\delta_N\)-intervals and using (D9) with \(B_{Z_l}\le\delta_N\). Bounded distortion allows the count with any reference continuation and fixed multiplicative slack. Within each word, except on relative mass \(N^{-7}\), the sampled cell has relative mass at least \(N^{-7}\) divided by the number of cells. Sum over depths and maximize the resulting lower bound on descendants of \(Z_k\) to obtain (D10).

### 8.2. Decoding, entropy and unknown labels

When \(k/N\to a<1\), the sample posterior of its \(k\)-prefix in the remote tail, conditional on the two temporary labels, is \(M(k)/M(0)\). Asking instead for the \(k\) newest signs in the later history only changes the number of unknown signs by a fixed amount. By the [joint functional central limit theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), \(R_{\lfloor Ns\rfloor}/\sqrt N\) converges to \(X(s)=v_* B(s)\) for standard Brownian motion \(B\). This limit persists on every fixed positive-probability restriction and under bounded changes of input, by the localization argument in January §8 there.

For \(\theta<a<1\), when the maximum on \([\theta,1]\) occurs after \(a\), (D10)–(D11) make the sampled posterior tend to one in the limiting event comparison. If the maximum occurs before \(a\), (D10) makes it tend to zero. Formally separate the two maxima by \(\eta\sqrt N\) first and then let \(\eta\downarrow0\), using almost sure uniqueness of the Brownian maximum. For \(a<\theta\) the observations force the requested prefix with high probability, and the boundary values \(a=\theta,1\) follow by monotonicity, as does \(a>1\). The largest posterior entry is at least the posterior vector's squared Euclidean norm. Conversely the probability of a correct guess on entries of posterior at most \(\eta\) is at most \(\eta\). Hence the optimal success limit is the probability of the later maximum. Reversal of the initial Brownian segment at \(a\) gives the comparison \(\sqrt{a-\theta}|G_1|<\sqrt{1-a}|G_2|\) for independent standard normals. This proves (D7).

For entropy, the sampled posterior loss divided by \(\sqrt N\) has the limit
\[
             \max_{\theta\le s\le1} X(s)
                -\max_{\max(\theta,a)\le s\le1} X(s).
\]
The expectations converge by the martingale maximal second-moment bound and the polynomially small exception in (D10). Indeed the event \(\tau<k\) is exponentially unlikely for fixed \(a<1\) by concentration of the Hölder width sum, and the posterior log loss has second moment \(O(N^2)\) by the elementary tail bound \(2^k e^{-t}\) at threshold \(t\). Brownian reflection gives (D8). The finite labels change conditional entropy by at most their constant entropy.

Finally, invert the finite labels from the grid data. For the actual gap \(m\), every competing gap at most \(m\) and each fixed competing finite word or newest-sign label has compact image. At a typical sample §6 excludes all such incorrect matches exactly. Their distances are therefore positive, so the least compatible gap and the correct labels are eventually identified. This holds also for unordered absolute observations by §7, imposing the convention that the newer history starts with plus to choose one representative of a reflection pair. Include the order and signs of the biases of this representative among the finite labels. Ties or zeros have probability zero. Closed cells may be used for compatibility tests. Thus the decoder need not be told the gap or the order. It uses the least compatible gap and labels, then the corresponding conditional optimal decoder, with any default on unresolved labels.

For clarity, the same posterior limits apply after conditioning on the signs and order needed to unfold an absolute cell. On each such fixed event the cell is an affine reflection, rescaling and permutation of the original rectangular observation, with mesh a fixed multiple of \(\delta_N\). Use (D10)–(D11) for the corresponding grid on the full symbol cylinder. Its conditional probability of the fixed event tends to one on that event, since the exact ordered pair identifies the history almost surely. This last assertion needs no nesting of grids: approximate the recovered indicator in \(L^1\) by a continuous function of the exact readings and use the shrinking cell diameter. Restricting the posterior to the event therefore changes its probabilities by \(o_{\Pr}(1)\) there. The Brownian localization above preserves the success comparison. This proves that the stated universal decoder attains (D7). Giving the labels for free bounds every other decoder from above by the same limit.

The conclusion uses one additional scalar reading. It does not assert the same formula for a single empty-chart forecast. In particular the proof of (D11) relies on two-coordinate separation up to depth \(J-C_5\), which is precisely the obstacle for the first reading alone.
