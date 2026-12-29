# Exact generic smooth fourth data coexist with nonlocalizable fifth forms

The construction [UB](five_critical_blocks.md) can be calibrated to **all** the fourth data of a class of generic smooth four-dimensional sources in the remaining interval of [PFT](five_tails_psd.md). This is a negative result about extracting localization from fourth-order information, even with a bounded signed fifth form. The constructed fifth form differs from the smooth target. In particular this does not provide an exact comparison with a generic smooth source through five insertions.

## 1. A calibration lemma

Fix \(5/2<s<3\), \(0<b<1\) and
\[
             \mathcal H_s(b)<\lambda<b,\qquad 0<\nu<\lambda ,
\]
where \(\mathcal H_s(b)=H_s(\sqrt b)^2\). There are constants \(d_*,m_*,e_*,c_*,t_*>0\) with the following property. Prescribe
\[
   0<d<d_*,\quad |m|<m_*,\quad 0<|e|<e_*,\quad
   0<\|c\|_{\ell^2}<c_*,\quad c_i\ne0,\qquad
                 t_* > t_1>t_2>\cdots>0,\quad t_i\to0.
\]
There is a reversible positive semidefinite bounded-jump line model with gap and an eigenprobe \(Pg=bg\) of norm 1 and critical exponent \(2s\). Its entire cutoff at \(b\) consists of \(1,g\). Its complementary spectral top is exactly \(\lambda\). It realizes the cube \(m\) and every prescribed fourth entry
\[
           \langle g^2,P^n g^2\rangle
                 =1+m^2 b^n+d^2\lambda^n+e^2\nu^n+\sum_i c_i^2 t_i^n
                                      \qquad(n\ge1).             \tag{G1}
\]
Its signed fifth form on the pair space has a bounded extension and violates the localized polynomial range property of [UC1](five_critical.md) even after deleting any finite set of spectral atoms and making any bounded finite-rank correction. All the smallness constants can be chosen uniformly in a neighborhood of a fixed strictly admissible \(s,b,\lambda,\nu\). Most importantly, \(c_*\) is independent of the particular \(d\in(0,d_*)\).

### 1.1. Dilute the growing component while preserving both multipliers

Use the parameters and operators \(r,\rho,\alpha,A,V,\pi,B_1,C_1,\chi,\beta,\zeta\) of [UC, Section 2](five_critical.md), so
\[
      \beta=\sqrt b,\quad\zeta=\sqrt\lambda,\quad
      B_1 1=1,\quad B_1 v=\zeta v,\quad
      v_k=(r^{2k}-A)/V,\quad
      C_1(r^k)=\beta r^k,\quad 0\le C_1\le\chi B_1
\]
where the last inequalities are entrywise and \(\chi<1\). Write \(\delta=d/V,\ L=1-\delta A\), choose \(d_*\) small enough for \(L>1/2\), and put
\[
          u_k=\sqrt{L+\delta r^{2k}},\qquad u_k^2=1+d v_k.
\]
Then \(\|u\|_2=1\) in the level masses. In the first-label channel replace \(C_1\) by
\[
              \widetilde C_{kl}
              =\frac{L\beta(B_1)_{kl}+
                         \delta r^k r^l(C_1)_{kl}}{u_k u_l}.
                                                               \tag{G2}
\]
The entries are written in function coordinates. This is reversible, satisfies \(\widetilde C u=\beta u\), and is entrywise at most \(\chi' B_1\) with \(\chi'=\max(\beta,\chi)<1\), by Cauchy–Schwarz on the two-coordinate weights. This formula avoids imposing any relation between \(d\) and the eventual rate of growth of \(u_k\).

The norm of \(\widetilde C\) on \(u^\perp\) is at most \(\zeta\) for sufficiently small \(d_*\). Indeed put \(D_0=\sqrt L/u,\ D_1=\sqrt\delta\,r^k/u_k\) as diagonal matrices. They satisfy \(D_0^2+D_1^2=I\), and (G2) is \(D_0\beta B_1D_0+D_1C_1D_1\). For a unit \(z\perp u\) the absolute Rayleigh quotient is bounded by
\[
    \chi'\zeta+
       \beta\left(|\langle D_0z,1\rangle|^2+
                    |\langle D_1z,r^k/\sqrt A\rangle|^2\right).
\]
This follows by splitting off the simple top line of each channel, since the respective complementary norms are at most \(\beta\zeta,\chi\zeta\). Now \(u\to1\) in \(L^2\) as \(d\downarrow0\), \(D_0 1\to1\) in \(L^2\), and \(D_1(r^k/\sqrt A)\to0\) in \(L^2\) by domination. Thus the two additional terms vanish uniformly over these \(z\). The estimates are uniform over small compact neighborhoods of the fixed parameters since the geometric-series tails involved are then uniformly summable.

### 1.2. The next scalar spectral line

Let \(q=\sqrt\nu<\zeta\). In each level take two independent symmetric signs \(W,H\), and put
\[
             z_k=e/u_k^2,\qquad
             D=1+\epsilon H+z_k W .
\]
Fix \(\epsilon>0\) small enough for \(\chi'(1+\epsilon)<1\), and then \(e_*\) small enough that \(D\) is uniformly positive. Conditional on \(W,H\), let \(X\) be the centered two-point unit-variance variable at \(x,-1/x\) with \(x>0\) such that \(x-1/x=m/(u_k\sqrt D)\). Set \(Y=\sqrt D X\) and \(g=u_k Y\). Thus
\[
        \mathbb E(Y\mid W,H)=0,\quad
        \mathbb E(Y^2\mid W,H)=D,\qquad
        \mathbb E(Y^3\mid W,H)=(m/u_k)D .
\]
Since \(u_k\ge1/\sqrt2\), the positive and negative outcomes are uniformly close to their sign values as \(m\to0\), and the probabilities have a positive common floor.
The following four labels are orthonormal.
\[
                        1,\ W,\ Y,\ U=Y\frac{W-z_k}{\sqrt{1-z_k^2}} .
\]
For example \(\mathbb E Y^2 W=z_k\) proves the last orthogonalization, and the formula for the conditional third moment gives \(\mathbb E Y^2 U=0\).

Use in these four channels the half-step actions \(B_1,qB_1,\widetilde C,q\widetilde C\), respectively. The unperturbed normalized entry quotient at \(m=e=0\) is
\[
               (1+q WW')\left(1+
                    \frac{\widetilde C_{kl}}{(B_1)_{kl}}YY'\right).
\]
It is uniformly at least \((1-q)(1-\chi'(1+\epsilon))>0\) on the allowed edges. For small \(m_*,e_*\) this margin persists, by uniform continuity in the compact ranges of \(z_k,m/u_k,\widetilde C_{kl}/(B_1)_{kl}\) and the finite signs. The spectrum contributed by the channels with factor \(q\) has absolute value at most \(q\). Their distinguished \(W\) eigenvector, constant across levels within its channel, has unit norm and multiplier \(\nu\) after squaring. The projection of \(g^2\) on these four channels is precisely
\[
                              1+d v+eW+mg.
\]
In particular the \(W\) coefficient is constant over the line, rather than a varying function which would generate further unwanted spectrum.

### 1.3. The remaining compact square orbit

Use the three-slot construction of UB with its levels \(K,\ldots,K+L'-1\), writing \(L'\) for a block length to distinguish it from the scalar \(L\) above. Replace both small copy amplitudes there, \(r^{-\alpha K}\) in slot 1 and \(r^{-\alpha k}\) in slot 2, by \(\delta r^{-\alpha K}\) and \(\delta r^{-\alpha k}\). Keep the slot-0 Jacobi channel generated by the remaining diagonal budget times \(c\). Require \(\delta\le1\), and take \(K\ge1\), so the new \(J\) is again isometric and intertwines the exact high multipliers. The useful estimates are
\[
       \|(Jc)_0\|\le\|c\|,\qquad
       \|(Jc)_k\|\le\sqrt2\,\delta r^{-\alpha k}\|c\|
                                             \quad(k\ge1).
\]
Here the slot-0 contribution vanishes for every \(k\ge1\). In (U4) use the same conditional formula with the present \(Y\) and three independent auxiliary signs, and set
\[
              \gamma_k=\frac{(Jc)_k}{\epsilon\sqrt{\pi_k}\,u_k^2}.
\]
The denominator without \(\epsilon\) is at least \(\sqrt{1-\rho}/2\) at zero and at least \(\sqrt{1-\rho}\,\delta r^{-\alpha k}\) elsewhere, since \(u_k^2\ge\delta r^{2k}\). Thus \(\|\gamma_k\|\le1/4\) follows from a sufficiently small \(c_*\) independent of \(\delta\). The labels satisfy
\[
     \mathbb E Z=\mathbb E Y Z=\mathbb E W Z=\mathbb E U Z=0,\quad
     \mathbb E ZZ^{\mathsf T}=I,\quad
     \mathbb E Y^2 Z=\epsilon\gamma_k,\quad
     \mathbb E Y ZZ^{\mathsf T}=T_k .
\]
These follow from \(\mathbb E(Z\mid Y,W,H)=\gamma_k H\), \(\mathbb E(ZZ^{\mathsf T}\mid Y,W,H)=I+YT_k\), and the displayed conditional moments of \(Y\). The high counting action has norm at most \(\sqrt{t_*}\) with tridiagonal level support. Choose \(t_*>0\) small enough that the additional entry quotients respect the fixed positivity margin and \(t_*<\nu\). This choice is independent of \(d\) because the mean motion is unchanged. Squaring the direct sum gives the transition \(P\). These identities prove (G1), with no restriction on the rate of decay of the nonzero coefficients \(c_i\).

For the late selected interaction sites of UB, set the slot-1 to slot-2 covariance term, and its transpose, to
\[
           (T_k)_{12}=
                  \frac{\xi\,\sigma_k}
                       {L' u_k\delta^2 r^{-\alpha K-\alpha k}}
\]
with the same signs as in UB. Choose the block lengths so large relative to \(K\) that
\[
          \delta^{5/2} r^{(1-\alpha)k-\alpha K}\ge1
                            \qquad(K+L'/8\le k<K+L').
\]
This is possible for each fixed \(d>0\). Since \(u_k\ge\sqrt\delta\,r^k\), the covariance term then has magnitude at most \(\xi/L'\), within the allowance for the fixed small \(\xi\). The compressed high-high interaction per selected row is again exactly \(\xi\sigma_k O_{kj}/L'\). All other \(T\)-entries are zero. Thus the compact high matrix and the polynomial range contradiction of UB hold unchanged. Weighted absolute integrability there used only geometric bounds on the probe and on the copy amplitudes, which persist here. The \(v\)- and \(W\)-to-high entries of the signed form vanish by \(\mathbb E(Y Z\mid W,H)=0\), and the remaining low coordinates define a bounded finite-rank extension, with \(\langle g,g e_i\rangle=c_i\). This proves the calibration lemma. \(\square\)

## 2. Generic smooth fourth-order records in the strict interval

**Theorem UG.** Fix \(D\ge4\), a positive heat step \(\tau\), and a pair \(b,\lambda\) satisfying (U1). There is a closed connected \(D\)-manifold with a nonempty open set of smooth metrics whose first two nonconstant multipliers are arbitrarily close to \(b,\lambda\), respectively, and strictly in (U1). On the intersection of that open set with the residual simplicity and cyclicity set [EC](../dimensions_20261227/generic_cyclicity.md), the complete first band has an **exact** compact-square line realization through order four as in (G1), with a bounded signed fifth form violating the polynomial range property of UC1 and critical moment strictly between five and six. The class can also be intersected with [FW](five_lower_windows.md) and the other generic smooth conditions. No fifth-order smooth matching is asserted.

Choose \(s\in(5/2,3)\) close enough to 3 that \(\mathcal H_s(b)<\lambda\). Set \(E_1=-\log b/\tau\), \(E_2=-\log\lambda/\tau>E_1\), and take \(\nu=b\lambda\) in the calibration lemma. We produce smooth examples with first three nonconstant energies \(E_1,E_2,E_1+E_2\) and the fourth energy arbitrarily large. Their first normalized eigenfunctions have fourth moment arbitrarily close to 1.

On \([-1,1]\) choose an even smooth weight \(w_\epsilon>0\), equal to \(\epsilon\) on \([-1/4,1/4]\), equal to 1 on the exterior halves \(|x|\ge1/2\), nondecreasing for \(x\ge0\), and at most 1. In the weighted Neumann problem with energy \(\int w_\epsilon |v'|^2\) and mass \(\int w_\epsilon |v|^2\), the first positive eigenvalue \(\sigma_\epsilon\) tends to zero by using an odd test equal to the two opposite signs beyond the central interval and linear inside it. The second nonconstant eigenvalue is at least 1. Indeed on the right half
\[
        \int_0^1 w_\epsilon(x)|v(x)-v(1)|^2 dx
                                  \le \int_0^1 w_\epsilon(x)|v'(x)|^2 dx
\]
by integrating \(|v(x)-v(1)|^2\le\int_x^1 |v'(y)|^2dy\) and using \(w_\epsilon(x)\le w_\epsilon(y)\) for \(x\le y\). The corresponding left inequality follows by reversal. Subtracting each half's weighted mean instead reduces the squared error. The codimension-two bound follows by the min-max principle.

The first positive eigenfunction \(v_\epsilon\) is odd, positive on the right and strictly increasing there. These follow from simplicity, the one interior zero of the first nonconstant mode and
\[
         w_\epsilon(x)v_\epsilon'(x)
                    =\sigma_\epsilon\int_x^1 w_\epsilon(y)v_\epsilon(y)\,dy .
\]
Normalize in probability volume. The two half estimates give convergence to the two endpoint values in \(L^2\) in the corresponding probability measures, so \(v_\epsilon(1)\to1\). The monotone bound gives \(\mathbb E v_\epsilon^4\to1\), since this moment is at least 1 and at most \(v_\epsilon(1)^2\).

Realize this exact weighted Neumann sector on a **closed smooth surface** by even reflection across both endpoints to a period-four coordinate, taking the metric \(dx^2+w_\epsilon(x)^2 d\theta^2\) and quotienting by the free isometry \((x,\theta)\mapsto(2-x,\theta+\pi)\), with \(\theta\) of period \(2\pi\). The fiber-independent functions descend precisely with Neumann endpoint conditions. Every nonzero fiber mode has energy at least 1 by \(w_\epsilon\le1\). Scale two copies of the metric by the constants \(\sigma_\epsilon/E_1,\sigma_\epsilon/E_2\) respectively and take their product. This gives exactly the first three displayed energies for sufficiently small \(\epsilon\). Every remaining energy is at least \(\min(E_1,E_2)/\sigma_\epsilon\). For \(D>4\) use an additional flat torus with all its nonconstant energies above this bound. These are constructions of individual smooth metrics at a fixed heat step. No changing discrete lattice is used.

Now choose \(\epsilon\) small once and for all, so the fourth nonconstant multiplier is below the uniform \(t_*\) of the calibration lemma and the first fourth moment is sufficiently close to 1. The first three energies are simple and these strict properties persist under small smooth perturbations. For a normalized first eigenfunction \(f\) after perturbation,
\[
                    \|f^2-1\|_2^2=\int f^4-1.
\]
Hence the absolute cubic \(|m|\), the absolute overlaps with the second and third eigenfunctions, and the entire remaining square coefficient norm are simultaneously below the requisite small bounds. Choose a residual metric there with nonzero overlaps at every level. Choose the second eigenfunction's sign to give \(d>0\), and use its actual multiplier as \(\lambda\), the third as \(\nu\) and all the other actual multipliers as \(t_i\). The constants of Section 1 are uniform in this neighborhood, even for a very small \(d\). The elementary identities for outer eigenvalue waits reduce all the smooth scalar data through four insertions to the normalization, eigenvalue, cubic and the positive fourth moments (G1). They therefore match exactly on the one chain. Its fifth form was chosen as in Section 1, concluding the proof. \(\square\)

The sharp distinction is visible even at a single record. For every such smooth source [CF](../dimensions_20261227/curvature_four.md) supplies a bounded comparison on a line through four, while UG supplies an unbounded one with those **same four tensors** for which no bounded line model can match the fifth form of UG. The smooth target has further multiplication identities. For instance [EC](../dimensions_20261227/generic_cyclicity.md) gives a nonzero second-to-fourth eigenline entry of multiplication by the smooth first probe. The corresponding entry in UG is zero. With the cyclic square and fixed signs, those entries are determined by the entire fifth record. The possibility of an unbounded exact line comparison carrying the smooth fifth form in (U1) remains unresolved.
