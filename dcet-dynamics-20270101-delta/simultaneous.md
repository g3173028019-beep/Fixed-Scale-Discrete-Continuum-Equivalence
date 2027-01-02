# One-step transfer flags without eigenbasis or pointwise bounds

At a single clock, the matrices that need to be local are the **smoothed letter transfers together with their sum**. The blank need not be diagonal. Even for very ill-conditioned flags one can build a positive countable realization directly from trace class and a sparse Hilbert-space representation. No bound on the pointwise size of the flag vectors, or even continuity of those vectors, is needed.

## 1. A simultaneous locality theorem

Let \((X,\mu)\) be a compact metric probability space of full support, and let \(K\) be an injective positive self-adjoint Markov contraction on real \(L^2(X)\). Assume \(K^{1/2}\) has a strictly positive continuous kernel. Let \(f_i\ge0\) be finitely many bounded measurable likelihoods of positive integral summing to one, and write
\[
      X_i=K^{1/2}M_{f_i}K^{1/2},\qquad
      \sum_i X_i=K,\qquad 0\le X_i\le K .
\]
Use a real analysis isometry \(U\) into countably many labels with \(U1=e_0\) a single coordinate. This may be an orthonormal basis transform, or a redundant Parseval transform. Assume the labels have a bounded-fiber grid assignment in \(\mathbb N_0^d\) with uniformly bounded displacement on every nonzero entry of every \(U X_i U^*\). Put
\[
     \tau(R)=\sum_{|z_j|_\infty>R}
                   \langle e_j,U K U^* e_j\rangle ,
\]
where \(z_j\) are the addresses. The hypotheses give \(\tau(R)\downarrow0\) because \(K^{1/2}\) is Hilbert–Schmidt.

**Theorem SL.** There is an exact stationary directed countable realization of all likelihood words with arbitrary positive integer gaps, with any prescribed spacing in \(d\) coordinates, bounded jumps, exponential stationary tails and strictly positive site likelihoods. Its site probabilities tend to any prescribed strictly positive probability vector \(p\) at infinity. More precisely, after increasing the constants, their deviations at site \(x\) are bounded by \(C\tau(c |x|_\infty-C)\) outside a fixed region. If \(\tau(R)\le C e^{-cR^\alpha}\), the exponent \(\alpha n/d\) is attainable in every \(n\ge d\) by the address construction [(O20)](one-tick.md). This assertion concerns the word law. It imposes neither reversibility nor an exact action on a stipulated hidden band.

In particular for \(d=1\) the following intrinsic sufficient condition works. The increasing real spans of the unit and all transfer words applied to it through length \(m\) have **uniformly bounded increments of dimension**, and their union is dense. Take the successive orthogonal differences as levels. Each \(X_i\) maps level \(m\) into levels \(m-1,m,m+1\) by self-adjointness, and the width is bounded. More generally any exhaustive flag of this width and one-step inclusion works. The generated flag need not have bounded point evaluation.

### 1.1. A positive low realization from an arbitrary label truncation

Write \(D=UKU^*\), \(Y_i=UX_iU^*\), and \(P=P_m\) for the coordinate projection onto \(|z_j|_\infty\le m\), containing \(e_0\). We build a finite distribution of vectors \(u\in P\ell^2\) satisfying
\[
   \langle e_0,u\rangle=1,\qquad
   \mathbb E uu^*=P,\qquad
   \langle u,D u\rangle\le C,\qquad
   \langle u,Y_i v\rangle\ge c_*>0                               \tag{SL1}
\]
for all marks and all independently chosen support vectors \(u,v\). Constants are uniform for large \(m\).

Let \(1=\phi_0,\phi_1,\ldots\) be a continuous real orthonormal eigenbasis of \(K\), with positive multipliers \(\lambda_j\). The rows \(K^{1/2}(x,\cdot)\) form a compact subset of \(L^2\), by kernel continuity. Their first \(N\) spectral terms therefore converge uniformly in \(x\) in that Hilbert norm. For a fixed sufficiently large \(N\), put
\[
           b_x=\sum_{j<N}\phi_j(x)U\phi_j,\qquad
           E=\sum_{j<N}(U\phi_j)(U\phi_j)^* .
\]
The forms \(\langle b_x,Y_i b_y\rangle\) approximate the true continuous strictly positive transfer kernels uniformly, by the preceding row convergence. Also \(\langle b_x,D b_x\rangle\) is uniformly bounded in \(N,x\). Fix a finite positive quadrature exact for \(\phi_j\phi_k\), \(j,k<N\), so \(\mathbb E b_x b_x^*=E\). For fixed \(N\), replacing \(b_x\) by \(P b_x\) changes these uniform estimates by \(o_m(1)\).

On the low label space set \(A=(P-PEP)^{1/2}\). Use a random vector \(\sigma\) with independent equiprobable signs in an orthonormal eigenbasis of \(A D A\) on that finite space, independently of the quadrature. Take
\[
                 u=P b_x+A\sigma .
\]
The first two identities in (SL1) follow by centering and \(A e_0=0\). For **every choice of signs** one has
\[
             \langle A\sigma,D A\sigma\rangle
                   =\operatorname{tr}D(P-PEP)
                   \ \longrightarrow\ \sum_{j\ge N}\lambda_j .
\]
The limit follows from trace class and strong convergence. Choose \(N\) large before choosing \(m\). This trace is then arbitrarily small uniformly for large \(m\). By \(0\le Y_i\le D\) and Cauchy–Schwarz each mixed or quadratic sign perturbation in the last inequality of (SL1) is small. This proves (SL1). In particular, with quadrature-and-sign probabilities \(w_r\) the low matrices \(w_s\langle u_r,Y_i u_s\rangle\) are positive, their sum stochastic and preserving \(w\) since \(\mathbb E u=e_0\).

### 1.2. The blank and all letters on one carrier

Group grid labels in cubes of side \(m+1\), with \(m\) larger than the displacement bound. The low cube is the origin. Every high-high interaction moves at most one cube in sup norm and each mixed interaction uses a high cube at radius one. Use the scalar stochastic carrier \(B\) with stationary law \(\rho\) and two root vectors \(a,b\) of [(O14)](one-tick.md). Thus \(a\) is a column, \(b\) a row, \(\rho a=b1=bB^k a=1\) for all \(k\ge0\). On root pairs \(a(x)b(y)/B_{xy}\) is as close to one as desired. Assign high cubes to the ordinary all-plus sites, keeping all other carrier sites free of high labels. The carrier can be fixed independently of \(m\), with a fixed positive probability floor on the required edges and bounded root vectors.

For the high label space at carrier site \(x\) use its coordinate projection \(Q_x\). Let \(v_x\) have independent uniform signs in an eigenbasis of \(Q_xD Q_x\) there, and put \(v_x=0\) at empty sites. Then \(\mathbb E v_x=0,\ \mathbb E v_x v_x^*=Q_x\), and
\[
                  \|D^{1/2}v_x\|^2=\operatorname{tr}(D Q_x)
                                          \le\tau(m) .
\]
This avoids a factor equal to the growing number of labels per cube. Each site carries the low variable \(u\) and the high signs, independently. Write \(u,v_x\) and \(u',v'_y\) for departure and arrival values. Before multiplying by the destination variable probabilities, use the following edge density for letter \(i\):
\[
\begin{aligned}
  & p_i B_{xy}\langle u,D u'\rangle
     +a(x)b(y)\langle u,(Y_i-p_iD)u'\rangle\\
  &\quad+a(x)\langle u,Y_i v'_y\rangle
     +b(y)\langle v_x,Y_i u'\rangle+\langle v_x,Y_i v'_y\rangle .
\end{aligned}                                                     \tag{SL2}
\]
The first line has a fixed lower bound \(c B_{xy}\) by (SL1), choosing the root closeness first. The last line is bounded by \(C(\sqrt{\tau(m)}+\tau(m))\) on the required edges and vanishes elsewhere. Thus all letters are positive on the whole scalar support for one fixed large \(m\).

The blank need not be diagonal. Summing the marks gives the first term without \(p_i\), zero localized low correction, and the same three other terms with \(Y_i\) replaced by \(D\). Averaging over destination variables kills every extra term by sign centering and \(D e_0=e_0\). Averaging at the departure end gives the same conclusion since \(D^*=D\). This proves stochasticity and stationarity with the product law conditioned on the carrier site.

For word equality contract the independent variables at each intermediate site. Low and high parts are orthogonal there, with second moments \(P\) and \(Q_x\). Every intervening string of low baseline terms contributes \(bB^k a=1\) between high excursions or localized low corrections, including \(k=0\); the two ends use \(\rho a=b1=1\). An entirely baseline product uses \(\rho B^k1=1\). Summing the two low terms restores \(P Y_i P\), while the high contractions sum over all their labels. We obtain exactly \(\langle e_0,Y_{i_1}\cdots Y_{i_s} e_0\rangle\), since the initial and terminal means are \(e_0\). The Parseval isometry restores the true word. The argument applies before summing any blank letters.

Away from the finite root neighborhood only the last term can change the ratio of the letter to the blank from \(p_i\). On a potentially affected edge its absolute change is at most a fixed multiple of \((\operatorname{tr}(D Q_x)\operatorname{tr}(D Q_y))^{1/2}\) since the scalar edge probability has a fixed lower bound. Both high groups come from labels with radii bounded below linearly in the destination radius up to a fixed additive constant. The arrival-letter splitting of [(O16)](one-tick.md) now gives strictly positive site likelihoods with the asserted tail; for example take the splitting parameter at a destination equal to twice the maximal relative downward error divided by one plus that error, slightly increasing it when the error is zero to a strictly positive number of the size of the tail bound. If the error vanishes identically one may instead use a single arrival state emitting \(p\) there. The boundedly many slots per carrier site, fixed after choosing \(m\), can be placed in enlarged lattice cubes. Bounded jumps and exponential stationary tails persist. This proves SL.

## 2. Rational sensors on a Poisson circle

Use \(K e_j=q^{|j|}e_j\), \(0<q<1\), with normalized circle measure, and any finite likelihood alphabet of rational functions of \(z=e^{i\theta}\) without poles on the circle, real and nonnegative there. Delete identically zero letters. Such functions may have infinitely many nonzero Fourier coefficients. The conclusion of SL holds in one coordinate, with exponential convergence to the prescribed positive vector. In \(n\) coordinates it holds with exponent \(n\).

**Proof.** On each Fourier ray the coefficients of every likelihood are sums of finitely supported sequences and terms \(j^k a^j\) with \(0<|a|<1\), by partial fractions. One may use separate lists on the two rays, closed under conjugation by enlarging them. On each ray let \(A\) be the corresponding finite list of distinct bases, and \(p_a\) the largest polynomial degree there plus one. Include the constant and all coordinate Fourier vectors through \(|j|\le Lm\) in \(F_m\), with \(L\ge1\) bounding the finite shifts. On the ray also include
\[
      j^k(\sqrt q\,u)^j,\qquad
      u=a q^l,\quad a\in A,\quad 0\le l<m,\quad
      0\le k<h(u),
      \qquad
      h(u)=\sum_{\substack{a\in A\\u=a q^b,\ b\ge0\ {\rm integer}}}p_a .
                                                                  \tag{SL3}
\]
Take the real spaces by conjugation. The dimensions of increments are uniformly bounded, and the coordinate vectors ensure density.

The blank shifts \(u\) to \(qu\), with \(h(qu)\ge h(u)\). To check a letter on a ray sequence, remove the common outer \((\sqrt q)^j\). The remaining input before convolution is \(k^l x^k\) with \(x=qu\), \(l<h(u)\). An incoming term with smaller index \(k<j\) contributes a sum of \((j-k)^r a^{j-k} k^l x^k\), \(r<p_a\). For \(x\ne a\) this has bases \(a,x\) and degrees at most \(r,l\) respectively, by partial fractions for the product of the two geometric-polynomial generating functions. At \(x=a\) the degree is at most \(r+l+1<h(u)+p_a=h(x)\). This last equality follows by separating the summand with \(b=0\) in (SL3). The part \(k>j\) has base \(x\) and degree at most \(l\), by summing the remaining geometric powers in \(k-j\). The opposite ray gives only the new pole bases there with degrees below their pole orders. Finite shifts preserve the degree at \(x\) with boundary corrections through \(L\). A single coordinate input at radius at most \(Lm\) has, beyond \(L(m+1)\), only the initial pole bases with the allowed degrees. The missing initial coordinates are included separately. This proves simultaneous one-level propagation.

The blank trace outside the flag is bounded by \(2\sum_{j>Lm}q^j\) because \(F_m\) contains those first Fourier coordinates. Apply SL in an orthonormal basis of the successive differences. The proof is insensitive to coincidences between different shifted poles, which are accounted for by \(h\). \(\square\)

**Check of the special Poisson example.** For the Möbius pair in [matrix-time §4](matrix-time.md) there is one simple pole base per ray and (SL3) reduces to the stated geometric sequences, apart from the optional Fourier prefixes. The same-ray formulas, the geometric Lagrange estimates and the two blank marginal identities there are consistent. In the commutator estimate, stripping \(q^j,q^k\) really gives \((u-iv)((a\sqrt q)^{j-k}-(a/\sqrt q)^{j-k})\) at \(j>k\). The reciprocal of the smaller root exceeds the larger root since \(a<1\). Thus the two-sided continuation forced by an identically zero filtered sequence is impossible, including at the repeated root one. The likelihood example is an exact one-time realization of the stationary record, not an eigenband assertion.

## 3. A rational-rank lower bound without a Diophantine hypothesis

On \(\mathbb T^d\) use the product Poisson semigroup
\[
                          K_s e_k=e^{-s|k|_1}e_k .
\]
Suppose the measured linear span contains, for each coordinate, a real function \(f_j\) of that coordinate alone with at least \(cL\) Fourier coefficients among \(1,\ldots,L\) of modulus \(\ge e^{-CL}\) for all large \(L\). Every real rational circle function without poles on the circle and with infinitely many Fourier coefficients has this property. Indeed its positive tail satisfies a nontrivial constant-coefficient recurrence with invertible companion matrix, by partial fractions with nonzero bases. Consecutive windows of the recurrence length cannot have norm below \(c_0 e^{-C_0 L}\) through index \(L\), by iterating the inverse from the initial nonzero window.

**Theorem RR.** For any finite list of positive measured times of rational rank \(r\), every common bounded-jump stationary realization of arbitrary mixed words satisfying (AC2) has
\[
                                  n\ge rd .                       \tag{SL4}
\]
No separation of different sums of times is needed. In particular the two incommensurate clocks for the single Möbius pair of [PO](matrix-time.md) cannot use one coordinate under concentration. An infinite schedule of unbounded rational rank has no such finite-dimensional realization. In the one-clock case of tensor products of rational likelihoods the lower bound \(d\) is attained: tensor the flags of §2, with one level coordinate per factor. This also holds for finite linear combinations of such products which are likelihoods and contain the required separate sensors. The trace outside a sup-radius \(m\) box is \(O(e^{-cm})\). At finitely many commensurate times use one common substep and its positive powers.

**Proof.** Choose \(r\) rationally independent times \(s_j\) from the list. For a large integer \(m\) the \(N=m^r\) numbers
\[
          z_a=\exp\left(-\sum_{j=1}^r (m+a_j)s_j\right),
                    \qquad 0\le a_j<m,
\]
are distinct and all lie in \((0,\eta]\), where \(\eta=e^{-c_0m}\). Each \(z_a^l\) is available as a multiplier at energy \(l\) using \(O(m)\) positive steps. By Vandermonde interpolation, for each \(0\le k<N\) choose a single signed list \(P_k\) with multiplier \(u_l=\delta_{lk}\) for \(0\le l<N\).

An estimate **after interpolation** removes every small-denominator issue. The sequence \(u_l\) is a linear combination of the \(z_a^l\), so for \(l\ge N\)
\[
 u_l=\sum_{b=1}^{N}(-1)^{b+1}e_b(z)\,u_{l-b},
 \qquad |e_b(z)|\le\binom Nb\eta^b .
\]
Divide by \(\theta^{l-k}\) with \(\theta=4N\eta\). The total absolute coefficient of the rescaled recurrence is at most \((1+1/(4N))^N-1<1\). The initial rescaled values have modulus at most one. Consequently for all \(0\le k\le N/2\) and large \(m\),
\[
                  \|P_k-\Pi_k\|\le \theta^{N-k}
                                      \le e^{-c_1mN},             \tag{SL5}
\]
where \(\Pi_k\) projects onto the entire energy-\(k\) space. In particular the tests are bounded on the continuum even if the signed coefficients themselves are very large.

For each \(j\) choose \(\asymp N\) good indices \(k_j\le N/(2d)\), and put \(l_j=k_1+\cdots+k_j\). The operator
\[
              \Pi_{l_d}M_{f_d}\Pi_{l_{d-1}}\cdots
                       \Pi_{l_1}M_{f_1}\Pi_0
\]
is rank one, sending the unit to the tensor product of the two-sided \(k_j\)-th harmonic components of the \(f_j\). Indeed at each multiplication the new coordinate was still constant and the earlier coordinates had fixed total energy. The output norms are at least \(e^{-C_1N}\), and outputs for different choices are orthogonal. Replace every \(\Pi\) by its \(P\), then divide by the ideal output norm. By (SL5) the resulting \(D\asymp N^d\) operators \(W_i\) differ from orthonormal rank-one columns \(u_i\otimes1\) in operator norm by at most \(e^{-c_2mN}\). Each list is padded and costs \(O(m)\) steps.

For completeness, both block arrays \([W_i^*W_j]\) and \([W_j^*W_i]\) now have norm at most \(1+\epsilon_m\) with \(\epsilon_m\to0\) by the block row-sum bound, since \(D e^{-c_2mN}\to0\). Moreover \(\sum_i\|W_i1\|^2\ge (1-\epsilon_m)D\). The alternating trace argument of [(MT7)](matrix-time.md) at each fixed \(m\) gives
\[
                       (1-\epsilon_m)D\le(1+\epsilon_m)V(Cm).
\]
In that argument the signed coefficients affect only an exponential cost in the number of repetitions, which (AC2) absorbs separately for each fixed \(m\). Packing gives (SL4). \(\square\)

## 4. Any finite schedule has a finite realization for rational Poisson marks

The incommensurate pair in [PO](matrix-time.md) admits a common realization in some finite dimension. We prove the stronger assertion for any finite schedule, allowing every mixed composition and arbitrary positive spacings. The number of coordinates in this upper bound is not claimed optimal.

**Theorem PF.** On the product Poisson torus of §3 take any finite likelihood alphabet of finite sums of products of rational coordinate functions without circle poles, with absent letters removed. For every finite nonempty list of positive gaps, every strictly positive limiting probability vector \(p\) and every \(\beta>0\), some finite-dimensional stationary directed realization has common bounded jumps, a common exponentially localized stationary probability and common strictly positive site likelihoods \(p_i+O(e^{-c|x|^\beta})\). The dimension may depend on the list, alphabet and \(\beta\). No commutation of hidden steps, spectral cutoff or band assumption is used.

### 4.1. Polynomial growth of the operator algebra

For any fixed finite set of Poisson gaps the global operator algebra generated by the listed heat steps and rational multiplications has word-span dimension polynomial in length \(m\). It suffices to prove this on one circle and after complexification, since tensor products multiply polynomial bounds, and fixed finite linear combinations preserve them after a constant rescaling of length.

Partial fractions allow a fixed alphabet of elementary multiplications by \(z,z^{-1}\) and \((1-a z^{\pm1})^{-1}\), \(0<|a|<1\), together with the heat steps. Test a word on the coordinate at zero and on each of the two vectors \(v_x^\pm\) having coefficients \(x^j\), \(j\ge1\), on the specified ray and zero elsewhere, for \(0<x<1\). These tests determine the operator by power series uniqueness.

On the positive input ray, heat scales \(x\) by its fixed multiplier \(q\). The shifts act by scalar multiples of the same vector plus a coordinate at zero or at radius one. For the same-direction reciprocal the positive coefficients become
\[
                \sum_{k=1}^j a^{j-k}x^k
                         =\frac{x}{a-x}(a^j-x^j).
\]
For the opposite-direction reciprocal the positive coefficients are \(x^j/(1-ax)\), and the coefficients at zero and at negative radius \(j\) are \(ax/(1-ax)\) and \(a^j ax/(1-ax)\), respectively. Negative input rays exchange the roles. These are identities of vector-valued rational formulas away from finitely many exceptional parameter values for a fixed length, which is sufficient for the tests.

As long as a term is still on a variable ray, its parameter is \(Qx\), with \(Q\) a product of at most \(m\) of the fixed heat multipliers. There are \(O((1+m)^C)\) possibilities. Every term that leaves the variable rays becomes a fixed coordinate or a fixed geometric vector times a rational scalar in \(x\). All scalar factors have a common denominator of polynomial degree: take the product of \(x\) and all linear factors \(a-Qx,\ 1-aQx\) over the possible bases and scales, raised to \(m+1\). After clearing this denominator, numerator degrees are polynomial as well.

All subsequent images of the fixed vectors lie in a space of polynomial dimension. In detail, allow initial coordinates through radius \(m+1\), and on each ray the sequences \(j^l b^j\), with \(b=aQ\) and \(0\le l\le m+1\). At successive lengths take the corresponding increasing cutoffs. Heat rescales the bases; shifts introduce only bounded initial corrections; a same-direction reciprocal adds its pole base or increases coincident degree by one. Opposite-direction sums use the convergent geometric expansion as in §2. Thus these lists include every required image. Taking the scalar numerator dimension times the number of possible fixed and variable vector profiles gives the asserted polynomial operator count, including the test on the zero coordinate.

### 4.2. A sparse one-sided representation of the high transfers

Choose \(a>0\) smaller than the least listed gap. Use the finite transfer alphabet
\[
                   X_{s,i}=K_a M_{f_i} K_{s-a}
\]
and include adjoints for the following construction. It has polynomial operator growth by §4.1 with the enlarged finite gap set. Products of the displayed transfers give exactly the desired gaps \(s\) after the departure letters. The important common identity is \(X_{s,i}1=K_a f_i\).

We specify how the algebraic network and placement lemmas [O6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_network.md) and [O7 §§4–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_growth.md) apply. Their symmetric routing and probability formulas for finite eigenbands are **not** needed here. Write \(R\) for a large integer, \(F_0\) for Fourier modes of energy \(|k|_1<R\). Recursively let \(F_j\) contain the span of \(F_{j-1}\), all Fourier modes below \(R(j+1)\), and all images of \(F_{j-1}\) by the transfer alphabet, taking exactly that span. Put \(H_j=F_j\ominus F_{j-1}\) for \(j\ge1\). Then
\[
        \dim F_j\le C(R(1+j))^C,\qquad
        X H_j\subset H_{j-1}+H_j+H_{j+1},
        \qquad \|X|_{H_j}\|\le C e^{-cRj},                       \tag{SL6}
\]
where \(H_0=F_0\). The first bound follows by unrolling the recursion and the polynomial operator count. The second follows from including adjoints. The last follows from the positive right heat time of each letter.

On \(H=F_0^\perp\) use formal labels with synthesis \(S\) and the following properties. Include a distinguished label for every vector of a fixed real orthonormal basis of the separate \(H_j\). These give a norm-one coefficient insertion \(J\) with \(SJ=I_H\) on finite level sums. For each transfer there is a sparse label matrix \(D_X\) such that
\[
  S D_X=\Pi_H X S,\qquad
  \|S e_v\|\le1,\qquad
  |D_X(u,v)|\le C (Rk)^C e^{-cR k^\epsilon}                       \tag{SL7}
\]
at a label of scale \(k\), for some fixed \(\epsilon>0\). The union support admits, for every fixed \(\zeta>0\), bounded-displacement lattice addresses in some finite dimension, with occupancy \(O(R^C)\), address norm at most \(Ck^\zeta\), and polynomially many labels through each scale in \(Rk\). Only bounded scales meet \(H_1\) in their synthesis. These assertions concern finite-column identities, without any inverse on redundant coordinates.

Here are verification details for this use of O6–O7. At a large raw level \(k\) take \(L\) the greatest \(2^{2^j}\le k^{1/4}\), so \(k^{1/8}<L\le k^{1/4}\), and run O6 on the **uncompressed global** letters scaled by \(\exp(c_0 R L^2)\), plus the formal identity, with \(c_0\) fixed sufficiently small. Use only raw basis starts and their terminal descendants. A start is \(C e_i\) for a raw basis vector at level \(k\) and either the empty operator or a terminal word of the preceding length. Through the stage the vectors are \(C_t\Pi_I v\) as in (O7.7), splitting the raw coordinates of the start \(v\) while running the operator network. Once a singleton \(e_j\) is chosen, put its coefficient on the edge, and erase the previous start code before entering the new start \(C_L e_j\).

By (SL6) all levels in a start are \(k+O(k^{1/4})\), inductively since the new raw level differs by \(O(k^{1/4})\) and the old stage length is at most twice the fourth root of the new level. All levels during a large stage therefore remain above \(k/2\). Each nonempty scaled word there is suppressed by at least \(e^{-c'Rk}\), even on a partial coordinate sum, by the right heat on levels at least \(k/2\). This absorbs the polynomial word coefficients of O6. Empty symbols have norm at most one on those inputs. Thus every resulting label vector has norm at most one and all compressed actions during such a stage are the global actions. Divide the O6 coefficients by the scale factor for each actual transfer. This gives (SL7), for instance with \(\epsilon=1/4\). For bounded starting levels expand each **compressed** action directly in the distinguished basis; they have bounded-level support and size \(O(e^{-cR})\).

O7 §5 applies unchanged to the digit bookkeeping: only \(O(\log(2L))\) outer bits and a polynomial-in-\(R\) tag are needed, since \(k<L^8\). Split and erase them at the valuation \(\lfloor(3/5)\log_2 L\rfloor\) in the first and last thirds as there. The support width here is smaller than (O7.8), and there are only boundedly many possible preceding lengths at each terminal raw level. Interior windows and the two boundary windows therefore have the uniform polynomial ball bound of O7, as does the graph including identity edges, which can subsequently be dropped. The address conclusion is exactly O7 §6. Scale estimates may use the old level before erasure and the new raw level thereafter, comparable by (SL6).

### 4.3. Exact common likelihoods at the different gaps

On the low physical coordinates and high formal labels take the transfer
\[
          Y_{s,i}=
     \begin{pmatrix}
         P X_{s,i} P & P X_{s,i} S\\
         J\Pi_H X_{s,i} P & D_{X_{s,i}}
     \end{pmatrix},\qquad P=\Pi_{F_0}.                             \tag{SL8}
\]
Then \((I\oplus S)Y_{s,i}=X_{s,i}(I\oplus S)\). Starting at the low unit, a finite product has finite label support. Its final unit pairing gives the exact word. For each blank \(Y_s=\sum_iY_{s,i}\) the unit is fixed on both sides; importantly \(Y_{s,i} e_0\) is independent of \(s\). Both follow directly from the low row and column in (SL8). The blank need not act isometrically on the other labels.

The low matrices \(P X_{s,i}P\) have uniformly positive, bounded kernels for large \(R\), by the positive smoothing on both sides, Fourier truncation and the finite list of times. Use a finite low evaluation distribution exact on products of low basis functions. Its coordinates can be taken uniformly bounded by a fixed constant using the real sine and cosine basis. The mixed blocks only use high labels whose directions meet \(H_1\) or the distinguished \(H_1\) slots, by (SL6). These have bounded scales and polynomial count in \(R\). Their entries have size \(O(e^{-cR})\), by the positive heat on the high side, also for the adjoint. The total absolute high-high coefficient sum is \(O(R^C e^{-c'R})\) by (SL7) and polynomial label counts.

Fold the high addresses by absolute value and shift them by the all-ones vector. Every needed high displacement and low-high radius is now bounded independently of \(R\), and no high site is at the origin. Use the carrier of §1.2 with its fixed radius increased to cover these displacements, and use independent ordinary coordinate signs for the formal high labels at each site. Formula (SL2) uses \(Y_{s,i}\) in place of \(Y_i\) and \(Y_s\) in place of \(D\); the low evaluation row replaces \(u\). The low bounds just proved allow a common root choice for all \(s\). The total perturbation tends uniformly to zero by the absolute coefficient sums above. Thus every letter is positive on the common carrier support after fixing one sufficiently large \(R\). The blank marginals, stationarity and word contraction of §1.2 apply literally using (SL8), without any adjoint equality for the marked matrices.

Write \(M_{s,i}\) for these positive edge matrices and \(P_s=\sum_i M_{s,i}\), with common stationary row \(\nu\). The row sums \(M_{s,i}1\) are independent of \(s\): in (SL2) the arrival expectation removes the high receiving variables, and all remaining terms use only \(Y_{s,i}e_0\) and \(Y_s e_0\). For a departure site \(v\) at scalar address \(x\), the deviation of \(M_{s,i}(v,v')/P_s(v,v')\) from \(p_i\) on its support is \(O(e^{-c_R |x|^{\epsilon/\zeta}})\). Indeed outside the bounded root region only high-high coefficients contribute. Since sender and receiver addresses differ by a bounded amount, (SL7) and the address bound give the estimate at either end, with the scalar edge floor fixed. Choose \(\zeta\le\epsilon/\beta\).

Use the departure version of the splitting. Choose \(0<d_v<1\) exceeding every relative downward error \(1-M_{s,i}(v,v')/(p_iP_s(v,v'))\) for that site, with \(d_v=O(e^{-c_R' |x|^\beta})\). This is possible by finite degree, positivity and the finite schedule. Define
\[
 N_{s,i}(v,v')=p_iP_s(v,v')
                 +\frac{M_{s,i}(v,v')-p_iP_s(v,v')}{d_v},
       \qquad r_i(v)=\sum_{v'}N_{s,i}(v,v') .
\]
The \(r_i(v)\) are positive, sum to one, and are independent of \(s\). On sites \((v,i)\) use mass \(\nu(v)r_i(v)\), likelihoods \((1-d_v)p_l+d_v\,1_{i=l}\), and step
\[
                \mathsf P_s((v,i),(v',j))
                 =N_{s,i}(v,v')r_j(v')/r_i(v) .
\]
The masses are stationary by \(\sum_i N_{s,i}=P_s\). Summing the tag at each departure after observing \(l\) recovers \(M_{s,l}\). This proves every mixed word, including blanks and an arbitrary trailing gap. The slots are finite at each address with a common bound for the fixed \(R\), so the ordinary lattice enlargement gives the spacing, jumps and exponential spatial tails. This completes PF.

**Scope.** In particular one incommensurate pair for the Möbius example requires at least two coordinates under (AC2), and a finite number suffices. The least number for that pair is not determined here. Every infinite set of distinct times in a compact positive interval still fails by [the mixed-rank obstruction](matrix-time.md) already at depth one. The mechanism distinguishing a finite list is the polynomial operator growth of its finitely generated dilation and rational multiplication algebra.

## 5. Sharp spatial exponent for a cyclic product experiment

For a separating alphabet as in PF and a measured nonconstant real rational function \(F\) of just one coordinate, at a single time a power-exponential decay of its deviation from a constant, or of its one-step mean absolute or root mean square oscillation, forces
\[
                              \beta\le n/d .
\]
The same bound holds when the whole alphabet has the prescribed decay. For the alphabets of §3 with separation, the single-clock possibilities are therefore exactly \(n\ge d,\ 0<\beta\le n/d\), by the tensor flags, the one-mark concentration test of [one-tick](one-tick.md) and RR. The concentration test uses only the positive compact heat step with bounded continuous kernel and a strict centered contraction.

Here are details of the lower estimate. In one coordinate set \(X=K^{1/2}M_F K^{1/2}\). A nonzero nonconstant Fourier coefficient gives a fixed shifted diagonal of its matrix on positive modes before the heat factors. Selecting widely spaced equidistant columns and their shifted rows makes the remaining matrix a fixed nonzero scalar diagonal plus an error with both absolute row and column sums arbitrarily small by exponential Fourier decay. Restoring both heat factors on the first \(O(N)\) modes gives \(s_N(X)\ge c e^{-CN}\), also after subtracting any constant from \(F\).

For \([K,X]\), removing \(q^j,q^k\) on the positive rows and columns gives the difference sequence
\[
                      d_l=(q^{l/2}-q^{-l/2})\widehat F(l).
\]
If the positive Fourier tail is finite, this sequence already has finite support and is nonzero. Otherwise write the eventual positive tail in minimal exponential-polynomial form \(\sum_a P_a(l)a^l\), with \(0<|a|<1\). On positive indices the bases for \(d_l\) are \(\sqrt q\,a\) and \(a/\sqrt q\). At least one of the smallest-modulus terms \(\sqrt q\,a_{\min}\) survives, since no second-family term can share its modulus. A recurrence annihilating both tails with nonzero constant coefficient is obtained by using the corresponding roots with sufficient multiplicities, and their reciprocal conjugates for the negative side. Its application yields a nonzero finitely supported sequence. Otherwise the positive-tail formula would continue uniquely through every integer, growing at negative infinity at upper exponential rate \(1/(\sqrt q\,|a_{\min}|)\), whereas the true negative tail has upper rate at most \(\max|a|/\sqrt q\). The former is strictly larger. The rate assertion for distinct exponential-polynomial terms follows from the radius of convergence of their rational generating function, whose maximal-modulus bases give actual poles.

The same shifted minor of the filtered finite sequence as in [PO §4.4](matrix-time.md) now gives \(s_N([K,X])\ge c e^{-CN}\): the fixed filter has bounded norm and uses rows up to \(O(N)\), and the two removed diagonal factors have inverse norm at most exponential in \(N\) on that finite section. On the product, \(X\) tensors with the remaining heat factors, and its commutator tensors with their squares. Thus each singular-value lower bound is \(c\exp(-C j^{1/d})\) at index \(j\), by using \(N\) directions in each factor. Separation supplies cyclicity. The normal-operator residue and singular-value comparison of [one-tick §§10,12](one-tick.md) prove the claim.
