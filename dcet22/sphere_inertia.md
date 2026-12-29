# Even divisorial orders and invariance of inertia

## 1. A local continuation theorem

The following lemma supplies the indicial step in [GI](geo_inertia.md). It works in arbitrary dimension. The operator in this theorem is the original Riemannian Laplacian, with its own volume.

**Theorem SI.** Let \(\mathcal A\) be a unital algebra of real analytic functions of finite Laplace spectral support on a closed connected real Riemannian manifold of dimension \(d\). Assume \(\mathcal A\) is closed under gradient products and has full differential rank somewhere. On a continued holomorphic coordinate patch suppose the original cometric \(G\) is holomorphic across a smooth divisor \(x=0\), generically of full rank away from it. Suppose the divisor is noncharacteristic, meaning \(G(dx,dx)\ne0\) at its generic point, and some tuple \(u_1,\ldots,u_d\in\mathcal A\) is holomorphic there with generically nonzero continued differential determinant. Its polynomial and gradient descendants then extend too. Identities are continued from the original patch, through meromorphic charts on the regular locus.

Then the vanishing order \(\alpha\) of \(\det G\) is a multiple of four. In a real analytic slice with real symmetric continued tensor the inertia cannot change across such a generic divisor. More precisely, for \(\alpha=4M>0\) the holomorphic Gaussian cometric is
\[
                   \partial_x^2+G_0(y)+x^2G_2(y)+\cdots+
                              x^{2M-2}G_{2M-2}(y)+O(x^{2M})
\]
in tensor notation, so all elementary divisors of \(G\) have even order. On a real slice a constant factor \(-1\) is allowed in the Gaussian normal block and the same result holds.

**Gaussian chart.** Normalize the conormal to squared length one by a local analytic square root. Shoot the Hamiltonian flow of \(G/2\) from this conormal over the divisor. Its position differential in the normal time is transverse, giving holomorphic coordinates by the inverse function theorem. The transported covector pairs to one with the time vector and to zero with the other coordinate vectors, by the variation formula for the Hamiltonian action at fixed energy. Thus \(G=1\oplus G_T(x,y)\) even though it may be singular on the divisor. In a real slice choose unit length of the appropriate sign and multiply the entire continued tensor by a constant sign if necessary. Multiplying the Laplacian by that sign preserves the finite-span and constant-projection arguments below.

## 2. Indicial order

Write \(L\) for the positive Laplacian or its signed continuation. Its local expression is
\[
 L=-\partial_x^2+\frac{\alpha}{2x}\partial_x
      +\sum_{j\ge0} a_j(y)x^j\partial_x
      +\sum_{j\ge0}x^j T_j,
\]
where \(T_j\) are tangential differential operators of order at most two, with principal second derivative coefficients \(-[x^j]G_T\), and no zeroth order term. If \(\det G=x^\alpha h\), the \(a_j\) are the coefficients of \(\frac12\partial_x\log h\), and the logarithmic tangential drift involves only \(d_y\log h\). The indicial polynomial for loss of two powers on a term of order \(l\) is
\[
                         \lambda_l=l(1+\alpha/2-l).
\]
A meromorphic germ belonging to a finite-dimensional \(L\)-stable span cannot have negative order. Otherwise its iterates would have distinct strictly decreasing orders. The same argument excludes every positive odd starting order unless the sequence of odd orders meets the second indicial root. This applies to every polynomial in \(L\) of a continued expression. We do not assume that \(L\) preserves the expression algebra.

Use the original real nonnegative expression
\[
                       H=\det(\Gamma(u_i,u_j)) .
\]
Its order is \(\alpha+2\operatorname{ord}\det(du)\). If \(\alpha\) were odd the order of \(H\) would be odd with no integral second indicial root, impossible. If \(\alpha\equiv2\bmod4\), the second root \(j_*=1+\alpha/2\) is positive even. Take a large power \(H^N\) of order at least \(j_*\). Application of \(L\) preserves order at least \(j_*\) on its spectral span whenever the input has this order lower bound. Indeed at exact order \(j_*\) the leading term cancels, and from any higher order the loss is at most two. Order \(j_*-1\) is forbidden by the odd-order descent. Hence all polynomial images of \(H^N\) under \(L\) vanish on the divisor. Spectral interpolation gives its original nonzero constant projection as such a polynomial image, a contradiction. This proves \(\alpha=4M\). We now suppose \(M\ge1\). Every positive odd order through \(2M-1\) is forbidden, and \(\lambda_l>0\) for \(1\le l\le2M\).

## 3. Full tangential rank of leading ratios

The next argument avoids any algebraicity assumption on the continued coordinates. Over the fraction field of continued polynomial and gradient descendants of the chosen \(u_i\), consider the derivation
\[
              \mathcal D=\ell\,\frac{H\,\Gamma(H,\cdot)}
                                          {\Gamma(H,H)},\qquad
                         \ell=\operatorname{ord}H>0 .
\]
The quotient is unaffected by the constant sign used in the Gaussian chart. The derivation preserves that fraction field by the gradient product rule. Write \(H=x^\ell H_0,\ H_0\ne0\) with holomorphic unit. Then \(\mathcal D=xV\) where \(V\) is holomorphic and transverse with \(Vx=1\) on the divisor. Let \(z=H^{1/\ell}\), choosing a root of the unit. Then \(\mathcal D z=z\). Transport tangential coordinates by the flow of \(V\) so that \(\mathcal D=z\partial_z\).

Write \(u_i=\sum_{j\ge0}f_{ij}(y)z^j\) in these transported coordinates. The functions \(f_{ij}\) have tangential rank \(d-1\) at a generic point. Otherwise take a maximal independent list. On its ordinary rank patch all coefficients depend only on the variables in this list by the constant-rank theorem, so all \(u_i\) would depend on at most \(d-1\) variables including \(z\), a contradiction. Each nonzero \(f_{ij}^\ell\) is the order-zero value of an expression fraction, since
\[
                 H^{-j}
               \left(\frac1{j!}\prod_{b=0}^{j-1}(\mathcal D-b)u_i\right)^\ell
\]
has this value. Choose \(d-1\) such fractions with independent values and a common denominator. Thus there are expressions \(B_0,B_1,\ldots,B_{d-1}\) of a common order \(a\) for which the ratios of leading coefficients \(B_i/B_0\) are local tangential coordinates. These ratios are unchanged by returning to Gaussian coordinates on the divisor.

At every prescribed even order \(0\le l_0\le2M\) there are therefore finite spectral germs of that order whose leading coefficients span arbitrary two-jets at a generic tangential point. Indeed take the products \(B_iB_j\) including \(i,j=0\), and multiply them all by a common sufficiently large even power of \(H\). Their common even order can then be lowered by repeated application of \(L\) to \(l_0\), since no positive even integer is an indicial root. The leading coefficients are a common nonzero factor times all monomials through degree two in the local tangential coordinates. The argument includes \(d=1\) with only the common factor and no tangential operators.

## 4. Odd coefficients through order \(2M-1\)

All finite spectral germs under consideration are holomorphic by the negative-order test. Their coefficient of \(x^1\) is zero, even if the constant coefficient is nonzero, since this is the only contribution to \(x^{-1}\) in \(L\) up to the nonzero factor \(\lambda_1\).

We prove by induction for \(j=0,\ldots,M-1\) that
\[
                a_{2j}=0,\qquad T_{2j-1}=0\quad(j\ge1)
\]
with the first equality also at \(j=0\). To track a contribution in \(L^m\), assign cost zero to its indicial part, \(k+1\) to \(a_k x^k\partial_x\), and \(k+2\) to \(x^kT_k\). Each step lowers the exponent by two plus the stated correction, that is, the net exponent change is \(-2+\mathrm{cost}\). Under the induction hypothesis all nonzero odd costs are at least \(2j+1\).

First take a finite spectral germ \(f\) of order \(l=2M-2j\). In \(L^M f\) the coefficient of \(x^1\) receives terms of total cost including the initial offset from \(l\) equal to \(2j+1\). An odd offset with even costs throughout gives an odd initial power in the range \(l+1,\ldots,2M+1\). Its last value \(2M+1\) contributes zero by the first indicial step. The lower possible odd powers have zero coefficient, as follows. Under the induction hypothesis every finite spectral germ has zero coefficients at orders \(1,3,\ldots,2j+1\), by induction on these odd orders applied to \(Lf\), using that all lower odd costs vanish. For a germ of starting order \(l\), the same triangular reasoning works up to odd order \(\min(2M-1,l+2j-1)\). Indeed in \(L^{(l+b-1)/2} f\) the coefficient of \(x^1\) for odd offset \(b<2j+1\) involves no odd costs, and once all smaller odd offsets vanish its only contribution is the initial coefficient at \(l+b\) times a strictly positive product of indicial factors. This proves the needed vanishing directly.

The remaining contributions use the leading term \(f_l\), one step of odd cost \(2j+1\), and otherwise indicial steps only. Every surviving indicial factor is positive. The result has the form
\[
    0=C_1 a_{2j} f_l + C_2 T_{2j-1} f_l ,
\]
where \(T_{-1}=0\) by convention. The coefficients are positive constants: insertion first gives nonzero factors because \(l\ge2\) and the post-insertion exponent is \(2M-1\). A path containing an indicial differentiation of a constant is zero. One technical exception must be treated when such a path reaches exponent zero just before insertion. Then the \(a\)-term is zero and the tangential term is allowed. It still has positive coefficient. Positive indicial factors apply before and after every nonzero insertion because the exponents never exceed \(2M\) before any indicial step.

Apply the leading-jet conclusion of Section 3. The differential operator in the displayed identity vanishes on all two-jets at a generic point, hence identically. Since \(T_{2j-1}\) has no zeroth-order term, this proves both induction claims. The tangential second-order symbols give the vanishing of the odd coefficients of \(G_T\) through order \(2M-3\). To obtain the final coefficient \(T_{2M-1}\), take \(l=0\) and repeat the same argument with \(j=M\). Odd offsets below \(2M+1\) vanish by the same reasoning, the largest offset gives a zero indicial factor, and the only surviving insertion uses \(T_{2M-1}\) at the first step. The term \(a_{2M}\partial_x\) annihilates the leading constant in \(x\). The order-zero leading germs again span all two-jets, so \(T_{2M-1}=0\). This proves the announced evenness through order \(2M-1\).

## 5. Real inertia

Over the discrete valuation ring of power series in \(x\) with generic meromorphic tangential coefficients, reduction modulo \(x^{2M}\) determines all elementary divisor orders less than \(2M\). The even truncation has only even elementary orders because it comes by base extension from series in \(x^2\). Thus any odd order is at least \(2M+1\). The sum of the orders is \(4M\), so an odd order would require at least two such orders, impossible. At a generic real transverse slice one may diagonalize by real analytic congruences with nonzero determinant at zero. Choose an entry of least order as pivot, using a constant linear change to make it diagonal if necessary, and subtract analytic multiples of its row and column to split off that entry. Iterate. The diagonal orders are the elementary orders and each nonzero analytic unit has locally constant sign. All signs therefore agree on the two sides. For \(\alpha=0\) the claim is immediate by invertibility. This proves SI. \(\square\)

In particular the parity conclusion concerns each elementary order. Knowing just the determinant order modulo four would not preclude the simultaneous loss of two positive directions.
