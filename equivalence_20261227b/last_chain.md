# Exponent addition at order six on the embedding product

This note sharpens [L6](last_six.md). It uses a two-stage adjoint inclusion suggested during the [analytic review](last_review_analytic.md). The resulting count already forces \(3r+1\) Euclidean coordinates for six observations by a direct argument with the same sampling density.

## 1. A chain of two exact injections

Retain the notation for the two surfaces in L6. The first coordinate letters are \(f_1,f_2,f_3\), with \(f=f_1\), and the second factor's first odd letter is \(h\). Let \(\mathcal G=\operatorname{span}\{h\}\) and define
\[
  Z_0=\mathcal O_1\otimes\mathcal G,\quad
  Z_1=\mathcal E_1\otimes\mathcal G,\quad
  Z_2=\mathcal E_1\otimes\mathcal O_2,\quad
  Z_3=\mathcal E_1\otimes\mathcal E_2.
\]
Both \(Z_1,Z_3\) lie in the pair space. Also \(Z_1\subset Z_2\). Let \(d_j(D)=\dim\mathscr R_{Z_j}(D)\), where these spaces are the separate projections of the smooth row spans as defined in L6. Use just one listed \(t>0\) in the adjoint and write \(J_D=\binom{D+r}{r}\).

**Lemma CH.** For every finite ball of a comparison through six,
\[
                          |B_{3D+2}(o)|\ge J_D^2\,d_0(D).
                                                                  \tag{CH1}
\]
The conclusion holds also for infinite balls with the natural convention, or one may restrict the proof to finite balls through the final radius.

Indeed \(\Pi_{Z_1}M_{f\otimes1}=M_{f\otimes1}\Pi_{Z_0}\), since the second projection onto \(\mathcal G\) is unchanged, and the first projection onto even functions exchanges with odd input. By the adjoint of (L62) on \(Z_1\), the maps \(K_s M_{f\otimes1}K_t\), for the \(J_D\) distinct sums of at most \(D\) independent letters, carry the first row span into \(\mathscr R_{Z_1}(2D+1)\). Their images have direct sum by (L66), valid also for the smaller input space \(Z_0\). Thus \(d_1(2D+1)\ge J_D d_0(D)\). Since projection from \(Z_2\) to \(Z_1\) carries the corresponding row spans onto one another, \(d_2(2D+1)\ge d_1(2D+1)\). Now use \(\Pi_{Z_3}M_{1\otimes h}=M_{1\otimes h}\Pi_{Z_2}\) and the same argument on the second factor, obtaining \(d_3(3D+2)\ge J_D d_2(2D+1)\). Finally the ambient site count bounds \(d_3\). This proves (CH1).

## 2. A quantitative bound from a growing input space

We give a quantitative sharpening of this argument below. First, [L6-T](last_review_analytic.md) uses the first \(k\) even positive eigenfunctions \(\phi_j\) and the letter \(f\) on the first sphere. It proves a lower count \(k\binom{D+r}{r}\) for the projection to \(\mathcal O_1\otimes\mathcal F_2\) at every sufficiently large radius \(2D\). Exactly the same proof gives this for \(Z_0\) itself, since it takes a partial inner product with \(h\) in the second factor. Thus the conclusion of L6-T follows by (CH1). The constants can depend on the whole fixed list of eigenfunctions. The key new observation for a growing number is to test the **stack** of all three first-factor odd multipliers. Then the derivative test at a high frequency controls every first-factor input by uniform ellipticity of the embedding.


**Theorem CH3.** The sphere and product of LD can be chosen once so that every comparison through six or seven as in L6 satisfies
\[
 \begin{array}{ll}
   |B_D(o)|\ge cD^{3r+1/2}&\text{at all sufficiently large radii},\\
   |B_D(o)|\ge c'D^{3r+2/3}&\text{along unbounded radii for }r\ge2 .
 \end{array}                                                     \tag{CH3}
\]
Under (LD3) for \(a\) independent listed times the lower power at every large radius is \(3r+a/(a+1)\). At rank two this gives \(13/2\) and \(20/3\) in (CH3), so at least seven Euclidean coordinates. No upper bound for this order is inferred.

### 2.1. A growing version of the polynomial test

Let \(B\) be a large dyadic output frequency. Put
\[
             Y=Y_B=\exp((\log B)^{1/3}),\quad W=B^{3/2},
                         \quad m=\lceil100\log B\rceil .
\]
Use the same \(O(B^{1/2})\) grid centers \(E\), cardinal polynomials and cutoff functions \(\Psi_l\) as in [L6-T §2](last_review_analytic.md). Take the first \(n_B=\lceil C_*Y\rceil\) positive even eigenlines on sphere one, normalized as \(\phi_j\) in that proof, with \(C_*\) large enough to include the whole positive even spectrum through \(Y\) by comparison with the round spectrum. Their energies are \(O(Y)\). Put \(n=m n_B\). For a real coefficient array \(c\) of size \(m\) by \(n_B\) stack over \(i=1,2,3\) the three maps
\[
 Z_{\rho,i}(c)=B^2\sum_{l,j}
      c_{lj}\Psi_l((L_\rho-E)/W)(f_i\phi_j).
\]
We claim that almost surely for every sufficiently large dyadic \(B\) and every grid center,
\[
                   s_{\min}(Z_\rho)\ge e^{-8\log^2 B} B^{-6}    \tag{CH4}
\]
in fixed round norm, allowing a constant factor for an alternative normalization. We verify the uniformity needed for growing input size in (AT4). In this section \(B^{o(1)}\) losses are bounded by \(\exp(C(1+(\log B)^{2/3}))\) with a fixed constant allowed to change.

**Low gaps.** By [LSQ](last_spacing.md) at a dyadic argument comparable to \(\sqrt Y\) with sufficiently large fixed constant, the prefix with its neighboring levels almost surely has gaps at least \(e^{-C\log^2 Y}\) eventually. The fixed odd triple has uniform gaps. Condition on all blocks except the one at \(B\), with center \(\rho_0\). As in [LG §2](last_gap.md), if the gap condition is possible anywhere in the conditional ball, the full ball has at least half this gap by min–max since its supremum displacement is \(O(B^2 e^{-8\log^2 B})\). We bound the probability of simultaneous test failure and good gaps. No summability for repeated lower-scale gap events is required. Signs can be continued throughout this ball.

All fixed low \(C^s\) norms cost \(B^{o(1)}\) by elliptic regularity at energies \(O(Y)\). For displacements \(h'\) in the conditional ball their \(H^2\) variations and the changes of their energies cost at most \(B^{o(1)}\|h'\|_2\). Indeed differentiate the normalized eigen-equation as in LC §4. The right side costs \(O(Y)\|h'\|_2\) times the low supremum. The reduced inverse loses at most \(e^{C\log^2Y}\) before the \(H^2\) estimate. Integrate on the segment. In higher fixed smooth norms one has polynomial cost in \(B\) times \(\|h'\|_2\) by the degree bound on the perturbation. These larger losses are used only in terms containing a further factor \(e^{-8\log^2 B}\).

**Perturbation directions.** Set \(A_{ij}=\langle df_i,d\phi_j\rangle_{\rho g_0}\). At the center every normalized linear combination \(u\) of the positive even prefix satisfies
\[
              \sum_i\|\langle df_i,du\rangle_{\rho_0g_0}/\rho_0\|_2^2
                            \ge c_0>0 .
\]
Indeed the triple is uniformly immersive throughout the small ball, and the positive spectral gap controls the gradient from below. One of these three functions has modulus at least a fixed constant at some point and at least half that value on a patch of radius \(B^{-o(1)}\) by the first derivative bounds, and similarly on its antipode. A finite atlas gives a common radius for smooth unit-gradient phases with bounded derivatives as in NG.

For any unit array \(c\) choose \(l_0\) with \(\|c_{l_0,\cdot}\|\ge m^{-1/2}\) and use this patch for the normalized row. Pack \(n^2\) disjoint disks in it of radii a fixed small multiple of the patch radius divided by \(n\). Use the normalized bump times cosine of (AT6) with frequency \(\sqrt{E+W x_{l_0}}\), where the \(x_l\) are the Chebyshev nodes. Add antipodal reflections. Project to even round degrees through \(B^2\). The resulting space \(H\) has dimension \(n^2\) and its elements satisfy at the center
\[
 \begin{split}
   \|h'\|_\infty&\le B^{o(1)}\|h'\|_2,\\
   \|(L_{\rho_0}-E-W x_{l_0})((A_{ij}/\rho_0)h')\|_2
                               &\le B^{1+o(1)}\|h'\|_2,\\
   \left(\sum_i\left\|(\sum_j c_{l_0j}A_{ij}/\rho_0)h'\right\|_2^2\right)^{1/2}
                               &\ge c_1m^{-1/2}\|h'\|_2 .
 \end{split}                                                     \tag{CH5}
\]
Before projection use disjoint supports, the product rule and unit-gradient identity. All fixed powers of inverse disk sizes cost \(B^{o(1)}\). The packet norms are bounded below by integration by parts on the doubled frequency. Each packet has \(H^{12}\) norm at most \(B^{12+o(1)}\), so round truncation costs at most \(B^{-20}B^{12+o(1)}\) in \(H^2\). Summing over \(n^2=B^{o(1)}\) packets preserves all three estimates even with the extra energy factors. Independence survives as well.


**Conditional estimate.** For any two points of the conditional ball differing by \(h'\in H\), the difference of their stacked outputs on \(c\) equals
\[
  \mathcal D_c h'=
         \left(\frac{2B^2}{E+W x_{l_0}}
                    \sum_j c_{l_0j}(A_{ij}/\rho_0)h'\right)_{i=1}^3
\]
up to \(B^{-1/2+o(1)}\|h'\|_2\). To verify the uniformity in (AT7), use
\((L_\rho-\lambda_i-\mu_j)(f_i\phi_j)=-2 A_{ij}\)
and the multiplier \(B^2\Psi_l(x)/(E+Wx-\lambda_i-\mu_j)\) on the cutoff support. Every fixed derivative of that multiplier costs \(B^{o(1)}\), and the changes of the low energies cost \(B^{-2+o(1)}\|h'\|_2\). The spectral operator variation on \(A_{ij}\) costs \(B^{-3/2+o(1)}\|h'\|_2\) by (NO4) at width \(W\) and (CH5). The change of the gradient product in the old metric costs \(B^{-1+o(1)}\|h'\|_2\) after (NO5) by the low-mode \(H^2\) estimates. The direct reciprocal-density term is \(-(A_{ij}/\rho_0)h'\). Changing all its backgrounds to the center costs \(B^C e^{-8\log^2 B}\|h'\|_2\) using the full block diameter, the higher smooth bounds and (NO4) on the differentiated input. Finally (CH5) costs \(B^{1+o(1)}/W\) on replacing that multiplier on the direct term by its value at \(x_{l_0}\). The cardinal values there are exact, and dropping the low energies in the denominator costs \(B^{-2+o(1)}\). The count of summands is \(3n=B^{o(1)}\).

Project off the entire output range of \(Z_{\rho_0}\), imposing at most \(n\) constraints on \(H\) so \(\mathcal D_c h'\) lies in this complement. The projected map on each retained parallel slice expands distances by at least \(c_2/\sqrt m\). The projected operator has norm at most \(B^C\epsilon_B\), \(\epsilon_B=e^{-8\log^2 B}\), by the coarse full-block derivative bounds and its vanishing at the center. As in (AT8), the conditional probability of failure at one center is at most
\[
                   \exp(C' n\log B)(C''\sqrt m\,B^{-4})^{n^2-n}.
\]
Indeed a \(B^{-C-7}\)-net in the coefficient sphere suffices after projecting, and the block volume ratio costs at most \(CB^2/\epsilon_B\) per removed direction. This is summable even over all grid centers, with constants uniform whenever the gap event is possible. Borel–Cantelli and the eventual gap event prove (CH4).

### 2.2. The large input space and final exponents

Use the first-factor version of [LD §§2–3](last_density.md). Call the small input frequency \(P\), with \(k\asymp P^2\) chosen time sums of size \(O(T)\), \(T\asymp P^{2/a}\), and \(D\asymp TP^2\) chosen with a large enough constant as in LD. The corresponding space \(W_P\) of first-factor heat translates of \(f^2\) has dimension \(k\). Intersect with the orthogonal complement of the first-factor constant, leaving dimension \(k'\ge k-1\). Tensor it with \(h\) on sphere two. The resulting inputs \(V'\) are in \(\mathcal H_2\), with
\[
 \|U|_{V'}\|_{2\to\infty}\le e^{C TP^2},\qquad
 \|(\mathbf1_{(P^6,\infty)}(L_1)\otimes I)|_{V'}\|
                      \le e^{-cP^6+CTP^2}.
\]
These are (LD4) and its consequences with the factors exchanged. Take a dyadic \(B\) in
\[
             [\exp((10\log D)^3),\,2\exp((10\log D)^3)).
\]
Then \(Y_B\ge D^{10}>P^6\) for large \(P\), and \(\log^2 B=o(D)\). Projection of \(V'\) onto the first \(n_B\) positive even lines tensored with \(h\) has least singular value at least \(1-o(1)\) because the constants were removed.

Use the three observed letters \(f_i\otimes1\). Their smooth maps on \(V'\) take values in \(Z_0\). Truncating as in (L65) and projecting onto \(Z_0\) gives three maps from \(V'\) to \(\mathscr R_{Z_0}(D)\) with norm errors \(O(e^{-c'D})\), by the first bound for \(V'\) and the stationary gap. Take partial inner products in the spectator factor against \(h\). The resulting target is multiplication by \(f_i\) on the corresponding first-factor inputs. Suppose their common stacked columns after the \(J_D\) translates are dependent. On the ordered first-factor spectrum this yields a nonzero vector exponential polynomial in the \(k'\) inputs, after absorbing the fixed factors \(e^{-s\lambda_h}\). The same normalized direction \(u(\lambda)\) annihilates each of the three truncated output matrices at energy \(\lambda\) away from its common zeros.

Use [L6-T §4](last_review_analytic.md). The derivative numerators through order \(m+1\) of each coordinate of the unit direction are polynomials of degree at most \((2m+3)D\) in the \(r\) independent exponentials, by differentiating the power of the squared length in the denominator. Counting the common zeros and the nontrivial numerators at order \(m+1\) gives \(O_r(k'(mD)^r)=B^{o(1)}\) exceptional points by real exponential variation. Some grid center \(E\) therefore has an interval of radius \(B^{7/4}\) free of exceptions. On its central half the \(m\)-th derivative of each coordinate is monotone and bounded by \((4m/B^{7/4})^m\) by the one-sided finite-difference argument in L6-T. In the local variable \((\lambda-E)/W\) each coordinate is approximated on \([-2,2]\) by a polynomial of degree below \(m\) to accuracy at most \(e^{-20\log^2 B}\).

Write these polynomial values at the \(m\) Chebyshev nodes in the original \(k'\)-dimensional basis, and then project each input vector to the first \(n_B\) even lines. This produces a coefficient array for (CH4) of norm at least \(1/2\) by the near isometry and normalization of the true directions. Apply the three spectral relations with the common smooth cutoff. Replacing the directions by the polynomial costs \(O(k'e^{-20\log^2 B})\), replacing the truncated columns by the true ones costs \(O(k'e^{-c'D})\), and removing the spectral tail of the inputs costs \(O(k'e^{-cP^6+CTP^2})\). These follow by summing the operator norm estimates on basis columns against bounded direction multipliers, with the exact Chebyshev interpolation on the whole cutoff support. Multiplying the total error by \(B^2\) still gives \(o(\epsilon_B B^{-6})\), since \(k'\) is polynomial in \(D\) and \(\log^2 B=o(D)\). This contradicts (CH4). Hence
\[
                    3d_0(2D)\ge k' J_D,\qquad
                    |B_{4D+2}(o)|\ge k' J_D^3/3 .
\]
In the last inequality apply the proof of (CH1) starting at radius \(2D\) with each of the two subsequent translation families of degree at most \(D\). The same choices of input scales as LD now give all bounds of (CH3). \(\square\)

The exponent increase uses that the entire first triple is observed and that the spectator projection is allowed before passing to the larger odd sector. It does not follow from a count of distinct triple energies alone.
