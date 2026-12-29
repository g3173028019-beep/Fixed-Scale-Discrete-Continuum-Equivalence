# Independent audit of heat-range products and analytic coordinates

**Verdict.** I found no blocking defect in [Theorem HA](lead_analytic.md). The derivative induction closes simultaneously at every tower level. The overlap in \(V_l=(L^lY,L^{l+1}Y)\) is essential to the displayed bounds on the recovered coefficients. The result is local off the zero set of an available common vector. It does not prove regularity through every zero or sufficiency of the product test. The counting index \(s\) in (HA1) is naturally a positive integer.

## 1. The finite rank loss and the exceptional set

For \(W=KE_k\) one has \(\dim W=d_k\) and \(W,f_iW\subset E_{k+1}\) by the adjoint propagation identities. After imposing membership of the earlier monomial products in \(W\), the next product belongs to \(E_{k+1}\). Testing its class modulo \(W\) costs at most \(\delta_k=d_{k+1}-d_k\) dimensions of the current subspace. Algebraic relations among the monomials could only reduce the cost. This proves \(N_s\delta_k\ge d_k-D\). If \(\delta_k=0\), a nonzero finite-dimensional \(W=E_{k+1}\) would reduce a nonconstant observed multiplication. A real self-adjoint operator on that finite space has an eigenvector. Such a vector would be supported on a level of zero smooth volume, a contradiction. The null-level argument of [Theorem L](lead_line.md) handles also the zero level. Since the initial row pairs to one with the unit, \(d_D\ge D+1\). Iteration gives
\[
                d_{D+j}-D\ge(1+1/N_s)^j .
\]
If an earlier ball becomes infinite, the cardinality assertion thereafter is immediate. Nothing in this argument needs a lower bound on transition weights or a uniform upper degree.

A smooth heat vector flat at \(z\) has every spatial jet of every fixed Laplace power zero there, by the local differential expression. For each such spatial derivative the evaluation of \(e^{-wL}h\) is holomorphic for \(\operatorname{Re}w>0\), as follows by using part of the positive real time for smoothing and differentiating the spectral expansion on compact subsets. Its Taylor coefficients at \(\tau\) vanish. After multiplying by the inverse of the lowest occupied exponential and letting real time increase, the limit in every fixed smooth norm is the lowest nonzero eigenspace projection of \(h\). That projection is an eigenfunction even at a multiple eigenvalue, and cannot have a flat zero by strong unique continuation. Every zero of a nonzero heat vector thus has finite order. For an order-\(l\) zero choose a derivative of order \(l-1\) with nonzero differential there. The order-\(l\) zeros in that chart lie on the zero hypersurface of this derivative locally. A countable atlas and countable cover of the strata give the stated null exceptional set.

## 2. Recovery of the coefficients and order-zero initialization

For the positive Laplacian the first-order coefficient in the \(t_i\) direction is \(Lt_i=\lambda_i t_i\). In expanding
\[
        t_iL(t_j u)+t_jL(t_i u)-L(t_it_j u)-t_it_jLu
\]
the derivatives of \(u\) and the first-order terms in the coordinate functions all cancel. The remaining term is \(2a^{ij}u\), including when \(i=j\). Thus (HA7) contains only \(t,V_0\) and the inverse of \(2u\). Recovering the coefficient derivatives uses derivatives of \(V_0\) only, with no further derivatives of \(L^lY\) at the same induction step.

The bound at spatial derivative orders zero and one follows from fixed heat smoothing. More explicitly an entry \(Y_i=K h_i\) satisfies
\[
     \|L^{l+j}Y_i\|_{C^1}\le C\|h_i\|_2(2/\tau)^{l+j}(l+j)!,
                               \qquad j=0,1 .
\]
There are finitely many inputs. For the zeroth-order target \(C_0 H^l l!\), any extra factor \(l+1\) from the second half of \(V_l\) is absorbed by taking \(H>2/\tau\). For the first-order target \(M H^l(l+1)!/4\) even that loss is absent. This fixes \(M,H\) independently of the spatial induction parameter \(A\).

## 3. Uniform inversion and the factorial shift

Write \(w_s=A^{s-1}s!/(s+1)^2\), \(s\ge1\), and \(\mu=\inf_B|u|>0\). With the article's distance weights and the induction hypothesis \([u]_s\le M w_s\), differentiation of \(u u^{-1}=1\) gives
\[
 [u^{-1}]_s\le \mu^{-2} M w_s+
      \mu^{-1}\sum_{i=1}^{s-1}\binom{s}{i}[u]_i[u^{-1}]_{s-i}.
\]
The internal sum under the bound \([u^{-1}]_j\le C_{\rm inv}w_j\) costs at most \(16 M C_{\rm inv} w_s/A\), since splitting the reciprocal-square convolution at the midpoint gives constant 16. Hence \(C_{\rm inv}=2M/\mu^2\) and \(A\ge32M/\mu\) suffice. For ordered partial derivatives, \(\binom{s}{i}\) bounds the number of ways to send \(i\) differentiations to the first factor. The weights multiply at the same point and are never differentiated. Finite products with bounded zeroth-order factors give (HA10) with \(C_a\) uniform for every sufficiently large \(A\), independent of the terminal derivative order \(k\).

In (HA8), rescaling the ball to unit size gives the elliptic operator with the same uniform ellipticity constants and uniformly bounded Lipschitz coefficients, with the linear drift multiplied by the radius. The interior \(W^{2,p}\) estimate for \(p>d\) on a smaller fixed ball and Sobolev embedding give the stated gradient estimate after undoing scaling. For \(r=\epsilon\delta(x)/(k+1)\) the distance function is 1-Lipschitz, so for \(y\in B_r(x)\)
\[
     (\delta(x)/\delta(y))^{k+2}\le
                   (1-\epsilon/(k+1))^{-k-2}\le C .
\]
In the commutator, an \(s\)-th derivative of a principal coefficient multiplies a derivative of order \(k-s+2\) of \(V_l\). The available weight is exactly \(\delta^{k+2}\) after the \(r\) factor in (HA8). The drift and \(V_{l+1}\) terms use fewer powers and the extra factors are bounded by one. This verifies (HA11) with no derivative of order \(k+2\) remaining on the right.

For the term \(s=1\) in the principal sum, the unknown \([V_l]_{k+1}\) occurs with coefficient at most \(C\epsilon C_a k/(k+1)\). It can be moved to the left for each \(l\) separately because each individual smooth vector has a finite \((k+1)\)-st seminorm. The argument does not require a prior uniform supremum over \(l\) at that order.

For \(s\ge2\) the factor after division by the order-\((k+1)\) target is bounded by
\[
 \frac{C\epsilon C_a}{k+1}
     \frac{k!}{(k-s)!}
     \frac{(k-s+2+l)!}{(k+1+l)!}
     \frac{(k+2)^2}{(s+1)^2(k-s+3)^2}.
\]
Indeed the two powers of \(A\) have exponents \(s-1\) and \(k-s+1\), giving \(A^k\). The factorial ratio is maximal at \(l=0\), since the denominator has \(s-1\) extra factors. Together with \(k!/(k-s)!\) it is at most
\[
             \frac{(k-s+2)(k-s+1)}{k+1}\le k+1 .
\]
This cancels the exterior factor \(1/(k+1)\). Summing the remaining reciprocal squares costs an absolute constant by convolution at index \(k+2\). The principal sum therefore costs only \(O(\epsilon C_a)\) uniformly over the entire tower.

For the two direct terms in (HA11) the respective ratios before the common constant are
\[
   \frac{k+1}{\epsilon A(k+1+l)}
                        \frac{(k+2)^2}{(k+1)^2},
       \qquad
   \frac{\epsilon H}{A(k+1)}
                        \frac{(k+2)^2}{(k+1)^2}.
\]
The second expression uses \((k+(l+1))!=((k+1)+l)!\) exactly. The drift has no derivative above one and its cost is \(O(\epsilon C_a/A)\). Choose \(\epsilon\) after fixing \(C_a\) and then \(A\) above the preliminary inversion threshold. The sum including absorption is strictly below one uniformly in \(k,l\). The induction is on the spatial order with **all** tower levels at the preceding order already controlled. In particular no assumption of analyticity is used to close it.

## 4. Scope of the coordinate conclusion

At \(l=0\), on a compact subball the distance weight is bounded below and (HA9) gives ordinary derivative bounds \(C R^k k!\). Taylor expansion along straight segments then gives real analyticity. The rational expression (HA7) and inversion of the positive definite matrix prove analyticity of the metric. For another observed \(f_j\), one may append \(f_j u\) to \(Y\) from the outset, without changing (HA7), so \(f_j\) is analytic as a ratio there. This verifies compatibility of the local descriptions on an immersion. Off the conull open set of nonzero \(u\) the argument makes no assertion. If the nonanalytic locus in a single observed chart has positive volume, no nonzero such common vector can exist. For \(d=4\), the four coordinate functions give \(N_2=14\), hence \(15/14\) in (HA3).
