# Audit of ED and an elementary moving-parameter theorem

**Finding.** I found no blocking gap in [ED](extended_dispersion.md). Its total-width estimate does imply a moving-parameter obstruction by an elementary argument. The version here allows **different rational functions at every entry**, with growing integer coefficients of logarithmic height up to \(cR^2\). For two parameters it works at any fixed pair of finite positive logarithmic rates with irrational ratio. For more than two it works under a simultaneous rational approximation condition on the rates. It includes the original probability coordinates of a nonsymmetric reversible matrix.

The grid argument also appears in [EC2](extended_cost.md) for a fixed list of algebraic branches. The proof below handles the growing coefficient lists directly, by weighted elimination over a rational function field. Neither analytic continuation of algebraic roots nor uniform control on the number of different entry formulas is required. General free parameter sequences, in particular ones with uncontrolled near cancellations, are not covered.

## 1. Audit of ED

* The two translates \(B_\pm\) in (ED3) need only agree with the smooth translates after the injective map \(H\) up to a boundary-rank error. The fixed words for the commutators and the quadratic identity have bounded length. Telescoping therefore gives the stated \(O(e)\) ranks. The projection onto \(\ker B\) costs at most \(2e\) by (SC2). The Hermitian part of \(B_+B^{-1}\) differs by rank \(O(e)\) from an invertible matrix, so the second kernel correction also costs \(O(e)\). No inverse norm enters this argument.
* The sign in \(V^{-1}X V\equiv B B_-^{-1}\equiv q^{-1}X\) is correct. For the opposite direction \(X'=qX^{-1}\) gives \(V X'V^{-1}\equiv q^{-1}X'\). Singular counts under a rank perturbation differ by at most that rank at any fixed strict cut, including on indefinite matrices. Comparing the two conjugates gives the count on \((qt,t]\) and the logarithmic sum (ED5).
* All contractions in (ED6)–(ED10) are bounded independently of both parameters. The positive difference \(g(q^{-1}X)-g(X)\) has trace \(O(e)\) by the rational substitution and unitary invariance. This implies the trace-norm control for the conjugated difference via the triangle inequality. The scalar difference for \(f_h\) dominates \((1-q^2)r_h\). The potential loss from noncommuting products in (ED9) is controlled by the rank comparison with the positive square of a product of rational contractions. In (ED10) the common-denominator numerators are \(X^4t^2h^2 B^2\) and \(h^2 X^2 B_+^2 t^2\), equal modulo the rank error. Only bounded endpoint products are compared in trace, even for tiny \(t\). The square in \(g_h\) is needed here.
* On \([t/h,t]\) in absolute value, the difference of filters is at least \((h^2-1)/(2(h^2+1))\). Summing the weighted estimates costs \(O(e(L+W/\log h))\), while the central part of the spectrum of \(X\) is charged once. Positive trace pairing suffices for the two spectral variables. Taking \(\log h=\max(1,\sqrt W)\) gives (ED1). Removing the regularizing eigenvalues can only decrease the nonzero count. Vague convergence on bounded open intervals, followed by exhaustion of open sets and outer regularity, gives the asserted weak \(L^2\) density. Possible escape to infinity is correctly retained.
* For (ED11) one may also obtain the initial cutoff directly from (ED1), since the reached compression is a contraction. Its nonzero absolute eigenvalues above \(e^{-c_\eta R^2}\) have logarithms in one interval of length \(c_\eta R^2\), hence count \(O(e(1+\sqrt{c_\eta}R))\). Choosing \(c_\eta\) small and absorbing the \(2e\) zero modes gives the desired loss. The comparison with the full compression costs \(8(L+1)e\) on the tested complement, using two signed intervals and two cuts per component. The one-axis finite example has the stated order and limiting density.

## 2. Growing rational formulas in several freely chosen parameters

Retain the critical balls \(S_R\) of ED, \(N_R=|S_R|\asymp R^m\), \(m=3d+1\), \(D_R\ge cR^m\), \(e_R=O(R^{m-1})\), with bounded degree \(\Delta\). For \(k\ge2\) fix a compact set \(\mathcal K\subset(0,\infty)^k\). Require every \(\beta\in\mathcal K\) to have rationally independent coordinates. In addition, for
\[
                 \theta=(\beta_1/\beta_k,\ldots,\beta_{k-1}/\beta_k)
\]
require an unbounded sequence of positive integers \(q\) with
\[
          \|\theta-p/q\|_\infty\le C_\theta q^{-2}
                            \qquad(p\in\mathbb Z^{k-1}).       \tag{A}
\]
For \(k=2\) this is automatic by the ordinary pigeonhole argument for irrational numbers. In higher dimensions this is a genuine restriction. For example, simultaneous vectors of the form \((\xi,\ldots,\xi^{k-1})\) work if \(\xi=\sum_{j\ge1}10^{-j!}\). Indeed the rational truncations of denominator \(b=10^{j!}\) have error \(O(b^{-j-1})\), and their powers through \(k-1\) share denominator \(b^{k-1}\). No nonzero integer polynomial can vanish at \(\xi\), since its values at distinct truncations eventually have magnitude at least \(b^{-\deg P}\), contradicting the error estimate if \(P(\xi)=0\).

**Theorem EDP.** For each degree bound \(D_0\ge1\) there is \(c>0\) such that for all sufficiently large \(R\) and every tuple \(x=(x_1,\ldots,x_k)\) of nonzero reals with
\[
           \operatorname{dist}\left(
                 R^{-2}(-\log|x_1|,\ldots,-\log|x_k|),
                 \mathcal K\right)\le c ,
\]
at least \(cN_R\) rows of \(P_{S_R S_R}\) contain an entry admitting no expression \(A(x)/B(x)\) with integer polynomials of total degree \(\le D_0\), coefficient moduli \(\le\exp(cR^2)\), and \(B(x)\ne0\). The polynomials may vary with the ball, the parameters and the individual entries. One can also use symmetric counting coordinates throughout.

### 2.1. Choosing small pieces with reliable polynomial evaluations

Suppose otherwise. Along a subsequence the exceptional fraction tends to zero, the permitted log height is \(h_R=o(R^2)\), and the rate vector converges to \(\beta\in\mathcal K\). Write \(T_R=\beta_k R^2\) and \(\theta_0=(\beta_i/\beta_k)_{i<k}\). For any positive \(z\in\mathbb R^{k-1}\) define
\[
        v_z\left(\sum_\alpha c_\alpha X^\alpha\right)
                   =\min_{c_\alpha\ne0}(\alpha'\cdot z+\alpha_k),
                     \qquad \alpha'=(\alpha_i)_{i<k}.
\]
Set \(v_z(0)=+\infty\). This order adds under products since the two least-weight parts multiply to a nonzero polynomial, also at rational ties. It extends to \(\mathbb Q(X_1,\ldots,X_k)\) by subtraction and has the usual minimum inequality on sums.

For every fixed degree bound \(M\) and any fixed constant \(C_M\), uniformly over nonzero integer polynomials of degree at most \(M\) and height at most \(\exp(C_M(1+h_R))\),
\[
         f(x)\ne0,\qquad -T_R^{-1}\log|f(x)|
                                     =v_{\theta_0}(f)+o(1).     \tag{B}
\]
There are only finitely many possible monomials. Their limiting weights are distinct by rational independence. The smallest term in weight dominates in magnitude, because its nonzero integer coefficient has modulus at least one and all other coefficients have subexponential size on the scale \(T_R\).

Delete the exceptional vertices and then use the greedy ball deletion of [MAW §4](end_review_windows.md). For a chosen \(\epsilon>0\), at most another \(\epsilon N_R\) vertices are discarded, leaving mutually nonadjacent principal pieces of size at most \(M_\epsilon\), independent of \(R\). Repeated growth by \(1+\epsilon\) in an induced graph would exceed the original polynomial ball bound, giving the required bounded radius. We can and do pass to a diagonal subsequence with \(\epsilon\downarrow0\) slowly. For each fixed piece bound all polynomials from row clearing, cycle identities and minors below have bounded degree and log height \(O_{M_\epsilon}(1+h_R)\). Thus (B) holds for all of them, with the uniform error tending to zero, by choosing sufficiently late members one bound at a time. Also ensure \(M_\epsilon/T_R\to0\). No bound on the number of distinct polynomials is needed.

### 2.2. Rational grids by weighted elimination

For each retained piece of size \(b\) let \(A\) denote its symbolic probability matrix over \(\mathbb Q(X_1,\ldots,X_k)\), using zero expressions on zero entries. The matrix has a symbolic nonzero diagonal symmetrizer \(\pi\), so that
\[
                         \pi_i A_{ij}=\pi_j A_{ji}.             \tag{C}
\]
Indeed the two cycle products on each simple cycle agree at the actual parameter by reversibility. After clearing denominators their difference must vanish identically by (B). Path products of edge ratios therefore define \(\pi\) in each component, starting from weight one. For symmetric counting coordinates choose the same expression for the two directions and \(\pi_i=1\). We need no sign property away from the actual parameter.

Let \(Q\) be the product of all nonzero-entry denominators on this piece. For every pair of index sets \(I,J\) of the same size, \(M_{IJ}=Q\det A[I,J]\) is an integer polynomial of degree \(\le b\Delta D_0\), by row clearing. Write \(r\) for the rank of \(A\), also the actual rank by (B). For \(0\le j\le r\) write
\[
 \begin{split}
  P_j(z)&=\min_{|I|=|J|=j}\big(v_z(M_{IJ})+v_z(M_{JI})\big),\\
  L_j(z)&=P_j(z)-2v_z(Q).
 \end{split}                                                    \tag{D}
\]
These are finite since (C) gives simultaneous nonvanishing of opposite minors. Each \(P_j\) is concave and Lipschitz with constant \(O(b)\), and is \(O(b)\) on a fixed bounded neighborhood of \(\theta_0\). The same size and Lipschitz estimates hold for \(2v_z(Q)\), and \(L_0=0\).

We verify that \(L_j-L_{j-1}\) is nondecreasing in \(j\) at **every** \(z\). This is the point at which a general polygon of determinant coefficients could otherwise produce uncontrolled denominators in the grid. Put \(d_i=v_z(\pi_i)/2\). By (C), \(L_j/2\) is the minimum of the weighted minor orders
\[
                 v_z(\det A[I,J])+\sum_{i\in I}d_i
                                           -\sum_{j\in J}d_j.   \tag{E}
\]
Choose a nonzero pivot of smallest weighted entry order \(v_z(A_{ij})+d_i-d_j\). Clear its column and row by ordinary elimination, retaining the original weights on the surviving row and column indices. A row operation subtracting \(c\) times pivot row \(i_0\) from row \(i\) satisfies \(v_z(c)+d_i-d_{i_0}\ge0\). Thus it cannot decrease any minimum in (E), by expansion in the replaced row. The inverse operation has the same inequality, so all minima are preserved. The column argument uses the opposite weights. The remaining entries have weighted order at least that of the pivot. Iteration produces isolated pivots in nondecreasing order, with zeros elsewhere. Its minimum in (E) is the sum of the first \(j\) pivot orders, proving the assertion.

For real \(s>0\) form the potential
\[
                   F_A(s,z)=\min_{0\le j\le r}
                               \{P_j(z)+(r-j)s\}.              \tag{F}
\]
It is jointly concave and \(O(b)\)-Lipschitz on fixed bounded rectangles. By the monotonicity just proved,
\[
 F_A(s,z)=2v_z(Q)+
            \sum_{j=1}^r\min\{s,L_j(z)-L_{j-1}(z)\}.
\]
In particular for \(z=p/q\), every increment lies in \(q^{-1}\mathbb Z\) by (D). Thus \(F_A(s,p/q)\) is affine on each open interval between successive \(q^{-1}\)-grid points. All denominators are independent of piece size in this assertion.

### 2.3. Actual spectra and a limiting potential

Write \(\sigma_1\ge\cdots\ge\sigma_r>0\) for the actual nonzero absolute eigenvalues of this piece. They are at most one by reversibility and compression. The coefficients \(c_j=[y^j]\det(I+y A(x)^2)\) obey
\[
   \prod_{i\le j}\sigma_i^2\ \le c_j\le
       2^b\prod_{i\le j}\sigma_i^2,\qquad
   c_j=\sum_{|I|=|J|=j}
           \det A(x)[I,J]\det A(x)[J,I].
\]
The second formula is Cauchy–Binet and every summand is nonnegative by actual positive detailed balance. Equation (B) and the at most \(4^b\) summands give, uniformly across the pieces and \(j\),
\[
             \sum_{i\le j} -2T_R^{-1}\log\sigma_i
                                      =L_j(\theta_0)+o(1).
\]
In particular the nonzero log spectrum has first moment bounded by \(Cb\) on this scale. Put mass \(1/N_R\) at each of the retained nonzero logs \(-2T_R^{-1}\log\sigma_i\), summed across all pieces, to obtain \(\mu_R\). The first moment bound gives tightness. Normalize the sum of (F) across the pieces by \(N_R\). Pass to a subsequence on which \(\mu_R\) converges weakly to a finite measure \(\mu\) and the normalized potentials converge locally uniformly to a jointly concave Lipschitz function \(F\). This uses their uniform size and Lipschitz bounds. The rational grids persist. At \(\theta_0\) the limiting function is a constant plus \(\int\min(s,t)\,d\mu(t)\), by the partial-sum estimate and the minimum in (F). Hence
\[
                    -\partial_s^2 F(s,\theta_0)=\mu|_{(0,\infty)}.
\]

### 2.4. The grid test and ED

Use (A) to take \(z_i=p_i/q_i\to\theta_0\) with \(q_i\to\infty\) and \(h_i=\|z_i-\theta_0\|_2=O(q_i^{-2})\). Pass to a subsequence with unit directions tending to \(v\). The Lipschitz bound allows replacement of the direction by \(v\) at cost \(o(h_i)\). Concavity on this fixed ray gives a bounded one-sided derivative \(G(s)\) on each compact interval \(I\subset(0,\infty)\), and
\[
              \|F(\cdot,z_i)-F(\cdot,\theta_0)-h_iG\|_{L^1(I)}
                                                    =o(q_i^{-2})
\]
by dominated convergence. Replace \(G\) by its cell averages on the \(q_i\)-grid, with error \(o(1)\) in \(L^1\), using approximation by continuous functions. The resulting approximation to \(F(\cdot,\theta_0)\) is affine separately inside every cell. Use the same grid test as in EC2. Repeat a fixed nonnegative smooth bump supported inside \((0,1)\) on the whole cells in \(I\) by rescaling, taking zero elsewhere. Its second derivative is bounded by \(Cq_i^2\) and integrates to zero against each affine piece. Thus the integral of the repeated bump against \(\mu\) tends to zero. Against any \(L^1(I)\) density it tends to the bump average times the density integral, first for continuous functions and then by approximation. Positivity forces the absolutely continuous part of \(\mu\) to vanish on \(I\). Exhaustion gives singularity, also allowing an atom at zero.

On the other hand, padding deleted vertices by zeros changes the symmetric principal matrix by rank \(o(N_R)\). On the nonzero absolute spectrum outside any **fixed** finite union \(I\) of bounded open intervals in the rescaled log variable this costs \(o(N_R)\) counts, by the signed cuts of [EWA](end_windows.md). Equation (ED11) gives \(\mu_R(I^c)\ge c_0-C\sqrt{|I|}-o(1)\), since the unscaled total window length equals \(T_R|I|/2\). The complement is closed, giving the same lower bound on \(\mu(I^c)\). A compact null set carrying all but \(c_0/4\) of a singular finite measure can be covered by a finite open interval union with total length so small that this lower bound exceeds \(c_0/2\). This contradiction proves EDP. \(\square\)

The condition on the rate vectors cannot simply be deleted from this argument. Uniform noncancellation in (B) and the \(q^{-2}\) error used by the final grid test are separate inputs. The example in [XV](extended_values.md) illustrates the limitations of passing from spectral counts alone to arbitrary moving alphabets.
