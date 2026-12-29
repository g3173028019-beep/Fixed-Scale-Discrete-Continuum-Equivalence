# Generic squares of eigenfunctions and the boundary of scalar observation

26 December 2026 · Independent check of the local variation argument

The proof of generic square cyclicity in [the single-probe note](generic_probe.md) holds in dimension at least three. The principal additional result here is **Theorem F**. For one generic real eigenfunction, one sequence of sixth-order correlations characterizes *all* closed connected smooth competitors as minimal-fiber Riemannian submersions onto the source, even with an arbitrary bounded real probe on the competitor. Five insertions suffice if both probes satisfy the cyclicity and separation hypotheses. Each sequence uses one integer parameter, all gaps strictly positive and asymptotically equal, with no assumption about additive resonances of the spectrum.

Sections 1–3 verify cyclicity, include surfaces and prove separation at critical points. Sections 4–6 give the reconstruction and the precise one-sided result. Section 7 proves further generic nonvanishing, including every positive-eigenfunction triple in dimension four. Section 8 rules out a fixed finite transition for the same unbounded schedule, even allowing nonreversible finite dynamics. These are statements about exact data at unbounded waiting times. No stability or finite sampling threshold is inferred.

## 1. The generic cyclicity claim survives the variation check

Use the positive Laplacian on a fixed smooth closed connected manifold of dimension \(d\ge3\). Fix two positive eigenvalue indices and restrict to an open set of metrics where those eigenvalues are simple. Real eigenvectors \(f,h\) of eigenvalues \(\alpha,\beta\) can be chosen locally with fixed signs and normalized in probability volume. The vanishing of \(\int f^2h\) is sign independent.

**Claim.** The vanishing set has empty interior in this simple-spectrum neighborhood.

**Checked proof.** Suppose the integral vanishes throughout an open set. At a metric there define

\[
 u=(\Delta-\alpha)_{\rm red}^{-1}(fh),\qquad
 v=(\Delta-\beta)_{\rm red}^{-1}(f^2),
\]

where the inverse is on the orthogonal complement of the relevant eigenspace. Both right sides are orthogonal to the respective omitted eigenvectors by the same vanishing integral. Vary the cometric by a symmetric contravariant tensor \(B\) of zero metric trace. The probability volume is stationary to first order, and

\[
 \langle a,\dot\Delta b\rangle=\int B(da,db).
\]

Differentiate the two eigenfunction equations, pair against \(u,v\), and use their orthogonality to eliminate the eigenvalue derivatives. The result is

\[
 0=-\int \left\langle B,\,2df\odot du+dh\odot dv\right\rangle .
\]

Arbitrary localized trace-free \(B\) imply the covariant tensor in the integrand is pure trace. It vanishes on a common nonzero kernel vector of \(df,dh\) because \(d\ge3\). Thus its trace factor is zero everywhere.

For identical indices choose \(h=f\), so \(u=v\). On the nonempty regular set of \(f\) the tensor identity forces \(du=0\), which contradicts \((\Delta-\alpha)u=f^2\) on any connected regular patch. For different indices, if \(df,dh\) are independent on a patch, expand in a coframe beginning with these two forms. The tensor identity gives \(du=c\,dh,\ dv=-2c\,df\). Taking exterior derivatives makes \(dc\) proportional to both independent forms, hence zero. Locally \(u=ch+C\), so \(fh=c(\beta-\alpha)h-\alpha C\). This polynomial cannot vanish as an identity on an open set of the \((f,h)\)-plane.

Consequently \(dh\wedge df=0\) for **every metric of the alleged open set**. On a regular coordinate box for \(f\), \(h=H(f)\). One can choose the box with \(h\ne0\) by unique continuation. If \(H''\) vanished identically there, \(H\) would be affine and the distinct positive eigenvalues would force \(h=0\) there. Shrink around a point with \(H''\ne0\). Then

\[
 |df|^2=\frac{\alpha f H'(f)-\beta H(f)}{H''(f)}
 \tag{1}
\]

is constant along local levels.

Here is the exact perturbation needed for the last contradiction. Use \(s=f\) as the first coordinate. Keeping \(s\) fixed, integrate the positive volume density in one transverse variable to arrange that the volume form is Lebesgue in the box. Write the cometric there as

\[
 A=\begin{pmatrix}a&b^T\\ b&S+bb^T/a\end{pmatrix},
 \qquad a>0,\quad S>0.
\]

For a compactly supported bump \(\chi\), take \(W=(\partial_{y_1}\chi,-\partial_s\chi,0,\ldots,0)\). Its divergence is zero and its first component can be nonconstant along a chosen level in the smaller box. Replace

\[
 a\mapsto a_\eta=a+\eta W^s,\quad
 b\mapsto b_\eta=b+\eta W^{\rm tr},\quad
 S\mapsto S_\eta=(a/a_\eta)^{1/(d-1)}S,
\]

where \(W^{\rm tr}\) is the transverse part, and rebuild the matrix in the same block form. For small real \(\eta\) it remains positive, agrees with the original outside the compact support and has the identical determinant \(a\det S\). The first column changes by \(\eta W\), so \(\Delta_\eta f=-\partial_i A_\eta^{is}=\alpha f\) exactly. Its normalization and index are unchanged. The other simple eigenfunction \(h_\eta\) converges in \(C^2\) on the box and by the open-set implication above it still depends only on \(s\). Its second derivative in \(s\) stays nonzero on a smaller closed box. Equation (1) for this new metric contradicts the chosen transverse variation of \(a_\eta=|df|_\eta^2\). This proves the claim. \(\square\)

**Dependencies and scope.** The proof needs smooth local perturbation theory for isolated simple eigenvalues, elliptic regularity, unique continuation of scalar eigenfunctions, and generic simplicity to pass from a fixed pair to all indices by Baire category. It does not require transversality of critical points. It applies to unrestricted metrics, with volume normalization harmless. It makes no generic claim in a prescribed finite-dimensional family of metrics. For a real \(f\), the omitted constant spectral projection of \(f^2\) is always nonzero. Thus at a simple-spectrum metric satisfying the simultaneous conclusions, \(f^2\) is cyclic for \(e^{-\tau\Delta}\) by the spectral theorem at any fixed \(\tau>0\).

In particular five-insertion data determine the full operator pair \((e^{-\tau\Delta},M_f)\) up to unitary equivalence **when both realizations have this cyclicity**. A single real probe does not separate all points of a compact manifold of dimension greater than one. Upgrading operator equivalence to geometric equivalence needs a separate argument. If cyclicity holds on only one side, the five-insertion proof gives a compression of the other multiplier.

## 2. The missing surface case by a second conformal variation

In dimension two the common-kernel argument in Section 1 fails when \(df,dh\) are independent. The conformal variation has an additional useful property in this dimension. It contains no derivatives of the perturbation. This yields another pointwise identity by differentiating the first stationarity equation.

**Theorem A.** On a smooth closed connected surface, for any two simple positive eigenvalue indices the zero set of \(\int f^2 h\) has empty interior even among smooth metrics in a fixed conformal class. Hence the simultaneous generic square-cyclicity conclusion also holds on surfaces.

**Proof.** Suppose vanishing holds on an open set in a conformal class and use the reduced solutions \(u,v\) of Section 1 at every metric there. Under \(g_\eta=e^{\eta w}g\), the two-dimensional identities are \(\dot\Delta=-w\Delta\) and \(\dot\mu=(w-\int w\,d\mu)\mu\) for probability volume. This time the first variation for arbitrary \(w\) gives the pointwise equation

\[
 S=f^2h+2\alpha fu+\beta hv=0 .
 \tag{2}
\]

The normalization correction to the integral vanishes by the assumption. In particular (2) holds at every nearby conformal metric under consideration.

In any coordinate chart take real smooth \(w_j=\chi\cos(jx_1)\) with compactly supported smooth \(\chi\), extended by zero. They converge weakly to zero in \(L^2\), and \(w_j^2\) converges weakly to \(\chi^2/2\). A dot below denotes the separate derivative at \(\eta=0\) in direction \(w_j\). No common positive interval of perturbation sizes is required.

The eigenvalue derivatives \(\dot\alpha,\dot\beta\) tend to zero, since for example \(\dot\alpha=-\alpha\int w_j f^2d\mu\). The four derivatives \(\dot f,\dot h,\dot u,\dot v\) tend to zero in \(H^1\). Here are the details. The equation

\[
 (\Delta-\alpha)\dot f=\alpha w_j f+\dot\alpha f
\]

has weakly null right side in \(L^2\). The reduced inverse maps bounded \(L^2\) sets to bounded \(H^2\) sets and is compact into \(H^1\). Its omitted component is controlled by differentiating \(\|f\|^2=1\), giving \(\langle f,\dot f\rangle=-\tfrac12\int (w_j-\overline w_j)f^2\,d\mu\), where \(\overline w_j=\int w_j\,d\mu\). The same reasoning applies to \(h\). Next

\[
 (\Delta-\alpha)\dot u=w_j\Delta u+\dot\alpha u+\dot f h+f\dot h .
\]

Its right side is weakly null in \(L^2\). Differentiating \(\langle f,u\rangle=0\) makes the omitted component tend to zero. The identical argument with right side \(w_j\Delta v+\dot\beta v+2f\dot f\) works for \(\dot v\). Thus for each \(p=f,h,u,v\),

\[
 \Delta\dot p=w_j\Delta p+o_{L^2}(1).
 \tag{3}
\]

Differentiate the pointwise identity (2) and apply the **fixed** Laplacian to \(\dot S=0\). In each product the terms with at most one derivative of a dotted function vanish in \(L^2\) by the preceding estimates. From (3) the surviving terms are

\[
 0=2w_j\left[(2\alpha+\beta)f^2h+
                 2\alpha^2 fu+\beta^2 hv\right]+o_{L^2}(1).
\]

Taking squared norms and using the weak limit of \(w_j^2\) for arbitrary \(\chi\) makes the bracket identically zero. Subtract \(\alpha\) times (2). The result is

\[
 (\alpha+\beta) f^2 h+\beta(\beta-\alpha)hv=0 .
\]

If \(\alpha=\beta\), simplicity gives \(h=\pm f\), an immediate contradiction. Otherwise divide by \(h\) on its dense nonzero set and extend by continuity. We obtain \(v=-(\alpha+\beta)f^2/[\beta(\beta-\alpha)]\). Substitution in \((\Delta-\beta)v=f^2\) gives \(\Delta(f^2)=2\alpha\beta f^2/(\alpha+\beta)\), impossible after integration. This proves the assertion. \(\square\)

The high-frequency test here concerns variations of an already smooth candidate metric. It is a proof of genericity. The observed heat step, the discrete sample scale and the number of insertions are all fixed in the observation result.

## 3. A second proof of generic separation that includes critical points

The following local control lemma gives an independent route to point separation. It uses changes of the metric supported away from the evaluation points. In particular it permits changes of the critical values themselves, even though the cometric jets at the chosen points do not move.

**Lemma B.** Let \(d\ge2\), let \(\Delta f=\lambda f\) be a normalized simple positive eigenfunction, and fix distinct points \(p_1,\ldots,p_k\) and a nonnegative integer \(r\). Infinitesimal trace-free cometric variations supported away from this finite set, with \(\dot\lambda=0\), realize every tuple of \(r\)-jets of \(\dot f\) satisfying the formal equations

\[
 j_{p_i}^{\,r-2}((\Delta-\lambda)\dot f)=0 .
 \tag{4}
\]

There is no constraint when \(r<2\). The statement holds at an individual metric with this simple eigenvalue.

**Proof.** Every attainable jet satisfies (4) by the differentiated eigenfunction equation. Let \(\ell\) be a linear functional annihilating the attainable tuples and represent it by a distribution \(L\) supported at the specified points of order at most \(r\). There is a constant \(c\) with \(L(\dot f)=c\dot\lambda\) for all the indicated trace-free variations without the eigenvalue constraint. Indeed the functional vanishes on the kernel of the scalar functional \(\dot\lambda\).

Apply the reduced inverse \(R\) of \(\Delta-\lambda\) to \(L\) by duality. Then \(u=RL\) is smooth away from the specified points, with

\[
 (\Delta-\lambda)u=L-L(f)f.
\]

For trace-free variations the normalization gives \(\dot f=-R\dot\Delta f\), and \(\dot\lambda=\int B(df,df)\). Integrating only where the variation is supported yields

\[
 0=\int B(df,d(u+cf))
\]

for arbitrary such \(B\). Therefore \(df\odot d(u+cf)\) is pure trace off the points. At a regular point choose a nonzero vector in the kernel of \(df\), available for \(d\ge2\). This forces the trace factor to vanish and hence \(d(u+cf)=0\). Regular points are dense by unique continuation, since constancy on an open set would force \(f=0\) there by its positive eigenvalue. The punctured connected manifold remains connected in dimension at least two. Thus \(u+cf\) is constant there. Its equation implies \(-\lambda\,{\rm const}=-L(f)f\), so \(L(f)=0\) and the constant is zero.

It follows that \(D=u+cf\) is a distribution supported at the finite set and \(L=(\Delta-\lambda)D\). Each nonzero point-supported component of \(D\) has order at most \(r-2\). Indeed a distribution supported at one point is a finite sum of derivatives of a point mass. The polynomial of highest-order coefficients is multiplied by a nonzero quadratic principal symbol when applying the elliptic operator, raising its order by exactly two. Thus \(L\) annihilates all of (4). Finite-dimensional duality proves the surjectivity onto the formal jet space. \(\square\)

For the differential expressions

\[
 h_0=f,\qquad h_{j+1}=\langle df,dh_j\rangle,\qquad
 \mathcal F_f=(h_0,\ldots,h_{2d}),
 \tag{5}
\]

the lemma has the following consequence.

**Theorem C.** On any fixed smooth closed connected manifold of dimension \(d\ge2\), for a residual set of smooth metrics every simple positive eigenfunction has \(\mathcal F_f\) injective on the **whole** manifold. Its differential at a critical point need not be injective.

**Proof.** Fix a simple index in its open set. At any regular point, the derivative in metric directions of the vector of values (5) is onto. To see this, work in normal coordinates and take the support of the variation away from the point. The derivative of \(h_1\) is \(2\langle df,d\dot f\rangle\). At order \(j\ge2\) the highest derivative of \(\dot f\) in \(\dot h_j\) is

\[
 2(\nabla^j\dot f)(\nabla f,\ldots,\nabla f)
\]

by differentiating the recurrence. All remaining terms use lower jets of \(\dot f\). Prescribe these jets successively. At each order \(j\ge2\), (4) fixes the trace of the symmetric coordinate derivative tensor in terms of lower orders. Taking traces on symmetric tensors is onto, by duality with multiplication by the positive definite quadratic form. The trace-free part can still change the displayed contraction arbitrarily, since the homogeneous harmonic polynomial \({\rm Re}(x_1+i x_2)^j\) is nonzero on the first axis taken along \(\nabla f\). Values and first derivatives are unrestricted. By Lemma B these choices can be effected independently at two distinct regular points.

Thus for pairs of distinct regular points the map \(\mathcal F_f(p)-\mathcal F_f(q)\) has surjective parameter derivative onto a space of dimension \(2d+1\). For pairs of distinct critical points with equal value, use instead the local expression

\[
 (df(p),df(q), f(p)-f(q))
\]

in two coordinate frames. Its metric derivative is onto by Lemma B with \(r=1\), and again the target dimension is \(2d+1\). A regular and a critical point are distinguished by \(h_1\).

For detail on the generic step, restrict the pair space to background distance at least \(1/n\), and in the regular case require both gradient norms at least \(1/n\). The bad conditions are closed on these compact pair sets. For any given metric the compact set of bad pairs can be covered by finitely many neighborhoods on which finitely many smooth metric directions provide the stated surjectivities. Use their union as one finite-parameter family of small metric changes, keeping the eigenvalue simple. Continuity makes the family a submersion in those neighborhoods for all sufficiently small parameters. No new eligible bad pair outside the neighborhoods can appear for parameters sufficiently small, by compactness. Within the neighborhoods the zero set has dimension one less than the parameter space by the implicit function theorem, since the variable pair has dimension \(2d\). Its projection has measure zero by Sard's theorem. Local frames on the critical-pair neighborhoods suffice. Therefore the complement of each compactly restricted bad condition is open and dense. Countable intersection over \(n\) and simple eigenvalue indices proves the assertion. Signs of the local eigenfunction branches do not affect injectivity. \(\square\)

The only global generic spectral input for these conclusions is simplicity. See [Bando and Urakawa, *Generic properties of the eigenvalue of the Laplacian for compact Riemannian manifolds*](https://doi.org/10.2748/tmj/1178229047). The arguments above use smooth dependence in finite-dimensional parameter families, with elliptic bootstrapping for eigenfunction jets. They do not rely on the Morse property.

## 4. One sequence of almost equally spaced observations identifies a whole tensor

Write \(K=e^{-\tau\Delta}\) at one known \(\tau>0\). For a bounded real scalar function \(f\) on a closed connected manifold, with probability volume and multiplier \(M=M_f\), an \(r\)-point stationary correlation has the form

\[
 C_r(n_1,\ldots,n_k)=
 \langle f,K^{n_1}M K^{n_2}\cdots M K^{n_k}f\rangle,\qquad k=r-1.
\]

Choose just the following positive integer gaps, indexed by a single integer \(n\ge1\),

\[
 n_1=n,\qquad n_j=n+\lfloor n^{1/j}\rfloor\quad (2\le j\le k).
 \tag{6}
\]

Every gap is of order \(n\), and the ratio between the longest and shortest approaches one. Sublinear differences matter for resolving equal sums of eigenvalues.

**Lemma D.** Equality of this scalar sequence for two realizations on any unbounded subset of positive integers implies equality of their entire \(r\)-point spectral coefficient arrays, indexed by the ordered eigenvalues in the gaps. Thus it implies equality of the \(r\)-point correlations for all nonnegative integer gaps. No simplicity or nonresonance assumption is needed.

**Proof.** Use distinct Laplace eigenvalues as labels, writing \(P_a\) for their spectral projections. On the union of the two sets of labels, extend by zero wherever a label is absent. Define

\[
 A(a_1,\ldots,a_k)=
 \langle f,P_{a_1}M P_{a_2}\cdots M P_{a_k}f\rangle .
\]

The expansion for positive gaps is absolutely convergent. Each coefficient is bounded by \(\|f\|_2^2\|f\|_\infty^{k-1}\), and \(\sum_a e^{-\tau a}<\infty\) by the finite heat trace. Absorb the factor \(e^{-\tau\sum a_i}\) into the coefficients of the difference to make them summable. The remaining weights are

\[
 \exp\left[-\tau\left((n-1)\sum_j a_j+
       \sum_{j=2}^{k}\lfloor n^{1/j}\rfloor a_j\right)\right].
\]

If any difference coefficient is nonzero, choose the least tuple in lexicographic order of \((\sum a_j,a_2,\ldots,a_k)\) among such coefficients. This order distinguishes the tuples, since the missing first entry is recovered by subtraction. The sums are locally finite and each sum has only finitely many representations. Divide the series by the weight of that tuple. For fixed total sum every later tuple has vanishing relative weight because the first differing sublinear exponent dominates all subsequent exponents. Terms of strictly larger sum have relative weight bounded uniformly by \(\exp[-\tau((n-1)\delta-O(\sqrt n))]\) for the fixed positive gap \(\delta\) to the next larger sum, since their sublinear contributions are nonnegative. Absolute summability makes the whole latter tail vanish. The normalized difference therefore tends to a nonzero coefficient, contradicting equality along an unbounded set. For zero gaps use finite spectral truncations in each gap separately. They converge strongly to the identity, and all partial products have uniform operator norm bounds. Equality of all finite truncated sums proves the final assertion. \(\square\)

This is an exact identifiability argument. It requires an unbounded schedule and is highly sensitive to noise in exponentially small terms. It does not use an infinitesimal observation time.

### Five insertions alone within the cyclic class

**Corollary E.** Compare two systems with real unit nonconstant eigenfunctions whose squares are cyclic and whose tuples (5) separate points. Equality of just the fifth-order sequence (6) implies isometry carrying one probe to the other. Neither a separate two-point sequence nor a fourth-order sequence is needed.

**Proof.** Write \(\lambda\) for the probe eigenvalue, \(r_b=P_b f^2\), \(\gamma=\int f^3\). Cyclicity makes the spectrum simple, all \(r_b\ne0\), \(r_\lambda=\gamma f\) and \(\gamma\ne0\). In the array of Lemma D only the outer indices \(a_1=a_4=\lambda\) contribute, so these determine \(\lambda\). The array on the two inner indices is

\[
 B_{bc}=\langle r_b,M r_c\rangle .
\]

In this display the subscript \(c\) denotes an eigenvalue index. Using \(r_0=1\), we have \(B_{0\lambda}=\int f^3\ne0\) and \(B_{\lambda b}=B_{0\lambda}\|r_b\|^2\). Hence the same matrix provides all lengths of the orthogonal spectral vectors as well as the matrix of \(M\) in that basis. Sending \(r_b\) to its counterpart extends to a unitary intertwining both \(\Delta\) and \(M\), fixing 1. The smooth multiplier argument in Section 6 below, with surjectivity on the Hilbert spaces, gives the isometry. \(\square\)

## 5. Six insertions remove the cyclicity assumption on the competitor

**Theorem F.** Let \(X\) be a smooth closed connected Riemannian manifold with a real unit nonconstant eigenfunction \(f\), cyclic square \(f^2\), and point-separating tuple (5). Let \(Y\) be *any* smooth closed connected Riemannian manifold with a bounded real scalar probe \(g\). Use normalized volumes and the same heat time \(\tau>0\). The following are equivalent.

1. The single sixth-order sequence (6) agrees on an unbounded set of integers.
2. There is an onto Riemannian submersion \(p:Y\to X\) with minimal fibers, and \(g=\pm f\circ p\) almost everywhere.

Consequently the least dimension is \(\dim X\). In that dimension all competitors are connected finite Riemannian covers. If \(X\) is simply connected this determines it among all equal-dimensional competitors. No genericity, probe eigenfunction equation or spectral multiplicity assumption on \(Y\) is required.

**Proof of the operator step.** Lemma D gives the six-point spectral array on both sides. Use primes for operators and vectors on \(Y\). For an arbitrary bounded real probe \(g\), the slice with two zero indices factors as

\[
 A'(a,0,c,0,e)=
 \|P'_a g\|^2\|P'_c g\|^2\|P'_e g\|^2 ,
\]

since \(P'_0\) projects onto constants. Matching the diagonal entries \(a=c=e\) forces \(g\) to be a unit eigenfunction of the same positive eigenvalue \(\lambda\) as \(f\). It therefore has a smooth representative. Write \(M'=M_g\) and \(r'_a=P'_a g^2\).

The remaining array with outer indices \(\lambda,\lambda\) is

\[
 A(\lambda,a,b,c,\lambda)=
 \langle P_b M r_a,\ P_b M r_c\rangle ,
\tag{7}
\]

and similarly on \(Y\). With \(b=\lambda,c=0\), it equals \(\langle r_a,f^2\rangle=\|r_a\|^2\). Thus all norms of the even product vectors agree. Sending \(r_a\) to \(r'_a\) defines an isometric embedding \(U_e:L^2(X)\to L^2(Y)\) by cyclicity on \(X\). It intertwines the spectral projections and carries \(1\) to \(1\).

For each \(b\), (7) also identifies the Gram matrix of all \(P_b M r_a\). Different \(b\) are orthogonal. Sending these vectors to their primed counterparts defines a second isometric embedding \(U_o\) of the whole source. Indeed \(P_b M r_\lambda=(\int f^3)r_b\) since the source spectrum is simple, and \(\int f^3\ne0\). The image vectors in the spectral level 0 lie on the constant line, so \(U_o1=\pm1\) by connectedness. Replacing \(g\) by \(-g\) if necessary arranges \(U_o1=1\) without changing the sixth-order data or \(U_e\). The second embedding also intertwines spectral projections. Summing over \(b\) shows

\[
 M' U_e=U_o M .
 \tag{8}
\]

This includes every spectral level on the target. A level missing from the source has zero diagonal Gram entries in (7), so it contributes nothing on the right or left.

The point that rules out hidden leakage is the following. Set \(D=U_e^*U_o\). It commutes with the source spectral projections, and since those are real one-dimensional lines, \(D\) is self-adjoint. Equation (8) gives

\[
 D M=U_e^* M' U_e ,
\]

which is self-adjoint. Hence \(DM=MD\). Since \(D1=1\), we have \(Df^2=f^2\). Commutation with the heat operator and cyclicity imply \(D=I\). For two isometric embeddings the identity \(U_e^*U_o=I\) forces \(U_e=U_o\) by expanding the squared norm of their difference. There is therefore a single unital isometric embedding \(U\) that intertwines the Laplacians and the probe multipliers on the nose, even if the target has extra spectrum or multiplicities.

## 6. From the one-sided intertwiner to the geometric quotient

The embedding \(U\) maps smooth functions to smooth functions since it intertwines every Laplace power and smooth functions are precisely the intersection of all their domains by elliptic regularity. For real smooth functions \(a,b\),

\[
 -\tfrac12[[\Delta,M_a],M_b]=M_{\langle da,db\rangle}
 \tag{9}
\]

on the smooth core. Applying this recursively to (8) with the embeddings now equal shows \(U M_{h_j}=M_{h'_j} U\), with \(h'_j\) defined by the same gradient recursion on \(Y\). There is no need for \(U\) to be onto. In particular any polynomial \(a\) in the source tuple is sent to the same polynomial in the target tuple and \(U(a^j)=(Ua)^j\). The probability \(L^2\) norm of every power is preserved, hence \(\|Ua\|_\infty=\|a\|_\infty\) by taking roots of the norms of those powers and using full support.

Since (5) separates \(X\), the polynomial algebra is uniformly dense in \(C(X,\mathbb R)\). Thus \(U\) extends there as a unital isometric algebra homomorphism to \(C(Y,\mathbb R)\), agreeing with the original \(L^2\) embedding. Evaluation at each point of \(Y\) gives a real character of \(C(X)\), hence evaluation at a point of \(X\). This produces a continuous \(p:Y\to X\) with \(Ua=a\circ p\) for all continuous \(a\). The image is all of \(X\) by compactness and equality of uniform norms. Smooth local coordinates times cutoffs on \(X\) prove \(p\) is smooth. Applying the Laplacian product rule to arbitrary smooth functions and their pullbacks shows that the cometric of \(Y\) pushes forward by \(dp\) to the cometric of \(X\). Thus \(p\) is a Riemannian submersion.

The vertical trace in the Hessian of a pullback equals minus its derivative along the horizontal mean-curvature trace of the fibers. The horizontal trace equals the base Hessian trace. Exact intertwining of Laplacians therefore forces minimal fibers. In equal dimension a proper local isometry is a finite covering. In Corollary E both \(U\) and its inverse are intertwiners, so the two pullback maps are inverse isometries.

Conversely a minimal-fiber Riemannian submersion intertwines the full Laplacians on pullbacks and pushes probability volume forward to the base probability volume. The latter follows by integrating the pulled-back Laplacian against volume and testing all base eigenfunctions. It preserves multiplication and all heat correlations of pulled-back probes. A global sign disappears in even order. This proves Theorem F. \(\square\)

For the submersion formula see [Gilkey and Park, Theorem 1](https://doi.org/10.1215/ijm/1255986099). The other proofs above are direct arguments. No minimality of the number six is claimed. Distinct connected finite covers can remain indistinguishable by every correlation of a single pulled-back probe.

## 7. Generic nonvanishing beyond squares

The variation proof controls products of several distinct eigenfunctions. In particular in dimension four **every triple product of positive-eigenvalue real eigenfunctions has nonzero integral generically**, including triples of distinct indices. Orthogonality still forces mixed second moments to vanish. Here and below eigenfunctions in a repeated index may be taken identical, since nonzero constant factors are immaterial.

**Lemma G.** For any fixed tuple of \(p\le d\) distinct simple positive eigenvalue indices, on an open dense set of smooth metrics in that simplicity neighborhood their eigenfunction differentials are linearly independent at some point. The conclusion holds with the point required to lie in any prescribed nonempty open coordinate patch.

**Proof.** Openness follows by choosing a witness point. In an arbitrary open neighborhood of metrics let \(r\le p\) be the largest rank attained by this tuple of differentials at any point in the prescribed patch for any metric in the neighborhood. Positive eigenvalues and unique continuation imply \(r\ge1\). Suppose \(r<p\). Choose a metric and box with \(r\) independent eigenfunctions \(s_i=f_i\) used as coordinates together with transverse variables \(y\). As \(d-r\ge1\), one can flatten the volume density by integrating in a transverse variable. Any further eigenfunction \(h\) of the tuple has the form \(H(s)\) there because of the rank bound. Its ordinary Hessian in \(s\) cannot vanish identically. Otherwise its eigenvalue \(\beta\) would satisfy \(\beta H=\sum_i\lambda_i s_i\partial_i H\) with \(H\) affine. Distinct positive eigenvalues force \(H=0\), contradicting unique continuation. Choose a point and vector \(c\in\mathbb R^r\) where \(c^T H'' c\ne0\).

Write the cometric in blocks for the \(s,y\) splitting as

\[
 \begin{pmatrix}
 P & B^T\\ B&S+B P^{-1}B^T
 \end{pmatrix}.
\]

Using a compactly supported bump \(\chi\), vary the first \(r\) columns by the increments

\[
 \delta P_{ij}=c_i c_j\partial_{y_1}\chi,\qquad
 \delta B_{1j}=-c_j\sum_i c_i\partial_{s_i}\chi,\qquad
 \delta B_{aj}=0\quad(a>1).
\]

Each column increment is divergence-free and \(\delta P\) is symmetric. Put \(P_\eta=P+\eta\delta P,\ B_\eta=B+\eta\delta B\), and multiply \(S\) by \((\det P/\det P_\eta)^{1/(d-r)}\) when rebuilding the block form. This preserves the full determinant and all \(r\) eigenfunctions with their eigenvalues exactly. For small \(\eta\) the prescribed metric neighborhood and indices are preserved.

For all these metrics \(h_\eta=H_\eta(s)\) by maximality of the rank. Its equation is

\[
 \beta_\eta H_\eta=\sum_i\lambda_i s_i\partial_i H_\eta
              -\sum_{i,j}(P_\eta)_{ij}\partial_{ij} H_\eta .
 \tag{10}
\]

There is a small subtlety here. Varying the transverse derivative of one entry alone could be offset by the change in \(H_\eta''\) if the original \(P\) already had transverse dependence. To exclude this, fix the chosen \(s=s_0\) and choose \(\chi\) so that \(\partial_{y_1}\chi(s_0,\cdot)\) lies outside the finite-dimensional span of \(1\) and all functions \(P_{ij}(s_0,\cdot)\) on the transverse box. Derivatives of compactly supported bumps form an infinite-dimensional space there. Equation (10) then forces \(c^T H_\eta''(s_0)c=0\) for each small \(\eta\ne0\), contrary to continuity at zero. This proves the lemma. \(\square\)

**Theorem H.** On a fixed closed connected manifold of dimension \(d\ge3\), generically every monomial in the positive-eigenvalue real eigenfunctions of total degree at least three, using fewer than \(d\) distinct eigenfunctions, has nonzero integral.

**Proof.** Fix the distinct indices and their positive integer exponents \(m_i\), \(i=1,\ldots,p\), with \(p<d\). Write \(F=\prod_i f_i^{m_i}\), and use \(F_i\) for the monomial with exponent \(m_i\) decreased by one. If the integral of \(F\) vanished on an open set, the reduced solutions

\[
 (\Delta-\lambda_i)u_i=F_i,\qquad u_i\perp f_i
\]

would exist throughout it. The first variation from Section 1 implies \(\sum_i df_i\odot dw_i=0\), with \(w_i=m_i u_i\). Indeed the tensor is pure trace and the common kernel of the \(df_i\) is nonzero. By Lemma G choose a metric and a box in that open set where the \(s_i=f_i\) are independent coordinates. The tensor equation gives \(dw_i=\sum_j C_{ij}ds_j\) with \(C_{ij}=-C_{ji}\). Thus \(w_i\) depends only on \(s\) and \(C_{ij}=\partial_j w_i\). Equality of mixed derivatives yields

\[
 \partial_k C_{ij}
 =\partial_j C_{ik}
 =-\partial_j C_{ki}
 =-\partial_i C_{kj}
 =\partial_i C_{jk}
 =\partial_k C_{ji}
 =-\partial_k C_{ij}.
\]

Hence \(C\) is constant and each \(w_i\) affine in the independent \(s_j\). Then \((\Delta-\lambda_i)w_i\) is affine as well, whereas \(m_i F_i\) is a nonzero polynomial of total degree at least two on an open set. This contradiction and countable intersection prove the result. \(\square\)

### Every positive-eigenfunction monomial of degree at least three on a generic surface

On surfaces one can remove the restriction on the number of distinct factors by iterating Section 2. Work in a fixed conformal class. Index the \(m\ge3\) factors individually, allowing repetitions, and put \(F=\prod_{i=1}^m f_i\), \(F_i=\prod_{j\ne i}f_j\), \(\Delta f_i=\lambda_i f_i\) with each \(\lambda_i>0\). Suppose vanishing of the integral on an open set of simple metrics. With \((\Delta-\lambda_i)u_i=F_i,\ u_i\perp f_i\), the analogue of (2) is

\[
 F+\sum_i\lambda_i f_i u_i=0.
\]

Whenever \(aF+\sum_i b_i f_i u_i=0\) holds throughout that conformal neighborhood with coefficients depending smoothly on the finitely many eigenvalues, the derivative argument (3) gives

\[
 \left(a\sum_i\lambda_i+\sum_i b_i\right)F+
          2\sum_i b_i\lambda_i f_i u_i=0 .
\]

The derivatives of the scalar coefficients tend to zero in those oscillatory directions, and all products differentiated contain at most one dotted factor. Thus the same \(H^1\) estimates suffice at every iteration. Dividing by two at each step yields identities

\[
 a_j F+\sum_i\lambda_i^j f_i u_i=0,\qquad
 a_1=1,\qquad a_{j+1}=t a_j+\tfrac12\sum_i\lambda_i^j,
 \qquad t=\tfrac12\sum_i\lambda_i.
\]

Let \(P(x)=\prod_i(x-\lambda_i)\) and \(E\) denote a forward shift in the index \(j\). Applying \(P(E)\) to these identities at \(j=1\) kills all terms except \(F\) times

\[
 [P(E)a]_1=P(t)+\tfrac12\sum_i\lambda_i\prod_{k\ne i}(t-\lambda_k).
 \tag{11}
\]

The formula follows by iterating the recurrence, using the polynomial divided difference of \(P\) at \(t,\lambda_i\). If every \(\lambda_i<t\), the expression is positive. If one equals \(t\), it is the only such factor since \(m\ge3\), and its summand is positive with the others zero. If \(\lambda_1>t\), let \(S=\sum_{i>1}\lambda_i<t\). Then \(P(t)<0\), while

\[
 1+\tfrac12\sum_i\frac{\lambda_i}{t-\lambda_i}
  =-\frac{S}{2(t-S)}+\frac12\sum_{i>1}\frac{\lambda_i}{t-\lambda_i}<0
\]

since at least two positive summands contribute to \(S\). Their product (11) is again positive. Consequently \(F=0\) everywhere, impossible by unique continuation of each factor and the intersection of their dense open nonzero sets. Countable intersection gives the claimed generic surface result.

### The role of simplicity

For clarity, simplicity itself on a surface within one conformal class also follows directly by splitting eigenvalue clusters. At a multiple positive eigenvalue \(\lambda\) the first-variation matrix on an orthonormal eigenbasis has entries \(-\lambda\int w f_i f_j\). For \(i\ne j\), choosing \(w=f_i f_j\) gives a nonzero off-diagonal entry by unique continuation, so the symmetric matrix is not scalar. The eigenvalue cluster splits into at least two clusters under a sufficiently small conformal perturbation. This follows by differentiating the finite matrix on its smoothly varying isolated spectral projection, since at the initial metric the operator on this range is scalar. Repeating for the finitely many clusters meeting any chosen spectral prefix yields density of simplicity for that prefix, preserving previously opened gaps. Openness and countable intersection finish the argument.

Lemma B and Theorem C also hold for conformal perturbations on a surface. In the notation of that lemma, the derivative of a probability-normalized eigenfunction in direction \(w\) is

\[
 \dot f=\lambda R(wf)-\tfrac12\langle w,f^2-1\rangle f,
 \qquad \dot\lambda=-\lambda\int wf^2 .
\]

Thus the annihilator relation \(L(\dot f)=c\dot\lambda\) implies, off the specified points,

\[
 \lambda f(u+cf)-\tfrac12 L(f)(f^2-1)=0 .
\]

There is a nodal point outside any finite set because \(f\) changes sign and the punctured surface is connected. Evaluating there proves \(L(f)=0\), and hence \(u+cf=0\) throughout the punctured surface by continuity. The rest of Lemma B applies verbatim. This also proves the single-probe rigidity conclusions generically inside each fixed surface conformal class.

## 8. A finite-state obstruction for this single schedule

**Theorem I.** Suppose the array \(A\) of Lemma D has infinitely many nonzero entries for one fixed order \(r\). No finite linear transition with a fixed finite-dimensional matrix at each waiting step and fixed linear insertions can reproduce that single sequence (6) for all \(n\ge1\). The finite transition need not be symmetric, positive, stochastic or diagonalizable. The same conclusion already holds on the explicit subsequence \(n=m^L,\ m=1,2,\ldots\), where \(L={\rm lcm}(1,\ldots,r-1)\). For a normalized eigenfunction with cyclic square this applies at each of orders four, five and six.

**Proof.** Use \(n=m^L\). Then all gaps in (6) are polynomials in \(m\) with no constant term, because the fractional powers are integers on this subsequence. On the smooth side the exponents are the real polynomials

\[
 P_{\boldsymbol a}(m)=
 -\tau\left(\left(\sum_{i=1}^{k}a_i\right)m^L+
              \sum_{j=2}^{k}a_j m^{L/j}\right).
\]

Distinct tuples have distinct polynomials. The series is absolutely convergent and a largest exponential order exists among any remaining nonzero terms, with the tail negligible relative to that largest one by the comparison in Lemma D. Here larger exponential order means larger eventual value of the exponent polynomial, equivalently lexicographic order on coefficients starting at the highest power.

For the finite transition, Jordan normal form at a nonzero eigenvalue \(z\) gives entries of a matrix power at integer gap \(h\) that are linear combinations of \(z^h\binom{h}{j}\) with fixed coefficients. Zero eigenvalue blocks vanish for all large gaps. Thus the finite expression on the subsequence is a finite sum

\[
 \sum_{\nu} p_\nu(m)\exp(B_\nu(m)+iQ_\nu(m))
\]

where \(p_\nu\) are complex polynomials and \(B_\nu,Q_\nu\) real polynomials without constant terms. Include the zero phase among the finite list of phases. Choose a single integer \(D\) clearing the denominators of every phase difference whose coefficients divided by \(2\pi\) are all rational. On the further subsequence \(m=Dl\), these pairs have identical exponentials. Combine all terms with equal real exponents and identical phase exponentials, including the smooth coefficient when its exponent occurs in the finite expression. Remove identically zero coefficient polynomials.

If equality of the two models holds, the remaining difference series vanishes. Infinitely many smooth terms survive any finite cancellations, so there is a largest real exponent. Divide by its exponential and by \(l^j\), where \(j\) is the largest polynomial coefficient degree at that exponent. Strictly smaller exponents are negligible, since unequal real exponents differ by a nonconstant polynomial and the infinite smooth tail has the bound of Lemma D. It follows that a nonempty finite sum of polynomial phases with nonzero constant coefficients converges to zero. Every phase difference between distinct terms has an irrational nonconstant coefficient after division by \(2\pi\).

Such a sum cannot converge to zero. Its Cesàro mean square equals the sum of squared coefficient magnitudes in the limit. To check this fact, one needs the elementary polynomial exponential-sum principle. First pass to finitely many residue classes so all rational terms above the highest irrational degree have constant exponentials on each class. A linear polynomial with irrational slope has zero mean exponential by the geometric sum formula. For higher degree, every fixed positive shift difference lowers the degree by one and retains an irrational leading coefficient. By induction its mean exponential is zero. Replacing the original sequence by the average of its first \(H\) translates does not change the limiting means, apart from a vanishing endpoint error. By Cauchy–Schwarz and expansion of the squared block average, the limsup of the squared modulus of the original mean is at most \(1/H\), because the nonzero shift contributions vanish. Arbitrary \(H\) gives zero. Applying this to the cross terms proves the mean-square assertion and the contradiction.

For a probe eigenvalue \(\lambda\), the fourth-order array has \(A(\lambda,b,\lambda)=\|r_b\|^2\). The fifth-order array contains \((\int f^3)\|r_b\|^2\) by Corollary E, and the sixth-order array contains \(\|r_b\|^2\) by (7). Cyclicity gives infinitely many nonzero entries in each. \(\square\)

The distinction in quantifiers is important. The smooth recovery in Lemma D uses any unbounded subset of the schedule. The general finite-matrix obstruction here uses the full sequence or the specific subsequence permitting polynomial phase cancellation. For positive self-adjoint finite transitions the simpler purely decaying expansion of Lemma D gives the obstruction on any unbounded subset, since zero spectral blocks drop out at positive waits. These results impose no restriction on the choice of the microscopic lattice dimension or the positive spatial spacing. Their obstruction is finite state dimension together with repeated use of the same linear transition.
