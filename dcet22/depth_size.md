# DZ. Optimal finite size and a stochastic construction with growing block ranks

## 1. The cardinality theorem

Take any closed connected smooth probability-volume manifold and nonconstant complete finite Laplace band \(V\) as in [F](../dcet2/lead_frame.md). Probe all words of at most \(N\ge4\) observations, with every nonempty mixed gap made from the prescribed time steps. Let \(j=\lfloor N/2\rfloor\) and \(w(j)=\dim W_j\), the rank of the Gram system of propagated halves using just one of the steps. This rank is independent of the step.

**Theorem DZ.** For any nonempty time set bounded below by \(t_0>0\), a finite comparison exists precisely when \(w(j)<\infty\). In that case the minimum site count lies in
\[
                       [\,w(j), C w(j)\,],                        \tag{DZ1}
\]
where \(C\) depends only on the smooth band, source and \(t_0\), uniformly in \(N\). One can realize the upper bound with one law on the entire ray \(t\ge t_0\), strictly positive stochastic entries, commuting reversible positive semidefinite steps, the prescribed entire closed cutoffs, and bounded labels with a fixed finite alphabet. At every prescribed spacing the least diameter divided by spacing in \(\mathbb R^n\) has order \(w(j)^{1/n}\). These conclusions hold at either parity without any assumption on multiplicities, growth, analyticity, or rank of the observed gradients.

The lower bound follows from half-word Gram rank. A finite set of \(s\) points fits inside a lattice box of side \(\lceil s^{1/n}\rceil\), and separation gives the reverse diameter bound by packing. We prove an upper probability construction adapted to spatial grouping as well. The essential point is that keeping all third moments with an observed insertion can have **linear** cost even when the products have no useful sparse expansion.

## 2. A linear-size conditional distribution

Take any finite orthonormal list of nonconstant real eigenfunctions \(\phi_i\), including the whole low prefix \(0<\lambda_i\le D\) with \(D>\Lambda\). Use \(O\) for the observed indices, \(L_0\) for this low prefix and \(H\) for the rest of the list. Let \(T_{pij}=\int\phi_p\phi_i\phi_j\), \(p\in O\). Fix \(0<\epsilon<1/8\). Given symmetric real matrices \(E^p\) on \(H\) with \(\sum_{p\in O}\|E^p\|\le c_O\epsilon^3\), extend them by zero to the low rows and columns. We claim there are at most \(C_{D,\epsilon}(1+|H|)\) outcomes of a finite probability law of real variables \(Y_i\) satisfying
\[
   {\bf E}Y_i=0,\quad {\bf E}Y_iY_j=\delta_{ij},\qquad
              {\bf E}Y_pY_iY_j=T_{pij}+E^p_{ij}.                \tag{DZ2}
\]
The low tuples use a fixed finite set independent of the remaining list and of \(E^p\). Put \(M_i=\|\phi_i\|_\infty\ge1\). At every outcome there is a point \(y\) with
\[
   |Y_i-\phi_i(y)|\le C_*\epsilon M_i\quad(i\in L_0),\qquad
   \sum_{i\in H}e^{-t_0\lambda_i}|Y_i|^2
                   \le C_*\sum_{i\in H}e^{-t_0\lambda_i}M_i^2.    \tag{DZ3}
\]
The constants \(C_*,c_O>0\) are independent of \(D\), the high dimension and all eigenfunction choices. Only the number of low outcomes can deteriorate with \(D,\epsilon\). This independence avoids a circular choice of the heat threshold.

Use the scalar perturbation of [D §5](../dimensions_20261227/duality_max.md). With a uniform independent sign \(Z\), put
\[
 a=\frac{1+\epsilon\sqrt c\,Z}{\sqrt{1+\epsilon^2}},
 \qquad c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},
 \qquad \sigma^2=\frac{(1-c)\epsilon^2}{1+\epsilon^2}.
\]
Then \({\bf E}a^3=1,\ {\bf E}a^2+\sigma^2=1\), \(|a-1|\le 2\epsilon\) and \(\sigma\asymp\epsilon\). Sample \(y\) from smooth volume independently. Temporarily set \(Y_i=a\phi_i(y)+\sigma V_i\) for all indices.

For each low \(i\), conditionally independently given \(y,a\), choose \(V_i\) centered with variance one and third moment zero, supported in \([-3,3]\), so that \(Y_i\) takes values on one fixed finite mesh. To see this, the four points \(-2,-1/2,1/2,2\) admit strictly positive probabilities with those moments by symmetry and interpolation of the variance. The corresponding four-column moment matrix through degree three is invertible. Round the four proposed values of \(Y_i\) to the nearest multiples of a sufficiently small fixed multiple of \(\sigma\). The scaled displacements remain uniformly small, so the new probabilities from the moment equations stay strictly positive. A fixed finite range suffices by boundedness of the low functions. Nearest-point ties may be resolved measurably.

Given \(y,a\) and these low variables let the high vector \(V_H\) be centered with covariance
\[
                  I+\sigma^{-3}\sum_{p\in O} E^p V_p .
\]
For small enough \(c_O\) this lies between \(I/2\) and \(3I/2\). It is realized, for example, by applying its positive square root to independent uniform signs. Conditional on \(y,a\) the full vector \(V\) has mean zero and covariance identity. Its third moments with a low observed insertion are zero except for two high indices, where \({\bf E}(V_pV_iV_j\mid y,a)=\sigma^{-3} E^p_{ij}\). Expanding products proves (DZ2). In particular terms with two noise factors contribute zero to the third moments because the remaining eigenfunction has mean zero.

It remains to remove the auxiliary continuous law. Condition on each positive-probability low tuple. Preserve only the mean and covariance of the high vector. In coordinates \(Z_H=(e^{-t_0\lambda_i/2}Y_i)_{i\in H}\), its conditional second moment of the squared Euclidean norm is at most \(C\sum_{i\in H}e^{-t_0\lambda_i} M_i^2\). This holds already given \(y,a,V_{L_0}\) by the covariance bound. Let \(m\) be its conditional mean, \(C_H\) its conditional covariance and \(S=\operatorname{tr} C_H\). If \(S>0\), take for each positive eigenvalue \(b_l\) with unit eigenvector \(v_l\) the two outcomes \(m\pm\sqrt S\, v_l\), of probabilities \(b_l/(2S)\) each. Use just \(m\) when \(S=0\). This preserves both required moments and bounds the squared norm at each outcome by \(2(\|m\|^2+S)\). Invert the diagonal rescaling. Every third test used at most two high factors, so (DZ2) is intact. Each low tuple was within the low error of one common smooth evaluation already, so (DZ3) follows. Only \(1+2|H|\) outcomes per fixed low tuple were used. \(\square\)

## 3. Proof of DZ

Choose a full auxiliary low prefix \(D>\Lambda\). Enlarge \(W_j\) by that prefix if necessary. Choose an energy-adapted orthonormal basis of the resulting space beginning with the unit and all low functions, including the observed eigenletters. Its high part has at most \(w(j)\) elements. In Section 2 use \(E^p=0\). For \(t\ge t_0\) use transition densities, relative to the destination law, of the form
\[
                 1+\sum_i e^{-t\lambda_i}Y_i(x)Y_i(x').
\]
These are uniformly strictly positive for the following fixed choices. The smooth heat kernel has a positive minimum \(c_0\) at \(t_0\), which persists for all \(t\ge t_0\) by the semigroup law. The full smooth heat tail above \(D\) tends uniformly to zero by the bound \(\sum_i e^{-t_0\lambda_i}M_i^2<\infty\) in [D (7)](../dimensions_20261227/duality_max.md), uniform over choices of orthonormal basis respecting the energies. Indeed the diagonal heat bound at \(t_0/2\) bounds \(e^{-t_0\lambda_i/2}M_i^2\) uniformly. By (DZ3) and Cauchy–Schwarz the added high bilinear sum is bounded by a fixed multiple of this same tail at every pair. Choose \(D\) large enough that the two tails cost less than \(c_0/3\), then \(\epsilon\) small enough that the low errors cost less than \(c_0/3\). Neither choice depends on \(j\).

The orthonormality in (DZ2) gives stationarity and a commuting positive semidefinite family with spectrum the chosen heat multipliers and zero on the unused directions. The low prefix ensures complete cutoffs. Send each basis vector to its variable. For each shorter input \(v\in W_{j-1}\), the smooth product \(f_pv\) lies in \(W_j\). The third identities identify all its coefficients after multiplication, including the constant by second moments. The unused directions are killed by each step. The compression also holds on \(W_j\) at odd order. Now the Gram rule of F proves all required mixed positive-gap identities and the asserted upper bound. \(\square\)
