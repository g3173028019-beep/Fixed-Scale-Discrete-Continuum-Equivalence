# Independent local prescription of finitely many spectral moments

## 1. Statement

Fix a closed connected smooth manifold of dimension \(d\ge2\) and an integer \(m\). At a metric with simple first \(m\) positive eigenvalues choose local smooth signs of their real eigenfunctions, orthonormal for probability volume. For finite \(I\subset\{\nu\in\mathbb N_0^m:|\nu|\ge3\}\) consider
\[
       g\longmapsto\left(\lambda_1,\ldots,\lambda_m,\
                 \left(\int f^\nu\,d\mu\right)_{\nu\in I}\right).       \tag{ET1}
\]
The multi-indices avoid repeated copies of a symmetric tensor entry.

**Theorem ET.** On an open dense set of smooth metrics (ET1) is a submersion onto its Euclidean target. Here this means surjectivity already on some finite-dimensional smooth family of perturbations, and hence local independent prescription of all these numbers. Simultaneously for every \(m,I\) this holds on a residual set. On surfaces the statements hold within each prescribed smooth conformal class. Changing the eigenfunction signs only changes fixed coordinate signs.

This extends the nonvanishing statement [EC](generic_cyclicity.md). It also shows why any finite set of instantaneous tensors, even with a complete simple band and all its energies, generally contains too little information to determine the dimension or full geometry. The delayed fourth moments of [F](intrinsic_finite.md) are of a different kind.

## 2. A relation on an open family

The derivative rank is lower semicontinuous locally on the simplicity set. Indeed the derivative in any fixed smooth direction varies continuously by isolated projection and elliptic regularity. If full rank were not dense, there would be an open region of constant maximal deficient rank. Shrink it around any one of its points so that the same finite list of directions witnesses that rank. A nonzero continuous row relation can then be chosen by solving a finite nonsingular minor, setting one free coefficient to one and any other free coefficients to zero. Since those derivative columns span at all nearby metrics, the relation holds on **all** directions. One may choose signs locally. Write the coefficients at each metric as \(c_i\) on the eigenvalues and the coefficients of the polynomial \(P(x)\) supported on \(I\). These are numbers depending on the metric, constant over the manifold. We do not differentiate the choice of relation.

Put \(P_i=\partial_iP\), \(r_i=\int f_iP_i(f)\,d\mu\), and solve
\[
         (H-\lambda_i)u_i=P_i(f)-r_i f_i,\qquad u_i\perp f_i .
\]
Use the density variation \(A,\omega\) of EC. Write \(\overline{\phi}=\int\phi\,d\mu\). Normalization gives
\(\int f_i\dot f_i\,d\mu=-\frac12\int\omega(f_i^2-1)\,d\mu\).
The weak eigenvalue equation gives
\(\dot\lambda_i=\int(A(df_i,df_i)-\omega\lambda_i f_i^2)\,d\mu\).
Pair the differentiated equation with \(u_i\) as in EC. The derivative relation becomes
\[
            0=\int(\omega F-A:S)\,d\mu,\qquad
            S=\sum_i(df_i\odot du_i-c_i\,df_i\otimes df_i),
\]
\[
      F=P(f)-\overline{P(f)}+\sum_i\left(
       \lambda_i f_i u_i-\tfrac12 r_i(f_i^2-1)-c_i\lambda_i f_i^2\right).
                                                                    \tag{ET2}
\]
In particular all terms introduced by probability normalization have degree at most two in the eigenfunctions.

As in EC, \(F=0\) throughout this open set. On surfaces the conclusion follows directly from the arbitrary \(\omega\) of conformal changes. In higher dimensions use \((d-2)S=Fg\) and the oscillating contravariant density of E1. For clarity about a regularity point, the chosen coefficients are continuous under sufficiently high **finite** metric regularity: the finite isolated eigenspace projections are continuous from smooth fixed input to \(C^1\) by the contour formula, with the resolvent on a fixed contour continuous from \(H^j\) into \(H^{j+2}\) by the Neumann series when the operator coefficients are close through order \(j\). Choose \(j>d/2+2\). The same holds for reduced solutions by adding the eigenline projection to \(H-\lambda_i\) before inversion. Hence all entries of the fixed derivative minor are continuous by the weak formulas just given, and so are the chosen coefficients. The perturbation exponent can be taken larger than these regularity orders. No convergence in every smooth seminorm is needed. The uniform Sobolev and first derivative convergence arguments of EC apply to these polynomial right sides as well.

## 3. Elimination and the nonzero coefficient

On the variables \(x_i=f_i,y_i=u_i\) use the derivation
\[
       X x_i=\lambda_i x_i,\qquad
       Xy_i=\lambda_i y_i+P_i(x)-r_i x_i .
\]
It acts trivially on the numerical coefficients, including mean values, \(r_i\) and the entries of the row relation. The proof in EC gives \(XQ=0\) for each identity \(Q=0\) valid on the open region with such continuous coefficients. In that proof no differentiation of these coefficients is needed, since the oscillatory integral differentiates in spatial coordinates only. Therefore \(D(X)F=0\), with
\[
                         D(t)=\prod_{i=1}^m(t-2\lambda_i).
\]
Each \(x_i y_i\) term has now been eliminated since \((X-2\lambda_i)(x_i y_i)=x_iP_i(x)-r_i x_i^2\). Choose a metric in the open region with rationally independent positive eigenvalues and algebraic independence of the \(f_i\), by [EA](generic_algebra.md) or [CP](curvature_surface.md). In the resulting polynomial identity each coefficient of \(P\) at \(x^\nu\) is multiplied by
\[
             D(s_\nu)\left(1+\sum_i
                   \frac{\nu_i\lambda_i}{s_\nu-2\lambda_i}\right),
                     \qquad s_\nu=\sum_i\nu_i\lambda_i.           \tag{ET3}
\]
Indeed \(Xx^\nu=s_\nu x^\nu\). Rational independence and \(|\nu|\ge3\) ensure that none of the denominators vanish, including at indices absent from the monomial. The last parenthesis is nonzero by the positive-summand or single-dominant-summand inequality of (EC3), applied to the list with \(\nu_i\) copies of \(\lambda_i\). Thus every coefficient of \(P\) vanishes. Now \(u_i=r_i=0\), and the original identity \(F=0\) reduces to \(\sum_i c_i\lambda_i f_i^2=0\). Quadratic independence implies all \(c_i=0\), impossible. This proves density. Openness and the usual finite-dimensional inverse function theorem finish the proof. \(\square\)

## 4. A dimension ambiguity and its robustness

At a successful metric choose a finite complete spectral threshold with those \(m\) nonconstant modes and a strict gap after them. Consider any \(D>d\). Form a product with a fixed closed connected \((D-d)\)-manifold whose first positive energy is larger than the chosen cutoff and the next base eigenvalue. Then all displayed data agree exactly. Moreover varying the base metric in the finite submersion family preserves this property for nearby data, and gives a submersion family of \(D\)-metrics too. Consequently the sets of finite instantaneous data attainable in the two dimensions overlap on an open neighborhood in the independent coordinates of (ET1). The same neighborhood can work in every higher dimension by lifting the same base family with sufficiently high first fiber energy. All words of order at most three with arbitrary integer gaps are included when \(I\) contains the cubic entries, because their outer waiting factors act on individual eigenfunctions. This also applies to any chosen bounded order of instantaneous tensors by including their entries.

There is freedom even at one fixed transcript. In the higher-dimensional construction perturb the metric in arbitrary additional smooth directions, then solve for the original finite family parameters by the implicit function theorem to restore all displayed data. A direction transverse to the finite span yields a nonconstant curve of metrics with the same entries. This last statement is in the space of metrics. It does not claim that every such curve is nontrivial modulo diffeomorphisms. The product construction itself already proves nonisometry across dimensions. No analogous assertion about arbitrary delayed fourth or higher tensors is inferred.

## 5. A size and edge cost without coincident observations

**Theorem ET2.** On a residual set as above, give the unit and the first \(m\) nonconstant modes as a complete band at a strict cutoff. A finite reversible model matching its complete simple action and all strictly positive-gap observations through order three at a fixed time has, with \(N\) sites and \(E\) unordered off-diagonal positive edges,
\[
            N-1+E\ \ge\ m+\binom{m+2}{3} .                      \tag{ET4}
\]
In particular if each site has at most \(D\) other neighbors, \(N\ge (1+m+\binom{m+2}3)/(1+D/2)\). For \(a\)-separated sites in \(\mathbb R^n\) with jumps at most \(J\) one can replace \(D\) by \((1+2J/a)^n-1\). The proof needs no lower bound on probabilities. The conclusion is simultaneous over integer \(m,N,D\) for any one prescribed \(\tau>0\). A bound with the right side reduced by one holds simultaneously for every \(\tau>0\).

To prove this, use (ET1) with all cubic monomials and replace the first \(m\) positive eigenvalues by their strictly ordered multipliers \(e^{-\tau\lambda_i}\), a change of coordinates with nonsingular derivative. The cubic tensor is obtained with gaps \(1,1\) by dividing by the eigenmultipliers on the two outside arguments, by reversibility. It therefore agrees with the cubic tensor of any such model. Fix a graph on \(N\) named sites. Free continuous parameters for the law are at most the \(N-1\) independent probabilities and the \(E\) reversible conductances \(w_x P_{xy}\), since row sums determine the diagonal. Each normalized eigenfunction is fixed up to sign by simplicity of the designated eigenvalue on the **entire** finite space. Thus the semialgebraic set of possible multiplier and cubic data has dimension at most \(N-1+E\). In detail, the equations for the matrix, the positive weights, the orthonormal eigenvectors and their eigenvalues are polynomial after clearing denominators. Simplicity is a rank condition. Over each set of parameters there are finitely many choices of eigenvalues, vectors and signs. Projection and the dimension theorem for finite-fiber semialgebraic sets give the bound. If the bound is strictly below the displayed data dimension, the closure has empty interior. A submersion has open local image, so the inverse image of this closure on the open dense submersion set is nowhere dense there. Countable intersection over the graphs and prefixes proves (ET4). The placement is never a parameter in the observation equations.

If time is free, use \(\lambda_i=-\log(t_i)/\tau\) on the positive multiplier range instead. Restrict all parameters including \(\tau\) to compact pieces bounded away from the singularities and cover the semialgebraic data by a countable collection of compact pieces of smooth charts of dimension at most \(N-1+E\). The extra \(\tau\) parameter increases that dimension by at most one. Each image of lower dimension is compact with empty interior by the Lipschitz volume bound on compact chart pieces. The same submersion argument proves the stated loss of one. A fixed countable family of permitted times needs no loss.

**Static extension.** If all instantaneous tensors through degree \(h\ge3\) are required in addition, the same argument gives \(N-1+E\ge m+\sum_{j=3}^h\binom{m+j-1}{j}\) at fixed time. Independently, for the static tensors alone with no action,
\[
                N(m+1)\ge\binom{m+h}{h}.
\]
Indeed the parameters of \(N\) weighted \(m\)-tuples with mass one, mean zero and identity covariance have dimension \(N(m+1)-\binom{m+2}2\). For fixed positive weights the centered weighted coordinate columns lie in the orthogonal complement of the square-root mass vector and form an orthonormal \(m\)-frame there, giving dimension \(m(N-1)-m(m+1)/2\). Add \(N-1\) weight parameters. The normalization is impossible for \(N\le m\). Apply the same dimension count to the remaining moments and use (ET1) after projecting away the energies. These bounds concern generic smooth source metrics. Structured geometries with multiple eigenvalues or exact tensor symmetries fall outside the proof.
