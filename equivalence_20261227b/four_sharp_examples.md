# A four-dimensional point-embedding band with exact minimum three for four observations

Use the common mixed-time comparison of [FTS](five_mixed_four.md) with bounded probes and the entire discrete cutoff at every prescribed step.

## 1. The measured exponent

**Theorem FS3.** There is a smooth real analytic metric on a four-torus with a finite complete band embedding the torus, such that through four observations at any fixed positive spacing the minimum discrete dimension equals three for every finite time list of rational rank \(r\ge3\). The same minimum is obtained for every infinite time set contained in a compact interval of positive times, with a uniform jump bound. The example and band can be fixed before choosing the list.

In fact for every sufficiently large finite cutoff on this metric the distinct active pair energies through \(E\) number \(\asymp E^{3/2}\). The nonincreasing list \(w_j^*\) of the positive norms
\[
     w_\lambda=\left(\sum_{p,q}
                       \|\Pi_\lambda(f_p f_q)\|_2^2\right)^{1/2}
\]
for an orthonormal basis of the centered band satisfies
\[
                   c e^{-C j^{1/3}}\le w_j^*\le C e^{-c j^{1/3}}
                                \qquad(j\ge1).                  \tag{X1}
\]
This count is larger than the linear active count in [FMA](five_mixed_active.md). The proof uses [FTS](five_mixed_four.md), whose lower bound at \(n<r\) detects precisely the exponent in (X1).

## 2. Three analytic weighted factors

Use the even weighted cosine problem of [JW](five_joint_windows.md), with
\[
    L_l=-\partial_x^2-2l'(x)\partial_x,\qquad
    w_l(x)\,dx=\frac{e^{2l(x)}\,dx}{\int_0^\pi e^{2l(x)}dx}
\]
on \([0,\pi]\) with Neumann conditions, and its normalized eigenfunctions \(\phi_n\) in order from the constant. Write \(f=\phi_1\) and \(c_n=\int_0^\pi f^2\phi_n w_l\,dx\). We need just the uniform directional estimate (J8), valid for all sufficiently large \(n\) in a fixed small \(C^{12}\) neighborhood of zero:
\[
                           \partial_{\cos(nx)} c_n\ge c n^{-2}.
\]
In particular we can choose a *real analytic* even periodic \(l\) in that neighborhood with
\[
                           |c_n|\ge e^{-2n}
                                    \quad(n\text{ sufficiently large}).
                                                                  \tag{X2}
\]
Indeed let \(l=\sum_{n\ge n_0}\xi_n\cos(nx)\) with independent real \(\xi_n\) uniform on \([-\epsilon e^{-n},\epsilon e^{-n}]\). The series is analytic on each strip of width less than one and stays in the fixed \(C^{12}\) neighborhood for small \(\epsilon\). Conditioning on every variable except \(\xi_n\), monotonicity and the derivative bound give probability at most \(C\epsilon^{-1}n^2 e^{-n}\) for \(|c_n|<e^{-2n}\). This is summable. Borel–Cantelli proves (X2) for almost every choice, so we may fix three such functions \(l_i\). The low coefficients need no condition.

Use on a four-torus of angular period \(2\pi\) the smooth metric
\[
                  \sum_{i=1}^3 a_i^{-1}\,dx_i^2+
                          e^{4l(x)}\,dy^2,\qquad
                       l(x)=\sum_{i=1}^3 l_i(x_i) .              \tag{X3}
\]
Here \(a_i\in[1,2]\) are chosen to avoid the countable proper hyperplanes on which two distinct sums \(\sum_i a_i\mu^{(i)}_{n_i}\) agree. The eigenvalues \(\mu^{(i)}_n\) in each even factor are simple. On the sector independent of \(y\) and even in each \(x_i\), the probability measure is the product of the normalized weighted measures, after even restriction. The Laplacian is \(\sum_i a_i L_{l_i}\). This sector reduces the full heat. In particular \(F=\prod_i f_i\) is a normalized eigenfunction, with square coefficients \(\prod_i c^{(i)}_{n_i}\). For \(K\le n_i\le2K\), all sufficiently large integer \(K\), their absolute values are at least \(e^{-12K}\), and these \(K^3\) or more energies are distinct and at most \(C K^2\), using \(\mu_n=n^2+O(1)\).

Choose any finite cutoff containing \(F\), using an observed eigenbasis containing that vector. Coincidences with other sectors cannot decrease the norm of the full spectral projection of \(F^2\). Thus the active energy count has lower bound \(c E^{3/2}\) and the lower bound in (X1) follows by taking \(K=\lceil j^{1/3}\rceil\) and adjusting constants. A sufficiently large finite cutoff can also embed the full torus. For instance project each of its usual eight sine and cosine coordinate functions onto this cutoff, with \(C^1\) error tending to zero by smooth spectral convergence. All sufficiently small \(C^1\) perturbations of a compact embedding are embeddings, by local coordinate injectivity and uniform separation away from the diagonal.

## 3. The upper tail even for a full embedding cutoff

Fourier decomposition in the circle \(y\) is invariant. At frequency \(m\in\mathbb Z\), multiplication by \(e^l\), with the harmless volume normalizer, changes the Laplacian to
\[
   H_m=-\sum_{i=1}^3 a_i\partial_{x_i}^2+W_m(x),\qquad
   W_m(x)=\sum_{i=1}^3 a_i(l_i''+(l_i')^2)+m^2 e^{-4l(x)}.
\]
Its eigenvalue count through \(E\) is \(O_m((1+E)^{3/2})\) by a bounded perturbation of the three-dimensional constant-coefficient operator. The energy in the original weighted space at frequency \(m\) is at least \(m^2\min e^{-4l}\). Therefore any fixed low band uses just finitely many \(m\)'s. Its products also use finitely many, proving the upper count \(O((1+E)^{3/2})\) on the full active spectrum.

For completeness one can prove the required analytic tail directly. For each of these finitely many frequencies \(W_m\) has absolutely summable Fourier coefficients with some positive exponential weight, since the original functions are analytic on a common complex strip. Let \(u\) be an eigenfunction of \(H_m\) at fixed energy \(\lambda\), and put \(D(k)=\sum a_i k_i^2\). For small fixed \(b>0\) define \(M_N(k)=e^{b\min(N,|k|)}\). The equation in Fourier coordinates is
\[
                  (D(k)-\lambda)\widehat u(k)
                             =-(\widehat W_m*\widehat u)(k).
\]
Since \(M_N(k)\le M_N(k-h)e^{b|h|}\), the weighted convolution has \(\ell^2\) norm at most \(C_b\|M_N\widehat u\|_2\) with \(C_b\) independent of \(N\). Above a fixed threshold \(|k|>k_0\) the denominator is larger than \(2 C_b\). The high weighted norm is then at most half the full one, proving a uniform bound on \(\|M_N\widehat u\|_2\). Passing to the limit gives absolutely summable coefficients with any slightly smaller exponent.

After returning to the original measure, taking products and conjugating back, the resulting finite list of coefficient functions \(v\) has finite norm
\[
                     \|v\|_s=\sum_{k} e^{s|k|}|\widehat v(k)|
\]
for some common \(s>0\). This norm is submultiplicative. For \(0\le s'<s''\le s\), the operator \(H_m\) has norm at most \(C(s''-s')^{-2}\) from the \(s''\)-norm to the \(s'\)-norm by the Fourier multipliers of its constant part and the bounded \(s\)-norm of \(W_m\). Taking \(p\) steps of equal size \(s/p\) therefore gives
\[
                        \|H_m^p v\|_2\le (C' p^2)^p\|v\|_s,
\]
where the norm on the left is the ordinary Hilbert norm. Projection at energy \(\lambda>0\) and division by \(\lambda^p\) give \(C e^{-c\sqrt\lambda}\) by choosing \(p=\lfloor c_0\sqrt\lambda\rfloor\) for \(c_0>0\) sufficiently small. Summing the fixed finite lists proves \(w_\lambda\le C e^{-c\sqrt\lambda}\). Combining this with the active count gives the upper bound in (X1).

By FTS the upper tail realizes every compact interval of positive times simultaneously in three discrete coordinates. Conversely for any finite rank-\(r\) list with \(r\ge3\), a two-dimensional realization would require \(w_j^*\le C e^{-c\sqrt j}\), contradicting the lower bound in (X1). The same necessity applies to infinitely many distinct times under a common jump bound. A line is excluded as well. This proves FS3. \(\square\)

The analytic weights here are chosen for (X2). They need not have the high packet property (J2), and this argument gives no generic statement for all four-dimensional metrics.
