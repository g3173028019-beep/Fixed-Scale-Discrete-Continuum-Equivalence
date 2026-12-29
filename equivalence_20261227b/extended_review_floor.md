# Independent review of XPF

[Theorem XPF](extended_floor.md) passes review. The delayed rotation placement has uniformly bounded multiplicity and range, including when the slopes \(b_j\), the group sizes and the periods \(n_2\) are unbounded. The construction gives a common positive lower bound on the nonzero probabilities within one comparison, and the same comparison attains all finite threshold times separately. The bound can depend on the chosen profile and the time list.

For clarity in a consolidated proof, use \(\sigma_{n_2}(u)\) directly in (XF4), with \(n_2\) as defined in the multiplicity paragraph. The original period \(n\) still belongs in (XF5) and the delayed rotations. The replacement in the current text is explicit and sufficient. Below is a direct uniform bound of **28 slots per cell** for the added groups.

## 1. Multiplicity and motion edges

Fix a group, write \(\beta=b_j/\gamma\), and use \(L\ge1\). Define \(Y_{\max}=\max(M,\lfloor H/n\rfloor)\). From \(w\le L^{1/2}\), \(H\le\beta L+1\), \(n\ge2L^{3/4}\) and the definition of \(n_2\),
\[
 \begin{split}
 w(1+Y_{\max})
   &\le (1+M)L^{1/2}+\tfrac12\beta L^{3/4}
                                       +\tfrac12 L^{-1/4}\\
   &\le (3/2+M+\beta/2)L^{3/4}\le n_2 .
 \end{split}
\]
For fixed third cell coordinate \(z_3\), every possible \(u\) lies in
\[
      w(z_3-Y_{\max})\le u\le w(z_3+1)-1 .
\]
The additional constraint \(\sigma_{n_2}(u)=z_2\) puts \(u\) in at most two residue classes modulo \(2n_2\), namely \(\pm z_2\). The displayed interval has length less than \(n_2\). Thus there are at most two possible \(u\)'s. This is uniform even when \(n_2/n\) is unbounded across the groups.

For each such \(u\) the integer \(Y=z_3-\lfloor u/w\rfloor\) is known. Set \(X=-z_1-D_0\).

* At \(v\le H\) we have \(Yn\le H-v<(Y+1)n\). The triangular wave \(\sigma_n\) is injective on this half-open strip. Each \(k<N\) with \(kn\le X\le(k+1)n\) gives at most one possible \(v\), with at most two such \(k\). The last row \(k=N\) determines \(v\) from \(X=Nn+H-v\). There are at most three pairs \((k,v)\) from this region.
* After \(H\), assign each shared block endpoint to the following block at \(h=0\), except for the final endpoint. Then \(Y<M\) specifies the unique block \(i=Y\) with \(0\le h\le n\). The value \(Y=M\) can only give the last endpoint \(v=l\). At most two rows satisfy \(|X-kn|\le n/2\). Each determines \(g(h)\) from its sign, and each value of \(g\) has at most two preimages in the block. This gives at most four pairs \((k,v)\).

Every sorted pair \(u\le v\) has at most two orientations. The bound is therefore \(2(3+4)2=28\). The successive first-coordinate offsets exclude all intergroup coincidences. Any unused channels may be padded by zero as in [FE](five_max.md).

A step changes one of \(u,v\) by one and preserves the other, also when the original depths become equal or cease to be equal. The change of \(u\) costs at most one in each of the last two coordinates, since \(w\ge1\) and \(\sigma_{n_2}\) is 1-Lipschitz. For a change of \(v\), the changes of \(X_k,Y\) on the same row are at most one, including \(H\) and every block endpoint. At \(h=n/2,n/2+1\), both active rows have \(X=pn+n/2\) and \(Y=i\). These are the only places where an off-diagonal row entry of a frame transition can occur. This checks the actual local range independently of how far other rows are separated. At the final depth the frame is diagonal up to signs, as required for the endpoint coefficients. Since the same depth-dependent orthogonal map conjugates both path motions on their entire common slot space, they commute.

## 2. Dependence on the choice of \(L_j\)

The count (EM4) in [EM](end_metric.md) supplies \(d_0L^{2/3}+O(1+\sqrt L)\) available real active vectors in the proposed interval. The constant term of the counting function from a fixed lower cutoff cancels between the endpoints. For each group, after fixing \(R,q,b_j,K_j,N_j,M,D_0\), one can take \(L=L_j\) arbitrarily large, above the preceding interval and the taper. The vector count therefore suffices irrespective of the growth of \(N_j\) with \(j\). The same selected angular vectors are reached in all larger indicated complete bands, by [RX §3](focus_rank_metric_example.md).

For the near rows the first-coordinate magnitude is at most \(D_0+(N+1)n\). The second is at most \(n_2\), and the third at most \(l/w+Y_{\max}\). Since \(w\ge L^{1/2}/2\) and \(l\le(2+\beta)L\) eventually, the latter is \(O_j(L^{1/2})\). The second coordinate costs \(O((1+M+\beta)L^{3/4})\). The extra first-coordinate magnitude on the last row at \(v\le H\) is at most \(H\), with \(\gamma H\le b_j L+\gamma\). Thus
\[
  \gamma\|z\|_\infty\le b_jL\,\mathbf1_{\{k=N,\ v\le H\}}
                            +\gamma D_0+C_j(1+L^{3/4})
\]
for a finite \(C_j\) independent of \(L\). The excess divided by \(L^{9/10}\) tends to zero within this group. Both constraints (XF6) follow simultaneously. The dependence of \(n_2\) on the group affects neither the multiplicity nor the final constants after this choice. At \(v_1=v_2=0,\ k=N\), the first-coordinate magnitude is exactly \(D_0+Nn+H\), giving the needed lower mass cost.

## 3. Delay, localization and probability floor

For the profile of §2 the bound \(\sum_{h>0}p_h^2\le1\) and \(0<y_h\le1\) give terminal normalization at least \(1/\sqrt2\) on each path. The product is at least \(1/2\). The bound on \(\alpha_j\) leaves
\[
             2\alpha_j l-\tau_*L/2\le -5\tau_*L/12 .
\]
The factor \(C\epsilon_j^{-2}l\) is absorbed by taking \(L\) large after \(\epsilon_j\) is fixed. Thus both scalar recurrence parameters times the common triangular norm are at most \(e^{-\tau_*L/3}\). Truncating the product to total degree less than \(K\) incurs error at most \(\sum_{h\ge K}(h+1)e^{-h\tau_*L/3}\le e^{-K\tau_*L/4}\) for large \(L\). All estimates require only finitely many further lower bounds on the current group's \(L\).

There are at most \(qK(K+1)/2=N-1\) initial vectors. In the frozen frame every polynomial part lies in their coordinate prefix. The common factor \(\delta_j\) multiplies the entire group, and the product of normalizers \(F_i\) has already been included in the prefix. Hence the last row satisfies (XF3) throughout the remote region. After \(H\), ordinary bottom-up QR needs at most \(M\) adjacent rotations, with one available layer per block. All slots throughout these blocks are in the near region of (XF6). No control of the small singular values of the initial vectors is used.

Combining (XF3) and (XF6) with the choice of \(K\), the normalized coefficient for any prescribed input \(z'\) on the remote row is at most a fixed constant times
\[
         \|z'\|_2\exp\!\left(-a_jL-\tfrac34 L^{9/10}
                                      +(b_j-K\tau_*/4)L\right).
\]
The near-row estimate simply omits the last linear term. Multiplicity at most 28 gives a common cellwise estimate and thus (FE14). In particular the potentially large number of slots **over a group** does not produce an unbounded conditional state list **at a cell**.

The original mean law has a fixed lower bound on the nonzero entries in both probability and symmetric counting coordinates. The added motion norms are at most \(5e^{-\tau_*L_j/2}\), uniformly small for large \(R\) because \(L_j\ge R\). Uniform per-cell multiplicity keeps the label bounds polynomial in \(R\). The FE entry estimate therefore has a strictly positive common margin throughout the permitted support. Multiplying by the mean probability floor and the minimum of the common finite conditional outcome probabilities gives the claimed probability floor. The listed products are finite in number and have bounded lengths. Nonnegative entries make any one positive path a lower bound, while holds preserve all nearest neighbors. The common cutoff, isometry and central tuple equations are inherited from [XP §§4–6](extended_profile.md).

## 4. Endpoints and verification

The repeated line \(cx\) lies below \(S\), supplies equality at zero and preserves the limsup construction in (XP2). At each positive finite endpoint the added columns after smoothing are bounded by \(C_{\rm mod}e^{-3L_j^{9/10}/4}\) eventually. Their squared norms are summable using \(\log(2+N_j)\le L_j^{9/10}/4\) and \(L_j\ge R+j\). The main component is summable by (XP6) and \(S(x)\ge cx\). For the reverse bound a terminal last-row entry has modulus at least \(1/\sqrt{N_j}\), giving the logarithmic lower estimate of XP with loss \(L_j^{9/10}+\tfrac12\log N_j+O(1)\). This and the smoothing loss \(sL_j^{2/3}\) are \(o(L_j)\). All cases of (XP1), including an infinite threshold or a discontinuity at the endpoint of the finite domain, follow as stated.

As a finite check I enumerated the projected pairs \((X_k(v),Y(v))\), the scheduled rotation coincidences and the period inequality on 60 parameter triples with \(L\in\{1,16,81,256,1296\}\), \(N\in\{2,3,4,6\}\), \(\beta\in\{1/4,1,9\}\). Maximum observed projected multiplicity was five and maximum displacement one. These checks concern the integer placement formulas. The uniform bound and the infinite simultaneous probability construction follow from the arguments above.
