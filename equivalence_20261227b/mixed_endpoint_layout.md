# Why a three-coordinate change of the existing radial layout cannot work

This obstruction concerns a class of realizations, including the [MD radial device](mixed_device_radial.md) with any placement obeying the coordinate displacement estimates of [MD, Sections 4–6](mixed_device.md). The conclusion is independent of the detailed radial polynomial measure and the choice of the moving orthogonal frames. It gives a restriction on possible improvements of the upper construction at \(r=2,d=4\). For restrictions on the actual transitions of the specific MD device see [TR](mixed_two_radial.md) and [MR](mixed_endpoint_motion.md).

## 1. Hypotheses

Fix the auxiliary cutoff of the construction, so every finite parameter is now constant. Number the high input directions by increasing Laplace energy \(\lambda_i\). For each \(i\), a finite device has radial levels \(m=0,\ldots,L_i\) with \(L_i\ge c i\), a common coordinate space at each given level until termination, and a normalized real input vector \(v_i\). Its component on the common unit terminal coordinate has magnitude at least \(\kappa>1/\sqrt2\). By scalar sign choices take those components positive. Each device has a bounded symmetric step of norm at most \(C\), connecting only equal or consecutive levels, with
\[
                    S_i v_i=x_i v_i,\qquad
                       x_i=c_* e^{-t\lambda_i},\quad c_*,t>0 .
\]
Until the last level the step entries are independent of \(i\), in the sense that all restrictions through level \(m<\min(L_i,L_j)\) for two devices are identical. The step in this condition can be an internal motion, including before taking powers to get the actual stochastic step. Only one such common motion is required.

The direct sum of the inputs with coefficients \(z_i\) is transformed isometrically at each level, with any auxiliary zero-input slots allowed. Thus the embedded vector \(Qz\) has squared norm on level \(m\)
\[
           \|(Qz)^{[m]}\|^2=\sum_{i:L_i\ge m}|z_i|^2
                                                 \|v_i^{[m]}\|^2. \tag{L1}
\]
Suppose the coordinates of each level include the full rank-two MD list
\[
              (u,m,\ell),\qquad u\ge1,\qquad 0\le\ell\le m ,
\]
with any extra finite multiplicities. Require that every occupied slot at \((u,m,\ell)\) has within distance \(C's\) at least \(c' s^2\) slots of **the same level \(m\)** for every \(1\le s\le m\). This is a geometric hypothesis on the placement. It follows in particular if the full list is placed with bounded displacement for changes by one in the \(u\) or \(\ell\) coordinate at fixed \(m\), with a bounded diameter over the same label. The horizontal rectangles reaching \(s\) steps to the right in \(u\) and at least \(s/2\) steps in one \(\ell\) direction suffice.

In an \(n\)-dimensional placement require the number of all slots within distance \(D\) of the root to be \(O((1+D)^n)\), as follows for bounded multiplicity with positive separation. Finally require exponential localization of the prescribed input:
\[
                 \|(Qz)_{\operatorname{dist}>D}\|_2
                                     \le C' e^{-\delta D}.       \tag{L2}
\]
This is forced by the secondary estimate (MD2) and the fixed exponentially decreasing cell masses of FE. It also follows if the pointwise cell bound there is retained with any stationary cell law having a spectral gap off constants and bounded jumps, by the lazy tail estimate of (J16).

## 2. A common low terminal forces a lower bound on every long layer

**Proposition EL.** Suppose there are unbounded integers \(I\) and two distinct inputs \(i,j\ge I\) at each such \(I\), satisfying
\[
                 \min(|z_i|,|z_j|)\,|x_i-x_j|\ \ge\ e^{-o(I)} .
                                                                    \tag{L3}
\]
Then every placement with the preceding properties requires \(n\ge4\).

**Proof.** Fix \(m<\min(L_i,L_j)\). Compress the two equations to the shared levels \(0,\ldots,m\) and take inner products with the other truncated vector. The common symmetric block cancels. The two remaining boundary terms have total magnitude at most
\[
                    C\big(\|v_i^{[m]}\|+\|v_j^{[m]}\|\big),
\]
because each is an entry from the next level paired against the component at \(m\) of the other vector. The inner product of the two truncations is at least \(\kappa^2-(1-\kappa^2)=2\kappa^2-1>0\). Thus for **each** such \(m\)
\[
            \|(Qz)^{[m]}\|\ge
                 \frac{2\kappa^2-1}{\sqrt 2 C}
                        \min(|z_i|,|z_j|)\,|x_i-x_j| .           \tag{L4}
\]
This argument uses (L1), so no cancellation by rotations of a level can improve it.

Take an integer \(D_I\to\infty\), \(D_I=o(I)\), large enough that the tail in (L2) is smaller than the right side of (L4). Such a choice follows directly from (L3). For each integer \(m\) between \(cI/3\) and \(2cI/3\), at least one slot of \(Qz\) must be within distance \(D_I\) of the root. By the horizontal volume hypothesis each such slot has at least \(c'D_I^2\) companions of its level within radius \(C'D_I\). Distinct levels give disjoint lists. Hence \(\gtrsim I D_I^2\) slots lie within radius \((1+C')D_I\), impossible for \(n\le3\). \(\square\)

## 3. Application at the rank-two endpoint

Use the single metric of [EC3](mixed_endpoint_cubic.md). At every retained scale \(R\) the window estimate on the mean-zero low subspace includes \(v=f\). Consequently at each of at least two disjoint packet intervals one has
\[
                        \|\Pi_h f^2\|_2>e^{-\sqrt R}.
\]
The actual construction of the intervals in MA leaves gaps at least \(c N^{3/2}\), where \(N=\lceil e^{R^{1/3}}\rceil\). These gaps can be fixed in the open neighborhoods of EC3. All energies lie in \([N^2/2,5N^2]\). The ordinary Weyl upper and lower bounds on this fixed four-manifold give \(O(N^4)\) indices in the whole range and \(\gtrsim N^4\) indices below it. Thus in each interval one can choose an index with
\[
                    |\langle f^2,\phi_i\rangle|
                                   \ge c N^{-2} e^{-\sqrt R}.
\]
For the two chosen indices, \(|x_i-x_j|\ge c' e^{-C'N^2}\) by the gap and positivity of \(t\). In (FE7) the high signal of the observed pair \(f,f\) agrees with these coefficients beyond the fixed primary range. Thus (L3) holds for \(I\asymp N^4\). One can in fact take \(D_I=O(N^2)\) here. The count inside a ball of radius \(O(N^2)\) is then \(\gtrsim N^8\).

For MD take any of the internal \(J_{a,i}\) of its radial construction. They have the shared entries, positive terminal amplitudes \(F_i\) as close to one as required, and \(x_i=\eta^{-1}e^{-\sigma_a\lambda_i/2}\). Their changes of basis and the deletion of isolated completed rows give (L1) exactly. Therefore **no three-coordinate placement satisfying the same horizontal displacement condition can replace MD's existing four-coordinate placement** for this source. This holds even if the radial profile is replaced by a different symmetric common-interior device with the listed properties.

The horizontal volume condition concerns slots in the construction. Sparse motions might omit most of those horizontal neighbor contacts, and the original comparison does not require their placement to respect unused contacts. Also a different device might avoid the common long interior or the terminal overlap. Proposition EL makes no assertion against these possibilities.
