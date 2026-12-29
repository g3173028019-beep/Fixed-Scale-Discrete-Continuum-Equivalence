# FMk. Large conditional marks on the fixed 17-mode product

## 1. Consequence for the upper problem

Work with the fixed product in [U4+](../dcet2/upper_four.md), using a sufficiently small near-round neighborhood in its initial metric choice. The conclusions below apply to the same choices that give the density and six-observation obstructions. The only additional smallness needed is a finite open \(C^1\) condition proved below and valid uniformly for the round choices of low eigenvectors.

Use the following notation for the 16 centered real orthonormal letters of its complete 17-dimensional band:
\[
     X_i=f_i\otimes1,\qquad Y_j=1\otimes h_j,\qquad
     Z_{ij}= f_i\otimes h_j,\qquad G=g\otimes1,\qquad 1\le i,j\le3.
\]
Here \(f,h\) are the first odd triples and \(g\) the lowest positive even eigenfunction in the first factor. Denote the positive heat range union for a generator \(L\) by
\[
                \mathcal R(L)=\bigcup_{s>0}\operatorname{ran} e^{-sL}.
\]
We identify letters and their smooth pointwise multipliers in the displayed identities.

**Theorem FMk.** At any prescribed finite positive time list, the large-mark law of [CL](../dcet21/cubic_law.md) works for the full 17-mode band, in the sense needed for its arbitrary bounded high-channel compression. In place of the axis marks in CL one can prescribe any finite family of marks
\[
                    (a,b,a\otimes b,c),
                   \qquad a,b\in\mathbb R^3,\ c\in\mathbb R .     \tag{FMk1}
\]
They can include finitely many with convex hull containing any specified Euclidean ball in the full 16-dimensional letter space. In particular the use of [FSph](five_sphere.md) and arbitrary norm-bounded symmetric high tuples is valid in the unrestricted 17-mode realization problem. The hidden steps in this construction need not commute. The same conclusion holds at the 16-mode cutoff with \(G\) removed.

These results do not assert that an arbitrary observed value off (FMk1) can occur, nor that the time-step dimension bounds of [CW](../dcet21/cubic_weights.md) apply automatically to this band. The observed square weights violate the hypothesis of that particular construction.

## 2. Independence modulo heat on one sphere

For the four functions \(f_1,f_2,f_3,g\), the ten unordered quadratic products are linearly independent modulo \(\mathcal R(L_1)\). The analogous six statements hold for the second triple. Here \(L_1,L_2\) are the actual Laplacians, including the constant scaling on the second factor.

First the ten gradient contractions are linearly independent at the round sphere. Scaling and rotation allow us to take \(f_i=x_i\) and \(g=x^\top A x\) with \(A\) real nonzero symmetric traceless. In ambient coordinates \(x\in S^2\),
\[
 \begin{split}
   \Gamma(x_i,x_j)&=\delta_{ij}-x_i x_j,\\
   \Gamma(x_i,g)&=2(Ax)_i-2 x_i g,\\
   \Gamma(g,g)&=4(x^\top A^2 x-g^2).
 \end{split}
\]
The first line gives six independent functions: if \(\operatorname{tr}C-x^\top Cx=0\) on the unit sphere then \(C=(\operatorname{tr}C)I\), hence \(C=0\). In an odd relation \((b^\top x)g=b^\top Ax\), homogenize the latter side by multiplying by \(x^\top x\). The irreducible real quadratic \(x^\top x\) would then divide \((b^\top x)g\). It divides neither factor for \(b\ne0\). Identical homogenization at degree four shows that \(g^2\) cannot be the restriction of a polynomial of degree at most two, proving independence of the final term. These arguments are uniform over all orthonormal triples at the round level and all normalized \(g\) in its degree-two cluster by compactness. The finite Gram determinants of gradient contractions are continuous under the small perturbations in UW by low cluster projection convergence in \(C^1\). Their positivity therefore persists at the specified perturbed sphere.

To pass to heat ranges, fix a nonzero linear combination \(P=\sum c_{il}u_i u_l\) with \(u=(f,g)\). In the estimates of [UW §§3–4](../dcet2/upper_windows.md) put \(v=u_l\) and use the measured factor \(u_i\) as the letter. Both parities are valid as in [UC §1](../dcet2/upper_common.md). Sum all terms before taking a norm. The only leading oscillatory amplitude at patch \(\nu\) is
\[
                    \chi_\nu\sum_{i,l}c_{il}
                              \langle d u_i,d u_l\rangle_{\rho_0 g_0}.
\]
This follows by linearity of UW8–UW10 on a fixed finite set of products. The background gradient contraction differs from the final one by a scalar factor converging uniformly to one. The gradient independence and the fixed patch covering therefore give a positive lower bound for the norm on at least one patch, independent of the high stage. The leading cosine has squared norm equal to half the squared amplitude norm plus \(o(1)\), by the integration-by-parts estimate of UW. The disjoint windows pick their own packet with \(o(a_B)\) error. Thus
\[
                     \|G_j L_1 P\|\ge c_P a_B,\qquad
                                  a_B=e^{-10\log^2 B} ,
\]
at every sufficiently large UW stage, for at least one window there. If the selected products have different parities, apply the same argument on either nonzero parity block. Membership in \(\mathcal R(L_1)\) would give \(O(e^{-c B^2})\) instead. For the second sphere the argument before scaling is identical, and scaling by a fixed positive constant preserves the union of heat ranges. This proves the assertions.

## 3. All quadratic relations in the positive heat range

Partition the nonconstant letters on the product as in Section 1. Formal quadratic expressions in these letters expand into tensor monomials, of ordinary degree at most two in each factor, with \(X_i,Y_j,G\) viewed as degree-one variables and \(Z_{ij}\) as the monomial \(X_iY_j\).

Suppose the expression is in the product heat range. Testing the second factor against any fixed \(L^2\) vector gives an element of the first heat range, since the positive product heat is \(e^{-sL_1}\otimes e^{-sL_2}\). Section 2 eliminates every coefficient in the first-factor quadratic part. Its coefficient functions in the second factor must vanish. There are no linear dependences among the second-factor monomials of degrees at most two by the same result and orthogonality through degree one. Repeat with the factors reversed. Thus the only surviving monomials have degree at most one in each factor.

In the original homogeneous quadratic expression these surviving products are precisely \(X_iY_j=Z_{ij}\) and \(G Y_j=g\otimes h_j\). Products of formal letters can of course also give the same monomial, such as \(X_i Z_{kj}=X_k Z_{ij}\). All relations with zero expanded polynomial are allowed. Conversely each of the surviving functions is a single eigenfunction. In particular every combination in the heat range has finite spectral support and zero integral. In symmetric matrix notation this is exactly the trace-zero assumption in [CA §8](../dcet21/audit_cl.md).

Assign the proposed mark (FMk1) and reserve the unobserved finite vector
\[
                         z(a,b,c)=\sum_j c b_j (g\otimes h_j).
\]
These modes lie above the 17-mode cutoff by the strict band choice. For a positive time \(s\), multiplying each observed coordinate by its band heat multiplier respects the relation \(Z_{ij}=X_iY_j\), since the rates add. The same rule sends \(G Y_j\) to the corresponding coefficient of \(e^{-sL}z(a,b,c)\). Every formal zero relation also vanishes on these assigned values at every time, by the monomial expansion. Consequently (CA3) holds for every member of the quadratic heat-range relation space. The argument of CA §8 supplies all the required finite rare roots simultaneously, with the low cubic and kernel identities and the polynomial mass bounds of CL.

## 4. Arbitrary matrix values from these marks

Choose \(M>1\). The available marks include \(\pm M e_p\) on the seven single-factor coordinates \(X_i,Y_j,G\). On a product coordinate \(Z_{ij}\) take \(a=\sqrt M e_i,\ b=\pm\sqrt M e_j,\ c=0\), and the mark with both signs reversed. Their midpoint is the vector \(\pm M e_{ij}\) on the product coordinate alone. Thus for every coordinate \(p\), the two vectors \(\pm M e_p\) are convex combinations of this same finite list of rare-root values.

In the contraction procedure (CL §6) use the signed effects \(E_{p,\pm}\), with \(M\) fixed sufficiently large for an a priori bound on the target tuples. Split each effect among the rare roots by these convex coefficients. At a common root sum all assigned positive semidefinite effects. Their total remains \(I-G_c\) and their weighted combination against each observed label is the prescribed \(H_p\). Independent noise vectors per root recover the exact covariance and cubic tensor. The number of distinct roots is fixed independently of the large spectral cutoff. Thus the span bounds in FSph §3 also apply. This proves FMk. \(\square\)

For the lower cutoff remove all terms containing \(G\), including the corresponding extra coordinates reserved in the construction. The remaining formal monomial and heat-range arguments need only the two odd triples.
