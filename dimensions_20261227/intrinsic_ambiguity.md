# Any finite protocol can miss every endpoint dimension

For the nonquadratic interval class there is a sharp distinction between bounded word length and a finite list of observations. Even when **all argument slots** in each listed word can vary freely, one finite record can have extensions of every minimum smooth dimension \(D\ge2\). There are analytic scalar profiles giving this ambiguity even under [the visibility hypothesis (1)](intrinsic_six.md) that lets a single fourth sequence recover the endpoint dimension. For short prescribed steps a common finite microscopic model can have bounded degree and uniformly local jumps on a one-dimensional array.

## The theorem

Fix \(\lambda>0\) and compare the complete band through \(\lambda\), isometric to \(\langle1,f\rangle\), with \(f\) a real centered unit eigenfunction of energy \(\lambda\). A finite protocol is a finite list of lengths and waiting patterns. Gaps can include zero and can be arbitrary nonnegative real numbers here. Record the tensor at every choice of band arguments. For fixed-step comparisons take gaps to be the specified nonnegative integer multiples of \(\tau>0\).

**Theorem A.** For every such finite protocol there exists a common record, with the same \(\lambda\), unit, band inner product and action, satisfying the following statements.

1. For each integer \(k\ge1\) it has a smooth closed connected unweighted realization with a symmetric scalar interval profile of endpoint codimensions \((k,k)\). The normalized coordinate range is the same for all these profiles. They can all be chosen real analytic in the profile parametrization below, with the square visible at every even radial spectral level.
2. The **full** positive-gap word laws of these choices have different endpoint codimensions. For \(k\ge3\) the minimum dimension of each full law is \(k\), even among arbitrary smooth competitors. For \(k=1\) the minimum is two. Hence the minimum dimensions of the distinct extensions of one finite record include every integer at least two.
3. Under the fixed-step convention this same finite record has a single finite reversible positive semidefinite stochastic realization with its complete cutoff. It can be placed on a finite array of prescribed positive spacing. The stronger uniform locality statement for short steps is given below.

Equality here is exact. The choice of a finite list is made before producing the common record. There are also exceptional finite records that already determine a dimension, as in [Theorem F](intrinsic_finite.md). Thus this is a nonidentifiability result over the whole class, without a contradiction to the finite equality cases.

## Analytic profiles and perturbing the ends

Use the raw value \(x\in[-1,1]\). The symmetric law and coefficient are
\[
 \rho_{k,h}(x)=c_{k,h}(1-x^2)^{k/2-1}e^{h(x)},\qquad
 q_{k,h}(x)=\frac{\lambda}{\rho_{k,h}(x)}
                                  \int_x^1 u\rho_{k,h}(u)\,du,   \tag{1}
\]
where \(h\) is an even real analytic function on a neighborhood of the interval. Use the operator \(H=\lambda x\partial_x-q\partial_x^2\) with its radial smooth core. Its symmetry, endpoint slopes and the complete radial cutoff are as in [the sixth-order note](intrinsic_six.md). The scalar \(x\) is divided by its standard deviation for the actual band. To simplify parameter dependence, let \(\mathcal F(k,h)\in\mathbb R^M\) consist of the raw stationary tensors evaluated on the basis \(1,x\), and include \(\int x^2\rho\,dx\) as one further output. A common value of \(\mathcal F\) therefore gives the normalized comparison and the same normalized range.

For any source \(k\), any destination \(l\ge1\), and parameters \(a=(a_1,\ldots,a_r)\) in a finite-dimensional affine analytic family \(h_a=h+\sum a_j h_j\), make the change
\[
     h^{(l)}_{\epsilon,a}
                =h_a+\frac{k-l}{2}\log(\epsilon+1-x^2),
                                      \qquad\epsilon>0.           \tag{2}
\]
Use exponent \(l/2-1\) in (1) for this changed profile. It has codimension exactly \(l\) for each fixed positive \(\epsilon\). The following convergence is needed for an exact matching argument.

**Lemma A1.** The outputs in (1)–(2) are real analytic in finite parameter families for \(\epsilon>0\). On every compact real parameter box the functions
\[
                   \mathcal F(l,h^{(l)}_{\epsilon,a})
\]
converge as \(\epsilon\downarrow0\) to \(\mathcal F(k,h_a)\) in \(C^1\) with respect to \(a\). No derivative in \(\epsilon\) at zero is asserted.

**Proof, real convergence.** For \(0<\epsilon\le1\) the unnormalized densities are bounded by a constant times \((1-x^2)^{\min(k,l)/2-1}\), which is integrable. Thus they converge in \(L^1\) with their normalizing constants. The coefficients converge uniformly on closed interior subintervals. They are bounded by a common constant times \(1-x^2\) up to both ends. Indeed on the right half put \(u=1-x^2\) and substitute \(1-v^2=u t\) in the integral of (1). After dividing by the density, the ratio to \(u\) is bounded by a constant times
\[
            \int_0^1 t^{l/2-1}
                  \left(\frac{\epsilon+ut}{\epsilon+u}\right)^{(k-l)/2}\,dt ,
\]
bounded by the integral with exponent \(\min(k,l)/2-1\). The left half follows by symmetry. This proves uniform convergence of \(q\).

The resolvents \(R_\epsilon=(1+H_\epsilon)^{-1}\) contract the supremum norm by the Markov property of the radial heat evolution. For any smooth input \(f\) on the interval, \(v=R_0 f\) is smooth up to both endpoints, by elliptic regularity on a smooth cap realization and radial invariance. Hence
\[
           R_\epsilon f-v=R_\epsilon(H_0-H_\epsilon)v
\]
converges uniformly to zero by the coefficient bound. Continuous inputs follow by approximation. The same holds for every fixed polynomial in the resolvent. For any fixed positive delay \(t\), approximate \(e^{-t(y^{-1}-1)}\), extended by zero at \(y=0\), uniformly on \([0,1]\) by polynomials. The spectral theorem transfers convergence to
\[
         \|e^{-tH_\epsilon} f-e^{-tH_0} f\|_{L^2(\rho_\epsilon)}
                              \longrightarrow0
\]
for continuous \(f\). For clarity, for a fixed approximating polynomial the limiting error function at \(\epsilon=0\) is continuous, so its \(L^2(\rho_\epsilon)\) norm converges to its \(L^2(\rho_0)\) norm. Heat contraction in the varying \(L^2\) spaces and bounded multiplication by \(x\) let us propagate the conclusion through every finite word. The last integral converges by \(L^1\) convergence of the probability densities. A zero gap needs no approximation.

**Proof, analytic dependence and first derivatives.** We give the uniform parameter argument because ordinary convergence of scalar moments alone would not justify the next step. Center parameters at any real \(a_0\), use the real density there as reference \(\rho_*\), and similarly \(q_*\). Omit normalization in the ratios. For \(z\) in a fixed small complex polydisk about zero, put \(r_z=\exp(\sum z_j h_j)\), and let \(s_z\) be the ratio of the integrals in (1) with the density multiplied by \(r_z\) and with the original density. On either half interval symmetry expresses this ratio as a positive weighted average of \(r_z\) on the corresponding positive half. Consequently \(r_z^{\pm1}\) and \(s_z\) are uniformly close to one, \(r_z'\) uniformly bounded, and all depend holomorphically on \(z\) as bounded functions. These bounds are independent of small \(\epsilon\). The normalizing integral stays away from zero.

On the reference weighted \(L^2\) space use the form domain of the reference energy, with the complex form
\[
       B_z(u,v)=\int \rho_* q_*\,s_z\,u'\,
                                      (\overline v/r_z)'\,dx .
\]
For real \(z\) this represents the changed generator in the fixed scalar product, by integration by parts. The form domains coincide for changed positive real densities by equivalence of their mass and energy norms on the common smooth core. Multiplication by \(r_z^{\pm1}\) is bounded on the form domain by the derivative bound and bounded \(q_*\). For a sufficiently small polydisk
\[
          \operatorname{Re} B_z(u,u)
                 \ge \tfrac12\int \rho_*q_* |u'|^2-C\|u\|_*^2
\]
by Cauchy–Schwarz and the uniform coefficient bounds. The constants do not depend on \(\epsilon\). For any delay \(t>0\) and all large \(m\), the form \(\langle u,v\rangle_*+(t/m)B_z(u,v)\) is coercive. The associated inverse on \(L^2_*\) has norm at most \((1-Ct/m)^{-1}\) and is holomorphic by local inversion on the form domain and its dual. Its \(m\)-th power is uniformly bounded for large \(m\), and for real parameters converges to the required heat by the spectral theorem in the changed real measure.

Replace all heat factors by these powers in the word formulas. The resulting scalar functions are holomorphic and uniformly bounded on a common polydisk. Local uniform precompactness and uniqueness of holomorphic continuation from the real parameter box thus give holomorphic extensions of the exact outputs with the same bounds. Applying the same argument now as \(\epsilon\downarrow0\), the real convergence just proved identifies every subsequential limit. Cauchy's integral formula gives convergence of all first parameter derivatives on smaller compact sets. Finitely many boxes suffice. For \(\epsilon>0\) the same local proof includes \(\epsilon\) itself as a parameter, since the analytic logarithms in (2) then have bounded derivatives on a sufficiently small neighborhood. This proves the lemma.

## Exact matching by maximum rank

Let \(r\) be the largest rank of a derivative of \(\mathcal F\) in any finite list of analytic even profile directions, over all integers \(k\ge1\) and all analytic even profiles. The maximum is attained because this is a nonempty set of integers between zero and \(M\). Choose \(r\) output components \(P\mathcal F\) and \(r\) directions \(h_j\) giving an invertible minor at a maximizing profile. If \(r=0\) the arguments below use a zero-dimensional coordinate set.

The same maximum occurs for \(k=1\) by Lemma A1, applying (2) to the chosen profile. We may moreover achieve it with the following property. On writing \(x=\cos\theta\) on the doubled interval, the weighted circle diffusion extending the radial operator has a **simple** first positive eigenvalue \(\lambda\) and no additional levels through that cutoff. Indeed for \(k=1\) the circle has smooth analytic positive density proportional to \(e^{h(\cos\theta)}\) and analytic elliptic coefficient \(q(\cos\theta)/\sin^2\theta\). The weighted circle with coefficient \(\lambda A\) and density proportional to \(A^{-3/2}\), \(A=1+c\sin^2\theta,\ c>0\), is of this form. Its generator is
\[
              \lambda(-A\partial_\theta^2+\tfrac12 A'\partial_\theta).
\]
The cosine has energy \(\lambda\). In the odd sector under \(\theta\mapsto-\theta\), the sine is positive on \((0,\pi)\) and solves the Dirichlet problem at \(\lambda(1+c)\), hence is first there. The even sector is the radial problem with simple first positive energy \(\lambda\). The strict odd gap is open by comparison of the two forms and masses under small changes of the profile. Interpolate the logarithmic profile of this example linearly to a maximizing \(k=1\) profile. The determinant of the given minor is analytic along the line and nonzero at its end, so arbitrarily near the gap example there is also a maximizing profile. If desired it can be taken square-visible by interpolation to the analytic witness in [Proposition S7](intrinsic_six.md).

Fix such a base profile \(h_*\) with \(k=1\) and use the parameter family \(h_a=h_*+\sum_j a_j h_j\). In a neighborhood of zero the \(r\) outputs \(P\mathcal F(1,h_a)\) give coordinates \(y\), with inverse \(a_0(y)\). Keep a small open ball \(U\) with closure inside this coordinate neighborhood. Write
\[
                           G(y)=\mathcal F(1,h_{a_0(y)}).
\]
For **each** integer \(l\) use (2) with source \(k=1\). For all sufficiently small positive \(\epsilon\) depending on \(l\), there exist solutions \(a_\epsilon(y)\) for the same \(y\in U\) of
\[
                       P\mathcal F(l,h^{(l)}_{\epsilon,a_\epsilon(y)})=y,
\]
with \(a_\epsilon(y)\to a_0(y)\) uniformly on \(\overline U\), locally analytic for \(\epsilon>0\). To see the uniform domain, in the original \(y\)-coordinates the perturbed map tends to identity in \(C^1\) on a slightly larger closed ball by A1. The fixed point equation for its inverse is a contraction in a small ball about each \(y\), with the radius and Lipschitz bound independent of \(y\in\overline U\).

At a positive \(\epsilon\), the derivative of the entire vector of outputs in the \(a,\epsilon\) variables has rank at most \(r\). Indeed the derivative in \(\epsilon\) is also a profile direction, an analytic function of the raw value, at this particular positive \(\epsilon\). The \(r\) selected rows remain independent. Along the solution at a fixed \(y\), these rows have zero derivative in \(\epsilon\). All the other rows therefore have zero derivative as well. On the connected small interval of positive \(\epsilon\) the full vector is constant. By A1 its value is precisely \(G(y)\). This proves exact equality for every \(l\), using a single fixed positive \(\epsilon_l\) for that \(l\). No uniform lower bound on \(\epsilon_l\) is required.

### Visibility can be retained for every endpoint index

For each \(l\) the preceding procedure gives a coordinate chart of profiles realizing \(G(y)\), \(y\in U\), with independent selected derivative rows. We can require all the profiles for one common \(y\) to satisfy (1) of the sixth-order note. Here are details of the countable choice.

For a fixed \(l\) and a point \(y_0\in U\), adjoin to its profile family one extra additive direction given by the difference between the witness of Proposition S7 for this \(l\) and the profile at \(y_0\). By the inverse function theorem use coordinates \((y,v)\) with \(y=P\mathcal F\) and \(v\) the extra parameter. Shrink to a product neighborhood of \((y_0,0)\). The same maximum-rank argument in \(v\) makes the whole measured vector equal to \(G(y)\) there. Each positive even spectral projection weight of the square is real analytic and is not identically zero on this chart. Indeed the original straight segment to the witness starts inside the chart and analytic continuation along it rules out vanishing on a neighborhood.

For each level, the set of \(y\) for which the analytic function of \(v\) is not identically zero is open dense in this neighborhood of \(y_0\). Openness follows from a nonzero value, density from the identity theorem. On the residual intersection for the countable list of levels, one can choose one \(v\) avoiding all the discrete zero sets. A countable cover of \(U\) by such coordinate neighborhoods shows that the set of \(y\)'s admitting a visible realization for this \(l\) contains a residual subset of \(U\). Intersect over all positive integers \(l\). This is still nonempty by Baire. For \(l=1\) the initial odd gap may also be retained by keeping the parameter neighborhood small. The same proof in a zero-dimensional \(y\)-chart simply chooses a good \(v\) for each \(l\).

This proves simultaneous visibility. The [interval dimension theorem](intrinsic_bundles.md) gives a smooth unweighted realization of each profile with the stated minimum dimensions, using a pair of reflection caps for \(k=1\). For this last case a one-dimensional closed connected unweighted Riemannian manifold cannot give the complete two-dimensional cutoff since all its positive circle eigenvalues have multiplicity two. The finite reversible model of the common list follows by [finite positive interpolation](../reconstruction_20261226/time_moments.md), applied to any one of the smooth realizations. The same finite chain therefore has every listed tensor for all these different smooth targets. It need not have any of their full word laws. This proves Theorem A.

## Locality at a short positive step

**Theorem A2.** Fix any finite collection of integer waiting patterns and \(\lambda>0\). There exists a **fixed** analytic weighted circle profile of index one and a \(\tau_0>0\) with the following property. For every \(0<\tau<\tau_0\) its measured record for those patterns has extensions with every symmetric endpoint index \(k\ge1\). At each such positive step there is a finite microscopic chain for this common record with
\[
    N\asymp\tau^{-1/2},\qquad w_i\asymp 1/N,\qquad
    \text{maximum support degree}\le C,
\]
on a one-dimensional array \(0,a,\ldots,(N-1)a\), for any prescribed \(a>0\), with every jump at most \(Ca\). The full cutoff through \(\lambda\) and the unital comparison are exact. The constants can depend on the fixed protocol, profile and \(\lambda\), independently of the step. The other profiles may depend on the step. This uniform version need not impose simultaneous square visibility on those other profiles.

**Proof.** In the maximum-rank construction now maximize also over positive \(\tau\), still differentiating only in the profile parameters. This supplies a \(k=1\) analytic profile with the strict circle gap and a minor nonzero at some \(\tau_*>0\), by the previous argument at that step. We claim this same minor is nonzero for all sufficiently small positive \(\tau\). This follows by the analytic nonflatness argument of [UA, Lemma UA2](../reconstruction_20261226/atomic_audit_protocols.md), with the following extension to parameter derivatives.

On the fixed analytic weighted circle the heat operators in the finite words act on analytic vectors. A derivative of a heat factor in a profile direction is
\[
      -n\tau\int_0^1 e^{-(1-u)n\tau H}\dot H e^{-un\tau H}\,du
\]
for a positive integer wait \(n\). This is Duhamel's formula on smooth inputs. It follows also by subtracting the two heat equations, integrating the difference with the changed semigroup and taking the parameter derivative. The coefficient derivatives are analytic on the circle. The finite changes of positive analytic density and elliptic coefficient used here are within the setting checked in the [weighted-circle note](../reconstruction_20261226/atomic_rank_warped.md). In particular analytic multiplication maps a positive exponential spectral space \(\mathcal E_c=\operatorname{Dom}\exp(c\sqrt H)\) boundedly into a possibly smaller one, as in UA §3. The second-order operator \(\dot H\) also has this property. Indeed \(H\) maps \(\mathcal E_c\) to \(\mathcal E_{c/2}\). In the circle coordinate a first derivative is a combination of commutators with \(H\) and analytic multipliers: for \(\phi=\sin\theta,\cos\theta\) one has
\[
          [H,M_\phi]-M_{H\phi}=-2A_0\,\phi'\partial_\theta ,
\]
where \(A_0\) is the positive principal coefficient. Multiply by \(\phi'\), sum and divide by \(-2A_0\). This handles first derivatives and their compositions. The stationary density derivative just changes a fixed analytic integration factor.

Use independent Gaussian representations of the heat factors as in UA. The two heat times in the derivative formula have uniformly bounded multipliers of \(\tau\) for \(0\le u\le1\), so the complex strip and remaining exponential spectral radius can be fixed uniformly throughout the integral. The explicit factor \(\tau\) can be included as the expectation of \((\sqrt{2\tau}\,g)^2/2\) with an additional independent standard normal \(g\). Hence the determinant has representation \(\mathbb E\,F(\sqrt{2\tau}\,G)\) with \(F\) holomorphic on a common strip, of at most polynomial growth there. The proof of UA2 still applies: take the spherical average, use Taylor expansion with polynomially bounded derivatives on the real line and all finite Gaussian moments, then use the identity theorem if all even Taylor coefficients vanish. Since the minor is nonzero at \(\tau_*\), it has a finite nonzero leading order at zero. This proves the claim.

For this fixed profile and each sufficiently small positive step, repeat the inverse construction at the central profile, without any need to change it. The maximality bound holds at that step, so all endpoint classes admit exact extensions. Finally apply the bounded-degree finite-protocol theorem UA on the analytic weighted circle, with the one-dimensional and density adaptations of the weighted-circle note. In particular its local kernels, sampling and spectral gap estimates are on a fixed closed circle with analytic elliptic coefficient and simple first positive eigenvalue. The circle sites have separation and covering radius comparable to \(\sqrt\tau\), masses comparable to \(\sqrt\tau\), and maximum jump comparable from above to \(\sqrt\tau\). In cyclic order each allowed jump thus crosses at most a fixed number of indices. Map that cyclic order to the integer array by visiting even indices in increasing order and then odd indices in decreasing order. Consecutive cyclic sites move by at most two array units, including the return to zero. Multiplication of these positions by \(a\) gives exactly the stated finite jump bound and spacing. The folding preserves the upper jump bound. It makes no two-sided metric comparison between the circle and the straight line.

The parameter family establishes existence at separately fixed steps. The small-\(\tau\) estimates are used to bound the size and degree of the finite witnesses. None of their discretizations is used as a limit defining equality with a continuum.
