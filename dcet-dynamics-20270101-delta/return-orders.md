# Finite observation order for a single height, and its limitation

[HD](heat-return.md) holds. The product weak convergence in HD2 follows by testing finite sums of products on the compact square. The closed-neighborhood estimate controls measures that change with time. A shrinking normalized bump concentrates on a countable fiber even if the fiber has zero observed probability. For integer waits the missing atom at spectral zero follows from injectivity of heat.

## A finite order for the heights

Use the coefficients and polynomial iterates \(F_n\) of [single-height](single-height.md). They generate the whole **polynomial** algebra in \(y_1,\ldots,y_k\). Indeed the same separation and differential arguments apply over \(\mathbb C^k\): the flow formulas are meromorphic in time, and on the positive real tail the derivative of a summand for \(y_i\ne\pm1\) has nonzero leading coefficient \(4a_i b_i(1-y_i)/(1+y_i)\) at rate \(2b_i\), injective in that coordinate. Finite poles do not prevent comparison of identical meromorphic germs. The differential argument uses the same distinct rates.

Write \(A=\mathbb C[F_0,F_1,\ldots]\subset B=\mathbb C[y_1,\ldots,y_k]\). The highest homogeneous terms of the first \(k\) generators are
\[
                (-1)^n n!\sum_i(a_i/b_i)(b_i y_i)^{n+1}.
\]
Their only common zero is the origin by grouping distinct nonzero \(b_i y_i\) and using Vandermonde with the positive grouped weights. Thus their homogeneous ideal contains all sufficiently high degrees by the Nullstellensatz. Reduction of leading terms by the actual generators makes \(B\) finite over the first \(k\) generators, hence also over \(A\), which is Noetherian by module finiteness over that first ring. Over each maximal ideal of \(A\) there is just one complex point by integrality and separation. Its finite local fiber algebra is reduced since the generator differentials span, killing its cotangent space and hence its maximal ideal by Nakayama. So every fiber is the scalar field and \(B/A=0\) by Nakayama again. Real parts give real polynomial expressions for all heights.

Each recovered height multiplier consequently has some fixed finite word cost \(C\) by the double commutator identity for gradients. The squared norms testing the height eigenvalue and gradient equations need at most \(4C\) scalar readings. These are ordinary paths of multiplication and generator operations, computed by positive-gap continuation and right derivatives at zero on smooth functions. The same cost bound transfers the vanishing norm of \(f-\sum_i a_i y_i\). The transferred heights obey the same equations, giving the product law by stationarity on monomials and the Hessian lower bound as in DR. This is a finite-order existence proof without an explicit bound on \(C\).

## No dimension-independent order

For any order \(n\ge2\), take \(r=\lfloor n/2\rfloor\ge1\). On a square torus use a positive weighted sum of the individual cosines. Every mixed moment through order \(n\) depends only on the first \(r\) power sums of the squared weights: mixed cumulants add over independent coordinate processes and odd orders vanish by the simultaneous half-turn on each process. Start with \(r\) distinct positive squared weights, add a small positive one, and adjust the original \(r\) to preserve the power sums by the implicit function theorem with Vandermonde derivative. Both scalars have unique maxima and give the same binary words through order \(n\) at a common small amplitude, in dimensions \(r\) and \(r+1\). HD distinguishes their full laws.
