# A placement bound at every finite iterated logarithm

**Verdict.** [PW](power.md) passes, including the annular version used by S, the two local-lemma applications and the conditional rounding. Theorem PWA below removes the extra power \(n\) in the sufficient threshold on the third logarithm. In fact one obtains the same pattern at every fixed finite depth. This does not decide whether a bare denominator \((\log r)^{n+1}\) suffices.

## 1. Checks of PW

The implicit constants in this audit are independent of the finite subset used in the placement construction. Empty nets are simply omitted. I use the ambient metric even if the finite subset is disconnected.

* In PW2, \(8^J\asymp (\log\log s)^p\) since \(8^{\log\log(3L)/\log(1/\theta)}=(\log(3L))^p\). The radius \(H\) absorbs \(s\log s\), leaving the summable cap loss with \(q=C-n(2+\eta+p)\). If every deficit test fails then \(m_J<(3L)^{\theta^J}\le e\). The cutoff at three is sufficient.
* The relevant centers in the comparison of two partition events can be up to \(9.6a_i\) apart. For centers at that distance from one center, a union of their disjoint \(a_i\)-balls fits inside a \(20a_{J+1}\)-ball about **each** center in the union, since \(a_{J+1}\ge8a_i\). Thus the volume-ratio estimate using the threshold \(j\) is valid. At the last threshold the cap \(l\le3L\) suffices even when the ratio in the uncapped formula is larger.
* The margin probability calculation remains valid with the fixed competing floor \(-2.3\). A center within \(2.15a\) ensures some score is above the floor even before conditioning on the truncation. For a fixed potential winner the exponential tail after increasing the required score by \(1/(256b)\) is at least \(e^{-1}\) times the original probability. After summing over winners, subtract the probability of any truncation violation in the relevant finite list and then condition. The dependency degree used to enforce PW4 is for the entire event at one center, including every monitored prefix of partitions.
* In PW5 the first successful threshold of height at least \(1/2\) supplies a retained weight at least \(1/2\). After a height-one success, every later contribution vanishes. This is why the random count for the preceding prefix controls the actual support of each later seed. The maximum of functions with the same Lipschitz bound, even when taken over every prefix, keeps that bound. The unconditional distribution transform remains fixed after partial rounding. The independence used for the conditional expectations concerns the fresh displacement seeds only.
* The residual estimate PW8 uses thresholds that may be active at different nearby vertices. If the ball around \(x\) is large, any threshold active at a neighbor \(x'\in B(x,H/4)\) admits a dense \(y\) at distance at most \(H/20\) from \(x'\). Its selected net center is within \(2a+H/20\) of \(x'\) and \(2.3a\) of \(x\). Counting all the possible classes gives PW8. In the rounding stage each batch controls the increment of the conditional **expectation**, with the [AP3](../dcet2/audit_placement.md) coefficient norm bound on both sides of the expectation. Thus there is no factor for the number of tested spatial grid points.
* In the second local lemma the power in the exponential tail is \(\delta_s^2 R^n s^3/V_*\asymp s^2 Q^{q-2-2\eta}/L\), larger than the \(O(s)\) logarithm of the dependency bound. The sum of the Lipschitz costs in the block \(2^h\le s<2^{h+1}\) is \(O((1+\log\log h)/(h(\log h)^{1+\eta}))\). This uses telescoping only in the fixed ambient finite subset, as justified by the height buffer. The low part of the anchoring does not need a bound on graph volumes around low vertices.

## 2. Improvement and parameters

Use the iterated logarithms \(\ell_j\) of PW. Fix an integer \(a\ge1\), an exponent \(C>n+1\), and write
\[
       \Psi(r)=
       \frac{r^n}
        {\big(\prod_{j=1}^a\ell_j(r)\big)^{n+1}\ell_{a+1}(r)^C}.
                                                               \tag{PWA1}
\]
**Theorem PWA.** Both ordinary and anchored placement in PW hold for \(\Psi\). The result applies as a sufficient threshold in [S](../dcet2/lead_spectral.md) and [AM](../dcet2/audit_multiplicity.md) under their other hypotheses. The anchored assumptions are the high-ball and dyadic-annulus hypotheses of PW with \(\Psi\) in place of the profile there.

The change is to use two successive random maxima. A larger margin makes the first maximum cheap in Lipschitz norm. With polynomially many attempts, it fails on only an exponentially small fraction of the vertices near each center. The second maximum therefore costs little in simultaneous rounding, even with exponentially many classes of disjoint centers. A modified deficit recursion then makes the loss in radii smaller than every fixed power of any prescribed iterated logarithm.

For the proof take \(R=2^s,\ r=R/2\), \(L=\log s\), and
\[
  F_s=s\prod_{j=1}^{a-1}\ell_j(s),\qquad Z_s=\ell_a(s),\qquad
  H=R F_s Z_s^{1+\eta},\qquad
  \delta_s=(F_s Z_s^{1+\eta})^{-1}.
\]
The empty product is one. Fix \(\eta>0\) so small that \(q=C-n(1+2\eta)>1+2\eta\). Take
\[
 J=\left\lceil\eta\log_8 Z_s\right\rceil,\qquad
 a_i=8^i H\ (0\le i\le J+1),\qquad
 M_s=K H Z_s^\eta,\qquad V_*=\frac{C_0 R^n}{F_s Z_s^q}.
                                                               \tag{PWA2}
\]
Choose \(K\) large with \(20a_{J+1}\le M_s/(4A)\) for the constant \(A\) of the anchored hypotheses. As in PW use \(Y_s=\{x\in Y:m(x)\ge M_s/4\}\) and count its balls by \(V_x\). Without anchors take \(Y_s=Y\). Since \(\prod_{j\le a}\ell_j(M_s)\asymp F_s\) and \(\ell_{a+1}(M_s)\asymp Z_s\),
\[
                  V_x(20a_{J+1})\le V_*,
                         \qquad \Psi(M_{s-1})\le V_* .
                                                               \tag{PWA3}
\]
All statements concern sufficiently large \(s\), with the bottom cutoff allowed to depend on the fixed depth \(a\) and other constants.

Use the same dense set, volume ratios \(\Lambda\), dyadic thresholds \(j\), sets \(E_j\) and collars as PW. Write \(m_i=\log(V_*/V_x(a_i))\). For every dense \(x\) choose the first \(i\le J\) for which either \(m_i\le M_0\) or
\[
                        m_{i+1}\ge P\log(2+m_i),
                                                               \tag{PWA4}
\]
where \(P\) is a sufficiently large fixed constant to be set below and \(M_0\) is still larger. Such an index exists. Initially \(m_0\le3\log s\). If every preceding test fails, after \(a-1\) iterations the deficit is bounded by a fixed multiple of \(Z_s\), and after \(a\) it is bounded by \(C_{a,P}\log(2+Z_s)\). This follows by taking logarithms successively. Choose \(M_0\) with \(P\log(2+x)\le x/2\) for \(x\ge M_0\). From that stage at most \(O_{a,P}(1+\log\log(2+Z_s))\) further failures are possible, fewer than the available \(J-a\) for large \(s\). Setting \(l=\lfloor m_i\rfloor\) gives
\[
            V_x(a_i)\ge V_* e^{-l-1},\qquad
            V_x(8a_i)\le B_l=C_P V_*(2+l)^{-P}.
                                                               \tag{PWA5}
\]
At each threshold \(j\) form the same nets as PW on dense members of the classes \((i,l)\) inside \(E_j\). Put \(b=1+\min(j,l+1)\). The net-size bounds of PW through radius \(9.6a_i\) use only the first estimate in (PWA5) and the old ratios, so remain valid.

We will also use a bound on the number of **different classes** at one radius \(a_i\) and one threshold \(j\) that can have a center within \(2.4a_i\) of a given point. This number is \(O(1+j)\). At the final threshold it follows from \(l\le3L\). Otherwise if \(z,z'\) are such centers, their distance is at most \(4.8a_i\), and \(B(z',a_i)\subseteq B(z,20a_{J+1})\). The ratio at \(z\) implies \(V_z(a_i)\ge e^{-j}V_{z'}(a_i)\), and similarly in reverse. The integer deficits thus differ by at most \(j+1\). No relation between the sizes of disjoint nets of different classes is required.

## 3. Wider margins and two random maxima

For each fixed \((j,i,l)\) use the truncated scores of PW Section 2 with rate \(256b\) and margin \(t_z\) there. For the first collection of partitions replace the old weight by
\[
              \theta_z=\min\{1,\,256b\,t_z/\log(2+b)\}.
\]
It is supported in the \(2.4a_i\)-ball, at most one center is active per partition, and the slope bound is \(512b/(a_i\log(2+b))\). At a point within \(2.15a_i\) of this net its probability of a height-one success is at least \(c/(2+b)\) for an absolute \(c>0\). Indeed the exponential comparison before truncation costs exactly the factor \(1/(2+b)\) as a lower bound, and the truncation violation costs at most \(e^{-14b}\).

Use \(h(b)=\lceil C_1(2+b)^2\rceil\) independent partitions for this net. The probability of no success is at most \(\exp[-cC_1(2+b)]\). For every center \(z\) the expected number of such failures in \(B(z,2.15a_i)\) is at most \(B_l\exp[-c C_1(2+b)]\). By Markov's inequality and the symmetric local lemma this count can simultaneously be kept below
\[
                              B_l e^{-10b}                       \tag{PWA6}
\]
at every center. Indeed the random seeds affecting one count are within \(4.8a_i\) of its center, hence the dependency degree is at most \(e^{2b}\), and \(C_1\) can be fixed sufficiently large. Fix the partitions separately for each net. Their scores play no further probabilistic role.

Here are details of the random displacement at a fixed threshold \(j\). Use independent fresh seeds in the two collections below. The following maximum-field convention makes the truncations explicit. A variable uniform on \([0,1]\) enters with offset \(-3\). Each active center entry \(z\) of weight \(\theta_z\in[0,1]\) contributes
\[
                       T_z-(A_z+4)(1-\theta_z)
\]
where \(T_z\) is an independent rate-one exponential truncated to \([0,A_z]\). Entries of weight zero never affect the maximum and may be omitted. An entry of weight one dominates the offset uniform. If at each point \(\sum_{\theta_z>0}(e^{A_z}-1)^{-1}\le1\), the maximum has continuous distribution function of Lipschitz constant at most three by the product rule of RP1. Evaluate this deterministic distribution function at the maximum. The resulting variable is uniform with pathwise difference bounded by six times any deterministic coupling bound on the differences of the untransformed maxima. This remains true when the offset uniform itself is a function of independent earlier randomness, integrated in the original marginal law. Distribution functions are never recomputed while rounding.

First construct a **secondary** field. As the offset uniform use the independent residual field of [RP1](../dcet2/recognition_placement.md) at radius \(H/16\). At each center of every net of threshold \(j\) use a weight one within \(2.1a_i\), zero from \(2.15a_i\) on, affine in between. Choose
\[
                    A_z=C_2\big(j+\log(i+2)\big)
\]
with \(C_2\) sufficiently large. For each \(i\) at most \(C(1+j)e^{2(j+1)}\) positive entries occur at a point, by the two net bounds. Hence the summability test for the truncations holds, uniformly in \(j\). Since \(a_i=8^i H\), the center terms have slopes at most \(Cj/H\). The additional residual slope is bounded by \(C(\lambda_{H/16}(x)+\lambda_{H/16}(y))/H\) in the notation of PW.

Now construct the **primary** field with this secondary uniform as offset uniform. Use all the first collection's partitions, with the above wider-margin weights. Set
\[
                    A_z=C_3\big(\log(j+2)+\log(i+2)\big).
\]
At radius \(a_i\) at most \(C(1+j)^3\) weights are positive at one site over all classes and partitions, since \(h(b)\le C(1+j)^2\) and there are \(O(1+j)\) classes there. Thus the summability test holds. These terms also have slopes \(\le C j/H\), because
\[
         \frac{b}{\log(2+b)}
            \frac{\log(j+2)+\log(i+2)}{8^i}
                      \le Cj\qquad(1\le b\le j+1).
\]
At a height-one success of any primary partition, the secondary field has no effect. This is the reason for using the primary maximum last.

As in PW, combine the resulting threshold fields by successive differences of the collars of \(E_j\), use the distribution transform once more and take \(n\) independent copies of all new random variables with the deterministic partitions held fixed. The vector \(U\) has uniform cube marginals and satisfies the improved slope estimate
\[
 \|RU(x)-RU(y)\|_\infty\le C\frac{R}{H}\big(
       \Lambda(x)+\Lambda(y)+\lambda_{H/16}(x)+\lambda_{H/16}(y)\big)d(x,y).
                                                               \tag{PWA7}
\]
The residual field of an active threshold cannot affect a vertex within \(2.1a_i\) of any of that threshold's net centers, because a secondary weight equals one there. If \(V_x(H/4)\ge V_*/s^3\), every vertex \(x'\) of this ball has, for each active threshold, a point \(y\in E_j\) within \(H/20\), which must be dense because \(B(x,H/4)\subseteq B(y,H)\). Its net center lies within \(2a_i+H/20\) of \(x'\). Hence no residual can affect any vertex in this ball. This proves the analogue of PW8 with constant one.

## 4. Rounding, growth and Lipschitz costs

Process the two parities of dyadic thresholds separately, exactly as in PW. At fixed \((i,l)\), a primary partition is one batch. Each seed contributes at at most \(B_l\) vertices, and uniformly over \(j\) there are at most \(C(2+l)^2\) such partitions, since \(b\le l+2\). For the secondary centers use a coloring by disjoint supports. At each threshold \(j\) the conflict degree in a net is at most \(e^{2b}\), by the center count inside \(4.3a_i\). The actual support of a secondary seed is contained in the set of vertices in its \(2.15a_i\)-ball that failed **all** primary partitions of its own net. Its cardinality is at most \(B_l e^{-10b}\) by (PWA6). Group these secondary color batches also by the integer \(b\) so that the discrepancy bound after combining thresholds of the same parity is still at most
\[
                    C B_l\sum_{b=1}^{l+2} e^{2b}e^{-10b}
                    \le C'B_l .
\]
Each vertex sees at most one seed of a batch. Conditioning on any previous choices and integrating all future choices does not alter this support bound. The interpolation-coefficient rounding in AP and PW therefore has total discrepancy at most
\[
    C(J+1)\sum_{l\ge0}(2+l)^2 B_l
            =O((J+1)V_*)=o(\delta_s R^n),
\]
where \(P>4\) is enough in (PWA4), \(J=O(1+\log Z_s)\), and \(q>1+2\eta\). Finite tolerance errors can again be made at most one in total.

With the residual count just proved, the final tail exponent is at least a constant times
\[
     \delta_s^2 R^n s^3/V_*
                     \asymp \frac{s^3 Z_s^{q-2-2\eta}}{F_s}.
\]
This dominates \(s\) since the iterated-logarithm depth is fixed and \(F_s=s^{1+o(1)}\). The dependency graph has logarithmic degree \(O(s)\) as in PW. This proves the same cap recursion, including the additional anchored error \(O(V_*/R^n)\) using (PWA3) and bounded ratios of successive heights. These errors and \(\delta_s\) are summable.

For the Lipschitz cost the intervals used in \(\Lambda\) up to level \(s=t\) have multiplicity \(O(1+\log Z_t)\), because \(a_{J+1}/H\le C Z_t^\eta\). The argument for PW7 therefore gives a partial sum of the ratios in (PWA7) bounded by \(C t(1+\log Z_t)\). On dyadic blocks \(2^h\le s<2^{h+1}\) the weighted sum is at most
\[
        C\,\frac{2^h(1+\log Z_{2^{h+1}})}
                  {F_{2^h}\,Z_{2^h}^{1+\eta}} .
\]
Summability follows by comparison with the convergent integral of \(1/(F_s Z_s^{1+\eta/2})\), since \(1+\log Z_s=O(Z_s^{\eta/2})\) and each factor changes by at most a constant on a dyadic block. Tapering costs \(O(R/M_s)\) which is summable as well. The resulting displacement on vertices of height \(m\) is \(o(m/\ell_1(m))\) by the largest active scale, as \(M_s/R\) grows strictly faster than \(s\). Finite-subset compactness, integer rounding and transfer to the spectral theorem are unchanged from PW. This proves PWA. \(\square\)
