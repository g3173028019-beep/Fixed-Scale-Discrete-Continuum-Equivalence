# Averaging the cometric while retaining all geodesic frequencies

## 1. Statement

A finite cover of an embedded manifold carries a lifted immersion, which need not be injective. The following theorem keeps this distinction and does not assume that the deck transformations of the final product geometry are plain translations.

**Theorem RA.** Let \(M_0\) have the frequency property of [RC](rf.md) with embedding \(F_0\). Choose a connected finite Riemannian cover \(M\) with \(\pi_1(M)=\mathbb Z^b\). There exists a smooth metric \(g_*\) on \(M\) with these properties.

1. Along each \(g_*\)-geodesic the **same** immersion \(F=F_0\circ p\) is a finite trigonometric sum, with no more distinct vector frequencies than the global bound for \(F_0\) on the original metric. In the lifted Nash charts \(g_*\) is Nash.
2. Every class of \(H^1(M;\mathbb R)\) has a \(g_*\)-parallel representative. In particular the universal Riemannian cover for \(g_*\) splits isometrically as \(\mathbb R^b\times N\), where \(N\) is compact simply connected with its own finite-frequency immersion. If \(F\) is injective the restriction to \(N\) is an embedding.
3. A connected finite cover of \(M\) is diffeomorphic to \(\mathbb T^b\times N\) with this very \(N\).

This is a construction of a new metric by at most \(b\) cometric averages. Neither a spectral identity for that metric nor a Riemannian splitting for the initial metric is claimed. No variation of any atomic spacing occurs, and no new comparison at the averaged metric is inferred by a limit.

## 2. Iterating RC with an immersion

We record the hypotheses needed to apply Sections 2–7 of RC on a compact manifold with a smooth immersion \(F:M\to\mathbb R^a\). Suppose \(g,F\) are Nash in a finite semialgebraic atlas, each geodesic restriction of the tuple is a trigonometric sum with at most \(K\) vector terms, and \(\pi_1(M)=\mathbb Z^b\). The atlas can be the one lifted from \(M_0\) on sufficiently small Nash balls. Small coordinate balls with finitely many connected overlap components admit finitely many lifted charts, and each overlap map is a restriction of a Nash base transition. We explain two places where the proof for a finite cover of an embedding in RC uses extra information.

### Lifting phase maps and the drift

Take any initial state \(w\) in \(SM\). Its observed position has distinct nonzero-amplitude frequency terms \(A_j e^{it\omega_j}\). The jets of orders \(0,\ldots,k-1\) of the position, where \(k\le K\) is the term count, determine each phase by Vandermonde inversion and division by one nonzero component of the corresponding amplitude. These jets are smooth functions of the state. On the compact closure \(Z\) of this geodesic orbit in \(SM\), they give a continuous onto map \(Q\) to the actual phase torus \(T\). This map intertwines flow and phase translation, by density of the orbit.

The fibers of \(Q\) have uniformly bounded cardinality \(L\) and uniform separation independent of \(w\). Indeed \((F(x),dF_xv)\) is a smooth immersion of the compact unit bundle, and equal phase fixes both these values. Local injectivity and a finite patch cover give the bound and separation. The sets in \(T\) where the fiber has at least \(l\) points are closed by separation and invariant under the dense one-parameter translation. They are empty or all of \(T\). Thus the cardinality is constant and \(Q\) is a finite covering. For the last assertion, separate the points over a fixed phase into disjoint neighborhoods of diameter smaller than the common separation. All nearby fibers are inside their union by compactness. Each neighborhood then contains exactly one point of each nearby fiber. The sections so obtained are continuous by the same compactness argument. They are smooth by local inversion of the velocity immersion against the phase formulas. In particular the state flow on \(Z\) is a translation on a finite torus cover, hence recurrent.

Precompose the phase torus by multiplication by \(L!\) to lift its map to \(Z\). On the dense generic set of states, there are only finitely many phase tori as coordinate subtori with fixed integer relations by the semialgebraic regular components and the analytic frequency functions there. The lifted position map has a common Lipschitz bound, by amplitude bounds and the uniformly bounded inverse of the immersion differential on tangent images. Its composition with the classifying map \(A\) of RC therefore has an integral matrix on fundamental groups with bounded entries, depending on the orbit. Its lift differs from the linear part by a periodic function of uniformly bounded oscillation. Hence (RC2) follows on generic states and then everywhere by uniform convergence. On a regular Nash component \(D\) is continuous and equals one of finitely many fixed linear combinations of the ordered frequencies on a dense subset. The statement persists at all points of the component. Split the component into finitely many semialgebraic connected strata by the equalities among these combinations. The choice of value is constant in index on each such stratum by continuity and separation of the distinct values there. Taking closure gives the semialgebraic graph of \(D\), including at the omitted nonregular points.

### Lifting the extremal torus action

RC Sections 3–6 now apply unchanged. The resulting extremal unit field \(V\) has a smooth flow \(\phi_t\) with
\[
               F(\phi_t(x))=\sum_{j=1}^l C_j(x)e^{it\lambda_j} ,   \tag{RA1}
\]
where the \(\lambda_j\) are fixed real numbers, the smooth amplitudes are obtained by interpolation, and the maps \(\phi_t\) have uniformly bounded Lipschitz constants. The amplitudes are Nash in these charts by the Vandermonde formula for the jets of orders \(0,\ldots,l-1\) along \(V\), using that \(V\) is smooth semialgebraic by the graph argument of RC. A zero amplitude at some points is permitted.

The closure of the pairs \(((e^{it\lambda_j})_j,\phi_t)\) in the phase torus times the space of continuous maps with uniform topology is compact by equicontinuity. It is an abelian group, with inverses supplied by subsequences of the inverse pairs. Its projection to the phase torus has finite uniformly separated fibers. Indeed two maps over one phase have equal observed values at every \(x\). If they agree at even one point they agree everywhere by local injectivity and connectedness. At any fixed point the possible values are uniformly separated and bounded in number. Thus the same constant-multiplicity argument as above makes this compact group a finite cover of the phase torus. Its connectedness follows by taking the closure of a connected subgroup. It is therefore a torus, with the lifted smooth group structure. Its action is smooth by local inversion of the immersion applied to the smooth formulas (RA1). This proves the version of RC needed for each averaging step.

## 3. The averaged metric and finite-frequency preservation

Take an extremal field \(V\) of unit length with \(\alpha=V^\flat\) closed, generating the compact torus action just constructed. Denote group elements by \(z\), their diffeomorphisms by \(\phi_z\), and normalized Haar measure by \(dz\). Define the new metric by
\[
             \bar g^{-1}=\int \phi_z^*(g^{-1})\,dz .              \tag{RA2}
\]
The tensor is smooth and positive definite. Since \(\alpha\) and \(V\) are invariant under the action, \(\bar g^{-1}\alpha=V\). The new metric is invariant by its definition. Thus \(V\) is Killing and \(\alpha\) is closed, which by the symmetric and antisymmetric parts of the covariant derivative makes \(V\) parallel for \(\bar g\).

We prove preservation of the **same bound** \(K\) on the number of vector frequencies. Write \(H(x,p)=\tfrac12 g^{-1}_x(p,p)\) and \(J(x,p)=p(V(x))\) on the cotangent bundle. For each real \(a>0\),
\[
              H(x,p+a\alpha_x)=H(x,p)+aJ(x,p)+a^2/2 .
\]
Translation by a closed form is symplectic and preserves base points. Thus the base curves of the Hamiltonian \(H+aJ\) are original geodesics at possibly large speeds. Removing the fast flow of \(aJ\) from a solution with fixed initial state leaves the time-dependent Hamiltonian system of \(H\circ\widehat\phi_{at}\), where \(\widehat\phi\) is the cotangent lift of the flow of \(V\). Its group average is \(\bar H=\tfrac12\bar g^{-1}(p,p)\).

On each fixed bounded time interval the solution in these moving coordinates tends uniformly to the solution of \(\bar H\) from the fixed initial state as \(a\to+\infty\). Here is an elementary justification that does not assume Diophantine frequency bounds. In a compact tube around the averaged curve all the moving vector fields have common bounds and Lipschitz constants. Along the averaged curve their integral differences from the mean tend uniformly to zero. To see this, partition into short intervals and freeze the state at the corresponding left endpoint, costing at most the mesh size times a fixed constant. For each frozen state uniformly approximate the continuous vector function of torus phase by a trigonometric polynomial. Each nonconstant character along the dense one-parameter subgroup has a nonzero frequency, so its integral after acceleration is \(O(1/a)\) uniformly in interval endpoints. First fix the mesh and approximation, then increase \(a\). In each chart the integral inequality and Gronwall's lemma now bound the difference of the actual moving solution from the averaged one up to its first exit from the tube, ruling out exit for large \(a\). Subdivide the averaged trajectory among finitely many such charts for either time direction.

Let \(x_a(t)\) be the original geodesic position given by this construction, \(y_a(t)=\phi_{-at}(x_a(t))\), and \(y(t)\) the limiting \(\bar g\)-geodesic. Then
\[
              F(x_a(t))=\sum_j C_j(y_a(t))e^{ia\lambda_j t}.       \tag{RA3}
\]
For every fixed \(j\), multiplication by \(e^{-ia\lambda_j t}\) in (RA3) gives weak convergence on compact time intervals to \(C_j(y(t))\), by uniform convergence of \(y_a\) and oscillation of the other frequencies. Weak convergence here means testing against smooth compactly supported scalar functions of \(t\).

Take any sequence \(a\to\infty\). Each left side before demodulation is a sum of at most \(K\) vector exponentials with bounded amplitudes by Fourier means. Pad by zero terms and pass to a subsequence on which all amplitudes converge and every output frequency minus \(a\lambda_j\) converges in the extended real line for all \(j\). The demodulated weak limits on that side are precisely the finite sums from bounded offsets. Each output term can contribute for at most one \(j\), since the \(\lambda_j\) are distinct. Thus
\[
                      F(y(t))=\sum_j C_j(y(t))
\]
is a trigonometric sum with at most \(K\) terms, as claimed. This proof uses the classical geodesic flow, independently of any atomic operators.


## 4. Why the averaged cometric is still Nash

Haar integration alone would not justify the Nash assertion. Use the linear coefficient of vertical Jacobi fields instead. Along the trajectory of \(V\) from \(x\), write \(Y(t)=d_x\phi_t\) and let \(J_x(t)\) denote the vertical Jacobi tensor of (RC6), now keeping track of the metric identifications. That identity gives
\[
          \frac{Y(t)^{-1}J_x(t)}{t}
             =\frac1t\int_0^t(\phi_r^* g^{-1})_x\,dr\ g^\flat_x
                       \ \longrightarrow\ \bar g^{-1}_x g^\flat_x . \tag{RA4}
\]
The average converges by dense rotation on the compact torus, by character integration or uniform trigonometric approximation.

For each coordinate velocity vector \(b_i\in T_xM\) the ambient variation
\[
                         dF_{\phi_t x} J_x(t)b_i
              = \sum_j (P_j+t Q_j)e^{it\omega_j}                 \tag{RA5}
\]
has a representation of the displayed form by RC Section 4. There is a uniform bound \(d K\) on its number of distinct terms. Indeed the proof using perturbations through regular velocities uses a basis of \(d\) directions each with at most \(K\) terms, and arbitrary coordinate variations are linear combinations of these. Choose unbounded positive times at which the torus action tends to the identity and all the phases in (RA5) tend to one. Such returns exist for a translation in any finite product of compact tori. Divide (RA5) by \(t\) on this sequence. By (RA4) and smoothness of the action the result is
\[
                  \sum_j Q_j=dF_x\,\bar g^{-1}_x g^\flat_x b_i.     \tag{RA6}
\]

The left hand side is semialgebraic in \(x\). To verify this without parameter choices for (RA5), put \(m=dK\). At each \(x\) search over at most \(m\) real frequencies and complex vector coefficients in (RA5), imposing agreement of the time derivatives of orders \(0,\ldots,4m-1\) at zero. All these conditions are real polynomial in the unknowns with semialgebraic coefficients in \(x\). Indeed the derivatives of the left hand side are obtained by differentiating finitely many geodesic jets with respect to the initial velocity in direction \(b_i\), then evaluating at \(V(x)\). Two proposed solutions have difference annihilated by a constant-coefficient ODE of order at most \(4m\), by taking every occurring root twice. Their difference therefore vanishes identically. Linear independence of exponential polynomials, after merging equal frequencies, makes the sum of the linear coefficients unique. Projection of the finite polynomial constraints gives the semialgebraic graph of this sum. A Nash left inverse to \(dF_x\) in each chart and (RA6) give the desired semialgebraic cometric. Smooth semialgebraic functions in open chart domains are Nash, as used in DG. This proves that the hypotheses of Section 2 are preserved.

## 5. Obtaining all \(b\) parallel directions

Suppose the current metric already has some parallel vector fields. Their flows are isometries isotopic to the identity and preserve every cohomology class. By uniqueness of the smooth extremizer in RC they preserve \(\alpha\), the new extremizer, and \(V\). Thus the old flows commute with the new compact action. Each old parallel one-form \(\eta\), dual to an old parallel field \(Y_0\), is invariant under \(V\). To see this, \(\alpha(Y_0)\) is constant by Cartan's formula and invariance of \(\alpha\) under \(Y_0\). Therefore \(\eta(V)=\alpha(Y_0)\) is constant, and the same formula gives \(\mathcal L_V\eta=0\). Both \(\eta\) and \(Y_0\) are preserved by the closure of the flow of \(V\). Consequently the cometric average still identifies \(\eta\) with \(Y_0\). The new metric is invariant under the old flow, so \(Y_0\) remains Killing with closed dual and hence parallel.

At each successive step choose a class outside the span of the existing parallel forms. The map from parallel forms to cohomology is injective since a parallel exact form vanishes at a maximum of its primitive. Iteration terminates after at most \(b\) steps with all classes represented by parallel one-forms. The common bound on the number of frequencies of \(F\) has been maintained throughout. If \(b=0\), no change is needed.

## 6. The smooth and metric factors

Choose a basis of parallel one-forms with integral periods inducing the given identification of \(\pi_1(M)\) with \(\mathbb Z^b\), and integrate to a submersion \(A:M\to\mathbb T^b\). Let \(Y_i\) be parallel vector fields dual to these one-forms in the evaluation pairing, obtained by a constant inverse Gram matrix. Their flows commute, are isometric, and cover the unit coordinate translations. The pullback by \(\mathbb R^b\to\mathbb T^b\) is the universal covering, since \(A_*\) is an isomorphism. Write \(N=A^{-1}(0)\). Flowing along the \(Y_i\)'s identifies that pullback with \(\mathbb R^b\times N\) isometrically, with the constant Gram metric on \(\mathbb R^b\), since the horizontal fields are orthogonal to every fiber. In particular \(N\) is connected, simply connected, compact, and totally geodesic in \(M\). The restricted immersion on \(N\) has the same frequency property.

To see the asserted **finite smooth cover** with this exact fiber \(N\), take one constant linear combination of the \(Y_i\)'s whose translation vector has rationally independent entries. The resulting flow closes up to a smooth torus action by RC Sections 5–7 and Section 2 above, since its constant-length dual after normalization is the extremizer in its class. Alternatively the closure is a torus in the compact isometry group. On this torus of actions the translations on the base are given by an onto homomorphism by density. Restrict to a coordinate subtorus of dimension \(b\) with finite kernel on the base. Pulling back by its integral matrix gives the smooth product with fiber \(N\), exactly as in RC Section 8. The deck transformations of the universal isometric splitting may act by infinite-order isometries on \(N\). The smooth finite-cover conclusion does not require these isometries to have finite order. This proves RA. \(\square\)
