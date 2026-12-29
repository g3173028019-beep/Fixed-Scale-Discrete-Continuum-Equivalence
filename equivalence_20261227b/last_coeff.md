# A polynomial first derivative for the square coefficient of every isolated high even line

The moving high eigenfunction can be removed from the dangerous part of the first variation exactly. For a normalized high even eigenfunction \(\phi\) at energy \(\mu\), use a density variation \(h=\rho H\) with
\[
              H\phi=\mu^{-1}(L_\rho-\mu)(\chi\phi^4).
                                                                    \tag{LC1}
\]
The quotient defining \(H\) extends smoothly across the nodal set by the product rule. Testing the variation of \(\phi\) against (LC1) cancels its reduced resolvent. A weighted gradient estimate then gives a polynomial lower derivative, independently of the high spectral gap. The gap is needed for the polynomial approximation to the direction and for maintaining the derivative under small changes of density.

## 1. Statement and scope

Use the even conformal densities \(\rho\) of [NO](next_octaves.md) on the unit sphere, with \(\sigma\) round probability measure and
\[
   L=L_\rho=\rho^{-1}L_0,\qquad
   \|\rho\|_{\log}=\sum_{\ell\ {\rm even}}e^{\log^2(2+\ell)}
                                            \|P_\ell\rho\|_{2,\sigma}.
\]
Work in a sufficiently small fixed ball from [NG §2](next_review_gevery.md), close to the round metric, with the first odd line simple and uniformly isolated. As in [NM §1](next_metric.md), the entire first triple is close in \(C^k\) for any fixed required \(k\) to the round linear span. Use \(L^2(\rho\,d\sigma)\) normalization unless otherwise specified. Write \(f\) for the first odd mode, \(\lambda\) for its energy, and
\[
                 c_\phi=\int f^2\phi\,\rho\,d\sigma .
\]
The spectral gap \(\Delta_\phi\) below means the distance to other levels in the even sector only, counting multiplicity, capped at one. A multiple line has gap zero.

**Theorem LC.** Fix \(A_*>0\) and any fixed positive constants \(a<b\). On all sufficiently large dyadic \(B\), for every density in the ball and every even line with
\[
        aB^2\le\mu\le bB^2,\qquad
                        \Delta_\phi\ge e^{-A_*\log^2 B},          \tag{LC2}
\]
there is a real even spherical polynomial \(w_\phi\) of degree at most \(B^{2k}\), with \(\|w_\phi\|_{2,\sigma}=1\), for which the derivative with consistently chosen signs satisfies
\[
                            |D c_\phi[w_\phi]|\ge c B^{-4}.       \tag{LC3}
\]
Here \(k\) is a fixed positive integer depending on \(A_*\) and the uniform data. All the lines in (LC2) can be treated by one additional perturbation of round \(L^2\) size at most \(e^{-8k^2\log^2B}\) in that polynomial space, preserving their gaps up to a factor of two and giving
\[
                              |c_\phi|\ge e^{-C_*\log^2 B}       \tag{LC4}
\]
on every continued line. The perturbation tends to zero in the logarithmic norm. One can increase \(k\) further, at the cost of increasing \(C_*\).

**Almost-sure version.** Under the same independent dyadic ball law used in NO §3, with probability one every line satisfying (LC2) for the final density satisfies (LC4) for every sufficiently large dyadic \(B\). This is simultaneous for any countable list of \(A_*,a,b\), with constants allowed to vary, and also holds after adding any independent background series kept in the same small ball with room for the perturbations. No independence between the event of a large gap and the event of a visible square coefficient is assumed. Thus a supply of order \(B^2\) such gapped lines at a scale gives the same order of visible coefficients. This result does not itself prove that many gaps.

## 2. Uniform estimates on eigenfunctions

We record an elementary supremum estimate sufficient for the proof. In the stated ball, for \(\mu\asymp B^2\) and \(\|\phi\|_2=1\),
\[
           \|\phi\|_\infty\le C B^{3/4},\qquad
                      \|d\phi\|_\infty\le C B^{7/4}.            \tag{LC5}
\]
In a fixed stereographic patch the equation is \(-\Delta_{\mathbb R^2}\phi=\mu V\phi\) with uniformly positive smooth \(V\). At any point \(x_0\) in an interior subpatch localize by a cutoff of radius \(B^{-1/2}\), equal to one near \(x_0\), writing \(u\) for the cut function. Global normalization and the energy form give
\[
       \|u\|_2\le C,\qquad
        \|(-\Delta_{\mathbb R^2}-\mu V(x_0))u\|_2\le C B^{3/2}.
\]
Indeed the potential difference costs \(O(\mu B^{-1/2})\), the cross derivative costs \(O(B^{1/2}B)\) and the second cutoff derivative costs \(O(B)\). Fourier inversion and Cauchy–Schwarz use
\[
       \int_{\mathbb R^2}
          \frac{d\xi}{1+(|\xi|^2-\mu V(x_0))^2/B^3}
                         \le C B^{3/2},
\]
by the substitution \(s=|\xi|^2\). This proves the first bound. Rescale a smaller ball by \(B\) to a fixed unit ball. The rescaled equation has a potential uniformly bounded with its first derivatives. Interior elliptic estimates through \(H^3\) followed by \(C^1\) embedding give the second bound. Finitely many patches suffice.

We also need a uniform amount of the high eigenfunction away from the critical points of the first mode. For densities sufficiently near the round metric, \(f\) is \(C^2\)-close to some normalized linear coordinate, up to its sign. This follows by projecting onto the isolated first triple and using the uniform elliptic estimates. Its only critical points are an antipodal pair \(p,-p\). Indeed outside small caps the gradient is bounded below, and in the caps strict convexity or concavity persists in local coordinates. The nondegenerate Hessian there gives
\[
            A=|df|^2_{\rho g_0}\ge c V_0,\qquad
      V_0(\omega)=1-(p\cdot\omega)^2,\qquad \chi=V_0^2 .         \tag{LC6}
\]
The function \(\chi\) is an even round polynomial of degree four. Its dependence on \(p\) is harmless since the direction is constructed at one fixed density.

For completeness a local multiplier identity prevents concentration of a whole eigenfunction in the two caps. Put \(z=p\cdot\omega\) and use the vector field \(X=-z\nabla_{g_0}z\). Its symmetric covariant derivative for \(\rho g_0\), viewed as a quadratic form on tangent vectors, is uniformly positive on sufficiently small caps and bounded everywhere. At the round metric the form is \(z^2g_0-dz\otimes dz\), and the claim follows also by \(C^1\) closeness. All the following derivatives and integrals use the metric \(\rho g_0\). Testing \(L\phi=\mu\phi\) against \(X\phi\) and integrating by parts gives
\[
 \int\langle\nabla_{\nabla\phi}X,\nabla\phi\rangle
       =\tfrac12\int(\operatorname{div}X)(|d\phi|^2-\mu\phi^2)
       =-\tfrac14\int L(\operatorname{div}X)\phi^2=O(1).
\]
Since the total gradient energy is \(\mu\), at least \(c\mu\) lies off the caps. Consequently \(\int V_0|d\phi|^2\ge c'\mu\). Testing against \(V_0\phi\) gives \(\mu\int V_0\phi^2=\int V_0|d\phi|^2+\tfrac12\int (LV_0)\phi^2\), so \(\int V_0\phi^2\ge c''>0\). Jensen for the probability \(\phi^2\rho\,d\sigma\), then Cauchy–Schwarz, yields
\[
                 I:=\int V_0^3\phi^4\,\rho\,d\sigma\ge c_2>0 .   \tag{LC7}
\]
All constants are independent of the high line, including when the even eigenvalue is near a collision.

## 3. Removing the moving eigenline from the leading derivative

Write \(\langle\ ,\ \rangle\) for the real weighted inner product. For a simple even line write \(c=c_\phi\) temporarily. In the appropriate parity spaces solve
\[
   (L-\lambda)u=f\phi-c f,\quad u\perp f,\qquad
   (L-\mu)v=f^2-c\phi,\quad v\perp\phi .
\]
For an additive variation of density \(h=\rho H\), differentiation of the generalized eigen-equations and the normalizations gives
\[
 D c_\phi[h]=
       \langle H,f^2\phi+2\lambda f u+\mu\phi v
                                      -c(f^2+\tfrac12\phi^2)\rangle .
                                                                    \tag{LC8}
\]
For example \(\langle f,\dot f\rangle=-\langle H,f^2\rangle/2\) and \(\langle (L-\mu)v,\dot\phi\rangle=\mu\langle v,H\phi\rangle\). All signs here use the positive Laplacian. Uniform smoothness of the low line implies \(|c|\le C_M B^{-M}\) for every fixed \(M\), by applying powers of \(L\) to \(f^2\).

We have the uniform estimate
\[
                           \|u-\mu^{-1}f\phi\|_2\le C B^{-3}.     \tag{LC9}
\]
Indeed \((L-\lambda)(f\phi)=\mu f\phi-2\langle df,d\phi\rangle_g\). The reduced inverse at \(\lambda\), applied to the orthogonal projection of \(\langle df,d\phi\rangle_g\), has \(L^2\) norm \(O(B^{-1})\). To see this test against a unit vector, move the reduced inverse onto it to get \(w\) of uniformly bounded \(H^2\) norm, and integrate the derivative on \(\phi\) by parts. The result pairs \(\phi\) with \(-\operatorname{div}(w\nabla f)\) of bounded \(H^1\) norm, gaining \(\mu^{-1/2}\) by the energy form. The component along \(f\) in (LC9) is bounded by \(|c|/\mu\). This proves (LC9).

Now make the specific choice (LC1), defined globally by
\[
        H=3\chi\phi^3+
          \mu^{-1}\big((L\chi)\phi^3
                 -12\chi\phi |d\phi|^2
                 -8\phi^2\langle d\chi,d\phi\rangle_g\big).       \tag{LC10}
\]
It is real and even. Its norm satisfies
\[
                           \|H\|_2\le C B^{3/4} I^{1/2}.         \tag{LC11}
\]
For the first term use \(\chi^2=V_0^4\le V_0^3\) and (LC5). For the second, \(L\chi\) is uniformly bounded and \(\mu^{-1}\|\phi^3\|_2=O(B^{-1/2})\) by (LC5). For the third use
\[
 3\int\chi^2\phi^2 |d\phi|^2
       =\mu\int\chi^2\phi^4-\tfrac14\int L(\chi^2)\phi^4
                           \le C\mu I .
\]
Here \(|L(\chi^2)|\le C V_0^3\) since \(|dV_0|^2\le C V_0\). Bounding the remaining gradient factor by (LC5) gives \(O(B^{3/4}I^{1/2})\) after division by \(\mu\). Finally \(|d\chi|^2\le C V_0^3\), which bounds the last term by \(O(B^{-1/4} I^{1/2})\). This proves (LC11).

The high reduced inverse in (LC8) could have norm \(1/\Delta_\phi\). It disappears from the next identity:
\[
  \langle H,f^2\phi+\mu\phi v\rangle
     =\mu^{-1}\langle\chi\phi^4,Lf^2\rangle
                                -c\langle\chi\phi^4,\phi\rangle .
\]
This is exactly (LC1), self-adjointness and the equation for \(v\). Moreover
\[
       \langle H,f^2\phi\rangle
          =\mu^{-1}\langle\chi\phi^4,Lf^2\rangle
                                     -\langle\chi\phi^4,f^2\rangle .
\]
Use (LC9) in \(2\lambda\langle H,f u\rangle\) and combine these identities. Since \(Lf^2-2\lambda f^2=-2A\), one obtains
\[
   D c_\phi[\rho H]=
      -\frac{2}{\mu}\int \chi A\phi^4\,\rho\,d\sigma
      +\frac{2\lambda}{\mu^2}\langle\chi\phi^4,L f^2\rangle
      + O(B^{-9/4}I^{1/2})+O_M(B^{-M}) .                        \tag{LC12}
\]
The terms with \(c\) are rapidly small because all other norms in them are polynomial by (LC5), (LC10) and normalization. The second displayed term is \(O(B^{-5/2})\) from \(\|\phi\|_4^4\le C B^{3/2}\). By (LC6)–(LC7) the negative first term dominates both errors. In particular
\[
                 D c_\phi[\rho H]\le -c_3 B^{-2} I,\qquad
                        \|\rho H\|_{2,\sigma}\le C B^{3/2}.     \tag{LC13}
\]
The last bound follows from (LC11) and \(I\le C B^{3/2}\). Up through (LC13), simplicity alone suffices in the even sector. No inverse-gap loss appears in this chosen derivative.

## 4. A polynomial direction and stability across a full random block

The loss in replacing the density direction by a polynomial must be small relative to the gap. We supply that estimate uniformly in the logarithmic ball. Denote by \(P_{>n}\) the high round harmonic projection. The weighted bound implies, for \(n\) large,
\[
                    \|P_{>n}\rho\|_\infty\le C e^{-\frac12\log^2 n}.
\]
Use the equation \(L_0\phi=\mu\rho\phi\). The product of two polynomials of degrees at most \(\lfloor n/2\rfloor\) has no terms above degree \(n\). Therefore with \(T_n=\|P_{>n}\phi\|_{2,\sigma}\),
\[
              T_n\le C B^2 n^{-2}
                     \left(T_{\lfloor n/2\rfloor}
                                +\|P_{>\lfloor n/2\rfloor}\rho\|_\infty\right).
\]
For \(n\ge B^8\) iterate \(\lfloor\log_2(n)/2\rfloor\) times. Every visited argument is at least \(\sqrt n/2\), the prefactor is at most \(n^{-1/2}\) for large \(n\), and the density tails are bounded by \(C e^{-c\log^2 n}\) there. The remaining unexpanded norm is bounded, multiplied by \((n^{-1/2})^{\lfloor\log_2(n)/2\rfloor}\). Thus \(T_n\le C e^{-c'\log^2 n}\). The round degree-\(\ell\) derivative estimate \(C(1+\ell)^{3/2}\|P_\ell\phi\|_2\) from NM, followed by summation, gives for \(n\ge 2 B^8\)
\[
                \|P_{>n}\phi\|_{C^1}\le C e^{-c_4\log^2 n} .     \tag{LC14}
\]

In \(h=\rho H\) from (LC10), the factor \(\rho\) cancels the metric inverse in all differentiated terms. Explicitly the expression is
\[
    3\rho\chi\phi^3+
      \mu^{-1}\big((L_0\chi)\phi^3
             -12\chi\phi |d\phi|_{g_0}^2
             -8\phi^2\langle d\chi,d\phi\rangle_{g_0}\big).
\]
Replace \(\rho,\phi\) by their round truncations through \(n=B^k\) for a fixed large integer \(k\). The new \(h_{\rm pol}\) is a real even spherical polynomial of degree at most \(6n+10\), since the tangential gradient of a restricted ambient polynomial is its ambient gradient projected by \(I-\omega\omega^{\mathsf t}\). By (LC14) and (LC5) the supremum error is at most \(C B^C e^{-c_5 k^2\log^2 B}\), with \(c_5>0\) independent of \(k\). For a general direction the first variation (LC8) has norm at most \(C B^2/\Delta_\phi\) on the supremum unit ball by the two reduced resolvent estimates. Choose \(k>9\) with \(c_5 k^2>A_*+10\), enlarging it as needed. Thus (LC13) still holds with half the lower magnitude. The degree is below \(B^{2k}\) for large \(B\). Round \(L^2\) normalization gives (LC3), with room since \(B^{-2}/B^{3/2}=B^{-7/2}\).

Here are details of stability on the full block. Let \(d=B^{2k}\), \(\varepsilon=e^{-8k^2\log^2 B}\), and perturb by an arbitrary polynomial in its radius-\(\varepsilon\) round \(L^2\) ball. Its supremum is at most \(C d\varepsilon\) by the round projection kernel, and its logarithmic norm is at most \(C B^k e^{\log^2(2+d)}\varepsilon\). Both tend to zero. Take the initial ball with a slightly larger one having the same uniform estimates. By min–max and density comparison the affected eigenvalues at energy \(O(B^2)\) move by at most \(C B^2 d\varepsilon\), preserving the gaps in (LC2) up to a factor two. The high eigenfunction signs can be chosen continuously on the block by continuation from the center, or by taking positive inner product with the starting line after projection. The spectral displacement is far below the separation.

At every point of the block, for additive directions \(p_1,p_2\) one has
\[
       |D^2 c_\phi[p_1,p_2]|
          \le C B^4\Delta_\phi^{-2}\|p_1\|_\infty\|p_2\|_\infty  \tag{LC15}
\]
with \(\Delta_\phi\) the starting gap up to a constant. To verify this take a single direction of supremum one and use polarization. Differentiating \(L_0\phi=\mu\rho\phi\) gives \(|\dot\mu|\le C B^2\) and \(\|\dot\phi\|_2\le C B^2/\Delta_\phi\) by the reduced resolvent and normalization. Differentiating \(\dot\mu=-\mu\int p_1\phi^2\,d\sigma\) gives \(|\ddot\mu|\le C B^4/\Delta_\phi\). The twice-differentiated equation has right-hand side bounded by \(C B^4/\Delta_\phi\) on the complement of the eigenline in the weighted equation, and the twice-differentiated normalization costs at most \(C B^4/\Delta_\phi^2\) along it. Thus \(\|\ddot\phi\|_2\le C B^4/\Delta_\phi^2\). For \(f\) both derivatives are bounded in \(H^2\), hence in supremum, by the fixed first gap and the same equations. Differentiating the coefficient integral proves (LC15). These bounds need no derivatives of the density direction.

In particular the derivative along the chosen unit \(w_\phi\) of (LC3) changes on the block by at most
\[
              C B^4 e^{2A_*\log^2 B} d^2\varepsilon=o(B^{-4}).
\]
Thus it has fixed sign and magnitude at least \(cB^{-4}/2\) throughout the block. Equip the block with uniform Euclidean volume. For any \(M>0\), each parallel line meets the event \(|c_\phi|<\varepsilon B^{-M}\) in length at most \(C\varepsilon B^{4-M}\) by the mean value theorem. The dimension is \(O(d^2)\), so by the ball-slice ratio used in [NO §3](next_octaves.md) its probability is at most \(C B^{4+2k-M}\). There are \(O(B^2)\) tested even lines by uniform Weyl upper counting or round comparison. Taking \(M=2k+12\) makes the union probability \(O(B^{-6})\). A single successful perturbation proves (LC4), for instance with \(C_*=8k^2+1\) for large \(B\). The probability-volume normalization multiplies the coefficient by \((\int\rho\,d\sigma)^{1/2}\), absorbed in this exponent margin.

## 5. The same law as NO and implications for the product

For a dyadic test \(B\), condition on all blocks of the NO series except the block at \(B'=B^k\). Its degree is exactly \((B')^2=d\) and its radius exactly \(\varepsilon\). If a final even eigenvalue satisfies (LC2), its index at the conditional center has energy in \([a B^2/2,2bB^2]\) and gap at least \(e^{-(A_*+1)\log^2 B}\), by min–max. Use those enlarged constants throughout the choice of \(k\). All such center indices are finite in number, and their chosen derivative directions can be fixed after conditioning. The preceding union bound holds on every section, whether or not the final gaps will be large. This proves a bound \(O(B^{-6})\) for the event that **some final line has the requested gap but fails (LC4)**. All events are measurable by the local simple-eigenvalue projections and eigenvalue continuity. No measurable selection of the witnessing direction is needed to bound the volume of each section. Borel–Cantelli and countable intersection give the almost-sure version. Neither aliasing of the polynomial degrees of the blocks nor dependence of events at different scales affects this argument.

If one obtains \(k_B\gtrsim B^2\) even lines satisfying (LC2) on every sufficiently large dyadic \(B\), the product argument of NO can use this count instead of one line per window. Here is the quantitative conversion for a single input clock. Choose \(k_B\asymp B^2\) such lines on the second sphere. Their positive heat nodes have absolute values at least \(e^{-C B^2}\) and pairwise gaps at least \(e^{-C B^2-A_*\log^2 B}\) up to fixed scaling constants, by the mean value theorem. Polynomial interpolation as in [NG §5](next_review_gevery.md) and (LC4) costs at most \(e^{C k_B B^2}\) in input coefficient one-norm. Use a second-factor truncation above \(B^6\) and a first-factor dyadic output scale \(Q\gg B^{4r+6}\) with \(\log Q=O_r(\log B)\). The original (NO8) output packets there suffice. The translated rank argument then gives \(|B_D(o)|\gtrsim D^{r+1/2}\) at radii comparable to \(B^4\), and hence eventually all radii when the gap hypothesis holds at every large dyadic scale. This consequence is conditional on the number of sufficiently gapped lines. The coefficient estimate itself requires no such counting assumption.

**Corollary using [LSQ](last_spacing.md).** On the common probability-one event with LSQ, take \(a=1,b=4,A_*=41\) in (LC2). Levels above \(10B^2\) cannot affect these gaps. Weyl counting on the antipodal quotient now gives the required \(k_B\asymp B^2\) lines, so the preceding product consequence holds. The intervals \([B^2,4B^2]\) for successive dyadic \(B\) cover all high energies. With the qualitative nonvanishing from NO for the finitely many others, one obtains almost surely for all sufficiently large \(B\) a uniform lower bound \(e^{-C\log^2 B}\) for all positive even lines through \(5B^2\), increasing the fixed \(C\) to absorb the next dyadic scale. The constant line is automatic.

For \(a_0\) independent input times giving sums in \((0,C T]\) with separation at least \(e^{-CT}\) and \(T\asymp B^{2/a_0}\), take at least \(k_B\asymp B^2\) sums, reducing the fixed count fraction if needed. The cofactor estimate of [NO §4](next_octaves.md) gives the input cost \(e^{C' T B^2}\). Indeed the normalized determinant ratio costs \(e^{O(TB^2)}\), while restoring the two Vandermondes costs at most
\[
               (k_B-1)!\exp\!\big(O(k_B(T+\log^2 B))\big)
                                                  \le e^{O(TB^2)}.
\]
Thus \(D\asymp TB^2\) supplies gain \(a_0/(a_0+1)\) over \(r\) in the ball exponent. This includes \(a_0=2\) along unbounded scales for every independent pair by the rational approximation argument of NO §5, now taking \(B\asymp q\) dyadic small enough that \(T<q/2\). It holds at all large radii for rationally independent algebraic times with \(a_0=r\). The stronger logarithmic spacing condition \(O(T)\) in this calculation matters when using \(B^2\) lines instead of \(B\).
