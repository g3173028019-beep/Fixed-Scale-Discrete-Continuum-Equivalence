# Forty-two observable values in five coordinates

Take the square four-torus with probability Haar measure and periods \(2\pi\). The band consists of the constant and the eight real coordinates
\[
              F=(\sqrt2\cos x_j,\sqrt2\sin x_j)_{j=1}^4.
\]
Count the distinct joint vectors of transported values, including the zero vector if present. A single value may occur at many sites.

**Theorem 6.** At any positive spacing, every all-order positive-gap realization needs at least **42 joint values**. This holds already for one step at any \(t>0\). There is \(t_*>0\) such that for every prescribed compact interval in \([t_*,\infty)\) the minimum is exactly **42**, attained in the minimum placement dimension **five**. The construction can use positive semidefinite reversible steps and full cutoffs. For a chosen comparison the entire set of 42 values is fixed across the interval. All finite words on this alphabet have positive probability at each listed step, and the same holds with mixed steps.

**Further consequence.** Among these 42-value realizations the stationary entropy rate of the actual mark sequence can be made arbitrarily small by allowing sufficiently late times. Every constructed support has topological entropy \(\log42\). The microscopic spacing stays fixed. A strictly positive lower bound at each fixed time follows from [Theorem 3](branching.md).

The [lower bound and its equality constraints](alphabet-lower-review.md) follow from the 41 independent quadratic frequencies and the nonzero failure of exact circle multiplication after compression. The sharp placement dimension uses [H9](../dcet22/hom_low.md). We prove the matching alphabet bound by changing the conditional law in [the signed-frame construction F](../dcet2/lead_frame.md).

## 1. A positive torus cubature with 41 nodes

We require probabilities on 41 points of the four-torus which integrate every frequency \(\|k\|_1\le3\) exactly and allow arbitrary interpolation at the points with frequencies \(\|k\|_1\le2\). The two spaces have dimensions 129 and 41. A positive cubature of degree three alone need not have the interpolation property.

Start with the equal-weight points \(x_j=2\pi j g/41\), \(g=(1,4,11,17)\), \(0\le j<41\). Let \(B_s\) collect integer \(k\) of norm at most three with \(k\cdot g=s\bmod41\). The only vector in \(B_0\) is zero. For relative weight derivatives \(w_j\) and angular velocities \(u_j\in\mathbb R^4\), write
\[
          V_s=\frac1{41}\sum_j e^{2\pi i sj/41}\,(w_j,i u_j).
\]
The differential of the moment map, including normalization, is \((1,k)\cdot V_s\) at \(k\in B_s\). Within each block the rows \((1,k)\) are independent. These are small integer rank checks given in [check_design.py](check_design.py). The Fourier transform is invertible and real velocities correspond to conjugating the weight and negative-conjugating the last four entries when sending \(s\) to \(-s\). The target moments have the corresponding ordinary conjugate symmetry. The real differential is onto, by complexification or by symmetrizing a solution. Thus every real tangent vector in the kernel integrates to a smooth curve of exact cubatures near the initial rule, with all weights still positive.

At degree two the missing residues are \(9,14,27,32\). Four pairs of columns coincide at residues \(7,13,28,34\), each pair in increasing lexicographic order having difference in frequencies \((0,1,-1,-2)\). All remaining columns are independent of these and one another after retaining one per residue. Choose the kernel tangent
\[
         V_1=(0,0,1,0,0),\qquad V_{16}=(-2,-2,-1,5,0)
\]
and their real partners, with all other modes zero. Checking \((1,k)\cdot V_s=0\) in the four active blocks takes only the entries in those blocks. In the unweighted evaluation matrix replace the second column of each pair by its difference from the first. Project its derivative at residue \(s\) to a missing residue \(h\). The entry is \((0,0,1,-1,-2)\cdot V_{s-h}\). With the orders just given the map from kernel to cokernel is
\[
              \begin{pmatrix}
               0&0&0&6\\
               0&-1&0&0\\
               0&0&1&0\\
               -6&0&0&0
              \end{pmatrix},\qquad \det=-36 .
\]
The other 37 columns form an invertible block onto their original range. Expanding along the four vanishing columns gives a nonzero leading determinant of order four along the exact curve. Any sufficiently small nonzero parameter therefore gives the desired rule. Fix it once. Write \(U\) for the vector \(F\) on its nodes and \(\mathbb E_*\) for expectation with these weights. The notation \(U\) in this section denotes a random vector.

## 2. The conditional moment problem

Use any five-coordinate signed witness from F. It exists by H9 and the necessity part of F, choosing a list of rank greater than five. The construction in F §§3–5 reduces the remaining work to a uniformly bounded family of finite conditional moment problems, one per cell. Each needs eight centered orthonormal observations \(Y\) and a bounded number \(h\) of centered orthonormal auxiliaries \(Z\), mutually orthogonal to the observations. The required third moments are
\[
  \mathbb E Y_pY_iY_j=0,\qquad
  \mathbb E Y_pY_i Z=M_{pi}\in\mathbb R^h,\qquad
  \mathbb E Y_p ZZ^{\mathsf T}=D_p\in{\rm Sym}_h .                 \tag{14}
\]
All right sides are uniformly bounded. The last matrices here are the cell matrices \(D'_p\) in F. No third moment involving only auxiliary variables is used.

For each coordinate pair \(I_j=\{2j-1,2j\}\) we can and do impose
\[
                         \sum_{p\in I_j}M_{pp}=0.                 \tag{15}
\]
Here is why this extra step is legitimate. In F, \(z_{pi}\) is the high component of \(f_pf_i\), so \(\sum_{p\in I_j}z_{pp}=0\). Before forming the slots replace \(C_{pp}\) by \(C_{pp}-\tfrac12\sum_{i\in I_j}C_{ii}\) in each pair. All bounds are preserved up to constants. The same projection fixes the three identities used in the final assembly,
\[
 C_{pi}Qv=\alpha\langle z_{pi},v\rangle,\qquad
 Q^* C_{pi}^*\alpha=z_{pi},\qquad S'_u C_{pi}^*\alpha=Q T_H^u z_{pi}.
\]
The intermediate formula for \(C_{pi}^*\alpha\) in F5 was used to establish these identities before projection. The slot amplitudes \(a_{xy}\) are common to the indices. Hence \(M_{pi,y}=C_{pi}(x,y)/a_{xy}\) now obeys (15).

The degree-two restrictions of \(1,U_i,U_pU_i\) have precisely the four relations \(\sum_{p\in I_j}U_p^2=2\) apart from symmetry. This follows by dimension and interpolation. Therefore there is a vector-valued function \(b(U)\) on the 41 nodes with
\[
     \mathbb E_* b=0,\qquad \mathbb E_* U_i b=0,\qquad
                       \mathbb E_* U_pU_i b=M_{pi}.
\]
Indeed (15) gives a well-defined linear functional on the restriction space, which is the whole weighted space of functions on the nodes. Its representing function is bounded uniformly in the cells, since the node rule is fixed and \(h\) is bounded.

Choose \(B\) common to all cells so that \(B I+\sum_p U_p D_p\succeq I\) on the nodes. Choose any sufficiently large \(R>1\), common to all cells. Give \(Y\) mass \(1-R^{-2}\) at zero, and otherwise set \(Y=R U\) using the node law. Given a shell node, prescribe
\[
      \mathbb E[Z\mid U]=b(U),\qquad
      \mathbb E[ZZ^{\mathsf T}\mid U]=R\left(B I+\sum_p U_pD_p\right).
\]
Given zero set the mean to zero and the second moment to \((1-B/R)I/(1-R^{-2})\). For large \(R\) all conditional covariance matrices are positive semidefinite by the uniform bound on \(b\). Realize them with boundedly many equally probable outcomes by adding the covariance square root times an independent vector of fair signs to the prescribed mean. All bounds are uniform in the cells for fixed \(R\).

The angular rule has mean zero, covariance \(I\), and zero cubic tensor. These identities give the required low moments and orthogonality. In (14) the two shell factors \(R\) cancel the shell probability \(R^{-2}\) for \(YYZ\). For \(YZZ\) the factors are one from \(Y\) and one from the second moment. This yields exactly \(M_{pi}\) and \(D_p\). The unconditional second moment of \(Z\) is \((B/R)I+(1-B/R)I=I\). This solves the conditional problem with the same 42 observations at every cell.

## 3. Exact comparison and entropy

Insert these laws in [F §5](../dcet2/lead_frame.md). In symmetric coordinates before squaring, after dividing out the square roots of conditional masses, each entry over cells \(x,z\) is
\[
 (B_u)_{xz}\left(1+\sum_i b_i^u Y_i(x,\omega)Y_i(z,\omega')\right)
          + Z(x,\omega)^{\mathsf T}(S''_u)_{xz} Z(z,\omega').
\]
For clarity the matrix \(B_u\) and eigenvalues \(b_i\) here are those of F. Their notation is independent of the scalar \(B\) and vector function \(b\) above. The two corrections relative to \(B_u\) tend to zero uniformly for fixed \(R\) by F6–F7 and the spectral gap above the band. In particular all pairs within one cell communicate for large \(u\), since \(B_u\) has positive diagonal. The full step after squaring retains these transitions. F gives the exact Gram actions, upper cutoff, and a bounded jump cap on every compact interval of sufficiently late times. The auxiliary outcomes occupy distinct sites by a bounded enlargement in the same five coordinates. The moments (14) verify every required low and high action. Mixed words follow by iteration.

Every word occurs by staying in one cell, so the observed support is the full 42-shift. If \(\nu_*\) is the node law and \(p=R^{-2}\), the stationary mark entropy rate satisfies
\[
               H_{\rm bin}(p)\le h(Y)\le H_{\rm bin}(p)+p H(\nu_*).
\]
Indeed \(P|Y_j^{\rm complex}|^2=1\) in each complex coordinate, hence the shell indicators are independent Bernoulli variables. The upper bound is the one-time entropy. Thus \(h(Y)\sim p\log(1/p)\) as \(R\to\infty\), with a late-time threshold allowed to depend on \(R\). In the first-disagreement metric \(q^k\) the support dimension stays \(\log42/|\log q|\) while the typical dimension tends to zero. With the complete cutoff the law is ergodic, so the latter dimension is \(h(Y)/|\log q|\). This contrast occurs among exact realizations in the minimum dimension. The price of rare large marks includes a change in admissible time, as \(\rho<p\) is necessary for this shell family.
