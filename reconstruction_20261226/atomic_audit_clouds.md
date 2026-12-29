# Prescribed sites, nearly Voronoi weights, and support independent of oversampling

26 December 2026. This note sharpens [Theorem U](bounded_degree.md) and the [finite-protocol extension](atomic_audit_protocols.md). The graph vertices need not be chosen by a special design or perturbed to enforce quadrature. Fix any sufficiently fine finite set of distinct sites. The weights can be made close to their individual Voronoi masses, and the interaction radius need not increase if the sample is arbitrarily dense or strongly clustered. In this extension exact proximity cutoffs apply to a reversible half-step whose square gives the positive semidefinite target transition.

## 1. Statement

Assume the hypotheses of Theorem U, or of Theorem UA for finite repeated observations. Let \(X\) be any finite set of distinct points of the proposed continuum \(M\), let \(\sigma=\max_{x\in M}\operatorname{dist}(x,X)\) be its fill distance, and let \(v_i\) be the probability volumes of the Voronoi cells of its sites. Write \(D=\operatorname{diam}M,\ \ell=\min(\sqrt\tau,D)\).

**Theorem UC.** There are constants \(c_0,c,C>0\), depending on the same fixed inputs as U or UA and independent of \(X,\tau\), such that if \(\sigma\le c_0\ell\), a single transition on precisely these sites realizes the prescribed band, step and tensors of the applicable theorem. It is reversible and positive semidefinite, has positive holding probabilities, and is connected. One can arrange simultaneously
\[
 \left|\frac{w_i}{v_i}-1\right|\le C\frac{\sigma}{\ell},
\qquad
 c\,w_j(D/\ell)^d\,\mathbf1_{\{\operatorname{dist}(x_i,x_j)\le c\ell\}}
 \ \le\ P_{ij}\ \le\
 C\,w_j(D/\ell)^d\,\mathbf1_{\{\operatorname{dist}(x_i,x_j)\le C\ell\}}.
\tag{UC1}
\]
In particular the relative weight change can be required to be smaller than any prescribed \(\varepsilon>0\) by reducing the allowed fill ratio. If the given sites also have separation at least \(\xi\ell\), then the degree is bounded by a constant depending additionally on \(\xi\), and graph distance with edge length \(\ell\) is comparable to geodesic distance on the sites. Without separation the two-sided kernel estimates still hold, while the number of sites in a short ball can be arbitrarily large.

The theorem fixes the sites, not the microscopic conductances, masses or eigenvectors of an independently given graph. In particular the freedom to adjust the masses is necessary in general. A prescribed Voronoi rule may fail even the exact first moment of a retained centered eigenfunction.

## 2. High-order local quadrature on a given cloud

Use \(t=\tau/2,\ l=\sqrt t\) in the small-step argument, and fix \(h=K^{-2}l\) as in U. The integer order \(p\) is chosen before \(K\). Work with \(\sigma/h\) sufficiently small depending on \(p,M\). Introduce **auxiliary** coarse cells \(\Omega\) from a maximal \(h\)-separated net, independently of \(X\). They carry no new graph vertices. Assign each given site to a containing coarse cell, breaking boundary ties consistently. In each cell use normal coordinates about its center scaled by \(1/h\), and let \(m\) be the vector of all coordinate monomials of degree at most \(p-1\), including the constant.

For every \(\Omega\) the volume of the \(\sigma\)-neighborhood of its boundary is at most \(C(\sigma/h)h^d\). To see this directly, the cell is in a radius-\(h\) ball and only a bounded number of competing centers within \(3h\) matter at its boundary, by packing. In scaled coordinates the difference of the two squared distances divided by \(h^2\) for such a competitor is
\[
              |u|^2-2u\cdot z+O(h),\qquad 1\le|u|\le3,
\]
in \(C^1\) uniformly on the radius-two ball, by smoothness of squared distance near the diagonal. Its derivative in the \(u/|u|\) direction has magnitude bounded below and fixed sign. Points within scaled distance \(C\sigma/h\) of its zero set lie in a level strip of width \(C'\sigma/h\), of volume \(O(\sigma/h)\) by integration along that direction. A finite union and the coordinate volume bound prove the claim. This uses a derivative bound on the actual defining functions, so it is valid also when \(\sigma/h\) is much smaller than \(h\).

For a smooth function \(F\) on the coarse ball enlarged by \(\sigma\),
\[
 \left|\sum_{x_i\in\Omega}v_i F(x_i)-\int_\Omega F\,d\mu\right|
 \le C h^d\left(\sigma\|\nabla F\|_\infty+
                              (\sigma/h)\|F\|_\infty\right).
\tag{UC2}
\]
Indeed the nearest-site cells assigned to \(\Omega\) differ in union from \(\Omega\) only in this boundary layer. On each nearest-site cell the pointwise function change to its assigned value is at most \(\sigma\|\nabla F\|_\infty\). The small fill condition gives unique short normal coordinates in all uses of this argument. The nearest-site cells may be very small, but each has positive mass since \(X\) is finite with distinct points.

Apply (UC2) to \(m\) and \(mm^\top\). The continuous Gram of \(m\) on \(\Omega\) is bounded below by \(c h^d I\) from the inner radius-\(h/2\) ball. Therefore the discrete Gram with weights \(v_i\) is bounded below by half this for \(\sigma/h\) sufficiently small. Solve the Gram system on each coarse cell for a vector \(b_\Omega\) giving exact monomial integration with weights
\[
                w_i'=v_i(1+b_\Omega\cdot m(x_i)),\qquad
                         |b_\Omega|\le C_p \sigma/h .
\]
All given nodes are retained. The Taylor remainder of a \(C^p\) function on the enlarged ball has supremum at most \(C h^p\|F\|_{C^p}\) and first derivative at most \(C h^{p-1}\|F\|_{C^p}\). Apply (UC2) to that remainder and include the multiplicative correction error on it. The new per-cell error is at most \(C h^{d+p}(\sigma/h)\|F\|_{C^p}\). As in L1, globally correct on the exact list or an orthonormal basis of the integrating space in UA. The global factor is \(1+O(h^p\sigma/h)\), uniformly. This proves the relative weight bound in (UC1) since \(K\) will be fixed. It also gives the cellwise estimate (U2) and the volume comparability \(w(\Omega)\asymp h^d\).

We use repeatedly that for \(r\ge 2\sigma\), \(r\le D\),
\[
            c r^d\le\sum_{x_i\in B(x,r)}w_i\le C r^d.
\tag{UC3}
\]
The corresponding unions of the nearest-site cells contain \(B(x,r-\sigma)\) and lie in \(B(x,r+\sigma)\), up to null sets. Fixed-manifold volume bounds and the relative weights give (UC3). The upper bound remains true for \(r>D\) by enlarging its constant.

## 3. The intermediate exact step

Use the compression and correction of U or UA. Their proofs through (U3) apply with the preceding cellwise rule. The one place in U that converts an \(L^2(w)\) defect to individual entries by using minimum mass must be replaced as follows. With \(E\) the projected local evaluation operator, \(f\) a unit input, and \(H_t f\) in the piecewise space, the defect at \(i\) is the \(i\)-th row of
\[
                       E H_t(E^*E-I)f .
\]
That row functional of \(E\) has norm at most \(C h^{-d/2}\) by (U1), independently of \(v_i\). Thus the defect remains \(O(h^{-d/2}\eta)\), with \(\eta=O(h^{p-2J})\) as before. No further use of individual lower mass is made by L2 or by the min-max spectral estimate.

Let \(F^0\) be the resulting symmetric flow, so \(F^0_{ij}=w_i w_j a_{ij}\) for its kernel. It has exact action on the prescribed inputs \(\Phi\), in the sense \(F^0\Phi=D_w\Psi\), with \(D_w\) the mass diagonal and \(\Psi\) the required outputs. In particular its row sums are \(w_i\). Put \(s_{ij}=\operatorname{dist}(x_i,x_j)\). By the same Gaussian and row bounds as in U,
\[
 \begin{array}{ll}
 c l^{-d}e^{-s_{ij}^2/(4l^2)}
       \le a_{ij}\le C l^{-d} & (s_{ij}\le Kl),\\
 |a_{ij}|\le C l^{-d}e^{-s_{ij}^2/(6l^2)} &(s_{ij}>Kl).
 \end{array}
\tag{UC4}
\]
These constants are uniform in the cloud and in large \(K\) for sufficiently small \(l\) depending on \(K\). We will need precise control at **each** tiny mass rather than a count of neighboring vertices.

## 4. A dispersed symmetric replacement

For a pair \(i,j\) of distance \(s>2Kl/3\), choose a geodesic midpoint and the sites \(I_s\) within \(s/8\) of it. With \(\phi_i\) the column vector of basis input evaluations at \(i\), use
\[
             G_s=\sum_{\alpha\in I_s}w_\alpha\phi_\alpha\phi_\alpha^\top,
\qquad
     u_\alpha=w_\alpha\phi_i^\top G_s^{-1}\phi_\alpha\quad(\alpha\in I_s),
\]
zero off the ball, and analogously \(v\) for \(j\). Then \(u^\top\Phi=e_i^\top\Phi\), \(v^\top\Phi=e_j^\top\Phi\). Uniformly in all such pairs,
\[
        |u_\alpha|+|v_\alpha|\le C w_\alpha s^{-d},\qquad
                            \|u\|_1+\|v\|_1\le C .
\tag{UC5}
\]
Indeed summing the cellwise comparison (U2) over the cells contained in the midpoint ball bounds \(G_s\) below by a fixed fraction of the continuous Gram on the concentric ball of radius \(s/16\). The coverage uses \(2h\le s/16\). The local norm bound (U1) with outer radius \(s\) now gives \(|\phi_k^\top a|\le C s^{-d/2}|G_s^{1/2}a|\) for the two endpoints and for all midpoint sites. Apply this twice to the inverse Gram and use (UC3). A zero number of sites or a singular \(G_s\) is excluded by that same lower bound.

As in U, replace \([e_i,e_j]=e_ie_j^\top+e_je_i^\top\) by
\[
                      [e_i,v]+[u,e_j]-[u,v],
\]
preserving its action on \(\Phi\). Recurse on generated pairs of distance greater than \(2Kl/3\). Call the resulting signed matrix \(H_{ij}\). Put
\[
    p_\alpha(i)=\mathbf1_{\{i=\alpha\}}+\frac{w_\alpha}{(Kl)^d}.
\]
The pointwise bound replacing an estimate of the total number of pairs is
\[
 |(H_{ij})_{\alpha\beta}|
 \le C(s/l)^A
       \big[p_\alpha(i)p_\beta(j)+p_\beta(i)p_\alpha(j)\big],
\tag{UC6}
\]
where \(A\) is independent of \(K,l,X\). Every contributing endpoint is within \(Cs\) of both target sites, as in U.

To check (UC6), first run the corresponding **oriented** replacement on \(e_ie_j^\top\), using \(e_iv^\top+ue_j^\top-uv^\top\) and adding the transpose only after the recursion. This also handles diagonal contributions with the correct factor. At any nonterminal step each new distribution \(u\) has \(\sum_\gamma|u_\gamma|p_\alpha(\gamma)\le C w_\alpha/(Kl)^d\le C p_\alpha(i)\) by (UC5), and likewise for \(v\). Leaving an endpoint fixed costs a factor one. Induction bounds each oriented contribution in total by a fixed factor per level times \(p_\alpha(i)p_\beta(j)\). The maximum depth is at most a constant plus \(\log(s/l)/\log(8/5)\). The transpose gives (UC6). The support statement follows by summing the geometric decreases in distances.

Replace all original edges with \(s>Kl\), once per unordered pair. The final entries at distances between \(2Kl/3\) and \(Kl\) are unchanged. For a particular short entry \((\alpha,\beta)\) and an original shell \(u l\le s<2u l,\ u=2^jK\), use (UC3) to obtain
\[
       \sum_{i:\ s_{i\alpha}\le Cul} w_i p_\alpha(i)
                    \le C w_\alpha\big(1+(u/K)^d\big).
\]
The same bound holds with \(\beta\), and in the transposed term. By (UC4) and (UC6) the absolute change at \((\alpha,\beta)\), summed over all shells, is at most
\[
     C w_\alpha w_\beta l^{-d}\sum_{j\ge0}
          (2^jK)^A (1+2^{jd})^2 e^{-(2^j K)^2/6}.
\tag{UC7}
\]
The original flow at each affected entry is at least \(c w_\alpha w_\beta l^{-d} e^{-K^2/9}\). For any small \(\epsilon>0\), choose \(K\) large so the bound in (UC7) costs less than \(\epsilon\) of that lower bound. The new symmetric flow \(F\) is nonnegative, has exact input action, and is strictly positive at every pair of distance \(\le Kl\), zero elsewhere. The parameter \(K\) is independent of the oversampling density.

## 5. Both spectral signs without a minimum site mass

For a symmetric flow \(G\), let \(\mathcal E_G^\pm(f)=\frac12\sum G_{ij}(f_i\pm f_j)^2\). The changes on the short pairs are controlled by (UC7). It remains to charge the deleted tails to the original short forms. For the minus sign use the same geodesic paths as in U, **averaging** over the inner nodes of each path. Subdivide the geodesic joining a deleted pair in shell \(u\) into \(O(u)\) segments of lengths at most \(Kl/3\). Take each internal site independently according to the masses \(w\) conditioned on its ball of radius \(Kl/12\) about that division point. Each probability at \(\alpha\) is at most \(C w_\alpha/(Kl)^d\) by (UC3), and all path steps have length at most \(Kl/2\).

The squared difference of the values at the original endpoints is bounded by the number of steps times the sum of squared step differences, hence by the same expression averaged over the random choices. For any internal step its two ends were independently sampled. For the first or last step only its original endpoint was fixed. Thus the coefficient charged to a particular pair \(\alpha,\beta\), counting all steps and both orientations, is at most
\[
       C u^2 \big[p_\alpha(i)p_\beta(j)+p_\beta(i)p_\alpha(j)\big].
\]
Again only original endpoints within \(Cul\) can contribute. Summation exactly as for (UC7), replacing \(A\) by 2, bounds the absolute deleted minus form by \(\epsilon\) times the original short minus form.

For the plus sign, charging to individual diagonals would lose a factor at arbitrarily small masses. Instead partition into the same auxiliary cells. All pairs within a cell are short. For a cell of total discrete mass \(m_\Omega\),
\[
    \frac12\sum_{i,j\in\Omega} w_iw_j(f_i+f_j)^2
        =m_\Omega\sum_{i\in\Omega}w_i f_i^2+
                                \Big(\sum_{i\in\Omega}w_i f_i\Big)^2 .
\]
By (UC4) and \(m_\Omega\asymp h^d\), the original short plus form dominates \(c(h/l)^d\|f\|_w^2\). The absolute deleted plus form is at most \(C\sum_{j\ge0}(2^jK)^d e^{-(2^jK)^2/6}\|f\|_w^2\), by (UC3), (UC4) and \((f_i+f_j)^2\le2(f_i^2+f_j^2)\). Since \(h/l=K^{-2}\), increasing \(K\) again gives the required relative bound.

The two form comparisons and (U3) now give the strict omitted spectral bound for \(Q=D_w^{-1}F\) exactly as in U. Squaring gives \(P=Q^2\). For all \(s_{ij}\le Kl\) the half-step entries lie between \(c_K w_j l^{-d}\) and \(C_K w_j l^{-d}\), with no other positive entries. The upper estimate for \(P\) follows by the row sums. For \(s_{ij}\le Kl/2\) sum over \(k\) in the radius-\(Kl/4\) ball about \(x_i\). Both factors have their lower bounds and (UC3) supplies the intermediate mass, giving \(P_{ij}\ge c_K' w_j l^{-d}\). This proves (UC1) in the small-time case. The support of \(P\) is exactly the square of the geometric radius-\(Kl\) graph including loops.

## 6. Larger steps and the quantifiers

Choose the order \(p\), then the small form error \(\epsilon\) and sufficiently large \(K\), then a positive small-step threshold and the allowed ratio \(\sigma/\ell\). All choices depend only on the fixed data. For steps bounded below use the uniform lower and upper kernel bounds of Section 4 of [UA](atomic_audit_protocols.md), or the fixed spectral truncation in U for static protocols. In UA the lower bound is the positive minimum of the initial heat kernel minus the chosen diagonal-tail bound, and the upper bound follows from the diagonal bound on the heat kernel via Cauchy–Schwarz. Apply the global Gram correction directly to the given Voronoi masses. The uniform \(C^1\) bounds on orthonormal bases there give relative errors \(O(\sigma)\), uniformly in the step. These larger steps have \(\ell\) bounded above and below, so after reducing \(c_0\) and adjusting constants, the claimed bounds hold on the full positive range.

If separation is bounded below by \(\xi\ell\), the number of points within \(C\ell\) of any one point is bounded by packing. Rounding geodesic subdivisions to nearest sites gives the graph upper distance estimate with an additive \(C\ell\), absorbed into the multiplicative constant by the separation for distinct points. The maximum jump gives the converse bound. Without the separation assumption the same proof retains the additive-error estimate. The transition is specified by the construction, rather than inferred uniquely from the sites.
