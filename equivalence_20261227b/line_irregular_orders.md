# An irregular pole at a zero or pole of an observed eigenfunction

Use the meromorphic curve, reached space, positive heat time and notation (I1) of [IU](line_irregular_units.md). The second local possibility has a spectral consequence beyond ordinary monodromy of a regular singular point.

**Theorem IO.** Assume the linear liminf of [L](lead_line.md). At a point of \(C\) suppose \(p\) has a pole of order \(k+1\ge2\) and \(t\) has order \(m\ne0\), with a negative order allowed for a pole. Then the fractional parts of
\[
                            |m|\,\nu/\lambda                   \tag{J1}
\]
as \(\nu\) runs through the reached spectrum form a set of size at most \(2q\), where \(q\) is the field-rank bound of IU. On an effective circle such a singularity is impossible for a complete observed band.

The argument reads the real powers in a directional expansion of heat vectors. The ordinary monodromy eigenvalues at an irregular point do not in general equal exponentials of its formal exponents. We use scalar monodromy only for solutions whose slow contribution vanishes on every relevant lift.

## 1. Choice of the decaying direction

Near the point use a local variable \(z\) with origin there. By (I2),
\[
                         r/p=-m/(\lambda z)+O(1).
\]
If \(m>0\) put \(w=u,\ P=p\). If \(m<0\) use the unit-independent change \(u=M w,\ M=p^{-1}e^{-\int p}\) of (I8), and put \(P=-p-2p'/p\). This factor \(M\) is the same for every energy. The equation becomes in either case
\[
     w''+P w'+P\big(-\beta_\nu/z+H_\nu(z)\big)w=0,\qquad
        P=c z^{-k-1}(1+O(z)),\qquad \beta_\nu=|m|\nu/\lambda,     \tag{J2}
\]
where \(c\ne0\) and \(H_\nu\) is holomorphic with bound \(C(1+\nu)\) on a fixed small disk. For the transformed equation this follows from (I8), since \(p'/p^2=O(z^k)\) and the extra term before division by \(P\) has at most a double pole.

Set \(x=-c z^{-k}/k\) and approach the point along any lift of the ray where \(x\) is positive real and tends to \(+\infty\). For fixed \(\nu\), multiplication of \(w\) by \(z^{-\beta_\nu}\) changes the equation to
\[
    g''+(P+2\beta_\nu/z)g'
             +\big(P H_\nu+\beta_\nu(\beta_\nu-1)/z^2\big)g=0.   \tag{J3}
\]
This is of type (I3) at that fixed energy, possibly on a smaller disk depending on the energy. By [IU, Sections 2–3](line_irregular_units.md), every solution of (J2) on a sector about the indicated ray is a linear combination of
\[
      z^{\beta_\nu} S_\nu(z),\qquad
      e^{-\int P}\frac{z^{-\beta_\nu}}{P+2\beta_\nu/z}\,D_\nu(z), \tag{J4}
\]
with \(S_\nu,D_\nu\) asymptotic to power series of constant term one. Here \(S_\nu,D_\nu\) denote the normalized solutions for (J3). The second term is exponentially small along the chosen ray. Only the **fixed-energy** asymptotics of (J4) are used. In particular the constants in those expansions need not be uniform over the spectrum.

## 2. A uniform estimate for the original equation

For every fixed path to a chosen ray and every \(N>0,\epsilon>0\), the continued normalized eigenfunctions after the common change in Section 1 satisfy
\[
       \sup_{x\ge x_0} x^N |w_\nu(x)|
                       \le C_{N,\epsilon}e^{\epsilon\nu}
                     \quad\text{for all sufficiently large }\nu . \tag{J5}
\]
Here \(x_0\) is a sufficiently large fixed positive number, and the path ends there. Constants may depend on that path. This estimate allows the unbounded powers in (J1) to be read under an actual heat sum.

Write \(W(x)=w_\nu(z(x))\) in this section only. Using \(dx/dz=P_0=c z^{-k-1}\), (J2) becomes
\[
                   \ddot W+A(x)\dot W+B_\nu(x)W=0 ,
\]
where dots are \(x\)-derivatives. With \(\sigma=|m|/(k\lambda)>0\),
\[
 \begin{aligned}
  A&=P/P_0+P_0'/P_0^2=1+O(x^{-1/k}),\qquad
                              \dot A=O(x^{-1-1/k}),\\
  B_\nu&=(P/P_0^2)(-\beta_\nu/z+H_\nu)
      =(\sigma\nu/x)\big(1+O(x^{-1/k})\big)\quad(\nu\ge1).
 \end{aligned}                                                    \tag{J6}
\]
The primes in \(P_0'\) denote \(z\)-derivatives, and the identity \(z P_0=-kx\) gives the positive leading coefficient even on a complex ray. All bounds are uniform in \(\nu\ge1\). The initial data at \(x_0\) cost a polynomial in \(1+\nu\) times \(e^{C\sqrt{1+\nu}}\) by (O4), including the fixed nonzero gauge at this point.

Put \(\omega=(\sigma\nu/x)^{1/2}\). On \(x_0\le x\le L\nu\), for a fixed large \(L\), the state \((W,\dot W/\omega)\) has matrix
\[
                 \begin{pmatrix}0&\omega\\-\omega&-1\end{pmatrix}
                            +O\big((1+\omega)x^{-1/k}\big).
\]
The first matrix has nonpositive Hermitian part, and the estimate includes the derivative of \(\omega\). The integral of the error bound on this interval is \(o(\nu)\). Indeed \(\int_{x_0}^{L\nu} x^{-1/k}dx=o(\nu)\), and the integral of \(\sqrt{\nu/x}\,x^{-1/k}\) is \(O(\sqrt\nu)\) for \(k=1\), \(O(\sqrt\nu\log\nu)\) for \(k=2\), and \(O(\nu^{1-1/k})\) otherwise. Norm comparison gives \(e^{o(\nu)}\) control of the state, including initial cost. Multiplying by \(x^N\) here costs at most a fixed polynomial.

On \(x\ge L\nu\) use instead \(Z_1=W+\dot W/A,\ Z_2=\dot W\). The system is
\[
     \frac{d}{dx}\binom{Z_1}{Z_2}
        =\begin{pmatrix}
             -B_\nu/A & (B_\nu-\dot A)/A^2\\
             -B_\nu & -A+B_\nu/A
          \end{pmatrix}\binom{Z_1}{Z_2}.
\]
Choose \(x_0\) large enough for \(\Re(B_\nu/A)\ge\omega^2/2\) and \(\Re A\ge3/4\). The off-diagonal sizes are \(O(\omega^2)\) since \(|\dot A|\le C\omega^2\) here. Choose \(L\) sufficiently large that \(\omega^2\le\sigma/L\) makes the second diagonal real part at most \(-1/2\) and the cross terms absorbable by the two diagonal losses. For example \(C\omega^2|Z_1 Z_2|\le\omega^2|Z_1|^2/4+C^2\omega^2|Z_2|^2\). Thus the Hermitian part is at most \(-c_1\omega^2 I\) for a fixed \(c_1>0\). At the transition the change of state has bounded norm independent of \(\nu\), since \(\omega(L\nu)=\sqrt{\sigma/L}\). We obtain
\[
                 |W(x)|\le C e^{o(\nu)}
                             (x/(L\nu))^{-c_1\sigma\nu}.
\]
This proves (J5). The proof of (J5) estimates the original system, bypassing any large-order connection coefficients in the normalized formal solutions.

## 3. Extracting the fractional classes visible in slow terms

Use a fixed ordinary initial arc and the logarithm determination on each continued ray. Call an eigenfunction visible at this puncture if some path and ray as above give a nonzero first coefficient in the slow term of (J4). For each finite power threshold, (J5) shows that the directional expansion of any heat vector, after the same common gauge change, is obtained by summing just finitely many eigenfunction expansions up to that threshold. In fact take \(N\) so large that \(kN\) exceeds the threshold and \(\epsilon<\tau/2\). Then by Cauchy–Schwarz, the tail over sufficiently high energies is \(O(|z|^{kN})\) on the ray, using the finite heat trace. For the other finitely many terms (J4) applies. Ordinary continuation before entering the ray is justified by (O4). The set of possible exponents \(\beta_\nu+j,\ j\in\mathbb N_0\), is discrete with finitely many below each bound because the reached generator has compact resolvent. These expansions are unique by successive leading terms. Each coefficient is a continuous functional of the heat preimage because it uses only finitely many spectral components.

For a fractional class \(a_0\in[0,1)\), project the expansion to its powers in \(a_0+\mathbb Z\) and remove the common factor \(z^{a_0}\). The result is a formal Laurent series. Multiplication by any polynomial in \(t\) acts by its ordinary meromorphic Laurent series in \(z\) and preserves each fractional class. One may take any fixed finite collection of path and fractional-class tests. Use the same local coordinate on the curve, so that the Laurent series of \(t\) itself is independent of path. The common gauge in (J2) may be multivalued but multiplies each column of a given row by the same factor.

On any \(q+1\) columns in \(W=KE\), clear the rational dependence from L. Evaluating along each of the selected paths and extracting each indicated fractional class gives the same polynomial dependence over \(\mathbb C((z))\). Its coefficients are not all zero because \(t\) is nonconstant. Thus every size-\((q+1)\) determinant of these formal series vanishes. The valuation of each input series has a common lower bound (in fact zero after removing the chosen fractional part). Every coefficient of the determinant uses only finitely many coefficients of the input series, so continuity in the preimage norm and density of \(E\) pass the determinant identities to every heat vector, in particular every individual eigenfunction.

If \(q+1\) visible eigenfunctions have different fractional parts in (J1), choose one witnessing path and fractional-class row for each. The resulting square matrix is diagonal with nonzero formal entries, a contradiction. Thus the visible fractional parts have cardinality at most \(q\).

## 4. Solutions with no visible slow term

For an energy lacking a visible eigenfunction, choose any nonzero eigenfunction and continue it toward the puncture. Along every lifted positive \(x\)-ray it is in the fast line of (J4). In the notation of (J4), the normalized fast solution \(D_\nu\) extends with limit one on
\[
                |\arg x-2\pi l|<3\pi/2-\epsilon_0
                              \qquad(l\in\mathbb Z)
\]
when normalized on the corresponding ray. These sectors overlap for successive \(l\). In each sector the continued solution equals a nonzero constant times the displayed fast solution, by identity of germs on the ray. Upon division by the common factor
\[
                e^{-\int P} z^{-\beta_\nu}/(P+2\beta_\nu/z),
\]
with continuously chosen primitives and logarithms, it therefore has the same leading constant in adjacent sectors. Indeed both normalized solutions tend to one on the overlap. This proves equality of these constants throughout a turn. On returning after a positive turn of the \(z\)-coordinate the normalized series solution of (I8) for (J3) on the corresponding ray agrees with the initial one, since its meromorphic coefficients are single valued and the normalized bounded solution there is unique by (I7).

It follows that for the gauged function \(w\) the local continuation is scalar with multiplier
\[
                         e^{-2\pi i(\operatorname{res}P+\beta_\nu)} .
\]
Returning to \(u\) multiplies this by one number independent of \(\nu\). This conclusion uses the stipulated absence of slow terms on **all** the lifts. It would not follow from a formal solution on a single sector.

If there were \(q+1\) different such multipliers, evaluate the eigenfunctions after \(n=0,\ldots,q\) turns at one ordinary point on the approach, avoiding the zeros of the finitely many initial branches. The resulting matrix is a Vandermonde up to nonzero column factors. This contradicts [the ordinary continuation rank bound (O5)](line_analytic_ode.md). Thus this second class contributes at most \(q\) fractional parts. Together with Section 3 this proves the bound \(2q\) in IO.

## 5. Circle spectrum and the first nonconstant correction

Suppose the effective quotient of [RQ](review_lead_line.md) is a circle of length \(L\), with density \(j\) in arclength \(s\). Write \(\psi=\sqrt j\). The unitary change \(u\mapsto\psi u\) gives the periodic operator \(-\partial_s^2+V\) with \(V=\psi''/\psi\). The reached space is the full circle space. Write bars for averages in ordinary arclength and \(N=2\pi n/L\), \(n\) a positive integer. For every sufficiently large \(n\) there is a reached eigenvalue
\[
         \nu_n=N^2+\overline V+
                  \frac{\overline{(V-\overline V)^2}}{4N^2}
                                 +O(N^{-3}).                    \tag{J7}
\]
For a direct proof set \(h_1=V-\overline V,\ h_2=-h_1'\) and
\[
         h_3=-h_2'-h_1^2+\overline{h_1^2},\qquad
                     h=\sum_{l=1}^3 h_l/(2iN)^l .
\]
These functions have zero mean. The periodic test vector
\[
                    \exp\!\left(iNs+\int_0^s h(v)\,dv\right)
\]
has nonzero norm. The ratio of the operator applied to this vector to the vector itself is \(N^2+V-2iNh-h'-h^2\). Substitution gives the claimed scalar with a uniform \(O(N^{-3})\) remainder. The self-adjoint spectral distance bound proves (J7). In particular this computation does not need a choice between the two nearly equal levels in a high periodic cluster.

Set \(b=|m|/\lambda>0\). The second finite differences of \(b\nu_n\) lie in a fixed finite union of translates of \(\mathbb Z\), by the fractional-part conclusion. They converge to \(2b(2\pi/L)^2\), so they are eventually exactly constant. Thus \(\nu_n\) agrees for large \(n\) with a single quadratic polynomial. Comparing (J7) identifies it as \(N^2+\overline V\) and forces the variance of \(V\) to vanish. Since \(\psi>0\) is periodic and \(\psi''=V\psi\), integrating shows that this constant \(V\) is zero, so \(j\) is constant as well. The complete observed cutoff is nonconstant and therefore contains the first flat phase pair, excluded even under the one-center liminf by [SE1 and its circle application](review_sheet.md). This completes IO. \(\square\)

## 6. Consequence for two distinct observations

**Corollary IO2.** Under the linear liminf and a complete cutoff, an effective circle cannot have two independent nonconstant observed eigenfunctions, even at distinct energies. More generally an effective circle is impossible whenever the observed nonconstant eigenfunction \(t\) and its squared gradient are meromorphic on a common compact curve as in IU.

Here is the slightly more general double-pole argument needed for the last sentence. A point at which \(p\) has at most a simple pole has \(r\) of order at most two by (I2). If any such \(r\) has a double pole, write
\[
                   c=(1-p_{-1})/2,\qquad \gamma=-r_{-2}\ne0 .
\]
The [regular-singular monodromy bound (O3)](line_analytic_ode.md) implies that the exponentials of \(2\pi i(c\pm\sqrt{c^2+\gamma\nu})\) form a finite set as \(\nu\) runs over the reached spectrum. Bounded moduli above and below imply bounded imaginary parts of both roots. Hence \(\gamma>0\) is real, since every other nonzero complex direction makes the imaginary parts grow at order \(\sqrt{\nu}\). The probe \(t\) itself is a meromorphic solution of energy \(\lambda>0\). Its integer order \(a\) satisfies \(a^2-2ca-\gamma\lambda=0\). Thus \(a\ne0\) and \(c\) is real. Now the argument in [SE2](review_sheet.md) or [OR](line_analytic_ode.md) applies: finite fractional parts for \(\sqrt{c^2+\gamma\nu_n}\) and (J7) make its consecutive differences eventually constant. Its error from \(\sqrt\gamma N\) tends to zero. Hence \(c^2+\gamma\overline V=0\). Since \(\overline V=\overline{(\psi'/\psi)^2}\ge0\), the density is constant and SE1 excludes the circle.

At a higher pole of \(p\), IO excludes a zero or pole of \(t\). All remaining points meet the hypotheses of IU, which excludes the entire record. This proves the general statement. Two independent nonconstant observations supply precisely the compact-curve hypothesis by [RL8 and its gradient computation](review_lead_line.md): one eigenprobe is algebraic over the other, and the squared gradient is rational in the pair. For the construction of the curve from a real strip see [OR, Section 4](line_analytic_ode.md). No embedding of the complex continuation surface in a physical space is required.
