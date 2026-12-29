# Rank-two interpolation in all energy exponents

**Verdict.** The arithmetic, deleted-determinant estimates and uniform-in-radius lower bounds of [RK](ranktwo.md) hold. Its logarithmic threshold describes the input width. It is not a necessity statement for maximal support volume. Sections 2–6 extend the width theorem to every real power \(h>0\), with smooth product witnesses for every positive integer \(h\). For \(h>2\) there is a further transition from a single packet to logarithmically many independent packets. In particular one fixed product of three conformal surfaces requires at least four coordinates through five observations for **every** rational-rank-two list. The example has smooth dimension six. It does not settle the four-dimensional rank-two question.

## 1. Independent checks of RK for \(h=1,2\)

Put \(u=D^{h/(h+2)}\). At \(K=u^2\) the corresponding time is **exactly** \(T=u\). In the other case \(K=Tq(1+D/B)\) by solving \(TE=D\), \(E=K^{1/h}\). The normalized formula RK4 follows since \(Du^{\vphantom1}=u^{2+2/h}\). On a fixed adjacent-convergent interval the log slopes of the two candidates for \(K\) are \(2h/(h+2)\) and \(h(1+D/(D+B))/(h+1)\). Both stay between \(h/(h+1)\) and \(2h/(h+1)\). When denominators change, the value from both sides is \(u^2\) for every sufficiently large boundary, so the comparisons at fixed multiples of \(D\) are uniform even across many short intervals.

At \(B=O(q^{1+2/h})\), the normalized bracket in RK4 is bounded below by a positive constant. When this bound fails, the subsequence \(D=B\) with \(B/q^{1+2/h}\to\infty\) has \(q<u<q'\) and bracket tending to zero. In the nonsaturated range one has \(B>Dq/u\ge\sqrt D\), so the centers used for Taylor approximation of the short times are positive and the relative errors are at most \(e^{-B/2}\). Negative integer coordinates of additional listed times in the irrational basis do not cause trouble. Their sums have coordinate sizes \(O(T)\) by the common positive lower bound on the original steps. In the selected family of actual times the coefficient \(j-\lfloor bp/q\rfloor\) is positive. When \(l=1\), \(b=b_0<c_0q\). When \(l\ge2\), \(b\le c_0q+c_0T\le2c_0T\). The displacement from the rational mesh is at most \(2c_0/q\). The product of gaps in one row spends at most \(O(K)\) on other centers and \(O((l-1)(B+\log T))=O(D)\) within the center, with no charge when \(l=1\).

The sign and normalization in [JI](../equivalence_20261227b/five_joint_filters.md) matter. Removing a row and column from the ordinary determinant contributes the factor \((k-1)!\) in the numerator of the cofactor ratio. The interlacing integral for the normalized determinant costs only \(e^{O(TE)}\), since a list omitting one energy is at total displacement at most the full energy range from any interlacing list. Both time and energy negative logarithmic products contribute \(O(D)\) after their scales are taken out. Finally \(k=O(D)\) and \(TE=D\), so \((k-1)!D^{1-k}\le e^{O(D)}\). Replacing \(D\) by a small fixed multiple gives the width at the specified accuracy \(e^{-D}\), with the factor \(\sqrt k\) from comparing the operator norm to per-column errors safely absorbed.

For the support bounds the loss \(e^{CD}\) in the coefficients of a unit input also absorbs undoing one observed scalar heat on the other factor. A fixed sufficiently large multiplier in \(D'=\lceil AD\rceil\) makes the stationary-tail error exponentially small. For the UW stages the next frequency is a fixed power of the previous one, so the first stage above \((D')^C\) satisfies \(\log B_*=O_C(\log D')\) at **every** large \(D'\). Taking \(C\delta>3\) and \(3C/64>3\) is enough for the low truncation and the variation bound \(O((D')^2/B_*^{1/16})=o(B_*^{-1/64})\). The same estimate applies to UC2. In the 16-mode fifth-order argument \(X=(D')^{10}\) supplies at least \(c(D')^5\) first-factor lines separated by more than \(2(D')^2\), as the surface remainder dominates the deletion interval size. The output factors through six are precisely the initial \(\binom{D'+2}{2}\) copies and the two further injections of [UC4](../dcet2/upper_common.md). The final radii \(2D'\) or \(4D'+2\) differ from \(D\) by fixed factors, so monotonicity and the above scale comparison suffice. These checks use the surface construction and the two exact sector injections of UW and UC as inputs.

## 2. Width at arbitrary power

Keep the list of [RK](ranktwo.md), including two positive steps \(\tau,\tau\alpha\) with irrational ratio. For a nonnegative self-adjoint smooth-side generator \(L\), a fixed finite family of inputs \(z\), and all distinct nonempty sums \(s\) from the list, write \(w(D)\) for the least dimension giving uniform Hilbert error \(e^{-D}\) on \(e^{-sL}z\). Adjoining the inputs at time zero changes the dimension by at most a constant. For real \(h>0\) put
\[
  \theta=\min\{h/(h+2),1/2\},\qquad
  q\le D^\theta<q',\qquad B=\log q',\qquad
  W=\min\{D^\theta,\ q(1+D/B)\},
                                                               \tag{AK1}
\]
using consecutive convergent denominators of \(\alpha\). Define
\[
   \mathcal K_h(D)=
   \begin{cases}
      (DW)^{h/(h+1)},& W\le D^{1/h},\\
      D\big(1+\log(W/D^{1/h})\big),& W>D^{1/h}.
   \end{cases}                                                \tag{AK2}
\]
When \(h\le2\) only the first line is needed, and for \(h=1,2\) this is precisely RK1. For \(h>2\) both lines can occur for the same pair of times.

**Theorem AK.** If the spectral count on a reducing space containing the inputs is \(O((1+E)^h)\), then \(w(D)=O(\mathcal K_h(D))\). Equality of orders holds if some input has the following data on every large octave \([E,2E]\). It suffices to have a collection of distinct energies, with one normalized projected direction at each, satisfying
\[
 \begin{split}
    &N_E\asymp E^h,\quad
       |\langle z,\phi_j\rangle|\ge e^{-C\log^2 E},\qquad
       |\lambda_i-\lambda_j|\ge e^{-C\log^2 E}\quad(i\ne j),\\
    &\#\{\lambda_i\in I\}
            \le C E^h\big(|I|/E+E^{-\eta}\big),
             \qquad I\subseteq[E,2E],\qquad\eta>0 .
 \end{split}                                                   \tag{AK3}
\]
The constants can depend on the fixed operator, inputs and list. The lower construction uses only the independent pair. It gives a subspace of dimension comparable to \(\mathcal K_h(D)\) of actual propagated vectors and their linear combinations, with a uniform \(e^{CD}\) bound on the coefficient one-norm needed to express any unit vector there.

There are examples satisfying (AK3) abstractly for every \(h>0\), by taking a diagonal operator with energies \(j^{1/h}\) and coefficients \(j^{-1}\), \(j\ge1\). For any positive integer \(h\) the examples in Section 6 are smooth and use an embedding cutoff.

On intervals with denominators fixed the logarithmic derivative of \(W\) with respect to \(D\) in log coordinates is between zero and one wherever defined. At the boundaries the two values of \(W\) equal \(D^\theta\) at large \(D\). Hence \(W\) and \(\mathcal K_h\) are comparable under any fixed positive rescaling of \(D\). For the second statement, write \(\mathcal K_h(D)/D\) as a function of \(x=W/D^{1/h}\) which equals \(x^{h/(h+1)}\) below one and \(1+\log x\) above one. Its logarithmic derivative in \(x\) lies between zero and one.

## 3. Upper bounds

In the first regime set \(K=\mathcal K_h(D)\), \(E=K^{1/h}\), \(T=D/E\). Then \(K=TW\), \(E\ge W\) and \(T\ge D^\theta\). For the last two inequalities use \(W^h\le D\) and \(W\le D^{h/(h+2)}\). In the second regime consider first the short times through \(T_0=D/W\), with \(T_0W=D\). At saturation \(W=D^\theta\) we have \(T=W\) in the first regime or \(T_0=W\) in the second, and the number of short sums is \(O(T^2)\) or \(O(T_0^2)\) respectively. In the nonsaturated case \(B>Dq/D^\theta\ge\sqrt D\). Group sums up to the relevant cutoff \(S=T\) or \(T_0\) by their rational mesh centers, exactly as in RK Section 3. There are \(O(qS)\) centers. Taking \(\lceil6D/B\rceil\) Taylor terms per center gives cost \(O(SW)\) and exponentially better error than required. This uses \(S\le D\) throughout.

After these short times in the first regime, use the spectral prefix through \(C E\), of cost \(O(K)\). For the second regime the same prescription at energy \(C D^{1/h}\) handles times above \(T_1=D^{1-1/h}\) at cost \(O(D)\). Between \(T_0,T_1\), use a geometric grid with ratio \(3/2\). On \([s_0,3s_0/2]\), Taylor expansion at \(s_0\) through \(4D\) terms has error at most \(2^{1-\lfloor4D\rfloor}\|z\|\), using \(x^j e^{-x}/j!\le1\). The number of grid intervals is \(O(1+\log(W/D^{1/h}))\). This proves the upper bound.

## 4. Packets at every required time

Take \(S=T\) and \(K=\mathcal K_h(D)\) in the first regime. In the second take any \(T_0\le S\le T_1\) and set \(K=D\), \(E=D/S\). Thus in both cases
\[
              D=SE,\qquad K\le D,\qquad
              K\le E^h,\qquad S\ge D^\theta,\qquad K\le SW .
                                                               \tag{AK4}
\]
At this time scale choose consecutive convergent denominators \(p_0\le S<p_1\), and write \(p/p_0\) for the convergent and \(B_S=\log p_1\). We use subscripts to distinguish these denominators from those in (AK1). Then
\[
        S p_0 \min\{S/p_0,\, 1+D/B_S\}\ge K.                   \tag{AK5}
\]
Indeed \(S^2\ge K\) by (AK4). If \(p_0=q\), the second bound follows from (AK1). Otherwise \(p_0\ge q'>D^\theta\ge W\), which suffices without clustering. This step allows \(S>q'\) in the many-packet regime.

Use the exact sums of RK Section 4 at time scale \(S\) with this convergent. Take the distinct mesh centers \(j+\{b_0p/p_0\}\), \(j\in[C_1S,(C_1+1)S]\), \(0\le b_0<c_0p_0\), for fixed \(C_1>2+\alpha\), \(0<c_0<1/32\). At each center take
\[
     l=\max\{1,\lfloor c_0\min(S/p_0,1+D/B_S)\rfloor\}
\]
actual times \(\tau(j+\{b_0p/p_0\}+(b_0+mp_0)(\alpha-p/p_0))\), \(0\le m<l\). They have the form \(\tau(u+\alpha v)\) with nonnegative integer \(u,v\), \(u+v=O(S)\). Distinct centers belong to the \(1/p_0\) mesh, their displacements are below \(2c_0/p_0\) in units of \(\tau\), and within a center consecutive times differ by at least \(\tau/(p_0+p_1)\). Let \(M\asymp S p_0 l\) be the total count. By (AK5), \(M\ge cK\).

For a common sufficiently small \(c_2>0\), take \(k=\lfloor c_2 K\rfloor\) times by selecting every \(\lfloor M/k\rfloor\)-th from the ordered samples. This stride matters when \(M/K\) is large. For one chosen sample, at either side the number of other selected samples within \(wS\), \(0<w\le1\), is at most
\[
                    C k(w+1/(S p_0)).
\]
Indeed there are at most \(C l(wS p_0+1)\) original neighbors on that side. Divide by the stride using the fact that the reference sample itself was selected. For neighbors from different centers the count vanishes below \(w=c/(S p_0)\). Integrating this bound against \(dw/w\) gives \(O(k)\) for these neighbors. For the same center use \((l-1)(B_S+\log S+C)\le C'D\), since \(S<p_1\), and \(l\ge2\) requires \(B_S\le D\). Thus each selected time satisfies the logarithmic product bound
\[
                \sum_{j\ne i}\log^+\frac S{|s_i-s_j|}\le CD.    \tag{AK6}
\]

Take the same decreasing stride criterion in the **increasing** list of the energies in (AK3), selecting \(k\) entries with index stride \(\lfloor N_E/k\rfloor\). The count of selected neighbors on either side at distance at most \(wE\) is \(O(k(w+E^{-\eta}))\). The normalized minimum spacing is at least \(e^{-C'\log^2 E}\). Therefore the corresponding normalized logarithmic sum is \(O(k)\), just as in [U44](../dcet2/upper_four.md). The deleted-minor bound of Section 1 gives the same constant \(C_3\), independent of \(S,D\), for
\[
    \sigma_{\min}\left[\langle z,\phi_j\rangle\,e^{-s_i\lambda_j}
                              \right]_{j,i=1}^k\ge e^{-C_3 D}. \tag{AK7}
\]
In particular this proves the lower assertion in the first regime by a single packet and fixed rescaling of \(D\).

## 5. Combining logarithmically many packets

In the second regime use \(S_i=T_0 A^i\le T_1\), starting with \(i=0\), for a large constant \(A\). We obtain
\[
             m=1+\lfloor\log_A(W/D^{1/h})\rfloor
                    \asymp 1+\log(W/D^{1/h})
\]
packets with \(k=\lfloor c_2D\rfloor\) samples each. Pick \(A\) larger than two and than the ratio of the uniform upper and lower factors in the bounds \(cS_i\le s\le CS_i\). The tested energy octaves are disjoint and the sampled times from different packets are distinct. The lower bound (AK7) is independent of \(A\).

In each packet restrict the coefficient vector \(v\) to the common kernel of the equations
\[
                       \sum_{a=1}^k v_a s_a^l=0
                     \qquad(0\le l<j_0),\qquad
                           j_0=\lfloor k/2\rfloor .
\]
The space has dimension at least \(k/2\). On an earlier packet's energy octave the time is longer by at least a factor \(A\), and the entries have absolute value at most \(\|z\|e^{-cAD}\). On a later packet's energy octave the evaluation argument \(s_a\lambda\) is at most \(2CD/A\). Subtract the degree-\((j_0-1)\) Taylor polynomial for \(e^{-x}\) at zero, which acts as zero on the coefficient subspace. The remaining entries are bounded by
\[
                 \|z\|(2CD/A)^{j_0}/j_0!
                         \le \|z\|\left(\frac{2eCD}{A j_0}\right)^{j_0}.
\]
Choosing \(A\) sufficiently large gives both off-diagonal bounds \(e^{-(C_3+3)D}\) for large \(D\). The joint operator norm of the off-diagonal part is bounded by \(mk\) times this maximum on the restricted coefficient space. The diagonal lower bound is \(e^{-C_3D}\) there. Thus the whole restricted packet family has minimal expansion at least \(e^{-C_3D}/2\), giving dimension \(\gtrsim mD\) and coefficient one-norm at most \(2\sqrt{mk}\, e^{C_3D}\) per unit vector. If all samples were within \(e^{-D'}\) of a lower-dimensional space, the operator error on the restricted sum would be at most \(\sqrt{mk}e^{-D'}\). Use \(D'=(C_3+2)D\) and the fixed-scale comparison from Section 2. This proves AK.

## 6. Arithmetic thresholds and smooth products

Suppose \(h>2\) and define
\[
              \gamma=\limsup_{q\to\infty}
                              \frac{\log\log q'}{\log q},
                                                               \tag{AK8}
\]
over consecutive convergent denominators. For inputs satisfying the two-sided hypotheses of AK,
\[
 \liminf_{D\to\infty}\frac{w(D)}{D\log D}>0
                          \quad\Longleftrightarrow\quad \gamma<h.
                                                               \tag{AK9}
\]
More precisely, \(\liminf w(D)/D>0\) exactly when \(\log q'=O(q^h)\). For either conclusion, use (AK1) with \(\theta=1/2\). If \(B\le Cq^p\), \(2\le p\le h\), then \(W\gtrsim D^{1/p}\). Indeed \(q\ge D^{1/p}\) already suffices, and otherwise \(qD/B\gtrsim D^{1/p}\). For \(\gamma<h\) choose \(2<p<h\) with this property to obtain (AK9). Conversely if \(\gamma\ge h\), take a sequence with \(\log B/\log q\ge h-o(1)\) and put \(D=B\). Then \(q\le\sqrt D<q'\), and \(W\le2q\le D^{1/h+o(1)}\). This gives \(w(D)=o(D\log D)\) along this sequence by both cases of (AK2). If \(B/q^h\to\infty\), the same choices yield \(W/D^{1/h}\to0\), hence \(w(D)=o(D)\) along the sequence. In all cases \(w(D)\asymp D\log D\) along \(D=q^2\), taking \(q\) through the convergent denominators. All constants concern a fixed list. Changing the independent pair changes the formula only up to fixed factors by applying the theorem to the same smooth or diagonal witness.

For an integer \(h\ge1\) take the product of \(h\) copies of the [UW sphere](../dcet2/upper_windows.md), each with its metric scaled by a factor close to one. Equivalently give the corresponding generator positive weights \(\sigma_j\) in a small box around \((1,\ldots,1)\). On the even tensor space use the input
\[
                        z=\bigotimes_{j=1}^h(f_j^2-1),
\]
where \(f_j\) is the normalized first odd eigenfunction on its factor. All strictly positive-in-each-factor even energies through \(E\) have nonzero coefficients at least \(e^{-C\log^2(2+E)}\) by UW1. Almost every choice of the weights gives distinct such sums with the same form of lower gap. For dyadic \(E\), every difference of two distinct tuples has a nonzero coefficient of some \(\sigma_j\) of modulus at least \(e^{-C_0\log^2 E}\). The excluded slab at threshold \(e^{-C_1\log^2 E}\) has volume at most \(C e^{-(C_1-C_0)\log^2 E}\). There are only \(O(E^{2h})\) differences. The summable exceptional measures and exclusion of exact equalities give a single global choice after increasing the final constant. The surface count and its \(O(\sqrt E)\) remainder give (AK3) with \(\eta=1/2\) by summing over the other \(h-1\) factors. The lower count follows by taking each weighted energy in a fixed-ratio subinterval of \([E/h,2E/h]\). This metric is independent of the times.

Take a complete finite cutoff containing the full tensor of first odd letters, every partial tensor obtained by replacing some of them by the unit, each factor's first odd triple and \(g\otimes1\otimes\cdots\otimes1\) for the Morse first even line of [U4+](../dcet2/upper_four.md). This is an embedding cutoff. The input \(z\) is a sum of squares of observed functions with signs. Its propagated pairs reach every positive even tensor direction used above. The complete even-even tensor sector, including the constant strips, is reached by the full square, choosing the same generic weights to avoid all distinct tuple collisions including zero energies. Coincidences outside that sector leave spectral extraction within the sector unchanged.

**Theorem AKP.** At every fixed rational-rank-two list, any common exact comparison through five on this product satisfies
\[
                     |B_D(o)|\gtrsim D^2\mathcal K_h(D)
                    \quad\text{at every large integer }D .       \tag{AK10}
\]
In particular for every \(h>2\), every such list forces at least four separated coordinates. Along unbounded radii the lower growth is \(D^3\log D\), and this holds at all sufficiently large radii when \(\gamma<h\). For any \(d\ge6\) one can take \(h=3\) and add \(d-6\) round circle factors with their first phases included at the enlarged cutoff, using only the constant directions in the added factors in the argument. Thus \(n_5\ge4\) for one complete embedding band for every rank-two list in each such smooth dimension.

**Proof.** Use the span of the restricted packets of Sections 4–5. Its dimension is \(\gtrsim\mathcal K_h(D)\) and every unit input is a combination of actual propagated pairs with coefficient one-norm \(\le e^{CD}\). Hence its image under the pair isometry has sup norm at most \(e^{C'D}\), and the smooth tail beyond energy \(X=D^2\) has norm \(O(e^{CD-cD^2})\). All selected times have a common positive lower bound. Project this subspace onto the positive even tensor sector through energy \(X\), leaving its dimension unchanged for large \(D\). The norm of the inverse projection on its image is at most two. For \(D'=\lceil A_0D\rceil\), the stationary mass outside the union support ball of radius \(D'\) decays exponentially in \(D'\), by the lazy gap at a listed step and evaluation at the fixed center. Choose \(A_0\) large enough. The operator \((1-\chi_{D'})M_{\widehat b}U\) on this projected space has norm \(\le e^{-c'D'}\), with \(b=g\otimes 1\otimes\cdots\otimes1\). The error estimate includes the smooth projection difference carried by the isometry and the bounded microscopic letter. In particular its norm is below \(e^{-a\log^2 X}\) for any fixed \(a\) at large \(D\). Apply [UPR4](../dcet2/upper_profiles.md) by the singular-value min–max rule. This yields
\[
                      |B_{2D'}(o)|\gtrsim
                             \binom{D'+2}{2}\mathcal K_h(D).
\]
The proof uses only the scalar UW windows on the selected factor, and is unchanged after the added circles by projecting the output also onto their constants. Fixed-scale comparability and monotonicity of the ball sizes give (AK10). \(\square\)
