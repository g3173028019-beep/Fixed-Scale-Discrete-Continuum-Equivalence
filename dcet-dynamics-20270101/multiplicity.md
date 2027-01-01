# Reconstructing a heat record from an unlabeled metric dynamical system

The angles between pasts and the operation of deleting one symbol determine an entire positive-gap heat record. No probabilities on the pasts are needed. For the uncalibrated result the decisive input is the finite trigonometric motion forced by DCET. It rules out a change of likelihood that projective dynamics alone cannot see.

## 1. The metric and the inverse question

Let \(L\) be the nonnegative Laplacian on a closed connected Riemannian manifold with probability volume. Use one fixed \(t>0\), \(T=e^{-tL}\), and smooth strictly positive likelihoods \(a_i\), \(1\le i\le m\), summing to one. Assume no two are proportional, since proportional symbols have identical projective branches. For ordinary band recovery take their span to be the complete observed band including the unit. Work on the smallest closed subspace \(W\) containing \(1\) and invariant under \(T\) and all \(M_{a_i}\). There is no bound on the dimensions of the energy spaces of \(W\).

For chronological finite pasts \(u,v\) form
\[
 k(u,v)=\frac{p(u\,\operatorname{rev}v)}
 {\sqrt{p(u\,\operatorname{rev}u)\,p(v\,\operatorname{rev}v)}} ,
 \qquad d(u,v)=\arccos k(u,v).
 \tag{M1}
\]
Use limiting distances along infinite pasts, identifying points of zero distance. Let \(X\) be the resulting compact metric space. Retain just the **unlabeled relation**
\[
 \mathcal R=\{(x,y): y\text{ is obtained by appending one symbol to }x\}.
 \tag{M2}
\]
In the separated case it is the reversed graph of deletion. Neither the symbol names, stationary measure, Hilbert space, hidden states, likelihood functions nor conditional probabilities are given. Formula (M1) has no blank tick between the pasts, in contrast to [the prediction norm with one intervening tick](../dcet-fractals-chaos/precision.md). It is a normalization of ordinary positive-gap data. The inverse problem gives the distances themselves, without the constituent probabilities.

**Theorem M.** The isometry class of \((X,d,\mathcal R)\) determines the following objects.

1. It determines \(W\) as a real Hilbert space and the unordered rays of positive injective operators
   \[
     B_i=T^{1/2}M_{a_i}T^{1/2}
   \tag{M3}
   \]
   up to a common orthogonal transformation. The visible differential rank and the entire observed gradient algebra with its gradient products, allowing positive smooth rational changes of the coordinates, agree between any two smooth presentations. The gradient products are in units of \(t\).
2. Among equal-marginal experiments it determines \(T,1,M_{a_i}\) and every word probability, up to symbol permutation and a common unitary identification. More generally assigned marginals on the recovered rays suffice. This part works for every such smooth presentation.
3. Even with **unknown, possibly unequal marginals**, suppose both presentations have the horizontal finite-frequency property of [Theorem H](../dcet21/lead_horizontal.md). Then \(T\), the unit and the observed band as a space of multiplication operators are determined. The only possible ambiguity in the raw alphabet is
   \[
       a_i\longmapsto c_i a_i,\qquad c_i>0,\qquad \sum_i c_i a_i=1 .
   \tag{M4}
   \]
   This ambiguity really occurs. For a linearly independent spanning experiment there is none. In particular this conclusion applies within the class admitting the high-rank fixed-jump **word-law closure** of [Theorem 13](../dcet-fractals-chaos/word-closure.md), without any rank cap on the transition blocks or any stationary mass concentration hypothesis.

Here the horizontal property means that along complete geodesics starting in the span of the gradients of the observed gradient algebra, each observed letter restricts to a finite sum of real-frequency exponentials. The experiments of part 3 need not have the same manifold dimension, transverse drift, or invisible fibers. A known tick length recovers the numerical generator \(L\). Without it the generator is recovered in tick units as \(tL\).

For any finite band one may choose a linearly independent strictly positive spanning experiment of equal marginals. For a centered basis \(f_1,\ldots,f_b\) use \(m=b+1\) and \(a_j=(1+\eta f_j)/m\) for \(j\le b\), \(a_m=(1-\eta\sum_{j\le b}f_j)/m\), for small enough \(\eta>0\). Part 3 does not require the competing presentation to start with these same coefficients.

## 2. Why the angles give the operators

For \(u=i_1\cdots i_k\) put \(b_u=B_{i_k}\cdots B_{i_1}1\). Direct multiplication and \(T^{1/2}1=1\) give
\[
         \langle b_u,b_v\rangle=p(u\,\operatorname{rev}v).
\]
Thus the points in (M1) are unit vectors \(b_u/\|b_u\|\). A new letter acts by \(F_i x=B_i x/\|B_i x\|\). The square root in (M3) is a factorization inside the proof. It asks for no new observation time.

Here are details of the limiting geometry. The integral kernels of every \(B_i\) on the original manifold lie between two common positive constants \(l,U\) by heat positivity and compactness. On unit-normalized images of nonnegative nonzero inputs, the functions are uniformly bounded above and bounded away from zero, with uniformly bounded first derivatives. If \(m_0\le u/v\le M_0\), the ratios \(B_i u/B_i v\) are averages of \(u/v\) with probabilities each dominating \((l/U)v\,d\mu/\int v\). Thus their oscillation is at most \((1-l/U)(M_0-m_0)\), and the minimum ratio does not decrease. The scale-invariant quantity \(M_0/m_0-1\) contracts geometrically. One common tick bounds it uniformly, and small relative oscillation bounds the uniform distance between normalized outputs. This proves uniform convergence on pasts and exponential shrinking of cylinders. All inner products \(\langle B_i x,y\rangle\), \(x,y\in X\), are strictly positive.

The closed linear span \(E\) of \(X\) is invariant under every \(B_i\) and \(T=\sum B_i\). For some \(x\in X\), \(T^k x\to\langle x,1\rangle1\ne0\), so \(1\in E\). By self-adjointness \(E\) reduces \(T\), hence \(T^{1/2}\), whose restriction has dense range there. From \(T^{1/2}M_{a_i}T^{1/2} E\subset E\) and injectivity on \(E^\perp\) it follows that \(M_{a_i}E\subset E\). Consequently \(E=W\). Each \(B_i\) is injective, positive definite and self-adjoint, so it has dense range on \(W\). Products retain dense range. Every nonempty relatively open patch of \(X\) contains a whole cylinder, hence also spans \(W\) densely.

The Gram kernel \(\cos d\) constructs this Hilbert space and its unit-vector copy of \(X\) by completion of finite formal combinations modulo zero norm. An isometry between two presentations therefore extends to an orthogonal map. Work in the resulting common space. For a proposed branch \(B'_j\) of the second presentation the closed agreement sets
\[
          \{x\in X:F'_j x=F_i x\}\qquad(1\le i\le m)
\]
cover \(X\). One has nonempty relative interior. On that patch \(B'_j x=c(x)B_i x\) with \(c(x)>0\). Self-adjointness on any two points gives
\[
          c(x)\langle B_i x,y\rangle=c(y)\langle B_i x,y\rangle.
\]
The pairing is strictly positive. Thus \(c(x)\) is constant on a densely spanning set, proving \(B'_j=c_j B_i\) on all of \(W\). Conversely every branch of the first presentation occurs this way. Proportional operators would give proportional likelihoods by canceling the dense heat factors and applying to \(1\). This proves the ray assertion, including the permutation, even for overlapping images. Equivalently one can search over positive injective self-adjoint operators whose normalized action selects a successor at every point of \(X\). The proof shows that there are precisely the stated rays.

## 3. Fixing the scales from marginals

Choose any positive representative \(D_i\) on each recovered ray, and let \(\pi_i=\int a_i\,d\mu>0\) be assigned marginals. On the hyperplane \(\sum_i\pi_i z_i=0\) minimize
\[
                \lambda_{\max}\left(\sum_i e^{z_i}D_i\right).
 \tag{M5}
\]
The maximum eigenvalue is strictly convex there. For two distinct points use a unit maximizing eigenvector at an interior point of the segment, then use strict convexity of the scalar sum with positive coefficients \(\langle D_i v,v\rangle\). Coercivity follows from \(\max_i e^{z_i}\|D_i\|\) as a lower bound and positivity of the \(\pi_i\).

The true scales shifted by a common logarithm to this hyperplane attain the minimum. Indeed the Rayleigh quotient at \(1\) gives a lower bound which, by weighted arithmetic-geometric mean, is minimized at these scales and there equals the operator norm. Divide the minimizing sum by its maximum eigenvalue. This gives \(T\) and each actual \(B_i\). Its Perron vector of norm one is \(1\), oriented by positive pairings with \(X\). The bounded multipliers are uniquely determined by their forms on the dense range of \(T^{1/2}\) through (M3). This proves part 2 without differentiating a spectral radius.

## 4. What an unknown change of scales preserves

Identify two presentations as in Section 2, so \(B'_i=c_i B_i\). Write \(H=tL\), \(g=\sum_i c_i a_i\), \(C=M_{\sqrt g}\). The other heat operator in this identification is
\[
        \sum_i B'_i=T^{1/2} C^2 T^{1/2}.
\]
The polar decomposition of \(C T^{1/2}\) has a unitary polar factor since both it and its adjoint are injective. Transport the second presentation by that unitary. Its tick generator \(H'\), heat and multipliers now satisfy
\[
        e^{-H'}=C e^{-H} C,\qquad M'_{a'_i}=M_{c_i a_i/g}.
 \tag{M6}
\]
Indeed \(B'_i=(C T^{1/2})^* M_{c_i a_i/g}(C T^{1/2})\), and cancellation of the positive square-root factors gives the second formula. The inverse likelihood change uses \(g^{-1}=\sum_i a'_i/c_i\). Thus every smooth function of the first likelihood tuple corresponds to a smooth function of the second and conversely, on neighborhoods of their compact images.

**Gradient lemma.** If \(M_f=M'_{f'}\) for smooth real functions on the two manifolds, then
\[
          M_{t|\nabla f|^2}=M'_{t'|\nabla f'|^2}.
 \tag{M7}
\]
All operators here are restricted to their reached spaces. To prove this, for \(0<\alpha<\beta\) let \(P_R=\mathbf1_{[0,\alpha R^2]}(H)\) and \(Q'_R=\mathbf1_{(\beta R^2,\infty)}(H')\). The first identity of (M6) implies
\[
       \|P_R C Q'_R\|\le e^{-(\beta-\alpha)R^2/2}.
 \tag{M8}
\]
In fact the quadratic form of \(e^{-H'}\) on the high spectral subspace is bounded above by \(e^{-\beta R^2}\) and below by \(e^{-\alpha R^2}\|P_R C u\|^2\) on unit vectors \(u\) there. The reverse estimate holds with \(C^{-1}\).

Conjugate by the common phase \(U_R=e^{iR M_f}\), after complexification. On the dense smooth finite spectral sums in \(W\),
\[
         R^{-2}U_R^* H U_R v \longrightarrow t|\nabla f|^2 v.
\]
This follows by two differentiations. All smooth products used here stay in \(W\) by multiplier invariance and reduction of \(H\). The limit is a bounded multiplication \(A\) on \(W\). The same convergence holds for \(H'\) on its own dense smooth domain with limit \(A'\). For clarity, convergence on the core implies strong resolvent convergence by testing the resolvent identity first on the dense vectors \((A+i)v\) and using the uniform resolvent bound. Continuous functional calculus on the one-point compactification follows by polynomial approximation in the resolvents. Approximating a spectral cutoff from above and below then gives strong convergence of the projections at every non-atomic boundary of the limiting operator.

Since \(C\) commutes with \(U_R,A,A'\) by (M6), at common continuity points (M8) now yields
\[
          \mathbf1_{[0,\alpha]}(A)\,\mathbf1_{(\beta,\infty)}(A')=0 .
\]
The reverse estimate interchanges \(A,A'\). Send \(\beta\downarrow\alpha\) through continuity points, then use right continuity of the spectral families. They coincide, proving (M7). The large parameter in this proof probes one fixed heat operator. No time or spacing tends to zero.

Polarization recovers the bilinear gradient products \(\Gamma(f,h)=t\langle\nabla f,\nabla h\rangle\). Iterate (M7) and ordinary products. Every finite tuple in this common algebra has the same joint image on the two manifolds. Indeed the operator norm of a continuous function of a tuple is its supremum on the image, since the reached space contains the unit, is invariant under these multipliers and the volume has full support. Equivalently, apply continuous cutoffs around any image point to the unit. Compactness also gives matching points simultaneously for any countable family by finite intersection.

The differential spans of the enlarged smooth-coordinate algebra and of the ordinary gradient algebra are identical at every point. Under smooth composition the chain rule expresses the next gradient products as smooth functions of finitely many original expressions and their gradient products. The inverse coordinate change in (M6) is smooth as well. The largest size of a nonvanishing gradient Gram determinant therefore agrees in the two presentations. This proves the remaining assertion of part 1.

## 5. Finite horizontal motion rules out the remaining gauge

Regard the metric as divided by \(t\) or \(t'\) so that its gradient product is \(\Gamma\). In the first realization \(g\) is an ordinary linear combination of likelihoods. In the second the *same observable* \(g\) is the reciprocal of \(h'=\sum_i a'_i/c_i\). Both \(g\) and its reciprocal are positive smooth functions of the common coordinates.

For a real function \(f\) in the common smooth-coordinate algebra the Taylor coefficients of
\[
                u\big(\exp_x(s\nabla f(x))\big)
\]
are evaluations of expressions using only \(f,u\), products, linear combinations and \(\Gamma\). Here is a direct derivation. For small \(s\), solve \(\partial_s S=-\Gamma(S,S)/2,\ S(0)=f\) by starting geodesics at \(\nabla f\). The map \(x\mapsto\exp_x(s\nabla f(x))\) is locally invertible for small \(s\). Along it prescribe \(S=f(x)+s|\nabla f(x)|^2/2\). The first variation of the geodesic energy cancels the initial differential of \(f\), leaving the terminal velocity as the gradient of \(S\). Differentiation along the trajectory gives the asserted equation. All derivatives of \(S\) at zero now follow recursively using \(\Gamma\). Apply \(\partial_s+\Gamma(S,\cdot)\) repeatedly to \(u\) and evaluate at zero to obtain the stated coefficients.

Take \(f=g\), and choose matching points for these countably many expressions with \(u=g,1/g\). In the first model the geodesic starts horizontally, and in the second it does too since \(g=1/h'\). Along the first geodesic \(g\) is a trigonometric polynomial by hypothesis. Along the second geodesic \(h'\) is one. The product of these two scalar functions has all Taylor coefficients of the constant one by the matched jets. As a finite exponential sum it is identically one. The highest and lowest real frequencies in a product of two nonzero finite sums are the sums of the respective highest and lowest frequencies, with nonzero coefficients. Hence both factors have frequency width zero, and positivity makes both constant.

Differentiating the first at zero gives \(|\nabla g(x)|^2=0\). The initial point was arbitrary, so \(g\) is constant. The norm-one normalization of both heat operators forces \(g=1\). In the original common identification this already gives \(T'=T\), and the unit vectors agree by positivity. This proves (M4). Conversely such constants leave every branch and the angular metric unchanged. For example, with \(a_\pm=(1\pm\eta f)/3,\ a_0=1/3\) one can take \(c_+=c_-=1+s,\ c_0=1-2s\) for \(-1<s<1/2\). The symbol frequencies change, while the geometric relation and the underlying band stay fixed.

To apply this argument to word-law closure, the interpolation in [Theorem 13, Section 3](../dcet-fractals-chaos/word-closure.md) supplies rows supported on uniformly many energies. Their projected parts give Parseval resolutions inside each level. A fixed product of multiplications and energy projections applied to one projected row lies in a bounded-radius row span by the same interpolation. Powers of \(L\) on those finite spectral vectors also preserve such a bound after bounded enlargement of the radius. Double commutators thus give the finite energy counts for each fixed gradient expression. These are exactly the hypotheses of [Theorem H](../dcet21/lead_horizontal.md), including in the rank-deficient case.

## 6. Chaotic deletion and the discrete dimension

For each nonproportional positive alphabet there is a sufficiently late **fixed** tick at which deletion on \(X\) is a full one-sided shift. Indeed the ordinary predicted densities before the next observation are \(T\) applied to probability densities, hence uniformly approach \(1\) as the chosen tick increases by uniform heat mixing. For a midpoint ray, undo the injective final \(T^{1/2}\) on its image and normalize the recovered density by its integral. If the newest letter was \(i\), the result is
\[
                \frac{a_i v}{\int a_i v\,d\mu},
\]
where \(v\) is one of these predicted densities. This description persists on infinite pasts by the uniform filter convergence, or by compactness of the preceding midpoint state and continuity of the normalized update. The finitely many limits \(a_i/\int a_i\) are distinct. Thus the closed images \(F_i X\) are pairwise disjoint for every sufficiently late tick. Each branch is injective. Repeated deletion identifies all digits and gives a homeomorphism with the full shift, of entropy \(\log m\). The small cylinder diameters above make \(X\) a metric Cantor set of finite upper box dimension. No claim of noninteger dimension follows just from separation.

The inverse uses **one fixed tick** with the retained metric. Bare shift conjugacy loses all this information. For example take independent spanning alphabets of size nine on a square four-torus with its first band and on a round seven-sphere with its first band. At late ticks the two bare systems both give the nine-shift. Their metric systems cannot be isometric conjugates, since the gradient ranks are four and seven. The complete high-rank placement minima are five and eight by [the homogeneous constructions and lower bounds](../dcet22/hom_low.md).

Once \(T\) and the multiplication band are recovered, the spectral calculus of \(T\) gives every positive mixed gap in tick units. The constant vector and the Hilbert inner product give the unital band metric. Thus the same exact dimension problem, including the [binary hierarchy of Theorem 23](../dcet-fractals-chaos/binary.md), is recovered at **arbitrary multiplicity**. This does not discard spatial hypotheses on approximating microscopic models. It recovers the microscopic existence question from the metric dynamics. It does not imply that every particular recurrent hidden graph has a positive-recurrent replacement with the same placement bound.

## 7. A finite tree of distances recovers a growing block law

There is a quantitative finite-data version of the calibrated result. Start at any one point \(x_0\in X\). Take its successors, all their successors and so on, keeping the unlabeled incidences and all pairwise distances. Identify repeated points. Write \(X_j\) for the vertices through depth \(j\). In the separated case these are just iterated preimages of a point under the chaotic deletion map.

**Theorem MF.** For every sufficiently large finite \(j\), the data through depth \(j+1\) give a unique consistent labeling on all transitions out of \(X_j\), up to one permutation, by the symmetry test below. This needs no marginals. For equal marginals, exact distance data through depth \(2N\) yield estimates of the stationary length-\(N\) law satisfying
\[
       \sum_{|w|=N}|\widehat p_N(w)-p(w)|\le C N r^N,\qquad
               r=\|T|_{W\ominus\mathbb R1}\|<1
 \tag{M9}
\]
for all large \(N\). Assigned marginals on the successors of \(x_0\) also suffice. The constants and labeling threshold depend on the experiment. This controls finite depth at exact precision. It gives no uniform stability bound against perturbation of a nearly singular finite Gram matrix.

**Finite labeling.** At each \(x\), the \(m\) successors are distinct even if images of different inputs overlap. Equality \(F_i x=F_j x\) would give proportional likelihoods by injectivity of \(T^{1/2}\) and strict positivity of \(T^{1/2}x\). Number the successors of \(x_0\) arbitrarily. At every other \(x\in X_j\) try a bijective assignment \(i\mapsto y_i(x)\) of its successors. Define
\[
      G_i(x)=\frac{\langle x,y_i(x_0)\rangle}
                   {\langle y_i(x),x_0\rangle}y_i(x),\qquad
      \langle G_i(x),z\rangle=\langle x,G_i(z)\rangle
                  \quad (x,z\in X_j).
 \tag{M10}
\]
The second equality is the test. It uses only cosines of given distances. True labels pass, with \(G_i(x)=D_i x,\ D_i=B_i/\|B_i x_0\|\).

Suppose wrong assignments pass along unbounded depths. Take a diagonal subsequence stabilizing every label on the countable dense set \(D=\bigcup_j X_j\). Density follows by following any prescribed suffix, since cylinders shrink. For each \(i\) the resulting \(G_i\) on \(D\) has a unique continuous extension to \(X\). Indeed its graph has compact closure by the explicit formula, compactness and positivity of the pairings. Two limiting values over \(x\) have identical pairings with every \(z\in D\) by (M10), hence coincide by dense linear span. The closed graph over compact spaces gives continuity. The extension satisfies (M10) everywhere and is a positive multiple of one of the true successors at each point.

On a nonempty relatively open patch it therefore equals a positive multiple of \(B_k x\) for one fixed \(k\). Symmetry makes that multiple constant on the patch, as in Section 2. Pairing against the patch now gives equality \(G_i(x)=c B_k x\) on **all** of \(X\) by its dense span. The root numbering forces \(k=i\) and \(c=1/\|B_i x_0\|\). A remaining wrong label at a moving point \(x_j\in X_j\) is impossible. Pass to a subsequence with \(x_j\to x\) and the same wrong replacement \(i\mapsto k\ne i\). Pairing against every fixed \(z\in D\) in (M10) forces the limiting value to equal \(D_i x\), whereas its direction is \(F_k x\ne F_i x\). This proves eventual finite uniqueness. It does not require knowing the limiting labeling threshold to run the test.

**Recovering the scales and the unit.** For \(N\) large, (M10) gives the actions of \(D_i\) on \(V_N=\operatorname{span}X_N\), with outputs in \(V_{N+1}\). Minimize (M5) with the operators compressed to \(V_N\). Let \(z^*\) be the full-space minimizer, \(\lambda_*\) its objective value, and \(z^*+y\) the finite minimizer, with value \(\lambda_N\). Thus \(\sum\pi_i y_i=0\), and \(e^{z_i^*}D_i=\lambda_* B_i\). Put \(\delta=r^N\). The test vector
\[
                 v=\frac{T^N x_0}{\|T^N x_0\|}\in V_N
\]
is within \(O(\delta)\) of \(1\), since \(\langle1,x_0\rangle>0\) and expansion of \((\sum B_i)^N\) uses just the tree. There is no need to know \(v\) to perform the computation. Set \(\eta_i=\langle v,B_i v\rangle\). Then
\[
    \eta_i=\pi_i+O(\delta),\qquad \sum\eta_i=1-O(\delta^2),\qquad
    \sum\eta_i e^{y_i}\le\lambda_N/\lambda_*\le1.
\]
The last upper bound tests the true scales in the compressed problem. All \(y_i\) are bounded by positivity of the limiting \(\eta_i\) and their weighted zero-mean constraint with weights \(\pi_i\). Using \(e^s\ge1+s+c s^2\) on this bounded range gives
\[
       c'\|y\|^2\le C(\delta^2+\delta\|y\|).
\]
Thus \(y=O(\delta)\) and \(\lambda_N/\lambda_*=1+O(\delta^2)\).

Define \(\widehat B_i=e^{z_i^*+y_i}D_i/\lambda_N\) and \(\widehat T=\sum\widehat B_i\), using the computed scales. Though only needed on finite spans, the true extensions satisfy \(\|\widehat T-T\|=O(\delta)\) and \(\langle1,(\widehat T-T)1\rangle=O(\delta^2)\) by the same zero-mean constraint. Let \(u\in V_N\) be a unit top eigenvector of the compressed \(\widehat T\), oriented by positive pairing with \(x_0\). Its Rayleigh quotient is one. For \(s=\|u-\langle u,1\rangle1\|\), the gap of \(T\) gives
\[
           (1-r)s^2\le C(\delta^2+\delta s).
\]
Hence \(s=O(\delta)\), which also proves uniqueness of this line for large \(N\) and \(\|u-1\|=O(\delta)\) with the chosen orientation.

**All words at once.** For each chronological \(w\) of length \(N\) compute \(\widehat p_N(w)=\langle u,\widehat B_{i_N}\cdots\widehat B_{i_1}u\rangle\). This uses the **uncompressed** actions on the successive tree spans through depth \(2N\), available from (M10). Each product is its true counterpart \(B_w\) times \(1+O(N\delta)\), uniformly. For real \(a,b\in W\), positivity preservation on the original manifold yields
\[
     \sum_{|w|=N}|\langle a,B_w b\rangle|
       \le \langle |a|,T^N |b|\rangle\le\|a\|\|b\|.
\]
Here the last heat operator can act on the entire ambient \(L^2\). Using the estimate for the scale errors and for both replacements of \(u\) by \(1\) proves (M9). If a probability vector is required, take a nearest one in \(\ell^1\), at most doubling the error. This calculation avoids a factor exponential in the block length from estimating the words individually.
