# Which branch divisors can survive a nonflat angular connection?

## 1. Angular terms in the adapted gauge

Continue [RD](rf_divisor.md) with a general smooth invariant metric on the bigon or triangle of [BR](rf_round.md). Initially assume the gradient embedding. In a Fermi chart on the regular part of the base orbit, lift horizontally in the \(t\)-direction, keeping the original angular variables at the start. Then \(\Gamma(t,\phi)=0\), and the total kinetic Hamiltonian has expression
\[
       2\mathcal H=P^2+p T^2+2 T\,h^\top\eta+\eta^\top Q\eta .       \tag{RM1}
\]
Here \(P,T,\eta\) are cotangent variables dual to \(t,b,\phi\), the mixed column \(h\) and angular matrix \(Q\) depend on \(t,b\), and the inverse of the metric restricted to the angular orbit is \(C=Q-hh^\top/p\). In this gauge every character amplitude of the observed algebra, restricted to generic horizontal Fermi meridians, is holomorphic for complex \(t\) with small complex parameters \(b\), by the same finite exponential argument as in RD. In particular \(h,Q\) are meromorphic by the full gradient inversion formula. The argument needs joint holomorphy for just finitely many functions at a time. Start with a finite torus-equivariant tuple containing the chosen radial coordinates and all their gradient products, with its own embedding minor and gradients of these, sufficient to read the full cometric. Take also two nonzero independent character weights \(w\) among these expressions. A common generic Fermi data patch then supplies all holomorphic inputs needed below.

Suppose the radial cometric \(p\) has a zero divisor of order \(k\ge1\) of type (RD1), and again write \(\alpha=\operatorname{ord}(p\det C)\), now the order of the determinant of the entire cometric. Analytic continuation and divisor orders are considered at a generic point.

**Theorem RM.** The column \(h\) extends holomorphically through the divisor. Orders \(k\ge3\) are impossible. If \(k=1\), the matrix \(Q\) is holomorphic and \(\alpha=0\), with \(h\) nonzero along the divisor. If \(k=2\), either \(Q\) is holomorphic, or it has a double pole with rank-one leading part and \(\alpha=-2\). In the holomorphic order-two case there is a global torus-invariant total quadratic first integral whose restriction to horizontal momenta is nonscalar.

## 2. Holomorphy of the mixed column

Set \(\eta=0\). The evolution on the four base phase variables is holomorphic near the divisor since \(p\) is. At its generic point with \(P\ne0\), the base curve is transverse to the divisor, with \(x'=P\) there. The angular equation is \(\dot\phi=h T\). A nonzero character amplitude \(f_w(t,b)\) gives, on a punctured affine-time disk, a nonzero scalar function with logarithmic derivative
\[
                \frac{d}{ds}\log f_w(t(s),b(s))+i w^\top h\,T .
\]
It satisfies the finite Hankel identities by meromorphic continuation of the geodesic equations at regular points. The exponential-polynomial argument of [BX §5](rf_box.md) implies that this scalar germ extends to an entire function of affine time. Its logarithmic derivative therefore has at most a simple pole with nonnegative integral residue at the central time. The first term has integral residue equal to the vanishing order of its holomorphic amplitude, independent of the transverse velocity. Varying the free value of \(T\) and of \(P\ne0\) excludes higher poles and also any simple pole of \(w^\top h\). The two independent weights give holomorphy of \(h\).

All \(k\ge3\) are excluded by the radial null curves of RD Section 4, which use only radial invariant functions on horizontal geodesics. In particular this step does not require continuation of the full connection to the null branch.

## 3. Angular poles and the weighted indicial restriction

Suppose \(Q\) has pole order \(m\ge1\). The scaling of RD Section 2 applies unchanged with \(Q\) in place of \(C\). In fact with \(x=\epsilon X,\ s=\epsilon\tau,\ \eta=\epsilon^{m/2}\eta_0\), the extra mixed term in the \(b\)-velocity in physical time is \(O(\epsilon^{m/2})\) and its derivatives have the same bound on fixed state neighborhoods, while the \(h T\)-term of the angular velocity has no effect on the scaled angular equation. The limit for \(X\) still has form (RD2). The two radial vanishing orders used there force \(m=2\), \(k\) even, and the character amplitudes force \(Q_{-2}\) of rank one with \(w^\top Q_{-2}w=N^2\) for a weight \(w\) and nonzero integer \(N\).

Use the divergence formula of (RM1) on functions of weight \(jw\). Mixed derivative terms lose at most one order since \(h\) is holomorphic. Thus the full indicial coefficient remains \(l(1+\alpha/2-l)+j^2N^2\) for vanishing order \(l\). Its absence of an integer root at sufficiently large \(j\) unless \(\alpha=-2\) gives the assertion for a pole. In particular \(Q\) has no pole when \(k=1\).

If \(k=1\) now \(\alpha\ge0\) by holomorphy of the entire cometric. The radial proof in RD Section 3 applies whenever \(\alpha>0\). Indeed the weight-zero Laplacian depends only on \(p\) and the entire determinant, with no other angular contributions to that operator. The case \(\alpha>0\) was the only use there of holomorphy and positivity of the original order of \(\det C\). Hence \(\alpha=0\). At \(p=0\) the determinant is \(-h^\top\operatorname{adj}(Q)h\ne0\), proving \(h\ne0\).

## 4. A nonscalar total integral at a holomorphic double zero

Assume \(k=2\) and \(Q\) holomorphic. Use the real radial invariant \(f=pJ^2\) in the notation of RD, so its intrinsic definition is the determinant of the two radial gradients. Its finite-frequency property holds for arbitrary geodesics of the full four-manifold. Apply [RN §3](rf_null.md) to the full kinetic vector field on \(T^*M\). This gives a global real torus-invariant quadratic first integral \(\Sigma\) from the sum of squared recurrence roots. On the Fermi patch, the functions and equations used for this particular recurrence are independent of \(\phi\), so the rank and recurrence can be computed for the reduced field on \((t,b,P,T,\eta)\). The angular momenta satisfy \(\dot\eta=0\). Its vector field is holomorphic at the continued divisor. The coefficients of the full least recurrence thus extend there by the local-ring argument.

The point \(x=P=\eta=0,\ b=b_0,\ T=\tau\ne0\) is an equilibrium of this reduced field. Its linearization is block upper triangular, with the previous radial linearization and extra zero eigenvalues from \(\eta\). Every root specialized there is an integer multiple of \(\lambda=i\sqrt{p/x^2}\,\tau\ne0\) by RN Section 4. At least one nonzero multiple occurs by the radial null branch with \(\eta=0\), because \(f\) has positive finite order on the divisor. Consequently the full quadratic integral on horizontal momenta is nonzero at this complex null state. It cannot be a scalar multiple of the radial kinetic form on the real patch. Indeed that identity on real states would continue meromorphically and the proportionality factor would be holomorphic at the divisor by comparison of the \(P^2\) coefficients. This proves RM. \(\square\)

The two possibilities left by this local test are genuinely different. [GW2](geo_weight.md) resolves the angular double pole by a further change of variables. A simple zero can coexist algebraically with a regular total cometric if the mixed column is nonzero. A double zero can coexist with an angular double pole and cancellation precisely at total determinant order \(-2\). The remaining possibility in this mixed calculation is a simple zero with regular total cometric. For a rotational reflected metric [GW3](geo_weight.md) separately forces the angular connection to be flat.
