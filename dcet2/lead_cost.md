# A dimension obstruction from differential operators on the observations

## 1. The observable algebra

Let \(F=(f_1,\ldots,f_m)\) be the centered smooth probes in the all-order heat protocol of [F](lead_frame.md). They need not separate points or have constant rank. Form the smallest unital real algebra \(\mathcal A\) of functions containing them and closed under
\[
             \Gamma(f,h)=\langle df,dh\rangle_g
                    =\tfrac12(fLh+hLf-L(fh)).
\]
Let \(q\) be the supremal number of algebraically independent elements of \(\mathcal A\). Let \(q_0\) denote the corresponding number from the original letters alone and \(d_0=\max_x\operatorname{rank}dF(x)\). Then \(q\ge q_0\ge d_0\). All are properties of the smooth observation law. To see this for \(q\), recover the heat generator \(L\) and the actual multiplication by each letter on the reached subspace. On its smooth part multiplication by every element of \(\mathcal A\) is determined inductively by
\[
                 M_{\Gamma(f,h)}=-\tfrac12[[L,M_f],M_h] .       \tag{C1}
\]
Indeed the reached space reduces \(L\), its smooth vectors are stable under every operation on the right, and the smooth product rule proves the identity there. Polynomial relations are tested on \(1\), using full support. The expressions require no given value of a probe at any microscopic site.

**Theorem C.** In the all-order protocol a common comparison in dimension \(n\) for a list of rational rank \(r>n\), or infinitely many times with a uniform jump cap, forces
\[
                                 n\ge q+1 .                      \tag{C2}
\]
More precisely, let \(w(k)\) be the dimension of the span of all vectors obtained from \(1\) by words of length at most \(k\) in \(L\) and \(M_{f_p}\). Then
\[
           \sum_{j\ge0} 2^{-jn} w(2^j)<\infty .                  \tag{C3}
\]
Every such vector has finite spectral support. This includes every polynomial in the observed functions and in their iterated gradient products. The dimension bound for an arbitrary single time remains \(n\ge q_0\) by [CG](../dimensions_20261227/curvature_growth.md). In particular at finite rank the general bound is
\[
                  n\ \ge\ \max\{q_0,\min(r,q+1)\}.              \tag{C4}
\]
The same \(q\) controls fully local operator duality in [UD2](duality_dimension.md) for embeddings, where the output structure and the resource being counted differ.

## 2. Proof

Use the evaluation rows \(h_x\) as in [S §2](lead_spectral.md). Each occupies at most \(K\) energies. Fix any listed positive step \(T=e^{-tL}\), and write \(E(S)\) for the span of rows at the vertices of \(S\). Then
\[
           1\in E(B_K(x)),\quad
           Lh_x,\ M_{f_p}h_x\in E(B_K(x)).
\]
In fact \(T^j h_x\) and \(M_{f_p}T^j h_x\) belong to \(E(B_j(x))\) for \(1\le j\le K\) by the adjoint row identities. The scalar functions of the occupied levels selecting the constant component, multiplying by the eigenvalue or taking value one are interpolated by combinations of those positive powers. All row vectors are smooth. It follows that \(E(B_{K(1+k)}(x))\) contains the same \(w(k)\)-dimensional space for every \(x\). This yields finite spectral support and (C3) by the nested defect proof of S4. The same argument gives (C3) with \(w\) replaced by the span dimension when arbitrary functions of \(L\) are allowed as single operations on these finite spectral supports.

For any \(l\le q\) choose \(l\) independent functions of \(\mathcal A\). By (C1) each of their multipliers has a fixed expression as a linear combination of words of length at most \(b\), for one \(b\) depending on this family. Their monomials through degree \(k\) on \(1\) therefore give \(w(bk)\ge\binom{k+l}{l}\), contradicting (C3) when \(l\ge n\). This proves (C2) and (C4).

## 3. Consequence for a latent smooth dimension

Suppose a finite tuple of elements of \(\mathcal A\) is immersive on a fully reached smooth representative \(Y\) of dimension \(e\). All the smooth competitors submerse onto it by [IC2](review_immersions.md), applied to the corresponding tuple. The smooth minimum is \(e\) and (C2) forces \(n\ge e+1\). For an immersive original tuple the all-order statements apply to the canonical base of [I](lead_immersions.md). A smooth enlargement by a high-energy factor preserves the exact record and leaves the bound unchanged.

The argument above does not require that a finite tuple from \(\mathcal A\) be immersive, or even that the smooth reached space be closed under arbitrary products. No converse to the dimension inequality is intended. A finite spectral expansion for every individual product is already a substantial independent requirement, and the uniform radius estimates are stronger still.
