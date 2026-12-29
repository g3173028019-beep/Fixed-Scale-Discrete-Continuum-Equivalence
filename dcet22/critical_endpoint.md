# KE. The cubic position endpoint of the window packing bound

## 1. Closed inequalities for the narrow case

In [KP](critical_pack.md) use the notation \(m=d+p_*\), \(n=d+1+k,\ k>p_*\), the common complete band and the finite step list of [RL](route_long.md), with the strictly positive half kernels of [CS1](../dcet2/circuits.md). This result concerns one chosen narrow-window power \(0<\sigma\le1\).

**Theorem KE.** A full-lattice comparison of the same kind and with the same exact observations exists with singular values
\[
                    s_j(M_{Uf}U-U M_f)\le C_f\,j^{-\sigma/d}
\]
if for some \(1<t<3\)
\[
                  d\sigma\le t(k-p_*),\qquad
                                (m+1)t+d\le3n.                    \tag{KE1}
\]
In particular at the first square four-torus band with one prescribed positive time, \(n=15,\ k=10,\ p_*=9,\ m=13\), this includes \(t=41/14,\ \sigma=41/56\). The singular-value ideal at this endpoint is weak \(S_{224/41}\), and the operator belongs to every ordinary \(S_u\) with \(u>224/41\). The weak estimate itself does not give the strong endpoint. We do not claim that this endpoint is optimal among all constructions.

Two previous strict inequalities were used for different reasons. The first concerned circuit depth. [EF](placement_fibers.md) supplies a velocity-resolved state map with exact radius \(O(L^{p_*/k})\) on the finite circuit sector of length \(L\), with **uniform** bounded jumps there. [EFF](placement_fourier.md) supplies a depth \(O(D M^{1/k})\) slot routing on a \(k\)-grid of mesh \(D\) with \(M\) slots. These suffice at the depth equality by adjusting the constants of the slot count. The second restriction concerns the total number of locations at a fixed scale. To close it we make the coefficient of the cubic size bound small and track that coefficient in the spectral estimates.

## 2. Exact cubic packing with an arbitrarily small constant

Let \(R\) range over sufficiently large dyadic radii. Use \(L=\lfloor c_L R^t\rfloor\) with \(0<c_L\le1\) and slot mesh in **frequency** \(h_R\) the greatest power of two at most \(\epsilon R^\sigma\), \(0<\epsilon<1/(100\sqrt d)\). Here \(\epsilon\) will be chosen after \(c_L\), and the lower scale after both. All numerical profile bounds needed below, including \(cR\le|q|\le CR\) for the full slot box, use some fixed \(c,C>0\) independent of these choices. The constants in a profile derivative estimate \(O_\epsilon(R^{-\sigma})\) may depend on the chosen \(\epsilon\). This affects only the subsequent threshold \(H\) of RL.

One window needs a spatial \(k\)-box in \(z\) of side at most
\[
             W=C L^{p_*/k}h_R^{d/k},
\]
including state scatter, and depth at most the same expression after increasing the fixed \(C\). This is exactly EF on the length-\(C_0 L\) sector, with fiber size \(O(L^{p_*})\) by CU, and EFF on \(M=(4h_R)^d\) slots. It is valid with the same constants for every sufficiently large \(L,h_R\). First fix any positive \(c_L\). Take \(\epsilon\) small enough that
\[
                          C^k h_R^d \le 2^{-k}L^{k-p_*}
\]
for all large \(R\), possible by the first part of (KE1). The circuit fits in \(L\) with an identity padding reserve and \(W=O(L)\). The velocity scatter and depth interval each require side \(O(L)\). At most \(C (R/h_R)^d\) windows are used. The total volume of their bounding boxes is therefore at most
\[
                   C L^{d+1+p_*} R^d
                        \le C c_L^{m+1} R^{3n} .                 \tag{KE2}
\]
The constant in this last inequality is **independent of \(\epsilon\)**. The factor of mesh lost in the number of windows is regained in the slot count in the volume. Rounding the spatial box sizes and allowing the guards of KP changes this by only a fixed factor.

For every prescribed small \(\delta>0\) we can place the windows by KP with the potential
\[
                 D(y)=C_s |s|+\|z\|_1+\|v'\|_1,\qquad
                            D(y)\le\delta R^3                     \tag{KE3}
\]
at all circuit locations. In detail choose a small multiple of \(\delta R^3\) as the side of the available scale block. After accounting for the fixed velocity grid, height intervals, the terminal age paths and the scale margins in KP §§2–3, the total extent and potential of a scale are bounded by a constant times this side, with a fixed summable geometric factor from earlier scales. The ratio of this side to each of \(L,W\) tends to infinity since \(t<3\). Hence ordinary rectangular tiling with the KP rounding and margins supplies a fixed positive fraction of the volume ratio in (KE2). Take \(c_L\) sufficiently small depending on \(\delta\) for the capacity, then \(\epsilon\) as above. Every location a bounded displacement away from the circuit satisfies \(D(y)\le2\delta R^3\) at large \(R\).

## 3. Endpoint estimates for the reservoir

Write \(p\) for a frequency. In (RL11) use instead
\[
                \Phi(p)=\eta(\|p\|_\infty-H_1)_+^3
\]
for a sufficiently small fixed \(\eta>0\). Keep \(c_\mu=-(\log\rho)/2\) and \(u_p(y)=\mathbf1_{\mathcal R_p}\exp[-c_\mu(D(y)-\Phi(p))_+]\), normalized by its \(\ell^2\) norm. As in RL, the norm is at most polynomial in \(1+|p|\) and at least \(\exp(-C(1+|p|))\). At bounded adjacent frequency and position differences each required ratio of normalized weights, on their respective supports, is now at most
\[
               C \exp[C(1+|p|)+C'\eta(1+|p|)^2] .                \tag{KE4}
\]
The quadratic coefficient \(C'\) is independent of \(\eta,\delta,c_L,\epsilon,H\), since the bounded shifts in physical and frequency space have fixed caps. Indeed EF gives a uniform edge bound, and the age and anchor paths of KP have bounded slopes independent of the volume of a scale block. The clipping parameters and phase tuples may be fixed as in RL. None requires increasing the fixed shifts as the frequency mesh fraction decreases.

The following constants can be fixed before choosing \(\eta\). The half heat at large input has a common Gaussian bound. In (RL6)–(RL8) retain the same \(d_R(r)=c_0R^2\mathbf1_{r>0}+r c_0R^{3-t}\) because \(L\le R^t\). The support radii are bounded between fixed multiples of \(R\), so the initial lower Gaussian bound, the long-path cubic bound and the low-sector radius \(c_4R\) are all uniform for these choices. The orthogonal projection recurrence of RL §3 costs a polynomial factor whose exponent can be fixed independently of the small constants. Consequently all the nonzero outer terms used in the proof of (RL15), *before* multiplying by any weight ratios, have Gaussian suppression \(\exp(-c_g |p|^2)\) or cubic suppression \(\exp(-c_c R^3)\) at \(|p|<c_4 R\), with fixed \(c_g,c_c>0\). At a degree-zero return the possible weaker \(\exp(-cR^2)\) has the required Gaussian bound because \(a=1\) here. The shell transfers in (RL13)–(RL14) also have the uniform cubic bound before inverting group amplitudes. Thresholds for absorbing polynomial prefactors can depend on the small constants.

Choose \(\eta\) so small that the sum of all quadratic losses in (KE4) on a term of the (RL15)–(RL17) argument is less than \(c_g |p|^2/4\) for large \(|p|\), after any fixed decreases of \(c_g\) required for nearby frequencies. Only a bounded number of ratios enters. In particular the estimate summing charges along arbitrarily long paths uses the single potential inequality (KP4) with linear allowance \(C(1+|p|)\) and the plateau sum of (RL17). One does **not** multiply weight ratios along those paths. On changing sheets compare \(\Phi(p)\) and \(\Phi(q)\) just at the visited location, and at the final two endpoints. Inside the plateau the total unnormalized squared weight is polynomial, and outside it the summation uses the exponential penalty in the physical displacement. These estimates do not introduce a loss growing faster than the fixed number of terms from (KE4).

Next choose \(\delta\) much smaller than both \(c_c\) and \(\eta\). For \(|p|\ge c_4R\), enlarge the initial frequency ramp multiplier in RL so that \(\|p\|_\infty-H_1\ge c_4 R/(2\sqrt d)\) at every such terminal incidence. Thus \(\Phi(p)\ge\eta (c_4/(2\sqrt d))^3 R^3>2\delta R^3\). The boundedly nearby reservoir groups are in the plateau by (KE3). Their normalization loss is only polynomial. For \(|p|<c_4R\), every bounded number of factors \(\exp(2c_\mu\delta R^3)\) from the inversions and from the charge estimates is absorbed by the uniform cubic suppression after decreasing \(\delta\) once. The same choice works for all shell transfers at any depth.

Thus the proof of RL §§5–7 applies with a fixed small Gaussian margin in place of the exponent \(\lambda<2\). In (RL15) retain a Gaussian in the first line, allow the loss (KE4) in the second, and then reduce the Gaussian coefficient at each of the boundedly many ratio comparisons. The resulting analogues of (RL16) and the absolute edge-flow estimate beyond (RL17) still have strictly positive Gaussian exponents. Polynomial factors are absorbed by the large fixed auxiliary cutoff. This gives the full Hermitian completion, positivity and all exact observations with the indicated profile error. The order of choices is the uniform spectral and geometric constants, \(\eta\), \(\delta\), \(c_L\), \(\epsilon\), and finally the common low-frequency threshold. This proves KE. \(\square\)
