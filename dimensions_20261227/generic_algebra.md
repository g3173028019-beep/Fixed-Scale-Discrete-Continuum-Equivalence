# Polynomial independence and exact local ranks above dimension two

Use the notation and oscillatory metric variation of [E](generic_growth.md). The surface proof [CP](curvature_surface.md) suggests a stronger conclusion. It holds in all higher dimensions with a different argument for rational independence. We include the steps since the eigenfunctions mixed into a single evaluation row need not have finite spectral support.

**Theorem EA.** On a residual set of smooth metrics on each fixed closed connected smooth manifold of dimension \(d\ge3\), all positive Laplace eigenvalues are simple and linearly independent over the rationals. Every finite list linearly independent modulo constants in
\[
                  \mathcal D_g=\bigcup_{s>0}\operatorname{ran}
                                              e^{-s\sqrt H}
\]
is algebraically independent over the reals. In particular with \(b\ge1\) real eigenprobes from distinct positive eigenlines and the unit, \(p=b+1\), the rank in (W2) of [the finite test](finite_witness.md) is exactly \(p^k\) for nonconstant \(h\) and \((p^k+p)/2\) for constant \(h\) of mean one, for \(k\ge1\).

## 1. Polynomial identities and rational independence

For each real polynomial \(P\) and finite list \(u\) in \(\mathcal D_g\), the implication
\[
 P(u)=0\quad\Longrightarrow\quad \sum_{i,j}P_{ij}(u)\,du_i\odot du_j=0
                                                                  \tag{EA1}
\]
holds simultaneously on a residual set. Indeed in the closed bad sets of E1 bound the degree, coefficients, number of inputs and the inverse Poisson norms \(\|e^{s\sqrt H}u_i\|\) for a rational \(s>0\). All fixed spectral power bounds used in (E2) still hold since each fixed power times \(e^{-s\sqrt\lambda}\) is bounded. For closedness use the bound on the partial sums of \(\sum_{\ell\ge0}(2s)^{2\ell}\langle u,H^\ell u\rangle/(2\ell)!\), corresponding to \(\cosh(2s\sqrt H)\), which is equivalent up to a factor two to the squared inverse Poisson norm. More precisely define the closed sets using this cosh quadratic form itself. Polynomial coefficients admit a convergent subsequence in their compact box. The chain rule gives
\[
 G_N:\sum_{i,j}P_{ij}(u)\,du_i\odot du_j=\sum_i P_i(u)H_N u_i
\]
for new witnesses. All terms with the fixed cometric on the left and all terms on the right have the \(H^{p_0+1}\) bound of E1 when the exponent in the variation is \(p_0>d+10\). The identical oscillatory integral contradicts a fixed lower bound for the contraction with the first cometric variation on a test ball. This proves (EA1).

We will use the finite quadratic independence of E, which already includes linear and constant terms by orthogonality. Suppose a fixed nonzero integer relation \(\sum c_i\lambda_i=0\) holds throughout some open set with the relevant spectral prefix simple. Choose a metric in this set satisfying E. In each coordinate chart vary the contravariant density \(D\) arbitrarily by \(\sqrt{\det g}\,A\) with \(A\) a compactly supported symmetric contravariant tensor. The first variation of the volume density relative to itself is \(\operatorname{tr}_g A/(d-2)\). Differentiating the simple eigenvalues in Rayleigh form gives at **every** metric of the open set
\[
  S=\sum c_i\,d\phi_i\otimes d\phi_i =\frac{F}{d-2}\,g,
                           \qquad F=\sum c_i\lambda_i\phi_i^2.       \tag{EA2}
\]
Use orthonormal eigenfunctions for ordinary volume, or renormalize all by the same constant. The variation is justified by the same isolated-cluster argument used for simplicity in E. Quadratic independence makes \(F\) nonzero at some point for the chosen metric.

Now make the transverse density perturbation of E1 near this point. Write
\[
       g_N=g+\varepsilon_N\chi\cos(N\varphi)\,C+O(\varepsilon_N^2),
       \qquad C=-g\left(A-\frac{\operatorname{tr}_g A}{d-2}G\right)g .
\]
Choose any nonzero constant transverse \(A\) and a component of \(C\) nonzero at the point. Shrink the support of \(\chi\) so the corresponding component of \(FC\) has constant strict sign. Choose the exponent \(p_0\) high enough to remain in the stipulated open set for large \(N\). The finite spectral prefix remains simple, the eigenvalues converge by uniform comparison of energy and mass, and the normalized eigenfunctions converge up to sign in \(C^1\) along subsequences by (E2), compactness and simplicity. In particular \(F_N\to F\) uniformly. All entries of \(S_N\) and \(F_N\) have uniform \(H^{p_0+1}\) bounds as in E1. Pair that component of \((d-2)S_N-F_Ng\) with \(\chi\cos(N\varphi)\) against coordinate measure. The result is \(o(\varepsilon_N)\). By (EA2) it is also
\[
 \varepsilon_N\int\chi^2\cos^2(N\varphi) F_N C_{\alpha\beta}
                                     + O(\varepsilon_N^2).
\]
The strict sign contradicts the estimate. Consequently the continuous relation has empty interior, since each finite prefix is simple on an open dense set. Take the countable intersection over integer lists. This argument uses neither an assumption of rational independence in E nor a relation only at a single metric.

## 2. From the polynomial chain rule to exact ranks

For a metric with simplicity, rational independence and (EA1), the chain rule shows that \(\sum_i P_i(u)Hu_i=0\) whenever \(P(u)=0\). The class \(\mathcal D_g\) is stable under \(H\). Apply the same implication to the enlarged list successively. Every formal derivative of \(P(e^{-tH}u)\) at zero vanishes. The cosine-series proof in [CP, Section 5](curvature_surface.md) applies verbatim, since it requires only polynomial eigenvalue counts, polynomial eigenfunction bounds, exponential summability in square-root energy and rational independence. Explicitly if \(a_\Lambda\) is the coefficient function for total energy \(\Lambda\), the series \(\sum a_\Lambda\cos(z\sqrt{\Lambda})\) is analytic in a strip about the real line and all its derivatives at zero vanish. Averaging against each cosine gives \(a_\Lambda=0\). Each multiset of positive indices occupies a distinct total energy, and the eigenfunction product multiplying its scalar coefficient is nonzero on a dense open set by unique continuation. Keeping finitely many independent coefficient columns in the spectral expansions of \(u_i\) now gives an invertible affine substitution under which \(P\) vanishes identically. Thus \(P=0\) as claimed.

For the exact ranks one only needs E. Formula (7) in [CE](curvature_surface.md) is precisely its conclusion for heat-range inputs. The linear algebra of (8) there works in every dimension. Starting from a nonconstant row, the intersection with the observed space has dimension at most one and never contains the constant, so the rank multiplies by \(p\) each step. Starting from 1 the first rank is \(p\) and thereafter \(D_{k+1}=pD_k-\binom p2\). This yields the two stated formulas and strengthens the bound in E. In dimension four a single nonconstant eigenprobe generically gives \(2^k\) at each nonconstant row and \(2^{k-1}+1\) even at a constant row. With [generic cyclicity P](../reconstruction_20261226/generic_probe.md), Theorem W applies to the latter uniform rank for all smooth dimensions at least three. The surface cyclicity input for W+ is provided by [EC](generic_cyclicity.md) and was also proved in the December 26 curved review. The all-length rank conclusion needs no cyclicity.

The established comparison is with generic independence of **finite eigenfunction monomials** in [Fürst, Hekkelman and Leimbach](https://arxiv.org/pdf/2610.40859#page=2). The argument here treats arbitrary vectors in the union of Poisson ranges. No assertion of priority is made.
