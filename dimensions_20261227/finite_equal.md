# Equal edge probabilities on periodic lattices

27 December 2026. In [F5](finite_periodic.md) the step on a periodic lattice is deliberately weighted. Here there is an obstruction already at **four** insertions for a torus of dimension \(d\ge2\), even when the common edge probability is a free real parameter and every jump may move several coordinates. For one circle the analogous threshold is six. No assumed assignment of characters on the two spaces is needed.

## 1. Precise setting and bounds

Let \(G\) be a finite abelian group. A translation-invariant symmetric step is
\[
               P=I-\rho\sum_{s\in S}w_s(I-T_s),
       \quad T_sf(x)=f(x+s),\quad \rho>0,\quad
       \rho\sum_s w_s\le1 .
 \tag{E1}
\]
Take \(0\notin S=-S,\ D=|S|\), and positive rational \(w_s=w_{-s}\). The equal-rate case means \(w_s=1\), and the holding probability is arbitrary. Use the uniform stationary law and a complete comparison with the first nonconstant band of a square \(d\)-torus, first multiplier \(0<\beta<1\). The same necessities apply if a larger complete band is compared and includes this one. For the \(2q\)-insertion test use the static tensors and the central gaps 1 and 2 between groups of up to \(q\) simultaneous factors, with the band action.

Write \(W=\sum_s w_s,\ w_*=\min_s w_s\) and \(\Pi(L)=\prod_{p\ {\rm prime},\ p\le L}(1-1/p)\).

**Theorem E1.** In dimension \(d\ge2\) the four-insertion test requires
\[
          (1-\beta)\sqrt{W/w_*}\ \ge\ \Pi(8(D+1)^3)^2/54 .
 \tag{E2}
\]
For every \(d\ge1\) the six-insertion test requires
\[
          (1-\beta)\sqrt{W/w_*}\ \ge\ \Pi(17(D+1)^8)^2/384 .
 \tag{E3}
\]
In particular, with equal probabilities and \(H=(1-\beta)^{-1/2}\),
\[
                  H\le C D^{1/4}\log(2D),\qquad
                  D\ge c H^4/\log^4(2H).
 \tag{E4}
\]
Thus a periodic lattice of any fixed dimension \(n\), with a bounded range in lattice units, fails once the wavelength parameter exceeds a finite bound. If the range is \(R\) and the support has at most \((2R+1)^n\) sites, (E4) supplies a necessary lower bound on \(R\). The parameter \(H\) is comparable to the macroscopic length divided by the elementary length when the heat time is the square of the latter and the torus radius is large. These are inequalities for individual finite systems.

**Sharp orders with a free common probability.** For \(d\ge2\) and \(n\ge d\), take \(d\) cycles of common length \(M\ge5\), with any \(n-d\) extra cycles of smaller lengths \(\ge3\). The equal-probability walk on the \(2n\) nearest neighbors, each with probability \(1/(8n)\) and with the remaining mass on the diagonal, has first multiplier
\(\beta=1-(1-\cos(2\pi/M))/(4n)\).
The complete first eigenspace consists of the first characters on the \(d\) longest cycles, by the cosine spectrum. All static products through three factors agree by Fourier averaging, hence every stationary word through three at all waits agrees by reversibility. In fact static products through any preassigned fixed order agree by taking \(M\) larger than that order. But the mixed first characters have multiplier \(2\beta-1\), strictly less than \(\beta^2\). Equation (E2) shows that no other bounded-degree symmetric abelian stencil with equal nonloop probabilities can repair the four-factor problem at arbitrarily large \(H\).

For \(d=1\) on one cycle of length \(M\ge6\), put \(b=(1-\beta)(\beta^2+2\beta+3)/2\). Take the unique solution \(0<\beta<1\) of \(b=1-\cos(2\pi/M)\), and equal probability \(1/(\beta^2+2\beta+3)\) on each of the two neighbors, with the rest holding. The first and second multipliers are \(\beta,\beta^4\) by direct substitution. Frequencies of least absolute residue at least two have multipliers strictly below \(\beta\). All products through five average correctly, and the two-factor halves of each word propagate correctly at arbitrary waits. This is the one-axis case of [X6](../reconstruction_20261226/dimension_time.md). It shows why a mixed-coordinate condition matters at order four. The common probability in this circle example is calibrated to \(M\).

## 2. Observable characters and short arcs

In the complexified smooth first eigenspace the only unit-modulus functions are unit scalar multiples of one signed coordinate character. Indeed choose a generic linear functional distinguishing all frequencies in the support of a Fourier polynomial. If there are two or more, the extreme difference has a unique contributing pair in the squared modulus and its coefficient is nonzero. The same unit-modulus condition is measured by the second and fourth tensors, since the squared norm of \(|f|^2-1\) is known. On the discrete side the complete first eigenspace has a basis of group characters, each unit-modulus. Hence the comparison identifies every one with a smooth coordinate line. For \(d\ge2\) choose two corresponding to distinct axes, denoted \(\chi,\psi\). Constant phases do not affect any multiplier.

For each product \(f\) of up to \(q\) of these characters with smooth squared frequency \(j\), the static and two delayed correlations give
\[
                        \|(P-\beta^j)f\|^2=0
\]
by expansion. In particular \(\chi^2,\psi^2\) have multiplier \(\beta^4\), \(\chi\psi\) has multiplier \(\beta^2\), and for the six-insertion argument \(\chi^3\) has multiplier \(\beta^9\).

Put \(z_s=1-\operatorname{Re}\chi(s)\). The first and second harmonics give
\[
           \frac{\sum_s w_s z_s^2}{\sum_s w_s z_s}
                     =b=\frac{3-\beta-\beta^2-\beta^3}{2}
                     \le3(1-\beta).
\]
Cauchy–Schwarz gives \(\sum w_s z_s\le W b\), so every \(z_s\le b\sqrt{W/w_*}\). Likewise for \(\psi\). For \(\Theta\) the largest absolute principal argument of the selected characters on \(S\),
\[
              \frac{2\Theta^2}{\pi^2}
                    \le3(1-\beta)\sqrt{W/w_*} . \tag{E5}
\]
Use only \(\chi\) in the six-insertion argument. No lower bound on the common rate \(\rho\) entered this estimate.

## 3. A short-arc lemma for rational coefficients

Let \(\zeta=e^{2\pi\mathrm i/N}\). A rational Laurent polynomial with at most \(L\) nonzero terms whose integer exponents have spread strictly less than \(N\Pi(L)\) cannot vanish at \(\zeta\) unless it is identically zero.

Here is a proof, including the short dependence argument. If a nonempty relation remains after merging equal exponents, select a minimal nonempty subsum vanishing and divide by one of its roots of unity. Let \(Q\) be the order of the group generated by the ratios, with at most \(L\) summands. Each prime \(p\mid Q\) satisfies \(p\le L\). Indeed write \(Q=p^a m,\ p\nmid m\), and group the terms by their powers modulo \(p\) of a primitive \(p^a\)-th root. Over the field of \((Q/p)\)-th roots the extension degree is \(\varphi(Q)/\varphi(Q/p)\) by the cyclotomic degree formula. For \(a\ge2\) this is \(p\), so every residue class separately sums to zero, contradicting minimality since at least two classes occur. For \(a=1\) the degree is \(p-1\) and the unique relation on the \(p\) powers is proportional to the all-ones relation. Missing a class forces every class sum to vanish, again impossible. Thus all \(p\) classes occur.

The exponents of the subsum differ by multiples of \(N/Q\). Subtract the least exponent and divide their differences by \(N/Q\). This gives a nonzero polynomial vanishing at a primitive \(Q\)-th root, of degree strictly less than \(Q\Pi(L)\le\varphi(Q)\), a contradiction. When \(Q=1\), distinct exponents with spread less than \(N\) cannot give the same root.

For the asymptotic reading of (E2)–(E3), \(\Pi(L)\ge c/\log(2L)\) has an elementary proof. The product of the primes in \((r,2r]\) divides \({2r\choose r}\le4^r\) for each positive integer \(r\). Summing dyadic blocks gives \(\sum_{p\le L}(\log p)/p\le C\log(2L)\). Take \(\epsilon=1/\log(2L)\). In the Euler product for \(\Pi(L)^{-1}\), replacing \(p^{-1}\) by \(p^{-1-\epsilon}\) changes the logarithm by at most \(2\epsilon\sum_{p\le L}(\log p)/p\). The new product is at most \(1+1/\epsilon\) by the series bound for \(\sum j^{-1-\epsilon}\). This proves the stated inequality.

## 4. The two-axis polynomial obstruction

Take \(N\) a common order for the selected character values and write \(\chi(s)=\zeta^{a_s},\ \psi(s)=\zeta^{b_s}\), with the principal representatives. It suffices to argue under \(\Theta<\pi\), so \(a_{-s}=-a_s,\ b_{-s}=-b_s\). Write \(A=N\Theta/(2\pi)\) and
\[
   X(z)=\sum_s w_s(1-z^{a_s}),\qquad
   Y(z)=\sum_s w_s(1-z^{b_s}),\qquad
   Z(z)=\sum_s w_s(1-z^{a_s+b_s}).
\]
At \(z=\zeta\) one has \(X=Y=(1-\beta)/\rho,\ Z=(1-\beta^2)/\rho,\ X(z^2)=(1-\beta^4)/\rho\). Hence both \(X-Y\) and
\[
           X(z^2)X(z)^2-Z(z)\big(X(z)^2+(Z(z)-X(z))^2\big)
 \tag{E6}
\]
vanish there. The support spread of either expression is at most \(12A\), and the number of terms after expansion is at most \(8(D+1)^3\). If \(6\Theta/\pi<\Pi(8(D+1)^3)\), both vanish identically by Section 3.

We show these identities impossible. Divide all integer exponents \(a_s,b_s\) by their common power of two until some exponent is odd. This preserves the identities by the substitution \(z\mapsto z^2\) in reverse. Since \(X=Y\) and all weights are positive, some \(a_s\) is odd. Thus \(X(-1)>0\), and (E6) at \(-1\) forces \(Z(-1)=0\). All \(a_s+b_s\) are even, so \(Z(-z)=Z(z)\).

Set \(f=Z/X-1\) as a rational function. Neither \(X\) nor \(Z\) is identically zero by the original values. Now
\[
         X(z^2)=Z(z)(1+f(z)^2),\qquad f(-z)^2=f(z)^2 .
\]
The sign must be negative in \(f(-z)=\pm f(z)\). Indeed \(f(-1)=-1\). Along the unit circle as \(z\) approaches 1, \(X(z^2)/X(z)\) tends to 4 by the quadratic Taylor coefficient, and \(Z/X\) has a finite nonnegative limit \(u\). Thus \(u(1+(u-1)^2)=4\), whose sole real solution is 2 by strict monotonicity. This gives \(f(1)=1\) after removability.

Define
\[
       E=(X(z)+X(-z))/2=W-\sum_{a_s\ {\rm even}}w_s z^{a_s},
       \quad O=(X(-z)-X(z))/2=\sum_{a_s\ {\rm odd}}w_s z^{a_s}.
\]
The equality \(Z=(1+f)X=(1-f)X(-z)\) gives \(f=O/E\). Therefore
\[
                   E^3 X(z^2)=E^4-O^4 . \tag{E7}
\]
If some even \(a_s\ne0\), \(E(1)>0\) and \(E(z)\) tends to \(-\infty\) on the positive real ray by symmetry. At a positive root of \(E\) the right-hand side of (E7) is strictly negative, impossible. Otherwise \(E\) is a positive constant. For \(a=\max|a_s|>0\) the two sides have highest exponents \(2a\) and \(4a\), also impossible. Consequently \(6\Theta/\pi\ge\Pi(8(D+1)^3)\), proving (E2) by (E5).

## 5. The single-axis obstruction

At the root of unity let \(u=X(z^2)/X(z)\), \(v=X(z^3)/X(z)\). The required ratios are \(1+\beta+\beta^2+\beta^3\) and \(1+\cdots+\beta^8\). For any scalar \(\beta\) the two sums obey the polynomial identity
\[
\begin{split}
 \mathcal R(u,v)={}&u^8-5u^7+16u^6-5u^5v-23u^5+8u^4v+16u^4-8u^3\\
                  &-4u^2v+4u^2-2uv^2+4uv-2u-v^3+3v^2-3v+1=0 .
\end{split}
\]
Direct substitution verifies it. The rational Laurent polynomial \(X(z)^8\mathcal R(X(z^2)/X(z),X(z^3)/X(z))\) has at most \(17(D+1)^8\) terms and exponents in \([-16A,16A]\), since each monomial \(u^i v^j\) has \(i+2j\le8\). If \(16\Theta/\pi<\Pi(17(D+1)^8)\), this polynomial must be identically zero. But for \(a=\max_s|a_s|>0\) the highest exponent \(16a\) occurs only in \(X(z^2)^8\), a contradiction. This proves (E3) by (E5), and (E4) follows from Section 3, treating \(D\ge H^4\) separately when inverting.

In fact one central gap at 1 suffices throughout these abelian arguments in addition to the static tests and band action. Once the character lines are identified, every product used is itself a scalar multiple of a group character. Its multiplier is therefore its normalized one-step autocorrelation. The second gap is helpful for the unrestricted models in the other chapters.

## 6. An absolute order ceiling independent of degree and wavelength

**Theorem E2.** For a finite abelian translation-invariant symmetric stochastic step with **rational entries**, the complete first nonconstant square-torus band cannot be matched through six insertions, at any \(0<\beta<1\), in any dimension. Allowing arbitrary real common calibration of rational relative weights as in (E1), the same impossibility holds through twelve insertions for \(d\ge2\). These bounds require only the static tensors and one central gap between the simultaneous halves, as above.

**Rational entries.** Choose one observed group character \(\chi\) of order \(M\). The static comparisons imply \(M>6\) since the smooth first phase has zero mean in every nonzero power. Write \(\lambda(\chi)\) for the transition multiplier, with \(\lambda(\chi)=\beta,\ \lambda(\chi^3)=\beta^9\). For \(k\) prime to \(M\), the cyclotomic automorphism \(\sigma_k\) sending a primitive \(M\)-th root to its \(k\)-th power sends \(\lambda(\chi)\) to \(\lambda(\chi^k)\). If \(3\nmid M\), iterating \(\sigma_3(\beta)=\beta^9\) to the finite order of the automorphism is impossible for \(0<\beta<1\).

If \(3\mid M\), choose a unit \(k\) modulo \(M\) with \(k\equiv1\bmod (M/3)\) but \(k\not\equiv1\bmod M\). One of \(1+M/3,\ 1+2M/3\) works since at most one can be divisible by 3 and every other prime divisor of \(M\) is harmless. Then \(\sigma_k(\beta)^9=\beta^9\), so \(\sigma_k(\beta)=\beta\) by reality and oddness. The new character \(\chi^k\) lies in the same observed space by completeness. Its ratio to \(\chi\) is a nonconstant character of order three. The static expectation of \((\chi^k\overline{\chi})^3\) equals one. On the smooth side the two character lines correspond to distinct signed coordinates by Section 2 and orthogonality, so this expectation is zero. This is the required contradiction.

**Rational relative weights.** Let \(M\) now be the least common multiple of the orders of all observed first characters, one per conjugate pair. For any group character \(\xi\) in the subgroup they generate write \(A(\xi)=\sum w_s(1-\xi(s))\). This quantity transforms under \(\sigma_k\) by sending \(\xi\) to \(\xi^k\), irrespective of \(\rho\). For distinct axes \(\chi,\psi\), real ratios recover
\[
                \beta=A(\chi\psi)/A(\chi)-1,\qquad
                \beta^9=A(\chi^3\psi^3)/A(\chi^3)-1 .
\]
These use half words through six factors. The coprime case again yields \(\sigma_3\beta=\beta^9\). Otherwise choose \(k\) as before and an axis \(\chi\) whose order contains the full 3-part of \(M\). The second ratio is fixed, hence so is \(\beta\). As \(A(\chi^3)=A(\chi)(1+\cdots+\beta^8)\), \(A(\chi)\) is fixed as well. Thus \(\chi^k\) has first multiplier \(\beta\) and \(\chi^{k-1}\) has exact order three. The same static contradiction applies. This last assertion does not settle whether the twelve-factor threshold for a free real calibration can be lowered.

## 7. Six is optimal for rational probabilities even with one equal nonloop rate

For any \(d\ge1\) take the group \(A=(\mathbb Z/6)^d\), \(\beta=1/4\), and the product \(P_0\) of the one-axis convolution law
\[
     p_j=\tfrac16\big(1+2\beta\cos(\pi j/3)+
                          2\beta^4\cos(2\pi j/3)+\tfrac18(-1)^j\big).
\]
These weights are positive rational numbers. The multipliers at residues \(0,\pm1,\pm2,3\) are \(1,\beta,\beta^4,1/8\). Hence this is positive definite, with the complete first torus band and every word through five factors, by propagating the two-factor halves and using \(6>5\) in the final average.

The unequal probabilities can be removed by a finite periodic extension. Choose a rational \(0<\eta<\min(P_0(0),\beta/2)\), where \(P_0(0)\) denotes the holding probability, and set \(p'=(P_0-\eta I)/(1-\eta)\) in convolution notation. Choose a fixed \(\epsilon>0\) with \((1-\eta)\epsilon<\min(\eta,\beta-\eta)\). For a sufficiently large even common denominator \(D\) all \(k_g=Dp'(g)/2,\ g\in A\), are positive integers. We may take arbitrarily large multiples of an initial denominator. Let \(B=D^4+1\), an odd integer. There are symmetric subsets \(S_g=S_{-g}\subset(\mathbb Z/B)\setminus\{0\}\) of cardinal \(2k_g\) satisfying
\[
              \left|\frac{1}{2k_g}\sum_{s\in S_g}
                      e^{2\pi\mathrm i js/B}\right|\le\epsilon
                          \quad(1\le j<B).
\]
Indeed for each unordered pair \(\{g,-g\}\) choose \(k_g\) independent uniform residues and append their negatives. The probability of any zero or collision up to sign is \(O_d(D^2/B)\). Each displayed average is a mean of \(k_g\) independent centered cosines in \([-1,1]\). For such a variable \(X\), \(E e^{sX}\le\cosh s\le e^{s^2/2}\) by convexity and the power series. The exponential Markov inequality in both signs bounds the tail by \(2e^{-k_g\epsilon^2/2}\). As every \(k_g\) grows linearly in \(D\), summing over \(g,j\) still gives probability strictly below one for the union of all failures.

On \(A\times\mathbb Z/B\) put holding probability \(\eta\) and probability \((1-\eta)/D\) on each generator \((g,s)\), \(s\in S_g\). This is a simple undirected Cayley support with **one common rational probability on every nonloop edge**. The modes trivial on the last coordinate have precisely the law \(P_0\). All other multipliers are between \(\eta-(1-\eta)\epsilon\) and \(\eta+(1-\eta)\epsilon\), strictly positive and below \(\beta\). Thus the cutoff is complete, the support connected and every requested observable can be pulled back without changing any of the words. The example has hidden repetitions, can have large jumps, and uses one specified short-wavelength multiplier. It proves that the absolute six-insertion theorem is sharp for rational entries, while (E2) gives a different, earlier threshold for a long-wavelength band with bounded degree.

## 8. Inhomogeneous rows and hidden fibers

**Theorem E3.** In a general finite reversible comparison with the same complete first torus band, keep the static test and **both** central gaps 1 and 2. No translation symmetry is needed for the following assertions.

* For (E2), it suffices that at **one** site the positive nonloop entries are rational multiples of each other, and that the phase ratios on those jumps for two distinct observed axes are roots of unity. Use that row's \(W,w_*,D\) and replace \(D\) by \(2D\) only in the argument of \(\Pi\). For (E3) use a single observed axis in the same way.
* The absolute six-insertion exclusion for rational transitions holds whenever one transported phase has values in a rotated finite cyclic group. The absolute twelve-insertion exclusion holds when all first phases have this property, \(d\ge2\), and each row has rational relative nonloop probabilities, even with a separate unknown real calibration in each row.

These hypotheses are intrinsic after the phase lines are recovered by unit modulus and the fourth tensor. For the first assertion, the two central gaps force each low product to be an eigenfunction by the squared-residual argument, including products outside the band. In the chosen row divide the product eigenfunction equation by its starting value. The ratios play exactly the role of the character values on the generators. For the Laurent polynomial proof replace each list of ratios by itself and its coordinatewise inverse, with half weights on each. The real multipliers are preserved and the Laurent polynomials are now symmetric. The support-size estimate uses \(2D\) entries. The estimate (E5) uses the **original** weights, since it involves real parts alone. The rest of E1 applies unchanged.

For the rational-entry exclusion rotate the selected phase \(U\) to equal one at a fixed site and take \(M\) minimal with \(U^M=1\). Then \(\beta\) is in the \(M\)-th cyclotomic field by one row of \(PU=\beta U\). Applying the automorphism to all rows gives \(PU^k=\sigma_k(\beta)U^k\) for every unit \(k\) modulo \(M\). This recovers the tripling proof. In the case \(k\equiv1\bmod M/3\), the two functions \(U^k,U\) are not proportional by minimality of \(M\) and the normalization. Their smooth unit-modulus counterparts must therefore belong to distinct signed character lines, which suffices for the static contradiction.

For the relative-probability assertion normalize all phases at one site and take \(M\) their common minimal order. At each site \(x\), for a product \(V\) of phases let
\[
                 A_x(V)=\sum_{y\ne x}w_{xy}\big(1-V(y)/V(x)\big),
\]
where \(P_{xy}=\rho_x w_{xy}\) off the diagonal with \(w_{xy}\) rational. All nonconstant band directions move at every row in this sense since \(A_x(U_i)=(1-\beta)/\rho_x>0\). The two ratio formulas in Section 6 hold separately for \(A_x\) in every row, and \(\sigma_k A_x(V)=A_x(V^k)\). When \(3\mid M\), this fixes \(A_x(U_i)\) simultaneously at every site, hence \(PU_i^k=\beta U_i^k\) for the chosen phase of full 3-part order. Again minimality for that phase rules out proportionality. The remaining contradiction is identical.

**Scope.** Equal transition probabilities on nonloops differ from equal *generator* rates followed by exponentiation. The latter already meet the atomic semigroup obstruction [J1–J2](../reconstruction_20261226/generator.md). Here the algebraic argument concerns a single transition with no semigroup assumption. It also excludes bounded-complexity rational **relative** edge weights with arbitrary real common calibration at sufficiently long wavelength under the indicated torsion condition. It does not exclude irrationally weighted stencils such as F5, nor arbitrary inhomogeneous graphs with nontorsion phase ratios.
