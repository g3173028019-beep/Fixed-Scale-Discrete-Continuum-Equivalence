# A sufficient condition in three dimensions using only the active five-letter data

## 1. Incoming columns of the tested multipliers

This note gives an upper condition for **any** finite list of rational rank two on a smooth four-manifold. The earlier count criterion [FMA](five_mixed_active.md) assumes at most order \(E\) active directions through energy \(E\) to obtain three dimensions. Here one may retain the full \(O(E^2)\) count from Weyl's law, asking instead for a bound on the sizes of the distant multiplication coefficients. This is a sufficient condition with a tail hypothesis, not a general characterization.

Let \(V\) be the entire nonconstant-containing finite band of a closed connected manifold, and \(f_p\), \(1\le p\le m\), a real orthonormal basis of its centered part. Write
\[
 Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv):u,v\in V\},
        \qquad H_{\rm pair}=\bigoplus_\lambda Z_\lambda ,
\]
and let \(Q_\lambda\) project onto \(Z_\lambda\). Include products involving the unit. Define \(Q_{<R}=\sum_{1+\lambda<R} Q_\lambda\) and, at each distinct active energy \(1+\mu\ge R\),
\[
                 d_\mu(R)=
        \left(\sum_{p=1}^m
             \|Q_\mu M_{f_p} Q_{<R}\|_{\rm HS}^2\right)^{1/2}.
                                                                  \tag{S1}
\]
The sum over probes makes this basis independent. We test the following bound, along an unbounded sequence of cutoffs \(R\):
\[
       \#\{\mu:1+\mu\ge R,\ d_\mu(R)>e^{-s}\}
                  \le C R^A(1+s)
                            \qquad (s\ge0) .                   \tag{S2}
\]
The constants \(C,A\ge1\) are fixed along the sequence. One can equivalently start the count at \(2R\), since only polynomially many energies have been omitted. In particular (S2) holds if this count, starting at \(R\), satisfies the stronger estimate with a constant uniform in the low cutoff. It permits arbitrarily large absolute constants and fixed polynomial dependence on the number of low modes.

All terms in (S1) are determined up to the common band identification by the input through five insertions at one chosen step. Indeed the propagated pair Gram construction recovers \(H_{\rm pair}\) and the heat on it. Its distinct positive multipliers specify the energy projections when the time is known, or the same data in log-multiplier units if it is not. Testing across the middle fifth letter recovers \(Q_{\rm pair} M_{f_p}|_{H_{\rm pair}}\), since the propagated pairs are dense in this space. The required unpropagated pair vectors are fixed by heat injectivity. The norm sum (S1) is then intrinsic. Changing all energy units by one positive constant does not affect the existence of the bounds in (S2). No point correspondence is used.

**Theorem TS.** Suppose (S2). For every finite list of positive times of rational rank \(r\ge2\), a single system on \(a\mathbb Z^{r+1}\) realizes all mixed stationary words through five insertions. It has the full prescribed cutoff at every listed time, finite-image representatives, positive stationary probability masses, bounded jumps, all loops and nearest-neighbor pairs positive, and a uniform positive floor on nonzero entries. The transitions can be chosen commuting and positive semidefinite on the whole atomic space. In particular for rank two this gives \(n=3\). The proof works in any fixed smooth dimension, assuming the corresponding polynomial bound (S2).

## 2. The high space and the prescribed vectors

Keep all low modes through shifted energy below \(R\) for the smooth heat-density estimate, as in [FE](five_max.md). The high space is only
\[
                       H=\bigoplus_{1+\mu\ge R} Z_\mu .
\]
It reduces every heat and, together with the low modes, contains every observed pair. Each high energy has at most \(D=\dim\operatorname{Sym}^2 V\) active directions. Adapt the low eigenbasis so the active directions are basis vectors, including the original observed probes. The low modes perpendicular to \(H_{\rm pair}\) still serve in the low cubature and in the heat approximation. The mixed record imposes **no** fifth compression involving one of these perpendicular inputs.

Follow the angular splitting (FE6) and root and cross entries (FE7) for every active low input, using projected high vectors. For a low input \(i\) perpendicular to \(H_{\rm pair}\), use the actual continuum third entries on the primary coordinates, \(R_{pi,k}=A^p_{ik}\), and prescribe zero secondary cross vector \(z_{pi}=0\). No observed-observed pair is changed, and the altered entries no longer contribute to the root error covariance. The root correction norm estimate (FE4) therefore still applies. The low third tensor itself is unchanged. On the active part the high compression and the original low-high tensor equations remain exactly those of FE and FMA. Thus for a high coordinate \(j\) of energy \(\mu\), all the prescribed secondary cross entries satisfy
\[
                 |z_{pi,j}|\le C_1 d_\mu(R),
       \qquad \max_{p,i}\|z_{pi}\|\le C_L R^{-L}
                                    \quad\text{for every }L>0 .  \tag{S3}
\]
Indeed on the active inputs the masks of (FE7) are uniformly bounded. An unobserved active low input has zero residual on the first block and separated-energy decay on the later blocks. The observed pairs have smooth fixed-product tails. These estimates require no bound on high leakage from multiplication of an inactive low input.

## 3. Ordering by two lists

Use any orthonormal basis on each \(Z_\mu\). Order the high coordinates first by nondecreasing energy as one list. The second list consists of coordinates with \(d_\mu(R)>0\), in nonincreasing order of \(d_\mu(R)\), with repetitions for their multiplicities. The order exists because (S1) is square summable over \(\mu\) for each fixed low cutoff. Alternate the two lists, omitting an entry if already used, and retaining the first list alone if the second runs out. Each listed coordinate occurs by twice its position in either list. Reindex the coordinates by the resulting index \(j\ge1\).

With \(h=\lceil d/2\rceil\), the energy order and Weyl counting give
\[
                          \lambda_j\ge c(R+j^{1/h}).
\]
The second order and the multiplicity bound in (S2) imply
\[
       |z_{pi,j}|\le C'\exp[-c' j/R^A],\qquad
       \|\mathbf1_{j>J} z_{pi}\|
                \le C' R^{A/2}\exp[-c'J/R^A].                   \tag{S4}
\]
For example if \(j>4DC R^A\), the second rank is at least \(j/2\) for a coordinate occurring there, while (S2) at \(s=j/(4DC R^A)\) gives fewer than \(j/2\) coordinates exceeding that threshold. For the finite initial segment use the uniform norm estimate of (S3), increasing the constant. Coordinates omitted from the second list have zero prescribed entry. Taking the geometric mean of the norm bounds in (S3) and (S4) gives, for every \(L>0\),
\[
          \|\mathbf1_{j>J} z_{pi}\|
                    \le C_L R^{-L}\exp[-c'' J/R^A].              \tag{S5}
\]
The constants are common over the low list and over all \(J\ge0\).

## 4. A direct placement of the commuting construction

Use the \(r\) positive independent generator times of [FMU Section 1](five_mixed_upper.md). Keep the \(r\) path directions, row ordering, terminal compression and orthogonal changes of FMU Sections 2 and 4, with the present high-energy order and the projected tuple. If \(H\) is finite dimensional the finite active-support estimate of FMA already suffices. In infinite dimension the only spectral ordering hypothesis used by the path proof is its lower bound (U2), which holds for the new order. Write \(q=m|I|=O(R^{d/2})\). The lengths remain \(l_j=C_1j+C_2(q+1)\), and at depth \(v=\max_a v_a\) the rotated \(j\)-th column on row \(u\) is zero unless
\[
                        v\le l_j,\qquad
                  u\le C_3(j+q+1)+v .
\]
The first bound holds by termination of the cube. The second holds by the support of the terminal isometry and the unit-speed layers. The dummy complementary coordinates of FMU have no input.

Consequently at every slot of raw radius \(s=\max(u,\|\mathbf v\|_\infty)\) the row can see only \(j\ge c_0s-C_0(q+1)\). Its norm is at most one since the whole high embedding is isometric. Combining (S5) with the small norms in (S3), we obtain
\[
  |(Qz_{pi})_{u,\mathbf v}|
       \le C_L R^{-L}\exp[-c_4 s/P_R],\qquad
           P_R=\lceil R^A+q+1\rceil .                            \tag{S6}
\]
To check the shift, for \(s>2C_0(q+1)/c_0\) use \(j\ge c_0s/2\) in the tail bound. Otherwise \(\exp(-c_4 s/P_R)\) is bounded below uniformly.

Now group the \(r+1\) raw indices, consisting of one row and the \(r\) nonnegative path depths, in ordinary cube tiles of side \(\lceil C_5 P_R\rceil\). Use their integer tile coordinates as the cell locations, translating the first coordinate positively to avoid the root. All nonzero motions connect equal or neighboring cells, and each cell holds at most \(O(P_R^{r+1})\) slots. This replaces the \(h\)-dimensional folding of each coordinate used in FMU. Choose \(C_5\) sufficiently large, after the fixed cell motion in dimension \(r+1\), so that the exponential in (S6) dominates the inverse square root of the stationary cell mass. Taking the norm over each cell costs only a fixed polynomial in \(R\), absorbed by increasing \(L\). This gives the precise estimate required for the conditional laws (FE14) in dimension \(r+1\).

All remaining steps use the same effects and common commuting high operators as in FMU. The mean heat-density minimum controls the low approximation because its cutoff was taken on the full smooth spectrum. The increased number of slots per cell costs only polynomial growth, dominated by the high transition norm's exponential decrease. The strong pair identity on observed pairs is unchanged. For the middle insertion we have the exact compression on \(H_{\rm pair}\), all that is tested by the propagated products. Thus every mixed word through five agrees, and the complete low cutoff and lattice support statements follow as in FMU Section 4.3. This proves TS. \(\square\)

This proof requires only the measured column tails (S2). It does not show that every smooth source satisfies them. In particular it does not resolve the endpoint for the residual class of [TE](mixed_two_escape.md). For a source with a separate line or rank obstruction, the new construction and that lower theorem can be applied together only after checking the assumptions independently.
