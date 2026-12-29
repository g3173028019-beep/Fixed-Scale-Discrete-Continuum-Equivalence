# Separated sums in every large octave

The rank-two endpoint is sensitive to the difference between a sequence of good scales chosen in advance and a set of good scales usable for every possible clock list. Here is a way to remove that dependence for products of at least three quadratic spectra. In particular the perturbation of each quadratic spectrum may be different, fixed and completely irregular.

**Lemma US.** Fix an integer \(m\ge3\) and real sequences
\[
                 \mu^{(i)}_j=c_i j^2+O(1),\qquad c_i>0,\quad 1\le i\le m .
\]
For Lebesgue almost every \(\alpha\in[1,2]^m\), at every sufficiently large dyadic \(L\), the \(L^m\) labels in \([L,2L)^m\cap\mathbb Z^m\) have at most \(C L^m\) ordered pairs of distinct labels satisfying
\[
       \left|\sum_i\alpha_i(\mu^{(i)}_{k_i}-\mu^{(i)}_{l_i})\right|
                                        \le L^{2-m}.                    \tag{US1}
\]
Consequently at least \(cL^m\) labels give sums pairwise separated by \(L^{2-m}\). For \(E=L^2\) and every integer \(1\le R\le c E^{m/2}\) one can take \(R\) sums in a fixed interval \([aE,bE]\), \(0<a<b\), with gaps at least \(c'E/R\). The constants can be chosen independently of the sufficiently large scale and of the coefficient tuple in this full-measure set. The onset may depend on the tuple.

This gives uniform availability on the geometric progression \(E=4^j\). The assertion includes arbitrary fixed residue classes in the individual sequences by using indices \(k_i\) restricted to those classes in the count and the final independent-set argument, with a change of constants.

## 1. Difference measures

Write
\[
   v(k,l)=L^{-2}(\mu^{(i)}_{k_i}-\mu^{(i)}_{l_i})_{i=1}^m,\qquad
   \epsilon=L^{-m}.
\]
All such vectors lie in a fixed ball. A differing coordinate satisfies
\[
                   |v_i|\ge c\,|k_i-l_i|/L
\]
for large \(L\), by the bounded errors and the lower bound on the indices. The measure in coefficient space of a slab \(|\alpha\cdot v|\le\epsilon\) in the specified cube is \(O(\epsilon/|v|)\). Pairs differing in precisely \(s\) coordinates with \(1\le s<m\) therefore have expected count, divided by \(L^m\), at most
\[
                 C L^{s-m}\log(2L).
\]
Indeed there are \(O(L^{m+s})\) such pairs, and summing \(L/|k_i-l_i|\) in one of the differing coordinates costs an average \(O(\log L)\). The estimates are summable over dyadic \(L\). Hence these pairs contribute \(o(L^m)\) almost surely.

For the pairs differing in all coordinates use
\[
   \nu_L=L^{-2m}\!\!\sum_{k,l:\,k_i\ne l_i\ \forall i}\delta_{v(k,l)} .
\]
Let \(\nu\) be the law of \((c_i(X_i^2-Y_i^2))_i\) for independent uniforms \(X_i,Y_i\) on \([1,2]\). This has bounded density and compact support. Coupling each uniform variable to its left grid endpoint and omitting the \(O(1/L)\) mass on coordinate coincidences gives
\[
    \left|\int g\,d(\nu_L-\nu)\right|
                        \le C L^{-1}(\|g\|_\infty+\operatorname{Lip}g).
                                                                    \tag{US2}
\]

For any \(\xi>0\), every cube of side \(L^{-2}\) has \(\nu_L\)-mass at most \(C_\xi L^{-2m+\xi}\). In each coordinate only boundedly many integer differences \(k_i^2-l_i^2\) are possible there, even after the bounded perturbations. Each difference is nonzero. The factorization \((k_i-l_i)(k_i+l_i)\) limits its number of representations to a divisor bound. For completeness, \(\prod_{p^a\Vert n}(a+1)\le C_\delta |n|^\delta\) for every \(\delta>0\), since \(a+1\le 2^a\le p^{\delta a}\) for the large primes and the finitely many other prime factors cost fixed constants. Choose \(\delta\) sufficiently small in terms of \(m,\xi\).

Covering a ball or a tube about any line \(P\) inside the fixed support now gives
\[
\begin{split}
   \nu_L\{|v|\le s\}&\le C_\xi L^\xi(s+L^{-2})^m,\\
   \nu_L\{\operatorname{dist}(v,P)\le t\}
                    &\le C_\xi L^\xi(t+L^{-2})^{m-1}.              \tag{US3}
\end{split}
\]
The support has \(|v|\ge c/L\). In particular \(\int |v|^{-1}\,d\nu_L(v)\le C_\xi L^\xi\). The continuous analogues of (US3) hold with no \(L^\xi\) loss and no mesh term.

## 2. A second-moment estimate

Choose a nonnegative smooth compactly supported \(\varphi\) on the line, at least one on \([-1,1]\), and a nonnegative smooth compactly supported \(\psi\) on \((0,\infty)^m\), at least one on \([1,2]^m\). Write
\[
        W_\epsilon(\alpha,v)=\epsilon^{-1}\varphi(\alpha\cdot v/\epsilon).
\]
For \(\alpha\) in this cube, \(\int W_\epsilon(\alpha,v)\,d\nu(v)\) is bounded uniformly, by integrating in a single \(v\)-coordinate. We show that for some \(\delta>0\),
\[
 \int \left|\int W_\epsilon(\alpha,v)\,d(\nu_L-\nu)(v)\right|^2
                 \psi(\alpha)\,d\alpha=O(L^{-\delta}).            \tag{US4}
\]

The kernel of this quadratic expression is
\[
      K_\epsilon(v,w)=\int W_\epsilon(\alpha,v)W_\epsilon(\alpha,w)
                                                       \psi(\alpha)\,d\alpha.
\]
For \(v\ne0\) it obeys
\[
   |K_\epsilon(v,w)|\le C\min\left(\frac{L^m}{|v|},
                                    \frac1{|v\wedge w|}\right).    \tag{US5}
\]
For the first bound integrate over one slab, and for the second integrate over the two coordinates for which the modulus of the associated two-by-two minor is maximal. This minor is at least \(c_m|v\wedge w|\). An infinite second bound is allowed. On the region \(|v\wedge w|\ge\eta\), with \(0<\eta<1\), the kernel is bounded by \(C/\eta\) and has first derivatives bounded by \(C\eta^{-3}\) on the fixed support ball. Indeed use the same invertible minor to substitute the two slab variables \((\alpha\cdot v,\alpha\cdot w)/\epsilon\). The remaining variables stay in a fixed bounded set, and the integrand now contains \(\varphi\) at the two new variables and \(\psi\) at the solved \(\alpha\), with the reciprocal absolute minor as Jacobian. Differentiation costs at most \(C\eta^{-2}\) in the solved coordinates. This argument is local in the choice of minor, with constants uniform across the finitely many choices.

Multiply the kernel by a smooth cutoff vanishing for \(|v\wedge w|\le\eta\) and equal to one above \(2\eta\), taking its scalar derivative bounded by \(C/\eta\). The resulting bounded Lipschitz norm on the fixed support is at most \(C\eta^{-3}\). Equation (US2) gives a contribution \(O(L^{-1}\eta^{-3})\) to (US4).

Here is the needed uniform control of the discarded part, including parallel integer differences. In each of the four terms of the expansion take \(v\) to have law \(\nu_L\) if a discrete variable is present, interchanging the names if necessary. Write \(s=|v|\) and \(t=\operatorname{dist}(w,\mathbb Rv)\). For \(t<L^{-2}\) use the first bound in (US5) and the tube bound to obtain after both integrations
\[
                   O_\xi(L^{m-2(m-1)+2\xi})=O_\xi(L^{2-m+2\xi}).
\]
For \(t\ge L^{-2}\), sum dyadically the second bound \(C/(s t)\) over \(st\le2\eta\). The tube estimate gives at fixed \(v\) at most
\[
             C_\xi L^\xi s^{-1}\min(1,\eta/s)^{m-2}.
\]
The exponent is positive because \(m\ge3\). Integrating this estimate in dyadic \(s\) by (US3) costs at most \(C_\xi L^{2\xi}\eta^{m-2}\). For \(s\le\eta\) the bound even contains \(\eta^{m-1}\), and for \(s\ge\eta\) the summand contains \(s\eta^{m-2}\). The continuous-continuous term obeys the same estimates directly. Taking \(\eta=L^{-1/10}\), \(\xi=1/100\) proves (US4).

## 3. Extraction

The estimates (US4) are summable along the dyadic integers. Almost everywhere, the \(\nu_L\)-average of \(W_\epsilon\) is eventually bounded by a fixed constant. This average majorizes the all-coordinates-different count in (US1) divided by \(L^m\). Adding the omitted coincidence cases finishes the count.

A graph on \(N\) labels with \(e\) edges contains an independent set of size at least \(N^2/(N+2e)\), by putting a random order on the labels, retaining each vertex first in its closed neighborhood and using Cauchy–Schwarz on the expected count. Apply this to the close pairs and then order the independent sums by size. Taking every \(\lfloor N'/R\rfloor\)-th member of the resulting \(N'\gtrsim E^{m/2}\) members gives the final gap, since \(L^{2-m}E^{m/2}=E\). This proves US. \(\square\)

The proof controls a pair count at one fixed spacing and yields the same conclusion at each fixed multiple by modifying \(\varphi\). It makes no assertion of a limiting point process or independence of separated labels. The weights in the next chapter are chosen before the clock list.
