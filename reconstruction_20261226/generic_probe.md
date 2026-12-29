# One low eigenfunction, five insertions and an infinite sequence of waiting times

## 1. Statement

Let \(M\) be a fixed smooth closed connected manifold of dimension \(d\ge3\). Write \(H=-\operatorname{div}_g\nabla_g\) with spectrum enumerated from the constant, \(K=e^{-\tau H}\), and use normalized volume. Fix one \(\tau>0\). For a real normalized nonconstant eigenfunction \(f\) let \(V=\operatorname{span}_{\mathbb R}\{1,f\}\). A single measured scalar process supplies stationary joint moments of \(f\) with at most five insertions. Concretely these are
\[
 \int f K^{n_1}(f K^{n_2}(\cdots K^{n_{j-1}}f))\,d\mu,\qquad
 1\le j\le5,\quad n_i=1,2,3,\ldots .
\]
No time coinciding or tending to zero is needed. A choice of sign of \(f\) is a calibration. One can instead compare the abstract one-dimensional nonconstant probe lines up to sign.

**Theorem P.** There is a residual set of smooth metrics on \(M\) such that for every real nonconstant Laplace eigenfunction \(f\) both statements hold.

1. Its square has nonzero inner product with **every** Laplace eigenfunction, and the spectrum is simple. In particular the linear span of \(K^n f^2,\ n\ge1\), is dense in \(L^2\).
2. Starting with \(h_0=f\) and \(h_{i+1}=\langle df,dh_i\rangle_g\), the map \((h_0,\ldots,h_{2d})\) is injective on the regular set of \(f\). The critical set has volume zero.

Consequently if two such metrics, possibly on different manifolds satisfying the same hypotheses, give the same scalar observations through five insertions for the same known step, there is an isometry carrying one probe to the other. In particular their dimensions agree. Any finite list of those time patterns has an exact finite stochastic realization. Even four insertions at arbitrary positive waits cannot be matched by a finite linear transition on finitely many states. Thus the positive rigidity statement concerns an infinite family of observations made with a bounded number of insertions. A single finite discrete structure is obstructed for that family. The two sides of this distinction are both important.

We give proofs below. The only generic spectral input needed here is classical simplicity and the Morse property in the smooth metric topology. For a source on the hypotheses see [Uhlenbeck's theorem as stated by Agrachev, Da Ponte, Lerario and Testa, Theorem 3.1](https://arxiv.org/pdf/2611.03568#page=29). There it is stated in the finite-\(C^k\) topology for \(k>d+3\). For each finite number of eigenvalues, simplicity and the Morse condition are open in sufficiently high finite regularity by spectral projections and elliptic regularity. In any smooth neighborhood choose \(k\) large enough to control its finitely many seminorms. Approximate a good \(C^k\) metric by smooth metrics while keeping the finite open conditions. Intersect over the finite prefixes. This proves the needed smooth version. The argument does not use generic independence of all eigenfunction monomials. No claim of priority is made for the deductions.

## 2. Local variations keeping an eigenfunction and its volume measure fixed

The next construction will be used twice. Work in a patch of regular points with first coordinate \(s=f\). Arrange that ordinary Riemannian volume is Lebesgue measure in coordinates \((s,y_2,\ldots,y_d)\). Given a positive smooth density in such coordinates, integrate it in \(y_2\), holding the other coordinates fixed, and shrink the patch. Put \(A=g^{-1}\) in these coordinates, so \(\det A=1\). The first column \(a=A\,ds\) represents \(\nabla f\), \(a^1=|df|^2>0\), and the eigenvalue equation reads
\[
                     -\partial_i a^i=\alpha s,\qquad \alpha>0.
\]

**Lemma P1.** Any sufficiently small compactly supported divergence-free change \(W\) of this column extends to a smooth metric change supported in the patch preserving volume, \(f\), its normalization, and its eigenvalue exactly.

**Proof.** Write the matrix in blocks as
\[
 A=\begin{pmatrix}p&b^t\\ b&S+bb^t/p\end{pmatrix},\qquad
 p>0,\quad S>0,\quad p\det S=1 .
\]
Replace \(p,b\) by the components of the new column \(a+W\) and replace \(S\) by \((p/p_{\rm new})^{1/(d-1)}S\). Positivity and determinant are preserved for \(p_{\rm new}>0\). The divergence is unchanged, and the matrix agrees with the old one off the support. Disjoint patches can be treated independently. If the eigenvalue was simple and specified by an index, sufficiently small changes preserve that index by continuity. \(\square\)

A convenient divergence-free perturbation has \(W^1=\partial_{y_2}\psi,\ W^2=-\partial_s\psi\) with all other components zero, for a smooth compactly supported \(\psi\). For instance a bump equal locally to \(y_2^2/2\) changes the tangential derivative of \(p\) at the patch center in centered coordinates.

## 3. Generic nonvanishing of the square coefficients

Work in an open region where the designated eigenvalues are simple. Local smooth choices of real normalized eigenfunctions \(f,h\) satisfy
\[
 Hf=\alpha f,\qquad Hh=\beta h,\qquad \alpha,\beta>0 .
\]
We show that the closed zero set of \(I=\int f^2h\,dV_g\) has empty interior. The volume here is unnormalized since multiplying by a positive scalar cannot change vanishing. The pair of indices may be the same.

Suppose instead \(I=0\) on a nonempty open set of metrics. At each such metric solve the reduced equations
\[
 (H-\alpha)u=fh,\quad u\perp f,\qquad
 (H-\beta)v=f^2,\quad v\perp h .
\]
Solvability follows from \(I=0\) and simplicity, and the solutions are smooth. For a trace-free infinitesimal cometric variation \(B\), ordinary volume has zero first derivative. Differentiating the eigenvalue equations and pairing with the reduced solutions gives
\[
 0=\dot I=-\int\big(2 B(df,du)+B(dh,dv)\big)\,dV_g .
\]
Indeed the eigenvalue derivative terms vanish by the indicated orthogonality and \(\int u\dot H f=\int B(du,df)\) by differentiating the bilinear Dirichlet form on fixed functions. This formula also applies for \(f=h\), with \(u=v\). Arbitrary localized trace-free variations imply that
\[
                  2df\odot du+dh\odot dv
\]
is proportional to \(g\) pointwise. In dimension at least three there is a nonzero vector annihilated by both \(df\) and \(dh\) at each point. Evaluation twice on it forces the proportionality coefficient to vanish.

If \(h=f\), this says \(df\odot du=0\). On a regular open set \(du=0\), which contradicts \((H-\alpha)u=f^2\) there. Opposite signs are equivalent. Suppose next \(\alpha\ne\beta\). If \(df,dh\) are independent at any point, work on a patch where they are two coordinate differentials. The vanishing symmetric tensor there gives
\[
                    du=c\,dh,\qquad dv=-2c\,df .
\]
Taking exterior derivatives shows \(dc\wedge dh=dc\wedge df=0\), hence \(c\) is constant on the patch. But then \((H-\alpha)u=c(\beta-\alpha)h-\alpha c_0\) for a constant \(c_0\), which cannot equal the product of the two independent coordinates \(fh\).

It follows that \(df\wedge dh=0\) everywhere, **at every metric in the assumed open zero set**. Choose one with \(f\) Morse by the classical input, and a regular patch with \(h\ne0\). There \(h=F(s)\) after shrinking to product coordinates. The eigenvalue equation gives
\[
            \beta F(s)=\alpha s F'(s)-|df|^2 F''(s).
\]
The second derivative cannot vanish on the whole interval: an affine \(F\) satisfying this identity for distinct positive eigenvalues would be zero. Shrink around a point with \(F''\ne0\). The coefficient \(|df|^2\) must be a function of \(s\) alone on this patch.

Now apply Lemma P1 with a small nonzero multiple of the explicit quadratic bump, changing \(\partial_{y_2}|df|^2\) from zero to nonzero at that point while preserving the exact eigenfunction \(f\). The new metric is still in the open zero set, and the new \(h\) varies continuously in \(C^2\) by simplicity. It is again a function of the unchanged \(s\), with nonzero second derivative at the point. The displayed equation gives a contradiction. This proves the empty-interior assertion. With the constant as \(h\) nonvanishing is automatic. Countable intersection proves part 1 of Theorem P, using that all nonzero heat multipliers are distinct. For the last claim, the closed span of the positive translates is reducing for \(K\), and its projections on the simple eigenlines are all nonzero.

## 4. Recovering more coordinates from a single multiplier

Define the scalar functions
\[
        h_0=f,\qquad h_{j+1}=(\nabla f)h_j
                  =\langle df,dh_j\rangle,\qquad 0\le j<2d.
\]
These are iterated differentiations along the gradient, with \(h_1=|df|^2\). We will need only separation on a full-measure set. At critical points all \(h_j,\ j\ge1\), vanish, so it would be wrong to claim arbitrary jet freedom there.

**Lemma P2.** For a fixed simple eigenvalue index and a pair of distinct regular points with \(f(x)=f(y)\), the differences
\[
             (h_j(x)-h_j(y))_{j=1}^{2d}
\]
can be varied submersively by finitely many local metric variations fixing \(f\) and volume, supported near \(x\) away from \(y\).

**Proof.** In the coordinates of Lemma P1 centered tangentially at \(x\), write \(s_0=f(x)\), \(a=\nabla f\), \(p=a^1>0\). Then \(h_j=(a\cdot\partial)^{j-1}p\) for \(j\ge1\). For \(m=0,\ldots,2d-1\) take the vector field \(W_m\) from the construction in P1 with
\[
                  \psi_m=y_2 (s-s_0)^m/m!
\]
times a bump equal to 1 near \(x\). Its components vanish through order \(m-1\) at \(x\), and its first component is \((s-s_0)^m/m!\) there in a neighborhood. The derivative of \(h_j(x)\) under \(W_m\) vanishes for \(j\le m\). For \(j=m+1\) only the term \((a\cdot\partial)^m W_m^1\) contributes, giving \(p(x)^m>0\). All terms where a vector-field coefficient in an outer differentiation was varied involve at most \(m-1\) derivatives of \(W_m\). This gives a triangular nonsingular matrix, while \(y\) is unchanged. \(\square\)

**Proof of part 2 of Theorem P.** We give the parameter and compactness details to avoid assuming an infinite-dimensional transversality theorem. Work in the open subset where the selected eigenvalue is simple and the eigenfunction Morse. Fix a smooth auxiliary distance and norm. For each positive integer \(l\), exclude collisions of \((h_0,\ldots,h_{2d})\) at pairs separated by at least \(1/l\) with both differential norms at least \(1/l\). This is open by compactness and continuity in sufficiently high \(C^k\) topology. The choice of sign for an eigenfunction is immaterial, since replacing \(f\) by \(-f\) multiplies \(h_j\) by \((-1)^{j+1}\).

For density start at any such metric. For the moment hold \(f\) fixed. The locus of distinct regular pairs with \(f(x)=f(y)\) is a smooth manifold of dimension \(2d-1\). The pair set subject to the three weak inequalities above and this equality is compact. On it the differences of the other \(2d\) functions have surjective parameter derivative by Lemma P2 locally. Use finitely many of the local fields covering the compact set. They can all be used in a single finite parameter family, **even when their supports overlap**. Each field extended by zero is divergence-free for the fixed volume. Their sum \(W\) is supported inside the regular region. Specify the column \(A\,df=\nabla f+W\) and rebuild the cometric globally on that region using the fixed splitting of covectors into the line \(df\) and its original cometric-orthogonal complement. Take \(p\) to be the new \(df,df\) entry, \(b\) the new off-diagonal and scale the original transverse Schur complement by the positive ratio in P1. This prescription is independent of a transverse frame, equals the original wherever \(W=0\), and preserves volume and \(f\). The functions \(h_j\) depend only on the new first column, so the derivatives used in P2 are exactly the derivatives in this combined family.

Shrinking the parameter ball, the differences map is a submersion on an open neighborhood of the compact pair set times that ball, by compactness and the finite collection of minors. If the ball dimension is \(m\), the zero set there is a manifold of dimension \(m+(2d-1)-2d=m-1\). Its projection to the parameter ball has measure zero by Sard's theorem, or by countably many local Lipschitz charts of smaller dimension. There are therefore arbitrarily small parameters avoiding all those collisions. Since \(f\) remains fixed the auxiliary restrictions on pairs are unchanged. The selected eigenvalue remains simple and has the same index. This proves density. Intersect over all \(l\) and then all positive indices. The critical set of a Morse function is finite on a compact manifold and has zero volume. This proves the assertion.

### A useful refinement

For the five-insertion theorem the full injectivity just proved is stronger than necessary. The equality of two different **regular** tuples suffices to exclude collisions almost everywhere. If one stops at \(h_d\) instead of \(h_{2d}\), the parametric zero set above has dimension \(m+d-1\). For regular parameter values its fibers have dimension \(d-1\); their projections to the first copy of \(M\) have zero volume. This yields almost-everywhere separation for almost every parameter in those finite families on the tested patches. The uniform residual result above avoids combining parameter null sets across patches.

## 5. From five insertions to isometry

Take any two realizations satisfying parts 1 and 2, and choose the signs of the real probes consistently. The construction below does not require that the nonconstant eigenvalue be the first, although choosing the first makes \(V\) the whole first band when it is simple. Write \(e=e^{-\tau\alpha}\). The two-point tensors recover \(e\) and the normalization. Put \(u_n=K^n f^2\), \(n\ge1\). The four-point correlation at gaps \((1,m+n,1)\) is
\[
                        e^2\langle u_m,u_n\rangle .
\]
The five-point correlation at gaps \((1,m,n,1)\) equals \(e^2\langle u_m,M_f u_n\rangle\). Both formulas follow by self-adjointness and \(Kf=ef\). The Gram construction on the dense translates now gives a unique unitary \(U\) mapping the \(u_n\) to their counterparts, intertwining \(K\) and conjugating \(M_f\) by the five-point measurements. The inner products \(\langle 1,u_n\rangle=1\) imply \(U1=1\). Thus the unitary carries the probe itself to its counterpart. It intertwines the Laplacians with their domains by spectral calculus. It also sends smooth vectors to smooth vectors by elliptic regularity.

For smooth real \(a,b\), on the common smooth core the identity
\[
                -\tfrac12[[H,M_a],M_b]=M_{\langle da,db\rangle}
\]
holds by applying the Laplacian product rule. Only the double commutator is asserted bounded on \(L^2\). Inductively \(U\) therefore intertwines all the multipliers \(M_{h_j}\). They generate the entire measurable multiplication algebra modulo null sets: the tuples are injective on the regular set, which is an increasing countable union of compact sets, for instance \(|df|\ge1/l\). On each compact set this is a homeomorphism onto its image. The images of regular and critical points are disjoint because of \(h_1\). Thus the coordinate tuple generates the Borel information off a finite set. The joint spectral theorem for bounded multipliers yields the asserted measurable algebra.

Conjugation by \(U\) therefore identifies all bounded multipliers. As \(U1=1\), the image of \(M_a\) is \(M_{Ua}\) for bounded \(a\); in particular on smooth functions this gives a multiplicative unital isomorphism in both directions. For completeness a character on \(C^\infty(M,\mathbb R)\) is evaluation at a point: if the kernel had no common zero, a finite cover and sum of squares would give an invertible element of the kernel. Smooth functions separate points. Applying this to evaluations after \(U\) gives a bijection of the manifolds, smooth in both directions by using local coordinates times cutoff functions. The double commutator then gives equality of their cometrics. This proves Theorem P. \(\square\)

**Reading the quantifiers.** Being in the same dimension was not used to compare the tuples. Use the longer tuple if the two dimensions differ. Each regular set is already separated by its own prefix. The comparison requires cyclicity on **both** sides, or a separate argument that no invisible modes are present. Pulling one probe up to an extra compact factor shows why matching five-insertion data by itself does not force the whole unknown manifold to be minimal. The result compares generic smooth realizations within the indicated class. It does not state that five is the minimum order for generic rigidity. Four-point observations recover a cyclic operator and a vector, but by this proof they do not supply the intermediate matrix elements of \(M_f\).
