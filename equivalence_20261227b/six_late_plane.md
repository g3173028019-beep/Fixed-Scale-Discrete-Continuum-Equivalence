# Six and seven observations on a plane with a noncyclic square

## 1. A sharp delayed change of dimension

**Theorem SL.** For every \(d\ge2\) there is a closed connected real analytic Riemannian \(d\)-manifold with simple first positive eigenvalue, a real normalized first eigenfunction \(f\), and a fixed positive heat step such that the least positive dimension \(n\) of a separated Euclidean bounded-jump realization is
\[
\begin{array}{c|c}
 \text{maximum number of observations}&n_{\min}\\ \hline
  1\text{ through }5&1\\
  6,\ 7&2\\
  8\text{ or more}&\infty .
\end{array}
\]
Every word has arbitrary strictly positive integer waits, bounded probes, positive stationary probability masses, reversibility and the complete first band. The upper comparisons have a positive semidefinite transition. Every order from four onwards needs infinitely many sites. The assertions hold at every sufficiently long fixed time on the same manifold. Constant rescaling of its metric gives an example at any one prescribed positive time and arbitrary prescribed spacing. The threshold \(\infty\) means there is no finite Euclidean dimension.

The first eigenfunction has a noncyclic square even on the reached sector. Three propagated insertions span that sector densely. The new ingredient in the upper bound below is the ability to make a multiplication exact after the next step on a whole infinite input space while requiring only its compression on the remaining directions. The [pole proof](six_late_poles.md) gives the lower bounds.

## 2. The analytic scalar source and its spectral matrix

Use [LF, Section 5](five_line_positive.md), with any \(0<c<1/4\). In a centered arclength coordinate \(-B\le s\le B\), let
\[
         X'=\sqrt{q(X)},\quad
         q(x)=(1-x^2)(1+cx^2),\quad X(0)=0,\quad X(B)=1,\qquad
         w=(1+cX^2)^{-1}.
\]
Extend by even reflection across the endpoints to a circle of length \(4B\). On its product with a \((d-1)\)-torus of periods \(2\pi\) use \(ds^2+\delta^2 w^{2/(d-1)}d\theta^2\), then quotient by reflection at \(B\) combined with translation by a half turn in the first torus coordinate. This is a free isometric involution. Choose \(\delta<(1+c)^{-1/2}\). Fiber frequencies then cost more than \(1+c\), and the radial Laplacian
\[
      L=-w^{-1}(w\partial_s)',\qquad
      L p(X)=(1+c)X p'(X)-q(X)p''(X)                            \tag{S1}
\]
has Neumann endpoints. Thus \(f=X/\|X\|_2\) is the simple first eigenfunction by the one interior zero. The source measure on the interval is proportional to \(w\,ds\). The reflection about 0 negates \(f\).

Write the even orthonormal radial eigenbasis as \(1,e_1,e_2,\ldots\), and the odd one as \(f,o_1,o_2,\ldots\), ordered within each parity. By Sturm oscillation their full Neumann indices are \(0,2,4,\ldots\) and \(1,3,5,\ldots\). Denote the even nonconstant space by \(E\), and put
\[
       h=f^2-1\in E,\qquad h_i=\langle e_i,h\rangle,\qquad
                    A_{ji}=\langle o_j,f e_i\rangle\quad(i,j\ge1).
\]
The closed span of the positive heat powers of \(f^2\) contains \(1\) and all its individual spectral projections by polynomial density away from multiplier zero. It contains all \(L^j f^2\) by ordinary spectral truncation. In (S1) the degree increases by two for every polynomial of degree at least two, with leading multiplier \(c k(k-1)\) at degree \(k\). Hence this closed span contains all even polynomials in \(X\), dense in the whole even space. In particular the pair space is exactly
\[
                    \mathcal R_2=\mathbb R1\oplus E\oplus\mathbb R f.
\]
The third space \(\mathcal R_3\) is all radial \(L^2\). Indeed \(f\) times even functions is dense in the odd space since \(f\ne0\) almost everywhere, and applying a fixed heat step has dense range there. No nonradial function is reached at any order.

### A quantitative estimate on the matrix

There exist \(C,\alpha>0\) such that
\[
                        |h_i|\le C e^{-\alpha i},
             \qquad |A_{ji}|\le C e^{-\alpha|j-i|}.             \tag{S2}
\]
For clarity conjugate \(L\) by the square root of \(w\), up to the probability normalization. This gives \(-\partial_s^2+V\) where \(V=(\sqrt w)''/\sqrt w\), an analytic periodic real potential. The Neumann eigenfunctions extend by even reflection at the endpoints, with Neumann condition preserved since \(w'=0\) there. The eigenvalues at indices \(n\) are \((\pi n/(2B))^2+O(1)\) by the min-max principle. The Fourier coefficients of \(V\) and \(f\) decay exponentially by an analytic strip on this circle.

For the normalized eigenfunction of index \(n\) in these conjugated coordinates use Fourier weights \(\exp(\eta ||k|-n|)\) with a sufficiently small fixed \(\eta>0\). Multiplication by \(V\) has uniformly bounded weighted norm by convolution since \(||k|-|l||\le |k-l|\). Off the two frequencies \(\pm n\), the diagonal inverse of the free operator minus the eigenvalue has norm \(O(1/n)\) for large \(n\). The equation there is solved from the coefficients at \(\pm n\) by a Neumann series bounded uniformly in the weighted norm. Uniqueness in the ordinary norm identifies this solution with the actual coefficients. The finitely many smaller indices have finite weighted norms after decreasing \(\eta\), by analytic continuation of the ordinary differential equation. Applying multiplication by \(f\) between two such vectors gives a bound \(C'e^{-\eta|n-n'|}\), since the distances to the two frequency pairs sum to at least \(|n-n'|\). This proves (S2), including \(h_i=\langle e_i,f f\rangle\).

The finite-rank criterion LF applies to \(\mathcal R_2\), since compressed multiplication by the odd probe exchanges its even subspace with just one odd line. This gives the upper bound one through five. The infinite pair space proves the assertion on the number of sites.

## 3. A local representation of the even heat with two conditional identities

Let \(T=K|_E\), where \(K=e^{-\tau L}\). Identify \(E\) with \(\ell^2(\mathbb N)\) in the even eigenbasis. Use cells
\[
    x=(j,k),\quad j\ge1,\quad k\ge0,\qquad
    \mu_{jk}=p_j q_k,\quad p_j=(1-\rho)\rho^{j-1},\quad
              q_k=(1-\rho)\rho^k .
\]
Choose \(0<\rho<1\) so close to 1 that (S2) gives \(|h_i|\le C\rho^{2i}\), \(|A_{ji}|\le C\rho^{2|j-i|}\). A slot is a scalar counting coordinate attached to a cell. We build an isometry \(Q\) from \(E\) to these slots, a symmetric positive semidefinite \(S\) with \(SQ=QT\), \(\|S\|\le\|T\|\), and vectors \(l_x\) on the slots in each cell. Write \(Q_x\) for restriction to the cell and \(l=(l_x)_x\). The required identities are
\[
          S(l-Qh)=0,\qquad Q_x^*l_x=\mu_x h,\qquad
                                \|l_x\|\le C\sqrt{\mu_x}.         \tag{S3}
\]
At \((j,0)\) we also require a vector \(b_j\) in its slots with
\[
                     Q_{j,0}^* b_j=A_j,\qquad \|b_j\|\le C ,    \tag{S4}
\]
where \(A_j\) is the vector with entries \(A_{ji}\). The number of slots per cell and the displacements of \(S\) are uniformly bounded. All constants here can be fixed independently of \(\tau\).

First use two orthogonal systems with fractions \(\xi\in(0,1)\) and \(\chi=1-\xi\) of the squared isometric budget, say both \(1/2\). A few initial rows will be duplicated. Duplicating a scalar row means mapping it to two slots with weights \(1/\sqrt2\) by an isometry \(D\). Apply the same operation componentwise on a finite block. The new operator is \(DSD^*\), zero on the unused complement. In particular changing the two entries of \(l\) by opposite vectors has zero effect under this operator. The following construction uses that freedom separately at every pair of copies.

### 3.1. One ray for each odd output

Set
\[
          w_{ji}=\frac{\rho^{|i-j|}}{\sum_{s\ge1}\rho^{|i-s|}},
                   \qquad W_j=\operatorname{diag}_i(w_{ji}).
\]
Thus \(\sum_j W_j=I\), \(c_1\rho^{|i-j|}\le w_{ji}\le\rho^{|i-j|}\) for a fixed \(c_1>0\), and \(W_j\) commutes with \(T\). For each \(j\) start a block tridiagonal representation \(O_j T O_j^*\) with initial block spanned by
\[
             a_j=\sqrt\xi W_j^{1/2}h,\qquad
             d_j=\sqrt\xi W_j^{-1/2}
                          \sum_{s\le j}(W_s-p_s I)h,\qquad
             c_j'=\sqrt{2/\xi}\,W_j^{-1/2}A_j .                \tag{S5}
\]
Here \(O_j\) means conversion to orthonormal coordinates, beginning with a basis of this span. The inverse weights are used only on the displayed vectors. The estimates
\[
                    \|a_j\|+\|d_j\|\le C\sqrt{p_j},\qquad
                         \|c_j'\|\le C                          \tag{S6}
\]
hold uniformly. For \(a_j\), sum \(\rho^{|i-j|}\rho^{4i}\). For \(c_j'\), sum the geometric majorant \(C\rho^{3|i-j|}\). For \(d_j\), replace the partial sum by minus the complementary one. When \(i\le j\), its scalar coefficient has magnitude at most \(C(\rho^{j-i}+\rho^j)\). Squaring and dividing by \(w_{ji}\) costs \(O(\rho^{j-i})\). For \(i>j\) use the absolute bound 2, costing \(O(\rho^{-(i-j)})\) after squaring and dividing. Multiplication by \(|h_i|^2\) and summation give the claimed bound.

Take successive orthogonal differences of the span of the first powers of \(T\) applied to this initial block. Each has dimension at most three, and \(T\) is tridiagonal in these blocks by symmetry. They span \(E\), since \(a_j\) has a nonzero component on every even positive eigenline by Section 2. Put block \(k\) at \((j,k)\). The isometric input component on this ray is \(O_j\sqrt{\xi}W_j^{1/2}\). Summing squared norms over \(j\) gives \(\xi I\).

Duplicate block zero between \((j,0)\) and \((j+1,0)\). On these two copies put \(l\) equal respectively to
\[
              \sqrt2\,O_j(a_j-d_j),\qquad \sqrt2\, O_j d_j
\]
in the initial coordinates, with zero in all other ray blocks. Its pullback under duplication is \(O_j a_j\), the image of \(h\) on this ray. The first equation of (S3) therefore holds for the ray portion. The contribution to \(Q_x^*l_x\) at \(x=(j,0)\), including the incoming copy from \(j-1\) if present, is
\[
       \xi W_jh-\xi\sum_{s\le j}(W_s-p_s I)h
                         +\xi\sum_{s<j}(W_s-p_s I)h=\xi p_jh .
\]
This uses only one neighboring displacement, irrespective of how many terms are used to specify the finite vector \(d_j\). At \((j,0)\) put \(b_j=O_j c_j'\) on the first copy of its own initial block and zero on all other slots. This proves (S4). The local norm bounds follow from (S6) and the fixed geometric ratios. No entry of \(l\) from these rays is needed off the first row of cells.

### 3.2. One common tridiagonal representation distributed over the cells

Use a scalar Jacobi representation \(J=O T O^*\) with first unit vector \(h/\|h\|\). At level \(m\ge0\) partition the cell lattice into dyadic squares as in [D1](../dimensions_20261227/duality_max.md), with the first cell index shifted by one to work on \(\mathbb N_0^2\). For clarity, levels 0 and 1 use singletons at their own locations. At \(2q\le m<4q\), \(q\) a power of two, use squares of side \(2q\) with lower corners \(2q b\). Start at center \(c_i=(2b_i+1)q\). Put \(\sigma_i=(-1)^{b_i}\) and \(t=m-2q\). The location of this square's slot is
\[
      (c_1+\sigma_1\min(t,q),\ c_2+\sigma_2\max(t-q,0)).
\]
Restore the original index shift after this assignment. All locations stay in the quadrant. Nested squares in consecutive levels have uniformly bounded displacement since the moving centers end at their parent centers. There are only boundedly many slots at each location. In the first phase the second coordinate before restoring the shift is an odd multiple of \(q\), and in the second phase the first is an odd multiple of \(2q\). This determines at most one scale per phase. At a given scale only boundedly many centers are within \(q\) and the moving coordinate determines the level once the center is chosen.

A cell set \(C\) at level \(m\) uses the normalized indicator \(\mathbf1_C/\sqrt{\mu(C)}\) in \(L^2(\mu)\). Compress \(J\otimes I\) on \(\ell^2(\mathbb N_0)\otimes L^2(\mu)\) onto the direct sum of the corresponding step-function spaces, one at each level. This is positive semidefinite of norm at most \(\|T\|\), coupling only overlapping sets at adjacent levels and individual slots on a level. It carries an exact copy of the original action on vectors constant in the second coordinate. Thus the input map on these slots, before duplication, is
\[
                 v\longmapsto
                      \big(\sqrt{\chi\mu(C)}\,(O v)_m\big)_{m,C}.
\]
It uses squared budget \(\chi I\) and intertwines \(T\). These slots and all rays are mutually orthogonal counting coordinates.

Duplicate each level-zero scalar at \((j,k)\) between its own cell and \((j,k+1)\). At the two copies put \(l\) equal respectively to \(\sqrt2(a_{jk}-d_{jk})\) and \(\sqrt2 d_{jk}\), with
\[
    a_{jk}=\sqrt{\chi\mu_{jk}}\|h\|,\qquad
    d_{jk}=\frac{\xi p_j \rho^{k+1}\|h\|}{\sqrt{\chi\mu_{jk}}}.
\]
All other common slots have \(l=0\). These quantities are \(O(\sqrt{\mu_{jk}})\), and again their pullback equals the input image of \(h\). The contribution to \(Q_{jk}^*l_{jk}\) from the common system is
\[
   \big(\chi\mu_{jk}-\xi p_j\rho^{k+1}
                  +\mathbf1_{\{k>0\}}\xi p_j\rho^k\big)h.
\]
Adding the earlier ray contribution \(\mathbf1_{\{k=0\}}\xi p_j h\) gives exactly \(\mu_{jk}h\). This proves (S3) everywhere. The replacements by duplicated rows move the positions by at most one and preserve bounded multiplicity. We have obtained the required \(Q,S,l,b_j\).

## 4. A local probability law and a positive step

Use a scalar odd label \(Y\) for the first probe, an even vector \(C_x\) for the slots of Section 3 and an additional odd scalar \(Z_x\) used for the output \(o_j\) in cell \((j,0)\). Pad all cells to the same bounded dimensions with inactive slots. Use a centered conditional probability law at each cell with identity covariance, invariant under \((Y,C_x,Z_x)\mapsto(-Y,C_x,-Z_x)\), and third moments
\[
      \mathbb E_x Y^2 C_x=l_x/\sqrt{\mu_x},\qquad
      \mathbb E_{j,0} Y C_{j,0}Z_{j,0}=b_j .
\]
All other symmetric tensor entries may be zero. These are uniformly bounded requirements by (S3)–(S4). To verify existence, choose finitely many fixed unit vectors whose cubes span the symmetric third tensors by polarization. Use a fixed small probability on each line carrying a centered unit variance two-point law with the required third moment on that line. The law at \(z,-1/z\) for \(z>0\) has third moment \(z-1/z\) and covers every real value. Take the total of the line probabilities below \(1/2\), then fill the remaining covariance by a centrally symmetric finite law. Finally symmetrize under the required parity, which preserves all prescribed moments. This gives a common finite outcome count, a positive probability floor and bounded amplitudes independent of \(\tau\), keeping coincident outcomes distinct.

Write \(\lambda_1=1+c\), \(b=e^{-\tau\lambda_1}\), and let \(\tau\) be sufficiently large. We need a mean motion \(B\) on cells with stationary masses \(\mu\), positive semidefinite, gapped below \(b\) on the mean-zero space, and with symmetric counting entries bounded below by \(c_0 b\) on every displacement used by \(S\) and the same-cell slots. To construct it, take on each coordinate a biased nearest-neighbor chain moving inward from each positive index with probability \(p=1/8\), outward with \(p\rho\), and holding otherwise, with only the outward move allowed at zero. It is positive semidefinite by diagonal dominance. On functions vanishing at zero its counting-coordinate Rayleigh quotient is at most \(1-p(1-\sqrt\rho)^2<1\), which also bounds the norm off constants by the codimension-one argument. Take the coordinate product and a sufficiently large fixed positive integer power \(B_0\) covering the bounded displacements of the constructed slots. The probabilities and counting entries on these displacements are bounded below by constants by fixed length, positive holds and the mass ratios. Choose \(N\) so that \(\|B_0^N|_{1^\perp}\|<b/4\), and put
\[
                        B=(1-b/4)B_0^N+(b/4)B_0 .
\]
This gives the required bounds. The mean step has finite propagation for the chosen time.

Give the outcomes in each cell masses \(\mu_x\) times their conditional probabilities. Define \(P\) as the orthogonal sum of \(B\) on conditional means, \(bB\) on the \(Y\) coefficients, \(S\) on the normalized \(C_x\) coefficients \(\sqrt{\mu_x}\mathbb E_x(C_x G)\), and the diagonal multiplier \(e^{-\tau\lambda(o_j)}\) on the normalized \(Z_{j,0}\) coefficients. Use zero on the unused directions. The transition fixes 1, is self-adjoint positive semidefinite, and has exactly the desired full first cutoff. Indeed the extra conditional-mean and \(Y\) directions have bounds \(b/2\) and \(b^2/2\), respectively. The high and zero channels have norm at most \(e^{-\tau\lambda_2}\) for the second positive radial energy \(\lambda_2>\lambda_1\).

Entrywise positivity follows on dividing by the destination conditional probability times \(B_{xx'}\) on each allowed cell pair. The quotient is 1 plus the term \(b Y Y'\) and the high coefficient matrix evaluated on the high labels divided by \(\widehat B_{xx'}=\sqrt{\mu_x/\mu_{x'}} B_{xx'}\). These terms are bounded in absolute value by \(C b+C e^{-\tau\lambda_2}/(c_0 b)\), which is below \(1/2\) for all sufficiently large \(\tau\). Outside the mean support every channel vanishes. Number the same fixed \(M\) outcomes within each cell and place them at \(a(M(j-1)+z,k)\), \(0\le z<M\), a separated planar quadrant with bounded jumps. The model has one fixed positive spacing.

## 5. Checking the sixth observation

Map the unit to 1 and \(f\) to \(Y\). For even \(v\in E\) and odd \(o_j\) put
\[
          (Uv)(x)=\mu_x^{-1/2}\langle C_x,Q_xv\rangle,\qquad
          (Uo_j)(x)=\mathbf1_{\{x=(j,0)\}}\mu_{j,0}^{-1/2}Z_{j,0}.
\]
The outcomes are implicit. This is an isometry on the full radial space with \(PU=UK\). For the square, \(Y^2\) has mean 1 in each cell, no odd components, and normalized even coefficient vector \(l\). By (S3),
\[
                           P Y^2=U K f^2.
\]
For \(v\in E\) all even coefficients and the mean of \(Y Uv\) vanish by parity. Its \(Y\) coefficient at each cell is
\[
                          \mu_x^{-1}\langle l_x,Q_xv\rangle
                                 =\langle h,v\rangle .
\]
Its normalized \(Z\) coefficient in cell \((j,0)\) is \(\langle b_j,Q_{j,0}v\rangle=\langle A_j,v\rangle\). Consequently
\[
                        P M_Y Uv=U K M_f v
                              \qquad(v\in\mathcal R_2).          \tag{S7}
\]
The case of \(v=1\) is immediate and \(v=f\) is the square identity. The local equality of the \(Y\) coefficient is essential for (S7).

Each half of a six-letter word through its second propagated state lies in \(\mathcal R_2\). Use (S7) at its third multiplication and propagate either half toward the other. Pairing across the remaining positive central wait proves agreement. More explicitly each unpropagated triple differs from the designated image by a vector in \(\ker P\), so even a central wait of one suffices. The shorter orders follow by padding with the unit. The seventh-order words with seven \(f\)'s vanish on both sides by the common sign symmetry, which commutes with \(P\) by its channel description. Words including a unit reduce to shorter ones. Thus the plane comparison holds through seven. The lower bounds and hence the proof of SL are completed in [the pole argument](six_late_poles.md).
