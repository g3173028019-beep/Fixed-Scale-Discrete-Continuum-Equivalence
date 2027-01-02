# Scalar filters and the full spectrum of prediction across a cut

For **every** finite trigonometric alphabet on a flat torus, the
strict past–future operator counts
\[
           \frac{V}{|\mathfrak G|}
                  \left(\frac{u}{2\tau}\right)^{k/3}(1+o(1))
\]
eigenvalues above \(e^{-u}\). Here \(k\) is the effective
frequency rank, \(V\) is the action volume of [PC](predict.md),
and \(\mathfrak G\) is the common group of mark-preserving affine
isometries on the effective torus. One binary readout suffices.
The two missing steps for scalar marks are the bounded extra
waiting cost per block in §8 and the exact crossing of resonant
walls in §12. The theorem is HU in §13. The simple-spectrum
argument in §11 includes the shared polygonal routing details.

* §§1–7 treat a one-dimensional scalar factor. For a binary round
  height the cubic, quadratic and linear terms of the log
  eigenvalues identify time, sphere dimension and channel strength.
  Section 2 also proves eventual exact realization of the optimal
  spectral truncation by positive identical-factor mixtures for
  general closed heat experiments.
* §§8–14 prove the scalar product and torus laws, including the
  joint dependence on observation length and precision.
* §§15–16 recover every heat scale and sphere dimension in a
  single observed sum of heights, allowing arbitrary coincidences.
  They use unmarked spectral lists at distinct omissions and the
  asymptotic length-precision profile.
* §§17–21 give two different trace inverses. With unmodified
  binary observations, one trace per mirrored schedule and
  omission determines the entire sign law up to common sign
  reversal on the finite homogeneous bands in §20. Section 21
  also identifies the slope distribution and merged law for
  unknown finite affine channels, including asymmetric slopes
  of zero skewness. With known
  position-dependent binary recoding controls, §19 needs only
  one fixed central omission and works for arbitrary nonconstant
  finite-alphabet heat observations. The inverse results use
  exact data and make no numerical conditioning assertion.

## The one-coordinate model

Consider an observable scalar \(y\in[-1,1]\) with marginal
probability \(\mu\) of infinite support. Suppose the one-tick
transition on this coordinate is a symmetric Markov kernel
\(K\) with density bounded above and below by strictly positive
constants relative to \(\mu\). Assume its orthonormal polynomial
basis \(e_j\), with \(e_0=1\) and positive leading coefficients,
diagonalizes the transition,
\[
   K e_j=k_j e_j,\qquad k_j=e^{-E_j},\qquad
             0=E_0<E_1<E_2<\cdots,\quad E_j\to\infty .
\]
All costs include the tick. The coordinate can also be an invariant
factor of a larger experiment. Multiplication by the scalar has the
Jacobi form
\[
      y e_j=a_j e_{j+1}+b_j e_j+a_{j-1}e_{j-1},
           \qquad a_j>0,\qquad |a_j|,|b_j|\le1,
\]
omitting the last term at zero. Write \(A_n=\prod_{j=0}^{n-1}a_j\)
and \(A_0=1\). The observation alphabet consists of real
polynomials \(f_i(y)\ge0\) summing to one, each with positive
integral. Put \(p=\max_i\deg f_i\ge1\). In particular the
observations can be binary and zeros in a likelihood are allowed.

Follow [PC](predict.md), omitting time zero and taking the two
strict halves in outward order. Their common law is \(\nu\)
and the joint density operator on \(L^2(\nu)\) is \(D=B^*B\),
where \(B\) is conditional expectation given the hidden
coordinate at time zero. Write \(\lambda_j\) for its positive
eigenvalues **starting at \(j=0\)** and retaining multiplicity.
In particular \(\lambda_0=1\).

## 1. A staircase formula with arbitrary scalar polynomial filters

Make an undirected graph on \(0,1,\ldots\) by joining \(l,n\)
when some \(\langle e_l,f_i e_n\rangle\ne0\). Let
\(n_0=0<n_1<\cdots\) enumerate the component of zero. Define
\[
            C_n=\sum_{\substack{j\ge0\\ n-jp>0}} E_{n-jp},
                  \qquad d_n=A_n e^{-C_n}.
\]
The sum takes every \(p\)-th energy backwards from the target.

**Theorem HS.** For all the above filters,
\[
                 \boxed{\ \log\lambda_j
                    =-2 C_{n_j}+2\log A_{n_j}+O(1+n_j).\ }      \tag{HS1}
\]
This holds without any separation of the coefficients of the
polynomial letters into independent observations. The graph
component consists of exactly \(r\) residue classes modulo \(p\),
where \(1\le r\le p\). Thus if \(E_n\sim\tau n^\alpha\)
with \(\tau,\alpha>0\), and \(-\log A_n=o(n^{1+\alpha})\),
\[
       \#\{j:\lambda_j\ge e^{-u}\}
          \sim \frac r p
                  \left(\frac{p(1+\alpha)u}{2\tau}\right)^{1/(1+\alpha)}.
                                                                  \tag{HS2}
\]
The same count holds for the minimum rank in uniform error,
total variation by signed product measures, and positive
mixtures with identical conditional factors and the exact
marginals. All these errors use the original two-sided cut.

### A bounded history likelihood

Let \(u_s(y)\) be the density of the present coordinate given
the strict right half \(s\). For a cylinder \(w\) define
\[
 u_w=\frac{K f_{w_1}K f_{w_2}\cdots K f_{w_m}1}{\nu[w]},
                  \qquad u_{\varnothing}=1,
\]
with each \(f_i\) acting by multiplication. The same calculation
as PC gives the endpoint bounds \(0<c\le u_w\le C\).
The normalized columns converge uniformly on histories to
\(u_s\) with geometric variation in the initial digits. Indeed for
positive \(g,h\) the ratio \(K(f_i g)/K(f_i h)\) is a weighted
average of \(g/h\) under probability rows dominating a common
positive multiple of \(f_i h\,d\mu/\int f_i h\,d\mu\). Thus its
oscillation contracts by a fixed factor, even when \(f_i\) has
zeros. Iterate without intermediate normalization and use the
bounded initial ratios to pass to normalized densities.
Consequently, with \(t\) a continuation,
\[
  u_{it}=\frac{K(f_i u_t)}{\pi_i(t)},\qquad
  \pi_i(t)=\langle f_i,u_t\rangle,\qquad
  \int H(s)\,d\nu(s)=\int\sum_i\pi_i(t)H(it)\,d\nu(t).          \tag{HS3}
\]
The \(\pi_i\) are uniformly positive with geometric variations.
For \(\beta_j=B^*e_j=\langle e_j,u_s\rangle\),
\(\beta_0=1\), and the conditional expectation on the first
\(m\) signs or letters vanishes if \(j>mp\), since the finite
column has polynomial degree at most \(mp\).

### The upper estimate by banded propagation

For \(n\ge1\) let \(P_{\ge n}\) be projection onto degrees
at least \(n\). Set \(S_n=\sup_s\|P_{\ge n}u_s\|_2\),
including \(S_0\). For \(i<n\), the part of \(f_l e_i\)
of degree at least \(n\) has norm at most \(C A_n/A_i\),
and vanishes for \(i<n-p\). This follows by expanding the
polynomial in powers of the tridiagonal Jacobi matrix. Every
contributing path must cross each of the edges from \(i\) to
\(n\), and the remaining factors have absolute value at most one.
The same bound, with a fixed constant, holds for any polynomial
of bounded coefficients and degree at most \(p\).

Equation (HS3) therefore gives
\[
     S_n\le C k_n\left(S_n+
              \sum_{i=\max(0,n-p)}^{n-1}(A_n/A_i) S_i\right).
\]
Absorb the first term for all sufficiently large \(n\).
The staircase costs are nondecreasing, and
\(C_n=E_n+C_{\max(0,n-p)}\). Hence
\[
                     S_n\le C_0 C_1^n d_n                      \tag{HS4}
\]
by induction, using \(k_n\to0\) and the fixed bandwidth.
For later use the same bound, with new constants, holds for
the Lipschitz seminorm of \(s\mapsto P_{\ge n}u_s\) in any
symbolic metric \(\xi^{|s\wedge t|}\) with \(\xi<1\) chosen
larger than the geometric variation rate from (HS3). For
different leading symbols use \(2S_n\). For the same leading
symbol, subtraction of (HS3) costs \(C S_n\) from the changed
denominator and at most \(C k_n/\xi\) times the previous
parentheses using the respective seminorms. Absorb and induct
again.

### The dual test with the same cost

The highest degree term of any letter of degree \(p\) gives
\[
       \langle e_{i+p}, f_l e_i\rangle
                       =c_l A_{i+p}/A_i,\qquad c_l\ne0.
\]
All residue chains are therefore connected individually.
No column has a component outside the graph component of zero.
Conversely every degree in that component can be prepared
exactly by a finite linear combination of columns. Indeed,
if \(B g=e_i\) for a bounded cylinder statistic \(g\),
prepending the test selecting \(l\) produces \(K(f_l e_i)\).
Prepending ignored letters gives arbitrary nonnegative powers
of \(K\) on this vector. Interpolate on the finitely many
distinct \(k_j\)'s of its support to isolate any one nonzero
component. Starting at the constant proves the assertion by
graph paths. In particular all the finitely many initial degrees
needed below can be prepared with some fixed cost.

For large \(n\) in the component, take \(i=n-p\) and a fixed
letter of degree \(p\). Subtract from \(K(f_l e_i)\) the
prepared lower components and divide by \(k_n c_l A_n/A_i\).
If \(G_j\) denotes the supremum cost of the constructed test
for \(e_j\), this gives
\[
        G_n\le
         \frac{C A_i}{k_n A_n}
           \left(G_i+\sum_{\substack{j<n\\ |j-i|\le p}}
                            k_j|\langle e_j,f_l e_i\rangle|G_j\right)
\]
with unreachable terms omitted. For \(j\le i\) use \(A_i/A_j\le1\)
and \(C_j\le C_i\). For \(i<j<n\), use the ascending path
bound \(C A_j/A_i\) and
\(C_j-E_j=C_{\max(0,j-p)}\le C_i\).
Multiplication by \(d_n\) thus bounds the new normalized
cost by a fixed multiple of the sum of the preceding \(2p\)
normalized costs. Consequently there are bounded cylinder tests
\(g_n\) with
\[
             B g_n=e_n,\qquad
             \|g_n\|_\infty\le C_0 C_1^n/d_n,\qquad
             |g_n|_{\rm depth}\le n+C_2.                        \tag{HS5}
\]
Here depth means the number of observed positions needed, and
the induction increases it by at most one beyond the largest
earlier depth. The constants absorb any ill-conditioned but
fixed seed interpolation. There is no repeated interpolation
on the small high-energy eigenvalue gaps.

### Rank at one cut

For the first \(j+1\) reached coordinates the dual tests (HS5)
give the identity matrix when paired through \(D\). The norm
of the synthesis map on these tests is at most
\(\sqrt{j+1}\, C_0 C_1^{n_j}/d_{n_j}\).
Minimax gives the resulting lower bound on \(\lambda_j\).
The upper bound follows by truncating the expansion
\(D=\sum_i\beta_i\otimes\beta_i\) just before degree \(n_j\).
The omitted positive trace is at most \(S_{n_j}^2\) by (HS4).
This proves (HS1). The uniform kernel error has the same bound
by Cauchy–Schwarz. For arbitrary signed product measures with
fewer than \(j+1\) terms, an error smaller than
\(d_{n_j}^2/(2(j+1)C_0^2 C_1^{2n_j})\) in total variation
would leave the test matrix nonsingular by the supremum bounds.
This proves the corresponding lower estimate.

Finally \(n_j=pj/r+O(1)\), and
\(C_n\sim \tau n^{1+\alpha}/(p(1+\alpha))\) under the hypotheses
of (HS2). Inverting proves (HS2) for the signed problems.
The next section gives the nonnegative conclusion and an exact
stronger result.

## 2. Optimal spectral truncation is a probability mixture

**Theorem HC.** For every sufficiently large \(m\), the spectral
truncation retaining the first \(m\) positive eigenvalues of
\(D\) is exactly a mixture with \(m\) terms of the form
\[
             \sum_{\ell=1}^m w_\ell h_\ell(s)h_\ell(t),
       \qquad \sum_\ell w_\ell=1,\quad w_\ell>0,\quad
       \int h_\ell\,d\nu=1,\quad \sum_\ell w_\ell h_\ell=1 .
                                                                  \tag{HS6}
\]
All densities are bounded below by a fixed positive constant
independent of \(m\). Thus imposing identical conditional laws
and preserving marginals costs nothing even at the exact optimum
in Hilbert–Schmidt norm or operator norm. The components need not
be the histories of a common hidden chain.

**Proof.** Put \(T=B^*\) restricted to the closed span of the
reached coordinates. Let \(Q_m\) project onto the first \(m\)
eigenvectors of \(T^*T\). It converges strongly to the identity
on that span by (HS5), since the range of \(B\) is dense there.
The first vector can be taken as the unit \(e_0\) since
conditional expectation has norm at most one. We use the spectral
projection for (HS6) itself. The coordinate version below gives
the uniform error bound without needing a sup-norm assertion
about the best spectral truncation.

Fix a large low degree \(q\), and let \(\mathcal I\) be the
reached indices in \([0,q]\). Orthonormalize \(Q_m e_i\)
over \(i\in\mathcal I\) in increasing order, calling the
result \(v_i\). Then \(v_0=e_0\) and \(v_i\to e_i\)
for this fixed finite family. Their images converge in uniform
norm by the uniform bound on \(u_s\). The remaining subspace
in \(Q_m\) is orthogonal to all coordinates through \(q\).
It has an orthonormal basis \(w_j\), numbered from \(j=q+1\)
upwards for this paragraph, with
\(w_j\perp\operatorname{span}\{e_i:i<j\}\). Indeed the kernels
of the first \(j\) coordinate maps are nested, lose at most
one dimension at a time, and eventually have zero intersection.
Take an orthonormal basis adapted to that flag, putting the
earliest pivot first. The \(j\)-th indicated vector has no
coordinates before \(j\). Hence
\[
                         \sum_j\|T w_j\|_\infty
                                    \le \sum_{j>q} S_j .         \tag{HS7}
\]

The recurrence gives \(\|e_i\|_\infty\le C^i/A_i\) on
\([-1,1]\). For example the monic polynomials \(A_i e_i\)
satisfy the monic three-term recurrence with coefficients
bounded by two there. Thus \(\sum_i e_i(y)\beta_i(s)\)
converges uniformly on the product by (HS4) and \(C_i/i\to\infty\).
For each \(s\) this represents \(u_s\) on the support of \(\mu\)
by continuity and \(L^2\) equality. In particular the sum over
\(\mathcal I\) is bounded below there by a fixed \(c>0\) for
large \(q\). We use nodes in the actual support, allowing
possible gaps in it.

Choose a positive quadrature on that support for polynomials
through degree \(2q\), with \(l\le2q+1\) atoms by convexity
of the moment vector in \(2q\) coordinates. The functions
\(e_i\) on these atoms for \(i\in\mathcal I\) are orthonormal.
Complete them to an orthonormal family of size \(l\).
The additional functions have a finite bound \(M_q\), without
any requirement on the smallest atom. For \(m\ge l\) split a
largest atom into \(m-l+1\) equal parts. Lift the entire original
family of \(l\) functions unchanged, and adjoin \(m-l\)
mean-zero contrasts on the split atom, zero elsewhere.
The real Fourier basis there gives orthonormal contrasts
bounded by \(\sqrt{2l}\), since the original atom has mass
at least \(1/l\).

Pair the low functions \(e_i\) with \(Tv_i\). Pair the
**first** \(m-l\) remaining \(Tw_j\) with the bounded contrasts.
Reserve the last \(l-|\mathcal I|\) vectors for the added
quadrature functions with bound \(M_q\). At each atom define
\(h_\ell\) by the sum of these paired products. For fixed
large \(q\) the low part is at least \(c/2\) for large \(m\).
The contrasts cost at most
\(\sqrt{2l}\sum_{j>q}S_j\), less than \(c/8\) for large \(q\).
The reserved part costs at most \(M_q\) times the last tail of
(HS7), tending to zero with \(m\) at that fixed \(q\). This
order of assignment avoids any conditioning estimate for the
quadrature weights.

All densities are positive and integrate to one since the
constant pair is \((1,1)\) and all other images have mean zero.
Averaging over the atoms gives the correct marginal by
orthogonality to constants. Averaging the products gives exactly
\(TQ_mT^*\), proving (HS6). The same proof applies to the
projection onto the first \(m\) reached coordinates, now
directly using their coordinate basis. Its uniform error is at
most \(S_{n_m}^2\) by §1. This proves the positive mixture claim
of (HS2). Spectral truncation is optimal in the two stated norms
by the singular value principle, so the probability constraints
preserve those optima as well.

### General heat experiments

The spectral assertion (HS6) in fact holds for arbitrary
nontrivial finite readouts on any closed connected ordinary
heat manifold when the reached space is infinite-dimensional.
For a finite reached space the exact optimum at its final rank
need not follow from this eventual statement. More generally
assume a self-adjoint strictly positive compact Markov step
with a bounded positive kernel bounded below, with
\(\sum_i\sqrt{k_i}<\infty\) and a half-step bounded from
\(L^2\) into continuous functions with the uniform norm.
The observation functions may be arbitrary measurable
probabilities. Use the strict cut.

Indeed the closure of the range of \(B\) is invariant under
\(K\) by prepending ignored letters, so choose an orthonormal
basis of that reached space in decreasing order of eigenvalues
of \(K\), including multiplicities. Then
\(\|e_i\|_\infty\le C k_i^{-1/2}\), and (HS3) gives
\(S_i\le C k_i\) from the final application of \(K\).
The low expansion converges uniformly by
\(\sum_i\sqrt{k_i}<\infty\). Quadrature now uses the functions
and all their pair products through retained index \(q\),
requiring \(l=O((1+q)^2)\) atoms by the same convexity argument.
The contrast cost tends to zero since
\[
       q\sum_{i>q}k_i
       \le q\sqrt{k_{q+1}}\sum_{i>q}\sqrt{k_i}\longrightarrow0 .
\]
The proof of (HS6) is otherwise unchanged, with injectivity of
\(T\) on the reached space automatic. The half-step kernel
and trace assumptions hold on a closed heat manifold by
the smooth positive-time heat kernel, also at smaller positive
times. In particular this gives eventual exact equality of the
ordinary spectral and identical-factor nonnegative optima for
the torus filters of [PC](predict.md), beyond the leading
asymptotic there.

## 3. The exact asymptotic for all affine scalar readouts

Suppose now
\[
       f_i(y)=c_i+d_i y,\qquad \sum_i c_i=1,\quad
                           \sum_i d_i=0,\quad \sum_i d_i^2>0 .
\]
We assume \(E_j\ge\delta j\) eventually with some \(\delta>0\).
In particular \(p=1\), all degrees are reached, and
\(d^{\rm col}_j=A_j\prod_{l=1}^j k_l\) is the \(d_j\) of
§1, distinguished here from the letter slopes.
Use the right-history transition probabilities \(\pi_i(t)\)
of (HS3) and the positive transfer operator
\[
             \mathcal L h(t)=\sum_i\frac{d_i^2}{\pi_i(t)}h(it).
\]
Let \(\rho>0\) be its leading growth factor. If some slopes
vanish, use only the alphabet of nonzero slopes in this
operator, retaining all letters in the input history law.

**Theorem HA.** There exists a constant \(G>0\) such that
\[
 \boxed{\displaystyle
   \lambda_j=(G+o(1))\,\rho^j A_j^2
                          \exp\left(-2\sum_{l=1}^j E_l\right).}  \tag{HS8}
\]
Thus both the linear correction and the multiplicative constant
are determined. A positive analytic symbol with possible isolated
zeros on the unit circle will give \(G\) in §5. The assertion
requires no smallness of the nonconstant part of the readout.

### A nearly translated sequence of columns

Define
\[
     (\mathscr B g)(it)=\frac{d_i}{\pi_i(t)}g(t),\qquad
                      S=\mathscr B/\sqrt\rho .
\]
Then
\[
   \langle S^l g,S^l h\rangle
       =\int g\,\bar h\,\rho^{-l}\mathcal L^l1\,d\nu .
\]
The positive functions \(\rho^{-l}\mathcal L^l1\) converge
uniformly exponentially to a function \(H\) bounded above and
away from zero. For all nonzero slopes this is the positive
Hölder transfer theorem on a finite full shift, using the
geometric variation in (HS3). With inactive symbols, apply it
first to the full shift on the active letters. For completeness
write \(t_*\) for any fixed active history. The weights of
any length-\(n\) active branch from \(t\) and \(t_*\) have
ratios between uniform positive constants. The ratios through
the first \(l\) prepended symbols approximate the full ratios
to \(O(\xi^l)\) by summed variations. Freeze them there, then
use the active transfer limit for the remaining \(n-l\) symbols
starting at the updated \(t_*\). This gives a uniform Cauchy
bound \(O(\xi^l+\xi_1^{n-l})\), \(0<\xi_1<1\), for comparisons
with any larger \(n\), and positive uniform bounds. Take
\(l=\lfloor n/2\rfloor\). Consequently every power \(S^l\)
is bounded above and below in norm by uniform constants.

Put
\[
    \Delta_j=\rho^{j/2}d_j^{\rm col},\qquad
                         v_j=\beta_j/\Delta_j .
\]
Then \(v_0=1\) and the exact Jacobi recursion is
\[
  v_j=S v_{j-1}+\varepsilon_j,\qquad
  \varepsilon_j(it)=k_j\frac{c_i+d_i b_j}{\pi_i(t)}v_j(t)
          +\rho a_j^2 k_j k_{j+1}(S v_{j+1})(it)                \tag{HS9}
\]
for \(j\ge1\). The factors follow from
\(\Delta_{j+1}/\Delta_j=\sqrt\rho\,a_j k_{j+1}\).

We claim
\[
  \sup_j\|v_j\|_2<\infty,\qquad
  \inf_j\|v_j\|_2>0,\qquad
  \|\varepsilon_j\|_2\le C e^{-c j},\qquad
  \|\varepsilon_j\|_{\rm Lip}\le C e^{Cj}.                      \tag{HS10}
\]
For the upper bound (HS4) first gives
\(\|v_j\|_2\le C e^{\gamma j}\) at some finite \(\gamma\).
By (HS9) the errors are then \(O(e^{(\gamma-\delta)j})\).
Unroll the recursion and use the uniform power bound on \(S\).
As long as \(\gamma\ge\delta\) this improves the exponent by
at least \(\delta/2\), absorbing a possible factor \(j+1\).
After finitely many repetitions the errors are summable and
the columns bounded. The final error bound in \(L^2\) follows
from (HS9). The Lipschitz bound follows from (HS4) and its
seminorm estimate, by the same normalization and boundedness
of \(S\) on Lipschitz functions.

For a lower bound let \(R_j=\sup_{n\ge j}\|v_n\|_2\).
Unroll from \(j\) to \(m>j\) and use the lower power bound and
(HS9). This gives
\[
            \|v_m\|_2\ge c\|v_j\|_2-C e^{-\delta j}R_j .
\]
On a sufficiently late tail choose one \(j\) with
\(\|v_j\|_2\ge R_j/2>0\), possible by taking a near maximum
of that tail and using (HS5). This bounds all later norms
below, and each earlier column is nonzero by (HS5).
This proves (HS10).

## 4. A Toeplitz limit and the effect of the initial boundary

Let \(G_{ij}=\langle v_i,v_j\rangle\), now using real columns
and complexifying the matrices when taking Fourier symbols.
Then
\[
           G_{ij}=T_{i-j}+E_{ij},\qquad
                |T_l|\le C e^{-c|l|},\qquad
                |E_{ij}|\le C e^{-c(i+j)},                       \tag{HS11}
\]
with \(T_0>0\). We prove both rates.

For \(\varepsilon_0=v_0\) one has
\(v_i=\sum_{r=0}^i S^{i-r}\varepsilon_r\).
Let \(P_m^{\rm obs}\) be conditional expectation onto the
first \(m\) letters. For \(m\ge i\),
\[
              \|(1-P_m^{\rm obs})v_i\|_2\le C e^{-c(m-i)}.
\]
Indeed for one summand the immediate bound is \(C e^{-c r}\)
by (HS10). A second bound is
\(C e^{C r}\xi^{m-i+r}\). To see this, the multiplier in
\(S^{i-r}\) is a product of slope ratios. On each length-\(m\)
cylinder it either vanishes identically or has constant sign
and relative variation \(O(\xi^{m-i+r})\) by (HS3) and geometric
summation. Freeze its value and the tail function at a common
extension of that cylinder. The product of the multiplier's
absolute value and \(C e^{Cr}\xi^{m-i+r}\) bounds the error,
and the multiplier has uniformly bounded \(L^2\) norm by the
upper power bound applied to one. Use this second bound for
\(r\le c_0(m-i)\) with \(c_0\) sufficiently small, and sum the
first bound for larger \(r\). Since \(P_{j-1}^{\rm obs}v_j=0\),
\[
                         |G_{ij}|\le C e^{-c|j-i|}.
\]

For \(l\ge0\), compare \(G_{m,m+l}\) and \(G_{n,n+l}\)
for \(n\ge m\) by unrolling each from indices
\(b,b+l\), \(b=\lfloor m/2\rfloor\). The four unrolling
errors are \(O(e^{-c b})\) by (HS10). The two inner products
left involve the same pair \(v_b,v_{b+l}\) with the weights
\(\rho^{-(m-b)}\mathcal L^{m-b}1\) and
\(\rho^{-(n-b)}\mathcal L^{n-b}1\), respectively. Their
uniform exponential convergence gives
\[
             |G_{m,m+l}-G_{n,n+l}|\le C e^{-c'm}
\]
independently of \(l\). Take diagonal limits and combine with
the preceding off-diagonal estimate, using the geometric mean
of the two bounds for the remainder. The positive lower norm
bound gives \(T_0>0\). This proves (HS11).

In particular the symbol
\[
                        f(e^{it})=\sum_{l\in\mathbb Z}T_l e^{ilt}
\]
is real analytic and nonnegative. Indeed its Toeplitz form is
positive by taking limits on shifted finitely supported vectors,
which implies pointwise nonnegativity by testing translated
Fejér kernels. It is not identically zero. Cancel the finitely
many unit-circle zeros with half their (even) multiplicities
to write
\[
          f(e^{it})=|P(e^{it})|^2 h(e^{it}),\qquad
 P(z)=\prod_{\zeta}(1-z/\zeta)^{m_\zeta},\qquad 0<c\le h\le C .
\]
The polynomial is one if there are no zeros. The quotient
\(h\) is real analytic on the circle.

### Why the boundary error cannot create a small extra direction

Use \(P\) also for causal convolution on \(\ell^2(\mathbb N_0)\),
and \(Q=1/P\) as a formal causal series whose coefficients have
polynomial growth. For finite sequences \(a\) put \(b=Pa\).
Then
\[
       \left\|\sum_j a_j v_j\right\|_2^2
               =\langle (T_h+Q^* E Q)b,b\rangle,               \tag{HS12}
\]
where \(T_h\) is the Toeplitz matrix of \(h\). Despite the formal
inverse, \(Q^*EQ\) is a well-defined compact matrix with
exponential decay in the sum of indices by (HS11).
The range of \(P\) on finite sequences is dense. For a single
factor the orthogonal complement of its range would have
coordinates of constant magnitude by the shift recursion, and
a finite product of bounded dense-range operators again has
dense range. Thus the bounded operator \(A=T_h+Q^*EQ\) is
positive on all of \(\ell^2\).

It has trivial kernel. Otherwise approximate a nonzero kernel
element \(b\) by \(P a^{(m)}\) with each \(a^{(m)}\) finitely
supported. Equation (HS12) would give
\(\sum_i a_i^{(m)}v_i\to0\) in norm. But pairing against the
fixed cylinder witness \(g_i\) of (HS5) reads the coefficient
\(a_i^{(m)}/\Delta_i\) exactly. Hence every fixed coefficient
of \(Q b\) is zero by coordinatewise convergence, since its
calculation uses only finitely many entries. This implies
\(b=P Q b=0\). Because \(T_h\ge c I\) and the perturbation is
compact, \(A\) is bounded below by a strictly positive constant.
One may also see this by taking unit approximate null vectors.
Every weak limit is zero, so the compact term tends to zero,
contradicting the bound on \(T_h\).

For use with the rapidly decreasing physical column weights,
there is a further elementary consequence. For any polynomial
of degree at most \(n\) with coefficients \(a_j\), reversing
the finite convolution \(b=Pa\) and using the polynomially
growing inverse coefficients gives
\[
             |a_{n-l}|\le C(1+l)^C\|Pa\|_2,\qquad 0\le l\le n.
                                                                  \tag{HS13}
\]
Indeed the reversed polynomial of \(P\) has nonzero constant
and all its roots on the unit circle. Only the first \(l+1\)
terms of its formal inverse occur in this bound.

## 5. The constant and the last singular direction

Let \(g_n\) now denote the squared distance of \(v_n\) to
the span of \(v_0,\ldots,v_{n-1}\), writing the cylinder tests
as witnesses in this section. We have
\[
             g_n\longrightarrow
    G=\exp\left(\frac{1}{2\pi}\int_0^{2\pi}\log f(e^{it})\,dt\right)
                              \ \in(0,\infty).                  \tag{HS14}
\]
To verify the corresponding Toeplitz infimum directly, reverse
and conjugate the coefficients of a monic polynomial on the
circle. Its absolute value is unchanged and the new constant
is one. The infimum over all degrees of
\(\int f|a|^2\,dt/(2\pi)\) for these polynomials equals \(G\).
The lower bound follows by Jensen's inequality for the integral
and \(\int\log|a|\,dt/(2\pi)\ge0\), the latter by factoring
the polynomial. For the upper bound, if \(\widehat L_j\)
are the Fourier coefficients of \(\log h\), the analytic
factor
\[
       H(z)=\exp\left(\widehat L_0/2+
                                      \sum_{j\ge1}\widehat L_j z^j\right)
\]
has \(|H|^2=h\) on the circle and both \(H,1/H\) are bounded
analytic on a neighborhood of the closed disk. The polynomial
multiples of \(PH\) are dense in the Hardy space of
square-summable analytic coefficients by the dense-range
property above. Approximate the constant \(H(0)\) by
\(PH a\). The constants \(a(0)\) tend to one, so may be
normalized to one. This gives the upper value
\(|H(0)|^2=G\), since each root factor of \(P\) has mean
logarithm zero.

Now use (HS11). An upper bound for the actual limiting
distance is the Toeplitz infimum just computed. Use any fixed
number of last coefficients, then shift to arbitrarily high
indices. Conversely, for the actual monic minimizers
\(a^{(n)}\), the vectors \(b^{(n)}=P a^{(n)}\) are bounded
by (HS12) and (HS10). They converge weakly to zero. In fact
for each fixed \(i<n\) the minimizing orthogonality is
\(\langle A b^{(n)},P e_i\rangle=0\), now denoting the
coefficient unit vectors by \(e_i\). Density of their transformed
span and invertibility of \(A\) force every weak limit to
vanish. The compact perturbation in (HS12) thus costs \(o(1)\).
The Toeplitz infimum gives the lower bound, proving (HS14).

Finally project \(T\) onto the span of its first \(n\) columns.
The squared remaining operator norm is at most
\(\Delta_n^2 g_n+C\sum_{i>n}\Delta_i^2\), by the Hilbert–Schmidt
bound and (HS10). Since
\(\Delta_i/\Delta_{i-1}=\sqrt\rho\,a_{i-1} k_i\to0\),
the tail is \(o(\Delta_n^2)\). For the reverse bound take
the least norm of \(T x\) over unit \(x\) in the first \(n+1\)
coordinates. It is \(O(\Delta_n)\) by testing the last one.
For a minimizer, apply (HS12)–(HS13) to \(a_i=\Delta_i x_i\).
Then
\[
       \sum_{i<n}|x_i|^2\le
                 C\sum_{l=1}^n (1+l)^C
                         (\Delta_n/\Delta_{n-l})^2=o(1).
\]
Indeed the ratios are geometrically bounded uniformly, up to
a fixed factor for the initial segment, and tend to zero at
each positive \(l\). Therefore \(|x_n|=1-o(1)\) and
\(\|Tx\|^2\ge |x_n|^2\Delta_n^2 g_n\).
Minimax proves (HS8).

In particular this argument does not need the symbol to be
bounded away from zero. It uses the finite multiplicity of its
possible unit-circle zeros and the exact cylinder witnesses to
exclude spurious boundary singularities.

## 6. Changing the number of unobserved central ticks

Let \(D_g\) use the two infinite halves separated by \(g\)
unobserved central ticks, with \(g=1\) the strict-cut protocol
above and \(g=0\) the ordinary adjacent halves. Then for the
affine scalar experiment of HA, at every fixed integer \(g\ge0\),
\[
      \lambda_j(D_g)=(G+o(1))\,
           \rho^j A_j^2\exp\left(-2\sum_{i=1}^j E_i-(g-1)E_j\right).
                                                                  \tag{HS15}
\]
Indeed on cylinders the joint form has the expansion
\[
                          D_g=\sum_j k_j^{g-1}\beta_j\otimes\beta_j .
\]
For \(g=0\) this follows by canceling one of the two terminal
steps using the finite column expansions, without applying an
unbounded inverse on arbitrary functions. The series converges in
uniform norm also in that case by (HS4) and the growth assumption.
The normalized columns \(v_j\) are unchanged, and the ratio of
the new physical scalars is
\[
   \frac{\Delta_j k_j^{(g-1)/2}}{\Delta_{j-1} k_{j-1}^{(g-1)/2}}
      =\sqrt\rho\,a_{j-1} k_j^{(g+1)/2} k_{j-1}^{(1-g)/2}\to0.
\]
For \(g=0\) the two factors are the two successive square roots.
For \(g\ge1\) the ratio is bounded by \(\sqrt\rho\,k_j\).
The proof in §5 therefore applies with the **same** \(G\).

In particular consecutive cut spectra determine the high
one-tick costs to additive error tending to zero, and one
successive-index ratio then determines the high Jacobi
coefficients up to a constant,
\[
    -\log\frac{\lambda_j(D_{g+1})}{\lambda_j(D_g)}=E_j+o(1),
       \qquad
    \frac{\sqrt{\lambda_j(D_1)/\lambda_{j-1}(D_1)}}{k_j}
                  =(1+o(1))\sqrt\rho\,a_{j-1}.                 \tag{HS16}
\]
No symbol labels or identification of the hidden state enter
these spectral ratios. They refer to two different protocols
at the same tick. The relative estimate remains informative
even if the successive \(a_j\)'s are not bounded below.

### The scalar channel strength

There is a direct finite-word formula for the pressure factor,
\[
    \rho=\lim_{n\to\infty}
                  \left(\sum_{|w|=n}
                    \frac{\prod_{j=1}^n d_{w_j}^2}{\nu[w]}\right)^{1/n}.
                                                                  \tag{HS17}
\]
Indeed the product of the successive denominators in
\(\mathcal L^n1\) is the probability of that prepended word
given the entire tail. It differs by bounded factors from
\(\nu[w]\) by geometric variations of the log probabilities.
Sum over words and take roots.

If \(f_i^{(\sigma)}=c_i+\sigma d_i y\) with fixed \(c_i\ge0\),
\(\sum c_i=1\), and positive amplitudes in the admissible range,
then \(\rho(\sigma)\) is strictly increasing. For
\(0<\sigma_1<\sigma_2\), write \(t=\sigma_1/\sigma_2\).
The smaller channel equals \(t\) times the larger plus the
independent probabilities \((1-t)c_i\). In particular every
word probability at \(\sigma_1\) is at least \(t^n\) times
its probability at \(\sigma_2\), whereas the numerator of
(HS17) is multiplied by \(t^{2n}\). Consequently
\[
                      0<\rho(\sigma_1)\le t\rho(\sigma_2).
\]
This also yields a quantitative inverse bound on every fixed
positive amplitude range.

## 7. A single unlabeled spectrum recognizes the round height family

Take ordinary heat on the unit round sphere of dimension \(d\ge1\)
at step \(\tau>0\) with a scalar height \(y\), and binary
probabilities \((1\pm\sigma y)/2\), \(0<\sigma\le1\). Heat on
a different radius uses the time divided by the square of
that radius. The circle case is the cosine sensor. The
conditional motion in the height coordinate is the Jacobi
diffusion with stationary density proportional to
\((1-y^2)^{(d-2)/2}\). Its heat kernel relative to this measure
is uniformly positive and bounded, by averaging the round
heat kernel. The invariant one-variable Laplacian is
\((1-y^2)\partial_y^2-dy\partial_y\) in the diffusion sign
convention. Triangularity on polynomials and symmetry give
\[
                          E_j=\tau j(j+d-1).
\]
For \(d>1\), put \(\alpha=(d-1)/2\). The normalized recurrence
coefficients and their products are
\[
 \begin{split}
    b_j&=0,\quad a_j^2=\frac{(j+1)(j+d-1)}
                                   {4(j+\alpha)(j+\alpha+1)},\\
    A_j^2&=4^{-j}
         \frac{\Gamma(j+1)\Gamma(j+d-1)\Gamma(\alpha)\Gamma(\alpha+1)}
              {\Gamma(d-1)\Gamma(j+\alpha)\Gamma(j+\alpha+1)}
            \sim c_d 4^{-j},\qquad
    c_d=\frac{\Gamma(\alpha)\Gamma(\alpha+1)}{\Gamma(d-1)} .
 \end{split}
\]
For example if the monic polynomial starts
\(P_j(y)=y^j+t_j y^{j-2}+\cdots\), comparing the eigenvalue
equation at the second power gives
\(t_j=-j(j-1)/(2(2j+d-3))\) for \(j\ge2\), and take \(t_1=0\).
Then \(a_{j-1}^2=t_j-t_{j+1}\) from the monic recurrence.
On the circle \(a_0^2=1/2,\ a_j^2=1/4\) for \(j\ge1\)
by the cosines, and \(c_1=2\).

Consequently the entire strict-cut logarithmic law is
\[
 \boxed{\begin{aligned}
    -\log\lambda_j(D_1)
       ={}&\tfrac{2\tau}{3}j^3+\tau d j^2\\
          &+\left(\tau(d-\tfrac23)+\log(4/\rho)\right)j
               -\log(G c_d)+o(1).
 \end{aligned}}                                                  \tag{HS18}
\]
This uses \(2\sum_{i=1}^j i(i+d-1)
=\tfrac23j^3+d j^2+(d-\tfrac23)j\).
The positive eigenvalues alone give \(\tau,d,\rho\) successively.
Equation (HS17) and the strict monotonicity then give the unique
\(\sigma\) in this binary family. Reversing the orientation or
interchanging the two sign names has no effect on the result.
These are rank-one observable factors in all dimensions. The
**quadratic** coefficient distinguishes their smooth dimensions,
even though the count exponent in every case is \(1/3\).
In particular for a round four-sphere the coefficient is
\(4\tau\). The conclusion is a recognition theorem within the
specified family, allowing other realizations with identical
observable law.

For the same sphere and any polynomial readout of highest
degree \(p\), (HS1) gives
\[
       -\log\lambda_j(D_1)
        =\frac{2\tau}{3p} n_j^3
             +\tau\left(1+\frac{d-1}{p}\right)n_j^2+O(1+n_j).
                                                                  \tag{HS19}
\]
Indeed on each residue class the finite sums of squares and
linear terms in the staircase formula give those two coefficients.
For full reach \(n_j=j\). More generally a finite residue shift
in \(n_j\) is relevant at order \(j^2\). In the circle experiment
using \(y=\cos x\) but measuring only \(\cos(p x)\), all reached
degrees are multiples of \(p\). The resulting strict-cut law is
the ordinary cosine law at time \(p^2\tau\), also seen by the
quotient \(x\mapsto p x\). When multiple residue classes are
reachable the same reduction need not hold.

## 8. Short blocks can separate all coordinate moves of a single sensor

We turn to a scalar sum of \(k\) independent height coordinates,
allowing coincidences of all first energies. A direct interpolation
at every letter can cost several extra heat steps at the current
high energy, changing the leading cubic constant. The next
finite-block argument pays a bounded number of extra steps per
**block**, independently of its length.

Use an orthonormal level basis indexed by vectors \(m\) in
a lattice or orthant, with heat diagonal
\[
        K e_m=\exp(-E(m))e_m,\qquad
        E(m)=Q(m)+\ell(m),                                     \tag{HS20}
\]
where \(Q\) is positive definite quadratic and \(\ell\) linear.
In the local region to be considered, let the one observed
real scalar \(f\) have action
\[
                  M_f e_m=\sum_{s\in S} c_s(m)e_{m+s},
\]
where \(S\) is a fixed set of \(b\) moves and the moduli of
all coefficients are bounded above and away from zero there.
The constant and this scalar are one-letter tests. A blank
letter means that the observation at that tick is ignored.
Complex coefficients in the level basis are allowed. Write
\(g_s(m)=dE_m(s)\) for the linear increment in direction \(s\).

**Lemma HB.** For each fixed positive integer \(L\) there is
a constant \(C_L\) with the following property. Assume that
all paths of \(L\) moves from \(m\) stay in the local region,
and
\[
            \min_{s\ne s'}|g_s(m)-g_{s'}(m)|\ge C_L.           \tag{HS21}
\]
Then every endpoint \(m+\sum_{j=1}^L s_j\) can be prepared
exactly from \(e_m\) by tests using a total of \(L\)
multiplications by \(f\) and at most \(b-1\) additional
blank ticks. The sum of the absolute coefficients in these
tests, including the one-letter conversions, is at most
\[
             \exp\big((L+b-1)E(m)+C'_L(1+|m|)\big)              \tag{HS22}
\]
when \(E(m)\ge0\). The argument also works for a symmetrized
basis vector with finite orbit, if the entire experiment commutes
with the symmetries, all starting translates are distinct and
the final translates are distinct. In that case the output is
the corresponding normalized orbit sum.

**Proof.** Take all \(\binom{L+b-1}{L}\) increasing schedules
\(1\le t_1<\cdots<t_L\le L+b-1\). Number the ticks backwards
from the final vector, so an increment assigned to \(t_i\)
persists for \(t_i\) heat applications. Precisely, at each of
the \(L+b-1\) ticks apply \(K M_f\) or \(K\), with the last
tick numbered one. The initial blanks before a first move
are allowed. At the same time introduce formal columns indexed
by the multisets of \(L\) directions, recording the total
coefficient of paths with that multiset. There are equally
many rows and columns. Even when several multisets give the
same physical endpoint this formal matrix suffices. Select
one formal column by row combinations and the physical
endpoint is selected as well.

In the contribution of one ordering of a multiset the total
exponent is
\[
             (L+b-1)E(m)+\sum_{i=1}^L t_i g_{s_i}(m)+O_L(1).
\]
The remainder comes only from \(Q\) on partial displacements
of bounded size. Each path prefactor has modulus between
positive constants depending on \(L\).
Number the moves so that \(g_1>\cdots>g_b\). Within one
schedule and multiset the smallest linear cost assigns
the moves in nondecreasing index order \(r_1,\ldots,r_L\)
to the increasing \(t_i\). A change of this order which
changes the move list costs at least the left hand side of
(HS21), by a strict exchange.

It remains to optimize the determinant permutation. Set
\(h_i=t_i-i+1\). The vectors \(h\) range over **exactly**
the nondecreasing lists in \(\{1,\ldots,b\}^L\), just as
the column vectors \(r\) do. The part of the determinant's
linear cost obtained by summing \((i-1)g_{r_i}\) over columns
is independent of the permutation. At each position \(i\),
the list of \(h_i\) over all rows has the same multiplicities
as the list of \(r_i\) over all columns. Rearrangement minimizes
the remaining sum of \(h_i g_{r_i}\) by matching \(r_i=h_i\).
Every strict mismatch raises the sum by at least the gap in
(HS21). The simultaneous match is possible and unique, since
it is the identity permutation on the two copies of the same
list space. Thus in the **expanded** determinant there is one
least-cost term up to repetitions of identical symbols, and
those repetitions do not make distinct paths. Choose \(C_L\)
large enough that all other terms together have modulus less
than half this one, including the bounded quadratic corrections
and all prefactors. No sign assumption on these terms was
needed.

Divide the matrix by \(e^{-(L+b-1)E(m)}\). Each entry is
bounded by \(e^{C_L'(1+|m|)}\), and the determinant is bounded
below in modulus by \(e^{-C_L'(1+|m|)}\) with a new constant,
by the dominant term. The adjugate gives (HS22). For a
symmetrized starting vector the same test applies separately
to each translate by commutation, with equal normalization
when orbit sizes agree. This proves the lemma.

## 9. The complete reached space for one sum of heights

Take independent stationary round heights \(y_i\) on spheres
of dimensions \(d_i\ge1\), with one-step heat factors having
degree-\(l\) eigenvalues
\[
           \exp\{-w_i l(l+d_i-1)\},\qquad w_i>0 .
\]
Use a single affine scalar readout with nonconstant part
\(f(y)=\sum_{i=1}^k c_i y_i\). Remove zero coefficients and
absorb signs by reflecting the coordinates, so \(c_i>0\).
Assume the observation functions span \(1,f\) and are affine
in \(f\), for example the two probabilities of a nonconstant
binary channel. There is **no** hypothesis that the first
energies, scales or amplitudes are distinct. Let \(\mathfrak G\)
be the product of permutation groups within the equal triples
\[
                             (c_i,w_i,d_i).
\]

**Lemma HR.** The reached space is exactly the
\(\mathfrak G\)-invariant subspace of the product of the scalar
height spaces. Every normalized orbit sum of product polynomial
basis vectors is prepared **exactly** by a bounded cylinder test
of some finite depth.

**Proof.** Restrict to the height product, where \(L=-\log K\)
acts on polynomials by
\[
   L=\sum_i w_i\big(d_i y_i\partial_i-(1-y_i^2)\partial_i^2\big),
   \qquad
   \Gamma(F,G)=\sum_i w_i(1-y_i^2)\partial_i F\partial_i G .
\]
The algebraic space of finite preparations from one is stable
under \(K\) and \(K M_f\) by prefixing tests, and all its
vectors are polynomials. Each vector and its product by \(f\)
have finite spectral support. Thus by interpolation on positive
heat eigenvalues this space is stable under \(L\), \(M_f\) and
individual spectral projections. Whenever two polynomial
multiplications preserve it, so does multiplication by their
\(\Gamma\), by the double commutator. This step uses only
the one fixed tick. The interpolation cost here will only
be used at bounded degrees after \(L\) in Lemma HB has been
fixed.

First consider the multiplication algebra generated by
\(f_0=f,\ f_{j+1}=\Gamma(f,f_j)\). Its countable vector
of values determines a generic point up to the permutations
within equal pairs \((c_i,w_i)\). In fact these values are the
Taylor derivatives at zero of
\[
        \sum_i c_i\tanh\big(c_i w_i t+\operatorname{arctanh}y_i\big).
\]
This follows by differentiating the flow
\(y_i'=c_i w_i(1-y_i^2)\), as in
[the earlier single-height argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/single-height.md).
Use the full-measure open set of interior points at which the
numbers \(-\operatorname{arctanh}(y_i)/(c_i w_i)\) are pairwise
distinct. Equality of the derivatives gives equality of the
meromorphic functions by analytic continuation. Each vertical
line of poles has spacing \(\pi/(c_i w_i)\), residue \(1/w_i\)
and real part \(-\operatorname{arctanh}(y_i)/(c_i w_i)\).
Thus each line determines \(c_i,w_i,y_i\) exactly, leaving
only the indicated permutations.

The closed reached space is consequently stable under every
bounded Borel multiplication symmetric in each equal pair
group. To justify the measurable passage, sort each such group
at the generic points. The resulting Borel subset is injected
by the countably many polynomial coordinates, which have a
Borel inverse there by the Borel injection theorem. The
multiplication conclusion follows by the bounded Borel
functional calculus for a countable family of commuting
self-adjoint multipliers, or by closing their simple-function
algebra under bounded pointwise limits. A polynomial in the
closed space is already in the algebraic preparation space.
Project approximating preparations to each of its finitely
many eigenspaces. Within a finite-dimensional eigenspace the
algebraically reached linear subspace is closed. Thus all the
symmetric polynomials just obtained may be used on polynomial
preparations without a limiting approximation.

It remains to distinguish dimensions inside one equal pair
group \(I\). Suppress that group label on the polynomials
\[
                  P_r=\sum_{i\in I}y_i^r,\qquad
                  Q_r=\sum_{i\in I} d_i y_i^r .
\]
All products of arbitrary such \(P_r,Q_r\) from every group
belong to the preparation space as vectors. Here is a useful
detail, since an attained vector need not be an available
multiplication operator. Induct on the number of \(Q\) factors.
If \(F\) is such a product already obtained, the identity
\[
         L(P_r F)-P_r L F= F\,L P_r-2\Gamma(P_r,F)
\]
gives \(F L P_r\) because the last term is a linear combination of
products with no increase in the number of \(Q\)'s. Indeed
\(\Gamma(P_r,Q_s)=w_i r s(Q_{r+s-2}-Q_{r+s})\) in the same
group, and likewise with \(P\)'s. Take zero for constant
arguments or different groups. Also, for \(r\ge1\),
\[
             L P_r=w_i r\big(Q_r+(r-1)(P_r-P_{r-2})\big)
\]
with the zero-coefficient term omitted at \(r=1\).
Thus one more \(Q_r\) factor is attained. A factor \(Q_0\)
is a constant. This proves the induction.

The moments \(P_r\) recover the unordered coordinates within
each group. At distinct interior values the moments \(Q_r\)
recover the dimension attached to each value by a Vandermonde
system, including \(Q_0\). The resulting polynomial algebra
therefore separates a full-measure set modulo exactly
\(\mathfrak G\). Its closed span contains all invariant
\(L^2\) functions, by bounded approximation on its coordinate
image and the same measurable separation argument. The reverse
inclusion follows from the symmetries of both the kernel and
the mark. Projecting to the finite spectral support as before
gives exact preparation of every finite orbit sum. This proves HR.

## 10. The sharp law for a single scalar on an arbitrary height product

Put \(Q(x)=\sum_i w_i x_i^2\) with the \(w_i\) already
including the time. Use the cost \(A\) of [PC1](predict.md)
with this \(Q\) and the unit ball for the sum norm as the
velocity set. Write
\[
      V_+=|\{x\in[0,\infty)^k:A(x)\le1\}|
\]
with ordinary coordinate volume. By the coordinate reflection
symmetries \(V_+=2^{-k}V\) for the full rectangular action.

**Theorem HP.** For the single scalar filter of §9,
\[
       \boxed{\displaystyle
         \#\{j:\lambda_j(D)\ge e^{-u}\}
             \sim \frac{V_+}{|\mathfrak G|}
                             (u/2)^{k/3}.}                      \tag{HS23}
\]
The same asymptotic holds for signed product approximation
in total variation or uniform density error and for positive
probability mixtures with identical factors and the correct
marginals. The lower tests use \(O(u^{1/3})\) ticks on either
half for each fixed relative slack. Different amplitudes can
change the permutation group and the constants in auxiliary
tests, but no algebraic independence or quantitative irrationality
is needed. The reachable amplitudes need not resolve the
individual coordinate marks by one-letter linear combinations.

**Upper estimate.** Write \(e_m\) for the product orthonormal
polynomials, with \(m\in\mathbb N_0^k\). The energy and moves
are
\[
           E(m)=\sum_i w_i m_i(m_i+d_i-1),\qquad
                             S=\{\pm e_i^{\rm coord}\}_{i=1}^k .
\]
Here \(e_i^{\rm coord}\) is the \(i\)-th lattice unit. The
scalar multiplication coefficients for legal moves are bounded
above and away from zero by the recurrences of §7, independently
of \(m\). The identity in the emission letters allows the
additional zero displacement. Iterating (HS3) for \(C_\eta|m|\)
steps and bounding the terminal normalized vector by its
uniform norm gives
\[
       \|\beta_m\|_\infty\le\exp(-A(m)+o(|m|^3)).                \tag{HS24}
\]
Indeed each step backwards pays \(E(m')\) at the current
label and a bounded factor for each of at most \(2k+1\)
possible moves. Ignore the nonnegative linear term of the
energy. The backward path estimate of [PC §1](predict.md)
uses these same velocities, so each path pays at least
\(A(m)-\eta|m|^3\) including its leading label. The
exponential number of terms contributes \(O_\eta(|m|)\) in
the logarithm, and \(\eta\) is arbitrary. Passing to an
orbit sum costs at most a fixed factor.

**Lower estimate away from the walls.** Fix \(\eta>0\).
For \(R=\sum_i m_i\) large, write \(x=m/R\). We first assume
\[
           \min_i x_i\ge\eta,\qquad
           \min_{i\ne j}|w_i x_i-w_j x_j|\ge\eta               \tag{HS25}
\]
with the second condition vacuous when \(k=1\).
For every \(\alpha>0\) the normalized orbit sum at this endpoint
has a cylinder preparation of supremum cost at most
\[
                         \exp\{A(m)+\alpha R^3\}                \tag{HS26}
\]
uniformly over those endpoints at sufficiently large \(R\).

Use a forward minimizer \(z(s)\), \(0\le s\le1\),
parametrized by sum distance from zero. At each \(s\) its
coordinates are
\[
         z_i(s)=\min(x_i,\lambda(s)/w_i),\qquad \sum_i z_i(s)=s.
\]
Indeed these minimize \(Q\) at that sum under the coordinate caps,
the coordinates increase monotonically, and the same values give
the backward lower bound at time \(1-s\) by clipping any path
to the coordinate rectangle, as in (PC8). In particular the
order of \(w_i z_i(s)\) is always weakly consistent with that
of \(w_i x_i\). Perturb to
\[
                  z_\delta(s)=(1-\delta)z(s)+\delta s x
\]
for small fixed \(\delta>0\). Its coordinates are nondecreasing
and sum to \(s\). Its action cost rises by at most \(C\delta\),
while every coordinate and every absolute pairwise difference
of weighted coordinates is at least \(\delta\eta s\).

Discretize \(R z_\delta(s/R)\), \(0\le s\le R\), by ordering
all crossings of positive integer values by individual coordinates,
breaking ties arbitrarily. The resulting monotone unit lattice
path \(m_j\), \(0\le j\le R\), has the desired endpoint.
At integer time \(j\) the sum of the coordinate floors lies
between \(j-k\) and \(j\), so the rounded path is within
\(O(k)\) of the ideal point. In particular
\[
  \sum_{j=1}^R E(m_j)
                 \le A(m)+C\delta R^3+O(R^2).                   \tag{HS27}
\]
The bounded rounding cost per point is \(O(1+R)\) and the
linear part of \(E\) contributes \(O(R^2)\).
The gradients of opposite directions are the signed numbers
\(\pm w_i(2(m_j)_i+d_i-1)\). Their minimum gap is at least
\(c\delta\eta j-C'\), by the perturbed ordering and positivity.

Fix a large integer block length \(L\). After a fixed initial
length \(j_0=j_0(L,\delta,\eta)\), each start is so far inside
the orthant that all paths of \(L\) signed steps are legal,
and (HS21) holds. Increase the initial length by at most \(L-1\)
to make the remaining length divisible by \(L\). This leaves
only finitely many possible anchors, all prepared by HR with
a fixed cost and fixed depth. At every block boundary all
\(\mathfrak G\)-translates are distinct, since weighted coordinates
within the same triple group are separated. Apply HB to each
successive \(L\)-step displacement using the orbit vectors.
The log costs add under concatenation of signed tests. From
(HS22) the total log cost is at most
\[
         \left(1+\frac{2k-1}{L}\right)
                         \sum_{j=1}^R E(m_j) + O_{L,\delta,\eta}(1+R^2).
\]
Indeed in each block the sum of the actual \(L\) energies
differs from \(L\) times its starting energy by \(O_L(1+R)\).
There are \(O(R/L)\) blocks. By (HS27), first taking \(\delta\)
small and \(L\) large, then taking \(R\) large, gives (HS26).
The preparation depth is at most
\((1+(2k-1)/L)R+O_{L,\delta,\eta}(1)\).
This proves the required uniform lower tests without imposing
a lattice gap hypothesis on the entire spectrum.

**Counting.** The action is homogeneous of degree three,
Lipschitz on the unit sphere and comparable to the cube of
the norm by PC. Therefore the number of lattice points in the
positive orthant with \(A(m)\le R^3\) is
\(V_+R^k+o(R^k)\). Fixed hyperplanes have zero limiting
volume, and removing the directions violating (HS25) costs
an arbitrarily small fraction as \(\eta\downarrow0\).
Orbit counting contributes exactly the divisor
\(|\mathfrak G|\) away from the fixed hyperplanes. The upper
count follows by the absolutely convergent coordinate expansion
using (HS24) with \(A\le(1+\epsilon)u/2\) retained. For the lower
count use (HS26) on the good directions with
\(A\le(1-\epsilon)u/2\) and \(\alpha\) sufficiently small.
As in §1 the test matrix is the identity. The number of tests
is polynomial in \(u\) whereas every squared test norm times
\(e^{-u}\) is exponentially small. Send \(\eta,\epsilon\)
to zero. The positive constrained upper bound is attained
by the same coordinate truncation. The proof of HC applies
in an orbit basis ordered by increasing action, since the
column bound is \(\exp(-c|m|^3)\) and the polynomial basis
functions have at most exponential growth in \(|m|\)
by the height recurrences. This proves all parts of HP.

For a countable stationary realization the heavy-site lower
bound of [PC7](predict.md) holds with the same constant
as (HS23). Each hidden site contributes only one product
at this cut and the omitted mass bounds total variation,
irrespective of the hidden jump geometry. In particular,
for a single scalar sum of four independent circle cosines
with four distinct nonzero absolute amplitudes the exponent
is \(4/3\) and the coefficient is the full rectangular PC
coefficient divided by \(16\). If all four scales and all
four absolute amplitudes coincide it is divided by an
additional \(4!\).

## 11. Finite trigonometric alphabets without a quadrature hypothesis

Here is another use of HB, now for an arbitrary finite-support
readout on a flat torus with a simple real frequency spectrum.
Use the notation of [PC](predict.md), taking the constant
out of the alphabet when listing nonzero moves \(S\).
Assume on the generated lattice \(\Lambda\) that
\[
                  Q(p)=Q(q)\ \Longrightarrow\ p=\pm q.          \tag{HS28}
\]
This is generic for a positive definite quadratic form, by
excluding countably many proper hyperplanes of forms.
No lower bound on nonzero arithmetic gaps is assumed.
As in PC write \(A\) for the continuous action with cost \(Q\),
\(V\) for the unit sublevel volume in lattice units, and
\(\tau\) for the tick. Use \(k=\operatorname{rank}\Lambda\).

Let \(b_*=2\) if all observed functions are simultaneously
even after one common translation on the effective torus,
and \(b_*=1\) otherwise. In coefficient terms the first case
means that the phases of **all** nonzero observed coefficients
at \(s\), taken modulo \(\pi\), agree and are the restriction
to the moves of a homomorphism
\(\Lambda\to\mathbb R/\pi\mathbb Z\). Indeed prescribe the
translation phases on a lattice basis and lift them to real
arguments. This includes arbitrary cosines and their translates.

**Theorem HT.** Under (HS28), for any such nonconstant finite
trigonometric alphabet, including a binary sensor,
\[
         \boxed{\displaystyle
         \#\{j:\lambda_j(D)\ge e^{-u}\}
                     \sim \frac{V}{b_*}
                              \left(\frac{u}{2\tau}\right)^{k/3}.}
                                                                  \tag{HS29}
\]
The same asymptotic holds for the three approximation problems
of HP. Thus the leading constant for a general trigonometric
filter in this class requires the velocity polytope, energy,
lattice and at most one inversion symmetry. It does not require
one observed test per Fourier direction.

### Seeding the high frequencies

For the low-cost estimates it suffices first to show exact
preparation of the required coordinates sufficiently far from
the origin, with arbitrary finite cost for each fixed target.
Use the span of all finite tests, allowing complex scalars.
It is stable under \(K\), under multiplication by each observed
letter on finite prepared polynomials, and under all spectral
projections there, by the interpolation argument of HR.
By (HS28) the latter isolates each pair \(p,-p\).

Choose one real linear combination \(f\) whose nonzero support
is all of \(S\), by avoiding finitely many hyperplanes, and
remove its constant. Fix an exposed vertex \(s_0\) of the
support. Projection of \(f^l\) at \(l s_0\) gives the real
pair with coefficient \(\widehat f(s_0)^l\) and its conjugate,
since every summand at that frequency uses that vertex.
Starting sufficiently far from zero, a projected multiplication
by any observed linear combination with nonzero coefficient at
\(s\) now carries a pair at \(p\) to a pair at \(p+s\),
multiplying the coefficient by that coefficient at \(s\).
The opposite-frequency path cannot contribute, since its
required move \(2p+s\) lies outside the fixed support.

If there is a common center, translate it to zero. This method
produces a pure cosine pair at every far endpoint reached by
a path staying far from zero, and no other directions outside
the even space are possible. If there is no common center
there is a fixed closed list of permitted steps with a choice
of nonzero coefficient at each step whose product is nonreal.
For two incompatible coefficients at the same \(s\), use the
two-step loop \(s,-s\) with those letters. Otherwise failure
of phase extension supplies an integer relation among the
generators with nonzero phase sum modulo \(\pi\). Use negative
steps to implement negative integers. Insert this fixed loop
at a sufficiently remote anchor. The two nonproportional
real pairs then span both characters over the complex numbers.
Continue by projected multiplications.

For clarity, when \(k\ge2\) all sufficiently far lattice
points can be connected by such paths outside a given fixed
ball. Use coordinate steps in any lattice basis, each implemented
by a fixed word with bounded excursions. Large coordinate cubes
have connected lattice boundaries, and every point outside a
large cube can be connected to its boundary while staying
outside its interior. In rank one use the ray of the exposed
vertex and the fixed words for signed lattice units. The two
opposite frequencies are already treated together. This proves
the seed assertion. Only finitely many fixed seeds will be used.

### Routing through gradient ties without a small-divisor estimate

Write \([x,y]\) for the bilinear form of \(Q\).
A useful consequence of (HS28) is
\[
            [u,v]\ne0\quad
          \text{for every pair of nonzero lattice vectors }u,v. \tag{HS30}
\]
Otherwise \(Q(u+v)=Q(u-v)\) with the two labels not opposite
or equal. Thus in rank at least two each linear functional
\(x\mapsto[x,v]\), \(v\ne0\), has dense values on the lattice.
A discrete image would have a nonzero kernel in the lattice.

The finite arrangement of walls for (HS21) is
\[
                 [x,s-t]=0,\qquad s,t\in S,\quad s\ne t .
\]
Count proportional normals as one wall. Restrict final directions
temporarily to a compact subset of the unit sphere avoiding all
walls. Let \(R=|m|\) at the lattice target \(m\). We describe a
near minimizing path of repeated fixed words at this scale.
All choices before sending \(R\) to infinity may depend on
the directional subset and the desired action error.

For each of finitely many representative directions use a
polygonal approximation to a path of cost arbitrarily close to
\(A\). This follows by partitioning a finite-time near minimizer,
since segment velocities are chord averages in \(\operatorname{conv}S\).
Dilate the duration slightly so the velocities are interior,
then perturb the vertices and segment durations slightly.
One may take all the data rational in a lattice basis, with
nonzero displacements, all noninitial vertices outside the walls
and no segment meeting two distinct walls at the same interior
point. Indeed the excluded coincidences are finitely many
proper algebraic conditions on the vertices, and the starting
ray is chosen outside all walls except at zero. The final
position is allowed an arbitrarily small perturbation. These
approximations change the action by arbitrarily little by
continuity on the fixed compact time interval. A velocity
rational in the lattice basis and in \(\operatorname{conv}S\)
has rational convex coefficients there, for example by solving
for barycentric coordinates in a containing simplex of moves.
Realize it by a fixed finite word in \(S\) with that average.
At scale \(R\), repeat the word the required number of times
rounded to integers on each segment. This stays a bounded
distance from the scaled polygon, and the energy sum differs
from its scaled integral by \(O(R^2)\).

For all nearby target directions append a correction word
of length \(O(\delta R+1)\) using fixed words for lattice
units, where \(\delta\) measures the directional and endpoint
errors. Since the target directions stay uniformly away from
the walls, \(\delta\) can be chosen so small that every
correction step is at distance at least \(cR\) from them.
Its extra cost is \(O(\delta R^3+R^2)\). One can choose
the finite directional cover after these choices by compactness.
All repeated words are now fixed. The total duration bound
need only be finite for this list.

In rank one there are no noninitial crossings if one uses
the straight path of maximal speed and a bounded terminal
correction. In higher rank consider a crossing of one wall
along a repeated word. For every fixed threshold the number
of repetitions near this wall is bounded independently of
\(R\), since the net displacement of the word is a nonzero
lattice vector and (HS30) applies. All other wall distances
there are of order \(R\) by the separation of crossings.
Delete a fixed initial portion of the very first ray,
replacing it by a prepared seed. This portion can be taken
long enough for every subsequent undisturbed start near the
initial ray to pass (HS21) for the chosen \(L\).

Fix the block length \(L\) of HB. Around each noninitial
crossing take a short subpath containing all the nearby
repetitions at which (HS21) could fail. Choose its ends far
enough on opposite sides that the following bounded detours
are safe. For a representative normal \(v\), write
\(u(x)=[x,v]\). An energy tie among neighbors whose normal is
proportional to \(v\) occurs just at one of finitely many
**affine** levels,
\[
     2[x,s-t]+Q(s)-Q(t)=0 .
\]
Choose the end distances in the \(u\) coordinate larger than
the largest absolute forbidden level plus
\(2+\max_{s\in S}|u(s)|\), as well as large enough for HB
on the unaffected pieces. The resulting subpaths have length
bounded by a fixed \(N\), since the repeating words and the
thresholds are fixed.

Translate such a subpath by a lattice displacement \(z\) with
\(|u(z)|\le1\). At each of its at most \(N+1\) vertices the
requirement of avoiding all the affine levels excludes only
a fixed finite number of values of \(u(z)\). By density in
(HS30) choose in advance more distinct candidate values in
\([-1,1]\) than the total number of exclusions. Taking less
than half their minimum separation as a tolerance, each
exclusion eliminates at most one candidate. This supplies a
shift with **uniformly positive** gaps from all these levels.
The finite set of candidate displacements can be large in
Euclidean norm, but remains fixed as \(R\to\infty\).

Splice in the signed words for \(z\) and \(-z\) at the ends
of the subpath, reordering them so every partial sum in the
\(u\) coordinate has magnitude at most
\(1+\max_{s\in S}|u(s)|\). To construct the order,
while both signs remain choose a move directed toward zero,
then finish monotonically to the endpoint, inserting any
zero terms arbitrarily. Thus the detours themselves stay clear
of all the affine levels. The other walls are still at distance
of order \(R\) for large \(R\). In particular all individual
neighbor energies are separated by a fixed positive constant
along these finitely many crossing pieces. This avoids a
Diophantine hypothesis on the global energy list.

At a separated vertex \(x\) one heat multiplication by \(f\)
and interpolation using at most \(b-1\) additional blank ticks
give any one prescribed step with log cost \(O(1+R^2)\).
Indeed the neighboring heat eigenvalues are bounded below by
\(e^{-C(1+R^2)}\), and distinct ones differ by at least a
constant times this lower bound from the energy gap. Lagrange
interpolation has the claimed cost at fixed \(b\).
The same applies on the even orbit sums since the geometry and
the translated marks respect inversion. The finitely many
crossing pieces cost \(O_L(1+R^2)\) for the fixed approximating
list. Away from them apply HB to consecutive blocks of \(L\)
moves, treating fewer than \(L\) leftover steps per piece by
the separated one-step argument. The HB threshold can be
increased at the outset to guarantee a unit lower bound for
neighbor energy gaps on those leftovers.

### Completion of HT

As in (HS27), replacing the actual heat costs in an ordinary
block by the starting energy times \(L\) costs \(O_L(1+R)\).
The log test cost on the path is at most its leading action
times \(1+(b-1)/L\), plus \(O_L(1+R^2)\) and the arbitrarily
small directional and polygonal approximation errors on scale
\(R^3\). In particular at any fixed relative slack this
constructs a dual test of log cost at most
\(\tau A(m)+\eta |m|^3\) and depth \(O_\eta(1+|m|)\)
for every good direction. The omitted angular neighborhoods
can have arbitrarily small volume. There is one independent
test per label unless inversion is a common symmetry, in which
case one has one per opposite pair. The upper estimate of
[PC5](predict.md) uses no spanning assumption, and in the
inversion case all columns outside the even space vanish.
Use the same lattice count and identity-matrix argument as
in HP. The positive coordinate truncation is implemented as
in §2, with uniformly bounded characters or real pair functions.
This proves (HS29).

## 12. Crossing an exactly resonant wall

There is a stronger routing result. The nonresonance assumption
(HS28) can be removed from the **propagation** part of HT,
including at exact lattice resonances. One needs exact seeds
in the chambers or their symmetry orbits. We give a local
argument for trigonometric moves. It applies also to the
linear drift in (HS20) provided the translated trajectories
remain legal and the symmetry action preserves them.

Use the inner product of the quadratic energy and let \(v\)
be a unit normal of one wall in that inner product. Put
\(u(x)=[x,v]\), including a fixed translation of \(x\) by the
completed-square center for a linear drift. At the crossing
suppose all nonparallel wall distances are of order \(R\).
Reflection divides the neighbors into classes having the
same projection perpendicular to \(v\). Equivalently the
moves within one class differ by multiples of \(v\).
Distinct classes have energies separated by at least \(cR\)
for large \(R\) throughout any fixed bounded modification of
the crossing. A class has distinct normal increments
\(\beta_s=[s,v]\). Orient \(v\) so that the incoming side is
positive. Take a move \(s_*\) with
\(\beta_{s_*}=-\Delta<0\) of maximal possible magnitude,
using symmetry of the move set. Thus \(|\beta_t|\le\Delta\)
for every move.

**Lemma HW.** For fixed sufficiently large \(H\) one can pass
from a starting label with \(u\ge H\) to a prescribed nearby
label with \(u\le-H\), with any fixed bound on their mutual
displacement, at supremum log cost \(O(1+R^2)\) and bounded
additional depth. All constants are uniform in the actual
distance to an exact energy tie, including distance zero.
The starting label is supplied by an exact preparation. The
lemma holds also on normalized symmetry-orbit sums, as detailed
below.

**Proof.** Along a repeated \(s_*\)-step the difference between
the energy of a competing \(t\) in its class and that of the
desired neighbor is
\[
        (\beta_t+\Delta)\big(2(u(x)-\Delta)+\beta_t+\Delta\big).
                                                                  \tag{HS30a}
\]
For every \(t\ne s_*\) in the class the factor
\(\beta_t+\Delta\) has a fixed positive lower bound. If the
desired new level \(u(x)-\Delta\ge0\), this gives uniform
separation from the desired energy. It is enough to isolate the
desired energy, and ties between two unwanted neighbors do not
matter. If the old level \(u(x)\le0\), the only possible
small difference is from \(\beta_t=\Delta\) at \(u(x)\)
close to zero. In any case whenever (HS30a) is sufficiently
small in absolute value, the competing endpoint has strictly
positive normal position bounded away from zero. At equality
its position is \((\beta_t+\Delta)/2\), and there are finitely
many possibilities.

Every needed label on the nonnegative side within bounded
distance of the crossing is available uniformly. To see this,
reverse \(s_*\) enough times from that label to reach level
at least \(H\), then connect to this new start from the
given incoming start. The connection has bounded lattice
displacement and can be made by a bounded word, since the
moves generate the lattice. Order positive moves in the normal
coordinate first, then zero moves and then negative ones. The
whole connection stays at level at least \(H\), where all
neighbor energies are separated by a fixed gap after choosing
\(H\) large. Descend from the connected label by \(s_*\)
to the nonnegative target. Every desired new level is
nonnegative, so the preceding separation applies.

Finally do the same reverse construction from the requested
outgoing endpoint and descend through the wall. Whenever a
competitor is too close to the desired energy, prepare that
positive-side neighbor by the independent procedure just given.
On the original descent subtract its known coefficient times
the prepared vector directly from the one-step output. The
remaining neighbors differ from the desired energy by a
uniform positive gap. Apply a polynomial in \(K\) vanishing
on all of them and equal to one at the desired energy, then
divide by the desired one-step coefficient. At bounded degree
this step has log cost \(O(1+R^2)\), regardless of ties among
the unwanted energies. The number of steps and the total
number of needed auxiliary preparations are bounded since
the crossing has bounded extent and all detours are chosen
from finite sets. Costs add in the logarithm along a bounded
composition, including finite additions of tests, proving HW.

## 13. Automatic seeds and the full finite-torus theorem

**Theorem HU.** Take any flat torus and any nonconstant finite
trigonometric probability alphabet. Pass to the effective torus
whose full character lattice is \(\Lambda\), with quadratic
form the restriction of \(Q\) and \(k=\operatorname{rank}\Lambda\).
Let \(\mathfrak G\) be the group of affine isometries of this
effective torus preserving **each** observed probability
function. It is finite. For its strict half-history operator,
without any arithmetic or quadrature hypothesis,
\[
      \boxed{\displaystyle
       \#\{j:\lambda_j(D)\ge e^{-u}\}\ \sim\
           \frac{V}{|\mathfrak G|}
                            \left(\frac{u}{2\tau}\right)^{k/3}.}
                                                                  \tag{HS31}
\]
The signed, uniform and identical-factor probability approximation
statements of HT also hold. In particular the entire finite-alphabet
torus case is governed by the velocity action and **the actual
finite isometry group** of the observations. The simple spectrum
argument of §11 is optional once the following automatic-seed
argument and HW are used.

### Generic horizontal velocities see every Fourier coefficient

This is the finite-alphabet form of
[CT6, the reduced torus lemma](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/clock-tests.md).
We include the proof to show why the common symmetry group of
the alphabet suffices even when no individual mark has the
required separating property.

Let \(\mathcal A\) be the real unital algebra generated from the
marks by products and the gradient pairing \(\Gamma\) of the
flat metric. It is generated by a countable family of trigonometric
polynomial expressions. Let \(r\) be its maximal gradient rank.
Choose \(r\) functions \(h_1,\ldots,h_r\) whose differentials
are independent on a nonempty open set. By maximality every
member of \(\mathcal A\) is locally an analytic function of
\(h=(h_i)\) there, by analytic submersion coordinates.
In particular
\[
                     \Gamma(h_i,h_j)=G_{ij}(h)
\]
with \(G\) positive definite. Take one real linear combination
\(f\) of the marks whose nonzero Fourier support is the full
set \(S\), possible by avoiding finitely many hyperplanes.

At a generic point \(x\) of this open patch the numbers
\[
                  p(\nabla f(x)),\qquad p\in S\cup\{0\},
\]
are pairwise distinct. Indeed a nonzero difference \(v=p-p'\)
would vanish identically on \(\nabla f\) only if the derivative
of \(f\) along the constant vector dual to \(v\) vanished
identically. By uniqueness of Fourier coefficients this would
make \(v\) orthogonal to every element of \(S\), impossible
since they span the effective space. Each excluded equality
is analytic with empty interior.

For nearby \(y\) in the same local \(h\)-fiber as this \(x\),
the functions
\[
                         t\mapsto f(y+t\nabla f(y))
\]
coincide for small \(t\). To verify this, write \(f=F(h)\)
and start the differential equations
\[
  \dot y=\sum_i z_i\nabla h_i(y),\qquad
  \dot z_j=-\tfrac12\sum_{i,l}z_i z_l\partial_jG_{il}(h(y)),
                      \qquad z(0)=dF(h(y(0))).
\]
Then \(\dot h=G(h)z\), so the projected trajectory depends
only on the initial \(h\). The acceleration of \(y\) vanishes.
Indeed the Hessian terms in the derivative of \(\dot y\)
sum to \(\tfrac12\sum_{i,l} z_i z_l\nabla G_{il}(h(y))\)
by symmetry in \(i,l\), canceled by the terms from \(\dot z\).
Thus this is exactly the indicated straight line on the flat
cover.

Its scalar signal is a finite exponential polynomial in \(t\).
The distinct frequencies at \(x\) remain in disjoint fixed
neighborhoods for \(y\) close. Equality on a small interval,
by linear independence of exponentials, therefore gives equality
of the individual amplitudes
\(\widehat f(p)e^{ip(y)}=\widehat f(p)e^{ip(x)}\)
for all \(p\in S\). Since these characters generate the lattice,
\(x=y\). A local fiber of dimension \(k-r>0\) is impossible.
Thus \(r=k\). In particular a single scalar of full Fourier
support already has full gradient-algebra rank on this quotient.

### The only generic identifications are affine isometries

Choose a full rank tuple \(h\) as above. Its regular set has
full measure by analyticity. If \(x,x'\) in this set agree on
all gradient-algebra expressions, the analytic germs of every
expression as a function of \(h\) agree at these two points.
Indeed each first derivative in these coordinates is given by
\[
            \partial_{h_j}u
                  =\sum_i (G^{-1})_{ji}\Gamma(h_i,u).
\]
Repeated differentiation expresses every derivative rationally
in the same algebra with denominators powers of \(\det G\),
which is nonzero at the two points. Analyticity gives the
asserted germ equality. Applying it to the finitely many
\(G_{ij}\)'s and the marks shows that the map matching the
two local \(h\)-charts is an isometry preserving all marks.
Lift to the flat space. A local Euclidean isometry is affine,
for example by its preservation of geodesics. Its affine
extension to the entire cover preserves every mark by analytic
continuation. Comparing Fourier coefficients there shows that
its linear part acts by a permutation of the finite joint support
on the dual side. It therefore preserves \(\Lambda\) and descends
to the effective torus.

Conversely these isometries preserve the gradient algebra.
There are only finitely many possible linear parts since
\(S\) spans. For each there is at most one translation, as a
translation preserving all marks would fix the phases of all
generating frequencies. This proves finiteness and the generic
orbit assertion. Both the group and the local comparison use
the actual marks. A permutation of the alphabet need not be
in this group.

### Exact preparation and the action law

As in §9 the finite preparation space is stable under
multiplication by the marks and under \(L=-\log K/\tau\)
by finite interpolation. Every preparation is a finite
trigonometric polynomial. The double commutator implies that
multiplication by every gradient-algebra expression preserves
this space. The generic separation just proved gives
\[
         \overline{\operatorname{ran} B}
                         =L^2(\mathbb T_\Lambda)^{\mathfrak G}.
\]
For the inclusion from right to left, select Borel representatives
in the regular set of the finite group quotient and apply
the countable coordinate map of the gradient algebra there.
Its inverse on the image is Borel. Polynomials in finitely
many bounded coordinates are dense in \(L^2\) of that image
law, giving the inclusion. Invariance gives the other direction.
Every invariant finite polynomial is prepared **exactly** by
projecting to finitely many spectral eigenspaces as in §9.

Let \(P_{\mathfrak G}\) denote averaging over \(\mathfrak G\).
Use the normalized nonzero orbit vectors obtained by projecting
the characters. Away from the fixed subspaces of the nonidentity
linear parts all orbits have size \(|\mathfrak G|\), and
\(\|P_{\mathfrak G}e_m\|=|\mathfrak G|^{-1/2}\). In particular
there is no stabilizer cancellation there. The exceptional
labels in any ball of radius \(O(R)\) are \(O(1+R^{k-1})\).
The action is constant along each orbit, since both the moves
and the quadratic form are preserved.

For the lower bound choose the approximating polygons of
§11 with the following additional genericity conditions.
All nonzero vertices and the initial ray avoid the fixed
subspaces, and each segment is transverse to every wall.
For the latter it suffices to exclude displacements parallel
to a wall when perturbing the rational vertices. This is a
finite collection of proper conditions even for a rational
quadratic form. The first segment outside an initial bounded
anchor can be arranged as in §11. Intersections of distinct
walls away from the origin are avoided as there. Use HB off
the wall strips and HW inside them. The number of crossing
pieces and their lengths are bounded for the fixed approximating
list by transversality of the net displacements of the repeated
words. Choose the seed at the end of the initial rounded
portion with trivial stabilizer, possible for a long enough
fixed initial length by its generic ray. Use the preparation
of \(P_{\mathfrak G}e_m\) at this seed.

To check the use of HW in the presence of symmetries, first
compose the entire formal test from the single unprojected
initial label, temporarily supposing that label given.
The proof of HW uses linear combinations from this same
incoming label, so also gives a single linear test operator.
That operator commutes with \(P_{\mathfrak G}\), as do the
tests in HB and the ordinary separated steps. Apply it to the
prepared projection of the initial label. The result is exactly
the projection of the target, even if an intermediate orbit
has a stabilizer or some intermediate projected vectors vanish.
We never divide by an intermediate projected norm. At both
ends the normalizing norms agree after deleting the exceptional
final directions. This establishes the required projected
dual test with the same cost as in §11. In rank one the
straight path already suffices.

The upper estimate follows from the character bound (PC5)
and orbit invariance. The lower test matrix, orbit count,
and the positive quadrature argument of §§2 and 10 now
give (HS31). All tests used one fixed heat tick. Thus no
loss of heat spectral simplicity invalidates the leading
asymptotic, and no direction-wise observation alphabet
is required.

### Consequences for intrinsic recognition

In the finite trigonometric class, (HS31) alone recovers
\(k\) as three times the growth exponent in logarithmic
precision. This is also the least smooth dimension among
ordinary closed connected heat competitors with the same
stationary words at the fixed tick and smooth marks. The
effective torus attains the bound. For the lower bound, the
common half-word Gram isometry intertwines the heat step by
insertion of blanks, and multiplication by marks by canceling
one injective heat step as in
[the one-tick height proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-height.md).
Explicitly each closed reached space reduces its self-adjoint
heat step. If the heat image of a multiplied vector lies
there, injectivity on the orthogonal complement puts the
multiplied vector itself there. The heat logarithm is
intertwined on its domain by spectral calculus. The double
commutator therefore transfers every gradient expression and
its products, working with the time-scaled generator in common
units. Smooth functions on a closed manifold allow these
fixed differential lists on the smooth preparations. The Gram
determinant of the \(k\) independent gradients in §13 has
positive integral on the reference and hence on the competitor.
A smaller smooth dimension is impossible.

Within finite trigonometric presentations the full stationary
law even identifies the effective time-scaled flat torus with
its marks up to isometry. Indeed the joint values of the
countable gradient-algebra expressions have the same probability
law, since each finite tuple is compactly supported and all
its moments agree. Choose points in the two tori with equal
joint values and a common nonzero \(k\)-rank determinant.
The derivative and analytic continuation argument of §13 gives
a Euclidean isometry carrying one marked lift to the other.
Its linear part transports their generating frequency sets,
hence their full effective lattices, so it descends to the
required isometry. Conversely such an isometry gives all the
words. In particular the volume and symmetry data used in
(HS31) can be interpreted without a preferred labeling of
the hidden torus. This identification uses the words in
addition to the two-half eigenvalues.

For the directed and reversible comparison models of
[CC6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md), the
full-rank test applies on the effective torus. Thus the same
recovered integer \(k\) gives lower bounds \(k\) under directed
stationary concentration and \(k+1\) under reversibility alone,
with the model hypotheses of that test. The heavy-site
asymptotic from (HS31) instead uses neither hypothesis.

## 14. How many observations are needed at a prescribed precision?

There are two parameters in the rank test, the number of
letters available on each side and the error tolerance. We
can determine their joint asymptotic throughout the full
finite-torus case, even when the alphabet has no separately
readable characters. Let \(P_m^{\rm obs}\) be conditional
expectation onto the first \(m\) letters of a half history,
and
\[
                 D^{[m]}=P_m^{\rm obs} D P_m^{\rm obs}.
\]
This finite-rank operator is determined by the observed
two-word table and its two marginals. Define the finite-duration
action
\[
          A_t(x)=\inf_{\substack{\gamma(0)=0,\ \gamma(t)=x\\
                                      \dot\gamma\in C}}
                                 \int_0^t Q(\gamma(s))\,ds,
\]
with value \(+\infty\) outside \(tC\). Since zero speed is
allowed, waiting at the origin makes this the same as a
duration bound \(t\). Let \(A_\infty=A\).

**Theorem HF.** If \(m/u^{1/3}\to t\in(0,\infty]\), then
\[
     \lim_{u\to\infty}u^{-k/3}
         \#\{j:\lambda_j(D^{[m]})\ge e^{-u}\}
      =\frac{|\{x: A_t(x)\le1/(2\tau)\}|}{|\mathfrak G|}.       \tag{HS32}
\]
The corresponding signed product and identical-factor mixture
counts have the same limit. Additionally
\[
     \lim_{m\to\infty}m^{-k}\operatorname{rank}D^{[m]}
                 =\frac{|C|}{|\mathfrak G|}.                    \tag{HS33}
\]
When \(m\to\infty\) and \(u/m^3\to\infty\), the left hand count
in (HS32) divided by \(m^k\) has exactly the limit (HS33),
also for the approximation problems.

**Proof.** For finite positive \(t\), \(A_t\) is convex in the
endpoint by mixing feasible paths and using convexity of \(Q\).
It is lower semicontinuous by compactness of the uniformly
Lipschitz paths, continuous on the interior of \(tC\), and
\(A_t(\alpha x)\le\alpha^3 A_t(x)\) for \(0\le\alpha\le1\),
by scaling both space and time and waiting at zero. Thus
positive level sets have zero volume by radial integration,
and the boundary of the domain is null as well.

Write \(R=u^{1/3}\). A nonzero Fourier path of a length-\(m\)
word ends in \(mC\). For \(m/R\) bounded, interpolate its
vertices linearly at times \(j/R\), dividing them by \(R\).
The difference between its discrete cost divided by \(R^3\)
and its interpolated integral is \(O(1/R)\), uniformly for
all paths. Hence the lower bound on the cost is
\(R^3 A_{m/R}(p/R)-O(R^2)\). Iterating the normalized recursion
for the finite words as in (HS24) gives the corresponding upper
column bound, with at most \(O(m)\) in the log from branching.
For any fixed positive slack \(\eta\), use \(m/R\le t+\eta\)
and retain the lattice points in
\[
                 \{p:A_{t+\eta}(p/R)\le(1+\eta)/(2\tau)\}.
\]
The uniform truncation error is \(o(e^{-u})\). Orbit counting
gives the upper estimate on decreasing \(\eta\), since these
sets in scaled space decrease to the target by compactness
of paths with converging durations. The identical-factor
construction of HC applies also to this truncation. All
sufficiently low orbit modes are retained, and any selected
higher modes can be kept in their original increasing-action
order in the summable tail estimate. Project the resulting
densities onto the observed cylinders. This preserves the
marginals and positivity and cannot increase the uniform
error.

For the lower estimate consider any compact set inside
\(\{x\in\operatorname{int}(tC): A_t(x)<1/(2\tau)\}\)
away from zero, walls and the fixed subspaces. At each point
there is a feasible path with both a strict cost margin and
a strict time margin. Indeed if necessary shorten a feasible
time-\(t\) path by mixing its velocity first with the constant
straight velocity \(x/t\), which lies in the interior of \(C\).
This leaves the endpoint unchanged, changes the action
continuously and creates a uniform speed margin, permitting
slight compression of the duration. Rational approximation,
endpoint correction and block scheduling of §§11–13 can now
be made with strict margins both in action and time on a
neighborhood of each point, scaling space by \(R\). The extra
fraction of ticks is at most \((b-1)/L\) plus bounded-end
costs divided by \(R\), with the crossing detours of fixed
length for the chosen approximants. Compactness gives a
finite list of neighborhoods and schedules. For every
lattice point in this scaled compact set the tests fit into
\(m\) letters eventually, and their log costs have a common
strict margin below \(u/2\). Use compact sets consisting of
finite unions of closed boxes and exhaust in volume. This
proves (HS32) by the finite identity test.

At \(t=\infty\) the full operator gives the upper bound.
Every fixed finite duration gives a lower bound by the result
just proved. Their sublevel volumes increase to the unbounded
duration answer, ignoring the null boundary. For (HS33) the
upper bound is the number of orbit representatives in \(mC\).
On compact subsets of the interior of \(C\) with the same
exceptional planes removed, a straight path fits with strict
time margin at scale \(m\), and the same construction prepares
all the orbit vectors in time \(m\) with cost at most \(e^{C' m^3}\).
This gives the lower bound for the rank and also for the
stated high-precision regime. For the corresponding exact
upper approximation count use the coordinate construction
on all labels in \(mC\) and project to \(m\) letters. No
column outside \(mC\) survives. This completes HF.

### Height products and identifiable combinations

For HP the same formulas hold on the positive orthant, with
\(Q\) containing the tick and hence the action threshold \(1/2\).
The domain restriction at finite \(t\) is
\(\sum x_i\le t\), \(x_i\ge0\), and \(A_t=A\) there because
the path in §10 already has minimum duration. The preceding
upper proof uses the product basis and the lower proof uses
(HS27) with strict margins. In particular the exact column
growth constant is
\[
                 \lim_{m\to\infty}m^{-k}\operatorname{rank}D^{[m]}
                           =1/(k!\,|\mathfrak G|).               \tag{HS34}
\]
Thus the measured length growth alone detects the permutation
group order in the one-scalar product class after recovering
\(k\). The leading precision asymptotic then gives the action
volume independently of that order.

## 15. Recovering every individual heat scale from the profile

**Theorem HI.** In the one-scalar product of round heights of
HP, the two-parameter asymptotic rank profile in §14 recovers
the full unordered list \(w_1,\ldots,w_k\), including repeated
values. No genericity of the scales or of their subset sums
is required. The same conclusion holds for coordinate
quadratures on rectangular tori. The groups and individual
marks need not be given to the observer.

**Proof.** Divide the finite-precision count at length \(m\)
by the full rank at the same length, and take \(u=2a m^3\)
for any \(a>0\). Equations (HS32)–(HS34) identify the limiting
fraction with the probability of \(A(x)\le a\) for a point
uniform in
\[
                    \{x_i\ge0:\ \sum_i x_i\le1\}.
\]
In particular the orbit factor cancels. In the torus
quadrature version the full sum-norm ball gives the same
distribution on absolute values. The costs here include the
tick in \(w_i\), using \(\tau Q\) instead of \(Q\) in the
torus formula when needed. Write \(x=R X\), where \(X\) is
uniform on \(\sum_i X_i=1,\ X_i\ge0\), independently of
\(R\) with distribution function \(r^k\) on \([0,1]\).
By homogeneity the law of
\[
                                Z=3 A(X)
\]
is known. For example its \(j\)-th moment is
\(3^j(k+3j)/k\) times the corresponding moment of \(A(x)\),
and compactly supported laws are determined by their moments.
For \(k=1\), \(Z=w_1\) is constant.

### Chambers and vertex values

Put \(u_i=1/w_i\). For a chosen permutation relabel so that
\(\lambda_i=X_i/u_i\) are in nondecreasing order. Define
\[
     c_i=\sum_{j=i}^k u_j,\quad a_i=1/c_i,\quad
     z_i=1-\sum_{j=1}^i c_j(\lambda_j-\lambda_{j-1}),
                         \qquad \lambda_0=0 .
\]
On this chamber the new coordinates are uniform on the simplex
\(1\ge z_1\ge\cdots\ge z_{k-1}\ge0\), up to the fixed positive
weight of the chamber. Indeed the quantities
\(c_j(\lambda_j-\lambda_{j-1})\) are nonnegative with sum one
and the affine change is nonsingular. We have exactly
\[
                 Z=a_1+\sum_{i=1}^{k-1}(a_{i+1}-a_i)z_i^3 .
                                                                  \tag{HS35}
\]
To verify this, let \(s\) be the forward sum coordinate
along the minimizing path. The energy begins at \(s^2/c_1\).
As each coordinate \(i\) saturates at \(s=1-z_i\), the
second derivative changes from \(2/c_i\) to \(2/c_{i+1}\).
The value and first derivative are continuous there by the
capped-coordinate formula of §10, since the free weighted
coordinates agree. Thus add the term
\((a_{i+1}-a_i)(s-1+z_i)_+^2\). Integrating from zero to one
gives (HS35).

Each face of this ordered simplex is described by coordinates
fixed at the ends or grouped into consecutive equal batches.
Unless it is a vertex, some free batch has value strictly
between zero and one in the relative interior. Its derivative
in (HS35) is strictly positive. Thus the distribution function
of \(Z\) is smooth away from the finitely many vertex values
\(a_i\) in the chambers. More explicitly, at a point in such
a face take a vector tangent to the face on which the derivative
is nonzero. In a small neighborhood translation in this
direction preserves all the active linear face inequalities
and the other inequalities remain strict. Use the value of
\(Z\) in place of this coordinate and a smooth cutoff. Integration
of the compactly supported smooth density over the fixed
transverse cone has all derivatives. A finite partition gives
the assertion away from vertex neighborhoods.

### A nonsmooth order that survives all coincidences

At the vertex with value \(a_i\) the first \(l=i-1\) entries
of \(z\) equal one, the other \(h=k-i\) entries equal zero.
Put \(d_j=a_{j+1}-a_j>0\). In a neighborhood of this vertex
use \(t_j=1-z_j^3\) for the first group and \(v_j=z_j\)
for the second. Then the exact displacement of the value is
\[
       Z-a_i=-U+V,\qquad
         U=\sum_{j<i}d_j t_j,\qquad
         V=\sum_{j\ge i}d_j v_j^3 .
\]
The local cone is the product of two ordered nonnegative cones.
The volume element has a strictly positive analytic factor
depending on the first group alone. Use a cutoff which is
a product of smooth functions of \(U,V\), equal to one
near zero. On the two separate half-lines, for \(l,h>0\),
the resulting factors of the density near zero are
\[
                    U^{l-1} H(U),\qquad C V^{h/3-1},
                          \quad H(0)>0,\quad C>0 .
\]
For the first assertion scale a compact linear section of the
ordered cone and integrate the analytic Jacobian. For the
second use exact degree-three homogeneity. The cutoffs can
be incorporated in these factors.

Write \(\lambda=h/3\). The contribution to the density at
\(a_i+t\) for \(l,h>0\) is the integral of these two factors
at \(U=V-t\) over \(V\ge\max(0,t)\). Extend the first smooth
factor to a compactly supported function through negative
arguments and extend the lower integration limit to zero.
The extended integral is smooth in \(t\). For \(t>0\) subtract
the integral over \(0<V<t\), whose leading term including the
minus sign is
\[
                  (-1)^l C H(0)\,\mathrm B(\lambda,l)
                                   t^{l+\lambda-1}.
\]
The correction is this power times an analytic factor near
zero by the change \(V=ts\). After integration, the chamber's
distribution function thus has a smooth part and a one-sided
leading term
\[
             (-1)^l c\,t_+^{\,l+h/3}(1+O(t)),\qquad c>0 .      \tag{HS36}
\]
For \(l=0\) this follows at the minimum directly by homogeneity.
For \(h=0\) the local contribution at the maximum is a constant
minus \(c(-t)_+^l(1+O(t))\) with analytic factor. Moving its
smooth continuation into the smooth part gives exactly the sign
and exponent in (HS36) also here.

The set of all vertex values is
\[
                 \left\{\frac1{\sum_{i\in I}u_i}:
                                  \varnothing\ne I\subset[1,k]\right\}.
\]
For a suffix of cardinality \(m\), (HS36) has exponent
\[
                        \beta_m=k-m+(m-1)/3.
\]
These numbers strictly decrease with \(m\). When vertex values
coincide, take the **largest** cardinality among the subsets
giving that value. Its power is strictly the lowest and all
terms at that power have the same sign. The chamber weights
are positive. There is therefore no cancellation, even when
that leading power is an integer. Intrinsically it is the
supremum of the exponents \(\beta\) for which the distribution
function near that value equals a polynomial in the displacement
plus \(O(|t|^\beta)\). A one-sided integer power still has
that finite order because no common polynomial can remove it
on both sides. Smooth points have infinite order.

### Reading the scales

We have recovered every distinct nonempty subset sum \(s\)
and the largest cardinality \(m(s)\) giving it. Multiplicities
of the sums themselves are unnecessary. Let \(u_{(i)}\) be
the increasing rearrangement of the positive \(u_i\)'s.
For each \(j=1,\ldots,k\),
\[
                    \sum_{i=1}^j u_{(i)}
                           =\min\{s:m(s)\ge j\}.               \tag{HS37}
\]
A sum of at least \(j\) positive entries cannot be smaller,
and the indicated \(j\) entries give equality. Subtract
successive results and take reciprocals. This proves HI.
In particular it is not necessary to infer the axes of the
measured scalar from labeled coordinate observations before
reading the heat scales.

## 16. Recovering all sphere dimensions, including coincidences

There is a second inversion using only spectra. Besides the
length-precision profile of HI, use the unlabeled positive
eigenvalue lists for the two infinite halves at each integer
central omission \(g\ge1\). No common eigenbasis across omissions
is needed. Distinct observations may have identical amplitudes,
energies, heat scales or dimensions.

**Theorem HD.** In the one-scalar product of round heights in
§9 these data determine the multiset
\[
                                 \{(w_i,d_i):1\le i\le k\}
                                                                  \tag{HS38}
\]
with multiplicities. In particular they determine the dimension
\(\sum_i d_i\) of that product of spheres even when many
permutation symmetries are present. This assertion identifies
the factors in the specified presentation class. It does not
presume arbitrary smooth realizations are products.

### Reading the reached heat spectrum

On the reached Hilbert space let the ascending one-step energy
list be \(E_0,E_1,\ldots\), with multiplicity. Then
\[
                  E_j=\lim_{g\to\infty}
                               \frac{-\log\lambda_j(D_g)}{g-1}.
                                                                  \tag{HS39}
\]
In fact \(D_g=T K^{g-1} T^*\) with \(T=B^*\) injective on
that space. Truncation to the first \(j\) directions gives the
upper eigenvalue bound \(\|T\|^2 e^{-(g-1)E_j}\). Keeping the
first \(j+1\) terms gives the lower bound \(c_j e^{-(g-1)E_j}\)
by positivity of the other summands, where \(c_j>0\) is the
smallest eigenvalue of the Gram matrix of those fixed images.
Taking the limit proves (HS39) even in a repeated energy block.

By HR the reached heat trace
\[
                         F(t)=\sum_j e^{-t E_j}
\]
is a product over groups of identical triples \((w,d,c)\).
For a group of size \(m\) its factor is
\[
   \frac{1}{m!}\sum_{\pi\in S_m}
              \prod_{\gamma\ {\rm cycle\ of}\ \pi} Z_{w,d}(|\gamma|t),
 \qquad
   Z_{w,d}(t)=\sum_{n=0}^\infty e^{-wt n(n+d-1)}.                 \tag{HS40}
\]
Indeed average permutations to project onto the symmetric
product labels. A fixed label is constant along each cycle.
The trace \(F\) counts one basis vector per orbit, retaining
different orbits of the same energy separately.

### Separating the exponential parameters

Write \(b=(d-1)/2\) and \(\delta=0\) or \(1/2\) according as
\(d\) is odd or even. Define
\[
 \begin{split}
 A_{w,\delta}(s)&=\frac{\sqrt\pi}{2\sqrt w}
       \sum_{n\in\mathbb Z} e^{2\pi i n\delta}
                                      e^{-\pi^2 n^2/(w s)},\\
 H_{w,d}(t)&=
 \begin{cases}
     -1/2,&d=1,\\
     1/2+\sum_{j=1}^{b-1}e^{-w j^2 t},& d\ge3\text{ odd},\\
     \sum_{j=0}^{b-3/2} e^{-w(j+1/2)^2 t},&d\text{ even}.
 \end{cases}
 \end{split}
\]
An upper bound below the starting index gives the empty sum.
By completing the square and applying the Gaussian Fourier
series to the full shifted lattice,
\[
        Z_{w,d}(t)=e^{w b^2 t}
                   \big(t^{-1/2}A_{w,\delta}(t)-H_{w,d}(t)\big).
                                                                  \tag{HS41}
\]
For clarity the Gaussian identity follows by periodizing
\(e^{-wt x^2}\) on the line. Its \(n\)-th Fourier coefficient
is \(\sqrt{\pi/(wt)}e^{-\pi^2 n^2/(wt)}\). The half-lattice
correction is the stated \(H\), including the sign at \(d=1\).

Consider two presentations giving the same data. We have
the same \(k\) and unordered \(w_i\) by HI. In (HS40) replace
**every** \(Z_{w,d}(r t)\) by
\[
       e^{r w b^2 t}\big(X A_{r w,\delta}(s)-H_{r w,d}(t)\big).
\]
The resulting degree-\(k\) polynomials in \(X\) must agree
identically for every \(s,t>0\), regarded as independent
parameters. To check this, first set \(s=t,\ X=t^{-1/2}\) and
expand the absolutely convergent Gaussian series. The difference
of the two traces has an expansion
\[
          \sum_{\alpha\ge0} e^{-\alpha/t}
                      \sum_{j=0}^k t^{-j/2}p_{\alpha,j}(t)
\]
where each \(p_{\alpha,j}\) is a finite exponential polynomial
with real exponents. The \(\alpha\)'s are locally finite sums
of a bounded number of positive multiples of integer squares,
including zero. Their coefficient counts have at most polynomial
growth, since there are only finitely many factors and scales.
If there were a first \(\alpha\) with nonzero inner function,
that function would be exponentially small as \(t\downarrow0\)
by the strictly larger next exponent. But it is analytic in
\(\sqrt t\) after multiplication by \(t^{k/2}\), hence would
vanish identically. Thus every inner function is identically
zero. The functions \(t^{-j/2}e^{\beta t}\) at distinct pairs
\((j,\beta)\) are linearly independent in finite sums, by
successively isolating the largest exponential and then
largest power at \(+\infty\). Therefore every \(p_{\alpha,j}\)
vanishes separately. Restoring \(e^{-\alpha/s}\) and \(X^j\)
proves the polynomial identity. The independent variables
are a consequence of the observed trace equality, not extra
experiments.

### The leading coefficient identifies parity by scale

The leading coefficient comes solely from the identity
permutations. It equals
\[
        e^{t\sum_i w_i b_i^2}
                    \frac{\prod_i A_{w_i,\delta_i}(s)}
                         {\prod_{\rm groups} m!}.
\]
Normalize it by its limit at \(s\downarrow0\) for each fixed
\(t\). The resulting product of the signed Gaussian series
without prefactors determines the two parity counts at each
known \(w\). Indeed the smallest nonzero exponent is tested
at \(\pi^2/w_{\max}\) in the variable \(1/s\). Its coefficient
is twice the difference between the odd and even counts at
that scale, allowing zero. Together with the known total
multiplicity this gives both counts. Divide out all factors
at that scale and repeat. Positivity of each series for
positive \(s\) follows also from the periodized Gaussian.

### The second coefficient gives the positive missing exponents

Take the coefficient of \(X^{k-1}\) divided by the leading
coefficient. Its contribution from the identity permutations is
\[
                   -\sum_i H_{w_i,d_i}(t)/A_{w_i,\delta_i}(s).
\]
The only other permutations are single transpositions,
whose relative contribution is independent of \(t\).
Subtract the limit as \(t\to\infty\) to discard these terms
and all constants in \(H\). Thus the following function of two
independent variables is determined.
\[
          \sum_i \frac{H_{w_i,d_i}(t)-H_{w_i,d_i}(\infty)}
                                {A_{w_i,\delta_i}(s)} .          \tag{HS42}
\]
The finitely many functions \(1/A_{w,\delta}(s)\) for distinct
pairs \((w,\delta)\) are linearly independent. In fact
\[
           A_{w,\delta}(s)/\sqrt s
                     =\tfrac12\sum_{j\in\mathbb Z}
                                   e^{-w(j+\delta)^2s}.
\]
As \(s\to\infty\), the reciprocals with \(\delta=1/2\)
have asymptotic \(s^{-1/2}e^{w s/4}\), while the others
are \(O(s^{-1/2})\). Remove the half-integer cases in
decreasing \(w\) order. For the remaining \(\delta=0\)
terms, as \(s\downarrow0\) their expansions are
\[
        \frac{2\sqrt w}{\sqrt\pi}
                   \left(1-2e^{-\pi^2/(w s)}
                                   +O(e^{-2\pi^2/(w s)})\right).
\]
In a vanishing relation the constants cancel, and the first
nonconstant term isolates the largest remaining \(w\).
Repeat to obtain independence.

Consequently at each \(w\), among the even dimensions we
recover for every integer \(j\ge0\) the number of \(d_i\)
at least \(2j+4\), by the coefficient of
\(e^{-w(j+1/2)^2t}\) in their sum. Among the odd dimensions
we recover for every integer \(j\ge1\) the number of \(d_i\)
at least \(2j+3\), by the coefficient of \(e^{-w j^2 t}\).
Together with parity, this leaves only the division between
dimensions one and three. A separate argument is useful here because
the constant part of \(H\) mixes with the transposition
contribution, and coincidences of scales would matter.

### A moving root distinguishes one from three

Divide out \(e^{t\sum_i w_i b_i^2}\), whose exponent is known
from the leading coefficient. Take \(t\to\infty\) with \(s,X\)
fixed, and use the new indeterminate \(z=X\sqrt s\).
Allowing scalar factors independent of \(z\), consider the
roots as \(s\to\infty\). In the cycle polynomial (HS40) a
cycle of length \(r\) now contributes
\[
              z\,\frac{A_{r w,\delta}(s)}{\sqrt s}
                                        -H_{r w,d}(\infty).
\]
For an even-dimensional group this is
\(z e^{-r w s/4}(1+o(1))\). After a common factor \(e^{-m w s/4}\)
on a group of size \(m\), its polynomial therefore tends
coefficientwise to
\[
                           z(z+1)\cdots(z+m-1)/m! .
\]
For a group with \(d=1\) the limiting polynomial is the same
rising factorial evaluated at \((z+1)/2\). Neither has a root
near \(z=1\). For an odd group with \(d\ge3\) its limit is
the rising factorial evaluated at \((z-1)/2\), with one simple
root there and derivative \(1/(2m)\). These factorial formulas
follow by inserting one new index in a permutation, either
as a singleton or after any one of the existing indices.

For the odd group with \(d\ge3\) evaluate its actual polynomial
at \(z=1\). Every cycle of length \(r\) contributes
\(\sum_{j\ge1}e^{-r w j^2s}\) there. Thus **every** permutation
contributes \(e^{-m w s}(1+o(1))\) before the averaging.
The simple root near one is real and satisfies
\[
                        z_m(s)=1-2m e^{-m w s}(1+o(1)).         \tag{HS43}
\]
This follows by the mean value theorem and coefficientwise
derivative convergence near the simple root. There are no
further roots approaching one, by the limiting polynomials
above with their nonvanishing leading coefficients.
Sort the finitely many positive displacements \(1-z_m(s)\)
for large \(s\). Each exponential rate gives \(m w\) and
its leading coefficient gives \(2m\). Ties of both numbers
contribute with their multiplicities. This identifies the
total number of odd dimensions at least three at each \(w\)
by summing the recovered \(m\)'s. Combining with (HS42)
and the parity counts recovers the exact dimension counts
at that \(w\), including one and three. This completes HD.

## 17. The unmarked gap tables even recover the scalar amplitudes

Consider the symmetric binary channel
\[
                    a_\pm=(1\pm f)/2,\qquad
                   f=\sum_i c_i y_i,\quad c_i>0 ,
\]
where the coefficients make the two probabilities nonnegative.
The one-sided symbol is fair. Besides the unmarked spectra in HD,
allow finite mirror-image lists of \(m\) readings on each side,
with arbitrary positive integer gaps \(r_1,\ldots,r_{m-1}\)
inside the list, numbered **from the far end toward the cut**.
Set \(r_m=1\) for the step nearest the cut. Use the same
central omission \(g\ge1\) as before, and record just the
**trace** of each such two-half operator. No eigenvector
identifications or symbol labels between experiments are needed.

**Theorem HM.** These data determine the full sign word law
and the entire multiset of active triples \((w_i,d_i,c_i)\).
Conversely these triples determine the law and all the data.
This is an additional set of unmarked spectral tests beyond
the two-parameter asymptotic profile of HI. They use integer
waits at the same tick and can all be formed from the ordinary
stationary sign law.

### Two high energies remove an unknown normalization

For a schedule \(\mathbf r\), let
\[
       \mathcal N_m(\mathbf r)=4^{-m}
                           \sum_{s\in\{-,+\}^m}1/\nu_{\mathbf r}[s],
\]
where \(\nu_{\mathbf r}\) is its sign-word distribution.
All these probabilities are positive by heat positivity.
Expand the given trace as a function of \(g\),
\[
 \operatorname{tr}D_g^{[m,\mathbf r]}
     =\sum_\lambda e^{-(g-1)\lambda}
                      \sum_s\frac{\|P_\lambda a_s\|^2}
                                       {\nu_{\mathbf r}[s]}.    \tag{HS44}
\]
Here \(a_s\) is the conditional word probability given the
present hidden state, obtained by successively multiplying
by each probability and applying \(K^{r_j}\), starting
at the far end. This reuses \(a_s\) for a whole word of
probabilities. The projection \(P_\lambda\) is onto the
numerical energy space. Formula (HS44) follows by the
orthonormal basis of normalized cylinder indicators. It is a
finite exponential sum, of which the coefficients at each
known energy are determined by interpolation, including zero
coefficients. At \(m=1\), for each first energy \(\lambda>0\),
the coefficient is
\[
               e^{-2\lambda}V_\lambda,\qquad
        V_\lambda=\sum_{i:w_i d_i=\lambda}v_i,\qquad
                       v_i=c_i^2/(d_i+1).
\]

Let \((w_*,d_*)\) be the largest pair in lexicographic order,
\(I_*\) its index set, \(E_*(n)=w_* n(n+d_*-1)\), and
\(\lambda_*=w_*d_*\). These pairs and the size of \(I_*\)
are known by HD. For all sufficiently large \(m\) consider
the energies
\[
                 E_*(m),\qquad E_*(m-1)+\lambda_* .
\]
Both exceed every energy at total degree less than \(m\).
The first consists at accessible degrees just of a single
coordinate in \(I_*\) at degree \(m\). The second consists
of one \(i\in I_*\) at degree \(m-1\) and a different
coordinate of first energy \(\lambda_*\) at degree one.

For the degree assertion, the energy of every label of total
degree at most \(m-1\) is bounded by \(E_*(m-1)\) for large
\(m\), by convexity and maximizing on the coordinate vertices.
For a degree-\(m\) label at either target, its largest coordinate
must be \(m-l\) with bounded \(l\). Use
\(\sum n_i^2\le m\max n_i\), since the target differs from
\(w_*m^2\) by \(O(m)\). The coordinate has \(w_i=w_*\).
The linear coefficient in \(m\) forces \(d_i-2l=d_*\)
at the first energy and \(d_i-2l=d_*-2\) at the second, with
only finitely many exceptional \(m\) for the bounded list of
possibilities. At the second there is one apparent alternative,
\(l=0,d_i=d_*-2\). Its constant term is zero, whereas
\(E_*(m-1)+\lambda_*\) has constant term \(2w_*>0\).
This proves the assertion, including the possibility that the
second energy is absent.

Write \(P_l=\sum_{i\in I_*}v_i^l\). The two trace coefficients
are
\[
    \mathcal N_m(\mathbf r)\,\alpha_m P_m,\qquad
    \mathcal N_m(\mathbf r)\,\beta_m
                        (V_{\lambda_*}P_{m-1}-P_m),              \tag{HS45}
\]
where \(\alpha_m,\beta_m>0\) are known from the scales and
dimensions and the schedule. Indeed at total degree \(m\)
each multiplication must use its nonconstant part and raise
one degree, yielding the common sign factor
\(2^{-m}\prod_j s_j\). With \(A_l\) the height recurrence
product for dimension \(d_*\),
\[
 \begin{split}
 \alpha_m&=(d_*+1)^m A_m^2
                    \exp\big(-2\sum_j r_j E_*(j)\big),\\
 \beta_m&=(d_*+1)^{m-1}A_{m-1}^2
 \left[\sum_{l=1}^m
   \exp\left(-\sum_j r_j
       \big(E_*(j-1_{\{j\ge l\}})+1_{\{j\ge l\}}\lambda_*\big)\right)
 \right]^2 .
 \end{split}
\]
In the second expression \(l\) is the position of the
exceptional coordinate's sole increase. Its first multiplication
factor squared is exactly \(v_i\) for that coordinate.
Different endpoint labels are orthogonal. Thus numerical
ties require summing the indicated squares and do not identify
different labeled factors.

Taking ratios in (HS45) at one internal schedule for each
large \(m\) determines \(P_{m-1}/P_m\), even when the
second coefficient is zero. All sufficiently late power sums
are therefore known up to a common factor. The finite positive
multiset is known exactly. If two proposed measures on the
positive \(v_i\)'s have proportional late moments, use a
Vandermonde system at the union of their supports to see
that they are proportional themselves. Their common total
multiplicity \(|I_*|\) fixes the factor. Consequently the
first coefficient of (HS45) determines \(\mathcal N_m\)
for **every** schedule and every sufficiently large \(m\).
For smaller \(m\), append enough extra observations with
their gaps tending to infinity. Each becomes an independent
fair sign, leaving the limiting value of \(\mathcal N\)
unchanged. This recovers every finite reciprocal sum.

### From the reciprocal sums to all words

Proceed by induction on the number of observations, simultaneously
over all positive integer gaps. The sign reversal of every
coordinate sends \(f\) to \(-f\), so odd moments vanish.
For even \(m\), suppose all proper submoments are known,
including those on subsequences by adding their skipped gaps.
The Walsh formula leaves just the full moment \(a\) undetermined,
\[
          2^m\nu_{\mathbf r}[s]
                      =H_s+a\prod_{i=1}^m s_i
\]
with \(H_s\) already known. The reciprocal sum yields
\[
              2^{-m}\sum_s (H_s+a\prod_i s_i)^{-1}.              \tag{HS46}
\]
The potential ambiguity of a convex function of \(a\) is
removed by considering separated pairs.

Fix all odd-indexed gaps, inside the pairs of readings.
Let the intervening even-indexed gaps grow independently.
The limiting law is the product of the stationary pair laws
with densities \(1+b_j s_{2j-1}s_{2j}\) relative to fair signs.
Each \(0<b_j<1\) by the nonconstant positive heat correlation
and full sign support. At the limiting value of the moment,
the derivative of (HS46) in \(a\), with all the \(H_s\) fixed,
is
\[
                       -\prod_{j=1}^{m/2}
                                   \frac{-2b_j}{(1-b_j^2)^2},
\]
which is nonzero. For \(m=2\) the first correlation is already
known from (HS44). At larger even \(m\) both candidate moments
must converge to the same product of the \(b_j\)'s. The
derivative is bounded away from zero with fixed sign throughout
the joining interval once all the separating gaps are large.
Thus the two candidate moments are equal on that whole integer
tail box. The convergence is uniform as the minimum separating
gap increases by exponential mixing of the fixed finite products.

Each moment is a finite sum of products of heat eigenvalues
raised to the respective integer gaps, since the degree can
increase only by one per observation. Equality on the tail
box implies equality at **all** positive values of these gaps
by a Vandermonde argument in each coordinate. Since the
within-pair gaps were arbitrary, this completes the induction.

### From the sign law to the active triples

The single-tick transfer of the gradient products, explained
after HU, recovers the joint law of the \(f_j\) in §9.
The meromorphic reconstruction there determines the unordered
values within each \((c,w)\)-group and the two parameters
of that group themselves from almost every jet. To see this
as an identification argument, in two candidate models use the
same full-measure jet by the common law, restricting to generic
points in both. The comparison first gives the common list of
pairs and then the same unordered-coordinate distributions.
The inverse on the sorted generic set is Borel by the countable
jet injection.

For any one such group \(I\) the polynomial
\[
                \mathbb E\prod_{i\in I}(1+z y_i^2)
                             =\prod_{i\in I}(1+z/(d_i+1))
\]
is known from its unordered-coordinate distribution. The identity
uses the independence of the stationary coordinates and their
second moments. Its roots give exactly the dimension multiplicities
within the group. This proves HM. In particular, if the stationary
word law itself is supplied, the last paragraph alone, together
with the gradient jet argument, gives the full triple
classification directly. The argument with (HS44)–(HS46) is
needed when only the unmarked spectral data are supplied.

## 18. A shorter inverse using mirror traces alone

The extra mirror tests of HM are more informative than needed
there. In fact they suffice **without** the other spectra.
This also gives a scalar inverse without a sign-symmetry
assumption.

**Theorem HTra.** Consider a nonconstant binary sensor on any
flat torus with trigonometric probabilities, or a nonconstant
binary affine sensor on an arbitrary product of round heights,
with any constant bias allowed. For every positive integer
central omission and every mirrored internal schedule as in
§17 take just the trace of the normalized two-half joint
operator. These real numbers determine the entire stationary
binary law up to one global interchange of the symbols, even
in comparing the two presentation classes. Within the torus
class this recovers the effective marked torus up to the
isometry of §13 and this interchange. Within the height class
it recovers all active triples and the bias up to the same
ambiguity. The proof separates a high-energy step from an
elementary binary reconstruction.

### Extracting a reciprocal sum by calibrating at separated times

For the binary probabilities \((1\pm f)/2\) allow \(f\) to
have nonzero mean. For every sufficiently large \(m\), the
largest nonzero energy in the trace expansion (HS44) is
\[
                    E_*(m)=a m^2+b m,\qquad a>0,               \tag{HS47}
\]
and its coefficient has the form
\[
              C_m(\mathbf r)=D_m\,
                   \exp\left(-2\sum_{j=1}^m r_j E_*(j)\right)
                                          \mathcal N_m(\mathbf r)
                                                                  \tag{HS48}
\]
for some \(D_m>0\) independent of the schedule. Here
\(E_*(j)\) in the sum denotes the polynomial of (HS47) even
at small \(j\) where it might not be maximal. For heights
this is exactly the first calculation of (HS45), since only
the nonconstant part contributes at total degree \(m\).
For a trigonometric sensor, let \(a\) be the largest one-tick
energy of a nonzero Fourier move. A path of length \(m\)
reaches energy at most \(a m^2\), with equality precisely
when every move is identical and maximal by strict convexity
of the quadratic form. At such a label there is exactly one
contributing path. All the partial energies are \(a j^2\).
Orthogonal summation over the maximal labels proves (HS48)
with \(b=0\).

For each fixed schedule the trace sequence identifies its
finite exponential sum in the omission variable uniquely,
even when the list of energies is not supplied. This follows
by comparing two finite sums on the union of their supports
and using a Vandermonde system. Therefore the eventual
top energies identify \(a,b\), and the top coefficient is
available at every schedule for each sufficiently large
length. Multiply it by the known inverse exponential of
(HS48), then divide the result by its limiting value when
all the internal gaps grow. This gives
\[
     \frac{\mathcal N_m(\mathbf r)}{u^m},\qquad
       u=\tfrac14\left(\frac1p+\frac1{1-p}\right)
                         =\frac1{4p(1-p)},\quad
       p=\Pr\{+\}.                                              \tag{HS49}
\]
Indeed the limiting word law is independent with common
probability \(p\), and the unknown \(D_m\) cancels.
Appending sufficiently many isolated observations as in HM
gives (HS49) at **all** lengths, with no knowledge of \(p\)
yet required.

The one-observation trace across a physical gap of \(h\ge2\)
ticks is \(1+C_h\), where \(C_h\) is the correlation of the
two binary indicators divided by their variance, that is,
their normalized centered covariance. It is strictly positive
for each \(h\) by positivity of the heat spectrum and the
nonconstant sensor, and tends to zero. The pair probabilities
are
\[
           p^2+pq C_h,\quad pq(1-C_h),\quad pq(1-C_h),
                            \quad q^2+pq C_h,\qquad q=1-p.
\]
Direct substitution gives
\[
         \mathcal N_2(h)/u^2=1-4(u-1)C_h+O(C_h^2).
\]
Thus \(u\) itself is determined. Choose the common sign
convention \(p\ge1/2\). This fixes \(p\) and all reciprocal
sums.

### Resolving the odd-order sign when the mean is zero

Use the Walsh induction of (HS46). For \(p\ne1/2\) let
all internal gaps grow, so the limiting joint density is
the product of \(1+(2p-1)s_i\). The derivative of (HS46)
in the unknown full moment there is minus the product of
the one-letter quantities
\[
           \tfrac12\big((1+(2p-1))^{-2}
                         -(1-(2p-1))^{-2}\big)\ne0 .
\]
As in HM this gives equality of the moment at all large gaps,
then at every gap by finite interpolation. No parity assumption
is needed. For \(p=1/2\) all even orders are settled by the
separated-pairs derivative of §17 once proper submoments agree,
even if some proper odd moments are nonzero. At order two
use \(C_h\) directly and interpolate to gap one.

Suppose the odd orders below the first nonvanishing odd
order \(m_0\) are zero. At any odd stage while this is true,
\(H_s\) in (HS46) is invariant under simultaneous sign reversal.
The reciprocal expression is even and strictly convex in the
unknown full moment on the positivity interval. Thus its
absolute value is determined at each schedule. If all lower
odd orders vanish in one model, they vanish in the other
as well by this same argument. At the first nonvanishing
odd order the choice of sign is global, not schedule-dependent.
Indeed the two finite exponential polynomials for the moment
have equal squares on the positive integer lattice. Interpolate
the difference of squares in each gap to obtain equality on
the entire positive real orthant. The two real analytic factors
of the difference of squares cannot have zero product there
unless one factor vanishes identically, by analytic continuation.
Interchange all symbol names in one candidate if needed.

At each larger odd order use a single block of \(m_0\)
symbols with any fixed internal schedule where its moment is
nonzero, and fill the other positions by pairs. At the limit
of infinite gaps between the blocks, the derivative of (HS46)
for the full moment is nonzero. It is minus a product of the
corresponding signed reciprocal-square averages on the blocks.
For the pairs these were computed in §17. For the exceptional
odd block it is nonzero by strict convexity and evenness at
its own order. This gives equality for all sufficiently large
separating gaps. The internal schedule of the odd block can
range over **all** positive integer tuples at which its
moment is nonzero. We explain the extension through its zeros.

First interpolate in the separating gaps, with the admissible
internal ones fixed. Multiply the difference of the two full
moments by the common \(m_0\)-block moment. The product now
vanishes at every positive integer tuple, including all
excluded internal schedules. Interpolate this finite exponential
polynomial in all gaps and use analyticity and the nonzero
factor, as before. This finishes the induction. If no first
nonvanishing odd order exists, the even-order argument alone
with vanishing odd moments already settles the law.

For the height interpretation subtract the recovered mean
of \(f\) before applying the final part of HM. The nonconstant
amplitudes are made positive by independent height reflections.
For tori the effective-space comparison after HU applies
directly. Thus mirror traces alone have the stated identifying
power. They are scalar invariants of many different measured
experiments, not a claim about the spectrum of a single
infinite cut.

## 19. A finite trace reconstruction at one fixed cut

There is a more general statement if one can vary a known
binary postprocessing of the original letters. It needs
neither a torus nor a spectral model. In this experiment the
choice of postprocessing remains labeled, while the numerical
output for each choice is a **single trace**. The unmodified
mirror protocol of §18 and the present one have different data.

Fix a law on two lists of \(m\) symbols, each over a finite
alphabet of size \(a\), with the same marginal word law \(P\)
on both lists in outward order. On list \(j\)'s position \(i\)
use a fresh binary output, independently given the old symbols,
with probability \(z_{i,l}\) of plus for old symbol \(l\).
Use the same array \(z\in(0,1)^{ma}\) on both lists, with
independent randomizations. Let \(R_m(z)\) be the trace of the
normalized joint density operator of the two new lists relative
to their common marginal. It can also be computed directly
as a sum of diagonal joint probabilities divided by the
corresponding marginal probabilities.

**Theorem HPole.** Suppose the graph on the positions \(1,\ldots,m\)
joining marginally dependent pairs of old symbols is connected
(a singleton is allowed), and some position has a real
mean-zero old-symbol test with nonzero correlation against the
same test in its mirror position. Then \(R_m(z)\) determines
the full original marginal table \(P\). It suffices to use a
Cartesian grid of \(2^{m+1}+2\) distinct interior values per
variable, or values on any nonempty open set.

In particular this holds for every nonconstant finite-alphabet
observation of an ordinary heat experiment, at any fixed tick,
with any fixed central omission. No finite heat band,
separation or prescribed hidden coordinates are needed. Indeed
take an old letter with nonconstant conditional probability,
and center its indicator by the observed mean. Its correlation
at each strictly positive time \(t\) is the quadratic form
of the injective positive heat kernel on that nonzero centered
probability, hence strictly positive. This supplies both
assumptions for every length. Thus the family of scalar traces
over all lengths recovers the entire original stationary
word law, to which the smooth recognition and discrete placement
tests can be applied.

**Proof.** Write \(P_+(z)\) for the probability of the all-plus
word after recoding. It is a multihomogeneous polynomial
\[
              P_+(z)=\sum_{w}P[w]\prod_{i=1}^m z_{i,w_i}.        \tag{HS50}
\]
It is irreducible over \(\mathbb R\). Indeed in any product
factorization the total degree in each position's block of
variables adds, and here is exactly one. Thus two nonconstant
factors would depend on disjoint nonempty sets of positions.
Putting the other block of positions at the all-ones vector
in each case identifies the two factors up to constants with
the corresponding marginal polynomials. Since \(P_+(1)=1\),
their product would imply independence across the two groups.
This contradicts connectedness. For \(m=1\) the polynomial
is simply a nonzero linear form.

For every binary word \(s\), substitute \(1-z_{i,l}\) throughout
the indicated position when \(s_i\) is minus. This polynomial
automorphism takes \(P_+\) to another irreducible \(P_s\).
They are distinct up to constants. At the array whose \(i\)-th
block is identically one or zero according to \(s_i\), only
\(P_s\) is nonzero and its value is one. Write \(N_s\) for
the polynomial probability of seeing \(s\) on both lists.
Then
\[
                       R_m(z)=\sum_s N_s(z)/P_s(z).             \tag{HS51}
\]
The all-plus denominator does not divide \(N_+\). To verify
this set every block to the all-ones vector except the tested
position, where it is the mean-zero test vector. The result
is zero in (HS50) and nonzero in \(N_+\) by the assumed
correlation. These substitutions merely test polynomial
divisibility and need not be admissible recodings. By the
same complement automorphisms no \(P_s\) divides its numerator.
Therefore the reduced denominator of (HS51) is precisely
\(\prod_s P_s\) up to a nonzero constant. Reduction modulo
each prime factor leaves only its own summand after a common
denominator is taken.

The denominator degree in each variable is at most \(2^m\)
and the numerator degree at most \(2^m+1\). Equality on the
indicated grid forces the cross-multiplied polynomials to be
identical by interpolation, and every denominator is positive
at those tests. Thus the reduced rational function is determined.
Select the unique irreducible denominator factor nonzero at
the all-ones array, normalize its value there to one, and
read its coefficients in (HS50). These are exactly \(P[w]\).
This proves the theorem. It is a finite exact reconstruction
at each length, without a numerical conditioning claim.

An independent and identically distributed observation process
illustrates why some nontrivial correlation is required. All
the recoded traces are one for independent lists, regardless
of the marginal letter probabilities.

### A one-variable implementation

The full Cartesian grid is unnecessary. With probability one,
\(a^m\) independent continuously sampled directions and
\(2m\,2^m+m+1\) admissible scalar settings in each direction
recover the whole length-\(m\) table. Moreover success of the
algebraic degree and linear independence tests is checkable
from the exact data.

Use \(z_{i,l}=1/2+t h_{i,l}\), with all entries of \(h\)
in \((0,1)\) and \(|t|<1/2\). For generic \(h\) the
multivariate reduced numerator and denominator of (HS51)
remain coprime after substitution, as univariate polynomials.
To see this, first treat \(h\) as independent formal variables
and invert \(t\). The change of variables \(z=1/2+t h\)
is an isomorphism of the respective Laurent polynomial rings
with \(t\) inverted, so it preserves coprimality. Localize
further at all nonzero polynomials in \(h\). No common factor
\(t\) has been missed, since the denominator is nonzero at
\(t=0\). Thus over the rational function field in \(h\)
the polynomials are coprime. A Bézout identity over that field,
with denominators cleared, excludes only a proper algebraic
exceptional set upon specialization.

Normalize the resulting univariate denominator to have
constant one. Each \(P_s\) has constant \(2^{-m}\) and top
coefficient \((-1)^{\#\{-\text{ in }s\}} P_+(h)\).
Consequently the denominator has degree exactly \(m\,2^m\)
and leading coefficient of absolute value
\[
                            (2^m P_+(h))^{2^m}.
\]
This identifies the positive multilinear evaluation \(P_+(h)\).
The numerator has degree at most \(m\,2^m+m\), so the stated
number of settings suffices by cross multiplication and
univariate interpolation. A drop in reduced denominator degree
detects an exceptional direction.

The tensor rows \(\big(\prod_i h_{i,w_i}\big)_{w}\) from
\(a^m\) such directions form an invertible system generically.
Their determinant is a nonzero polynomial because coordinate
vectors give the identity matrix in the limiting choice
\(h_{i,l}\in\{0,1\}\). Thus ordinary linear inversion recovers
the table. The directions can also be chosen deterministically
by enumerating rational ones and retaining only full-degree
tests with independent rows, since the good choices are open
dense. This gives an observable reconstruction using one
real recoding parameter at a time for arbitrary nonconstant
heat sensors.

## 20. The unmodified trace inverse on homogeneous spaces

The one-trace-per-schedule inverse of HTra extends to every
nonconstant binary observation on a compact connected normal
homogeneous space whose likelihood is a finite representative
sum. It includes all polynomial sensors on round spheres,
not only one height. No binary recoding controls are required
for this conclusion. Only the spectral cutoff on the likelihood
is used here. No fullness or differential-rank assumption on its
support is needed.

Indeed write the space \(G/H\) with its normal metric, \(G\)
compact connected, and pull the functions up to \(G\).
Use the left \(G\) representation. For an occurring dominant
highest weight \(\lambda\), the one-tick energy on the entire
isotypic block is the Casimir
\[
                     E(\lambda)=Q(\lambda)+L(\lambda)
\]
with \(Q\) positive definite and \(L\) linear, including the
central torus directions. This is the standard normal-space
setup of [NH](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md).
Products of two finite representative sums decompose inside
the corresponding tensor products. Any highest weight in a
product with input labels \(\lambda_1,\ldots,\lambda_m\)
is at most \(\lambda_1+\cdots+\lambda_m\) in dominance order.
A strict lowering strictly lowers the Casimir, since the
difference of these highest weights is a nonzero sum of
positive simple roots and its pairing with the sum of the
two dominant weights plus twice the positive-root half-sum
is positive. The central weight is unchanged under lowering.

For the labels \(\lambda\) of the nonconstant sensor and
the zero label, the maximum possible energy at length \(m\)
is attained among \(m\lambda\). In fact
\[
       E(\lambda_1+\cdots+\lambda_m)
                      \le\frac1m\sum_{j=1}^m E(m\lambda_j),
\]
strictly unless all the labels agree, by strict convexity of
the quadratic part. Thus equality at that maximum requires
repetition of a single maximizing label with the top Cartan
component at every intermediate multiplication. A lowering
at any earlier stage could not be undone in the final dominance
bound. Among the finitely many polynomials
\(m^2 Q(\lambda)+mL(\lambda)\) the eventual maximizing ones
are identical as polynomials.

The top component of the repeated product of a nonzero
isotypic function \(F_\lambda\) does not vanish. Some left
translate has a nonzero highest weight component, since the
translates span a nonzero invariant subspace of that isotypic
block. Its \(m\)-th power is a nonzero function, and is exactly
the weight-\(m\lambda\) part of the translated product. No
other summand can reach that weight. This proves nonvanishing
before the translation too, and shows that intermediate
projection to successive top components keeps that final part.
Consequently the coefficient at the largest energy in the
trace expansion has exactly the form (HS48) with positive
schedule-independent \(D_m\). Different maximizing labels are
orthogonal. The argument of §18 now applies without change.
It also proves that two such presentations, even on different
homogeneous spaces, have identical mirror traces at all integer
schedules if and only if they have the same stationary binary
word law up to global interchange. This is an identification
of the observable experiment. Any inference about uniqueness
of its smooth or discrete realization requires separate
recognition hypotheses.

## 21. Unknown finite affine readouts from the unmodified traces

A related inverse even identifies an unknown scalar alphabet,
provided its probabilities are affine in one common centered
nonconstant signal \(F\). Write them in the normalized form
\[
 f_i(x)=p_i(1+\eta_i F(x)),\qquad
 p_i>0,\quad \sum_i p_i=1,\quad
                 \sum_i p_i\eta_i=0,\quad\sum_i p_i\eta_i^2=1 .
\]
Here \(p_i\) are the stationary marginal probabilities.
Nonconstant affine readouts of a common scalar always admit
this normalization after centering and rescaling. Put
\(\pi=\sum_i p_i\delta_{\eta_i}\). Keep the finite homogeneous
support hypotheses of §20 on the centered signal. Equal slopes
\(\eta_i\) are merged. The statement allows different original
alphabet sizes.

**Theorem HAff.** The unmodified mirror traces of §§18 and 20
determine \(\pi\) up to reflection and the entire stationary
law of the merged alphabet up to the corresponding common
naming convention. No symmetry or skewness hypothesis is
required. Splitting
a letter into several proportional likelihoods is invisible
to these tests because the additional random label is independently
drawn conditional on the merged letter, and the normalized
density operator lifts isometrically with only extra zero
directions. In the round-height case the recovered law and
\(\pi\) also give every normalized signal triple in §17.

**Proof.** For the list of measured signs replaced here by
old letters \(i_1,\ldots,i_m\), the word probability is
\(\prod_j p_{i_j}\) times the value at \(u_j=\eta_{i_j}\) of
\[
      H(u)=\mathbb E\prod_{j=1}^m(1+u_j F(X_{t_j}))
                 =\sum_{A\subset[1,m]} M_A\prod_{j\in A}u_j ,
\]
where \(M_A\) is the corresponding mixed moment of the
centered signal. The top isotypic coefficient in §20 now
has letter factor \(\prod_j p_{i_j}\eta_{i_j}\) instead of
the signed factors there. Thus after extracting that trace
coefficient and dividing by its value at independent internal
gaps as in (HS48)–(HS49), we know
\[
             R_m=\mathbb E_{\widehat\pi^{\otimes m}}\frac1{H(u)},
                \qquad \widehat\pi(du)=u^2\pi(du).               \tag{HS52}
\]
The tilted law \(\widehat\pi\) is a probability and has no
atom at zero. The independence comparison equals one.
Extra isolated observations recover the small \(m\)'s,
since the same limiting normalization is one.

At one observation per side and separation \(h\ge2\), the
trace is \(1+C_h\) with
\(C_h=\langle F,K^h F\rangle>0\), by the variance normalization
of the slopes. The \(C_h\) tend to zero. For a pair inside a
single list the function evaluated at these arguments is
\[
           R_2(h)=\mathbb E\frac1{1+C_h u_1u_2}
                      =\sum_{j\ge0}(-C_h)^j
                                 \left(\int u^j d\widehat\pi\right)^2
\]
for all sufficiently large \(h\). Analyticity at zero therefore
identifies all squared moments. The even moments recover the
law of \(|u|\) since they are nonnegative before squaring.
The odd moments have the form
\(\sum_{r>0} b_r(r^2)^j\) at orders \(2j+1\), with
\(b_r=r(\widehat\pi\{r\}-\widehat\pi\{-r\})\).
If two such lists have equal squares at every \(j\),
their difference of squares is a finite exponential polynomial.
By Vandermonde interpolation it vanishes as a real analytic
function of \(j\). Thus either all the odd moments agree or
all have opposite signs. This determines \(\widehat\pi\) up
to reflection, and dividing by \(u^2\) at nonzero atoms and
restoring the remaining mass at zero recovers \(\pi\).

The induction of §18 now uses \(H(u)=H_{<}(u)+a\prod u_j\)
with all proper coefficients known, and the strictly convex
function of \(a\) in (HS52). Strictness holds because the
tilted slopes are nonzero and the denominators positive on
their support. The derivative at complete independence is
\(-(\int u^3\,d\pi)^m\). Thus whenever the third moment of
\(\pi\) is nonzero the same implicit comparison near independent
times determines the next full moment, after fixing the
orientation of \(\pi\). For a zero third moment, use the
separated-pair argument at every even order. The relevant
pair derivative factor before the overall minus sign is
\[
        \mathbb E_{\widehat\pi^{\otimes2}}
                    \frac{u_1u_2}{(1+C_hu_1u_2)^2}
          =-2C_h\left(\int u^2\,d\widehat\pi\right)^2+O(C_h^2),
\]
which is nonzero at every sufficiently large \(h\).
Thus choose the within-pair gaps large first, infer equality
over all sufficiently large separating gaps for each such
choice, and interpolate in both groups of gaps in that order.

For sign-symmetric signals all odd-order moments are prescribed
zero. For symmetric slopes, \(\widehat\pi\) is symmetric and
the first nonvanishing odd block is treated exactly as in
§18. Simultaneous negation fixes the measure and the proper
even terms, so strict convexity determines the absolute value.
The global sign of the first nonzero odd correlation can be
absorbed in the reflection of the symmetric alphabet. Higher
odd moments use the same exceptional block and pairs, using
large within-pair gaps as just explained. This determines
every \(M_A\) and hence every merged word probability.
For heights the sign statistic \(\eta_i\) on this merged
alphabet has conditional expectation \(F(x)\). Thus all
the mixed scalar words needed in the final part of HM are
available, proving the stated triple reconstruction. The
remaining case of a nonsymmetric slope law with zero third
moment is resolved next.

### Asymmetric slopes with vanishing third moment

Suppose \(\pi\) is asymmetric but
\(\int u^3 d\pi=0\). Then \(\widehat\pi\) is asymmetric,
has mean zero and satisfies the second cancellation
\[
                       \int u^{-1}d\widehat\pi=0
\]
by centering of the original slopes. All its atoms are nonzero.

Let \(x,y,z\) be independent with law \(\widehat\pi\).
For three observations at internal gaps \(h,k\), write the
two candidate full moments as \(A(h,k),B(h,k)\), with
\[
  H_A=1+C_h xy+z(C_k y+C_{h+k}x+A(h,k)xy),
\]
and similarly \(H_B\). The pair correlations \(C_t\)
are already common by the one-observation traces, including
their finite exponential expansions
\(C_t=\sum_{\lambda\in S} a_\lambda e^{-\lambda t}\)
with positive \(a_\lambda\) and positive energies. By
putting the endpoint signals on the two sides of the heat
operators, each of \(A,B\) uses only energies of \(S\)
in **both** gaps. For instance
\(A(h,k)=\langle K^h F,F K^k F\rangle\).
Here \(F\) denotes the signal and also its multiplication.

Equality in (HS52) implies
\[
               (A-B)\,\mathbb E\frac{xyz}{H_A H_B}=0.
\]
After clearing the finitely many denominators this identity
on positive integer gaps extends to real arguments by finite
exponential interpolation. We claim that the second factor
cannot vanish identically, even for \(A=B\). This gives
uniqueness of the third moment and also a nonvanishing
derivative test for use at larger odd orders.

Write \(\lambda_0=\min S\) and
\[
  A(h,k)=A_0(h)e^{-\lambda_0 k}+o(e^{-\lambda_0 k})
\]
at fixed large real \(h\), and likewise for \(B\), allowing
zero leading coefficients. The constant term in the expectation
vanishes by \(\mathbb E z=0\). If the expectation were
identically zero, comparing the next coefficient and using
\(\mathbb E z^2>0\) would give
\[
  A_0(h)+B_0(h)=-2a_{\lambda_0}
                  (1+e^{-\lambda_0 h})\,R(C_h),\qquad
  R(c)=
       \frac{\mathbb E[x^2 y/(1+cxy)^3]}
            {\mathbb E[x^2 y^2/(1+cxy)^3]}.                    \tag{HS53}
\]
The two mixed terms from \(C_k y\) and \(C_{h+k}x\) use the
same numerator by exchange of \(x,y\).

The ratio \(R\) is a nonzero rational function. Indeed its
numerator expanded at zero has coefficients proportional
to \(\mathbb E x^{j+2}\mathbb E y^{j+1}\), \(j\ge0\).
Vanishing of all these products would force all odd moments
to vanish by positivity of the even moments, contrary to
asymmetry. Moreover \(R(c)=O(1)\) as \(c\to+\infty\).
Expand each summand in inverse powers. Both order-\(c^{-3}\)
coefficients vanish since \(\mathbb E x^{-1}=0\), and the
next denominator coefficient is
\(-3(\mathbb E x^{-2})^2\ne0\).

After clearing denominators (HS53) continues to all real \(h\).
Taking \(h\to-\infty\), the preceding bound forces the
exponential polynomial on the left to grow at most like
\(e^{-\lambda_0 h}\). All its exponents are from \(S\), so
only the smallest can survive. The nonzero ratio would then
satisfy
\[
                      R(C_h)=d\,\frac{e^{-\lambda_0 h}}
                                           {1+e^{-\lambda_0 h}},
                              \qquad d\ne0 .                    \tag{HS54}
\]
Choose a product \(xy<0\) in the finite support of the two
slopes, and set \(c_*=-1/(xy)>0\). The denominator of \(R\)
has a pole of exact order three there with no cancellation,
since all terms with this product have a common denominator
and positive numerator. The corresponding numerator has at
most the same pole. Multiply both by \((1+cxy)^3\). The
terms with the indicated product become constants, all
other terms vanish to order at least three. Consequently
the ratio extends regularly across \(c_*\) and \(R'(c_*)=0\).
But \(C_h\) as a finite positive exponential sum runs from
infinity to zero with strictly negative derivative on the
whole real axis. At its unique crossing of \(c_*\), (HS54)
has vanishing derivative on the left and nonzero derivative
on the right. This contradiction proves the claim.

For larger odd orders take one triple and the remaining
pairs, with gaps inside the blocks chosen so the corresponding
derivatives are nonzero. The triple test exists by the claim
with \(A=B\). Its numerator after clearing positive denominators
is a nonzero finite exponential polynomial. Thus it cannot
vanish on the entire positive integer lattice. The same holds
for the pair tests. As in §18, use large separating gaps,
interpolate in those gaps, and multiply the full-moment
difference by the product of the derivative numerators inside
the blocks. The resulting finite exponential polynomial
vanishes on all positive integer tuples, hence identically.
Since the product factor is not identically zero the desired
difference is zero. This completes HAff for every normalized
finite affine readout with the stated finite homogeneous
signal support.
