# Review of the triple columns and the projection estimates

I found no blocking error in [TR](focus_rank_lower_fourier.md), [LP](focus_rank_lower.md) or [TX](focus_rank_lower_exact.md) for each prescribed list and chosen independent pair. The exact exponent statement in TX is along a sequence. The proof as written selects a pair before the metric. Section 4 below shows how to use one metric and one sequence for **every** independent pair of the given finite list. Section 5 gives one metric for countably many prescribed lists with possibly different sequences.

There is also a stronger smoothed projection bound. At the same successful radii of a hypothetical cubic model, the lower bound at linear rank is
\[
           \exp[-C(D^{2/3}+s\sqrt D)]
\]
simultaneously for **all** smooth times \(s\ge0\), with unchanged inner radius \(O(D^{2/3})\). At \(s\ge D^{1/6}\) the order of its exponent is sharp by the ordinary Weyl upper bound at linear rank. This follows by truncating the physical lifts before orthonormalizing their compressed smooth images. Section 3 gives the proof.

## 1. Fourier rank and determinant transfer

The upper rank estimate counts distinct positive sums. In rational coordinates of a rank-two list one clears a fixed common denominator. Positivity bounds the length of every composition of total time at most \(T\) by \(T/t_{\min}\). Both integer coordinates are therefore \(O(1+T)\) even if the rational representation has negative coefficients. There are \(O((1+T)^2)\) sums. The two energy cuts at \(\sqrt D\) and \(D^{3/4}\) in TR give the asserted bounds for a finite collection of inputs and multipliers. Restricting the low-rank approximant to the selected raw columns costs the square root of their count in operator norm. With \(D=A S\), a large fixed \(A\) makes this error after \(T\) strictly less than one. Thus TR proves optimality of the exponent and TX gives the order \(D^{3/2}\) along a sequence, with the tolerance parameter here distinct from the later graph radius.

I checked the following points in (TR3)–(TR7).

* Algebraic separation works for all the needed labels. Equality of two energies forces equality of their horizontal outer products and of the squared angular numbers. For the positive representatives there are no sign duplicates. A fixed field norm applied to each nonzero difference bounds inverse gaps by a power of \(K\). The horizontal and angular shifts can repeat separately. Distinct full shift tuples differ in at least one coordinate by \(10K\) or more. This exceeds the width including all the signed low frequencies and angular displacements in this calculation.
* At \(\alpha=0\) the determinant of the horizontal block is constant. The horizontal divergence operator preserves the zero horizontal average subspace even with \(y\)-dependent coefficients. The restricted resolvents at \(1,4\) are bounded uniformly near the reference by horizontal ellipticity. On the pure angular functions the first variation is \(-Hu''-H_yu'/2\). At \(\delta=0\) the two coefficients of \(\mathcal R f_0\) at \(n-1,n+1\) are \((1-n/2)/\sqrt2,(1+n/2)/\sqrt2\). The negative resolvent contribution in (TR5) gives the stated \(-2\Lambda(k)/(E_p^2-4n^2)\). The other resolvent contributes only at \(n\pm2\). The sign of that latter resolvent follows from differentiating the heat filter at its zero \(4\). Horizontal averaging kills both the eigenvalue and normalization changes. The tests are in fixed flat coordinates throughout.
* The four Fourier orientations of \(D_0\) give one copy of \(d_{pj}\) between normalized cosine modes, since the two endpoint coefficients are \(1/2\) in each orientation. The factor from \(f_0\) is \(1/\sqrt2\). The \(+1\) angular output cannot come from a selected \(n'-1\) by the residues modulo eight. In the inner derivative, displaced inputs only survive through the high term of the divided difference. Its size is \(\exp(CK^4\log K-cK^5)\) even before the outer heat. Differentiating the resolvents in \(W_\delta\) costs only polynomial factors at the needed frequencies. The retained two differences have numerator
\[
       (B_{pj}-E_p)-(C_{pj}-E_{p,+})=-2h_j .
\]
  Both denominators have order \(K^3\), so the magnitude is bounded below by \(cK^{-9/2}\). The horizontal factor remains bounded below by \(cK^{5/2}\) by taking \(c_0\) small compared to the fixed \(\beta\). The outer exponential factor removed by the zero costs only \(e^{C K^2}\) in inverse norm. For general fixed \(t_1\) its cost is still \(e^{O_{t_1}(K^2)}\).
* The outer inverse uses \(J\asymp K^2\), times \(O(K)\), energies \(O(K^3)\) and polynomial gaps. The normalized determinant comparison in [JI](five_joint_filters.md) costs \(e^{O(K^4)}\), the remaining factors \(e^{O(K^2\log K)}\). The full matrix error \(O(K^6 e^{-cK^5})\) is negligible. Every entry is divisible by \(\alpha\), with its linear coefficient in \(\alpha\) divisible by \(\delta\). This suffices for the exact mixed determinant coefficient even in the presence of terms \(\alpha^2\delta^0\). There is no missing derivative factorial.

For the arbitrary irrational ratio in TX, the chosen denominator \(q\) gives \(q\asymp K^2\). Inner sums of the two generators have gap at least \(c/q\) on the specified box, by comparing any second-index difference of magnitude at most \(q/2\) with the reduced numerator. The normalized gap is \(\gtrsim K^{-4}\asymp 1/m_0\). Ordering either side of a chosen time gives the requisite factorial products. For each fixed horizontal frequency, the angular energies have successive spacings \(\gtrsim K\) after removing duplicates. For a target energy, the nearest other energy of that group costs \(O(\log K)\) by the field norm. At ordered distances \(j\ge2\) the positive logarithms cost at most \(\log^+(C K/(j-1))\) each. Summing over \(O(K^3)\) groups and adding \(0,4\) gives \(O(K^4)\). After removing the two scales \(K^2,K^2\) the remaining factorial is affordable. Possible coincidences of \(u_a+t_1\) with other \(u_b\) merely identify raw columns. Adding the corresponding coefficients costs at most a polynomial factor.

The sign choice in a complex chart can be made by the local first eigenprojection and bilinear normalization in [VT](mixed_volume_transfer.md). The multiplier by the resulting eigenfunction is bounded on a fixed Sobolev algebra, so its insertion between the uniformly bounded heats preserves the determinant estimates there. The determinant itself can change sign on a chart change. Its holomorphic square in TR and the local absolute bounds in TX avoid any dependence on that choice. The full first branch is only used near full simplicity. The continuation to the unsplit flat reference is within the separately even sector. One can choose the algebraic \(G\) in TR close enough to \(16I\) to perform the same transfers directly in the two local charts of [MV](mixed_volume.md), since the final neighborhood is already inside the split simple chart.

The two determinant arguments have different quantifiers. The residual argument in TR uses a logarithmic excess to pay all fixed analytic propagation constants, then [MA](lead_mixed.md) on smoothly converging backgrounds. In TX the random coefficients at a single scale enter the indicated Taylor coefficient with total degree at most \(2m\). Its term of degree \(m\) in each of the two new variables exhausts the degree, so it receives no contribution from other scales. The two successive polynomial estimates yield \(9/16\) good measure conditionally. The limsup argument needs no independence of successes. After the initial transfers, (C3) of [EC5](mixed_endpoint_cubic.md) has \(U/V\) bounded for the new exponent \(mR\). Increasing the admissible radius before each perturbation pays both the current and the future determinant costs with summable factors. The perturbation for a given stage is the same for its current scale and all future tests. The extra finite prefix conditions use an off-spectrum cut and an analytic Gram determinant nonzero at a cyclic endpoint. These arguments justify the nested neighborhoods, and the positive-measure choice at each stage suffices. The packet estimate uses [MA, Section 3](lead_mixed.md) on a fixed smooth Morse base at that stage and does not require its rank-three input theorem.

## 2. Projection, physical lifts and the two sharpness examples

The reduction (LP1) uses nonempty inner sums to put the squares in the measured range. The fifth identity on that range gives the full compression by \(M_f\) through density. A Gram entry of \(\mathscr W\) has central word \(P_u^*P_{u'}\) and outer words \(P_s^*,P_{s'}\), all positive compositions. Inserting one eigenprobe gap in each endpoint square gives six observations with two known nonzero scalar factors. The resulting Gram difference is positive semidefinite. Ordering of the physical words can change the Gram matrix, but the proof works for every ordering. Under a full band, the cyclic square already spans the smooth space after propagation. The Gram identities with the other observed pairs place all those propagated pairs inside the same image. This identifies the projection used in LP.

In (LP4) a dependence among the translated approximants themselves is enough. The number of variables in the real relation is \(k\binom{D+2}{2}\). At least one component evaluated on the two exponentials is nontrivial. The derivative numerators of the normalized vector have polynomially many terms even with \(k=O(K^6)\). The oscillation estimate follows from the zero counts and bounded component variation. Writing \(Y_\lambda\) for the smooth tested columns at one energy and \(Y'_\lambda\) for their approximants, the useful subtraction is
\[
 Y_\lambda u_* =
       Y_\lambda(u_*-u(\lambda))
             +(Y_\lambda-Y'_\lambda)u(\lambda).
\]
The two errors sum in orthogonal energies with Hilbert–Schmidt losses bounded by \(\sqrt k\). In particular no absolute lower bound on the common denominator, or conditioning of the physical lifts, is needed. The lazy contraction at one gapped step controls the mass outside each union-graph ball even when the original step has negative spectrum. Thus the upper bound on \(\|\chi_j^\perp\mathscr W T\|\) pays the exponentially large lift norm as soon as \(j=A S\) with a large enough constant. The singular-value comparison by product norm and the positive Gram identity then give all three inequalities of (LP2).

The four-dimensional sharpness checks are as follows.

1. For [MD](mixed_device.md) with the original [DF](mixed_device_fold.md) placement, both \(m,u'\) are \(O(1+i)\). The radial part of the distance bound is \(O((1+i)^{5/6})=O((1+\lambda_i)^{5/3})\). The angular terms outside the ball through the cut \(X=c D^{3/5}\) have \(\ell\gtrsim D\). Their radial evaluation bounds in [D4–D9](mixed_device_radial.md) are preserved in summed squares by the level rotations. There are only polynomially many levels and modes below this cut. This proves the outside norm estimate (LP9) with exponent \(1/6+3/5=23/30\). For the alternative placement in [TE, (T8)](mixed_two_escape.md), one can improve this exponent to \(5/6\). Indeed through \(X=cD^{2/3}\) the bound \(Ce^{C(1+\lambda_i)^{3/2}}\), the exponential stationary tail and a sufficiently small \(c\) give exponentially small outside Hilbert–Schmidt norm. Above \(X\) use heat contraction.
2. In [FA](focus_rank_smooth_amplitudes.md) the terminal level \(m=0\) gives exactly \(OF\) for high inputs beyond the primary range. At level \(L_i\), \(d(L_i)=i-1\) and \(W_{L_i}Oe_i=\pm e_i\). The unique recentered slot at \(u'=1,\ell=0\) therefore tests only mode \(i\). The conditional orthonormality gives orthogonal unit test vectors even inside shared cells. The root bound before (D6) applies since \(\rho_i^2\le\delta_{L_i}/[2(L_i+1)]\). It gives a diagonal factor at least \(c e^{-C\sqrt i}\). Those tests occupy radius \(O(\sqrt D)\) on the chosen \(O(D)\) indices. Conversely the terminal rows in whole cells intersecting \(B_D\) number at most \(C(1+D)\), by the unfolded first coordinate and bounded displacement. Taking more than twice this many indices leaves a kernel of dimension at least half their count, on which the remaining terminal norm is at least \(\inf F_i>0\). Orthogonality on whole outside cells prevents cancellation. This verifies (LP10), including its lower bound at linear rank, which needs more than the individual Bessel estimates (FA5). The diagonal argument works also at **every real smoothing time** \(s\ge0\). The norm estimate (LP11) uses \(s\lesssim\sqrt D\) so that the finitely many low labels with stationary tails \(e^{-cD}\) are harmless. The rank estimate below has no upper restriction on \(s\).

Thus the same complete record has a four-dimensional example satisfying (TX2) and a four-dimensional example violating it. This distinguishes decay of a particular smoothed projection from a property of the measured record. It yields no unconditional exclusion in dimension three.

## 3. Simultaneous transfer at every smoothing time

**Proposition RP.** Use the source and successful scales of TX with a comparison satisfying its cubic bound. There are constants \(a,c,C>0\) such that with \(D=\lfloor a K^6\rfloor\), \(h=\lfloor cD\rfloor\), \(L_0=\lceil C D^{2/3}\rceil\), one has simultaneously for every real \(s\ge0\)
\[
  e^{-C(D^{2/3}+s\sqrt D)}
    \ \le\
  s_h\!\left(\chi_D^\perp U e^{-sL}U^*\chi_{L_0}\right)
    \ \le\ e^{-c' s\sqrt D} .                                    \tag{RP1}
\]
For an actual composition of total time \(s\) the operator between the cutoffs is exactly \(\Pi P_{\alpha}\). This assertion holds simultaneously for every order, every word length and every sublist, including listed times outside the two generators used to obtain TX. No Markov extension to other real times is asserted.

**Proof.** Put \(S=K^4\), \(\ell=\dim\operatorname{dom}(T)\), \(V=\mathscr V T\). The raw outer times are bounded below by \(c_0K\). With \(X=A K^3\) for sufficiently large fixed \(A\),
\[
      \|\mathbf1_{(X,\infty)}(L)V\|
               \le C K^3 e^{C S-c_0 K X}\le e^{-3 S}.
\]
This uses only the bounded norms of the unheated columns and (TR1). By the physical tail estimate of LP, we may take \(L_0=O(S)\) sufficiently large that
\[
     B=\chi_{L_0}\mathscr W T,\qquad Z=U^*B,\qquad
                \|Z-V\|\le e^{-3S},\qquad \|B\|\le e^{C S}.
\]
Restrict the coefficient domain to the kernel of \(\langle 1,Z\,\cdot\,\rangle\), losing at most one dimension. With this domain understood the singular values of \(\mathbf1_{[0,X]}(L)Z\) are at least \(1/2\). Define
\[
          G_s=(Z^* e^{-2sL} Z)^{-1/2},\qquad
          V_s=e^{-sL}Z G_s .
\]
Then \(V_s\) is an isometry with mean-zero range, \(\|G_s\|\le 2e^{sX}\), and
\[
       \|\mathbf1_{[B_R,\infty)}(L)V_s\|
               \le 4 e^{-3S-s(B_R-X)} ,
\]
where \(B_R\in(R^2,2R^2)\) is the smooth cut in (MA3). In particular this error remains negligible for arbitrarily large \(s\). The only use of (TR9) in (LP4)–(LP5) was to make this error negligible compared to the smallest window singular value. The same estimates therefore hold on the range of every \(V_s\) with uniform constants. Choose \(a\) small enough that the cubic bound in (LP5) is less than half the remaining domain dimension. After decreasing \(c\),
\[
 \|g\|_\infty^{-1} e^{-2\sqrt R}
       \le s_h(\chi_D^\perp U V_s)
       \le s_h(\chi_D^\perp U e^{-sL}U^*\chi_{L_0})
                                      \|B\|\,\|G_s\| .
\]
This proves the lower bound since \(S\asymp D^{2/3}\) and \(X\asymp\sqrt D\). The crucial order is truncation first, followed by normalization in the smooth space. Truncating after a large inverse heat cost would not supply a uniform radius.

For the upper bound, the two cutoffs and the isometry act by contractions. The singular value at rank \(h\) of smooth heat is \(e^{-s\lambda_{h-1}}\) with the zero mode indexed by zero, and \(\lambda_{h-1}\gtrsim\sqrt D\) by Weyl. For \(s=0\) use norm one. This finishes (RP1). \(\square\)

Thus every \(s\ge D^{1/6}\) has sharp exponent of order \(s\sqrt D\) at linear rank in this conditional lower statement. On the FA model the corresponding lower bound \(e^{-C(1+s)\sqrt D}\) already holds from a ball of radius \(O(\sqrt D)\), by Section 2. For the residual TR result one instead takes \(X=A S/K\), obtaining the same lower proof with \(L_0=O(S)\) and exponent \(C(S+sS/K)\).

## 4. All ordered pairs of one finite rank-two list

The proof of TX fixes the two generators before producing the metric. If the statement is taken to ask for one metric and the same sequence for all independent ordered pairs in the list, the following finite modification proves that version as well.

Choose a rational basis \(\tau_1,\tau_2\) from the list. With a fixed common denominator \(d_0\), write every listed time as \((a\tau_1+b\tau_2)/d_0\) for bounded integers \(a,b\). Use the approximants \(p/q\) for \(\tau_2/\tau_1\) as in TX. For each independent ordered pair take both inner coefficients in \([\eta q,2\eta q]\) with a common sufficiently small fixed \(\eta>0\). In a difference of two such sums the second basis numerator has modulus at most \(q/2\). If it is nonzero, the rational approximation gives a gap \(\ge \tau_1/(2d_0 q)\). If zero, the first numerator is a nonzero integer by independence. The same argument applies to the outer box \([K,C_0K]\). After decreasing \(c_*\) in \(K=\lfloor c_*\sqrt q\rfloor\), every inner box has enough nodes. All estimates of TX then hold with common constants and common reference fields \(H_K,D_{0,K}\), tests, \(m\) and scales.

For the finite family of \(b\) ordered pairs use the product \(\mathcal D_K^{\rm all}\) of their determinants throughout the scalar transfers of TX. Each determinant is divisible by \(\alpha^m\), and its \(\alpha^m\) coefficient by \(\delta^m\). Hence the coefficient at \(\alpha^{bm}\delta^{bm}\) of the product is **exactly the product** of the coefficients in (TR7). In the random substitution of TX take the coefficient of \(z^{2bm}\), and its \(a_K^{bm}b_K^{bm}\) term. Its magnitude is at least \(e^{-C b m R}\) by the same degree argument. The polynomial loss, chart upper bound and nested losses in TX apply verbatim with \(bm\). Dividing the product lower bound by the remaining upper bounds gives each individual determinant a lower bound \(e^{-C_b mR}\). The common packet tests concern the same \(f\) and have no time dependence. This proves simultaneous (TR1), (TR9) and (MA3) for all these pairs at the same scales. The subsequent projection statement for arbitrary words already follows from a single pair by RP.

## 5. One source for countably many prescribed lists

**Corollary RP-C.** Given a countable family of finite positive lists of rational rank two, a single smooth four-torus metric may be chosen with the conclusions of TX and RP for each list. The scale sequences and constants may depend on the list. Within any one list Section 4 applies.

Here are details of the quantifier change. Choose the common Morse center \(A_*\) of MV and a full complex simple-branch chart containing a \(C^k\) ball of radius \(r\) about it. Work inside a real Morse ball of radius \(r_0<r/100\) there. For each list the end of TX Section 2 gives a seed cometric \(A_j^0\) in this smaller ball with (TX4) on an infinite sequence. Indeed choose the algebraic \(G\) as close to \(16I\) as needed, truncate the initial series and shrink the two splitting and Morse parameter intervals about the designated values. Their lengths are fixed positive numbers in each application, so the new seed cost remains finite. The uniform holomorphic upper bound (TX3) on the larger chart has a constant allowed to depend on the list.

In the measure estimate (C3) the good fraction \(3/4\) can be replaced by \(1-\theta\) for any \(0<\theta<1\), with constant \(C_{h,\theta}\). The bad-set interpolation proof simply uses separated points with distances at least \(\theta h/(4(n+1))\) at interpolation degree \(n\). Consequently finitely many good limsup sets, and one good current-scale set, have positive common measure when \(\theta\) is smaller than the reciprocal of twice their count. For an old infinite sequence the loss factor can be made \(\le1+\epsilon_j\) with \(\epsilon_j=2^{-j}\) by choosing a sufficiently large disk as in TX, since each ratio of upper to lower exponent constants is bounded. At each stage only finitely many such choices occur.

At stage \(j\) add list \(j\). From the current metric \(A\), use
\[
                    A+u(A_j^0-A),\qquad |u|<16 .
\]
This disk lies in the larger chart by the choice of \(r_0\). Restrict the real parameter to \(u\in[0,\eta]\) for a fixed sufficiently small \(\eta>0\) at this stage. The new list has a lower bound at \(u=1\), so (C3) gives a good limsup of relative measure \(1-\theta\) in this interval with some finite new constant. For all old lists apply the same estimate in \(s=u/\eta\), starting at \(s=0\) and using a large disk to make their losses \(\le1+\epsilon_j\). Choose \(\eta\) after that radius is specified. This ensures that the real segment stays in the preceding smooth neighborhood. The intersection gives a single new metric supporting all current future sequences.

Next perform one prefix transfer and one packet transfer as in TX Section 3. Schedule one of the first \(j\) lists for the current packet, with each list scheduled infinitely often, for example by using successively the blocks \(1\), then \(1,2\), then \(1,2,3\), and so on. Both lines preserve infinite future sequences for all active lists with cost factor \(\le1+\epsilon_j\) each, by the same finite intersection argument. The current packet line additionally preserves its chosen determinant and (MA3) at one new scale. Choose nested neighborhoods preserving the finitely many completed strict estimates and prefixes at each stage, with closures and shrinking diameters as in TX. Each list has finite initial cost and subsequent multiplicative loss at most \(\prod_j(1+\epsilon_j)^3<\infty\). The common limiting metric has the claimed properties. This argument does not exchange the quantifiers for an uncountable family of arbitrary times.
