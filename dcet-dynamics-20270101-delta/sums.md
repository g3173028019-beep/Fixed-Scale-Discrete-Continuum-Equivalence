# Unlabelled sums at random time gaps

The moment inverse of [UU and UX](review-toral-inverse.md) extends to an unknown distribution of time gaps. The order count below is sharp, including the dependence on the ambient dimension for affine families. Already for a **single unknown gap**, the degree \(d+3\) cutoff in the simultaneous infranil theorem cannot be lowered uniformly. The obstruction uses changing translations of one torus dilation and persists on an open set of seeds.

The main results divide according to what is measured. Sections 1–4 give the sharp order for at most \(m\) gaps, §§5 and 7 allow infinite-support parametric laws and state-dependent sampling, and §§8–10 remove every support and tail restriction for an independent random gap when the **whole sum law** is known. Sections 6 and 11 identify the precise stability obstruction. The measured scalar function itself remains part of all these experiments.

## 1. Observation and result

Observe the exact scalar function on its state space
\[
 V=aW+c,\qquad W=\sum_{n\ge0}\lambda^n f\circ F^n,\qquad
                     a\ne0,\quad 0<\lambda<1.
\]
The seed, map and discount are unknown. Keep the settings of [TI9–TI10](toral-inverse.md), with the filtration correction of [the review, §§1–3](review-toral-inverse.md), or those of [E](seed.md). In each case also observe some moments of the single **unlabelled sum**
\[
                       Y=V(X)+V(F^H X).                            \tag{RS1}
\]
Here \(X\) has the intrinsic equal-preimage law \(\mu\). The random positive integer \(H\) is independent of \(X\), with at most \(m\ge1\) atoms at arbitrary unknown times and with arbitrary unknown positive probabilities. There are no state labels or endpoint order in this distribution. The full scalar function is part of the data throughout. The two scalar units in (RS1) agree with those of this function. The noise-free observation is a collection of population moments, not a prescribed sample size.

The parameter count \(p\) used below is an upper bound on the continuously varying source parameters after the normalization of UU, including one for the discount if it varies freely. The relevant cases are as follows.

| Source class | Parameter count \(p\) |
|---|---:|
| Prescribed countable family of smooth expanding maps, countable discount list | \(0\) |
| Same family, all admissible discounts | \(1\) |
| All expanding affine maps on a fixed compact infranilmanifold of dimension \(d\), all admissible discounts | \(d+1\) |
| As above with prescribed countably many smooth coordinate families of dimensions at most \(b\) | \(d+b+1\) |

The last two counts decrease by one for a prescribed countable discount list. In the smooth nonlinear setting use the same Gaussian perturbation, candidate regularity and discount conditions as UX. In the affine and coordinate-family settings use a residual set of seeds in any one of the \(C^r\) spaces of UU, including \(C^\infty\), with \(C^1\) candidates.

**Theorem RS.** In each class, with those same almost-sure or residual quantifiers, the scalar and just the moments of \(Y\) of orders
\[
                            2,\ldots,2m+p                         \tag{RS2}
\]
recover the primitive map \(F\), its discount \(\lambda\), the entire law of \(H\), and the seed in the induced scalar units. The conclusion is simultaneous over all permissible sources, discounts and finite gap laws with the stated support bound. Equivalently one can use only the first \(2m+p-1\) even moments of \(|V(X)-V(F^H X)|\). If all moments are retained, no upper bound on the unknown finite support size is needed.

As in UU the primitive discount is the largest accepted multiplier below one in the Lipschitz-residual test on the scalar. If all passing multipliers are compared, including nongeneric proposed clocks, the entire ambiguity is
\[
              (\lambda^j,F^j,\mathcal L(H/j)),\qquad
                          j\mid\gcd(\operatorname{supp}H).
                                                                    \tag{RS3}
\]
Thus relatively prime gaps resolve the whole time unit even among those presentations. This conclusion still holds if the masses are irrational or arbitrarily small. If the gap law is known to be a point mass, the statement specializes to the divisor rule of the earlier review.

**Theorem RL.** The highest degree in (RS2) is optimal in the worst case in each row of the table, including the stated reductions for a fixed discount. For each \(m\) there are examples in which all moments through degree \(2m+p-1\) fail on a nonempty open set of seeds under the simultaneous quantifiers. Two disjoint \(m\)-element gap sets can give identical data at those orders, even with the very same source, seed and discount in the two presentations. The analogous bound on the number of even moments for the absolute difference is also optimal. The constructions for the two observables are separate. These are lower bounds for the indicated moment lists, not for arbitrary nonlinear statistics.

## 2. Sufficiency

The preceding scalar inverse makes every passing map \(S\) at multiplier \(\lambda^j\), \(j\ge1\), a smooth covering satisfying \(F^N S=F^{N+j}\) for some \(N\ge0\). These maps and their positive powers preserve the same equal-preimage law as \(F\), determinable from any primitive candidate by uniform inverse averages as in UX §8.1. All the assertions here use countable lists of choices at each fixed source. In the affine case use §7.1 of UU to reduce the source and each rival, simultaneously on countably many compact parameter pieces, to fixed normalized maps on a fixed compact quotient. The normalized seed varies smoothly in parameters for smooth starting seeds, so \(W\) varies smoothly in the uniform norm on compact discount pieces. The nonaffine countable case needs only analytic dependence on \(\lambda\).

A comparison of two gap laws involves powers \(F^{h_i}\) and \(S^{k_i}\). Two of these maps agree identically or agree only on a finite set. Indeed composing by \(F^N\) reduces the test to powers of \(F\). Different powers can coincide only on finite preimages of bounded-period points, finite by expansion. If the two resulting powers are identical, any agreement already implies global equality by uniqueness of lifts through the same covering. Also no positive composition of two listed maps can fix a point outside a finite set, by the same postcomposition.

Collect equal maps. The difference of the laws on the listed maps is a signed list of coefficients \(c_A\), with \(\sum_A c_A=0\). If it vanishes, any matched pair \(F^h=S^k\) forces \(h=jk\) by degrees. Then \(S\) commutes with \(F^h\), so large multiples \(l h\ge N\) give
\(S F^{lh}=F^{lh}S=F^{lh+j}\). Surjectivity gives \(S=F^j\). Matching all masses now gives exactly (RS3), and conversely all these blockings work by grouping the discounted series. It remains to exclude unequal signed lists with identical observed moments.

For fixed supports of sizes \(m_1,m_2\le m\), the two probability vectors contribute \(m_1+m_2-2\) parameters. Work on compact subsets where a chosen \(c_{A_0}\) stays away from zero, exhausting every false comparison in countably many pieces. The full parameter dimension here is at most
\[
               P=p+m_1+m_2-2\le p+2m-2 .
\]
For the moment of order \(l+1\), divide its derivative in a response direction \(g\) by \(l+1\). It is the integral of \(g\) against the continuous function
\[
 Z_l(x)=\sum_A c_A\left((W(x)+W(Ax))^l+
                 \frac1{\deg A}\sum_{Az=x}(W(z)+W(x))^l\right). \tag{RS4}
\]
All formulas are for \(W\), which suffices since the zeroth and first moments of both observed distributions already agree and an affine change acts triangularly on the remaining orders. For even moments of absolute differences replace the two powers in (RS4) by odd powers \(2l-1\) of the differences with \(W(x)\) first.

Put \(r=P+1\). At generic \(x\) the evaluation at \(A_0x\) occurs only in its own forward term by the finite coincidence facts. Choose \(r\) lists of \(r\) points each, isolating all these distinguished evaluations across all lists. Each cross-point exclusion is nowhere dense in the product of point boxes since the evaluation maps, including the inverse branches, are local diffeomorphisms. The determinant of the \(r\)-by-\(r\) evaluation matrix of \(Z_1,\ldots,Z_r\) in one list has leading part in the distinguished variables \(t_i=W(A_0x_i)\) equal to
\[
                         c_{A_0}^{\,r}\det(t_i^l)_{i,l=1}^r .
\]
This is never the zero polynomial, including when the probabilities are parameters. For differences the powers are \(2l-1\) up to sign, with the same nonvanishing conclusion.

For precision, the finite perturbation argument used here works as follows. At a fixed parameter the response evaluations at all distinct points are independent coordinates of a finite seed perturbation. Use \(g-\lambda g\circ F\) for a prescribed smooth response direction \(g\), or use density of the monomial span in the Gaussian setting. The chosen minor remains invertible on a neighborhood. In those evaluation coordinates, the simultaneous zero sets of the \(r\) determinants are covered by countably many smooth patches of codimension \(r\), since the distinguished variables are in disjoint blocks. At a multiple zero take in each block a polynomial derivative of least positive order which is nonzero, and use a predecessor derivative for the regular equation containing that stratum. The parameter-dependent coordinate change is nonsingular on the chosen box. Since \(r>P\), projection to perturbation variables is null. Thus the \(r\) moment derivatives are simultaneously independent at every parameter on the piece for a dense choice of smooth seed, and the condition is open by compactness. This uses full support of the sampling law to pass from evaluations of (RS4) to the independent integral functionals.

Choose a finite collection of response directions attaining this rank throughout the compact piece, by a finite subcover. The moment discrepancy vector now has full rank in the perturbation variables on a neighborhood. Its zero set again has codimension \(r>P\), so its projection is null. Avoidance is open in the uniform norm on the compact piece. Smooth approximation and countable intersection give the required residual assertions. For the Gaussian assertion apply the first projection argument conditionally on the other coordinates, using finite monomial directions. For the second argument take each possible rank minor in countably many such directions and condition afresh on all remaining coordinates. Simultaneous zeros with that minor nonzero have null projection by the same dimension count. This is the two-stage Fubini argument of UX, with the two vectors of weights treated as extra finite simplex parameters. Taking all support lists and all admissible \(j,N\) proves RS.

## 3. Constructing the lower-bound obstruction

The lower bound will use the *same* generator on the two sides. Thus even the entire scalar input is identical. We arrange equality of the moment vectors of two disjoint \(m\)-point gap laws at a transverse solution. The freely variable gap masses provide \(2m-2\) directions in the comparison, and the discount and changes of spatial coordinates provide the remaining \(p\). The latter directions are needed to prove sharpness for a single seed required to succeed simultaneously for all the sources and discounts.

Set
\[
              s=2m-1,\qquad R=s-1+p=2m+p-2.
\]
The proposed smaller cutoff supplies \(R\) informative moments. The case \(R=0\) is immediate since mean and total mass do not depend on the gap. For \(R>0\) use either choice
\[
  (\gamma,r_l)=(+1,l)\quad\text{or}\quad(-1,2l-1),
                             \qquad 1\le l\le R .
\]
Write \(D x=q x\bmod\mathbb Z^d\) for a dilation of the standard torus by a sufficiently large integer \(q\); normalized Haar is its equal-preimage law. For a bounded real function \(u\) on the torus let
\[
    M_h(u)_l=\frac1{r_l+1}\int\big(u(x)+\gamma u(D^h x)\big)^{r_l+1}\,dx,
       \qquad 1\le h\le s+1.
\]
These are precisely the relevant moments up to nonzero row factors. Let \(M(u)\) be the \(R\)-by-\(s\) matrix with columns \(M_h(u)-M_{s+1}(u)\), \(1\le h\le s\).

Take coefficients \(c_h=1/m\) on \(1,\ldots,m\) and \(c_h=-1/m\) on \(m+1,\ldots,2m\), and denote the first \(s\) entries by \(c'\). We seek \(M(u)c'=0\). The coefficients can vary in the two open simplices of positive and negative masses, with each side having total mass one. The tangent space in the first \(s\) entries is a hyperplane complementary to \(\mathbb R c'\) because its first \(m\) entries sum to zero. Thus if \(M(u)\) has rank \(s-1\) and kernel \(\mathbb R c'\), varying the probabilities fills its entire image.

### 3.1. A starting point where all moment columns can vary independently

Use the first base-\(q\) digit of \(x_1\) to define a bounded centered variable \(u_0\) taking \(q\) distinct real values. Let \(U_j=u_0(D^j x)\). These are independent and identically distributed for \(j\ge0\) by the ordinary independent-digit law of circle length. Take \(q>2R+2\). All lag columns coincide, so \(M(u_0)=0\).

The derivative of the entire matrix \(M\) at \(u_0\) is onto. Indeed the gradients of its entries as functions of \(x\) are
\[
          (U_0+\gamma U_h)^{r_l}
               -(U_0+\gamma U_{s+1})^{r_l}.
\]
The terms from taking the derivative at the later time cancel, because the first-symbol law on preimages of every positive depth is uniform. In a linear relation of the displayed functions, fix \(U_0\), the last symbol variable and all entries except one \(U_h\). A combination of the powers of \(U_0+\gamma U_h\) of distinct positive degrees \(r_l<q\) must be constant on all \(q\) possible values of \(U_h\). The polynomial is constant identically, so every coefficient in that column is zero. Repeat for all columns. Thus finitely many smooth perturbation directions give an invertible matrix of derivatives, since smooth functions approximate bounded cylinder functions in \(L^2\).

We will use the following precise consequence. Arbitrarily near \(u_0\) in \(L^2\), with uniform sup bounds, smooth \(u\)'s realize a whole neighborhood of zero in the matrix space, with their derivatives onto in a fixed finite span of smooth directions. First choose the directions as above, then smooth \(u_0\) by convolution and use the inverse function theorem in their coefficient variables. The polynomial moment maps on that span and all derivatives converge uniformly on compact coefficient balls to those at \(u_0\) by bounded convergence in \(L^2\) and invariance under \(D\). Thus a common smaller neighborhood of zero is attained for all sufficiently accurate smoothings. One may see this by applying contraction to the inverse linear part on a fixed small coefficient ball. Shrinking the desired neighborhood makes the coefficient corrections as small as needed.

### 3.2. The discount direction

Fix \(1/q<\lambda<1\), for example \(\lambda=1/2\) with \(q>2\). For any smooth \(u\) take the starting seed \(f=(I-\lambda U_D)u\) so that its response at this discount is \(u\). With the seed held fixed, the derivative of its response with respect to the discount is
\[
                  g_\lambda=\sum_{j\ge1}\lambda^{j-1}u\circ D^j .
\]
At \(u=u_0\), taking this derivative of \(\sum_h c_h M_h\) gives the vector
\[
      v_\lambda=
      \left(\sum_h c_h\lambda^{h-1}\right)
      \left(\mathbb E[(U_0+\gamma U_1)^{r_l}U_1]\right)_{l=1}^R .
                                                                    \tag{RS5}
\]
The only contributing digit occurs at depth \(h\), by centering and independence. The vector is nonzero, since the scalar factor is positive and the first expectation is \(\gamma\mathbb E U_1^2\). This derivative is continuous under the bounded \(L^2\) approximations of §3.1 by geometric summation. Omit this direction if the discount is fixed in advance.

If the source is fixed, the proof of RL is now short. Choose a matrix with kernel \(\mathbb R c'\) and image a complement to the span of (RS5) if the discount varies, the whole target otherwise. Scale the matrix by a small positive number and realize it as \(M(u)\) using §3.1, retaining transversality by §3.2. Varying the gap probabilities and, when appropriate, the discount gives a nonsingular \(R\)-dimensional derivative of the zero comparison. Thus every sufficiently small uniform perturbation of \(f\) still admits such a coincidence with positive probabilities by the implicit function theorem. This is a uniform-topology open obstruction since the source is fixed and the moment map is smooth in the finite parameters and continuous in the uniform seed, with the same property for the parameter derivatives. The perturbation law of E has full uniform support by polynomial approximation in the embedding and the Gaussian tail bound. The failure therefore has positive probability also on its full-measure event for identifying the primitive clock. This proves the first two rows of RL.


## 4. Sharpness simultaneous over affine translations and smooth families

Now \(p=P_0+\mathbf 1_{\{\lambda\ {\rm varies}\}}\), where \(P_0=d+b\) counts the \(d\) translation directions together with \(b\) optional smooth coordinate parameters. We realize the failure on a torus. Use
\[
        F_\theta=C_\theta D C_\theta^{-1},
        \qquad C_\theta(x)=H_z(x+t),\quad \theta=(t,z),
\]
where \(t\in\mathbb R^d\) is near zero, and \(H_z\) is a smooth family of diffeomorphisms with \(H_0=I\), \(z\in\mathbb R^b\) near zero. For \(b=0\) these are just affine translations of the dilation. The probing seed is fixed in the original coordinates. On the fixed normalized torus one computes all moments with the response
\[
             u_{\theta,\lambda}=(I-\lambda U_D)^{-1}(f\circ C_\theta).
\]
This normalization uses Haar for every parameter. Write \(Z_i\) for the \(P_0\) vector fields obtained by differentiating \(C_\theta\) at zero. The first \(d\) are the constant coordinate vectors. We will choose the others below. Any prescribed smooth fields are available as the first derivatives of the extra family by composing short-time flows.

When \(f=(I-\lambda U_D)u\) for a smooth \(u\), differentiating in direction \(Z_i\), with the seed fixed, gives
\[
 g_i(x)=du_x Z_i(x)+
          \sum_{k\ge1}\lambda^k du_{D^k x}
                 [Z_i(D^k x)-qZ_i(D^{k-1}x)].                    \tag{RS6}
\]
The next construction exploits a difference between ordinary moment values and their parameter derivatives: a small high-frequency perturbation of \(u\) can have a prescribed order-one effect on the latter while its effect on the former tends to zero.

### 4.1. Independent directions from paired frequencies

Use \(q\) larger than \(2R+2\), \(P_0+2\) and \(b+2\). For each \(i\le P_0\) let \(a_i=i\) for \(i\le d\), and \(a_i=1\) otherwise. Fix distinct positive integers \(n_i<q\), and fix \(L>s+2\). On the torus let \(v_i,w_i\) be smooth bounded amplitudes. For \(u\) smooth consider the following additional term with \(N\to\infty\) an integer and \(K>0\) fixed:
\[
     h_N(x)=\frac1{\sqrt N}\sum_{i=1}^{P_0}
       \big[v_i(x)\sin(2\pi N n_i q^L x_{a_i})
             +K w_i(x)\cos(2\pi N n_i x_{a_i})\big].             \tag{RS7}
\]
For a vector field \(Z\) let
\[
        \mathcal V_j(Z;x)=Z(D^j x)-q Z(D^{j-1}x),\qquad j\ge1 .
\]
Denote by \(B_Z(u)\) the derivative of \(\sum_h c_h M_h\) obtained from (RS6) in direction \(Z\), with the corresponding seed \((I-\lambda U_D)u\). Then
\[
            B_Z(u+h_N)=B_Z(u)+K\,\mathcal B_Z(u)+o(1),            \tag{RS8}
\]
where the \(l\)-th entry of the additional column is
\[
 \begin{split}
 -\pi r_l\sum_{i,h} n_i c_h\!
       \sum_{j\in\{0,h\}}\gamma^{\mathbf 1_{j=h}}
       \big(\lambda^{j+L}+\gamma\lambda^{j+L-h}\big)
       \int &(u+ \gamma u\circ D^h)^{r_l-1}
          (v_i\circ D^j)(w_i\circ D^{j+L})\\
            &\cdot\mathcal V_{j+L}(Z;x)_{a_i}\,dx .
 \end{split}                                                       \tag{RS9}
\]
This formula also holds when the smooth base \(u\) receives a correction tending to zero in every smooth norm, in a fixed finite-dimensional span.

To verify the formula write the derivative before expansion as the integral of
\((u+\gamma u\circ D^h)^{r_l}(g_Z+\gamma g_Z\circ D^h)\).
The perturbation is \(O(N^{-1/2})\) in norm and its differentiated part \(O(\sqrt N)\). Terms quadratic in the undifferentiated perturbation therefore give \(o(1)\). In the terms having only a differentiated perturbation the base moment factor is smooth and fixed. At time \(k\) integrate by parts in the oscillating coordinate, gaining \(1/(Nq^k)\), while differentiating the other amplitudes costs \(O(q^k)\) with constants independent of \(k\). The geometric weights then give \(O(N^{-1/2})\) after summation. Derivatives falling on the perturbation amplitudes themselves are harmless.

In the remaining mixed terms one undifferentiated perturbation occurs at time \(j=0,h\). Equal frequencies require the same coordinate and the same \(n_i\), since two distinct integers between one and \(q-1\) cannot differ by a power of \(q\). At equal times the product of a carrier with its own derivative has zero average. The only nonvanishing match is the high sine at time \(j\) with the derivative of the lower cosine at time \(j+L\); the reverse would require \(j\ge L\). The squared sine averages to \(1/2\), giving \(-\pi n_iK\). Both shifted derivative contributions in (RS6) now have strictly positive times because \(L>h\). Their weights give exactly (RS9). All nonmatching cross terms vanish by Fourier decay at fixed indices followed by dominated convergence in the geometric series. This proves (RS8).

### 4.2. Choosing a basis

We specify the amplitudes initially as functions of the first digit of \(x_1\), and then smooth them. In the space of this uniform digit choose \(b\) centered orthonormal real functions \(\zeta_1,\ldots,\zeta_b\). For \(i\le d\) let \(w_i=1\); for \(i=d+j\) let \(w_i=\zeta_j\) and prescribe \(Z_i=\zeta_j e_1\) initially. The translation fields remain constant \(e_i\). Take \(v_i=V_i(U_0)\) for functions \(V_i\) on the \(q\) values of the centered variable \(U_0\).

At this digit model with base \(u_0\), the far two digits at \(j+L\) and \(j+L-1\) in (RS9) are independent of the two measured digits. In the column for \(Z_k\), the factor \(w_i\mathcal V(Z_k)_{a_i}\) at those far digits has expectation zero unless \(i=k\). Its diagonal expectations are \(1-q\) for translations and \(1\) for the extra fields, by independence and orthonormality. The two near terms at \(j=0,h\) give the same expectation apart from their displayed coefficients: the exponent \(r_l-1\) is even in the difference experiment, and the sum experiment is symmetric. Their combined scalar factor after summing over gaps is
\[
       \lambda^L\sum_h c_h(2+\gamma(\lambda^h+\lambda^{-h}))\ne0,
\]
since \(\lambda^h+\lambda^{-h}\) increases strictly and the positive gaps are all smaller than the negative ones in the signed comparison. Thus up to nonzero multiples the new columns are
\[
        \left(r_l\,\mathbb E[(U_0+\gamma U_1)^{r_l-1}
                              V_i(U_0)]\right)_{l=1}^R .
\]
They can be prescribed arbitrarily: after conditioning on \(U_0\), the row polynomials have distinct degrees \(r_l-1<q\) and nonzero leading coefficients. Choose \(P_0\) independent columns, independent also of (RS5) when the discount varies.

Take an \(R\)-by-\(s\) matrix \(M_*\) with kernel \(\mathbb R c'\) and image complementary to these \(p\) directions. Smooth all step amplitudes and fields just chosen with bounded sup norms. Choose a smooth \(u\) close to the digit model with \(M(u)=\epsilon M_*\) for a small \(\epsilon>0\), keeping the matrix derivative surjective by §3.1. The entries of (RS9) depend continuously on these bounded approximations in \(L^2\); only fixed finite compositions appear. Thus the \(p\) selected columns, using the actual smoothed data, still complement the image of \(M_*\).

Fix \(K\) sufficiently large in (RS7) so that the columns \(B_{Z_i}(u)+K\mathcal B_{Z_i}(u)\), together with the discount direction if used, still complement that image. This follows by dividing each of the spatial columns by \(K\) and taking the limit; no bound on the derivatives of the preceding smooth approximations was assumed. The response \(u+h_N\) has moment matrix tending to \(\epsilon M_*\). Correct it in the fixed finite span of §3.1 by \(o(1)\) in every smooth norm of the correction to recover **exactly** \(\epsilon M_*\). This follows by the same uniform finite-dimensional inverse function argument since \(h_N\to0\) uniformly. Formula (RS8) applies after correction, and (RS5)'s direction, when used, converges to its value at \(u\).

For large fixed \(N\) let \(u_N\) be this corrected response and set \(f=(I-\lambda U_D)u_N\). The comparison at equal weights and at the central parameter is exactly zero. Its derivative in the \(2m-2\) weight coordinates and the \(p\) other parameters is invertible: the weight derivatives span \(\operatorname{im} M_*\), and the remaining derivatives complement that image. The normalized equations are continuously differentiable in these finite variables for \(C^1\) seeds, continuously in the seed norm, by the uniformly summable discounted series with fixed normalized map. Thus an entire nonempty open set of nearby seeds has a comparison zero at nearby permissible parameters with both probability vectors positive. This open set meets every residual seed class. In particular the construction does not rely on retaining the smooth telescoping initial response as a proposed generic counterexample.

The translation directions alone give the lower bound for the affine row. Taking the additional smooth family gives the last row. This proves RL, both with and without the varying discount. The statement concerns worst-case families of the given parameter counts. A family with redundant parameters can have a lower required order.

## 5. An unbounded waiting time with a finite-dimensional law

The unknown lag need not have finite support. A key point is to isolate **atoms**, even when other evaluation points accumulate on them. This requires a replacement for the independent polynomial-variable argument of §2.

Let the permitted laws form a countable union of families
\(\theta\mapsto \pi(\theta)=(\pi_h(\theta))_{h\ge1}\) of class \(C^1\) in \(\ell^1\), each parametrized by a second-countable smooth manifold of dimension at most \(b_0\). The parametrization need not be injective. Include all candidate laws after division of their supports by a common integer if desired. One can even allow an atom at infinity, denoting a second sample drawn independently from \(\mu\). Assume some finite lag has positive mass in the true experiment.

**Theorem RI.** Under the same source and seed quantifiers as RS, the orders
\[
                              2,\ldots,p+2b_0+2                  \tag{RI1}
\]
of the sum suffice to identify the primitive system and the exact waiting-time law. All clock alternatives are again (RS3), restricted to the permitted families, with the gcd taken on the finite part of the support and with infinity left fixed. For absolute differences use the first \(p+2b_0+1\) even moments. One residual or probability-one event works for the specified collection; the collection is fixed before choosing the seed.

For example the geometric laws \((1-\theta)\theta^{h-1}\), \(0<\theta<1\), and shifted Poisson laws \(e^{-t}t^{h-1}/(h-1)!\), \(t>0\), can both be allowed, together with all individual deterministic gaps. With all admissible discounts in a countable nonlinear source family the sum moments through degree five suffice for the whole comparison. Their support contains relatively prime integers, so a nondegenerate member of either infinite family leaves no blocked alternative. Countable unions over different finite parameter dimensions are also allowed if one keeps all sum moments and applies the result pairwise at the respective finite cutoffs.

### 5.1. Stable replacement for disjoint determinants

Take a parameter domain of dimension \(P\) and \(r=P+1\) real perturbation variables \(t=(t_1,\ldots,t_r)\). Suppose \(D_i(t)\), \(1\le i\le r\), are polynomials of degree at most \(m_0\ge1\) with \(C^1\) parameter-dependent coefficients and leading homogeneous parts sufficiently close to
\[
                             a_i t_i^{m_0},\qquad a_i\ne0.
\]
Then the set of perturbations giving a simultaneous zero **at any parameter in the domain** is null, locally on the parameter domain where this closeness holds.

For a proof set \(L=r(m_0-1)+1\). Every monomial of total degree \(L\) is divisible by some \(t_i^{m_0}\). Thus at the diagonal model one can choose a square invertible coefficient matrix from the degree-\(L\) polynomials obtained by multiplying the leading parts by degree \(L-m_0\) monomials. The same minor remains invertible nearby. With the actual full polynomials, at any common zero this expresses every degree-\(L\) monomial as a linear combination of lower-degree monomials with \(C^1\) parameter-dependent coefficients. Let \(v(t)\) list all monomials of degree below \(L\), including one. On the zero set there are matrices \(B_j\) depending only on the parameters such that
\[
                            t_j v(t)=B_j v(t).
\]
Indeed reduce the degree-\(L\) entries just obtained in the multiplication by \(t_j\). No independence of the lower monomials in a quotient algebra is required. Since \(v(t)\ne0\), each \(t_j\) separately solves the monic characteristic polynomial of \(B_j\). At each root choose a nonvanishing derivative of least positive order in that one scalar variable. Its predecessor derivative gives a regular equation through the point using only that variable and the parameters. The \(r\) equations have independent gradients in the perturbation variables, so by the implicit function theorem their regular loci are covered by countably many \(P\)-dimensional patches. Their projections into \(\mathbb R^r\) are null. This proves the claim.

### 5.2. Applying the lemma to infinitely many lags

After the clock reduction of §2, compare two laws and collect their coefficients on equal power maps. Include the split-off coefficient for the independent law. These are absolutely summable coefficients depending \(C^1\) in the sum norm. On a false comparison some **finite** map \(A_0\) has nonzero coefficient, since the total coefficient sum is zero. Work near a parameter where this holds and take \(P\le p+2b_0\). The derivative formula (RS4) now has an absolutely convergent series in the uniform norm. For the independent law add its coefficient times
\[
                     2\int(W(x)+W(z))^l\,d\mu(z).
\]
The corresponding difference version has \((W(x)-W(z))^{2l-1}\) instead. The sampling probability is nonatomic, for example because the equal-preimage probability of any singleton is at most \((\deg F)^{-n}\) for all \(n\).

Take \(r=P+1\) disjoint lists of \(r\) points each. In every row distinguish \(A_0 x_i\) from every other evaluation in **all** lists by the countable Baire exclusions of §2. All maps in these exclusions are fixed after normalization. For a given row the forward evaluations and all normalized preimage evaluations in (RS4) form a finite signed measure as a function of the sampled state, and the independent term is diffuse. Only the distinguished forward term charges the distinguished point in its own row. Each row is also polynomial in \(W(x_i)\), whose point is excluded from all designated supports.

For list number \(j\) choose a smooth response perturbation consisting of small disjoint bumps taking fixed distinct positive values \(u_1,\ldots,u_r\) at that list's distinguished points. Use just **one** variable \(t_j\) multiplying this perturbation. Shrink the supports to the designated points keeping the suprema bounded. At the chosen parameter the leading parts of the \(r\) determinant polynomials of (RS4) tend to
\[
            c_{A_0}^{\,r}\det(u_i^l)_{i,l=1}^r\,
                          t_j^{\,r(r+1)/2},\quad 1\le j\le r .
\]
Indeed at the level of each homogeneous coefficient this is bounded convergence for the finite evaluation measures; it does not require neighborhoods missing all other atoms. For the difference replace \(l\) by \(2l-1\), obtaining nonzero constants and degree \(r^2\). These leading parts are independent of the original response because the highest degree in every column uses only the perturbations.

Transport the perturbations to seeds at the chosen parameter as in UU, or approximate the needed response directions by a finite span of the Gaussian directions as in UX. The leading coefficients remain sufficiently close for the lemma on a smaller parameter box by continuity. They vary \(C^1\) on the smooth seed classes by uniform convergence in response variables and the \(\ell^1\) parameter hypothesis. In the Gaussian case the \(r\) chosen directions can be made by an invertible linear change in a finite coordinate space followed by fixing the remaining coordinates. Conditional absolute continuity is preserved. Thus §5.1 gives the full-rank step without the finite-evaluation independence used for finite support. The final submersion argument of §2 applies unchanged, simultaneously over the countable pieces.

If all collected coefficients vanish, some finite power from each side matches and the argument of (RS3) applies. Conversely equality of these power-map laws preserves the entire sum distribution. This proves RI. If the true measure consists solely of the independent atom, the map is absent from this additional experiment except through the state sampling law, and the positive-finite-mass qualification cannot be omitted.

## 6. Compactifying the gaps and the generators

Exact recovery with an unchanged scalar record does not guarantee stable recovery from approximate moments. For affine and smoothly transported affine sources the remaining instability has a precise description at a larger finite moment cutoff. The conclusions here pertain to perturbing the measured moments, with the scalar and its residual test still exact.

Adjoin one point \(\infty\) to the positive integers by the one-point compactification. It means independent sampling as in §5. Write \(\mathcal P_m\) for the compact space of probability laws on this set with at most \(m\) atoms, with weak convergence. It is the continuous image of a probability simplex times \(m\) copies of that compact space. Let \(\mathcal K\) consist of all passing **primitive** maps for the given scalar and its recovered largest multiplier, and take its closure in the uniform map metric.

**Theorem RC.** In the affine and smooth-conjugacy rows of §1, on a further residual set of seeds the following holds for every permissible source and finite support bound. Retain sufficiently many sum moments, or sufficiently many even moments of the absolute difference. Let a true law \(\pi\in\mathcal P_m\) have a nonempty finite-time support \(I\) (the subset of its support excluding \(\infty\)), and let \(g=\gcd I\). The set of all possible limits in \(\overline{\mathcal K}\times\mathcal P_m\) of primitive candidates and laws whose observed moments converge to the true ones is precisely
\[
             \{\,S\in\overline{\mathcal K}:S^g=F^g\,\}
                                  \times\{\pi\}.                  \tag{RC1}
\]
In particular the law is recovered stably. If \(g=1\), the generator is recovered stably as a map as well. At \(g>1\) only roots of the given iterate in the specified closure can obstruct this conclusion.

Here is a sufficient finite cutoff. On a fixed normalized nil cover use a uniform spatial Hölder exponent \(0<\alpha<1\) of the response on a compact discount range. For example take \(\lambda_{\max}\operatorname{Lip}(D)^\alpha<1\) for the normalized source \(D\). The family parameter count is \(p\) from §1. It suffices to take \(r\) moments, of orders \(2,\ldots,r+1\) or \(2,\ldots,2r\) even in the difference case, where
\[
                       r>p+2m-2+d/\alpha .                       \tag{RC2}
\]
The result holds simultaneously on countably many compact parameter pieces with all sufficiently small rational exponent choices. This bound is sufficient only. It need not be uniform as the discount tends to one.

### 6.1. The generator closure and uniform mixing

As in UU, work on normalized pieces with fixed deck group and fixed expanding lift \(D\). By the primitive relation \(F^NS=F^{N+1}\), every passing map has a lift
\[
                             x\mapsto c\,B D(x)
\]
where \(B\) belongs to the finite normalized linear holonomy, since \(D\) permutes that group by conjugation. Reduce \(c\) modulo the pure translation lattice into a fixed compact set. Descending affine maps of these forms constitute a compact family by closedness of the deck inclusion. All are coverings preserving the same Haar law. Their iterates have linear parts \(B_jD^j\), with \(B_j\) in the same finite group. Thus the inverse derivative bound and the equal-preimage mixing estimate in UX are **uniform** on this compact family, which contains \(\overline{\mathcal K}\).

For any continuous \(u,v\), it follows that
\[
     \int u(x)v(S^n x)\,d\mu(x)
              \longrightarrow \int u\,d\mu\int v\,d\mu
\]
uniformly over this family: integrate the inverse transfer of \(u\) against \(v\), first approximating \(u\) uniformly by Lipschitz functions. Thus all moment-vector maps under consideration extend continuously to the product of the generator family and \(\mathcal P_m\), with the stated interpretation at infinity. For a **fixed known generator** alone the same assertion holds in the nonlinear countable case too. In that case the uniqueness in §5, allowing a mass at infinity, already gives stable recovery of the law on the compact \(\mathcal P_m\) at the original cutoff (RS2).

### 6.2. Excluding additional equalities on the closure

Compare the true finite-gap powers of \(D\) to powers of any member of the compact family just described, with the independent atom if applicable. Equalities of two listed maps on an open set imply equality everywhere, by the affine lift formulas and connectedness. Distinct maps therefore coincide on closed sets with empty interior. Products of two positive powers cannot have an open fixed set, since their Jacobians have constant magnitude strictly larger than one. Thus the isolated-evaluation argument of §5 still applies at each fixed permissible parameter. In particular whenever the signed coefficients do not all cancel one can choose a finite map with nonzero coefficient and isolate its forward evaluations. If several maps agree at that parameter, the determinant uses their **combined** coefficient. Choosing small bump supports as in §5 gives the required leading-part condition on a neighborhood by continuity of the original, uncombined formulas. Fixed support lists, their finite equality patterns, nonzero coefficient lower bounds and compact chart pieces reduce to countably many local boxes. A nonidentity between listed maps may also be exhausted by positive uniform-distance lower bounds.

There is one new parameter, \(c\), with at most \(d\) real coordinates. On each fixed finite support list the moment equations, the evaluations and the determinant coefficients vary Hölder continuously of exponent \(\alpha\) in \(c\), uniformly on compact chart pieces, and \(C^1\) in the ordinary parameters for smooth seeds. Indeed the normalized response uses \(D\) only, and all finitely many candidate powers and inverse sheets vary smoothly in \(c\) in local lifts. Off the descent locus the finite evaluations admit the same local expressions. For integrals use a finite partition of unity in input charts and the corresponding local lifts. These extensions keep the Hölder estimates. Coordinates for the true source and its conjugacies appear only in the normalized smooth seed and the discount, exactly as in UU. The estimates hold also for coefficient derivatives in the seed perturbation directions.

For clarity, in both projections of the measure-zero argument of §§2 and 5 one may replace \(P\) ordinary parameters by \(P\) ordinary parameters and \(d\) parameters of Hölder exponent \(\alpha\) if the number of equations exceeds \(P+d/\alpha\). At a root with an invertible derivative in the selected variables, on a sufficiently small box that derivative is uniformly close to one fixed invertible matrix. Thus corresponding roots differ by at most a constant times the ordinary parameter difference plus the \(\alpha\)-th power of the other parameter difference, by the mean-value estimate after applying the fixed inverse. This also holds on arbitrary subsets of parameters where the root exists. In the first projection use the separate monic equations of §5.1 with their predecessor derivatives, whose coefficients have the same modulus by finite matrix inversion. In the second use the moment submersion and include unselected perturbation coordinates among the ordinary parameters. Covering the Hölder coordinates at mesh \(\epsilon^{1/\alpha}\) and the other ones at mesh \(\epsilon\) proves nullity of the projection by (RC2), using countably many such graph pieces. The density and openness proof is otherwise identical. Hence on a residual set even these compact-family comparisons imply equality of the collected coefficients.

### 6.3. The exact limits

All maps of the family have the same covering degree as \(F\), so matched powers must have the same exponent. Equality of the collected coefficients therefore forces the law to be \(\pi\) and the identities \(S^h=F^h\) for every \(h\in I\). This is equivalent to \(S^g=F^g\): write \(g=a-b\) where \(a,b\) are nonnegative integer combinations of the \(h\)'s, and cancel the common surjective right factor \(S^b=F^b\). No commutation between the two maps is needed.

Compactness and continuity in §6.1 prove inclusion of all limits in (RC1). Conversely any root there is approximated uniformly by primitive passing maps by the definition of the closure. Keeping the law \(\pi\) fixed gives the required convergence of moments. This proves RC.

**A real obstruction.** Let \(F(x)=q x\bmod1\), \(q\ge2\). Every \(S_c(x)=q x+c\bmod1\) with \(q^N c=0\bmod1\) passes the primitive test by eventual equality. These maps are dense among all circle translations of the dilation. For any \(g>1\), choose \(c=1/(1+q+\cdots+q^{g-1})\). Then \(S_c\ne F\) but \(S_c^g=F^g\), and \(c\) is not killed by a power of \(q\). Approximating it by the passing translations gives convergence of **the entire sum distributions** for every law supported on multiples of \(g\), even though the candidate generators stay a positive uniform distance from \(F\). Thus exact uniqueness on the passing class and stability on its closure have distinct answers.

## 7. State-dependent waiting and a limitation of unlabelled averages

A further extension allows the distribution of the gap to depend on the initial point. Take a finite-dimensional family of nonnegative functions \(\pi_h(x;\theta)\), \(1\le h\le\infty\), summing pointwise to one. As before, infinity denotes independent resampling of the second endpoint. Assume \(\theta\) has at most \(b_0\) parameters in countably many families, and in normalized coordinates the weight lists depend \(C^1\) on the continuous parameters in
\(\ell^1(C(M))\). In particular this holds for smooth finite lists under smooth normalization. The weights are specified by a family independent of the unknown response function. Equal weight functions define the same law even if the parametrization has repetitions.

**Theorem RW.** In these circumstances the conclusion of RI holds with the exact probability functions on the state space recovered instead of just the probabilities. For the affine-uncalibrated sum use **all** orders \(1,\ldots,p+2b_0+2\); for the absolute difference keep the same even orders as in RI. In (RS3) use the gcd of those finite times with weight function not identically zero.

Indeed group identical maps as before, now with continuous coefficients \(c_A(x)\). If any finite coefficient is not identically zero it is bounded away from zero on a nonempty open set. Choose the determinant points inside that set. In (RS4) the forward term acquires its multiplier \(c_A(x)\); the inverse term has \(c_A(z)\) **inside** the sum over preimages. The independent term uses
\[
            \int(c_\infty(x)+c_\infty(z))(W(x)+W(z))^l\,d\mu(z).
\]
The selected forward atoms are still isolated in the sense of §5.2, and the leading coefficients are nonzero constants times the product of the selected \(c_A(x_i)\) in each list. Uniform absolute summability and the parameter hypothesis justify exactly the same determinant proof. The probability functions and all maps are understood in the common state coordinates for the comparison. If every collected coefficient vanishes, any active finite time forces the same map identity as before and all the corresponding functions agree everywhere. The independent weight follows by subtraction. The first moment can now depend on the weights because the selected second sample need not have the original marginal. Including it allows the triangular affine change of variables before applying the equations of orders two and higher. For the differences the offset cancels directly.

**Why a bound on the unknown law matters.** No fixed finite collection of expectations of the observed sum can identify an unrestricted finite gap distribution. Even for a supplied \(F,V\), assign to each gap the vector of those \(r\) expected test statistics in \(\mathbb R^r\). Any \(r+2\) vectors are affinely dependent; the positive and negative parts of a nonzero affine relation, normalized by their common mass, yield two distinct gap laws with the same observations. This applies to arbitrary integrable test functions, not only powers. It does not rule out an inverse from the entire distribution for an unrestricted countably supported law. The countable-union assertion in RI requires a prescribed collection of finite-dimensional families, and is not an assertion for the full infinite-dimensional simplex.

## 8. The whole sum distribution and an arbitrary waiting-time law

There is a further result for the full distribution, without a finite-dimensional model for the unknown probabilities. The uniformity over sources and discounts here is countable. Gap distributions, in contrast, range simultaneously over the **entire probability simplex** on the compactified positive integers. Throughout this section the gap is independent of the first state and some finite time has positive mass.

**Theorem RA.** Fix a smooth expanding covering \(F\) of a closed connected manifold as in E and one discount in \((0,1)\). Include any countable list of smooth comparisons \(S\) with
\[
                  F^N S=F^{N+j},\qquad N\ge0,\quad j\ge1.
\]
For a residual set of seeds in \(C^r\), \(1\le r\le\infty\), equality of the two sum distributions built from the same response \(V\) for \(F\) and \(S\), with arbitrary compactified waiting laws, implies exact equality of the laws on power maps, including the independent atom. In particular with \(F\) fixed the waiting law is determined uniquely and continuously in the weak topology. All such comparisons \(S\) together are countable by covering uniqueness, and one can intersect over countably many \(F,\lambda\).

In the **infranil and smooth conjugacy class of TI9–TI10**, restrict to any prescribed countable list of actual sources and discounts in the admissible range. Intersecting with the scalar inverse there now gives the primitive generator, discount, seed in affine units and **arbitrary waiting law** from the function plus this one distribution. The only additional presentations among all passing multipliers are exactly the blockings by common divisors of the finite-time support, which may itself be infinite. For arbitrary smooth expanding sources the statement on waiting laws and eventual comparisons is residual, whereas the preliminary scalar inverse E used in UX is an almost-sure statement under its specified Gaussian law. We do not infer a simultaneous unconditional assertion for that larger class from two different genericity conventions.

The proof gives a uniform way to compete with infinitely many possible lag weights. At \(n\) chosen local tests the derivative will be nearly a scalar diagonal matrix **for every** signed difference of weights having a specified coefficient bounded away from zero. Exponential convergence to independence lets us compare only \(O(n)\) lags at exponentially small tolerance. The dimension of that finite weight space is then smaller than the number of tests. No rate for the tails of the actual probabilities is needed.

### 8.1. Separation estimates in the state space

The equal-preimage probability \(\mu\) has constants \(C,\kappa,K>0\) such that
\[
          C^{-1}u^K\le\mu(B(x,u))\le C u^\kappa,\qquad
   \mu\{x:d(x,F^l x)<u\}\le C u^\kappa\quad(l\ge1),              \tag{RA1}
\]
for small \(u>0\), decreasing \(\kappa\) if needed. Here are direct proofs. With \(D=\deg F>1\) use exponential expansion and bounded forward Lipschitz constant. A ball of radius \(u\) maps onto the whole manifold after \(O(\log(1/u))\) steps by inverse path lifting; it thus has mass at least \(D^{-O(\log(1/u))}\). Conversely \(F^k\) is injective on such a ball for \(k=\lfloor c\log(1/u)\rfloor\) with fixed sufficiently small \(c>0\), by keeping all intermediate diameters below the uniform separation of distinct preimages. Its mass is at most \(D^{-k}\).

For \(l\ge k\), condition on \(F^l x\). At most a proportion \(D^{-k}\) of the \(l\)-preimages lie in the \(u\)-ball about that output, by the same injectivity. For \(1\le l<k\), any \(u\)-return is within \(C_0u\) of a point fixed by \(F^l\). The local inverse sheet through the return contracts by at least the same fixed factor below one for every \(l\), and carries a sufficiently enlarged ball about the initial point into itself; this follows by lifting in a uniformly small convex normal ball. The number of fixed points is at most \(C e^{C_1 l}\), by expansivity and packing at the inverse of the \(l\)-step Lipschitz bound. Use the first ball upper estimate with its original exponent, choosing \(c\) in this second argument sufficiently small. This proves (RA1).

Combine identical maps in the countable list \(\mathcal B=\{F^h,S^k:h,k\ge1\}\). For any one fixed \(A_*\in\mathcal B\), uniformly over \(A\in\mathcal B\) distinct from \(A_*\),
\[
                 \mu\{d(A_*x,Ax)<u\}\le C_*u^\kappa .           \tag{RA2}
\]
Indeed postcompose by \(F^N\), with fixed Lipschitz constant, and use (RA1) and invariance for unequal resulting powers. Equal powers with distinct lifts give a fixed positive minimum distance by covering uniqueness and compactness; there are at most two original maps of that given effective length. Also \(\mu\{d(x,A_* A x)<u\}\le C_*u^\kappa\) for **all** \(A\in\mathcal B\), since the postcomposed powers in that comparison always differ. All the map powers preserve \(\mu\) as in UX.

### 8.2. A small finite-dimensional smoothing of scalar coincidences

Work with \(W\) itself since the common affine units preserve equality of distributions. Start in any prescribed open neighborhood of a smooth seed \(f\). Smooth seeds suffice by density. Fix a smooth embedding \(i\) of the compact state space into Euclidean space and put
\[
                     \Phi(x)=(i(x),\, i(x)i(x)^\top).
\]
An arbitrary small perturbation \(W_z=W+z\cdot\Phi\) is available by adding \((I-\lambda U_F)(z\cdot\Phi)\) to the seed. Give \(z\) normalized volume on a fixed small Euclidean ball, staying inside the required neighborhood. These functions have common bounded Hölder norms for some positive exponent \(\alpha\), by choosing \(\lambda\operatorname{Lip}(F)^\alpha<1\).

For \(0<\epsilon<1\), all the following coincidences have probability \(O(\epsilon^\zeta)\) for some \(\zeta>0\) independent of the power \(A\). The randomness is in \(z\) and the specified independent \(\mu\)-distributed states.
\[
\begin{array}{ll}
 |W_z(A_*x)-W_z(Ax)|\le C\epsilon,& A\ne A_*,\\
 |W_z(x)-W_z(A_* A x)|\le C\epsilon,& A\in\mathcal B,\\
 |W_z(x)+W_z(Ax)-W_z(y)-W_z(A_*y)|\le C\epsilon,& x,y\ \text{independent}.
\end{array}                                                        \tag{RA3}
\]
All constants may depend on the original neighborhood and fixed comparison. For a scalar affine expression in \(z\) with coefficient length at least \(\sqrt\epsilon\), slicing the ball gives \(O(\sqrt\epsilon)\). Smaller coefficients in the first two cases are controlled by (RA2) and its composition version since \(i\) is bi-Lipschitz on the compact manifold. In the last case smallness of the coefficient implies that the unordered pairs of embedded points match within \(O(\epsilon^{1/4})\). Indeed the sums match to \(O(\sqrt\epsilon)\), and subtracting outer products of the sums from twice the sums of outer products controls the difference of the two outer products of the difference vectors. For vectors \(v,w\),
\[
  \min(|v-w|,|v+w|)^2\le C\|vv^\top-ww^\top\|_{\rm HS},
\]
as follows by expanding and taking the sign of their inner product. In particular \(x\) is close either to \(y\) or to \(A_*y\). Independence and the ball bound prove (RA3). The same estimates hold for the independent map symbol \(A=\infty\) interpreted as replacing the second state \(Ax\) by a fresh sample. For the backward comparison the conditioning state is then independent of the other endpoint as well.

### 8.3. Many tests with a common diagonal derivative

Fix a distinguished \(A_*\) and a number \(\eta>0\). It suffices to exclude equal sum laws whose collected signed coefficients satisfy \(|c_{A_*}|\ge\eta\). We can exhaust all distinct map laws by countably many such choices. Fix a large integer \(n\), put \(H=\lfloor n/10\rfloor\), and retain the distinct maps in the first \(H\) powers on each side, together with the independent atom. The distinguished map is retained for all large \(n\). There are at most \(2H+1\) symbols.

Set \(\epsilon=n^{-a}\) with \(a\) large enough that the bounds in (RA3) are \(O(n^{-14})\). Use a smooth nonnegative partition of unity at scale \(u=n^{-b}\) with \(b\alpha>a+2\). Its members \(g\) have support diameter \(O(u)\), derivatives of each fixed order bounded by a fixed power of \(1/u\), and integrals at least \(c u^K\) for an adjusted fixed constant. For example normalize overlapping bumps on a maximal separated set of centers, with uniformly bounded overlap and a smaller ball on which each bump stays bounded below. Use (RA1). For an index of this partition put \(b_g=g/\int g\,d\mu\). Choosing the index with probabilities \(\int g\,d\mu\) and then a point with law \(b_g\,d\mu\) gives exactly \(\mu\).

Choose \(n\) such indices independently and write \(b_i\) for their normalized bumps. In each support fix any point \(x_i\). Write \(t_i^*=W_z(x_i)+W_z(A_*x_i)\). Construct smooth real scalar tests \(\varphi_i\) with derivative between zero and one, equal to one within distance \(\epsilon\) of \(t_i^*\) and zero outside distance \(2\epsilon\). Their second derivatives are \(O(1/\epsilon)\), and they can be chosen uniformly bounded. After the choices below these tests are held fixed when perturbing the response.

For each retained symbol \(A\) define the matrix
\[
 D^A_{ij}=\mathbb E\left[
       (b_j(X)+b_j(Y_A))\,\varphi_i'(W_z(X)+W_z(Y_A))\right],
\]
where \(Y_A=AX\), or is independent at infinity. This is the derivative with respect to perturbation by \(b_j\) of the expectation of the \(i\)-th test for that symbol. The first term is identically one on the diagonal for \(A=A_*\), by the uniform Hölder control at the chosen scale. There exist choices of \(z\) and the partition indices for which all *other* terms are at most \(n^{-4}\), simultaneously.

Indeed the expectation of each other term is \(O(n^{-14})\). In a forward term with \(i=j\), on the bump support the target \(t_i^*\) is within \(o(\epsilon)\) of \(W_z(X)+W_z(A_* X)\). Average over the index with its partition weight; this reduces the test to the first line of (RA3). In a backward term on that diagonal, approximate the target by \(W_z(Y_A)+W_z(A_*Y_A)\); averaging the index removes \(b_j(Y_A)\) because \(\sum_g g=1\), leaving the second line of (RA3). For \(i\ne j\), replace the target representative by an independently sampled point of its own normalized bump at the same \(o(\epsilon)\) cost. Averaging both indices gives the independent two-pair comparison in the third line. These reductions also apply at the independent atom. Markov's inequality and a union bound over \(O(n^3)\) terms prove the assertion.

In direction variables \(t=(t_1,\ldots,t_n)\) use the response \(W_{z,t}=W_z+\sum_j t_j b_j\), implemented by applying \(I-\lambda U_F\) to the perturbation as before. Restrict \(t\) to a cube of radius \(n^{-B}\) with \(B\) a sufficiently large fixed number. For the smooth Fréchet topology only the finitely many seminorms specifying the original neighborhood must be controlled. The bump norms in these orders and in \(C^1\) are polynomial in \(n\), and so is \(1/\epsilon\). Hence the new seed stays inside the neighborhood, all the responses have a common Hölder bound, and all the entries of the matrices above vary by at most \(n^{-4}\), using the uniform bound on \(\varphi_i''\). In particular for **every** signed coefficient vector \(c\) of \(\ell^1\)-norm at most two with \(|c_{A_*}|\ge\eta\), the derivative matrix of
\[
 \mathcal J_c(t)=
    \left(\sum_A c_A\,\mathbb E\varphi_i(W_{z,t}(X)+W_{z,t}(Y_A))\right)_{i=1}^n
\]
is within \(O(n^{-3})\) of \(c_{A_*} I_n\) in the maximum row-sum norm. Integrate the derivative along a segment to obtain
\[
               \|\mathcal J_c(t)-\mathcal J_c(t')\|_\infty
                         \ge(\eta/2)\|t-t'\|_\infty              \tag{RA4}
\]
throughout the cube for sufficiently large \(n\).

### 8.4. Tail compression and full identifiability

For any of the responses on that cube and any of the scalar tests above, replacing a lag greater than \(H\) by the independent atom costs at most \(C\theta^H\), where \(0<\theta<1\) and \(C\) are independent of \(n\), the tests and the direction choice. Indeed the kernel
\[
                          G(x,y)=\varphi_i(W_{z,t}(x)+W_{z,t}(y))
\]
has a common Hölder constant in its first variable, uniformly in the second. For map \(A=F^k\) average \(G(\cdot,y)\) over the \(k\)-preimages of \(y\), then integrate over \(y\). The contraction bound for that inverse average gives the assertion. Apply the same argument for powers of \(S\), using the exponential inverse derivative estimate in UX §8.1. In making this replacement the distinguished coefficient is unchanged for large \(H\), since a given degree can occur at most once on each side.

If the original two sum laws were equal, their truncated signed difference would therefore satisfy \(\|\mathcal J_c(t)\|_\infty\le C'\theta^H\) for some admissible \(c\). Cover the set of retained signed vectors by an \(\ell^1\)-net of mesh \(\theta^H\) with centers in that set and size at most
\[
                        (C n\theta^{-H})^{2H+1}.
\]
Uniform boundedness of the tests shows that a net center would have the same small-value property up to a fixed factor. By (RA4), for each fixed center the corresponding set of \(t\)'s has diameter \(O_\eta(\theta^H)\) in the sup norm. Thus the fraction of the perturbation cube potentially excluded is at most
\[
       (C n\theta^{-H})^{2H+1}\,
                (C_\eta n^B\theta^H)^n\longrightarrow 0,
\]
since \(H=\lfloor n/10\rfloor\). No independence between tests or between lag weights is used. This proves density of the exclusion of any coincidence with the distinguished coefficient bounded below.

Finally the coincidence condition for this fixed threshold is closed in the seed. The space of probability measures on the compactified lag set is compact for weak convergence. The coefficient at a fixed finite map depends on only finitely many isolated lag masses, so the threshold constraint is closed. The sum-law map is continuous there by mixing for continuous tests (approximate by continuous product tests on the compact state square), and changing the response uniformly changes all sum inputs uniformly. Projection of this closed condition over the compact pair of law spaces is therefore closed. Intersect the open dense exclusions over the countable thresholds, distinguished powers, comparisons, sources and discounts as stated. Equality is possible only when the collected map laws coincide. The blocking conclusion follows as in §2. With the fixed generator, compactness and injectivity also give a continuous inverse on its image. This proves RA.

The dependence on the seed topology in the last argument matters. The perturbation radii need only compensate polynomial growth of finitely many bump derivatives. This part makes no genericity claim for a fixed analytic Gaussian probability law or for simultaneous uncountably many discounts.

## 9. Simultaneous arbitrary waiting laws over all the parameters

The countable parameter qualification in RA can be removed for the affine and coordinate-family classes by strengthening the baseline selection step. The following also gives a route to one common smooth random seed for general nonlinear expanding maps from a prescribed countable class. The random law is specified in §10 and differs from the analytic-only perturbation of UX.

**Theorem RU.** For each of the affine and transported affine families in §1, one residual set of seeds works simultaneously for all the indicated sources and all admissible discounts. The scalar and the entire law of the sum determine the primitive generator, seed in observed units, discount and **any** independent gap law on the compactified positive integers with a positive finite-time part. All possible alternative passing clocks are precisely the common-divisor blockings. The same assertion for a supplied countable family of expanding maps and all their discounts holds for the comparison step against eventual rivals on a residual set. The map-recognition step for the latter family will be combined with it probabilistically in §10.

### 9.1. Uniform baseline selection

Fix a compact parameter piece in the normalization of UU in the preceding review. Write \(p\) for its parameter dimension bound. In the normalized coordinates the generator, competing map and transfer probability are fixed, and the response \(W_\theta\) depends continuously differentiably in uniform norm on the ordinary parameters for smooth starting seeds, with locally uniform bounds for bounded \(C^1\) seeds. For the nonlinear countable families only the discount varies. Work in smooth charts and smaller compact pieces as necessary. The proof of (RA1)–(RA3) on these pieces uses one fixed expanding map; on the nil quotient one can use an adapted expanding norm or a fixed expanding power. For the latter, inverse bounds are \(C\Lambda^{-n}\) and finitely many small periods in (RA1) are handled by the inverse function theorem at hyperbolic fixed points. Fix one comparison and distinguished finite atom as before.

We need a single small perturbation for which the coincidence probabilities in (RA3), now taken **only over the sampled states**, are at most \(n^{-14}\) for all parameters and all \(O(n)\) tested maps. As in §8 set \(\epsilon=n^{-a}\). All fixed constant enlargements required below can be built into the tolerance from the outset.

Here are the details. Take \(t=2p+8\), \(L=4t\), \(\delta=\epsilon^\beta\) with \(\beta=1/(4L(p+1))\). Use as response test directions a basis of the ambient embedding polynomials through degree \(L\) on the normalized manifold, or the full finite list of monomials. At each parameter in a net of mesh \(\delta^L\) choose smooth seed directions inducing these response directions exactly there, by the transport in UU. For fixed \(L\) the norms of each chosen direction in each prescribed finite number of derivatives are uniformly bounded. The net size is \(O(\delta^{-Lp})\). Perturb the starting seed by all these lists with independent coefficients uniform in a box of side \(c\delta^{Lp}\), with \(c\) sufficiently small for the desired neighborhood. Parameter Lipschitz constants remain bounded. At any given parameter the nearest net list supplies response directions within \(O(\delta^L)\) of their desired values in uniform norm.

For a coincidence of any line of (RA3), the linear functional of a response is a signed combination of two or four point evaluations. In a random draw the probability that any two of the two or four locations are within \(\delta\) is \(O(\delta^\kappa)\). In the first two lines this follows from (RA2) and its composition version. In the last line use independence between the two state pairs and (RA1)–(RA2) for each internal pair, by postcomposition for the candidate lag. For the independent atom the independent-state estimate suffices. Each location individually has marginal \(\mu\), so avoiding the points of up to \(k\) earlier independent draws has the same estimate with a constant depending on \(k\).

Take \(k\) independent draws at this same symbol comparison, with \(k\) a large fixed integer. Call a draw good if its points are separated by \(\delta\) from each other and from the points in every preceding draw. The probability of fewer than \(t\) good draws is bounded by \(C_k\delta^{\kappa(k-t+1)}\), by exposing the draws in order and summing over possible bad indices. Take \(k\) large enough to make this \(O(\epsilon^{p+4})\). For \(t\) good draws the \(t\) evaluation rows on the polynomial list admit a right inverse of norm \(O(\delta^{-(4t-1)})\). Indeed interpolate one prescribed point against all the others by multiplying at most \(4t-1\) affine linear factors, each zero at one other embedded point and one at the prescribed point, with coefficient norms \(O(1/\delta)\). Each signed row has an isolated coefficient of magnitude one. The nearest net perturbation remains surjective with right inverse \(O(\delta^{-L})\), by the error estimate and the gain of one power of \(\delta\).

Condition on all other lists. The probability over this one coefficient box of satisfying even these \(t\) inequalities is at most
\[
             C(\epsilon\delta^{-L(p+1)})^t=O(\epsilon^{3t/4}).
\]
For example choose a maximal-volume \(t\)-column minor. Its determinant is at least a constant times \(\delta^{Lt}\) by the singular value bound and the finite number of columns. Integrating over the independent state draws proves a \(k\)-th moment bound \(O(\epsilon^{p+4})\) for the random state coincidence probability. Markov thus bounds the probability that it exceeds \(\epsilon^{1/k}\) by \(O(\epsilon^{p+3})\).

Use now a parameter net of mesh \(O(\epsilon)\), taking the initial tolerance enlarged by a constant. Since the normalized maps in these tests are fixed and the response has a bounded parameter Lipschitz constant, the estimate transfers to every parameter. This costs \(O(\epsilon^{-p})\) tests per retained symbol. Taking \(a>15k\) handles the union over \(O(n)\) symbols and gives the desired uniform \(n^{-14}\) coincidence bound with positive probability for each sufficiently large \(n\). The seed found may depend on \(n\). This is enough for density.

### 9.2. Many perturbation cubes, one comparison

At each fixed parameter the construction of §8.3 now needs only the random partition indices; the baseline has already been chosen. For that parameter take a successful array of \(n\) normalized bumps and scalar tests, with the same spatial radius \(n^{-b}\) as there. Transport the response perturbations to the original seeds. On a parameter neighborhood of radius \(n^{-K_0}\), with \(K_0\) fixed sufficiently large, the derivative estimates still hold with at most a constant enlargement of the errors. Indeed all the relevant derivatives in parameters cost at most fixed powers of \(n\): the scalar test has second derivative \(O(n^a)\), and the transported seed directions have polynomial \(C^1\) bounds. The base response is uniformly Lipschitz in parameters. Neither the normalized iteration nor the transfer law is varying.

Use polynomially many such arrays to cover the compact parameter piece and perturb by **all** the arrays, using a product of cubes of radius \(n^{-B_0}\). Enlarge \(B_0\) once to absorb the polynomial number of directions, keep the seeds in the required neighborhood and preserve the derivative bounds of every array in its own neighborhood. For a tested parameter, with all other arrays fixed arbitrarily, (RA4) holds in its own \(n\)-variable block. The tail compression and signed-coefficient nets of §8.4 are uniform. For the ordinary parameters use one additional net of mesh \(c\theta^H\), where \(0<\theta<1\) here is the mixing rate. At each net point use one array applying there. If an exact coincidence occurs at a nearby parameter, the tests chosen at this net point still have expectations differing by \(O(\theta^H)\), by their uniform Lipschitz bound and that of the response in parameters. Thus by Fubini the total exceptional fraction of the product cube is at most
\[
      C\theta^{-pH}(C n\theta^{-H})^{2H+1}
                          (C_\eta n^{B_0}\theta^H)^n\to0 .
\]
No independence between the successful-array events was used. As before compactness of parameters, closed threshold constraints, and compactness of both full probability simplexes give openness. This proves density and then RU by countable intersection, including the scalar inverse TI9–TI10 when applicable.

## 10. One smooth random seed for nonlinear systems and arbitrary gaps

**Theorem RG.** For any prescribed countable class of smooth nonlinear expanding sources on a fixed closed manifold as in E, a single smooth random seed law, independent of which member and discount are used, gives almost surely the entire conclusion of RU including the inverse of the primitive generator. All admissible discounts and all independent gap laws with nonempty finite-time support are simultaneous. The moment cutoff conclusion of RS for bounded-size gap laws also holds for this law. In finite-dimensional waiting families RI applies for each prescribed countable collection as before.

We describe the law because combining a probability-one event for one ensemble with a residual event from another argument would not suffice. It is allowed to depend on the countable class. The aim here is a smooth ensemble with full smooth support, not an assertion about an analytic-only ensemble.

### 10.1. The directions

Start with the Gaussian perturbation of [E](seed.md), with smooth deterministic mean. Add independent real standard Gaussian coefficients on the following smooth directions with positive weights.

* For each listed \(F\), include the embedding monomials through degree \(12\) and their compositions with \(F\). For the proof of §9.1 with \(p=1\), take \(t=3\), \(L=12\) and use exact response directions as below, with \(\beta>0\) sufficiently small.
* For each listed \(F\) take the smooth partitions of §8.3 on all dyadic spatial scales \(2^{-l}\), using its equal-preimage measure to normalize the bumps. Include both \(b_i\) and \(b_i\circ F\) for every normalized bump, with the same weight \(c_F e^{-l^2}\) on both. The fixed factor \(c_F>0\) may depend on the source but not the resolution.

For each fixed source the number and any fixed finite derivative norms of these last directions are bounded by constants times \(e^{C l}\) at scale \(l\), by the ball lower bound in (RA1) and the chain rule. One can choose the source weights by taking \(c_{F_j}\) so small that the expected absolute sum of the norms through order \(j\) of all added terms for the \(j\)-th source is below \(2^{-j}\), using the same factor on its finite polynomial list. Thus the series converges almost surely in all smooth norms. Its law has full smooth support: smooth functions extend locally from the compact embedded manifold and can be extended using a smooth partition and cutoff, then approximated through any fixed derivative order by Gaussian convolution followed by polynomial truncation on a compact neighborhood. The original monomial perturbations therefore have dense finite span, and the remaining Gaussian tail can be made small with positive probability in every prescribed finite list of seminorms. Conditioning on the added terms leaves the law of E with a smooth mean, proving the needed scalar inverse. The finite moment rank argument of UX likewise survives conditioning on the added terms.

### 10.2. A baseline independent of the chosen scale

Fix one source, one comparison, one threshold, and a compact discount interval. Work at \(n=2^j\) with \(j\) large. For the second perturbation argument delete temporarily the whole block of bump coefficients for this source at the one scale \(l\) with \(2^{-l}\asymp n^{-b}\). Keep the polynomial list and all other directions. The resulting baseline almost surely has bounded \(C^1\) norms independently of these deletions, by absolute summability. Work successively on the events of a fixed integer upper bound on those norms.

The \(k\)-th moment argument of §9.1 for the baseline works directly using the retained Gaussian polynomial list. At a fixed discount the two directions \(g,g\circ F\) give exactly the response direction \(g\) by taking the coefficient combination \((1,-\lambda)\). Its normalized length factor is bounded away from zero on the interval. One can rotate the two independent Gaussian coordinates first and condition on the transverse direction. Thus no polynomial parameter net of seed directions is required for interpolation. For three good rows the small-value probability is \(O((\epsilon\delta^{-12})^3)\) by the same minor bound and the bounded Gaussian density. Choose \(\beta<1/48\), and \(k\) so large that the probability of insufficiently many good rows is \(O(\epsilon^3)\). The \(k\)-th moment is \(O(\epsilon^{9/4})\). The probability of exceeding \(\epsilon^{1/(4k)}\) is \(O(\epsilon^2)\). Uniformity in the discount costs \(O(\epsilon^{-1})\) net points, using the fixed norm bound for this transfer only. Taking \(a>60k\), the union over the \(O(n)\) comparisons is summable in dyadic \(n\). The estimates at individual net points are unconditional, so the norm bound has not been imposed as a conditioning on the Gaussian variables. This proves the simultaneous baseline estimate for all sufficiently large selected scales almost surely.

### 10.3. The small remaining perturbations

Condition now on the baseline, not on any of the deleted coordinates. At each tested discount choose successful partition indices as in §8.3, using the same spatial scale \(l\). The \(n\) chosen indices are distinct: a repeated direction would make identical columns in a matrix within \(o(1)\) in maximum row-sum norm of the identity for the distinguished symbol. A measurable choice is obtained by taking the first successful list in a fixed enumeration of the finite possibilities at that scale.

Use an exponential discount net as in §9.2. At a fixed net point rotate each deleted pair of coefficients on \(b_i,b_i\circ F\) to the unit vector proportional to \((1,-\lambda)\) and its orthogonal complement. The selected first coordinates give independent response perturbations along the \(b_i\)'s with common standard deviation
\[
                     c_F e^{-l^2}/\sqrt{1+\lambda^2}.
\]
This rotation can be chosen separately at each net point since the final bound uses a union, not an independence assertion between points. The event of any original deleted coordinate exceeding \(n\) in absolute value has summable probability by the Gaussian tails and the polynomial size of the block. On its complement all the rotated coordinates are bounded by \(2n\). Throughout that larger cube the response changes in sup norm by at most \(e^{-l^2}\) times a fixed polynomial in \(n\), and the same bound holds for the \(C^1\) change in the **seed**. Thus the derivative approximation (RA4), the Hölder bounds and the transfer between net points remain valid. Here \(l\) grows proportionally to \(\log n\).

For each signed-coefficient net center and each discount net point, fix the unselected rotated coordinates and use (RA4) on the selected \(n\) directions. The small-value set in those response coordinates has diameter \(O_\eta(\theta^H)\). Its conditional Gaussian probability is at most
\[
                       (C_\eta e^{l^2}\theta^H)^n .
\]
This uses the unconditional density in the selected variables to bound the intersection with the stated cube. Multiplying by the net costs in §9.2 still gives a summable sequence since \(n l^2=O(n(\log n)^2)\) and the leading loss is of order \(n^2\). Fubini, the baseline estimate and summability exclude every false law comparison almost surely. Conditions hold on countably many compact discount intervals, candidate lifts and thresholds. Intersecting also over the source list proves RG.

No density, tail bound, recurrence pattern or parametric dimension of the unknown waiting-time probabilities enters RA, RU or RG. The price for that generality is retaining the whole sum distribution rather than a finite moment list.

## 11. Stability with the full distribution and arbitrary gap support

For the affine and transported affine classes the countable-lag theorem has a stable version. Use the same conventions and exact scalar as in §6. There is no bound on the support of either gap law. On a further residual set of seeds Theorem RC holds with \(\mathcal P_m\) replaced by the space of **all** probability measures on the compactified lag set, and convergence of the observed moments replaced by weak convergence of the sum distributions. The gcd in (RC1) is taken over the nonempty finite-time part of the support, even if this subset of the integers is infinite. A finite subset has the same gcd by stabilization of successive positive gcds.

Here are the details extending the high-dimensional perturbation argument to a continuum of candidate translations. Work in a fixed normalized model, and use the whole compact family \(S(x)=cBD(x)\) from §6.1, which contains the generator closure. The finite linear choices \(B\) can be treated separately. In addition to the original source parameters \(\theta\), use local coordinates for \(c\) in a fixed compact subset of the group. In the following argument the sampling law on the normalized manifold remains fixed.

Choose a distinguished finite power \(A_*\), of either family, and work on a compact piece where it either agrees identically with the other power of the same degree or stays a fixed positive uniform map-distance away from it. These are countably many closed conditions covering the choices. The distinguished coefficient includes both contributions in the equality case. Exhaust false comparisons with lower bounds on its magnitude as in §8. All other powers of different degrees are distinct from it. Other coincidences need not be classified.

**Uniform sublevel estimates.** The estimates of §8.1 hold uniformly on such pieces. For a large power \(A\) of a member of the compact family its local inverse branches on fixed small convex balls have Lipschitz constants \(O(\theta_0^{h})\) for some \(0<\theta_0<1\), where \(h\) is the power. In the event \(d(A_*x,Ax)<u\), condition on \(y=Ax\). On each inverse branch \(x=x(y)\), the map \(y\mapsto A_*x(y)\) has Lipschitz constant at most \(1/2\) for all sufficiently large powers, uniformly since the distinguished depth is fixed. The successful subset of the ball has diameter at most \(4u\) by two applications of the triangle inequality. Its Haar volume is \(O(u^d)\). Averaging uniformly over branches and summing a fixed finite cover preserves this bound. The same argument proves the ordinary return estimate and the one for \(A_*A\), using its own contracting inverse branches. All maps here preserve Haar and have constant covering Jacobians.

For the finitely many remaining powers, in local normalized coordinates the maps are analytic in the state, and two compared maps do not agree on an open set. This includes comparisons with the identity for positive products. At each coincidence a finite-order directional derivative of a difference component in the state variable is nonzero, and remains bounded away from zero in a neighborhood in the joint parameters and state. Compactness gives a finite cover of these coincidences. In such a box a scalar function with \(k\)-th derivative in the designated direction bounded away from zero has one-dimensional sublevel length \(O(u^{1/k})\): \(k+1\) ordered sublevel points at mutual gaps greater than a sufficiently large multiple of \(u^{1/k}\) would violate the divided-difference mean value theorem. Fubini and the finite cover give a uniform positive power bound. No analyticity of the original smooth coordinate changes is needed since the comparisons use the normalized manifold.

**Two truncation lengths.** For the determinant estimates of §§8.2–8.3 and the baseline of §9 use only powers of length at most \(L_n=\lceil C\log n\rceil\), and the independent symbol. In contrast, the small-value test of §8.4 still compresses the laws at length \(H=\lfloor n/10\rfloor\). The shorter cutoff is enough for the derivative because the kernels
\[
          (b_j(x)+b_j(y))\,\varphi_i'(W(x)+W(y))
\]
have Hölder norm in the first variable bounded by a fixed polynomial in \(n\). Thus for all \(h>L_n\) the derivative entries differ from their independent versions by at most \(n^{-5}\), by the uniform transfer estimate, if \(C\) is large. This applies on the entire final perturbation cube.

To avoid any dependence loop in choosing exponents, note that for the first sublevel selection one can sample the powers of arbitrary length by a polynomial size net in the **translation of that power**. Concretely, after shrinking the generator parameter neighborhoods, the linear part and descent images of a finite set of lattice generators are fixed for the normalized generator. Indeed the conjugated lattice generators vary continuously in the discrete lattice on the permissible locus. Consequently any two permissible generator lifts there differ by a central left translation: their relative multiplier centralizes a finite-index image of the lattice, which generates the Lie algebra. For the full infranilmanifold the relative translation also commutes with all the conjugated deck elements, since the same argument fixes those images. Its central vector is therefore fixed by the holonomy. Each positive power then differs from the corresponding reference power by a central translation fixed by the holonomy, since \(D\) permutes the holonomy. These translations run in a compact torus modulo the central lattice on the nil cover; the ones used here descend and have displacement bounded by a fixed multiple of their distance in that torus.

For each pair \(A_*,A\) in (RA3), take a net of the two central translations jointly, choosing actual permissible pairs as representatives. The first two lines of (RA3) use \(A_*A\) in this order, with the outer Lipschitz constant bounded at the fixed distinguished depth. Hence it suffices to use mesh \(c_0\epsilon^{1/\alpha}\) to transfer those tests and the other lines with constant enlargement, at **every** power length. This costs \(O(\epsilon^{-2d/\alpha})\) extra net points at most. In §9.1 increase \(t\) so that \(3t/4>p+2d/\alpha+4\), keep \(L=4t,\ \beta=1/(4L(p+1))\), increase \(k\) correspondingly, then \(a\) so that the resulting state probabilities are less than \(n^{-14}\). This gives the common baseline even for \(O(n)\) maps. The seed-direction interpolation net is only in the original parameters, since the normalized response does not involve the candidate.

After fixing the spatial bump scale, take \(C\) large enough for the derivative tail estimate. To choose the successful perturbation arrays, variations of the short candidate powers in \(c\) now cost at most a polynomial in \(n\). Indeed for \(h\le L_n\) their central translation changes by at most \(C_1 e^{C_2h}\) times the change of the initial central translation, by summing a finite geometric bound on the linear actions. Thus only polynomially many arrays are needed in §9.2, increasing the fixed exponent \(B_0\) there to control the whole perturbation. For the final net of tested comparison parameters, through powers \(h\le H\), an additional mesh \(e^{-C_3 H}\) in \(c\) suffices for a fixed large \(C_3\) by the same estimate and the response Hölder bound. Its cost is \(e^{O(H)}\), harmless against the strictly negative quadratic exponent in §9.2. At each tested parameter use the array for its own short-prefix neighborhood. The signed coefficient nets treat the larger cutoff exactly as in §8.4. Closedness follows from compactness of the full probability simplexes and uniform mixing on the normalized compact family. This proves the claimed residual separation on the generator closure.

Finally the compactness and power argument of §6.3 yields exactly (RC1). The counterexample with translated circle dilations still applies. The stability concerns the weak topology of laws with the independent sample as the limiting time; it makes no uniform statement about estimating a very large finite lag to within one time unit from noisy data, or about perturbations of the scalar function used for the residual test.
