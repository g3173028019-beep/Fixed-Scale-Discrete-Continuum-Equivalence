# All threshold profiles with a uniform positive transition bound

We strengthen [XP](extended_profile.md) to the same positive lower bound convention as [EM](end_metric.md). We do not need to vary the decay rate of the stationary cell law. Instead each finite group sends just **one** terminal combination to large distance. Before that row interacts with any of the other rows, a long part of both scalar paths has been traversed. Compressing the other depth coordinates into a sublinear radius is essential for controlling low moments.

## 1. Statement and parameters

**Theorem XPF.** For the same RX data as XP, all functions satisfying (XP1) occur as exact profiles even if a common positive lower bound on all nonzero transition probabilities is required. All finite threshold times are attained separately. All transitions in the construction commute, are reversible and positive semidefinite, have positive loops and nearest-neighbor pairs on the full cubic lattice with bounded jumps, and have the complete prescribed cutoffs. No change is made to the measured record.

Use the proof of XP with the following changes. Take a fixed \(c>0\) as in (XP1). In constructing the lines (XP2), replace the repeated zero line by \(cx\) and take all extra slopes at least \(c\). The interior supporting slopes are at least \(c\) by convexity. In the case of finite domain \(\{0\}\), use slopes at least \(c\) tending to infinity. Hence
\[
                   b_j\ge c,\quad a_j\ge0 .
\]
Use exactly the original stationary law of FE on \(\mathbb Z^3\),
\(\pi_z=\pi_0 e^{-2\gamma\|z\|_\infty}\), with fixed \(\gamma>0\). The mean motion and its counting matrix have a common positive floor on all their nonzero entries. There is no additional term in the exponent.

The main secondary component is as in XP §4, on the side of the lattice with positive first coordinate. Choose the cutoff \(R\), the bound \(q\) and the active high enumeration as there, using the inactive-low prescription of [EM §3](end_metric.md). For group \(j\) take
\[
    K=K_j,\quad K_j\tau_*/4>b_j+2,\qquad
    m=m_j=qK_j(K_j+1)/2,\qquad N=N_j=m+1 .
\]
Here \(K_j\) is a positive integer. Choose \(N\) active eigenvectors above the taper at energies between \(L=L_j\) and \(L+L^{2/3}\) using (EM4). These groups are disjoint and increase in energy. All group-dependent constants below are fixed before increasing \(L\) for the group. Take its common diagonal weight now to be
\[
                         \delta_j=\epsilon e^{-a_j L-L^{9/10}}.
                                                                \tag{XF1}
\]
Use these weights for \(D\), and \(C_1=(I-D^2)^{1/2}\), in the main map of XP. The added secondary tuple is zero. The argument giving (XP6) is uniform in all these choices. We specify the changed finite groups.

## 2. An extended delay before the first rotation

Write \(D_0\) for a positive integer depending only on the previous groups, at least three beyond every depth \(-z_1\) occupied by those groups. Fix
\[
 \begin{split}
       H&=\lceil b_j L/\gamma\rceil,\qquad
       n=2\lceil L^{3/4}\rceil,\quad w=\lfloor L^{1/2}\rfloor,\\
       M&=N(N-1)/2,\qquad l=H+M(n+1).
 \end{split}                                                     \tag{XF2}
\]
In particular \(l\le(2+b_j/\gamma)L\) once \(L\) is sufficiently large. Use equal length \(l\) in both directions for every input in this group. Choose \(0<\alpha_j<1\) fixed so that
\[
                  2\alpha_j(2+b_j/\gamma)<\tau_*/12.
\]
Use the path profile \(p_0=1,\ p_h=\epsilon_j e^{-\alpha_j h}\) for \(h\ge1\), with \(0<\epsilon_j<1\) chosen so that \(\sum_{h>0}p_h^2\le1\). Thus all normalized two-direction terminal factors \(F_i\) are at least \(1/2\). In (U3) of [FMU](five_mixed_upper.md), take \(\eta_j=e^{-\tau_* L/2}\). For large enough \(L\) the triangular recurrence satisfies
\[
             \vartheta_{a,i}\|T\|_\infty
       \le C\epsilon_j^{-2} l e^{2\alpha_j l-\tau_*L/2}
       \le e^{-\tau_*L/3},
       \qquad \vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta_j .
\]
All path coefficients before the last depth are common to the inputs of this group. They need not be common between distinct groups. The endpoint corrections still lie in \([0,1]\), the norms are at most \(5\eta_j\) and the motions are positive semidefinite.

Choose the initial orthogonal matrix \(O\) by the prescription of XP §5. In particular its last row annihilates every vector of the form
\[
       (F_i z_i\vartheta_{1,i}^{h_1}\vartheta_{2,i}^{h_2})_{i=1}^N,
          \qquad h_1+h_2<K,\quad z\in\mathcal Z .
\]
Use this same frame up to maximum depth \(v=H\). At depths \(H<v\le l\) perform at most one adjacent rotation per block of \(n+1\) successive layers. An orthogonal matrix of size \(N\) is reduced to a diagonal sign matrix by \(M\) such rotations using bottom-up elimination, with identity rotations permitted. The precise instant of each rotation is specified below. Thus at maximum depth \(l\) all columns are isolated as required. For \(v=\max(v_1,v_2)\le H\), the proof of (XP8) gives
\[
       |(Q_2Dz)_{N,v_1,v_2}|
             \le \delta_j\|z\|_2 e^{-K\tau_* L/4}.              \tag{XF3}
\]
At every other slot the trivial bound \(\delta_j\|z\|_2\) suffices. As before \(L\) can absorb the constant in the geometric tail estimate since \(K\) is fixed before \(L\).

## 3. A three-dimensional placement with uniformly bounded multiplicity

The following placement has constants of propagation and multiplicity independent of \(j\). In each depth pair write \(v=\max(v_1,v_2),\ u=\min(v_1,v_2)\). There are at most two orientations. Let \(\sigma_n(t)\) be the distance of the integer \(t\) to \(2n\mathbb Z\). This is a triangular wave on the integers, of slope of absolute value one between consecutive multiples of \(n\).

The row index \(k\) ranges from \(1\) to \(N\). Put the slot at
\[
        z=\left(-D_0-X_k(v),\ \sigma_n(u),\
                                      \lfloor u/w\rfloor+Y(v)\right).
                                                                 \tag{XF4}
\]
For \(0\le v\le H\) use
\[
 \begin{split}
        X_k(v)&=kn+\sigma_n(H-v)       &&(k<N),\\
        X_N(v)&=Nn+H-v,\\
        Y(v)&=\lfloor (H-v)/n\rfloor .
 \end{split}                                                     \tag{XF5}
\]
The last row alone starts far away. The other \(N-1\) rows sweep disjoint intervals except at endpoints. Every row is at \(X_k(H)=kn\) when \(Y(H)=0\).

For block \(i=0,\ldots,M-1\) after \(H\), write \(v=H+i(n+1)+h\) for \(0\le h\le n+1\). The last layer of a block is the first of the next. Define
\[
    g(h)=\min(h,n+1-h),\qquad
    X_k(v)=kn+\omega_{i,k}g(h),\qquad
    Y(v)=i+\mathbf1_{\{h=n+1\}} .
\]
If the active pair of block \(i\) is \(p,p+1\), give row \(p+1\) sign \(-1\) and all others sign \(+1\). At \(h=n/2,\ n/2+1\) the two active rows are at the same \(X\). Apply the prescribed rotation on the transition between precisely these two layers. The adjacent block definitions agree at their shared endpoint. Use the indicated choice even for an identity rotation.

**Locality.** At a step in a scalar path one of the ordered depths changes by one and the other is unchanged. When \(u\) changes, only the last two coordinates in (XF4) can change, each by at most one. When \(v\) changes, the displacement in both \(X\) and \(Y\) is at most one, including at a rotation. Indeed the frames at two adjacent maximum depths differ only by the scheduled rotation, and the off-diagonal row entries of this change occur only at the coincident pair. At fixed depth the scalar-path diagonal coefficients are common except at final endpoints, where they act in isolated coordinates. Thus motion edges have at most unit sup displacement in cells. Coincident slots are distinct conditional channels. These checks are for the actual transitions and require no adjacency between unrotated rows.

**Multiplicity.** The range of \(Y\) has length at most \(1+M+H/n\). Choosing \(L\) large makes
\[
                      w(4+M+H/n)\le C_j n ,
\]
where the apparent dependence on \(j\) in this estimate can be removed by increasing the triangular-wave period in the second coordinate as follows. Put
\[
        n_2=2\lceil(4+M+2b_j/\gamma)L^{3/4}\rceil
\]
and use \(\sigma_{n_2}(u)\) in (XF4) everywhere in place of \(\sigma_n(u)\). Then \(w(4+M+H/n)\le 2 n_2\), with a numerical constant. This change preserves locality. For fixed output last coordinate, \(u\) lies in an interval of length at most \(2n_2\), so fixing the second coordinate leaves at most four possibilities for \(u\). Then \(Y\) is known. In (XF5) this restricts \(H-v\) to a strip of length \(n\). The first coordinate leaves at most two possible near rows, and at most two possible depths in each by the triangular wave. For the last row it determines \(v\) directly. In the later blocks \(Y\) fixes the block apart from shared endpoints. The first coordinate restricts the row to at most two choices because \(|X_k-kn|\le n/2\), and \(g\) takes each value at most twice in a block. Including both orientations, a numerical bound on slots per cell follows. Distinct groups use disjoint first-coordinate strips by the successive choice of \(D_0\).

**Distance.** Excluding the last row for \(v\le H\), all sites have norm \(O_j(D_0+L^{3/4})\). The bound includes \(n_2\) and \(l/w=O_j(L^{1/2})\). For the remaining slots the norm is at most \(H+O_j(D_0+L^{3/4})\) and at the terminal last row it is at least \(H\). Since \(D_0\) is already fixed at this stage and all constants are independent of \(L\), we can impose
\[
 \begin{split}
 \gamma\|z\|_\infty
   &\le b_j L\,\mathbf1_{\{k=N,\ v\le H\}}+L^{9/10}/4,\\
            \log(2+N)+j+R&\le L^{9/10}/4 .
 \end{split}                                                     \tag{XF6}
\]
Also take \(L_j\ge R+j\) and larger than the end of the previous energy interval. This finishes the choice at this group. No uniform estimate is needed on the gaps between chosen energies.

## 4. Verification

On the near slots (XF1) absorbs the distance cost in (XF6). On the last row before the first rotation combine (XF3) and \(K\tau_*/4>b_j+2\). Uniform multiplicity then gives (FE14) for all added slots. Their motion norms \(5e^{-\tau_* L_j/2}\) are exponentially small in \(R\). The cells now have the original uniform lower bound in counting coordinates. The FE entry formula therefore supplies a **common positive lower bound** on every nonzero probability for both generators. In detail, choose one large \(R\) as in XP. The conditional state probabilities have a positive minimum for this fixed cutoff. All normalized extra terms are dominated by the fixed low-density margin, so on every mean edge and loop every actual conditional pair has probability bounded below by the product of positive constants. Other entries vanish. Each listed step is a finite product, and there are only finitely many listed steps. Any positive entry has at least one positive path. Thus a common floor persists. The Gram, cutoff and exact five-observation identities are unchanged from XP.

For a selected column, the added component has norm \(\delta_j\) and supremum at most \(C_{\rm mod}\delta_j e^{b_j L+L^{9/10}/4}\). At the terminal last row the inverse square-root cell mass is at least \(e^{b_jL}\), and Bessel's argument here is just that one entry of the last row of the orthogonal matrix has modulus at least \(N^{-1/2}\). Orthogonality in the cell and the lower bound for \(F_i\) give the lower estimate of XP §7 with \(L^{9/10}\) in place of \(L^{3/4}\). Its summability and divergence arguments are unchanged, since \(9/10\) lies strictly between \(2/3\) and \(1\). Thus the attained thresholds are exactly the prescribed \(S\). \(\square\)

The long delay costs \(O_j(L)\) layers on a sparse group. Its two-dimensional depth array fits in sublinear radius by (XF4)–(XF6), except for the one remote row whose prescribed components have been annihilated to high order. The groups are deliberately sparse in energy. The assertion is about profiles on the RX record and does not supply a cubic realization of an arbitrary smooth record.
