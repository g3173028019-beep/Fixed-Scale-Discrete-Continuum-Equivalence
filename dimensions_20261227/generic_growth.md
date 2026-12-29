# Infinite heat tails and exponential site growth for generic smooth metrics

## 1. Statement

Let \(M\) be a fixed smooth closed connected manifold of dimension \(d\ge3\), positive Laplacian \(H\) and heat \(K_t=e^{-tH}\) on normalized volume. Put
\[
 \mathcal E_g=\bigcup_{t>0}\operatorname{ran}K_t .
\]
This is a vector space of smooth functions. Products need not remain in it. The word data below use just **one prescribed step** \(\tau>0\); the union is a convenience for the proof because \(H\mathcal E_g\subset\mathcal E_g\). All generic statements concern the smooth topology on the space of Riemannian metrics of \(M\).

**Theorem E.** For a residual set of metrics, for every finite list \(f_1,\ldots,f_b\) of pairwise distinct members of a real orthonormal basis of nonconstant eigenfunctions, and every \(u_i\in\mathcal E_g\),
\[
     \sum_{i=1}^b f_i u_i\in\mathcal E_g
       \quad\Longleftrightarrow\quad
     u_i=c_i+\sum_{j=1}^b a_{ij}f_j,\qquad a_{ij}=-a_{ji}.
\]
In particular multiplication by just **one nonconstant** eigenfunction takes every nonconstant heat-range vector out of the heat range. The residual set works simultaneously at all positive times.

**Growth consequence.** Assume a countably atomic reversible stationary model, with bounded observed functions, intertwines the action on \(1,f_1,\ldots,f_b\) at a fixed positive step and reproduces all stationary tensors with one observed factor at each distinct instant and every positive integer gap. From every site at least \((b+1)^{k-2}\) distinct destinations occur at exactly \(k\) steps for each \(k\ge2\). Thus no positive separation and bounded jumps in a finite-dimensional Euclidean space can realize that protocol. This conclusion holds for a complete first band with one nonconstant eigenfunction. For an arbitrary graph of at most \(D\) other neighbors per vertex we must have \(D\ge b+2\). The full protocol has no order bound. [W+](finite_witness.md) separately treats finite tests at fixed spatial bounds, and [EA](generic_algebra.md) gives the sharp row ranks.

This extends the special smooth warped example of [Chapter 39](../reconstruction_20261226/dimension_count.md) by a different argument. The proof has a local analytic part and a Baire-category part. The latter precludes an open set of metrics having **some** exceptional heat vectors with uniform norm bounds. Those vectors are allowed to change with the metric. No differentiability of their selection is assumed.

## 2. A tensor that cannot be hidden by heat smoothing

We first prove a stronger statement in which even the factors need not be eigenfunctions.

**Lemma E1.** For a residual set of metrics, for every finite collection \(v_i,u_i\in\mathcal E_g\) such that \(w=\sum_i v_i u_i\in\mathcal E_g\), one has the pointwise identity of covariant symmetric tensors
\[
                       \sum_i dv_i\odot du_i=0 .                  \tag{E1}
\]
Here \(\odot\) includes the factor \(1/2\). In particular
\[
                  H w=\sum_i (Hv_i) u_i+v_i(Hu_i)
\]
where both terms are summed over \(i\).

We prove the lemma using high-frequency **metric variations**, not a limit of observation scales. Fix a positive rational \(t\), an integer \(B\ge1\), a length \(b\), and a countable dense list of test patches and tensor components as specified below. First record a uniform estimate.

### Smoothness through the required order for oscillatory metrics

Fix a smooth metric \(g\) and a relatively compact coordinate patch with a coordinate function \(\varphi\) whose differential does not vanish there. Choose \(\chi\in C_c^\infty\) and a smooth real symmetric contravariant tensor field \(A\) on the patch satisfying
\[
                A\,d\varphi=0 .
\]
Use the positive definite contravariant **density** \(D=\sqrt{\det g}\,g^{-1}\) in this chart. Vary it by
\[
 D_N=D+\varepsilon_N\sqrt{\det g}\,\chi A\cos(N\varphi),
              \qquad \varepsilon_N=N^{-p}.
\]
Here \(p\) is a sufficiently large fixed integer. In dimension \(d\ge3\) the compatible volume density is \((\det D_N)^{1/(d-2)}\), which determines a smooth metric for large \(N\), unchanged off the patch. In particular the first-order change of the cometric is unrestricted in trace. With \(G=g^{-1}\),
\[
 G_N=G+\varepsilon_N\chi\cos(N\varphi)\, B+O(\varepsilon_N^2),
        \qquad B=A-\frac{\operatorname{tr}_g A}{d-2}G .
\]
All Taylor errors are uniform on the fixed compact patch. The positive Laplacian is
\(
 H_N=- (\det D_N)^{-1/(d-2)}\partial_i(D_N^{ij}\partial_j).
\)
There is **no term with a factor \(N\)** from differentiating the oscillation because \(A\,d\varphi=0\). Hence both second-order and first-order coefficient differences have \(C^j\) norm \(O_j(\varepsilon_N N^j)\) for \(0\le j\le p\), by smooth composition. The use of the density is essential to controlling the full tensor.

Take \(p>d+10\). If \(z_N\in\operatorname{ran}e^{-tH_N}\) with \(\|e^{tH_N}z_N\|_2\le B\), the following bounds hold for every fixed \(l\ge0\):
\[
 \|H_N^l z_N\|_{H^{p+2}(g)}\le C_l,\qquad
 \|H_N^l z_N\|_{C^3}\le C_l.                                 \tag{E2}
\]
Indeed by the spectral multiplier bound the \(L^2\) norms of every fixed power are bounded independently of \(N\). For each \(0\le j\le p\), the second-order coefficients of \(H_N-H\) are \(O(\varepsilon_N)\) in supremum and the lower-order coefficients and **all** coefficient derivatives through \(j\) are uniformly bounded by the preceding expansion. Apply the fixed smooth elliptic estimate
\(\|v\|_{H^{j+2}}\le C_j(\|Hv\|_{H^j}+\|v\|_2)\)
to \(v=H_N^l z_N\), replacing \(Hv\) by \(H_N v-(H_N-H)v\). The terms containing the two highest derivatives of \(v\) without derivatives on the coefficients have a small coefficient and are absorbed. All others cost at most \(C_j\|v\|_{H^{j+1}}\), which is absorbed by interpolation with \(L^2\). Induction over \(j\), simultaneously for each fixed \(l\), proves (E2). Sobolev embedding gives the second assertion.

In particular \(z_N\), \(H_N z_N\), their first derivatives and all their finite products with one derivative on each factor have uniformly bounded \(H^{p+1}\) norm in fixed local charts, by the Sobolev multiplication theorem. Every such product integrated against a smooth compactly supported amplitude times \(\cos(N\varphi)\) is \(O(N^{-p-1})\), by integration by parts \(p+1\) times in the phase coordinate. With \(\cos(2N\varphi)\) the same bound holds. This is \(o(\varepsilon_N)\). We have used no uniform smooth bounds through order \(p+1\) for the coefficients of \(H_N\) themselves.

### A countable set of closed obstructions

Use a countable atlas of coordinate balls. For each ball use the nonzero rational linear phases in its coordinates, and the symmetric constant matrices \(A\) with rational coefficients and \(A\,d\varphi=0\). Use all smaller closed coordinate balls with rational centers and radii in these charts. For each such test and integers \(b,B,j\ge1\), fix a positive rational \(t\). Declare a metric bad if some \(u_i,v_i,w\), \(1\le i\le b\), satisfy
\[
 w=\sum_i v_i u_i,\quad \|e^{tH}z\|_2\le B\quad(z=u_i,v_i,w),\quad
                B_g:\sum_i dv_i\odot du_i\ge 1/j
\]
on that smaller ball for the last inequality, where \(B_g=A-(\operatorname{tr}_g A)g^{-1}/(d-2)\). The same letter \(B\) without subscript denotes the integer norm bound. Negatives of all matrices are included.

These sets are closed. For smooth convergence of metrics, bounded inverse-heat norms give common estimates for all fixed powers of their Laplacians by the spectral theorem. The ordinary uniform elliptic estimates along a smoothly convergent sequence and compact embedding give a subsequence of witnesses converging in every \(C^k\). For the inverse-heat bound on the limit one may test the finite partial sums of
\[
        \|e^{tH} z\|_2^2
             =\sum_{\ell\ge0}\frac{(2t)^\ell}{\ell!}
                             \langle z,H^\ell z\rangle ,
\]
whose nonnegative terms converge individually for the convergent smooth witnesses and metrics. The series equality, allowing infinity, follows spectrally by monotone convergence. The product and pointwise lower bound also persist.

No bad set has interior. Otherwise fix a metric in an open subset of it, and a nonnegative nonzero smooth cutoff \(\chi\) supported inside the test ball. Use the variations above with its specified \(A,\varphi\), taking \(p\) greater than all the finitely many seminorm orders needed to stay in that open set and \(p>d+10\). Every sufficiently large \(N\) then admits new witnesses. Put \(S_N=\sum_i dv_{i,N}\odot du_{i,N}\). The product identity for \(H_N\) gives
\[
 2G_N:S_N=\sum_i\big((H_N v_{i,N})u_{i,N}
                      +v_{i,N}(H_Nu_{i,N})\big)-H_N w_N .
\]
Integrate against \(\chi\cos(N\varphi)\) in the fixed coordinates. By (E2) the right side, and the contribution on the left from \(2G:S_N\), are \(O(N^{-p-1})\). The remaining leading term is
\[
      2\varepsilon_N \int \chi^2\cos^2(N\varphi)\, B_g:S_N .
\]
Since \(B_{g_N}-B_g=O(\varepsilon_N)\) uniformly and \(S_N\) are bounded, \(B_g:S_N\ge1/(2j)\) on that patch. Thus the displayed term is at least a fixed positive multiple of \(\varepsilon_N\) for all sufficiently large \(N\), using the identity for cosine squared and integration by parts on \(\chi^2\). The remainder is \(O(\varepsilon_N^2)\). This contradicts the equality. In particular there is no interchange of differentiation with a selection of heat vectors.

A nonzero symmetric covariant tensor \(S\) at a point is detected by some test. Indeed the linear map \(A\mapsto B_g\) on symmetric contravariant tensors is invertible: it preserves the trace-free subspace and acts by \(-2/(d-2)\) on scalar cometrics. Matrices \(a\otimes a\) for rational vectors \(a\) span, and each annihilates a nonzero rational covector. Continuity gives a smaller ball and positive bound after a sign choice. Taking a common smaller rational \(t\) for any finite list in \(\mathcal E_g\) proves E1 outside the countable union of the closed bad sets.

## 3. From tensor cancellation to independence

We use the classical generic simplicity of the scalar Laplacian on a closed connected smooth manifold. An elementary proof of the needed density for unrestricted metrics is as follows. In a repeated positive eigenspace choose two orthonormal real eigenfunctions \(f,h\). In any trace-free infinitesimal cometric direction \(B\) the off-diagonal entry of the first variation matrix of the eigenvalue cluster is \(\int B(df,dh)\) since volume has zero first variation. The spectral projection and a smooth local frame for the isolated finite cluster follow by the Riesz contour formula as in [the previous finite-protocol proof](../reconstruction_20261226/finite_ambiguity.md). This variation formula follows by differentiating the Dirichlet forms in that frame and subtracting the eigenvalue times the derivative of the inner product. Moving-frame terms cancel. By unique continuation neither gradient vanishes on any open set: otherwise the eigenfunction is constant, hence zero on that set. On the intersection of their regular open dense sets \(df\odot dh\) is nonzero and has rank at most two, hence is not proportional to the metric when \(d\ge3\). A localized trace-free \(B\) gives a nonzero off-diagonal, so the variation matrix is not scalar. The finite symmetric matrix of the restricted operator differs from a scalar matrix by a linear term with at least two distinct eigenvalues plus a smaller error, splitting the cluster. Apply this finitely often to separate any finite prefix with its boundary cluster, preserving other gaps. Openness and a countable intersection give simplicity. For references to the general results see [the earlier generic proof](../reconstruction_20261226/generic_probe.md). The common residual class includes both E1 and simplicity.

Let \(\phi_i\) denote the complete real orthonormal eigenbasis, with \(\phi_0=1\), \(H\phi_i=\lambda_i\phi_i\). First consider a finite relation
\[
            \sum_{i\le j,\ i>0} c_{ij}\,\phi_i\phi_j\in\mathcal E_g .
\]
By E1, applying \(H\) simply weights each coefficient by \(\lambda_i+\lambda_j\) without a cross term. Iterate, since every such application stays in \(\mathcal E_g\). Polynomial interpolation in the distinct sums shows that every fixed-sum subcombination lies in \(\mathcal E_g\) and its symmetric gradient tensor vanishes. Write \(\Lambda=\lambda_i+\lambda_j\) for that sum.

**Divergence identity.** If \(S=\sum c_{ij}d\phi_i\odot d\phi_j=0\) in such a group, taking its divergence and subtracting one half the differential of its trace gives
\[
             \sum c_{ij}(\lambda_i\phi_i d\phi_j+
                          \lambda_j\phi_j d\phi_i)=0 .
\]
This follows by the product rule and the symmetry of each Hessian with the convention \(\operatorname{div}\nabla=-H\). Taking another divergence gives
\[
          \sum c_{ij}\lambda_i\lambda_j\phi_i\phi_j
                            =(\Lambda/2)\operatorname{tr}S=0.
\]
This identity can be fed back into E1 to multiply the coefficients by \(\lambda_i\lambda_j\) again. With fixed sum, distinct unordered pairs of positive simple eigenvalues have distinct products. Vandermonde interpolation, with the products all nonzero, implies each individual \(c_{ij}\phi_i\phi_j=0\), hence \(c_{ij}=0\) by unique continuation. No nonresonance of pair sums has been used.

For Theorem E take \(v_i=f_i\) and \(u_i\) as stated. Denote the integral-normalized eigenfunctions by their actual indices and write \(u_i=\sum_j b_{ij}\phi_j\). The same product rule induction yields, pointwise,
\[
      H^k w=\sum_i f_i (H+\lambda_i)^k u_i,\qquad
      \sum_i df_i\odot d((H+\lambda_i)^k u_i)=0
                           \quad(k\ge0).
\]
In particular the tensor-valued series
\[
       \sum_{i,j>0} b_{ij}\,df_i\odot d\phi_j\,
                                  e^{-z(\lambda_i+\lambda_j)}
\]
with the first index restricted to the given finite list is analytic on a half-plane containing zero. Indeed \(b_{ij}\) have a common positive exponential square-summability weight, derivative norms of eigenfunctions grow at most polynomially by elliptic estimates and Sobolev embedding, and the positive-time heat trace is finite. Every derivative at zero vanishes. Thus the series vanishes. Separate the distinct sums by taking out the smallest exponential with a nonzero coefficient, which cannot cancel with the remaining series as real \(z\) increases. This gives the tensor cancellation for each finite fixed-sum group. The divergence argument above then gives zero for all the symmetric pair coefficients, after setting missing first-index coefficients to zero. This is exactly \(u_i=c_i+\sum a_{ij}f_j\) with \(a\) skew. Conversely such a list cancels by symmetry. This proves Theorem E.

## 4. From the identity to every microscopic ball

For a given fixed step \(K=K_\tau\), put \(V=\operatorname{span}\{1,f_1,\ldots,f_b\}\) and
\(B_i=M_{f_i}K,\ B_0=K\). The isometry from the reached continuum space to the atomic space is forced by joining half words. Its adjoint on a normalized evaluation at site \(x\) gives \(h_x=U^*(\mathbf 1_x/w_x)\) with \(\int h_x=1\). The adjoint relation of the positive-gap theorem implies that every length-\(k\) word in the \(B_i\) applied to \(h_x\) belongs to a space of dimension at most the number of distinct destinations after exactly \(k\) steps. Concretely one applies the corresponding multipliers times the transition on the atomic side to \(\mathbf1_x/w_x\), then \(U^*\); reversibility ensures exactly the stated support bound. The source reached space is reducing for the heat and probe multiplication by heat injectivity, so these calculations hold inside it even if it is smaller than the whole smooth Hilbert space.

For a vector space \(D\) meeting \(V\) only in zero, the image \(\sum_{i=0}^b B_iD\) is a direct sum meeting \(V\) only in zero. Indeed if \(\sum B_i u_i\in V\), then \(\sum_{i\ge1}f_i Ku_i\in\mathcal E_g\). Theorem E makes every \(Ku_i,\ i\ge1\), lie in \(V\). Invariance, invertibility there and injectivity of \(K\) give \(u_i\in V\), hence zero. The same follows for \(u_0\). Therefore each further letter multiplies the dimension by \(b+1\). If \(h_x\notin V\) start directly with this vector. Otherwise if \(h_x\) is nonconstant, \(B_1 h_x\notin V\) by Theorem E applied to \(f_1 Kh_x\). If it is constant, two applications of \(B_1\) suffice. This proves the growth bound for every site. A degree-\(D\) graph has at most \(1+D\sum_{i=0}^{k-1}(D-1)^i\) vertices in its radius-\(k\) ball, so \(D\ge b+2\). In an \(a\)-separated subset of \(\mathbb R^n\) with jumps bounded by \(L\), disjoint radius-\(a/2\) balls give
\[
                  (b+1)^{k-2}\le (1+2kL/a)^n .
\]
For each finite \(n,L\) this is impossible at a sufficiently large finite \(k\). No limit of spaces or of observation steps defines the contradiction.

**Scope.** The argument assumes an unrestricted space of smooth Riemannian metrics. The residual class need not contain homogeneous metrics, a family with a fixed symmetry, or any real-analytic metric. There is no universal linear function \(n(d)\) valid independently of geometric and observational hypotheses. When \(d=4\), the contrast with the flat torus whose labels admit finite-width products is especially concrete.
