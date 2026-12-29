# A spectral price for the first missed scalar moment

## 1. A test on smooth competitors at arbitrary volume

Let a smooth source \(X\) have normalized eigenfunction \(f\), \(\Delta_X f=\lambda f\), with cyclic square. A second smooth closed connected manifold \(Y\) has normalized eigenfunction \(g\) of the same positive energy. Use probability volumes. Suppose all positive-gap scalar words through five insertions agree. Equivalently for the following proofs it suffices that an isometric embedding \(U\) satisfies
\[
      U1=1,\quad Uf=g,\quad U f^2=g^2,\quad
      \Delta_Y U=U\Delta_X,\qquad U^*M_gU=M_f.                \tag{F1}
\]
These properties follow from the propagated pair Gram argument, since smooth heat is injective and multiplication bounded. They also follow from the fourth and fifth equal-gap conditions of [the December 26 comparison](../reconstruction_20261226/curved_scalar.md) when the source has unique energy pair sums. The competing spectrum may have any multiplicities. Let \(Q=I-UU^*\), \(L=M_gU-U M_f\), and use \(\mu\) for the bottom of \(\Delta_Y\) on \(Q L^2(Y)\), with infinity for the zero space. There is no absolute volume assumption.

**Theorem FL.** If \(m\ge3\) is the first integer for which \(g^m\ne U f^m\), then the first discrepant scalar moment is the one of degree \(2m\), with positive excess \(D_m=\|g^m-Uf^m\|^2\). Its nonzero remainder \(q_m=g^m-Uf^m\) lies entirely in the invisible space and has the exact spectral mean
\[
             \frac{\langle q_m,\Delta_Y q_m\rangle}{D_m}
                              =\frac{m^2\lambda}{2m-1}.          \tag{F2}
\]
In particular \(\mu\le m^2\lambda/(2m-1)\). If equality holds then \(q_m\) belongs to the eigenspace at that energy. If no such integer exists the full instantaneous scalar laws agree. The latter statement alone is not an assertion of agreement of every time-dependent word.

Indeed \(q_m=L f^{m-1}\) by the induction hypothesis and (F1), hence is perpendicular to the range of \(U\). Products of powers through \(m-1\), and pairing the last power with its predecessor, give all moments through \(2m-1\). Pythagoras gives \(D_m\). For either eigenfunction \(h\), integration by parts against \(h^{2m-1}\) gives
\[
        \int|\nabla h^m|^2=\frac{m^2}{2m-1}\lambda\int h^{2m}.
\]
Subtract and use the reducing splitting of \(\Delta_Y\) to obtain (F2). The eigenvalue assertions follow by spectral averaging. If no powers disagree, moment determinacy follows by uniform polynomial approximation on a common compact interval. \(\square\)

For every \(M\ge3\), a hidden spectral floor strictly above \(M^2\lambda/(2M-1)\) thus forces \(U f^j=g^j\) for \(j\le M\) and all scalar moments through \(2M+1\). The thresholds increase with \(M\). If both complete bands through \(\Lambda\) are identified, use \(\mu>\Lambda\). For example a simple first band with the next competitor eigenvalue above \(9\lambda/5\) already forces the sixth and seventh instantaneous moments, even at arbitrarily large competitor volume. A first failure at order six has a hidden level at or below \(9\lambda/5\). This is a necessary test for smooth competitors. A singular countable Markov step does not satisfy the differential identity used in (F2).

## 2. An exact defect identity with fourth-order inputs

For \(m\ge3\) with powers through \(m-1\) intertwined, one has
\[
        (\Delta_Y+\tfrac{m}{m-2}\lambda)q_m
                       =\tfrac{m}{m-2}\,L\Delta_X f^{m-1}.         \tag{F3}
\]
In fact the scalar chain rule gives
\(\Delta h^m=\frac{m}{m-2}(h\Delta h^{m-1}-\lambda h^m)\).
Apply it to both systems and subtract, using (F1). Consequently agreement of \(g^m\) and \(Uf^m\) is equivalent to vanishing of the particular error \(L\Delta_X f^{m-1}\). In particular failure of the sixth instantaneous moment is **equivalent** to failure to transport \(f|\nabla f|^2\), because \(U|\nabla f|^2=|\nabla g|^2\) by \(\Delta f^2=2\lambda f^2-2|\nabla f|^2\). This is a first test of a derived observable hidden from the five-insertion comparison.

For a nonzero \(q_m\), write \(c=m/(m-2)\), \(u=m^2\lambda/(2m-1)\). Equations (F2)–(F3) give
\[
       \|L\Delta_X f^{m-1}\|^2
         =\left(\lambda+u/c\right)^2D_m+
                          c^{-2}\|(\Delta_Y-u)q_m\|^2 .       \tag{F4}
\]
With any two successive hidden energies \(a\le u\le b\) one can lower bound the second squared norm by \((u-a)(b-u)D_m\), by integrating \((z-a)(z-b)\ge0\) on the hidden spectrum. There is no need to suppose that the first discrepant vector itself is an eigenfunction.

## 3. A rigidity criterion not requiring cyclicity of selected powers

Let \(\mathcal P\) be the closed span of the powers of \(f\). If every power is intertwined then \(L\) vanishes on \(\mathcal P\), and (F3) also gives \(L\Delta_X p(f)=0\) for every polynomial \(p\), including degree zero and one by (F1). In particular \(U\) intertwines multiplication by \(f\) on
\[
      \overline{\mathcal P+\operatorname{span}
                         \{p(f)|\nabla f|^2:p\text{ polynomial}\}}.      \tag{F5}
\]
If this space is all of \(L^2(X)\), the full process is recovered. One may replace the entire source throughout this note by a reducing reached subspace containing the powers, with cyclic square there. For example on an interval quotient with a cyclic square and a scalar coordinate, the powers are already total. On a smooth manifold of dimension at least two the regular level fibers can have nonatomic conditional volume, and (F5) does not furnish density in general. Thus these necessary constraints leave the unrestricted one-sided fifth-order question open.
