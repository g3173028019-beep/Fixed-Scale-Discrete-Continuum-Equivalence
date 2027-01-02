# One binary height retains the dimension rectangle

For the examples of [DR](dimension-rectangle.md), one binary mark built from a real linear combination of the first band forces both the least smooth dimension \(d\) and the directed placement dimension \(k\). **No separation of the heat energies is necessary.** Use all the positive mixed words of DR. The binary mark is a selected observation in the complete band. It does not by itself span that band for \(k>1\).

## 1. A finite separating gradient tuple from one height

Use \(k\) coordinates \(y_i\in[-1,1]\). For \(k<d\) take \(y_1=x\) the spherical height and \(y_2,\ldots,y_k\) one cosine per circle in DR. For \(k=d\) take one cosine per circle on the square torus. At \(k=1\) the round height alone suffices for a selected observation, or use the one-height example of DR when a complete band is required. In the round product and twisted examples the identities are
\[
      Ly_i=y_i,\qquad
      \Gamma(y_i,y_j)=\delta_{ij}w_i(1-y_i^2),
\]
where \(w_1=1/(d-k+1)\) in the height case, and all other weights are one. The joint support is the whole cube by the product law.

Choose \(a_i=3^i\) in this order and \(f=\sum_i a_i y_i\). Use the two probabilities \(1/2\pm\epsilon f\) with \(0<\epsilon<1/(2\sum_i a_i)\). The positive numbers \(b_i=a_i w_i\) are distinct. The coefficients also have distinct signed subset sums with signs in \(\{-1,0,1\}\), since each exceeds twice the sum of its predecessors. More generally any coefficients with these two properties work after changing individual coordinate signs.

Form \(F_0=f,\ F_{n+1}=\Gamma(f,F_n)\). On the cube these are polynomials, the successive derivatives at zero of
\[
       A_y(t)=\sum_i a_i\,\frac{y_i+\tanh(b_i t)}
                                     {1+y_i\tanh(b_i t)} .
\]
Indeed the vector field is \(\sum_i b_i(1-y_i^2)\partial_{y_i}\). The formula is analytic in \(t\) along the whole real line even at \(y_i=\pm1\).

The sequence of derivatives separates all points of the closed cube. Equality of jets gives equality of the whole real functions. Their derivatives are sums over the interior coordinates of terms \(a_i b_i\operatorname{sech}^2(b_i t+\operatorname{arctanh}y_i)\). The smallest rate present in either sum gives the first term at \(+\infty\), of coefficient \(4a_i b_i e^{-2\operatorname{arctanh}y_i}\) at rate \(2b_i\). Thus that coordinate is present and equal on both sides. Subtract its entire summand and repeat. The remaining endpoint signs are then fixed by the constant part and the signed-sum condition.

The differential of this sequence is injective at every point, with the ambient \(k\) coordinates still used at boundary points. The derivative functions in coordinate \(i\) are
\[
     \partial_{y_i} A_y(t)
          =a_i(\cosh(b_i t)+y_i\sinh(b_i t))^{-2}.
\]
At \(+\infty\) those at \(y_i=-1\) grow at distinct positive exponential rates, and the rest decay with nonzero coefficients at distinct negative rates. Successively comparing the largest rate proves linear independence, hence independence of their full jets. Compactness gives a finite initial list with rank \(k\) on the cube. This list separates nearby pairs uniformly by local inversion and a Lebesgue number. On the remaining compact set of separated pairs, finitely many extra coordinates separate by pointwise injectivity. Consequently some finite initial list \(F=(F_0,\ldots,F_N)\) is a smooth embedding of the closed cube with full ambient derivative. Its inverse coordinates extend smoothly to a neighborhood of its image by local inverses of nonsingular minors and a partition of unity.

## 2. Transfer and the dimension bounds

For a smooth competitor the binary law recovers all scalar \(f\)-words by taking linear combinations. The positive-gap Gram argument of DR §2 then transfers multiplication by \(F_n\), by the double commutator with \(L\) and induction, on the common reached space. Thus the joint law of \(F\) transfers. Its compact support is exactly the embedded cube, also pointwise on the competitor by continuity and positive volume of open sets. The smooth inverses just constructed define smooth recovered functions \(y_i\) there. Their multiplication operators intertwine by uniform polynomial approximation of the inverse coordinates. Applying \(L\) to the functions and to their products transfers the displayed height and gradient equations, with pointwise equality by full support.

In the height case choose a point over \((1,0,\ldots,0)\). The Hessian \(B\) of \(y_1\) there satisfies \(B^2=-w_1 B\), \(\operatorname{tr}B=-1\) by twice differentiating the gradient equation and using \(Ly_1=y_1\). Thus it has rank \(1/w_1=d-k+1\). The other \(k-1\) gradients are independent there and lie in its kernel by the mixed gradient equations. This gives dimension at least \(d\). For the torus-only case the origin of the cube gives \(d\) independent gradients directly.

For directed placement the polynomial jet list itself has \(k\) independent differentials at an interior point. Thus \(k\) of its fixed gradient expressions are algebraically independent, and [AC, derivative and algebraic ranks](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) gives the directed lower bound \(k\). No functional calculus of inverse coordinates is needed on the discrete side. The upper constructions for the whole band in DR give the binary law by restriction, including the full-band operator cutoff when that comparison is used. In particular distinct heat rescalings would also permit an elementary Vandermonde recovery from the heat images of \(f\), but the displayed construction needs only distinct gradient rates.

**Cutoff distinction.** A different rule requiring a strict cutoff at energy one on the complement of just the unit and this one letter is impossible for \(k>1\). Indeed the reached space already contains all \(k\) independent eigenvectors \(y_i\). Finite linear combinations of forward words are dense there, so there is a word combination \(g\) with nonzero projection to energy one orthogonal to \(f\), after subtracting its projections to \(1,f\). Those subtractions can be implemented by words since the constant and the letter are available. Pair this combination with its reverse across \(n\) repeated gaps of size \(s\). The continuum correlation is at least a positive constant times \(e^{-ns}\) by its spectral expansion. Both corresponding site vectors are orthogonal to the unit and letter by the matching one-sided tests against those two modes, using one intervening positive step and their reducing eigenvalue equations. A strict norm bound below \(e^{-s}\) on that complement contradicts the correlation as \(n\) tends to infinity. The original complete-band comparison of DR imposes no such extra scalar-only rule.
