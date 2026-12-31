# Recovering dimension from the geometry of shared predictions

The [support construction](support.md) gives considerable freedom in the geometry of raw histories. A different geometry is intrinsic to the exact positive-gap record. It counts the number of independent prediction directions visible at a prescribed accuracy. On the square torus and the round sphere it recovers the continuum dimension and gives the optimal order of the finite-site approximation cost. Everything below uses one fixed heat step \(t>0\).

## 1. A geometry defined by measured word probabilities

Take the full first band on either the square \(d\)-torus of period \(2\pi\), or the unit \(d\)-sphere. For \(b\) normalized real centered eigenletters \(f_i\), choose the finite readout
\[
           a_{i,\pm}=\frac{1\pm\epsilon f_i}{2b},\qquad
               0<\epsilon<1/\max_i\|f_i\|_\infty .
\]
Its positive likelihoods sum to one and span the band. Denote its output word law by \(p\). As in [the binary experiment](prediction.md), expansion uses one band letter per time. All comparisons determine the same law, with a local randomized implementation whenever the transported likelihoods are nonnegative.

For a finite past \(w\) in chronological order let \(v_w\) be the density predicted one step after it, starting at stationarity. In the continuum representation,
\[
           v_\varnothing=1,\qquad
           v_{wa}=\frac{K(a v_w)}{\langle a,v_w\rangle}.
\]
Regard the symbol and its likelihood as having the same name. For two words \(u,v\),
\[
        \langle v_u,v_v\rangle=
        \frac{p(u\, *\,\operatorname{rev} v)}{p(u)p(v)} .          \tag{18}
\]
The star denotes one unobserved time. Conditioning on its state separates the two halves, with the second read backwards by reversibility. Consequently these vectors, their distances and their closed linear span are defined up to isometry by the observed word probabilities. The norm is a prediction norm supplied by the exact record. It counts all available tests in their Gram geometry.

Let \(\mathcal P\) be the closure of the finite vectors and \(\mathcal C\) its closed convex hull, allowing randomization over pasts. Put
\[
 N_{\rm lin}(\delta)=\min\{\dim E:\sup_{v\in\mathcal P}
                                  \operatorname{dist}(v,E)\le\delta\},
 \qquad \mathcal H(\delta)=\log N_{\rm cover}(\mathcal C,\delta)
\]
using linear subspaces and Hilbert balls, respectively. Convexification preserves the linear approximation cost. Write \(L=\log(1/\delta)\).

**Theorem 9.** As \(\delta\) decreases at fixed spacing and fixed time,
\[
 \begin{aligned}
 N_{\rm lin}(\delta)&\sim V\,t^{-d/3}L^{d/3},\\
 \mathcal H(\delta)&\sim\frac{3}{d+3}V\,t^{-d/3} L^{1+d/3}.
 \end{aligned}                                                    \tag{19}
\]
The constant is
\[
 V_{\mathbb T^d}=\operatorname{vol}\left\{x\in\mathbb R^d:
             \int_0^\infty\left(\sum_i (|x_i|-u)_+\right)^2du\le1\right\},
 \qquad V_{S^d}=\frac{2\,3^{d/3}}{d!}.
\]
The two formulas measure different objects. The first also applies to the original family of predictions. The second counts how finely one must resolve its **mixtures**. In particular the mixtures have infinite Hausdorff dimension because they contain simplices of arbitrarily large dimension. The growth exponent in (19) recovers \(d\) even with the placement dimension unspecified. For dimension four the powers are \(4/3\) and \(7/3\). Together with the sharp base placement theorem [H9](../dcet22/hom_low.md), either exponent returns the minimum five in those examples.

## 2. The cost of a torus frequency

For \(k\in\mathbb Z^d\) put \(l=|k|_1\). A multiplication moves a Fourier index by zero or one signed coordinate vector. A propagation landing at \(p\) multiplies its coefficient by \(e^{-t|p|^2}\). Write \(C(k)\) for the least sum of squared frequencies along a shortest path from zero to \(k\), including the final frequency and omitting the initial zero. Compute it by erasing coordinates backwards, always lowering a largest absolute coordinate. Reducing a positive magnitude \(m\) saves \(2m-1\). The largest available saving at each step is the largest remaining one in the multiset of savings, because the savings inside a coordinate decrease. This minimizes the squared norm after every number of backward steps, even among paths with stays and detours. In particular **any** path ending at \(k\) of length at least \(l\) pays at least \(C(k)\) on its last \(l\) steps, irrespective of its starting point.

Let \(N_m=\sum_i(|k_i|-m+1)_+\) and \(J(n)=n(n+1)/2\). A saving erased at backward step \(j\) contributes \(j\) times its value to the cost. Grouping equal savings gives
\[
 \begin{aligned}
 C(k)&=\sum_{m\ge1}(2m-1)[J(N_m)-J(N_{m+1})]\\
     &=J(N_1)+2\sum_{m\ge2}J(N_m)\\
     &=\int_0^\infty\left(\sum_i (|k_i|-u)_+\right)^2du+O_d((1+l)^2).
 \end{aligned}                                                     \tag{20}
\]
The last error follows from monotonicity and the linear terms in \(J\). The integral is continuous, positive off the origin and homogeneous of degree three.

There is a constant \(A\) depending on the fixed experiment and \(t\) such that
\[
 \begin{split}
       |\widehat v_w(k)|&\le e^{-t C(k)+A(1+l)}\quad\text{for every }w,\\
       e^{-t C(k)-A(1+l)} e_k
           &\in\operatorname{absconv}_{\mathbb C}\{v_w\},
                          \qquad e_k(x)=e^{ik\cdot x}.             \tag{21}
 \end{split}
\]
For the first bound use the last \(l\) updates. The initial density has every Fourier coefficient bounded by one. The likelihoods have bounded Fourier coefficient sums and their normalizations are uniformly bounded below by their positive minimum. Each summand pays the final-path cost. For a shorter history the coefficient vanishes. For the second bound write each pure character on a minimizing path as a linear combination of the likelihoods, with a fixed coefficient sum. Multiplying and propagating without normalization gives exactly \(e^{-tC(k)}e_k\). Expanding the product costs at most an exponential in \(l\), and each unnormalized word is \(p(w)v_w\) with \(p(w)\le1\). Real and imaginary parts give the real sine and cosine axes with at most a fixed factor, absorbed into \(A\).

## 3. The cost of a spherical harmonic

On \(S^d\) the degree \(j\) harmonic space has energy \(\lambda_j=j(j+d-1)\). A coordinate multiplier changes the degree by at most one. The analogue of (21) holds for every real unit vector in degree \(l\) with
\[
          C_l=\sum_{j=1}^l j(j+d-1)=l^3/3+O_d((1+l)^2).
\]
The upper bound follows by bounding the norm of each block and summing at most \(3^l\) backward degree paths. The input at the start of these \(l\) steps is uniformly bounded in \(L^2\) since the final heat of any prior update maps probability densities to a common bounded set, and the empty input is one. At the \(j\)-th step back the degree is at least \(l-j\), giving the claimed cost.

For the lower bound \(z=x_1+i x_2\) has \(z^j\) harmonic of pure degree \(j\). Repeated multiplication by \(z\) and propagation yields \(e^{-t C_l}z^l\), and rotations give the same coefficient bound uniformly. Its norm is bounded below by \(c2^{-l}\) on using the fixed set where \(|z|\ge1/2\). For the normalized vector, the average of the rank-one projections of its orthogonal-group translates is \(I/m_l\), where \(m_l\) is the degree multiplicity, by irreducibility and trace. Equivalently one may use the real part and a rotation in the first coordinate plane to obtain the real orbit of norm at least \(c2^{-l}/\sqrt2\). Expanding via this averaged frame costs at most \(\sqrt{m_l}\) by Cauchy–Schwarz, absorbed into \(e^{A(1+l)}\). The real closed absolute convex hull suffices. The degree formulas and rotation action are given by [Dai and Xu, *Spherical Harmonics*](https://arxiv.org/abs/1304.2585). The circle case follows directly from Fourier characters.

## 4. Width and covering asymptotics

List the real orthonormal axes with costs \(C_j\), counting multiplicities. Let \(M(s)=\#\{j:t C_j\le s\}\). On the torus, (20) and Riemann sums give \(M(s)\sim V_{\mathbb T^d}(s/t)^{d/3}\). The homogeneous sublevel body has boundary of measure zero by radial integration. On the sphere the number of harmonics through degree \(l\) is \(\binom{l+d}{d}+\binom{l+d-1}{d}\). Thus \(M(s)\sim V_{S^d}(s/t)^{d/3}\) there as well.

Truncate to \(t C_j\le(1+\eta)L\) for any fixed \(\eta>0\). The squared tail is \(o(\delta^2)\) uniformly by (21) and polynomial counting. For \(tC_j\le(1-\eta)L\) the closed absolute convex hull contains each axis scaled by at least \(\exp(-(1-\eta)L-O(L^{1/3}))\). If a subspace approximates every original vector to \(\delta\), its orthogonal projection therefore captures \(1-o(1)\) squared norm of each such unit axis. Summing these squared norms bounds its dimension below by \((1-o(1))M((1-\eta)L)\). Let \(\eta\downarrow0\) after passing to asymptotics. This proves the first formula.

For the upper covering bound use the truncated coordinate box with side lengths \(2\exp[-t C_j+O(1+C_j^{1/3})]\) and mesh \(\delta/(2\sqrt{M((1+\eta)L)})\). Its log covering cost is at most
\[
             \sum_j(L-tC_j)_+ +O(M((1+\eta)L)(1+L^{1/3}+\log L)).
\]
For the lower bound one must keep the unsymmetrized convex hull. In expanding a centered axis by words, the real coefficients sum to zero because every \(v_w\) has integral one. Splitting the coefficients by sign puts the scaled axis in \(\mathcal C-\mathcal C\) up to fixed factors. Project onto the \(m=M(L)-1\) nonconstant retained coordinates. The projected difference body contains a cross-polytope with radii \(\exp[-t C_j-O(1+C_j^{1/3})]\). Its volume is \(2^m/m!\) times their product. The projected convex hull itself has volume at least \(4^{-m}\) times that volume. To see this without an external inequality, let \(B\) be the projected convex hull. For each \(x=(a-b)/2\in(B-B)/2\), the intersection \(B\cap(B+x)\) contains \((B+a)/2\). Integrate its volume in \(x\) and use \(\int |B\cap(B+x)|dx=|B|^2\). The difference body has interior, so \(B\) is full dimensional. Comparing with radius-\(\delta\) ball volumes costs only \(O(m\log(m+1))\) beyond \(m\log\delta\). Hence the leading log cost is precisely
\[
           \sum_j (L-t C_j)_+=\int_0^L M(s)\,ds
                \sim \frac{3V}{d+3}\,t^{-d/3} L^{1+d/3}.
\]
Omitting the constant axis costs just \(L\) in this sum. This proves (19).
