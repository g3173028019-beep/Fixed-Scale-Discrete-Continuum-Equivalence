# Fractal forecasts from a whole eigenspace

At a single heat step, the joint forecast of a degenerate slow band can encode a full shift, have a noninteger dimension just below the band multiplicity, or fill an open set. In the last case a typical forecast in the sense of Baire category has a Cantor set of possible pasts. All distances below are ordinary Euclidean distances between probability vectors.

## One observation per time

Use the [all-order observation record](prediction.md). Take an orthonormal basis \(f=(f_1,\ldots,f_m)\) of the whole first positive eigenspace on a closed connected Riemannian manifold with probability volume. More generally work on a closed subspace containing the constants, invariant under the heat step \(K\) and the multipliers \(f_i\), where
\[
 L^2_{\rm used}=\mathbb R1\oplus E\oplus H,\qquad
 K=1\oplus r I_E\oplus T,\qquad \|T\|<r<1,\qquad E=\operatorname{span}(f).
\]
Thus the slow eigenvalue may have any finite multiplicity \(m\). All the \(f_i\) are bounded real centered eigenletters.

Fix an integer \(q\ge2\). Let the digit set consist of \(q\) equally spaced, centered real numbers of variance one under the uniform law. The spacing is \(\Delta=\sqrt{12/(q^2-1)}\). Take their Cartesian power in \(m\) coordinates, allowing each coordinate an extra fixed scale \(w_i>0\), by default \(w_i=1\). Denote this alphabet by \(S\), its size by \(N=q^m\), coordinate spacings by \(\Delta_i=w_i\Delta\), and extreme digits by \(\pm d_i=\pm(q-1)\Delta_i/2\).

Given a continuum state \(X\), use **one** draw with probabilities
\[
                  \Pr(s\mid X)=N^{-1}(1+\epsilon\,s\cdot f(X)),
                   \qquad s\in S .
\]
The likelihood is affine even for a vector of digits. Multiplying independent same-time binary likelihoods would require additional moments. Here the probability of each word is the expectation of the product of its likelihoods along the stationary heat chain. Expansion and deletion of constant letters use only listed positive gaps and their sums. Hence the law, its cylinder ratios and its forecast support \(Y\) are common to every exact comparison. Choose \(\epsilon>0\) small enough for strict positivity. Implementation on a particular microscopic chain can require a smaller strength, as in the [binary case](prediction.md).

## Transition theorem

Fix \(q,r,w\). For all sufficiently small positive \(\epsilon\), the following statements hold.

1. **If \(qr<1\)**, the forecast is a homeomorphic encoding of the full one-sided \(N\)-shift. Deleting the most recent symbol is locally expanding with topological entropy \(m\log q\). With \(D=\dim_H Y\),
   \[
               D=\frac{m\log q}{|\log r|}+O(\epsilon^p),
               \qquad
               p=\begin{cases}2&\text{if }\int f_i f_j f_k=0\text{ for all }i,j,k,\\
                               1&\text{otherwise.}\end{cases}
   \]
2. **If \(qr>1\)**, \(Y\) is the closure of a nonempty open set in its \(m\)-dimensional affine hull. A residual subset of \(Y\) has Cantor fibers under the map from pasts to forecasts.
3. **If \(qr=1\)**, put \(C_i=(\int f_i f_j f_k)_{jk}\) and
   \[
       \gamma=\sum_{i=1}^m w_i^2
                \left[1+\frac{\operatorname{tr}(C_i^2)-(\operatorname{tr} C_i)^2}{2}\right].
   \]
   Then \(D\ge m-O(\epsilon^p)\). When \(\gamma>0\),
   \[
               D\le m-\frac{\gamma}{\log q}\epsilon^2+O(\epsilon^3).
   \]
   Thus for \(\gamma>0\) the support at the nominal tiling threshold has zero \(m\)-volume and noninteger dimension for small positive strength. In particular, for zero cubic tensor, \(m-D=\Theta(\epsilon^2)\). This conclusion concerns dimension. The critical coding need not be assumed injective.

If \(\sum_j f_j^2\) is constant, as for a full eigenspace on a homogeneous manifold, each \(\operatorname{tr}C_i=0\), giving \(\gamma\ge\sum_i w_i^2\). In general one can choose coordinates with the trace functional \(a\mapsto\operatorname{tr}\sum a_i C_i\) supported in the last coordinate. Taking \(w_m\) small if needed makes \(\gamma>0\) for \(m\ge2\). For \(m=1\) it equals \(w_1^2\). The theorem uses a gap below the entire slow space. There is no simplicity assumption inside it.

**What recovers multiplicity?** The affine dimension of \(Y\) is exactly \(m\) in every regime. This test also works with an arbitrary finite alphabet, baseline probabilities \(b_s>0\), and likelihoods \(b_s(1+\epsilon\,u_s\cdot f)\) with \(\sum b_s u_s=0\) and the \(u_s\) spanning \(E\). Indeed the centered lag-one joint probability matrix has entries
\[
   \Pr(s_0=s,s_1=t)-b_sb_t=\epsilon^2 r b_sb_t\,u_s\cdot u_t .
\]
Its rank is \(m\). Each row is an average of centered next-forecast vectors weighted by the current symbol indicator. All centered forecasts lie in the range of \(a\mapsto (b_s u_s\cdot a)_s\), also of rank \(m\). This proves the assertion without using the number of labels as a dimension estimate. The geometry adds a different fact. At fixed \(r\), a separated readout has limiting dimension proportional to this multiplicity, even while its diameter vanishes.

## The filter and two uniform estimates

Write the predicted density as \(1+\epsilon v\), \(v=A\cdot f+B\), \(B\in H\), \(A\in\mathbb R^m\). After drawing \(s\), normalize and propagate one step. Denote the two coordinates of the new \(v\) by \(F_s(v)=(\alpha_s,\beta_s)\). With \(Q\) projecting to \(H\), put \(C_s=\sum_i s_i C_i\), \(D_s a=Q[(s\cdot f)(a\cdot f)]\), \(G_s B=Q[(s\cdot f)B]\). Then
\[
\begin{split}
 h_s&=1+\epsilon^2 s\cdot A,\qquad
 \alpha_s=\frac r{h_s}[A+s+\epsilon(C_s A+D_s^* B)],\\
 \beta_s&=\frac{T}{h_s}[B+\epsilon(D_s A+G_s B)],\qquad
 p_s(v)=N^{-1}(1+\epsilon^2 s\cdot A).
\end{split}                                                     \tag{1}
\]
The forecast vector is an injective affine image of \(A\). We henceforth work in \(A\) coordinates.

On a sufficiently large fixed centered \(L^2\) ball the maps are strict contractions with a common constant \(\kappa<1\). At strength zero they have derivative \(r I\oplus T\) and map the ball strictly inside itself. Bounded multiplication gives uniform \(C^1\) convergence there. For past \(z=(s_0,s_1,\ldots)\), newest first, the limit of \(F_{s_0}\cdots F_{s_{k-1}}(0)\) is continuous, agrees with the limit of finite cylinder ratios in forecast coordinates, and its full image gives the stationary support by positivity of every cylinder. Uniformly,
\[
        B(z)=O(\epsilon),\qquad
        A(z)=\sum_{j\ge0}r^{j+1}s_j+O(\epsilon^p).                 \tag{2}
\]
The fast bound follows by iteration of the second component. Substitution into the first gives (2).

For two points in the ball let \(J=|\delta A|-L\epsilon\|\delta B\|\) for a sufficiently large fixed \(L\). Under any common symbol,
\[
                 J'\ge (r-c\epsilon^p)J .                        \tag{3}
\]
Indeed the four derivative blocks in order are \(rI+O(\epsilon^p)\), \(O(\epsilon)\), \(O(\epsilon)\), \(T+O(\epsilon)\). Integrating on a segment gives (3) by taking \(L(r-\|T\|)\) larger than the off-diagonal constants and then taking \(\epsilon\) small. The same blocks imply invariance of the narrow cone \(\|\delta B\|\le L\epsilon|\delta A|\), after enlarging \(L\) if necessary. On this cone the slow distance changes by factors between \(r-c\epsilon^p\) and \(r+c\epsilon^p\).

## Separation and the critical lower bound

For \(qr<1\) the affine sums in (2) for different first digits in coordinate \(i\) differ there by at least \(r\Delta_i(1-qr)/(1-r)\). Thus the first split is separated and in the narrow cone. Common prefixes preserve it. Cylinder covers and uniform symbolic masses bound \(D\) between \(\log N/|\log(r-c\epsilon^p)|\) and \(\log N/|\log(r+c\epsilon^p)|\). The cone also proves local expansion of deletion. Compactness and injectivity give the conjugacy.

At \(qr=1\), restrict every coordinate sequence to runs of identical digits of length less than \(k\). For a first difference in coordinate \(i\) the worst opposing tails of adjacent digits would touch in (2) at zero strength. In the next \(k\) positions each such tail misses its opposing extreme at least once. The affine gap is therefore at least \(2\Delta_i q^{-(k+1)}\). Choose the largest \(k\) with \(q^{-k}\ge C\epsilon^p\), for a sufficiently large constant \(C\). Equations (2) and (3) give \(J\ge c_0 q^{-k}>0\) at every first split and a lower bound \(c_0 q^{-k}(r-c\epsilon^p)^j\) on distance after a common prefix of length \(j\).

In one coordinate choose each new digit uniformly among the \(q-1\) alternatives, with the first digit uniform among all \(q\). Independently choose each run length \(a\in\{1,\ldots,k-1\}\) with probability \((q-1)\lambda^{-a}\), where the sum of these probabilities is one. Thus \(\lambda=q-(q-1)\lambda^{-(k-1)}=q-O(q^{-k})\), the latter bound following by testing \(q-C_q q^{-k}\) in the sum for large fixed \(C_q\). A specified prefix of length \(j\) has mass at most \(C_k\lambda^{-j}\), by multiplying the complete-run probabilities and bounding the incomplete final run. The product over \(m\) coordinates and the distance bound give
\[
       D\ge\frac{m\log\lambda}{|\log(r-c\epsilon^p)|}
          \ge m-O(\epsilon^p).
\]
The construction sacrifices rare long runs, allowing first-split gaps of order \(\epsilon^2\) when the cubic tensor vanishes.

## Projective cylinders and the critical upper bound

For a word \(u\) of length \(j\), let \(a_u(v)\) be the slow projection of \(F_u(v)\). Composition of affine fractions with scalar denominators yields the exact formula
\[
       a_u(v)=a_u(0)+\frac{L_u A+M_u B}{1+b_u(v)},\qquad
       (L_u,M_u)=D a_u(0),\qquad \|b_u\|=O(\epsilon^2).             \tag{4}
\]
Here \(b_u\) is linear. The full denominator is the product of the successive \(h_s\). Its logarithm has derivative bounded by \(C\epsilon^2\sum_{\ell\ge0}\kappa^\ell\) by contraction, proving the bound after dividing by its value at zero. In particular \(1+b_u(v)\ge1/2\) on the ball, uniformly in \(u\).

The image of the horizontal tangent space under successive derivatives is a graph \(B=W A\), \(\|W\|\le L\epsilon\), by the narrow cone and invertibility in the slow coordinates. The same argument for the adjoint derivatives in reverse order gives
\[
     \sigma_{\min}(L_u)\ge (r-c\epsilon^p)^j,\qquad
     \|L_u^{-1} M_u\|\le L\epsilon .                              \tag{5}
\]
For the second claim apply the adjoint product to \((a,0)\) and use \(\|M_u^*a\|\le L\epsilon|L_u^*a|\). By (4) each projected cylinder lies in a translate of \(L_u\) applied to a fixed Euclidean ball. This control uses the scalar denominator at arbitrary depth.

At a given state \(v\) and tangent graph \(W\), the slow Jacobian matrix for appending a new update on the left is
\[
        R_s=\frac r{h_s}
             [I+\epsilon C_s+\epsilon D_s^* W
                         -\epsilon^2(\alpha_s/r)s^\top].
\]
Its determinant is positive for small strength. Averaging over the uniform digits, **holding \(v,W\) fixed**, gives
\[
     \frac1N\sum_s \det R_s
             =r^m[1-\gamma\epsilon^2+O(\epsilon^3)].               \tag{6}
\]
Indeed the terms linear in \(C_s,D_s^*W\) average to zero. The denominator contributes \(-m\epsilon^2 s\cdot A\), also centered. The rank-one term contributes \(-\epsilon^2 s\cdot(A+s)\) to second order. The remaining determinant term is \(\epsilon^2[(\operatorname{tr}C_s)^2-\operatorname{tr}(C_s^2)]/2\). Use \(\mathbb E s_i s_j=w_i^2\delta_{ij}\). All errors are uniform since \(W=O(\epsilon)\).

Determinants multiply on the successive tangent graphs starting with \(W=0\) at \(v=0\). Summing over extensions using (6) yields
\[
          \sum_{|u|=j}|\det L_u|
            \le \left[(qr)^m(1-\gamma\epsilon^2+C\epsilon^3)\right]^j
            =: Q_\epsilon^j .
\]
Let \(\eta=r-c\epsilon^p\). By (5) each ellipsoid has semiaxes at least a fixed multiple of \(\eta^j\), after fixing the enclosing ball radius. Gridding in principal coordinates covers it by at most \(C'|\det L_u|\eta^{-jm}\) balls of radius \(C'\eta^j\). Thus the total \((m-\delta)\)-cost tends to zero for \(Q_\epsilon\eta^{-\delta}<1\). At \(qr=1\), \(\gamma>0\), this proves \(D\le m+\log Q_\epsilon/|\log\eta|\), giving the stated upper bound. The same proof gives zero volume for \(r=1/q+c_*\epsilon^2\) with \(c_*<\gamma/(mq)\), for a heat family with the gap uniform near the critical step.

## Interior and many compatible pasts

Suppose \(qr>1\). Choose
\[
       \Delta_i/2<a_i<rd_i/(1-r),\qquad
       C=\prod_i[-a_i,a_i],\qquad \mathcal B=\{B:\|B\|\le R\epsilon\}.
\]
On \(C\times\mathcal B\) the fast component stays in \(\mathcal B\) by (1) for large fixed \(R\). The ball used earlier may be chosen to contain this rectangle. For every \(x\in C\) there is a digit \(s\) with \(x/r-s\) in the interior of \(C\) by a uniform margin, since the digit intervals overlap and extend past the endpoints. Near a point \(x_*\) obtained by multiplying a vector of central adjacent digit midpoints by \(r\), this holds for at least two distinct digits. The point lies inside \(C\).

Consider any target graph \(A=g(B)\) over \(\mathcal B\) taking values in \(C\) with Lipschitz constant \(\le L'\epsilon\). Choose \(s\) by the preceding rule for \(x=g(0)\). Its preimage contains a graph over the same fast ball, obtained for each \(B\) by solving
\[
      A=r^{-1}\{g(\beta_s(A,B))-[\alpha_s(A,B)-r(A+s)]\}-s .
\]
The right side is a contraction in \(A\) of order \(O(\epsilon^p)\) and maps \(C\) into itself since it differs from \(x/r-s\) by \(O(\epsilon^p)\). The resulting graph has Lipschitz constant at most
\[
       \frac{L'\epsilon(\|T\|+O(\epsilon))+O(\epsilon)}
            {r-O(\epsilon^p)}\le L'\epsilon
\]
for large fixed \(L'\) and small strength. Repeated selection gives a past hitting the original graph. Indeed at depth \(j\) start on the last graph and compose the chosen maps. The result lies on the first graph and differs from the composition started at zero by \(O(\kappa^j)\). Constant target graphs therefore give \(C\subset Y\).

This argument persists after **any** prefix \(u\). For a target \(y\) near \(a_u(x_*,0)\) write \(\xi=L_u^{-1}(y-a_u(0))\). By (4) its pullback solves
\[
            A=\xi(1+b_u(A,B))-L_u^{-1}M_u B .
\]
At the central target, \(\xi=x_*+O(\epsilon^2)\). By (4) and (5), in a neighborhood of that target this equation gives an admissible graph with center in the overlap region, enlarging \(L'\) once. Thus for each prefix a nonempty open ball lies in at least two different child images. Its radius may depend on the prefix.

Write \(Y_u\) for a closed cylinder image. The union \(O_u\) of these open overlap balls for all descendants of \(u\), including \(u\), is dense in \(Y_u\) since cylinder diameters shrink uniformly. For the empty word this gives \(Y=\overline{\operatorname{int}Y}\). Each \(Y_u\setminus O_u\) is closed and nowhere dense in \(Y\). Outside their countable union, every prefix of every compatible past admits a further split for the same forecast. The fiber is compact, zero-dimensional and has no isolated point, hence is a Cantor set. The argument gives a category statement, with no assertion about stationary or volume-typical fibers.

For a heat family near \(r=1/q\), take each \(a_i\) halfway between its two displayed bounds. The margin in the inverse digit selection is then bounded below by a positive constant times \(r-1/q\), both for the whole box and at the chosen overlap point. All perturbations of the graph centers are \(O(\epsilon^p)\) uniformly there. Hence interior holds for \(r-1/q>C\epsilon^p\) with a sufficiently large fixed \(C\). In the zero-cubic case, combined with the volume estimate, this confines the onset of interior above \(1/q\) to a window of order \(\epsilon^2\). Monotonicity inside the window is open.

## Consequence for the four-torus

On the square torus of period \(2\pi\), the full first band consists of \(\sqrt2\cos x_j,\sqrt2\sin x_j\) in each coordinate. For dimension four, \(m=8\), \(r=e^{-t}\) and \(\|T\|=r^2\). Simultaneous translation by \(\pi\) reverses the entire band, so the cubic tensor vanishes. With binary digits of unit scale at \(t=\log2\),
\[
              8-C\epsilon^2\le D
                    \le 8-\frac8{\log2}\epsilon^2+O(\epsilon^3).
\]
These forecasts exist on the common record of [five-dimensional fixed-spacing comparisons](../dcet22/hom_low.md). Their dimension can exceed seven although the continuum has dimension four and the sites occupy five coordinates. It measures temporal information visible through the eigenspace.

For any one listed step, a sufficiently large \(q\) gives interior. Using binary digits and a sufficiently large integer multiple of the same gap gives a separated forecast. The readout and sampling schedule are choices. Once chosen, the geometry is fixed by the shared words. In particular the critical loss of volume comes from normalization and the band's multiplication tensor even though the leading affine series tiles a box. None of these arguments changes the microscopic spacing.
