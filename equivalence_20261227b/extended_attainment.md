# Threshold attainment on arbitrary convex profiles

**Review.** [XB](extended_boundary.md) passes. Its separation argument uses the compact graph of all supporting slopes in the stated bounded range, so differentiability is unnecessary. For the spectral packets one may partition \([T,2T]\) into equal bins of length at most \(C_N\), using \(\lceil T/C_N\rceil\) bins. Each fits in an interval of length \(C_N\) inside the range, and discarding fewer than \(N\) indices per bin leaves order \(T\) usable indices. The packing exponent is \(2/3+1/4=11/12<1\). The upper bound at threshold uses the disjoint supports of the added maps, while the lower bound uses conditional orthogonality at a single cell. These two arguments justify the supremum over groups even for a dense set of attained exponents.

The following extension removes strict convexity, finiteness and the Lipschitz bound. On affine intervals the interpolation restriction is sufficient. It applies also to intervals through the origin and to endpoints shared by distinct affine pieces.

## 1. Exact criterion

Use the same [RX](focus_rank_metric_example.md) record, complete band, finite rank-two time list and fixed positive lattice spacing as XB. Write \(L_{\rm op}\) for the measured Laplacian, \(p(x)=2/(1-x)\) with \(p(1)=\infty\), and
\[
 \mathcal B_U=\{(x,s)\in[0,1]\times[0,\infty):
        Ue^{-sL_{\rm op}}:\mathcal H_2\to L^{p(x)}(\pi)
                                      \text{ is bounded}\}.
\]
Let \(S_U(x)=\inf\{s:(x,s)\in\mathcal B_U\}\), using \(+\infty\) for an empty section. Put \(E_U=\{x:S_U(x)<\infty,\ (x,S_U(x))\in\mathcal B_U\}\).

**Theorem XA.** Fix any extended convex \(S:[0,1]\to[0,\infty]\) with \(S(0)=0\) and \(S(x)\ge cx\) for some \(c>0\). Put \(D=\{S<\infty\}\). A three-dimensional comparison with \(S_U=S\) and \(E_U=E\) exists exactly when

1. \(0\in E\subset D\) and \(E\) is \(F_\sigma\) in \([0,1]\).
2. On every interval \(I\subset D\) where \(S\) is affine, \(E\cap I\) is an interval, allowing the empty set, a singleton and either endpoint convention.

The construction has all the uniform probability floor, full lattice, finite label, commutation, positivity and cutoff conclusions of [XPF](extended_floor.md).

**Equivalent formulation.** The possible \(\mathcal B_U\) are precisely the convex \(F_\sigma\) subsets of the displayed strip which contain \((0,0)\), are upward closed in time and are contained in \(\{s\ge cx\}\) for some \(c>0\).

For necessity the operator norm as a function of \((x,s)\) is a supremum of continuous tests on finite spectral unit vectors and finite site sets, by the density argument of XB. Its finite domain is \(F_\sigma\). Upward closure follows by the input contraction. For convexity interpolate two bounded pairs with \(x_z=(1-z)x_0+zx_1\) and \(s_z=(1-z)s_0+zs_1\). At \(0<\theta<1\) use a finite spectral unit input \(v\) and a finitely supported test \(g\) of unit norm in \(L^{2/(1+x_\theta)}\). Pair \(Ue^{-s_zL_{\rm op}}v\) bilinearly with
\[
           \operatorname{phase}(g)|g|^{(1+x_z)/(1+x_\theta)}
\]
on the strip, setting the expression to zero where \(g=0\). The boundary dual norms are one and the imaginary heat factors are unitary. Three lines and density prove convexity including the endpoint target \(L^\infty\). The positive lower slope follows from [EM §1](end_metric.md).

For any such convex upward domain the section infima form an extended convex function. Its finite domain starts at zero, and the graph is continuous on \([0,r)\) if \(r=\sup D>0\), by convexity and \(0\le S(x)\le xS(y)/y\) for \(0<x<y\in D\). Exhaust that interval by compact subintervals and treat \(r\), if included, as a singleton. The preimage of the \(F_\sigma\) domain on this graph is \(F_\sigma\) in \([0,1]\). On an affine face its preimage is convex. This proves necessity for XA and reduces the equivalent formulation to its sufficiency, since the infima and endpoint membership determine every upward time section.

## 2. Three uses of the delayed array

We give one construction, adding countably many groups to the main component of [XP §4](extended_profile.md). If \(D=\{0\}\), XPF already proves the assertion. Otherwise choose increasing compact sets \(F_k\subset E\) covering \(E\), each containing zero and with \(S|_{F_k}\) continuous. Intersect increasing closed approximants with \([0,r(1-1/(k+1))]\), add zero and add \(\{r\}\) if \(r\in E\). This isolates a possible jump at \(r\) in each compact test.

Use the XPF main component with the common lower slope \(c\), and the same auxiliary cutoff \(R\), splitting factor \(\epsilon\), low-column count bound \(q\), cell mass exponent \(\gamma\) and positive generator minimum \(\tau_*\). On each new group the diagonal weight \(\delta\) of \(D_{\rm add}\) is scalar and at most \(\epsilon\), vanishing off their union. The main weight is \((I-D_{\rm add}^2)^{1/2}\), with the inverse adjustment of the multiplier tuple in XP. All added tuples are zero. The three types of groups below occupy disjoint first-coordinate ranges from one stage to the next, increasing in energy above the primary taper. At a given stage let \(D_0\) be at least three beyond all earlier negative depths. Interleave the countable stage lists so every requested stage occurs, and take every new energy range above the preceding one with lower endpoint at least \(R+j\) at overall stage \(j\).

**Baseline groups.** Include all XPF stages for \(S\), using the lines of (XP2) and the weights (XF1). With the new \(D_0\) at each stage they still supply the lower obstruction at every \(s<S(x)\), including an infinite threshold. They are bounded at each finite threshold. Their terminal lower bounds survive the additional groups by conditional orthogonality. Hence it suffices to arrange boundedness at \(S(x)\) on \(E\), failure there on \(D\setminus E\), and boundedness at every \(s>S(x)\) on \(D\).

**Packets with bounded slopes within a stage.** We will use XB §§3–5 with a finite upper slope bound \(B\) allowed to depend on the stage. Choose an integer \(K_B\) with \(K_B\tau_*/4>B+2\), \(N_B=1+qK_B(K_B+1)/2\) and the fixed interval width \(C_{N_B}\) as in XB, always using the same choices at the same \(B\). For \(O_B(\sqrt T)\) supports \(bx-a\) with \(c\le b\le B\), use one group per support, energies \([L,L+C_{N_B}]\subset[T,2T]\), weight \(\epsilon e^{h-aL}\), and the exact terminal placement (XB4)–(XB5). We require a positive lower bound on \(a\) for the stage and choose \(T\) arbitrarily large after all its constants and \(h\) are fixed. On the added output of each group, at any \(x\) and \(s\ge0\), the log operator norm is bounded above by
\[
                     C+(bx-a-s)L+h.                       \tag{XA1}
\]
Some unit eigenvector in that group gives a lower bound for the full log norm of
\[
             -C+(bx-a-s)L+h-\tfrac12\log N_B-sC_{N_B}.     \tag{XA2}
\]
In these estimates \(C\) is independent of the stage. In particular the losses involving \(B\) occur explicitly in the lower bound. Indeed the terminal factor is at least \(1/2\), the cell label norms are uniformly bounded at the fixed cutoff, and the group isometry with weight \(\delta\) has norms at most \(\delta\) and \(C_{\rm mod}\delta e^{bL}\) into \(L^2,L^\infty\). Interpolate and use \(e^{-sL}\) on the group. For the lower bound take a terminal last-row entry of modulus at least \(1/\sqrt{N_B}\) before scaling and apply Hölder on its cell. The near-slot cost \(O_B(T^{11/12})+\gamma D_0\) is absorbed by \(aL-h\). The remote row uses (XF3).

**Single groups with a small change of slope.** Given a line \(bx-a\), \(b\ge c\), \(a\ge0\), and an affine function \(\theta(x)=d+ex\), require either \(a>0\) or \(d<0\). Put
\[
      P=L^{9/10},\qquad
      b'=b+eP/L,\qquad \delta=\epsilon\exp(-aL+dP).             \tag{XA3}
\]
All parameters of the test are fixed before increasing \(L\). Use \(N=N_{b+1}\) as above, and \(N\) energies in \([L,L+L^{2/3}]\) by (EM4). Take \(L\) large enough that \(c/2\le b'\le b+1\). Use XPF with its \(n=2\lceil L^{3/4}\rceil,\ w=\lfloor L^{1/2}\rfloor\), and \(n_2\) chosen with upper slope \(b+1\). As in XB correct the delay to
\[
                     H=\lfloor b'L/\gamma\rfloor-D_0-Nn.
\]
It is positive for large \(L\). The bound on the length, path profile and tail estimate (XF3) use the fixed upper slope \(b+1\). The near-slot cost is at most \(\gamma D_0+O_{b,N}(L^{3/4})\), smaller than \(aL-dP\) for large \(L\), even when \(a=0\). The other two coordinates cost \(o(L)\). Every slot has \(\gamma\|z\|_\infty\le b'L\), and the terminal last row has cost at least \(b'L-\gamma\). This proves the analogues of (XA1) and (XA2),
\[
 \begin{split}
  &\text{upper on the added group}\quad C+(bx-a-s)L+P\theta(x),\\
  &\text{lower on the full map}\quad
       -C+(bx-a-s)L+P\theta(x)-\tfrac12\log N-sL^{2/3}.
 \end{split}                                                   \tag{XA4}
\]
The choice \(P=L^{9/10}\) pays both the spatial cost of order \(L^{3/4}\) and the spectral width of order \(L^{2/3}\). In particular a tilt with \(d<0\) is usable on an affine piece beginning at zero, where an unperturbed supporting line has zero intercept.

All these choices retain the common positive completion. The [uniform multiplicity proof](extended_review_delay.md) applies inside each added group, also with the XB scales since \(w(1+\max(M,\lfloor H/n\rfloor))\le n_2\) there. Packets use disjoint transverse squares. Single groups and baseline groups use their own strips. The normalized prescribed coefficients are bounded by a fixed constant times the input norms on all near slots by the weight choices, and on all remote slots by (XF3) with the corresponding upper slope. Thus (FE14) is uniform even when \(B\), \(N\) and \(D_0\) are unbounded along the sequence. The added motion norms are bounded by \(5e^{-\tau_*R/2}\). The polynomial label bound and FE entry margin of XPF work with one large \(R\), independent of these later choices. Only the lower-energy positions of the later groups must grow. In the final \(L^p\) estimates, the added input groups are orthogonal and their output cell supports disjoint, so their aggregate operator norm is bounded by the supremum of the individual bounds for \(p\ge2\), including infinity. This fact is needed even with \(B\) fixed.

## 3. Interior points with a unique contact point

For a line \(bx-a\) supporting the graph of \(S\) at \(y\), put \(a=by-S(y)\) and \(G(x)=S(x)-bx+a\) on \(D\). A finite supporting slope exists at every interior point and is at least \(c\). For positive integers \(k,B,m\) use all supporting pairs \((y,b)\) satisfying
\[
   \frac1m\le y\le r-\frac1m,\qquad c\le b\le B,\qquad
                   a\ge\frac1m,\qquad \inf_{F_k}G\ge\frac1m .   \tag{XA5}
\]
For each nonempty set of pairs take one packet stage of height \(h=k\). Order these stages once, taking \(T\ge 2mk\) and \(T\ge j(1+k)\) for overall stage index \(j\), as well as all earlier requirements.

Select at most \(O_B(\sqrt T)\) pairs by binning \(y+b\) in intervals of width \(T^{-1/2}\). For two pairs in a bin monotonicity of supporting slopes bounds both coordinate differences by \(T^{-1/2}\). If \((x,b_x)\) is a pair and \((y,b)\) the representative of its bin, then
\[
                0\le G(x)\le (x-y)(b_x-b)\le 1/T.
\]
This estimate needs no strict convexity. For \(x\in F_k\), (XA1) at \(s=S(x)\) is at most \(C\). For fixed \(x\in E\), this applies for all large \(k\), and at the finitely many smaller \(k\) the upper bound \(C+k\) works over every \(B,m\). For each \(s>S(x)\) the term \(-(s-S(x))L\) absorbs \(k\) eventually, by the choice of \(T\).

Now let \(x\in(0,r)\setminus E\) belong to no nondegenerate affine interval. Fix one supporting slope \(b_x\) and an integer \(B\ge b_x\) once for this point. Its support touches the graph only at \(x\), since equality at two points forces affinity between them. In particular \(a>0\) by strict inequality at zero. On every \(F_k\) the gap has a positive minimum by continuity there and \(x\notin F_k\). Thus for every \(k\) some \(m\) puts this pair in (XA5). At the selected representative of its bin, (XA2) at \(s=S(x)\) gives at least
\[
                  k-2-C-\tfrac12\log N_B-S(x)C_{N_B}.
\]
The slope bound \(B\) here is fixed as \(k\) grows. This excludes boundedness at \(S(x)\) without any global Lipschitz assumption.

## 4. Affine intervals and the last finite exponent

For each supporting line having at least two contact points, let \(I\) be its full contact interval in \(D\). These intervals have pairwise disjoint interiors for distinct lines and hence form a countable family. Their union contains every point of every nondegenerate affine interval. Indeed the line of such an interval supports \(S\) globally by convexity.

By the assumed interval condition, \((I\cap(0,r))\setminus E\) consists of at most two intervals. Cover each by countably many compact subintervals \(A\), including singletons if needed. Each \(A\) lies to one side of the entire \(E\cap I\) when the latter is nonempty. Repeat every such target infinitely often in the single-group stages. At its occurrence at overall index \(j\), write \(bx-a\) for the supporting line and choose an affine \(\theta_j\) strictly positive on \(A\) and strictly negative on \(F_j\cap I\). This intersection is compact, since \(G\) is continuous on \(F_j\). When it is nonempty take \(x-d_*\) or \(d_*-x\) with \(d_*\) strictly between the two compact sets. When it is empty take \(1\). Thus \(|\theta_j|\le1\) on \([0,1]\). If \(a=0\), zero is in \(F_j\cap I\) and the intercept of \(\theta_j\) is strictly negative, as required in (XA3).

On the compact subset of \(F_j\) where \(\theta_j\ge0\), the gap \(G\) has a positive minimum if this subset is nonempty. Elsewhere on \(F_j\) the tilt is already negative. Taking \(L\) large gives
\[
    P\theta_j(x)-L G(x)\le0\quad(x\in F_j),\qquad
    P\min_A\theta_j-\tfrac12\log N-\max_A S\,L^{2/3}\ge j .      \tag{XA6}
\]
The first uses \(P/L\to0\) and the second \(P/L^{2/3}\to\infty\), with the sets and tilt fixed before \(L\). Equations (XA4) and (XA6) prove boundedness at each \(x\in E\) over these stages, since eventually \(x\in F_j\), and divergence at every covered \(x\notin E\) by its recurring target. At \(s>S(x)\) the upper exponent is eventually nonpositive after dropping the constant, since \(G\ge0\) and \(|\theta_j|\le1\).

If \(r\in D\setminus E\), add one more infinite sequence of single-group stages. Take \(b\to\infty\) with \(b\ge c,\ a=br-S(r)>0\), and take \(\theta=1\). The line \(b(x-r)+S(r)\) need not be a support. For every fixed \(x<r\) it tends to \(-\infty\), so (XA4) is eventually bounded at every nonnegative time there. At \(x=r\) the tilt \(P\) defeats the lower-bound losses by increasing \(L\) until \(P-\frac12\log N-S(r)L^{2/3}\ge j\). Every strictly larger time still gives a bounded map since \(P/L\to0\). This handles a jump or infinite left derivative without assuming a finite endpoint support.

Together with the baseline, these stages give exactly \(S_U=S\) and \(E_U=E\). The main component is bounded at every finite positive threshold by its \(c/2\) exponential rate and the linear active count. At zero the full map is an isometry. This proves XA and the boundedness-domain characterization. \(\square\)

For instance when \(S(x)=cx\) throughout, the possibilities are precisely \(\{0\}\), \([0,t)\) and \([0,t]\) for \(0<t\le1\). An attained exponent inside such a straight segment forces all exponents between it and zero. On a strictly convex part the only restriction internal to that part is the \(F_\sigma\) condition.
