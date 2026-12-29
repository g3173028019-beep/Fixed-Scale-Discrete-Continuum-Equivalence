# All invariant metrics with rectangular radial quotient

## 1. The criterion without assuming a cometric ansatz

Let \(M=(S^3)^k/H\) and use the notation of [TB](rf_toric.md). Use the natural residual torus \(\mathbb T^m\). Suppose \(g\) is any smooth invariant Riemannian metric whose orbit metric on the open cube, in the radial variables \(x_i=(1+\cos\theta_i)/2\), \(0<\theta_i<\pi\), is
\[
                        \sum_i \frac{d\theta_i^2}{4c_i},
                         \qquad c_i>0 .                           \tag{BX1}
\]
Mixed angular-radial terms are allowed. In particular no orthogonal section, rational angular coefficients, smooth choice of horizontal phases or volume identity is imposed.

**Theorem BX.** Under the complete-band, gradient embedding and all-order assumptions of TB, the exact finite-dimensional high-time-rank models in this class occur precisely at metrics carried by a residual-angle change
\[
                      (x,\phi)\longmapsto(x,\phi+\beta(x))
\]
with \(\beta\) smooth on the closed cube to a metric of (TB1) with constant \(Q\). The minimum is then \(3k-\dim H+1\). Otherwise the minimum is infinite. This uses infinitely many common times in a compact positive interval, or the least dimension admitting a finite positive list of rank above the dimension. At a prescribed fixed list of rank \(r\), the exclusions apply in dimensions \(n<r\) only. The reduction to (TB1) itself only uses the finite trigonometric geodesic conclusion on the gradient algebra, together with invariance under the angular torus and a gradient embedding. Finite **spectral** support enters the determinant requirement in TB.

In particular for the two free-action types on \(S^3\times S^3\), TB4 now classifies **every** smooth torus-invariant metric having the specified rectangular orbit metric. On the positive-sign connected sum \(\mathbb{CP}^2\#\mathbb{CP}^2\) there is no such high-rank realization, and on the negative-sign connected sum \(\mathbb{CP}^2\#\overline{\mathbb{CP}}^{\,2}\) exactly the connection metrics up to the angle changes have finite minimum, equal to five. For arbitrary orbit metrics use [BO](rf_orbit.md) and its [extension to a regular point](audit_box.md).

## 2. Smooth angular variables and the boundary

On the principal part use residual angles \(\phi\) of period \(2\pi\). These have the global section inherited from the positive real coordinates on each factor. The metric takes the form
\[
      g=\sum_i\frac{d\theta_i^2}{4c_i}
                 +(d\phi+\mathcal B)^\top C^{-1}(d\phi+\mathcal B), \tag{BX2}
\]
where \(\mathcal B\) is a vector of one-forms on the open cube and \(C\) is symmetric positive definite there. The inverse angular coefficient in this orthogonal splitting is the cometric on vertical momenta after the horizontal velocity has been set to zero.

In the \(x\)-variables \(\mathcal B\) extends smoothly to the closed cube. Moreover
\[
      C=C_0+R,\qquad
      C_0=\sum_i c_i\left(\frac{a_i a_i^\top}{x_i}
                         +\frac{b_i b_i^\top}{1-x_i}\right),     \tag{BX3}
\]
with \(R\) smooth on the closed cube.

Here are details of these boundary statements. At a face use the collapsed generators as the first vectors of a residual integral basis. These are primitive and extend to a basis since their upstairs torus meets \(H\) trivially. The corresponding local coordinates are polar disk coordinates \(r_j e^{i\phi_j}\) with \(r_j^2\) the collapsing \(x_j\) or \(1-x_j\), the noncollapsing angles, and the remaining \(x\)-coordinates. This follows directly by separating the phases of the nonzero coordinates upstairs, using the free subtorus to quotient them and adjoining the collapsed complex coordinates. In particular the real section with all phases zero is smooth in the signed \(r_j\), and the angle generators on every noncollapsed orbit can be taken by a constant integral change of basis. Equivalently the local model is the quotient of the product of the residual torus and the radial box by deleting the collapsed circle at each corresponding face.

Write \(H_{\phi\phi}\) for the angular metric block. Its \(j\)-th collapsed diagonal entry is \(r_j^2 h_j\) with \(h_j>0\) smooth in the squared radii. Its off-diagonal entries in row \(j\) are divisible by \(r_j^2\), and by both squared radii for two distinct collapsed indices. Indeed they are even on the signed real section by rotational invariance, and vanish at the relevant zero radii. Smooth even functions in each variable factor smoothly through the squared variables, by Taylor's formula to every order. The blocks \(H_{\phi x}\) are smooth in the \(x\)-variables because \(H_{\phi r_j}\) is odd in \(r_j\). Their collapsed rows are again divisible by the corresponding \(r_j^2\). For the entry using the same radial index the coefficient of \(r_j\) in \(H_{\phi_j r_j}\) vanishes since the inner product at the collapsed plane is rotationally invariant. Hence this entry is \(O(r_j^3)\) before dividing by \(2r_j\).

Dividing each collapsed row of \(H_{\phi\phi}\) by \(r_j^2\) gives a smooth invertible limiting matrix, block upper triangular with positive diagonal in the collapsed part. Dividing the same rows of \(H_{\phi x}\) by these factors thus proves smoothness of \(\mathcal B=H_{\phi\phi}^{-1}H_{\phi x}\,dx\). The leading \(h_j\) at \(r_j=0\) equals the radial coefficient there by rotational invariance. This coefficient is \(1/c_j\) by (BX1), since the smooth \(\mathcal B\)-term on \(\partial_{r_j}\) vanishes at \(r_j=0\). The column of the inverse divided-row matrix belonging to \(j\) equals \(c_j e_j\) at \(r_j=0\) in this adapted basis, as the corresponding divided-row matrix column is \((1/c_j)e_j\). Thus \(C=H_{\phi\phi}^{-1}\) has just the displayed principal parts (BX3).

## 3. Removing the mixed terms

Let \(\mathcal A_F\) be the complexified observed gradient algebra. It is invariant under the residual torus and each of its members is torus-finite, as in TB. Its invariant part \(\mathcal B_0\) consists of polynomials in \(x\) and has fraction field \(\mathbb C(x)\) by the radial field proof of TB. In that proof the straight meridians are now the **horizontal lifts** of straight radial lines. On the continued signed radial section their angular displacement is obtained by integrating \(-\mathcal B\), since the torus momenta vanish in the geodesic Hamiltonian. This displacement is smooth through the reflected endpoints by Section 2. The curves are geodesics by the equations in each open chamber and smooth continuation. For an invariant function the angular displacement makes no change.

Take a nonzero angular character component \(f\in\mathcal A_F\), written \(h(\theta)e^{iw\cdot\phi}\), \(w\in\mathbb Z^m\). Its squared modulus \(q=|h|^2\) belongs to \(\mathcal B_0\), so is a fixed nonzero polynomial in the \(x_i\). At a point in the interior where \(q>0\), along the horizontal line with initial \(\theta\) and direction \(v\) the function
\[
    u(t)=h(\theta+tv)
        \exp\left(-i\int_0^t w\cdot\mathcal B_{\theta+sv}(v)\,ds\right)
\]
is locally of this form and has a finite trigonometric extension given by the entire lifted geodesic. Its squared modulus on the entire line is \(q(\theta+tv)\), with \(q\) written as a trigonometric polynomial.

For every \(v\) with coordinates linearly independent over \(\mathbb Q\), all pairwise differences of the frequencies of \(u\) belong to \(\mathbb Q v_1+\cdots+\mathbb Q v_k\). In fact take the finite-dimensional rational span of these frequencies and the \(v_i\). If their images modulo the latter rational subspace are not all equal, choose a rational linear functional vanishing on the latter and distinguishing two extreme image classes. The top part of \(u\overline u\) for this functional is the product of the top group and conjugated bottom group of \(u\), nonzero because finite exponential sums form a domain. This contradicts the squared modulus identity. Thus for a positive integer \(D\), a real scalar \(\sigma\) and a Laurent polynomial \(P\),
\[
           u(t)=e^{i\sigma t}P(e^{i(\theta+tv)/D}),\qquad
           P(y)P^*(y)=q(y^D),                                    \tag{BX4}
\]
where star conjugates coefficients and inverts the variables, and \(q\) on the right uses \(e^{i\theta}\) as its variable. The second identity follows by density on the torus of \(e^{itv/D}\).

For all \(\theta,v\) considered, the choices of \(P\) up to a nonzero scalar belong to one countable list. Indeed \(D\) is integral and in each Laurent unique factorization ring \(P\) divides the fixed \(q(y^D)\), up to monomial units. Compare logarithmic second derivatives at \(t=0\) in (BX4). On each open box where \(h\ne0\) let
\[
                       \xi=d\log h-iw\cdot\mathcal B .
\]
This gives
\[
          \sum_{a,b}v_a v_b\,\partial_a\xi_b
             =\sum_{a,b}v_a v_b\,\partial_a\partial_b
                       \log P(e^{i\theta/D}).                    \tag{BX5}
\]
All right hand logarithmic derivatives are defined wherever \(q>0\). The set of \((\theta,v)\) with rationally independent \(v\) is residual. The closed equality sets for the countably many right sides cover it. Baire's theorem applied in any open box gives a subbox where one such identity holds for an open set of \(\theta,v\). Comparing quadratic forms, \(\xi-d\log P\) is a complex Killing one-form for the constant Euclidean metric on this subbox. All its second partial derivatives vanish by differentiating the Killing equations. In particular \(w\cdot d\mathcal B\) is constant there, in the \(\theta\)-coordinates. This works in every open set since \(q\) is nonzero on a dense open set. The derivatives of \(w\cdot d\mathcal B\) vanish by continuity everywhere in the interior. The constant must be zero by the smoothness in the \(x\)-variables and vanishing of \(dx_i/d\theta_i\) on the corresponding faces.

The characters appearing in the algebra span \(\mathbb R^m\), since otherwise one infinitesimal angular direction annihilates the embedding. Hence \(d\mathcal B=0\), and on the closed cube \(\mathcal B=d\beta\) for a smooth vector function by integrating along radial segments. The angle change \(\phi\mapsto\phi+\beta(x)\) is a smooth equivariant diffeomorphism including at collapsed orbits, with inverse the opposite change. From now on use these new angles, so that the cometric is block diagonal.


## 4. Rational angular coefficients

After the angle change the restriction \(h(\theta)\) of each angular character component to the signed radial section is a trigonometric polynomial in \(\theta_i/2\). Indeed the section is periodic of period \(4\pi\) in each variable and straight lines on it are geodesics. Restrict to one dense line and use Fourier means, just as in TB. Its squared modulus has the smaller period and reflection symmetries used above. The same polynomial conclusion in the half-angles holds for every member of the algebra on this section.

Take an embedding tuple of the algebra. On the signed section its matrix of derivatives in \((\theta,\phi)\) has trigonometric polynomial entries in the half-angles, using torus-finiteness for the angular derivatives. Its gradient Gram matrix has the same property. Invert a nonzero \(d\times d\) minor on any open patch. This gives entries of \(C\) rational in \(e^{i\theta_i/2}\). By the full rank of the tuple these formulas hold as meromorphic identities on the dense nonzero set of that minor. The angular coefficients are unchanged by \(\theta_i\mapsto-\theta_i\) and \(\theta_i\mapsto \theta_i+2\pi\), since these are coordinate sign changes acting by angular translations on the section and the metric is invariant. The common fixed field of the inversions and sign changes in the separate variables \(e^{i\theta_i/2}\) is \(\mathbb C(x_1,\ldots,x_k)\). Hence \(C\) and \(R=C-C_0\) are rational in \(x\).

For clarity, the radial field lemma gives \(x_i\) as a **quotient** of two elements of \(\mathcal B_0\). It would be unjustified to infer that \(x_i\) itself has finite-frequency restrictions. We only need the following local limiting fact about the polynomials in \(\mathcal B_0\).

## 5. A finite-rank analytic test and elimination of extra poles

Put \(G=\operatorname{diag}(4c_i)\). On the principal stratum the radial equations at fixed angular covector \(w\in\mathbb R^m\) are
\[
       \ddot\theta=-\tfrac12 G\,\partial_\theta
                         (w^\top C(\theta)w).                    \tag{BX6}
\]
For \(h\in\mathcal B_0\), all \((K_h+1)\)-rowed minors of the infinite derivative Hankel matrix of \(t\mapsto h(\theta(t))\) vanish, with \(K_h\) its uniform frequency bound. This holds in particular at zero, for arbitrary real initial \(\theta,\dot\theta,w\). The derivatives are rational in \(y=e^{i\theta}\), polynomial in velocity and momenta. Hence these identities hold also at every complex initial state away from the poles. They survive nonzero scalar multiplication of \(h\), constant time rescaling and coefficientwise convergence of all initial jets.

An analytic germ with initial derivative sequence of finite Hankel rank is an exponential polynomial germ. Its consecutive shifted infinite columns span a finite-dimensional space invariant under the shift, so its derivatives obey a linear recurrence with constant coefficients. The corresponding entire linear ODE solution has the same Taylor series. Thus every coefficientwise limit in the preceding test that defines an analytic germ extends to an entire function.

Suppose \(R=C-C_0\), rational by Section 4, has a pole along an irreducible divisor \(q(x)\). The divisor is not a face, by smoothness of \(R\) on the real cube. Choose a constant vector \(w_0\) for which \(w_0^\top Cw_0\) has pole order \(p\ge1\) there. Lift to a generic component in complex \(\theta\)-coordinates, where the coordinate change is locally invertible. By the noncharacteristic lemma (TB6), the covector \(\nu=d_\theta q(\theta_*)\) at a generic point satisfies \(a=\nu^\top G\nu\ne0\). Take a smooth point \(\theta_*\) of the divisor off all interfering components. Write the leading potential as
\[
                  w_0^\top C w_0=q^{-p}h_0(\theta),\qquad
                       h_0(\theta_*)\ne0 .
\]
Since \(\operatorname{Frac}\mathcal B_0=\mathbb C(x)\), take nonzero \(b,c\in\mathcal B_0\) with \(b=qc\). At a generic chosen point their orders are \(l+1,l\) for an integer \(l\ge0\), and their leading coefficients after division by these powers of \(q\) are nonzero.

Set \(w=\epsilon^{p/2}w_0\), \(t=\epsilon\tau\), and \(\theta=\theta_*+\epsilon z(\tau)\) with real \(\epsilon>0\). Prescribe \(z(0),z'(0)\) independent of \(\epsilon\), with \(\nu^\top z(0)=1\). On complex neighborhoods of that initial point the scaled right side is analytic and converges with all derivatives as \(\epsilon\downarrow0\). Indeed \(q(\theta_*+\epsilon z)/\epsilon\to\nu^\top z\) and the corresponding potential tends to \(h_0(\theta_*)(\nu^\top z)^{-p}\). Recursive differentiation of the ODE proves convergence of all jets to those of the analytic solution of
\[
          z''=\tfrac p2 h_0(\theta_*)G\nu\,u^{-p-1},\qquad
                              u=\nu^\top z .
\]
Choose \(u'(0)=\lambda\) with \(\lambda^2=-a h_0(\theta_*)\ne0\). Direct substitution gives
\[
             u(\tau)=\left(1+\tfrac{p+2}{2}\lambda\tau\right)^{2/(p+2)}
\]
on the initial branch. The two test functions \(\epsilon^{-l-1} b\) and \(\epsilon^{-l} c\) on the scaled solution tend in all jets to nonzero constants times \(u^{l+1}\) and \(u^l\). Both must extend to entire functions by the Hankel test. Their ratio would make \(u\) meromorphic on the plane. This is impossible because \(u^{p+2}\) has a zero of order two while \(p+2>2\). Thus \(R\) has no finite polar divisor in complex affine \(x\)-space and is a polynomial matrix.

## 6. Elimination of positive degrees at infinity

Suppose the real polynomial \(W(x)=w_0^\top R(x)w_0\) is nonconstant for some fixed \(w_0\). Write monomials as \(x^m\) with \(m\in\mathbb N_0^k\). Choose an exponent \(m\) occurring with nonzero coefficient and with maximal positive squared length \(m^\top Gm\). It uniquely maximizes the linear weight \(l\mapsto (Gm)\cdot l\) on the support by strict Cauchy–Schwarz for vectors of length at most its length.

Choose a variable \(i\) with \(m_i>0\) and an element \(b\in\mathcal B_0\) depending on \(x_i\), possible by separation. The largest weight of its monomials for \(Gm\) is positive. Choose a vector of strictly positive real weights \(\zeta\) arbitrarily close to \(Gm\) such that the leading exponent of \(W\) remains \(m\), and the leading exponent \(n\) of \(b\) is unique with \(n^\top Gm>0\). A sufficiently small generic perturbation suffices for both finite lists.

Now set
\[
        \theta=-i\zeta\log(1/\epsilon)+z(\tau),\qquad t=\tau,
                \qquad w=\epsilon^{\zeta\cdot m/2}w_0 .
\]
Here \(i\) in the exponent is the imaginary unit. On bounded complex \(z\)-sets,
\(\epsilon^{\zeta_j} x_j\to e^{iz_j}/4\), with all derivatives. The scaled potential therefore tends to \(h e^{im\cdot z}\) with \(h\ne0\), since the terms of \(C_0\) vanish in this scaling. The scaled test function \(\epsilon^{\zeta\cdot n} b\) tends to \(h' e^{in\cdot z}\), \(h'\ne0\).

Put \(a=m^\top Gm>0\). The limiting equation is \(z''=-(i/2)hGm\,e^{im\cdot z}\). With \(z(0)=0\), \(z'(0)=2i\lambda Gm/a\) and \(\lambda^2=ah/4\), it has the local analytic solution
\[
                   z(\tau)=\frac{2iGm}{a}\log(1+\lambda\tau).
\]
The limiting test germ is consequently
\[
                      h'(1+\lambda\tau)^{-2 n^\top Gm/a}.
\]
Its exponent is strictly negative, so it cannot extend to an entire function. The contradiction to the Hankel test excludes every nonconstant \(W\). Polarization makes \(R\) a constant symmetric matrix. We are now in (TB1), and [TB and TB4](rf_toric.md) give the remaining assertions. \(\square\)

The two scalings above test rational identities in the initial jets of the continuum metric. Neither changes the positive microscopic spacing nor constructs a realization by taking a continuum limit.
