# An asymmetric analytic four-torus with exponential word ranks

## 1. Result and notation

Write \(T^d=(\mathbb R/2\pi\mathbb Z)^d\) with \(d\ge3\), \(H=-\Delta_g\) for the nonnegative scalar Laplacian and \(K=e^{-\tau H}\), \(\tau>0\). Use normalized volume. We give an explicit family of real-analytic metrics, arbitrarily close to the flat one, with **trivial isometry group**. Every metric in the family has the following property. There is a finite \(s_*>0\) such that for
\[
    \mathcal U=\bigcup_{s>s_*}e^{-s\sqrt H} L^2
\]
and for every finite list \(u_i,v_i\in\mathcal U\),
\[
  \sum_i u_i v_i\in\mathcal U
           \quad\Longrightarrow\quad
  \sum_i du_i\odot dv_i=0.                                      \tag{AT1}
\]
All functions are real. The symmetric product includes the factor \(1/2\). In particular \(u,v,uv\in\mathcal U\) imply that one factor is constant. This applies to every positive heat range. No spectral simplicity is needed.

Use the shared positive-gap protocol throughout. The probes are bounded and real with a common unit, and all atoms of the stationary countable law have positive mass. For the unit and any one nonconstant eigenfunction as probes, the exact ranks of the length-\(k\) continuum rows at the fixed step are
\[
   2^k\quad\text{for a nonconstant row},\qquad
   2^{k-1}+1\quad\text{for a nonzero constant row},\qquad k\ge1.  \tag{AT2}
\]
Consequently, on any countably atomic reversible stationary realization of all strictly positive-gap words, **each** site has at least \(2^{k-1}+1\) distinct destinations in exactly \(k\) steps. No finite Euclidean dimension permits both positive separation and bounded jumps. The result holds for every complete finite heat band containing a nonconstant function, even in dimension four. It differs from the [smooth generic argument](../dimensions_20261227/generic_growth.md), whose use of compactly supported oscillations of polynomial amplitude does not yield an analytic metric.

## 2. A fully specified metric family

Let \(p>d/2+2\) be an integer and let \(\rho>0\). For a function on the coordinate torus use
\[
  \|u\|_{r,\rho}^2=\sum_{k\in\mathbb Z^d}
                (1+|k|)^{2r}e^{2\rho |k|}|\widehat u(k)|^2 .
\]
For \(r>d/2\) this space is a Banach algebra up to a fixed norm constant. Indeed the exponential is submultiplicative under convolution, the polynomial weight is bounded by a constant times the sum of the two weights, and unweighted summation of the exponentially weighted coefficients follows from Cauchy–Schwarz. These estimates hold uniformly with \(|k|\) in the exponential replaced by \(\min(|k|,m)\). Write the resulting truncated norms as \(\|\cdot\|_{r,\rho;m}\).

Let \(E_i=e_i\otimes e_i\), with \(e_i\) the coordinate vectors. Cycle periodically through the list of rank-one matrices
\[
   E_i,\quad (e_i+e_l)\otimes(e_i+e_l)\quad (i<l)
\]
calling the successive terms \(A_j\), \(j\ge1\). For each one let \(b_j\) be the first coordinate vector perpendicular to its range. Put \(N_j=2^{2^j}\), \(k_j=N_j b_j\), and
\[
 \begin{split}
 D(x)=I+\epsilon\sum_{\ell=1}^d E_{\ell+1}
      \big(\ell\cos x_\ell+\sin(2x_\ell)\big)
      +\epsilon\sum_{j\ge1} j^{-2}e^{-\rho N_j}N_j^{-p}
                                     A_j\cos(k_j\cdot x),\\
 w=(\det D)^{1/(d-2)},\qquad G=F(D)=D/w,\qquad g=G^{-1}.
 \end{split}                                                    \tag{AT3}
\]
The index in \(E_{d+1}\) is read cyclically. For the four-dimensional example one may take \(p=6,\rho=1\), with any sufficiently small positive \(\epsilon\). The norm of \(D-I\) at \((p,\rho)\) is \(O(\epsilon)\). Choose \(\epsilon\) small enough for positivity, for the convergent power series in this algebra defining \(F,w,dF\) near \(I\), and for the absorption below. All partial sums obey the same bounds. This is a fixed analytic metric for each such choice.

Here \(D=\sqrt{\det g}\,g^{-1}\), \(\sqrt{\det g}=w\), and \(\partial_iD^{il}=0\) since every oscillation is transverse. Therefore
\[
                  H u=-w^{-1}D:\partial^2 u .
\]
In particular the \(dx_i\) are harmonic. Every harmonic one-form is a constant linear combination of them, since subtracting the same periods leaves an exact harmonic form, hence zero by integration by parts. An isometry must be \(x\mapsto Bx+c\) with \(B\in GL(d,\mathbb Z)\). Invariance of the contravariant density and its mean \(I\) gives \(BB^\top=I\). Thus \(B\) is a signed permutation. The distinct norms of the Fourier coefficients at the first coordinate frequencies rule out permutations. Comparison of the first harmonics forces \(c_i=0\bmod 2\pi\). The second harmonics exclude each sign change. Hence the isometry group is trivial.

## 3. Regularity at exactly the specified exponential weight

For an \(L^2(g)\)-normalized eigenfunction \(H\phi=\lambda\phi\), the equation
\[
            -\Delta_0\phi=\lambda w\phi+(D-I):\partial^2\phi
\]
and the flat Fourier estimate give
\[
  \|\phi\|_{p+2,\rho;m}
    \le C(1+\lambda)\|\phi\|_{p,\rho;m}
       +C\|D-I\|_{p,\rho}\|\phi\|_{p+2,\rho;m}.
\]
All constants are independent of \(m,\lambda\). Absorb the last term. If \(R=C_0\sqrt{1+\lambda}\), the part of the weaker norm on \(|k|>R\) is at most \((1+R)^{-2}\|\phi\|_{p+2,\rho;m}\). Choose \(C_0\) large enough and absorb again. On the other frequencies the weaker norm is bounded by \((1+R)^p e^{\rho R}\|\phi\|_{L^2(dx)}\). Monotone convergence gives
\[
       \|\phi\|_{p+2,\rho}\le C(1+\lambda)^{1+p/2}
                                        e^{C_0\rho\sqrt{1+\lambda}} .
                                                                    \tag{AT4}
\]
Take \(s_*=C_0\rho\). By Cauchy–Schwarz and polynomial eigenvalue counting, every \(u\in\mathcal U\) has finite norm at \((p+2,\rho)\), as does \(H^l u\) for every fixed \(l\). The counting bound also follows directly by comparison with the flat energy and mass forms. Using a smaller exponential weight in (AT4) would lose the signal in the next step.

## 4. Detection of the gradient tensor

In fact, for any polynomial \(P\) and finite tuple \(u\) in \(\mathcal U\),
\[
 P(u)=0\quad\Longrightarrow\quad S=\sum_{i,l}P_{il}(u)
                                         du_i\odot du_l=0.         \tag{AT5}
\]
The chain rule gives \(G:S=\sum_i P_i(u)H u_i=:R\). By (AT4), \(S\) has finite norm at \((p+1,\rho)\) and \(R\) at \((p+2,\rho)\).

Write \(D_{<j}\) for the low terms through \(j-1\), including \(I\) and the two low harmonics, and put \(a_j=\epsilon j^{-2}e^{-\rho N_j}N_j^{-p}\). At the ordinary supremum norm,
\[
   F(D)=F(D_{<j})+a_j\cos(k_j\cdot x)\,dF_{D_{<j}}(A_j)+o(a_j)
                                                               \tag{AT6}
\]
uniformly, by Taylor's theorem and \(\sum_{l>j}a_l=o(a_j)\). Also
\[
          \|F(D_{<j})\|_{p+1,\rho}\le C(1+N_{j-1}) \quad(j\ge2).
\]
Indeed its first derivatives are \(dF_{D_{<j}}(\partial D_{<j})\), bounded at \((p,\rho)\) by the uniform algebra bounds times \(C(1+N_{j-1})\). For each fixed \(q\in\mathbb Z^d\) the Fourier coefficient at \(k_j+q\) of \(F(D_{<j}):S-R\) is therefore bounded by
\[
       C_q(1+N_{j-1})N_j^{-p-1}e^{-\rho N_j}=o(a_j).
\]
Here \(j^2 N_{j-1}/N_j\to0\). Taking that coefficient of the chain rule and dividing by \(a_j\), the two translates of the cosine contribute at \(q\) and \(2k_j+q\). Along each subsequence \(A_j=A\) the multiplier \(dF_{D_{<j}}(A):S\) converges uniformly to \(dF_D(A):S\). The second coefficient goes to zero by Fourier decay. The first thus gives
\[
                  \widehat{dF_D(A):S}(q)=0.
\]
All the matrices \(A\) together span the symmetric matrices. The differential
\[
    dF_D(A)=w^{-1}\left(A-\frac{\operatorname{tr}(D^{-1}A)}{d-2}D\right)
\]
is invertible for \(d\ge3\), by trace and trace-free decomposition. This proves (AT5). Apply it to the polynomial expressing \(\sum u_i v_i\) as one further input to get (AT1). A nonconstant function in \(\mathcal U\) is analytic, hence its differential is nonzero on a dense open set. A symmetric product of two real one-forms with one nonzero vanishes only if the other is zero. This proves the single-product assertion.

## 5. Consequences for the protocol and for spectral decay

Let \(V=\langle 1,f\rangle\) for any nonconstant eigenfunction. For \(B_0=K\) and \(B_1=M_fK\) put \(D' = B_0D+B_1D\) for any finite-dimensional row space \(D\) and \(W=KD\cap V=K(D\cap V)\). From \(Ku+fKv\in V\) we get \(Kv\) constant, then \(Ku\in V\). Thus the kernel and all returns to \(V\) come from \(V\otimes W\). Multiplication on \(V\otimes V\) is the symmetric-square map because \(1,f,f^2\) are independent. If \(W\) has dimension zero or one and excludes \(1\), the rank doubles and \(D'\cap V=W\). If \(W=V\), the rank doubles minus one and \(D'\cap V=V\). The first step from \(1\) gives \(V\). These recursions prove (AT2).

For clarity, the row vectors are forced by the words. Join propagated half words in the two models to obtain their common Gram matrix and the resulting reached-space isometry \(U\) from continuum to atomic \(L^2\). On the reached continuum space the heat is injective and reducing. Its injectivity also gives invariance under the observed multipliers, since their products followed by heat already belong to that space. The positive-gap intertwining gives
\[
           B_i U^*=U^* M_{g_i^{\rm disc}} P_{\rm disc}.
\]
Here \(g_0^{\rm disc}=1\) and \(g_1^{\rm disc}\) is the corresponding observed function. See the [pairing proof](../reconstruction_20261226/dimension_count.md) for the full construction. Each \(h_x=U^*(\mathbf1_x/w_x)\) has mean one for atomic mass \(w_x\). The dimension of its length-\(k\) span is bounded by the number of distinct sites reached from \(x\) in exactly \(k\) steps, by reversibility and support. A separated placement with spacing \(a>0\) and jump bound \(L\) in \(\mathbb R^n\) would give
\[
                   2^{k-1}+1\le(1+2kL/a)^n
\]
for every \(k\), impossible. A single finite rescaling \(g\mapsto c^2g\) changes the effective positive heat time to \(\tau/c^2\). It can place any fixed finite spectral prefix at wavelengths arbitrarily large compared with the prescribed \(a\). No spacing or observation time tends to zero in the assertion.

The smooth theorem's union of **all** positive Poisson ranges cannot replace \(\mathcal U\) here. For \(f\) as above, \(f^2\) belongs to some positive Poisson range, yet
\[
             f^2\notin \bigcup_{\beta>1/2,\ t>0}
                                       e^{-tH^\beta}L^2 .
\]
The exclusion follows because the displayed union is contained in \(\mathcal U\). For inclusion at the endpoint, the coefficients of \(H\) and \(f^2\) are holomorphic and bounded on a sufficiently small complex strip. Iterating Cauchy estimates on \(j\) equally spaced smaller strips gives \(\|H^j f^2\|_2\le C^{j+1}j^{2j}\). Thus \(\sum_j t^{2j}\langle f^2,H^j f^2\rangle/(2j)!\) converges for some \(t>0\), implying finite \(\|e^{(t/2)\sqrt H}f^2\|_2\) by the spectral theorem. The obstruction distinguishes spectral regularity within real-analytic geometry.
