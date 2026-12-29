# CG. Failure of the unweighted edge count on a smooth positive-kernel record

The following example tests a limitation of [D3](../dcet2/dimension_regular.md), [CE5](cubic_early.md) and [AC5](audit_early.md). It replaces Laplace heat by a smooth symmetric positive integral kernel at each prescribed sufficiently late time. The generator is a spectral operator on a smooth four-torus. Laplace–Beltrami locality and the Markov property at arbitrarily early times are not asserted.

## 1. Statement

**Theorem CG.** There is a fixed nonnegative self-adjoint operator \(L\) on the flat probability four-torus, with eigenvalue count \(\asymp E^2\), simple constant ground state, a complete first cutoff \(V=\operatorname{span}\{1,f\}\) with \(f=\sqrt2\cos x_1\), and the following properties.

1. \(K_t=e^{-tL}\) has a smooth kernel at each \(t>0\). At every sufficiently late \(t\) it is strictly positive, stochastic, reversible and positive semidefinite.
2. The reached pair spectrum above the band is simple, with distinct active energies separated by at least one. The matrix \(B\) of absolute high multiplier entries is bounded on \(\ell^2\), and \(\mathcal D_1(w)\) holds. Nevertheless
\[
                  \mathcal D_n\big((w_\lambda B_{\lambda\mu})_{\lambda,\mu}\big)
                       \text{ fails for every finite }n.          \tag{CG1}
\]
The refined count \(\mathcal D_n(J)\) of AC5 fails as well, as each active energy is simple. The weighted necessary test (R3) of D3 holds already for \(n=1\).
3. On every compact positive interval contained in a sufficiently late ray there is one exact comparison through five on an entire line lattice \(a\mathbb Z\), with arbitrary fixed \(a>0\), bounded jumps, positive stationary masses, bounded labels and full closed cutoffs. The microscopic law and labels can even be common on the ray, with uniform jumps on each compact subinterval.

The large dimensions of the abstract interaction graph arise from cancellations between **two different but uniformly separated energies**. The site rows themselves see only two such energies or one energy. Thus removing the energy factor in the necessary count would require additional input beyond compactness, full cutoffs, smoothness of the integral kernels, simple gapped reached levels and the Weyl order for the ambient count. This is not a counterexample within Laplace–Beltrami data.

## 2. Desired pair matrices and weights

Let \(d_1\ge100\) be an integer and recursively define even integers \(N_j\) and successive starts by
\[
             N_j=2\lceil e^{\sqrt{d_j}}\rceil,\qquad
             d_{j+1}=d_j+N_j .
\]
Increase \(d_1\) so that \(N_{j+1}>10N_j\) throughout. The intervals \([d_j,d_j+N_j-1]\) are disjoint. On the \(j\)-th spectral block use two real orthonormal vectors \(a_j,b_j\) and \(N_j\) orthonormal leaves \(u_{jh}\), \(1\le h\le N_j\). Write
\[
             e_{j\pm}=(a_j\pm b_j)/\sqrt2,\qquad
             v_j=N_j^{-1/2}\sum_h \epsilon_{jh}u_{jh},
\]
where \(\epsilon_{jh}=1\) on the first half and \(-1\) on the second half. Give \(e_{j+},e_{j-}\) respective energies \(4N_j,4N_j+1\), and the leaves energies \(4N_j+1+h\). Write \(H^+\) for the direct sum of these blocks. On it take the observed multiplication compression
\[
                 A=\bigoplus_j (b_j v_j^*+v_j b_j^*).
\]
Stars between the two central energies and all leaves have entries of absolute value \(1/\sqrt{2N_j}\) in the spectral basis. Their absolute matrix has norm one since each rectangular part has rank one and Hilbert–Schmidt norm one. Set the high pair input to
\[
               z=c\sum_j\left[e^{-d_j}a_j+
                              e^{-2N_j}\sum_h u_{jh}\right],
                      \qquad \|z\|=1/\sqrt2                     \tag{CG2}
\]
with \(c>0\) the normalization. All its spectral entries are nonzero, so the closed span of its positive heat powers includes every spectral basis vector by spectral interpolation on this compact spectrum. Also \(Az=0\), since the leaf signs cancel.

In the simple spectrum case \(w_\lambda\) is the absolute entry of \(z\). The first count follows from the \(d_j\)'s being distinct positive integers and the sum of \(N_j\) through \(X\) being \(O(X)\). Central-to-leaf entries of \(w_\lambda B_{\lambda\mu}\) have size \(c e^{-d_j}/(2\sqrt{N_j})\). For all large \(j\) each exceeds \(e^{-2d_j}\), with \(2N_j\) entries from this block alone, proving (CG1). Even replacing this size by any fixed positive power does not give polynomial counting. In contrast, multiplying by \(e^{-\lambda}\) forces the entries of that entire block below \(C e^{-4N_j}\), and its nonzero count is \(4N_j\). This proves the claimed weighted test.

## 3. Installing the data as smooth functions

Use probability Haar measure on the angular four-torus. Put \(f=\sqrt2\cos x_1\), \(u_0=\sqrt2\cos(2x_1)\), so \(f^2=1+u_0/\sqrt2\). For \(j\ge1\) take
\[
             b_j=(\sqrt2\cos(3x_1))(\sqrt2\cos(jx_2)),\qquad
             v_j=f b_j=(\cos(2x_1)+\cos(4x_1))(\sqrt2\cos(jx_2)).
\]
These are mutually orthonormal, and each \(v_j\) is a unit vector. Besides the \(v_j\)'s use the orthonormal family
\[
                   u_0,\qquad \sqrt2\cos(nx_3),\ n\ge1 .
\]
Every vector in this family or among the \(v_j\)'s is even under a half-period translation of \(x_1\). The \(b_j\)'s and \(f\) are odd. The family is orthogonal to the span of the \(b_j,v_j,1,f\). All these vectors are smooth.

For each \(j\), decompose the abstract leaf space orthogonally into \(v_j\) and its orthogonal complement. The common unit leaf vector \(N_j^{-1/2}\sum_h u_{jh}\) belongs to the latter. Choose it first in an orthonormal basis of that complement. Enumerate consecutively by increasing \(j\) all the abstract \(a_j\)'s and these complement bases, starting with \(a_1\). Identify them provisionally with the last displayed family in its given order. Under this identification \(\sqrt2 z\) is a unit vector whose Fourier coefficients decrease faster than every power. Indeed the entire \(j\)-th block uses frequencies \(O(d_j+N_j)\) and its two nonzero coordinates have sizes \(O(e^{-d_j})\) and \(O(\sqrt{N_j}e^{-2N_j})\). Reflect in the hyperplane perpendicular to \(\sqrt2 z-u_0\) to obtain a new identification sending \(\sqrt2 z\) to \(u_0\). The linear change adds multiples of a single fixed smooth function to the previous vectors. Keep the designated \(v_j,b_j\) unchanged. This realizes (CG2) as the high part of the observed square. The absolute choice of the sign convention for the reflection is irrelevant to this identity.

The smooth multiplication compressed to these high coordinates has exactly the form in Section 2. Indeed the same-parity blocks vanish, and \(f b_j=v_j\) supplies every cross coefficient. Also \(\int f^3=0\). Complete the smooth basis by the remaining real Fourier modes, using the difference of the degree-two and degree-four factors in the two-dimensional spaces where their sum was used for \(v_j\). The high vectors of block \(j\) have \(C^k\) norms bounded by \(C_k(1+N_j)^{k+2}\). This follows by Cauchy–Schwarz over the finite Fourier lists before reflection and the fixed smooth reflection vector.

Assign the unit energy zero, \(f\) energy one, and use the specified block energies. Give the remaining individual Fourier basis vectors energies \(10+|n|^2\), with either original comparable frequency for the mixed difference vectors. If desired add \(1/2\) to these filler energies to avoid any coincidence with an active level. This adjustment does not change the count. The removed Fourier axes and mixed vectors cost only \(O(\sqrt E)\) modes below Fourier energy \(E\), and the displayed blocks contribute \(O(E)\) spectral levels through energy \(E\). Thus the count with multiplicity is \(\asymp E^2\), by elementary lattice packing. The full eigenfunction sum for \(e^{-tL}\) and every spatial derivative converge uniformly for \(t\ge t_0>0\) by the polynomial norm estimates. On a sufficiently late ray the constant one dominates the absolutely summable remainder, proving the strictly positive symmetric stochastic kernel claim. The recorded pair space is exactly \(\mathbb R1\oplus\mathbb Rf\oplus H^+\).



## 4. An explicit line model for the compressed data

Use three slots at each integer cell, allowing zero padding. In block \(j\) write \(N=N_j\) and \(y_h=d_j+h-1\). Send \(a_j\) to the first slot with coefficient
\[
               v_h=\frac{e^{-(h-1)}}{(\sum_{k=1}^N e^{-2(k-1)})^{1/2}}
\]
at \(y_h\). Send \(b_j\) to the second slot with coefficient \(u_h=1/\sqrt N\) at \(y_h\), and send each \(u_{jh}\) to the third slot at its own \(y_h\) with unit coefficient. Use \(Q\) for this isometry. In the block let the local measurement \(\Delta\) be the off-diagonal \(\epsilon_{jh}\) between slots two and three, with its adjoint. Then \(Q^*\Delta Q=A\), and \(d=Q z\) satisfies the exponential bound \(C e^{-c'|y|}\) with \(c'>0\) uniform. In fact its first slot is bounded by \(C e^{-d_j-(h-1)}\), the third by \(C e^{-2N_j}\) and \(d_j+N_j\le2N_j\).

Define a signed bidiagonal matrix \(D\) on the \(N\) positions satisfying
\[
                 D u=v,\qquad D^\top v=u .
\]
To do so let \(t_h=\sum_{k=1}^h(v_k^2-u_k^2)\), with \(t_0=t_N=0\). Put a matrix of charges \(J_{hh}=u_h^2-t_{h-1}\) and \(J_{h,h+1}=t_h\) for \(h<N\), with all other entries zero. Its row sums are \(v_h^2\), its column sums \(u_h^2\). Set \(D_{hk}=J_{hk}/(v_h u_k)\). Then \(\|D\|\le C\sqrt N e^N\) by the row and column bounds.

On the first two channels take the motion
\[
 \begin{split}
          S_{12}(t)&=c_t I+s_t\begin{pmatrix}0&D\\D^\top&0\end{pmatrix},\\
          c_t&=\tfrac12(e^{-4Nt}+e^{-(4N+1)t}),\qquad
          s_t=\tfrac12(e^{-4Nt}-e^{-(4N+1)t}).
 \end{split}
\]
Use scalar heat on the third channel. These motions are real symmetric and commute on the whole space, with spatial displacements at most one. On the embedded \(a_j,b_j\) they have exactly the indicated two spectral multipliers after passing to the \(\pm\) basis. For all \(t\ge1\), their norms on this block are at most \(C e^{-2Nt}\), by the estimate on \(D\). Their squares at \(t/2\) therefore give positive semidefinite motions for \(t\ge2\), of radius at most two and with the same spectral action at \(t\). The global norm decays at least as \(C e^{-2N_1t}\) there.

## 5. Stochastic completion

One may now use [D2 Sections 4–5](../dcet2/dimension_arrays.md) directly. Its proof needs only the recorded band, the actual high matrices, the exponential bound on \(d=Qz\) and the continuum tensors just verified. For completeness take a reversible cell step \(B\) with positive holding and nearest-neighbor entries, geometric stationary masses \(\pi\) and norm \(\theta<1\) off constants, as in FE. Group slots into fixed-size intervals to make high displacement at most one and \(\|d_x\|/\sqrt{\pi_x}\) bounded. Choose a common fixed number of slots by padding each cell. The measurement still has norm one. In each cell take centered orthonormal variables \(Y,Z\), with \(Y\) scalar, and
\[
                 \mathbb E Y^3=0,\qquad
           \mathbb E Y^2 Z=d_x/\sqrt{\pi_x},\qquad
           \mathbb E Y ZZ^\top=\Delta_x .
\]
These bounded symmetric third tensors have finite realizations with uniformly bounded variables, uniformly positive atom masses and a common finite number of outcomes. Indeed decompose into a fixed basis of real symmetric cubes and for each basis direction use an independent centered two-point variable with the required bounded third moment and a fixed small variance. Supply the remaining positive covariance by independent symmetric signs.

For \(t\) sufficiently large put \(\zeta=e^{-t}/8\) and \(B_t=(1-\zeta)B^{k_t}+\zeta B\), choosing \(k_t\) the first positive integer with \(\theta^{k_t}\le\zeta\). The norm of \(B_t\) off constants is below \(e^{-t}\) and its symmetric counting entries on the support of the high step are at least \(c\zeta\). Use \(B_t\) on conditional means, \(e^{-t}B_t\) on the \(Y\) channel, the preceding squared motion on normalized \(Z\) coefficients and zero elsewhere. These are reversible positive semidefinite operators fixing the unit. The unscaled \(B\) may be chosen positive semidefinite as in FE. Dividing the transition density by the cell step on its support leaves \(1+O(e^{-t})+O(e^{-(2N_1-1)t})\), strictly positive at all sufficiently late times. Thus the steps are stochastic with complete cutoff \([e^{-t},1]\). Embed \(f\) by \(Y\) and a high vector \(v\) by \(Z^\top(Qv)_x/\sqrt{\pi_x}\). The prescribed third tensor gives the high multiplier compression, the correct observed pair product after any positive propagation and all observed cubic moments. Hence every mixed word through five agrees by the Gram criterion. The site law and labels are independent of time and the jumps are uniformly bounded on each compact subinterval since \(k_t\) is. Filling equally sized blocks on a line gives any prescribed positive spacing. This proves CG. \(\square\)

The same construction works for a fixed simple high sequence whose **local energy gaps** rather than energies supply the small coefficient \(s_t\). For example replace the two central energies by \(4d_j+1/3\) and \(4d_j+1/3+e^{-3N_j}\), using leaf energies as before. The fractional shift keeps all central energies distinct from the integer leaf levels and the half-integer filler levels. Then \(|s_t|\le t e^{-4d_jt-3N_j}/2\), sufficient for the same motion and tail proof. The designated central eigenfunctions stay polynomially bounded in \(d_j\) if the complement basis places \(a_j\) first in block \(j\), as above, so the smooth kernel proof still holds. In this variant the individual central weights are \(\asymp e^{-d_j}\), and multiplying by any fixed exponential of the central energy still leaves too many incident edges for every \(\mathcal D_n\). Only the gap factor from the weighted necessary test restores the count on the central side. These two variants separately illustrate the possible loss of an energy factor and of a small-gap factor in general smooth integral-kernel records.
