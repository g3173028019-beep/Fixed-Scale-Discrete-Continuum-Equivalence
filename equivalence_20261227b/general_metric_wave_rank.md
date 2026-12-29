# Exact two-letter ranks with speed varying along the observed levels

This refines [MW](general_metric_wave.md). The additional coefficient calculation gives an exponential base two and distinguishes which heat products survived the complex continuation. Even the subspace of functions of the scalar alone need not be preserved by the Laplacian.

**Theorem MWR.** On \(\mathbb T^d,\ d\ge2\), there are real-analytic metrics arbitrarily close to the flat product of MW, with simple first eigenprobe \(t=\cos s\), for which \(|dt|^2\) varies on every regular level and
\[
         u,tu\in\operatorname{ran} e^{-\tau\Delta_g}
                         \quad\Longrightarrow\quad u
                              \text{ is constant}                 \tag{MR1}
\]
simultaneously for all \(\tau>0\). The domain here is the entire smooth-side Hilbert space. The complete band through \(5/2\) embeds the torus. In particular these examples include full-rank four-dimensional bands. Every reversible atomic comparison of all positive-gap words for even just \(1,t\) has at least \(2^k\) exact \(k\)-step destinations at every nonconstant reached row and at least \(2^{k-1}+1\) at every constant row for \(k\ge1\).

## 1. Designing the first three coefficients

Use (MW1) with the angular coordinate derivatives replaced by a fixed orthonormal frame of constant real vector fields \(X_1,\ldots,X_{d-1}\) on the flat angular torus. In the metric use the dual constant coframe. Choose \(X_1\) in a direction with no nonzero integer vector perpendicular to it. The remaining fields complete the frame orthogonally. No period-one flow of these fields is needed. All estimates in MW persist. The fields commute with coordinate differentiation and have zero divergence in angular Lebesgue measure, and the transverse sums of squares are unchanged by the orthogonal transformation. In the commutator in (MW7), keep one \(X_j\) derivative controlled by its own energy weight and expand just the other \(X_j\) as a fixed combination of coordinate derivatives.

Write \(R=\sqrt{1/\delta-1}\), \(P(t)=1-\delta(1-t^2)\) and
\[
   W_j(t)=(1-t^2)P(t)^j\left(t^2+\frac{R^2}{j+4}\right)
                                               \qquad(j=2,3).
\]
For any fixed nonconstant real-analytic angular function \(b\) bounded by 1 take
\[
              V(t,y)=1+\delta^4\big(\theta W_2(t)+W_3(t)b(y)\big),
                      \qquad -1<\theta<1 .                      \tag{MR2}
\]
On the real interval the correction is \(O(\delta^3)\) in every fixed real smooth norm, uniformly in \(\theta\). On the imaginary segment \(0\le r\le R\) it is \(O(\delta^2)\), since \(1+r^2\le1/\delta\) and \(0\le P(\mathrm i r)\le1\). Thus for all sufficiently small \(\delta>0\) the required positivity holds. On the real interior \(W_3(t)>0\), so the speed is nonconstant on each regular level. The terms in (MR2) do not affect the first variation of the low spectrum at the flat product, and all first-band and embedding conclusions in MW apply.

At the end of the imaginary segment one has the exact cancellations
\[
   \int_0^{\mathrm i R}\frac{tP(t)^2 W_j(t)}{1-t^2}\,dt=0 .
\]
Indeed after \(t=\mathrm i r\) the needed ratio is the mean of \(r^2\) on \([0,R]\) with weight \(r(R^2-r^2)^{j+2}\), equal to \(R^2/(j+4)\) by direct integration. Thus \(D(\mathrm i R,y)\) is one positive constant independent of both \(\theta\) and \(y\).

Center the continued variable by \(z=r-R\). Write the continued Laplacian on germs as
\[
  \mathscr L=A(z,y)
          (\partial_z^2+\mathscr C(z))+r\partial_z,\qquad
      A(z,y)=\frac{1+r^2}{U(\mathrm i r,y)},\qquad
      \mathscr C(z)=-w^{-1}\sum_j X_j(C_j X_j)
\]
in the notation of (MW5). Here \(\mathscr C(z)\) is an angular differential operator with analytic coefficients. Its value at zero is
\[
                 \mathscr C(0)=-c_*X_1^2,\qquad c_*>0
\]
independent of \(\theta\). Moreover
\[
        A(z,y)=a z^{-2}(1+\beta z+\gamma z^2+O(z^3)),\qquad a>0 ,   \tag{MR3}
\]
where \(a,\beta\) are constants independent of \(y,\theta\) and \(\gamma\) is a nonconstant affine function of \(\theta\), independent of \(y\). This follows because \(P(\mathrm i r)\) has a simple zero at \(R\), \(W_2(\mathrm i r)\) has exact order two there and \(W_3(\mathrm i r)\) has order three. In particular the first possible angular variation of the Taylor factor in (MR3) is of order three.

## 2. The two consecutive admissible orders

Let \(Y\) be the nonzero germ at \(z=0\) of a heat vector \(u\). If \(tu\) is also a heat vector, so is \((t-\mathrm iR)u/\mathrm i\) on complexification. Its germ is \(zY\). By MW every heat germ has order 0 or 1 modulo four. Hence \(Y\) has order \(n=4l\).

Write
\[
                   Y=z^n(\psi+z\chi+z^2\eta+\cdots),\qquad \psi\ne0
\]
with smooth angular coefficients, and denote \(\mathscr C(0)\) by \(C\). At \(n=0\), regularity of \(\mathscr L Y\) requires \(2\eta+C\psi=0\). Regularity of \(\mathscr L(zY)\) requires \(2\chi=0\) and \(6\eta+C\psi=0\) from the coefficients of degree zero and one in the parentheses before multiplication by \(A\). Thus \(C\psi=0\). Fourier expansion and the direction of \(X_1\) force \(\psi\) to be constant. If \(u\) is not constant, subtracting this scalar from \(u\) preserves both heat hypotheses since \(t\) is an eigenfunction. The remaining germ is nonzero by the uniqueness established in MW, and now has positive order. It suffices therefore to exclude \(n=4l\ge4\).

## 3. An affine resonance at each possible positive order

For any order \(m\ge4\) with residue 0 or 1 write \(d_m=m(m-1)\). For a germ \(z^m(\psi+z\chi+z^2\eta+\cdots)\), application of \((a d_m)^{-1}\mathscr L\) gives a new heat germ at a possibly smaller positive time, of order \(m-4\), with the same leading \(\psi\). Its following coefficients are
\[
 \begin{split}
      \chi'&=(d_{m+1}/d_m)\chi+\beta\psi,\\
      \eta'&=(d_{m+2}/d_m)\eta+
                    \beta(d_{m+1}/d_m)\chi+\gamma\psi+C\psi/d_m .
 \end{split}                                                       \tag{MR4}
\]
The term \(r\partial_z\) first contributes three orders beyond the leading term. The higher angular Taylor coefficients of \(\mathscr C(z)\) also enter only after the displayed orders. All iterated powers are available by the heat estimates of MW.

Apply (MR4) simultaneously starting at \(m=n\) for \(Y\) and \(m=n+1\) for \(zY\), with the **same** three starting coefficients \(\psi,\chi,\eta\). In the second sequence the final order is one. A heat germ of order one \(z(\psi+z\chi_1+z^2\eta_1+\cdots)\) must satisfy \(\chi_1=0,\ 6\eta_1+C\psi=0\) as above. In the first sequence the final order is zero and imposes \(2\eta_0+C\psi=0\). The first equation of (MR4) is invertible on \(\chi\) and independent of \(\gamma,C\). Hence the terminal requirement \(\chi_1=0\) determines \(\chi\) as a scalar multiple of \(\psi\) independent of \(\gamma\). Every intermediate first correction in both sequences now has this form.

Solving the second equation of (MR4) backwards gives in the two sequences
\[
               \eta=B_m\gamma\psi+D_m\psi+E_m C\psi,
                                   \qquad m=n,\ n+1,             \tag{MR5}
\]
for constants \(D_m,E_m\) independent of \(\gamma\) for the fixed pair of sequences. The coefficients of \(\gamma\) are universal:
\[
                  B_0=B_1=0,\qquad
             B_m=\frac{d_m}{d_{m+2}}\big(B_{m-4}-1\big).
\]
In particular \(B_{n+1}\ne B_n\) for every positive multiple \(n\) of four. The ratios \(m(m-1)/((m+2)(m+1))\) increase strictly, so \(-B_{4l+1}>-B_{4l}\ge0\) for every \(l\ge1\) by induction on \(l\).

Subtract (MR5) and take any nonzero Fourier coefficient of \(\psi\) at frequency \(k\in\mathbb Z^{d-1}\). If \(v\) denotes the direction vector of \(X_1\), the necessary scalar equation is
\[
       (B_n-B_{n+1})\gamma+(D_n-D_{n+1})
                    +(E_n-E_{n+1})c_* (v\cdot k)^2=0 .
\]
Its slope in \(\theta\) is nonzero. For each fixed sufficiently small \(\delta\) there are only countably many forbidden \(\theta\), indexed by \(n\) and \(k\). Choose any other \(\theta\) in \((-1,1)\). None of these constraints refers to \(\tau\), so the same choice gives (MR1) at all positive times. The exact row ranks now follow by [MS, Section 6](general_metric_scalar.md). \(\square\)

The proof needs no spectral decomposition of the angular operator away from the complex endpoint, and no lower bound on the nonzero numbers \(|v\cdot k|\). Only the limiting operator on the leading angular coefficient was diagonalized.
