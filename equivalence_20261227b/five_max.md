# Five insertions on a Euclidean lattice at every positive heat step

## 1. Result

**Theorem FE.** Let \(Y\) be any closed connected smooth Riemannian manifold of dimension \(d\ge1\) with probability volume. Let \(V\) be the entire Laplace band through \(\Lambda\), containing a nonconstant function, and set \(K=e^{-\tau\Delta}\) for any fixed \(\tau>0\). For every fixed \(a>0\) and every integer

\[
                       n\ge 2\lceil d/2\rceil+2
\]

there is a reversible positive semidefinite stochastic transition \(P\) with positive stationary probability masses on the **whole lattice** \(a\mathbb Z^n\). Its jumps are uniformly bounded. Every nearest-neighbor pair and loop has positive transition probability, and all nonzero entries have a common positive lower bound. There is a unital linear isometry \(U:L^2(Y)\to L^2(\pi_{\rm site})\) such that

\[
 \begin{split}
        PU&=UK,\qquad {\bf1}_{[e^{-\tau\Lambda},1]}(P)L^2=UV,\\
        (Uu)(Uv)-U(uv)&\in\ker P\quad (u,v\in V),\\
        U^*M_{Uf}U&=M_f\quad (f\in V).
 \end{split}                                                     \tag{FE1}
\]

The band functions \(Uf\) are bounded and have finite image. All stationary multilinear words of up to five insertions from the band therefore agree for every choice of strictly positive integer gaps, with the same identification for all words. The two outer gaps of a five-letter word may even be zero. For \(d=4\), the displayed sufficient dimension is six.

This answers the finite-dimensional existence question of [the December 27 checkpoint](../dimensions_20261227/README.md). No optimal dimension is asserted. On sources covered by the generic exponential obstruction, six insertions with a cyclic square still preclude every finite \(n\). These conclusions concern the indicated protocol. They do not identify the entire measure spaces or establish full equivalence at arbitrary order.

### Mechanism

This proof extends the bounded-degree construction [CV-A](../dimensions_20261227/curvature_five_anytime.md). A stationary gap with bounded jumps leaves only exponentially small masses far away, whereas the spectral coefficients of a smooth product need only decay superpolynomially. We keep the finitely many vectors requiring large pointwise control in a few rows of each terminal measurement. Rotations within rows with a common multiplier value leave the compression invariant. All intermediate rows receive an exponentially small share of each input. Two widely separated energy blocks are processed with different circuit sizes and meet only at their terminal rows. The dyadic block labels cost logarithmic spatial distance. Exponential suppression of a low-energy circuit is never used to pay for the high-energy circuit's spatial size.

All choices below give a single step and a single lattice. The estimates as an auxiliary cutoff grows are used solely to choose one finite cutoff.

## 2. Preliminaries and order of the parameters

Let \(1,\phi_i\ (i\ge1)\) be an ordered real orthonormal Laplace eigenbasis, with energies \(\lambda_i\), multipliers \(b_i=e^{-\tau\lambda_i}\) and suprema \(M_i=\|\phi_i\|_\infty\). Write \(f_p=\phi_p\) for observed nonconstant modes \(1\le p\le m\), \(f=(f_1,\ldots,f_m)\), \(\beta=e^{-\tau\Lambda}\), and

\[
 A^p_{ik}=\int f_p\phi_i\phi_k,\qquad C=\operatorname{conv} f(Y).
\]

The heat kernel relative to probability volume has minimum \(c_*>0\), and \(\sum_{i\ge1} b_i M_i^2<\infty\). We use the standard elliptic bounds of [CV-A](../dimensions_20261227/curvature_five_anytime.md) and [CV](../dimensions_20261227/curvature_five.md). Through shifted energy \(E=1+\lambda\) there are \(O(E^{d/2})\) modes and their suprema are polynomially bounded. Each \(A^p\) has norm at most \(M_p\). If two shifted energies differ by a factor at least two, then for every \(L>0\)

\[
                |A^p_{ik}|\le c_L(1+\max(\lambda_i,\lambda_k))^{-L}.
                                                                  \tag{FE2}
\]

Indeed the \(l\)-fold commutator with \(\Delta\) has order at most \(l\), and its matrix entry is \((\lambda_i-\lambda_k)^l A^p_{ik}\). Its norm on \(\phi_k\) is \(O_l((1+\lambda_k)^{l/2})\). Increasing \(l\) proves (FE2). The corresponding bound for block norms follows after absorbing the polynomial mode counts. Finitely many fixed smooth products also have coefficients decreasing faster than every inverse power.

Fix \(0<\epsilon\le1/8\) so that \(12\epsilon\sum b_i M_i^2<c_*/4\). Define

\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\quad
 \sigma=\frac{\epsilon\sqrt{1-c}}{\sqrt{1+\epsilon^2}},\quad
 r=\frac{1+\epsilon\sqrt c}{\sqrt{1+\epsilon^2}}>1 .
\]

Here \(1/2\le c<1\) by the mean value theorem. The convex body \(C\) contains a ball about zero, by zero mean, identity covariance and full support. Take \(0<\delta<1/8\) with \(r>1+10\delta\). Fix nonnegative continuous \(u_l\) of positive integrals with

\[
        v_l=\frac{\int u_l f}{\int u_l},\qquad
        r\operatorname{conv}\{v_l\}\supset(1+6\delta)C.            \tag{FE3}
\]

Independently choose a finite alphabet \(g_s\in(1+\delta/4)C\) with \(C\subset\operatorname{conv}\{g_s\}\). Both choices follow by uniformly approximating the support function on the unit sphere by finitely many evaluations, using the inner radius for relative error. For (FE3) one can replace evaluations by averages in small neighborhoods.

Write \(h=\lceil d/2\rceil\). On the lattice of cells \(\mathbb Z^n\) use all edges of nonzero sup distance one, of degree \(D_*=3^n-1\). Take \(t>0\) and \(0<\theta_0<\pi/2\) small enough that \(9t<\beta\), \(t<1/16\), and

\[
 \left(\frac{((1-t^2)^{1/2}\cos\theta_0)^{-1}-1}{\sigma^3}\right)^2
                      \sum_{p=1}^m M_p^2 <1/4.                 \tag{FE4}
\]

The mean motion \(B\) of [CV](../dimensions_20261227/curvature_five.md), Section 4, works directly on these cells. In detail, put \(\rho=t^2/D_*\), \(\pi_x=\pi_0\rho^{\|x\|_\infty}\), normalized. Select one parent one step closer to zero at each nonroot. Move to the parent with probability \(1-6t\), to each child with probability \((1-6t)\rho\), along each other edge \(xy\) with probability \((t/D_*)\min(1,\pi_y/\pi_x)\), and otherwise hold. There are at most \(D_*^j\) cells at distance \(j\), hence \(\pi_0\ge1-t^2\). Holding is at least \(4t\) everywhere and at most \(6t\) away from zero. The symmetric counting matrix \(\widehat B_{xy}=\sqrt{\pi_x/\pi_y}B_{xy}\) has parent and child parts of combined norm at most \(2t\), since a parent pullback has norm at most \(\sqrt{D_*\rho}\). Its remaining off-diagonal part has norm at most \(t\) by row and column sums. Thus \(B\ge0\) in quadratic form and \(\|B|_{1^\perp}\|\le9t\), by restriction to functions vanishing at zero and the two-dimensional variational argument. The positive entries of both matrices have a common lower bound \(c_t>0\) and

\[
                  \pi_x^{-1/2}\le C_t\exp(c'_t\|x\|_\infty).      \tag{FE5}
\]

All these constants are independent of the spectral cutoff.

Let \(R=2^J\) be large, \(I=\{i\ge1:1+\lambda_i<R\}\) contain the observed modes, and \(H\) be the Hilbert sum of high blocks

\[
                  H_j=\operatorname{span}\{\phi_i:2^j\le1+\lambda_i<2^{j+1}\},
                      \quad j\ge J .
\]

Set \(E_j=2^j\). Increase the angle \(\theta_j\) from \(\theta_J=\theta_0\) to \(\pi/2\) in \(W\) equal steps and keep it constant thereafter. Write \(u_i^*=\cos\theta_j,\ v_i^*=\sin\theta_j\) on block \(j\), \(U_0,V_0\) for these diagonal operators, \(I_*=\{i\in H:u_i^*>0\}\) for the finite primary index set. Membership here means membership of the corresponding basis vector. The desired secondary compression is

\[
           B^p_{ik}=\frac{1-u_i^*u_k^*}{v_i^*v_k^*} A^p_{ik},\qquad
              U_0 A^p U_0+V_0 B^p V_0=A^p\quad\text{on } H.     \tag{FE6}
\]

Its factor equals one on a single block and differs from one by at most \((\pi/(2W))^2/(2\sin^2\theta_0)\) on adjacent blocks. It is uniformly bounded everywhere. The widths \(W,T\) are chosen in Section 5 before \(R\). All polynomial and rapid bounds below are uniform as \(R\) increases after those choices.

## 3. The finitely many prescribed vectors

The root has a primary channel for each \(k\in I_*\), and the other cells will have secondary channels. For \(1\le p\le m,\ i\in I\) put \(h_{pi}=(A^p_{ik})_{k\in H}\), and specify root cross entries by

\[
 R_{pi,k}=
 \begin{cases}
   u_k^* A^p_{ik}/\sqrt{\pi_0},&i\le m,\\
   A^p_{ik}/(\sqrt{\pi_0}u_k^*),&i>m,\ k\in H_J,\\
   A^p_{ik},&i>m,\ k\in I_*\setminus H_J .
 \end{cases}
\]

Extend by zero off \(I_*\). The vectors to control at secondary cells are

\[
                  z_{pi}=V_0^{-1}(h_{pi}-\sqrt{\pi_0}U_0 R_{pi}).
                                                                  \tag{FE7}
\]

For \(i\le m\), \(z_{pi}=V_0 h_{pi}\) by (FE7). For \(i>m\) it vanishes on \(H_J\) and (FE2) applies to every further block, since \(1+\lambda_i<R\). Consequently the family \(\mathcal Z=\{z_{pi}\}\), of size at most \(q=m|I|=O(R^{d/2})\), satisfies uniformly for every \(L>0\)

\[
             \|z|_{H_j}\|\le C_L E_j^{-L}\qquad(z\in\mathcal Z).
                                                                  \tag{FE8}
\]

There is no normalization by a small residual. The excess spatial dimension in our bound comes from localizing precisely this finite family while leaving high-high compression unrestricted.

## 4. Finite orthogonal paths with exponentially small interior

We need one finite construction for a list of inputs from blocks with shifted energy at least \(E\ge R\), with total path width \(N\le C E^{d/2}\) allowing padding. Put

\[
               \eta=e^{-\tau R/2},\qquad D_E=e^{\tau E/4},\qquad
               l=2N+1 .
\]

The path matrix before scaling is given by the quadratic form

\[
        \sum_{k=1}^{l-1}(x_k-x_{k-1})^2+
               (x_{l-1}-x_l/\sqrt{D_E l})^2+d_0 x_0^2 .
\]

For each input let \(\vartheta=b_i/\eta\), or zero for an unused path. We have \((D_E+1)l^2\vartheta\le1/4\) for large \(R\) uniformly in \(E\), since \(\vartheta\le e^\tau e^{-\tau E/2}\). Set \(x_l=\sqrt{D_E l}\), \(x_{l-1}=1-D_E l\vartheta\) and solve backwards by \(x_{k-1}=(2-\vartheta)x_k-x_{k+1}\), with the effective value 1 in place of \(x_l\). Each decrement is at most \((D_E+1)l\vartheta\) by induction, so \(3/4\le x_k\le1\) for \(k<l\). The first equation gives \(d_0=\vartheta+(x_1-x_0)/x_0\in[0,1]\). After normalization the terminal coordinate \(F_i\) satisfies

\[
                 F_i^2\ge\frac{D_E}{D_E+1},\qquad
                 \|(x_k)_{k<l}\|_{\rm normalized}\le e^{-\tau E/8}.
                                                                  \tag{FE9}
\]

Scale the path matrix by \(\eta\). The normalized vector has eigenvalue \(b_i\) and the matrix is positive semidefinite of norm at most \(6\eta\) by row sums.

At the terminal level use any real isometry \(O\) from active inputs to \(N\) rows, extended to an orthogonal matrix. It is a product of at most \(2N+1\) layers of disjoint adjacent Givens rotations and signs. Indeed sequential column elimination of entry \((r,c)\), \(r>c\), uses rows \(r-1,r\), bottom up in each column. Schedule the recorded rotations at times \(N-r+2(c-1)+1\). Within a column order is preserved. Reversals or ties of order across columns involve disjoint pairs, since for \(c'>c\) a weakly earlier time requires \(r'\ge r+2(c'-c)\). Thus commuting the recorded rotations gives the same elimination, and reversing it with the diagonal sign layer gives the factorization.

Conjugate each level by the cumulative product of its layers, leaving the initial level unchanged. Only the initial diagonal varies across paths, so off-level entries now connect consecutive levels and row indices at distance at most one, while every within-level matrix is diagonal. For inputs \(a_i\) with arbitrary real scaling factors \(w_i\), embed them along their normalized path vectors multiplied by \(w_i\), then perform the same conjugation. The Gram matrix is diagonal with entries \(w_i^2\), the output intertwines the heat multipliers, the terminal vector is \(O(F_i w_i a_i)_i\), and the norm on **all** interior rows is at most \(e^{-\tau E/8}\|(w_i a_i)_i\|\). These conclusions follow from orthogonality at every level. Additional conjugations of matched pairs of terminal rows will be specified explicitly.

## 5. An isometry implementing all secondary compressions

Combine the following summands by orthogonal direct sum. In each, the high transition \(S\) is the rotated path matrix or matrices of Section 4. The maps from \(H\) to rows are added as components of a single map \(Q\), each extended by zero on its unused inputs. Each row will have a real diagonal multiplier tuple \(D=(D_1,\ldots,D_m)\in(1+2\delta)C\), zero on interiors. Our objectives are

\[
       Q^*Q=I,\qquad SQ=Q K|_H,\qquad S\ge0,\quad\|S\|\le6\eta,\qquad
                           Q^*D_p Q=B^p.                         \tag{FE10}
\]

### 5.1. Overlapping groups

For \(j-J=aT+k,\ 0\le k<T\), set

\[
        w(j)=\cos(\pi k/(2T))e_a+\sin(\pi k/(2T))e_{a+1}.
\]

Each group \(a\) occupies at most \(2T\) consecutive dyadic blocks where \(w_a(j)\ne0\). Use the full input set in those blocks of size \(N_0\), skipping the empty case. Their largest energy is at most a fixed multiple of the smallest block scale \(E\). We first construct an isometry \(O\) to at most \(s_0 N_0\) rows, where \(s_0\) is the fixed alphabet size, giving all compressions \(A^p\) on that group via tuples \(g_s\). Take a positive finite cubature for \(\phi_i\phi_k,f_p\phi_i\phi_k\) over the group indices. This is finite-dimensional convexity on the compact image of all the test functions. Write each value \(f(y_z)\) as \(\sum_s\alpha_{zs}g_s\) with convex coefficients. The matrices

\[
           G_s=\sum_z\nu_z\alpha_{zs}
                         (\phi_i(y_z))_i(\phi_k(y_z))_k^{\mathsf T}
\]

are positive semidefinite, sum to \(I\) and satisfy \(\sum_s (g_s)_p G_s=A^p\). Stack the matrices \(L_s G_s^{1/2}\), with \(L_s\) orthogonal, to obtain \(O\). Choose \(L_s\) to send all vectors \(G_s^{1/2}(w_a(j(i))z_i)_i\), \(z\in\mathcal Z\), into at most \(q\) initial rows per alphabet value. Permute the rows, moving this entire set of at most \(s_0 q\) positions to the front, together with their multiplier tuples. All choices are possible by taking orthonormal bases of finite spans. The Gram and compression identities are unchanged.

Run one path construction with width \(N=s_0 N_0\) and this terminal isometry. Scale each input by \(\sqrt{1-\delta}\,w_a(j(i))/F_i\). Set the terminal tuples to \(g_s/(1-\delta)\), which belong to \((1+2\delta)C\) since \(\delta<1/8\). The group contributes exactly

\[
               w_a(j(i))w_a(j(k)) A^p_{ik}
\]

to the compression and has terminal output supported in the first \(s_0 q\) rows on every \(z\in\mathcal Z\). By (FE9), for sufficiently large \(R\) the summed squared Gram cost of all groups at each input is at most \(1-3\delta/4\).

### 5.2. An interaction of two different blocks

Write \(E^p\) for the discrepancy from \(B^p\) after the groups. It vanishes on the diagonal blocks. On an adjacent pair its norm in the rectangular block is bounded by

\[
 M_p\left[\frac{(\pi/(2W))^2}{2\sin^2\theta_0}
                      +1-\cos\left(\frac{\pi}{2T}\right)\right].
\]

On a far pair of blocks \(j<k-1\) the rectangular norm is at most \(C_L E_k^{-L}\) for every \(L>0\) by (FE2), absorbing polynomial block sizes. Fix \(\kappa>0\) with \(\pm\kappa e_p\in C\) for every probe. Choose \(W,T\) large enough that all adjacent norms are at most \(\kappa\delta/(16m)\). For each nonzero rectangular discrepancy \(Z=E^p_{H_j,H_k}\), \(j<k\), let

\[
                \omega=\|Z\|/\kappa,\qquad M=Z/(\kappa\omega).
\]

Thus \(M:H_k\to H_j\) is a contraction. The sum of \(2\omega\) over adjacent interactions incident at any input is at most \(\delta/4\). The corresponding sum over far interactions is at most \(\delta/4\) for all sufficiently large \(R\). Indeed at block \(j\) the sum from smaller block indices is bounded by \(C_L j E_j^{-L}\) and from larger ones by \(C_L\sum_{k>j}E_k^{-L}\).

Here is the construction paying precisely these Gram costs up to the factor \(F_i^{-2}\le 2\). Write \(N_j=\dim H_j\), \(N_k=\dim H_k\), and \(N'=\min(q,N_k)\). Use two independent path constructions.

* The lower input \(H_j\) uses width \(N_j\), scale \(E_j\), terminal orthogonal matrix \(L_j\), and row indices shifted by \(N'\). Choose \(L_j\) so all \(L_j z|_{H_j}\) and \(L_j M z|_{H_k}\) are in the first \(2q\) positions before the shift, simultaneously for \(z\in\mathcal Z\).
* The higher input \(H_k\) uses width \(N_j+N_k=O(E_k^{d/2})\), scale \(E_k\) and terminal isometry with rows
\[
                \begin{pmatrix} L_j M\\ L_k(I-M^{\mathsf T}M)^{1/2}
                       \end{pmatrix}.
\]
Choose \(L_k\) orthogonal so its lower component on all \(z|_{H_k}\) is supported in the first \(N'\) rows of that component. Permute those \(N'\) rows to the beginning, immediately followed by the \(N_j\) upper rows and then the remaining lower rows.

On both sides scale the inputs by \(\sqrt\omega/F_i\) using their own paths. The \(N_j\) corresponding terminal rows now have the same spatial row indices on both sides. For each matched pair of terminal coordinates apply the orthogonal change

\[
                  (u,v)\longmapsto((u+v)/\sqrt2,(u-v)/\sqrt2).
\]

Conjugate the two-path transition by that terminal transformation as well. Put multiplier tuples \(+\kappa e_p,-\kappa e_p\) in the two new slots and zero elsewhere. The resulting bilinear form on inputs is the symmetric off-diagonal interaction with rectangular block \(\kappa\omega L_j^{\mathsf T}L_j M=Z\). The terminal transformation only mixes slots at identical spatial indices. It works even with different terminal diagonals and different path lengths. The Gram cost per input is \(\omega/F_i^2\). The output on \(\mathcal Z\) has terminal support within the first \(3q\) spatial row indices. The lower circuit has width and depth \(O(E_j^{d/2})\), independently of \(k\), including the row offset \(N'\le q=O(R^{d/2})\). Its interior amplitudes on a prescribed vector obey

\[
      \|\text{lower interior}\|\le
                 \sqrt{2\omega}\,e^{-\tau E_j/8}\|z|_{H_j}\|.    \tag{FE11}
\]

The analogous higher interior bound uses \(E_k\) and \(\|z|_{H_k}\|\). In particular the low side never has a circuit whose depth must be paid for by a fixed low energy as \(k\) increases.

### 5.3. Completing the Gram matrix

The Gram cost thus far is diagonal and at most \(1-\delta/4\), so denote its coordinatewise deficit by \(\xi_i\in[\delta/4,1]\). For each nonempty \(H_j\) use a final path construction of width \(N_j\), scale \(E_j\), inputs scaled by \(\sqrt{\xi_i}\), with all multiplier values zero. Choose its terminal orthogonal matrix to send \((F_i\sqrt{\xi_i}z_i)_{i\in H_j}\) for all \(z\in\mathcal Z\) into at most \(q\) initial rows. This extra rotation is required for localization. Separate scalar rows in the eigenbasis would generally fail the pointwise mass estimate.

This proves (FE10) first in matrix entries and then as bounded operators, by the exact Gram sums and uniform bound on the diagonal values. The direct sums of transitions have the claimed norm and sign. All summands are finite. Every individual row involves finitely many continuum energies.

## 6. Euclidean placement and the pointwise estimate

We give the elementary folding argument to keep the spatial cost uniform even on a pair with unbounded energy ratio.

**Lemma.** For each integer \(h\ge1\) there is an injection \(\gamma:\mathbb N_0\to\mathbb N_0^h\), with \(\gamma(0)=0\), consecutive values at lattice distance one and

\[
                       \|\gamma(s)\|_\infty\le 3(s+1)^{1/h}.
\]

**Proof.** On \(\{0,1,2\}^h\) take a serpentine ordering, stacking the lower-dimensional order forwards, backwards, forwards in the three last-coordinate slices. The path begins at zero and ends at the opposite corner. Each axis has an even total number of moves, and each move is positive exactly when the number of preceding moves on all other axes is even. This follows by induction, since reversing the path in the middle slice reverses directions and the parity on the other lower axes is unchanged under reversal.

Suppose we have a path on the cube of side \(3^b\) from zero to its opposite corner. Visit the \(3^h\) subcubes of that size in a larger cube in the serpentine order, using the original path in the first subcube and coordinate reflections of it in each later one. Choose the entry corner to be one lattice step from the preceding exit, with each exit opposite the current entry. This is possible because after moving along an axis the local entry-corner bit on that axis stays the same and every other bit flips. Thus at each subcube its entry bit on axis \(i\) is precisely the parity of preceding moves on all other axes. The serpentine direction rule guarantees the exit is on the required face. All entry bits are zero in the last subcube, so the full path again ends at the opposite corner. The nested initial copies give \(\gamma\), and the first cube of volume at least \(s+1\) proves the bound. \(\square\)

Use two lattice coordinates for a summand tag. A pair \(j<k\) receives \((j+1,k+1)\), and all single-block completions receive \((j+1,j+1)\). An overlapping group \(a\) receives \((J+aT+1,J+aT+1)\). There are at most \(\max(m,2)\) summands per tag. Different summands with the same tag occupy distinct channels. No tag is the origin. The maximum tag coordinate is \(O(1+\log E_{\max})\), with \(E_{\max}=E_k\) for a pair and the largest participating scale for a group or a completion, allowing a fixed offset depending on \(T\).

Choose an integer \(L_R\) polynomial in \(R\) at least \((s_0+4)q+R^h\). Within each path, index rows by \(u\ge0\), including the shift of Section 5.2, and index depth \(v\ge0\) backwards from the terminal level \(v=0\). Use the next \(2h\) coordinates

\[
                     \gamma(\lfloor u/L_R\rfloor),\quad
                     \gamma(\lfloor v/L_R\rfloor).
                                                                  \tag{FE12}
\]

Set all further coordinates to zero. Since a layer uses adjacent rows only, all nonzero entries of \(S\) connect the same cell or cells at sup distance one. Matched terminal slots coincide spatially. Each cell has at most \(2\max(m,2)L_R^2\) channel slots occupied. Add zero slots where necessary to give a common polynomial bound, and use identically zero channel matrices in unused cells. There are no secondary channels at the root.

For a path of scale \(E\) on its own side, both indices are \(O(E^{d/2})\) including the offset. The lemma and the tile size imply

\[
           \|x\|_\infty\le C\big(1+\log E_{\max}+E/R\big)
                     \quad\text{on its cells}.                  \tag{FE13}
\]

Indeed \(E^{d/(2h)}\le E\). In terminal slots used by the prescribed family, (FE12) is exactly zero in the last \(2h\) coordinates, so the term \(E/R\) is absent.

Let \((Qz)_x\) denote the vector of all secondary slots at \(x\). **For every \(L>0\)** there is a constant independent of the final cutoff such that

\[
       \sup_{x\ne0,\ z\in\mathcal Z}
               \frac{\|(Qz)_x\|}{\sqrt{\pi_x}}\le C_L R^{-L}.     \tag{FE14}
\]

To prove this, (FE5) and (FE13) bound the cost of dividing by \(\sqrt{\pi_x}\) by \(C E_{\max}^{C}\exp(C E/R)\) with the exponential omitted at the relevant terminal slots. Take \(R\) large enough that \(C/R<\tau/16\). For groups, completions and adjacent pairs the scales are comparable up to fixed constants. Terminal amplitudes decay faster than any power by (FE8), and on interiors (FE9) absorbs \(\exp(C E/R)\) with room to spare. On a far pair the factor \(\sqrt\omega\) decreases faster than every inverse power of \(E_k=E_{\max}\) by (FE2). On either interior the same exponential absorption applies at its own scale by (FE11), even when \(j\) is fixed and \(k\) tends to infinity. At terminals only the polynomial cost in \(E_k\) remains. The bounds used here are on the norms of the contributing vectors, and only boundedly many summands occur at one cell. This proves (FE14). The entire mass budget is the single normalized \(\pi\) of Section 2. No extra masses are assigned to infinitely many circuits.

## 7. Finite conditional laws, including several channels per cell

The isometric coordinates for the entire high space and their transition are

\[
           \mathcal Qz=(U_0 z,Q V_0 z),\qquad
           \mathcal S=\operatorname{diag}(b_i:i\in I_*)\oplus S .
\]

Here the first component uses only the finite primary coordinates at the root. We have \(\mathcal S\mathcal Q=\mathcal Q K|_H\). In each cell take a finite probability law with unit, low labels \(Y_i\) for \(i\in I\), and a vector \(C_x\) of extra labels. At zero these are the primary labels \(Y_k,\ k\in I_*\), elsewhere the secondary labels indexed by the padded row slots of Section 6. The labels together with the unit will be orthonormal in each cell.

Use a common finite positive cubature for products through degree three of all low and primary modes and the functions \(u_l,u_l f_p\) of (FE3). Let \(y\) denote its sample. Independently choose a symmetric sign \(Z_0\) and auxiliary variables \(V_i\) for the low modes, mutually independent and independent of \(Z_0\). For observed \(i\le m\), take values \(0,\sqrt2,-\sqrt2\) with probabilities \(1/2,1/4,1/4\). For other low modes take symmetric signs. Define the low labels

\[
 Y_i=\frac{1+\epsilon\sqrt c\,Z_0}{\sqrt{1+\epsilon^2}}\phi_i(y)+\sigma V_i.
                                                                  \tag{FE15}
\]

The products \(T_{pi}=V_pV_i-\delta_{pi}\), using once each unordered pair of low indices with an observed member, are centered and orthonormal, orthogonal to every \(V_i\) and bounded by 2. Diagonal orthonormality uses the fourth moment 2 for observed variables. We have \(|Y_i-\phi_i(y)|\le4\epsilon M_i\) and \(|Y_i|\le2M_i\). The low labels have identity covariance and exactly the continuum third tensor. Terms with one auxiliary variable vanish by centering, those with two by the zero mean of the remaining continuum function, and those with three by parity. The coefficient of the continuum third tensor is \((1+3c\epsilon^2)/(1+\epsilon^2)^{3/2}=1\).

### 7.1. Root

Use (FE15) also on primary indices \(k\), now taking

\[
        F_k=\sum_{p,i}\frac{R_{pi,k}-A^p_{ik}}{\sigma^3}T_{pi},
       \quad G=\mathbb E FF^{\mathsf T},\qquad
                   (V_k)_{k\in I_*}=F+(I-G)^{1/2}\omega_0
\]

with independent symmetric signs \(\omega_0\). Unordered pairs occur once and give consistent coefficients by symmetry when both indices are observed. By orthonormality, \(G\) is the Gram matrix of the coefficient columns. For \(i>m\) only the first primary block contributes, and its contribution to the norm is bounded by the left side of (FE4), since at fixed \(p\) it is a scalar multiple of a submatrix of \(A^p\). For \(i\le m\) finitely many prescribed smooth products contribute a total squared tail tending to zero. Thus \(\|G\|\le1/2\) for large \(R\). All low and primary auxiliary variables together have identity covariance. Their third moments with one observed \(V_p\) and two primary variables vanish by parity of \(F\) under simultaneous negation of the low variables and centering of the signs. With one low and one primary variable their values are the displayed coefficients. Expansion of (FE15) gives

\[
     \mathbb E_0 Y_pY_iY_k=R_{pi,k}\ (i\in I,\ k\in I_*),\qquad
     \mathbb E_0 Y_pY_kY_{k'}=A^p_{kk'}\ (k,k'\in I_*).
\]

The Euclidean norms of primary labels are bounded by a fixed polynomial in \(R\), using the coefficient matrix norm bound, \(|T_{pi}|\le2\), the mode count and elliptic suprema.

### 7.2. Secondary cells

For \(x\ne0\), define

\[
 d_{pi,x}=(Q z_{pi})_x/\sqrt{\pi_x},\qquad
 F=\sigma^{-2}\sum_{p,i}d_{pi,x}T_{pi},\qquad G=\mathbb E FF^{\mathsf T}.
\]

Again the unordered-pair convention is consistent by (FE7). The norm of \(F\) is uniformly smaller than every inverse power of \(R\), by (FE14) and the polynomial number of pairs. In particular for large \(R\) we have \(G\le \delta I\).

Let \(D_p(x)\) be the diagonal matrix of the secondary multiplier values in this cell. The following positive matrix decomposition handles the off-diagonal entries of \(G\). For each slot \(b\) write its tuple \(D(b)/(1-\delta)\) as \(r\sum_l \alpha_{lb}v_l\) with convex coefficients, using (FE3) and \((1+2\delta)/(1-\delta)\le1+6\delta\). Also write \(0=r\sum_l\gamma_l v_l\) with convex coefficients. Put

\[
     H_l=(1-\delta)\operatorname{diag}_b(\alpha_{lb})
                             +\gamma_l(\delta I-G).
\]

Then \(H_l\ge0,\ \sum_l H_l=I-G\) and \(r\sum_l(v_l)_p H_l=D_p(x)\). The constant slack used to realize zero accommodates the entire covariance correction.

Let \(\mathcal A\) be the event \(Z_0=+1,\ V_1=\cdots=V_m=0\), and put

\[
     W_l=\frac{\mathbf1_{\mathcal A}}{\mathbb P(\mathcal A)}
                                     \frac{u_l(y)}{\int u_l},\qquad
     C_x=F+\sum_l\sqrt{W_l}\,H_l^{1/2}\omega_l
\]

for independent vectors of symmetric signs \(\omega_l\), independent of the previous variables. The \(W_l\) are uniformly bounded, with mean 1 and \(\mathbb E Y_p W_l=r(v_l)_p\) by exact cubature. This gives centered extra labels with identity covariance and orthogonality to the low labels. Orthogonality of the \(T_{pi}\) and parity give

\[
      \mathbb E_x Y_pY_i C_x=d_{pi,x},\qquad
      \mathbb E_x Y_p C_x C_x^{\mathsf T}=D_p(x).
                                                                  \tag{FE16}
\]

Indeed \(\mathbb E Y_p FF^{\mathsf T}=0\) by centering of the continuum part and parity of the low auxiliaries. All remaining mixed sign terms vanish, leaving the specified matrix decomposition. Since \(0\le H_l\le I\) and there are finitely many \(l\), the norm of \(C_x\) is bounded by a polynomial in \(R\), uniformly in \(x\).

Every conditional law can use the same product of the cubature sample, low variables and enough signs for both constructions, retaining unused signs as independent outcomes. Denote the common finite list of probabilities by \(\nu(z)\) after discarding any zero cubature masses. All are strictly positive for this one cutoff. Only label values depend on the cell. In particular the low label values are common across cells.

## 8. The stochastic step and full verification

For each function \(G\) on the sites take its conditional mean, its low coefficients \(\mathbb E_x Y_i G\), and its normalized extra coefficients \(\sqrt{\pi_x}\mathbb E_x C_x G\). Give the sites masses \(\pi_x\nu(z)\). Define \(P\) as the orthogonal sum of \(B\) on the means, \(b_i B\) on each low coefficient channel, \(\mathcal S\) on the normalized extra coefficients, and zero on the orthogonal complement. This is self-adjoint and positive semidefinite, and fixes the constant.

For \(B_{xx'}>0\) divide an entry by \(B_{xx'}\nu(z')\). The result is

\[
       1+\sum_{i\in I} b_iY_i(z)Y_i(z')+
             \frac{C_x(z)^{\mathsf T}\mathcal S_{xx'} C_{x'}(z')}
                             {\widehat B_{xx'}} .
\]

The low term with its constant differs from the continuum heat density at the two cubature points by less than \(c_*/2\) for large \(R\). Indeed the product error is at most \(12\epsilon M_i^2\), and the omitted heat tail tends to zero absolutely. The extra term is bounded by \(6e^{-\tau R/2}\) times a polynomial in \(R\) divided by \(c_t\), hence is below \(c_*/4\) for large \(R\). This includes the finite primary block. There are no other entries by the layout. Now fix a single sufficiently large \(R\) satisfying all estimates. Positivity, row sums and the uniform probability floor follow. The complement to constants on mean and low channels has norm at most \(9t<\beta\), unobserved low modes have multipliers below \(\beta\), and \(6\eta<\beta\). This proves the full cutoff assertion.

For a list of \(M\) conditional outcomes numbered \(z=0,\ldots,M-1\), place site \((x,z)\) at

\[
                  a(Mx_1+z,x_2,\ldots,x_n).
\]

This is the entire prescribed lattice. Every nearest-neighbor pair and loop communicates, and the maximum jump length is at most \(a\sqrt{(2M-1)^2+n-1}\).

Define \(U1=1,\ U\phi_i=Y_i\) for \(i\in I\), and for \(h'\in H\)

\[
                      (Uh')(x,z)=C_x(z)^{\mathsf T}
                                      (\mathcal Qh')_x/\sqrt{\pi_x}.
\]

Orthonormality and (FE10) prove isometry and \(PU=UK\). For observed \(p\) and low \(i\) the normalized extra coefficient vector of \(Y_pY_i\) is \((\sqrt{\pi_0} R_{pi},Qz_{pi})\). By (FE7) its compression under \(\mathcal Q^*\) is \(h_{pi}\). If \(i\le m\), the vector itself equals \(\mathcal Q h_{pi}\). Since the low products have the continuum mean and third coefficients in every cell, the latter assertion proves the pair defect in (FE1). The former proves the low-high entries of the multiplier compression. The high-high entries follow from (FE6), (FE10), (FE16) and the primary third tensor. Low-low entries and the unit follow from covariance and the low third tensor. All multipliers of the band are bounded, so the equalities extend to the entire space. This proves (FE1).

For a stationary word of length five, propagate its two outer letters by their respective outside gaps. The propagated letters stay in the observed band. Multiply each with its adjacent letter and propagate each pair inward by the next positive gap. The pair errors in (FE1) are annihilated. Pair the two resulting transported vectors across multiplication by the central letter, using reversibility. The last identity in (FE1) gives exactly the smooth value. Padding by units yields the shorter words as well. This proves FE. \(\square\)

When a square is cyclic, the same specific realization fails through six, as in [CV](../dimensions_20261227/curvature_five.md), Section 7. In fact every evaluation row of \(U\) has finite spectral support, since a cell has finitely many slots and each belongs to a finite summand. Agreement through six would give the full identities on the same \(U\) by [CF](../dimensions_20261227/curvature_four.md), Section 7. For the row \(h_x=U^*(\mathbf1_x/\pi_{\rm site}(x))\) one has \(\langle h_x,1\rangle=1\). A polynomial in \(K\) then recovers 1 from \(h_x\). The full row identities would make finite row spans stable under \(K\) and \(M_f K\) after finite neighborhood enlargement, hence \(f^2\) would have finite spectral support, contradicting cyclicity on an infinite-dimensional space.

### Scope of the proof

The construction does not prescribe a point map between a lattice and \(Y\). Finite cubature enters only as a device for building conditional laws and compressed operators. Existence is asserted at every given fixed positive heat time with a possibly different \(P\) at different times. Neither equality for mixtures of independent heat steps nor control of high-input multiplication defects in \(\ker P\) follows. These are substantive restrictions at the five-insertion threshold.

### Related result and diagnostics

[FP](five_max_plane.md) reduces the sufficient dimension to two for every source by replacing the high-space construction. FE remains a direct proof with equal-length paths within a block. The [finite diagnostic](five_max_checks.py) verifies 36 rational path identities, adjacent QR schedules up to size 19, four unequal-size interactions, finite-alphabet localization, a simultaneous covariance decomposition, and 94,845 positions in nested traversals through dimension five. It does not test an infinite heat system.
