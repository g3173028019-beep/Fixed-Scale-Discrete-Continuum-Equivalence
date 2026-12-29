# FSph. Stochastic completion with no quantitative bound on the number of high slots

## 1. A dimension-independent conversion

Through five observations use the signed high-channel construction of [CL §§6–7](../dcet21/cubic_law.md), including its conditional large-mark law at the chosen finite preliminary list. The auxiliary low cutoff is \(R\). In the estimate there for stochasticity, the sup norm of the whole conditional vector can cost a positive power of the number of high coordinates. [CE5](../dcet21/cubic_early.md) bypassed that cost for arbitrarily many diagonal private slots by summing the heat trace. Here we bypass it for **arbitrary** small high operators joining neighboring cells. No trace or absolute row-sum condition on the high matrices is required.

**Theorem FSph.** Keep the hypotheses of CL §7 except that the maximum number of high slots in one cell may be any finite number \(N_R\), with no restriction on its growth as \(R\) varies. Assume:

* There is a fixed finite list of high steps \(S_a\) in symmetric counting coordinates, connecting cells on a fixed bounded-degree graph, with \(\|S_a\|\le e^{-cR}\). The graph has a reversible mean step as in CL, with fixed lower bound on every allowed symmetric counting entry, all loops present, and a strict absolute complementary norm bound below the chosen band cutoffs.
* The high multipliers \(D_p(x)\) have operator norms bounded independently of \(R\), and the prescribed low-high coefficients after division by \(\sqrt{\pi_x}\) have operator norm at most the small constant in CL §6. There are only polynomially many low labels and primary coordinates. Primary coordinates, if used, are treated exactly as there.
* The signed isometry, its pair columns and its multiplier identities satisfy the same Gram and propagation tests. In particular the high step must take the prescribed pair column to the required propagated high vector. Exact equality of the unpropagated pair column with its isometric image is unnecessary.

Then every conclusion about positivity, complete cutoffs and the comparison through five in CL §7 holds in the same placement dimension. At each fixed large cutoff the number of outcomes and the final jump bound may depend on \(N_R\). The steps must only commute on the measured subspace. Even for globally commuting signed steps, commutation on the new hidden complement is not asserted.

The proof uses an auxiliary spherical distribution and then replaces it by one finite conditional law. The resulting atoms have positive probabilities. Neither an approximation of the infinite record nor a limit of lattice spacings occurs.

## 2. An exact finite coupling for rectangular contractions

For a positive integer \(d\), use the uniform probability on the sphere in \(\mathbb R^d\) of radius \(\sqrt d\). The linear coordinate functions have zero mean and covariance identity. Both signs are used with equal probability at \(d=1\).

**Lemma FSph1.** For any finite list of dimensions there are finite centered, identity-covariance random vectors \(\xi_d\) of those dimensions with \(\|\xi_d\|\le2\sqrt d\). For any two dimensions \(m,n\) on this list and any real matrix \(T:\mathbb R^n\to\mathbb R^m\) satisfying
\[
                    \|T\|\le \tfrac12\sqrt{\min(m,n)/\max(m,n)},
\]
one can couple their laws by a density \(k_T\ge1/4\) with
\[
      \mathbb E[\xi_m\mid \xi_n]=T\xi_n,\qquad
      \mathbb E[\xi_n\mid \xi_m]=T^*\xi_m .
\]
The two equations also hold conditional on the full finite outcome on each side. The reverse density is the transpose, and for symmetric \(T\) at equal dimensions the density can be symmetric. The same finite marginal laws work for **all** matrices in these balls.

**Proof.** First \(m\le n\) and \(P\) is an orthogonal coordinate projection onto \(\mathbb R^m\) following any orthogonal change of axes. Draw \(X\) uniform on the larger sphere. With probability \(|PX|/\sqrt n\) put \(Y=\sqrt m\,PX/|PX|\), otherwise take an independent uniform point of the smaller sphere. Rotational invariance gives the smaller uniform marginal and
\[
            \mathbb E[Y\mid X]=\sqrt{m/n}\,P X,\qquad
            \mathbb E[X\mid Y]=\sqrt{m/n}\,P^*Y .
\]
For the second equation the independent part has zero vector integral by the \(X\mapsto-X\) symmetry, and the successful conditional choice contributes only in the direction \(P^*Y\), by independence of the projected direction, its norm and the kernel direction. Its coefficient is determined by covariance and the first equation. This includes \(m=1\) by sign symmetry. Every rectangular contraction is a convex combination of such matrices \(P\) by taking the singular value decomposition and replacing each singular value by a random sign with that mean. Mixtures and reversal prove the continuous assertion. Use half independent coupling for slack, so all target matrices within the stated smaller ball have continuous joint laws dominating half the product law.

Partition each sphere into finitely many positive-mass pieces of diameter at most \(\delta\), ignoring null sets. At each outcome use the conditional mean of its sphere point, multiplied by the inverse square root of the covariance of these conditional means. The covariance tends to the identity as \(\delta\to0\). Thus \(\xi_d\) is centered, whitened and differs from the sphere coordinate by \(o(1)\) uniformly on the pieces, for each fixed finite dimension list. Aggregate any continuous coupling to these partitions. Its density is at least \(1/2\). The two desired conditional regressions have errors \(o(1)\) in sup norm, uniformly over the target matrices. This follows from the two exact continuous equations by further conditioning, since the change of each random vector is uniformly small even under conditioning on a rare cell.

Here are the exact corrections. Regard the aggregate law as a kernel from the second finite space to the first, with operator \(A\). Let the coordinate column isometries on the two spaces be \(X,Y\). Choose the orientation so that the requirements are \(AY=XT,\ A^* X=YT^*\). Put \(E=XT-AY,\ F=YT^*-A^*X\). Then \(X^*E=F^*Y\), and both corrections have centered columns. Add
\[
                         E Y^*+X F^*-X(X^*E)Y^* .
\]
This has the required actions \(E,F\), preserves both marginals, and its density has sup norm \(o(1)\) for fixed dimensions by the uniform error bound just proved. Choose the partitions small enough that this is below \(1/4\) for all pairs. For a symmetric target take the average with the transpose. This is exact at the chosen finite partition. \(\square\)


## 3. Conditional expansion and the common flag

At a secondary cell write \(\omega\) for the original low outcome of common law \(\nu\), and write the CL high conditional vectors as
\[
               C_x(\omega,z)=F_x(\omega)+A_x(\omega) z_x .
\]
Here \(z_x\) is a centered vector of covariance identity, independent of \(\omega\), still to be chosen. Its dimension can be padded to any common finite size. In CL the map \(A_x(\omega)\) has the block factors \(\sqrt{w_{p,\pm}(\omega)}E_{p,\pm}(x)^{1/2}\). Thus it takes only \(2m+1\) matrix values as a function of \(\omega\), regardless of the size of the low cubature. Their operator norms are polynomial in \(R\), independently of \(N_R\). Also
\[
   \sup_{x,\omega}\|F_x(\omega)\|\le C R^C,\qquad
   \sup_x\dim\operatorname{span}\{F_x(\omega):\omega\}
                                                        \le C R^C .
\]
Indeed \(F_x\) is the image of a polynomial-size vector of bounded functions under a uniformly bounded rectangular map. At a primary cell take \(C_x=F_x\) the original polynomial-size primary vector and \(A_x=0\), including its existing primary noises in the common \(\omega\)-law. All required cubic, orthogonality and core-kernel identities from CL use only the stated covariance, means and independence on these new noises. The matrices \(K_a\) on the low outcomes annihilate \(F_x\) as functions of \(\omega\), for every cell \(x\). In particular the conditional labels \(C_x\) are still annihilated by \(K_a\) acting independently of the new noise.

At each address \(x\), form a flag of subspaces of the noise coordinates. The first contains all
\[
               A_x(\omega)^* (S_a)_{xy} F_y(\omega')
                         \quad(y\sim x,\ a,\omega,\omega').
\]
Include the diagonal in the adjacency convention. Its dimension is bounded polynomially in \(R\), independently of \(N_R\). The family of matrices
\[
                        A_x(\omega)^* (S_a)_{xy} A_y(\omega')
\]
has at most a fixed number \(L\) of choices meeting each address, counting its adjoints and neighbors. Use a common first block of size \(D_0=\lceil C R^C\rceil\) large enough at every site. If the initial noise dimension is smaller we pad it. At each subsequent stage include the preceding flag space and the images of all its neighbors' preceding flag spaces by the displayed matrices. Enlarge the new increment by unused directions to dimension \(D_j=b^j D_0\), for one fixed \(b\ge 2L+4\). Pad the ambient noise dimension at the outset to exactly \(\sum_{j=0}^J D_j\) for some finite \(J\) covering its requirement. Then
\[
                           L\sum_{i<j}D_i\le D_j .
\]
Thus each requested enlargement is possible, all sites can use the same dimensions, and the last flag fills the padded coordinate space. All the displayed neighbor maps are block tridiagonal in these flags by including their adjoints. No symmetry within an individual off-diagonal block is required.

Use independent finite vectors from FSph1 on the successive orthogonal increments, and regard \(z_x\) as their combined vector in the chosen basis at \(x\). All sites have the same finite product law in these coordinates. The flag can vary across addresses while the law on the outcome labels stays fixed.

## 4. Completing the kernels

Let \(B\) be the cell step and \(\widehat B\) its symmetric counting matrix. At allowed cell pairs write the target kernel after division by \(B(x,y)\) and by the destination conditional probability. Temporarily omit the time subscript. It is
\[
 K(\omega,\omega')+
 \widehat B_{xy}^{-1}
   \big(F_x(\omega)+A_x(\omega) z_x\big)^*
       S_{xy}\big(F_y(\omega')+A_y(\omega') z_y\big).             \tag{FSph1}
\]
The terms other than the bilinear noise term differ from the low density by at most \(C R^C e^{-cR}\). For the two linear terms use the first block of the flag and \(\|z_{x,0}\|\le2\sqrt{D_0}\). This is the only place the full Euclidean norm of a noise vector occurs. By CL, \(K(\omega,\omega')\ge R^{-C}\) uniformly for large \(R\). Retain the constant and linear corrections exactly.

Consider a fixed time, cell pair and pair of original outcomes. Put
\[
                     T=\widehat B_{xy}^{-1} A_x^* S_{xy} A_y .
\]
This is tridiagonal in the noise blocks, and each block norm is bounded by \(C R^C e^{-cR}\). Split into three matchings by the difference of block indices. Within each matching let the coupled matrix on the edge \((i,j)\) be \(T_{ij}/\eta\), \(\eta=e^{-c R/2}\), with \(c\) decreased first if necessary. It has norm at most \(1/(2\sqrt b)\) at sufficiently large \(R\). On each such edge take the coupling of FSph1, taking independent products over different edges and the independent marginal on unmatched coordinates. This gives a bistochastic joint density \(k\) with exact conditional first moments on every block in that matching. In this usage bistochastic refers to the prescribed finite marginal laws. The associated conditional expectation operator has norm at most one.

Replace the bilinear term in (FSph1) by the sum over matchings of \(\eta(k-1)\). The resulting density is bounded below by \(R^{-C}-C R^C e^{-cR}-3\eta>0\). The difference from the target (FSph1) annihilates every constant and every linear function of the new noises separately for each fixed \(\omega,\omega'\), on both sides. Indeed this is just the two regression equations and the covariance normalization. Its norm on the remaining noise functions for each fixed pair is at most \(3\eta\), since the formerly bilinear term has rank only in the linear coordinates. Enforce transpose symmetry by using the transposed choices on reversed pairs and symmetrizing the whole correction on self-pairs. After multiplication back by the cell kernel the norm on the orthogonal complement of constants and linear noises is still at most \(3\eta\), by taking the fiber norms and using the product of the cell Markov contraction and the averaging projection on \(\omega\).

Thus the modified step preserves the entire action of the original linear formula on all functions affine in the noise variables with arbitrary conditional coefficients in \((x,\omega)\). The extra component has norm below the cutoff and annihilates that space. All prescribed labels, all reached isometry columns, and every product of observed labels belong to this affine space. The compressed middle multiplier, all propagated pairs, row sums, detailed balance and the complete cutoffs follow as in CL. The final adjoint products retain a common positive floor at the fixed choice of the large cutoff because there are only finitely many outcomes with fixed positive masses per cell and the density has a uniform lower bound. The finite conditional refinement preserves the lattice dimension. This proves FSph. \(\square\)

## 5. Variant for the original positive effects

The same argument works in the ordinary FE conditional law when the tuple of local high compressions is represented in a fixed finite alphabet slightly inside the allowed convex set, as in [CE6](../dcet21/cubic_regular.md). The noise matrices in FE consist of at most a fixed number of \(H_l(x)^{1/2}\) multiplied by scalar factors \(\sqrt{W_l(\omega)}\). In Section 3 take the individual matrix products and first-block images before these bounded scalar combinations. Their count is again uniformly bounded. The base heat density is bounded below by a fixed positive number. The rest of the proof is identical.

This construction does not guarantee commutation on the added nonlinear conditional functions. For a continuum of steps the argument needs an additional common finite-dimensional span bound on the local block matrices to construct the same growing flag. No assertion for an unrestricted continuum in this variant is needed here.
