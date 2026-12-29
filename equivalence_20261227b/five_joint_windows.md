# Growing input spaces detected in high windows of a weighted circle

## 1. Even sector and data

Work on the even functions on the circle of length \(2\pi\), or equivalently on \([0,\pi]\) with Neumann conditions. For a smooth real even periodic function \(l\), write
\[
  w_l=e^{2l}/\int_0^\pi e^{2l}dx,\qquad
   L_l u=-u''-2l'u',\qquad
   L_l\phi_n=\mu_n\phi_n,\qquad
   f=\phi_1,\qquad c_n=\int_0^\pi f^2\phi_n w_l\,dx .
\]
The eigenfunctions are real and normalized, with positive value at zero, \(\phi_0=1\). Each Neumann eigenvalue is simple since initial value and Neumann derivative specify a solution. In what follows \(\Pi_S\) is orthogonal projection onto indices in \(S\).

For large integers \(N\), take
\[
 R=\lceil(\log N)^3\rceil,\quad m_N=\lfloor N^{1/16}\rfloor,\quad
 h_N=\lfloor N^{1/4}\rfloor,\quad
 M_j=N+j\lfloor N^{1/2}\rfloor,\quad
 I_j=\{k\ge0:|k-M_j|\le h_N\}\quad(1\le j\le m_N).
                                                               \tag{J1}
\]
Write \(V_R=\operatorname{span}\{\phi_n:1\le n\le R\}\).

**Lemma JW.** There are three fixed smooth weights \(l_1,l_2,l_3\), in fact a residual set in a suitable nonempty open set, with all \(c_n\ne0\) for each weight, and an unbounded sequence of \(N\) on which the following hold simultaneously.

1. Every coefficient \(c_n\) of each weight for \(0\le n\le R\) satisfies \(|c_n|>e^{-\sqrt R}\).
2. For the first weight the maps \(T_j=\Pi_{I_j}M_f|_{V_R}\) have
\[
        \sigma_{\min}(T_j)>e^{-(\log N)^2},\qquad
        \|T_j\|<e^{\sqrt{\log N}}\,\sigma_{\min}(T_j)
                                  \qquad(1\le j\le m_N).         \tag{J2}
\]
All the windows and the input size here belong to the same value of \(N\).

The argument uses two perturbations at different frequencies. First one ensures lower bounds for all the finitely many low coefficients, then one imprints a high-frequency copy of the derivative of every low vector simultaneously. The perturbation sequence proves density of these conditions. The resulting weights are fixed.

## 2. Elementary estimates and simultaneous low coefficients

Multiplication by \(\sqrt{w_l}\) changes \(L_l\) into
\[
                   -\partial_x^2+l''+(l')^2
\]
in ordinary Lebesgue norm with the same Neumann condition. We use small \(C^k\) neighborhoods of zero for a fixed sufficiently large \(k\), say \(k=12\). Uniformly there, \(\mu_n=n^2+O(1)\), the excited gaps from \(\mu_n\) are bounded below by \(c(1+n)\), and for \(n\ge1\)
\[
         \phi_n(x)=\sqrt{2/\pi}\,w_l(x)^{-1/2}\cos(nx)+O(1/n)
                           \quad\text{uniformly in }x .         \tag{J3}
\]
Indeed the eigenvalue estimate is the variational bound for a bounded potential. Shrink its sup norm to secure gaps even at low indices. The solution with initial value one and zero derivative for the conjugated operator satisfies
\[
 u(x)=\cos(\sqrt{\mu_n}x)+\int_0^x
       \frac{\sin(\sqrt{\mu_n}(x-y))}{\sqrt{\mu_n}}\,
                               (l''+(l')^2)(y)u(y)\,dy .
\]
Gronwall's bound and normalization prove (J3), and differentiation gives \(\|\phi_n'\|_\infty=O(1+n)\). Higher derivatives of any fixed order are bounded by a polynomial in \(1+n\) and the necessary derivative norms of \(l\), by the differential equation. The first eigenfunction \(f\) stays close to \(\sqrt2\cos x\) in \(C^2\). We choose the neighborhood so \(f'\) has no interior zeros and obeys \(|f'(x)|\ge c\min(x,\pi-x)\). Its unique zero of \(f\) is simple, with the corresponding uniform distance lower bound.

Dots denote differentiation in \(l\) along a smooth even function \(h\). At a fixed eigenvector the equations in function coordinates give
\[
   (L_l-\mu_n)\dot\phi_n=2h'\phi_n'+\dot\mu_n\phi_n,\qquad
   \langle\phi_n,\dot\phi_n\rangle
                     =-\langle h-\mathbb E_l h,\phi_n^2\rangle.  \tag{J4}
\]
The expectation and inner products use \(w_l\). They follow from differentiating the operator and normalization. The mass and energy Rayleigh forms give \(|\dot\mu_n|\le C\mu_n\|h\|_\infty\), uniformly. Smooth dependence here follows also from the isolated eigenprojection of the conjugated operator. We record two consequences.

For an oscillatory \(h=\sum_{a=1}^m\cos(k_a x)\) with \(k_a\asymp N\), and an input \(\phi_n\) with \(0\le n\le R\) as in (J1),
\[
         |\dot\mu_n|+\|\dot\phi_n\|_2+
                  \|\dot\phi_n'+2h\phi_n'\|_\infty
                              \le C m(1+R)^C/N .                 \tag{J5}
\]
All exponents in polynomial bounds here are fixed. To verify this, the derivative of the Rayleigh quotient is
\(2\int h((\phi_n')^2-\mu_n\phi_n^2)w_l\,dx\), of the indicated order by integration by parts against each cosine. The normalization term of (J4) is bounded similarly. For any Neumann test \(v\in H^2\),
\[
  \int h'\phi_n' v w_l\,dx
        =-\int h\,(\phi_n' v w_l)'\,dx .
\]
There is no boundary term. Integrating again against the cosines gives a bound \(C m(1+R)^C\|v\|_{H^2}/N\). The reduced resolvent of \(L_l-\mu_n\) maps the unit ball of the perpendicular \(L^2\) space into an \(H^2\) ball of polynomial radius in \(R\), by the spectral gap and the differential equation. Duality in (J4) gives the asserted \(L^2\) estimate. Finally
\[
      (w_l(\dot\phi_n'+2h\phi_n'))'
               =-w_l(\mu_n\dot\phi_n+\dot\mu_n\phi_n+2\mu_n h\phi_n).
\]
Integrate from the Neumann endpoint. An integral of the last oscillatory term to any point is \(O(m(1+R)^C/N)\) by one integration by parts, proving (J5).

For \(k\asymp N\), the gap and (J4) give \(\|\dot\phi_k\|_2\le C m N\). For a low test \(G\) with \(H^2\) norm at most polynomial in \(R\), even and Neumann, one consequently has
\[
 \langle G,\dot\phi_k\rangle+
          2\langle (h-\mathbb E_l h) G,\phi_k\rangle
                                 =O(m(1+R)^C/N).                 \tag{J6}
\]
Indeed (J4) paired with \(G\) gives
\[
  \mu_k\langle G,\dot\phi_k\rangle
          =\langle L_lG,\dot\phi_k\rangle
             -2\langle G,h'\phi_k'\rangle-\dot\mu_k\langle G,\phi_k\rangle .
\]
In the middle term use
\(\langle G,h'\phi_k'\rangle
 =\mu_k\langle hG,\phi_k\rangle-\langle hG',\phi_k'\rangle\).
The two appearances of \(hG\) cancel. Bound \(\langle G,\phi_k\rangle\) by \(\mu_k^{-1}\|L_lG\|\), and use the stated estimates to prove (J6).

For \(n\le R\), set \(T_{kn}=\langle f\phi_n,\phi_k\rangle\). The product rule gives
\[
    (\mu_k-\mu_1-\mu_n)T_{kn}=-2\langle f'\phi_n',\phi_k\rangle .
\]
Differentiate and apply (J5)–(J6) with \(G=f'\phi_n'\), which is even and Neumann. The resulting leading term and error are
\[
          \dot T_{kn}=\frac{8}{\mu_k-\mu_1-\mu_n}
                         \langle h f'\phi_n',\phi_k\rangle
                              +O(m(1+R)^C/N^3).                 \tag{J7}
\]
In estimating the derivative of the denominator use \(T_{kn}=O((1+R)^C N^{-4})\), by the same product identity and the \(H^2\) bound on \(G\). The positive sign and factor eight arise from the variation of both differentiated low factors, each contributing \(-2h\) times itself.

In particular at \(n=1\), with \(h=\cos(kx)\) and \(N=k\), we have
\[
                 \partial_{\cos(kx)} c_k\ \ge c/k^2             \tag{J8}
\]
for all sufficiently large \(k\), uniformly in the chosen neighborhood. By (J3) the scalar in (J7) tends uniformly to \(\sqrt{2/\pi}\int\sqrt{w_l}(f')^2\,dx/2>0\). All low factors here are fixed-order and uniformly bounded. For the finitely many smaller indices we may impose \(c_n\ne0\) by passing to a smaller nonempty open set. At the flat weight \(c_0=1,\ c_2=1/\sqrt2\) and for \(n\ge1,\ n\ne2\) the directional derivative in \(h=\cos((n+2)x)\) is
\[
                   \partial_h c_n=\frac{2\sqrt2}{n(2-n)} .
\]
For verification, in the normalized cosine basis the component of \(\dot f\) at \(n+1\) is \(1/n\), that of \(\dot\phi_n\) at 2 is \(n/(2-n)\), and the derivative of the weight contributes \(1/\sqrt2\). The only nonzero terms give \(\sqrt2/n+n/(\sqrt2(2-n))+1/\sqrt2\). These formulas follow by (J4) and the product of two sines. A single direction outside finitely many derivative kernels and a small step suffice.

Given any smooth neighborhood inside this open set, fix an integer \(M\) large enough for all its finitely many seminorms. For each component \(l_i\), perturb by a sum of cosines of frequencies \(k_0\le k\le R\) with independent coefficients in \([-R^{-M},R^{-M}]\), where \(k_0\) is the threshold in (J8). All perturbations stay in the neighborhood for large \(R\). With all other coefficients fixed, (J8) bounds the relative length giving \(|c_k|\le R^{-M-5}\) by \(C k^2 R^{-5}\). Summing over the three lists gives less than one. Thus the perturbations can be chosen to give every required low coefficient a lower bound \(R^{-M-5}\), including the finitely many indices already nonzero for large \(R\). At any fixed derivative order these new background weights have norm bounded by a fixed power of \(1+R\). The constants for (J3)–(J8) only used the uniform neighborhood of low derivative orders.

## 3. Many high windows for the same input space

Use the first of the three new background weights and perturb it once more, along
\[
                     h=\sum_{j=1}^{m_N}\cos(M_j x).
\]
As in (J7), all low indices in the estimate satisfy \(n\le R\). Uniformly for \(k\in I_j\), writing \(a=k-M_j\), (J3) and product-to-sum give
\[
   \langle h f'\phi_n',\phi_k\rangle
       =\frac{\sqrt{2/\pi}}2
                    \int_0^\pi \sqrt{w_l} f'\phi_n'\cos(ax)\,dx
            + O\big(m_N(1+R)^C/N\big).                           \tag{J9}
\]
In fact every other carrier has difference frequency at least \(c\sqrt N\) and every sum frequency is at least \(cN\). Two integrations by parts use bounded polynomial \(H^2\) norms of the even low functions, with no boundary terms after periodic extension. The uniform \(O(1/k)\) error in (J3) has the same bound.

For unit \(v\in V_R\) the \(L^2(dx)\) norm of \(\sqrt{w_l} f' v'\) lies between \(C^{-1}(1+R)^{-C}\) and \(C(1+R)^C\). Indeed the energy gives \(\|v'\|_{2,w_l}\ge\sqrt{\mu_1}\), and the low eigenfunction estimates give a polynomial sup bound for \(v'\). Removing endpoint intervals of sufficiently small inverse polynomial length leaves at least half the squared derivative norm. On the remaining region \(|f'|\) is bounded below by a positive multiple of that length. The high cosine tail above \(h_N\) of this function has norm at most \(C(1+R)^C/h_N\) by the \(H^1\) bound. Ordinary Fourier orthogonality now gives the same two polynomial bounds for its vector of cosine coefficients at \(|a|\le h_N\). Repetition at \(\pm a\) affects only fixed factors.

In (J7) and (J9) one may replace \((\mu_k-\mu_1-\mu_n)^{-1}\) by \(k^{-2}\) with entrywise error \(O(m_N(1+R)^C/N^4)\). The total error matrix in this replacement and (J7)–(J9) has operator norm at most
\[
                 C\sqrt{R(2h_N+1)}\,m_N(1+R)^C/N^3
                                  =o\big(N^{-2}(1+R)^{-A}\big)
\]
for every fixed \(A\), since \(R=O((\log N)^3)\). Multiplication by \(k^{-2}\) on the output has condition number bounded by a fixed constant on the window. It follows that the derivative matrix of \((T_{kn})_{k\in I_j,\ 1\le n\le R}\) has all its singular values between
\[
                 C^{-1} N^{-2}(1+R)^{-C}
                         \quad\text{and}\quad C N^{-2}(1+R)^C .
                                                                  \tag{J10}
\]

We justify use of this first derivative with the growing background list. Perturb \(l\) to \(l+\epsilon h\) with \(\epsilon=N^{-D}\) for a sufficiently large fixed integer \(D\), depending also on the neighborhood. On \(|s|\le\epsilon\), the first and second derivatives in \(s\) of the conjugated potential for \(l+s h\) are bounded in sup norm by \(C N^4\), for large \(D\). Indeed \(\|h\|_{C^a}\le C_a m_N(2N)^a\), and the unperturbed \(C^2\) norm is uniformly bounded. The gaps stay bounded below by a positive constant. Differentiating the normalized real eigenfunction equations in the conjugated space gives uniform \(L^2\) bounds \(O(N^4)\) for first derivatives and \(O(N^8)\) for second derivatives, by the reduced resolvent on the perpendicular space and the differentiated normalization. For eigenfunctions with \(k\le 2N\) the differential equation bounds their sup norms by \(O(N^2)\). In a twice-differentiated triple integral one can use an undifferentiated eigenfunction in sup norm and the other two in \(L^2\), also differentiating the smooth normalization and \(w_l^{-1/2}\) if needed. Thus \(C N^{14}\), for example, bounds all second derivatives of the entries. Taking \(D>20\) and larger than the neighborhood orders plus 3 makes the matrix Taylor remainders \(o(\epsilon N^{-2}(1+R)^{-A})\) for every fixed \(A\). It also changes the low coefficients by \(o(R^{-M-5})\).

At the unperturbed background the same high entries have norm smaller than any fixed inverse power of \(N\) up to powers of \(R\). Indeed the background has polynomial bounds in \(R\) on all fixed derivative norms, and repeated application of \(L_l\) to \(f\phi_n\) and division by powers of \(\mu_k\) gives this assertion. Choose the derivative order after fixing \(D\). Consequently the new window matrices have singular values between \(\epsilon N^{-2}\) times two reciprocal polynomial bounds in \(1+R\), uniformly in \(j\). This implies (J2), together with the low coefficient lower bounds of part 1.

For each threshold \(N_0\), take the union of these strict finite tests over \(N>N_0\). It is open by simple-eigenpair continuity, and dense by the construction. Countable intersection proves JW. \(\square\)

## 4. Products of the three weights

In their tensor product write \(F=f_1 f_2 f_3\), \(\Phi_{\bf n}=\bigotimes_i\phi^{(i)}_{n_i}\). For \(N\) in JW set
\[
 \mathcal V_R=\operatorname{span}
       \{\Phi_{\bf n}:1\le n_1\le R,\ 0\le n_2,n_3\le R\},\qquad
 \mathcal W_{j,N}=\operatorname{span}
       \{\Phi_{\bf n}: n_1\in I_j,\ 0\le n_2,n_3\le R^2\}.
\]
Let \(J_j:\mathcal V_R\to\mathcal W_{j,N}\) be multiplication by \(F\) followed by orthogonal projection. For sufficiently large \(N\) in the sequence,
\[
           \sigma_{\min}(J_j)>e^{-2(\log N)^2},\qquad
           \|J_j\|\le e^{2\sqrt{\log N}}\sigma_{\min}(J_j).       \tag{J11}
\]
To see this, for each of factors 2 and 3, multiplication by its \(f_i\) has least singular value at least \(c R^{-C}\) on its first \(R+1\) modes by the same small-neighborhood removal around the unique simple zero, using a polynomial sup bound on unit inputs. This remains so after projecting the output to the first \(R^2+1\) modes. For example, a unit vector \(v\) in the input space has \(\|v\|_{H^{2a}}\le C_a(1+R)^{2a}\) for fixed \(a\) by spectral calculus and the fixed elliptic estimate. The output tail above \(R^2\) therefore has norm \(O_a(R^{-2a})\) by applying \(L_{l_i}^a\) to \(f_i v\). Choose \(a\) large. The operator norm is bounded by \(\|f_i\|_\infty\). The product singular value bounds follow by taking tensor products with (J2). Inputs with \(n_1=0\), irrespective of their other indices, have zero image under multiplication and projection onto \(\mathcal W_{j,N}\), since \(f_1\) itself is the first eigenfunction.
