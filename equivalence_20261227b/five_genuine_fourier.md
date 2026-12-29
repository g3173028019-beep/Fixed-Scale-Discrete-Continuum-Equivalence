# A large fifth-order Jacobian in horizontal Fourier directions

This is the reference calculation for [GE](five_genuine_entropy.md). We use a fixed positive heat time \(\tau\), a torus with coordinates \((x,y)\in\mathbb T^m\times\mathbb T^1\) of period \(2\pi\), and \(m=d-1\ge3\). The calculation is performed in the subspace even under \(x\mapsto-x\) and \(y\mapsto-y\) separately. The first positive eigenvalue is simple there. The entropy note explains the continuation to metrics without these symmetries.

## 1. Reference metric and frequency parameters

Start with cometric \(\operatorname{diag}(G,1)\), where \(G\) is a fixed real symmetric algebraic matrix with \(G>10I\) and all its upper triangular entries linearly independent together with 1 over the rationals. For example add to \(16I\) a sufficiently small rational multiple of a symmetric matrix whose upper triangular entries are distinct powers \(z,\ldots,z^{m(m+1)/2}\), with \(z=2^{1/(1+m(m+1)/2)}\). The indicated independence follows by Eisenstein's criterion. Write \(\Lambda(k)=k^{\mathsf T}G k\). The energies \(\Lambda(k)+n^2\), \(n\ge0\), are distinct except for \(k\) and \(-k\). In fact equality forces equal rank-one matrices \(kk^{\mathsf T}\) and equal \(n^2\). Also the values \((Gk)_1\) for distinct \(k\) are distinct. For indices of size at most a fixed power of \(K_0\), all nonzero differences just mentioned are bounded below by \(K_0^{-C}\). Clear a common fixed denominator and use the nonzero integer norm in the fixed number field. All other conjugates grow at most polynomially. Constants may change with this fixed power, the metric and the dimension.

Use a symmetric matrix \(B\) with only \(B_{22}=1,\ B_{33}=-(G^{-1})_{22}/(G^{-1})_{33}\) nonzero. Then \(Be_1=0\) and \(\operatorname{tr}(G^{-1}B)=0\). For a large integer \(K_0\), choose all integer \(k\) with
\[
          K_0\le k_2<2K_0,\qquad
                   0\le k_j\le c_0 K_0\quad(j\ne2)
\]
where \(c_0>0\) is fixed small enough that \(k^{\mathsf T}B l\ge K_0^2/2\) for all selected \(k,l\). Denote the set by \(I\), of cardinality \(N\asymp K_0^m\). The output coordinates are the \(n=N(N+1)/2\) unordered pairs \(k,l\in I\), including the diagonal.

Let \(g_k(x)=\sqrt2\cos(k\cdot x)\) for nonzero \(k\), \(f_0(y)=\sqrt2\cos y\), and use probability measure. Fix
\[
 \begin{split}
      H_0(x)&=\sum_{k\in I}g_k(x),\qquad
      D_0(x)=\sum_{a=1}^{2N+3}2\cos(q_a x_1),\\
      q_a&=aK_0^{m+4},\qquad
      V_{a,h}(x)=2\cos((q_a e_1+h)\cdot x),
                         \quad h\in I+I .
 \end{split}                                                     \tag{F1}
\]
There are \(O(N^2)\) test directions since the sum set lies in a box of comparable size. In one direction put \(V=V_{a,h}\). For real or sufficiently small complex parameters use the cometric
\[
   \operatorname{diag}\big(M(\delta D_0+v V f_0),\,1+\alpha H_0\big),
    \qquad
   M(z)=e^{z B G^{-1}/2}G e^{zG^{-1}B/2}.                       \tag{F2}
\]
Thus \(M'(0)=B,\ M''(0)=BG^{-1}B\), and its determinant is constant. At \(\alpha=0\) the volume is flat, \(f_0\) remains exactly the first nonconstant eigenfunction in our symmetry space, and every pure \(y\) mode remains an eigenfunction. The \(\alpha\) variation does not involve \(y\), so the first variation of the positive Laplacian applied to any pure \(y\) mode of degree \(j\) is \(j^2 H_0\) times that mode. At \(v=0\) the derivative in each \(v\) direction is a linear vector field on cometrics. Extend \(V f_0 B G^{-1}/2\) by zero on the last coordinate, call it \(R\), and use \(g^{-1}\mapsto Rg^{-1}+g^{-1}R^{\mathsf T}\). These vector fields and the fields used in the two base parameters have at most polynomial size in \(K_0\) in any fixed finite smooth norm.

## 2. Temporal filters

Let \(L\) denote the positive Laplacian and \(T=e^{-\tau L}\). Take the distinct reference energies
\[
      \mathscr E=\{\Lambda(k)+j^2:\ |k|\le C_0 K_0,\ 0\le j\le3\}
\]
with \(C_0\) a large constant accommodating all sums and differences of at most five selected horizontal indices. There are \(O(N)\) energies. Write \(t_E=e^{-\tau E}\). For \(k\in I\) form a polynomial \(p_k(t)\) without constant term, which equals 1 at \(t_{\Lambda(k)}\), vanishes at the other listed multipliers and has first two derivatives zero at all listed multipliers. Explicitly take
\[
      l_k(t)=\frac{t}{t_{\Lambda(k)}}
          \prod_{E\ne\Lambda(k)}\frac{t-t_E}{t_{\Lambda(k)}-t_E},
      \qquad
      p_k=l_k^3\cdot \operatorname{Taylor}_{2,t_{\Lambda(k)}}(l_k^{-3}).
\]
The product ranges over the other distinct listed energies. The degree is \(O(N)\) and the absolute coefficient sum is at most \(\exp(C K_0^{m+2})\). Indeed the multiplier gaps are at least \(e^{-C K_0^2} K_0^{-C}\) by Section 1 and the mean value theorem. The coefficient bound follows by multiplication of the factors and differentiation of the degree-two reciprocal Taylor polynomial at a point where \(l_k=1\).

For a nearby metric write \(f\) for its real normalized first mode in the even space and
\[
                F_{kl}=\langle p_k(T)f^2,\, f p_l(T)f^2\rangle .
\]
The \(\alpha=0\) values of both filtered states vanish for all \(\delta,v\) near zero because \(f_0^2=1+\cos 2y\). Hence the powers of \(\alpha\) in \(F_{kl}\) start at two. At \(\alpha=0\) denote the operator by \(L_z\) with \(z=\delta D_0+v V f_0\), and use \(T_z=e^{-\tau L_z}\). The derivative of the filtered state in \(\alpha\) is
\[
        p_k(T_z) w_z,\qquad
        w_z=-2 f_0 (L_z-1)^{-1}(H_0 f_0)
                          +4(L_z-4)^{-1}(H_0\cos 2y).          \tag{F3}
\]
The two inverses here are on functions of zero horizontal average at every \(y\). This subspace is invariant at \(\alpha=0\) by the divergence form and is uniformly above 4 by the large horizontal metric. Both right sides have zero horizontal average. The first term in (F3) is obtained by differentiating the eigenfunction equation, since the energy derivative is zero and the normalization derivative in the original function coordinates is zero by the zero mean of \(H_0\). For the second term, the pure second angular mode obeys \((L-4)\cos 2y=4\alpha H_0\cos 2y\) exactly. Factor \(p_k(e^{-\tau w})\) by \(w-4\) with a removable zero. Differentiating the resulting operator identity gives precisely the second term. The constant term in \(f_0^2\) is killed identically. Consequently
\[
             [\alpha^2]F_{kl}
               =\langle p_k(T_z)w_z,\ f_0 p_l(T_z)w_z\rangle       \tag{F4}
\]
with the original flat probability measure. No derivative of that measure survives since both states initially vanish.

For the coefficients of \(v\) and \(v\delta\) in (F4), we can replace \(p_k(T_z)\) by the simple eigenprojection \(E_k(z)\) continued from \(g_k(x)\), and similarly for \(l\), with error at most \(\exp(-c K_0^{2m+8})\). Here and below coefficients are taken at zero. To check this estimate expand to order at most one in each of \(\delta,v\). Every differentiated operator expression on a Fourier mode uses at most two horizontal shifts, from \(D_0\), from \(V\), or their product in the mixed derivative. Intermediate horizontal frequencies are either within \(C_0 K_0\) or of size at least \(K_0^{m+4}/2\), because the \(q_a\)'s have that spacing. At most one \(v\) occurs. In each filtered state the possible angular orders, including intermediate orders, are at most 3. Every frequency used has polynomial size in \(K_0\), as do the number and weights of the terms from differential operations and the two inverses in (F3).

More explicitly, the differentiated functional calculus in the reference Fourier basis uses divided differences to order at most two of the scalar multiplier at the traversed energies. This follows by differentiating a resolvent contour integral. The consecutive resolvents supply the factors \((z-E)^{-1}\) and the intervening differentiated Laplacians supply the Fourier matrix entries. For the heat polynomial use the sectorial contour of GE, and for \(E_k\) use a small isolated circle. On each path the result is the sum of residues, with derivatives at repeated energies. The sums here are finite at the stated orders since the input and shifts have finite Fourier support. For the difference of the two calculi all the low-energy residues vanish by the matching jets. At the high energies only the heat polynomial contributes. Its scalar value and first two energy derivatives are bounded by \(\exp(C K_0^{m+2}-c K_0^{2m+8})\) since there is no constant term. Distinct energy denominators cost only polynomial factors by the algebraic separation in Section 1. This proves the replacement estimate. Moreover the coefficient of \(v\) alone in (F4) vanishes **exactly**, even without replacing the filters. Its lone high horizontal shift cannot pair with the low support on the other side of the horizontal integral.

## 3. The poles which distinguish the two indices

For \(v=0\), the continued eigenfunctions in the selected projections are the normalized horizontal eigenfunctions \(u_k(\delta)\), with energies \(\lambda_k(\delta)\), of the positive horizontal divergence operator with cometric \(M(\delta D_0)\). They are independent of \(y\). Thus their middle \(f_0\) matrix entry vanishes. Differentiating this middle entry in \(v\) gives
\[
        \left(\frac1{\lambda_k-\lambda_l-1}
                       +\frac1{\lambda_l-\lambda_k-1}\right)
                      \langle u_k,B_V(\delta)u_l\rangle,       \tag{F5}
\]
where \(B_V(\delta)=-\partial_x\cdot(V M'(\delta D_0)\partial_x)\).
Indeed \(f_0 u_l\) is the eigenfunction of energy \(\lambda_l+1\) and the differentiated operator on \(u_k\) is \(f_0 B_V(\delta)u_k\). Both eigenfunction derivatives in the middle entry use the ordinary reduced resolvent formula. This includes \(k=l\). The scalar parenthesis is nonzero, with numerator 2 when written over \((\lambda_k-\lambda_l)^2-1\). At \(\delta=0\) the matrix entry on the right is zero by horizontal supports. Differentiating (F4) after projection replacement therefore requires in the mixed term only the derivative of that matrix entry, multiplied by the scalar in (F5) and the two unperturbed projection amplitudes. The latter are \(-2/\Lambda(k),-2/\Lambda(l)\), by (F3) and the horizontal constant-in-\(y\) part of \(f_0^2\).

Write \(q=q_a\), \(d_k=k^{\mathsf T}Bk\), \(h_k=(Gk)_1\). At \(\delta=0\) the derivative of the matrix entry is zero unless \(h=k+l\) in the notation of (F1). In the latter case it equals
\[
 \begin{split}
  R_{kl}(q)=&-k^{\mathsf T}BG^{-1}B l\\
             &+(k^{\mathsf T}B l)
                  \left(\frac{d_k}{q(qG_{11}+2h_k)}
                           +\frac{d_l}{q(qG_{11}+2h_l)}\right).
 \end{split}                                                     \tag{F6}
\]
To verify this, the direct derivative uses the product \(D_0 V\), whose only low mode is \(2\cos(h\cdot x)\). The derivative of the \(k\) eigenfunction in the background direction has terms at \(k\pm q_{a'}e_1\) with coefficients \(d_k/(\Lambda(k)-\Lambda(k\pm q_{a'}e_1))\), since \(Be_1=0\). In the coordinate convention \(g_{-k}=g_k\) these are exactly the two shifted cosine terms per \(a'\). Only the plus shift with \(a'=a\) can interact with \(l\) through \(V\) when \(h=k+l\). All difference possibilities are excluded by the second coordinate since \(h_2\ge2K_0\), while \(|k_2-l_2|<K_0\). The sum frequency contributes \(-k^{\mathsf T}Bl\) from the gradient pairing. The energy denominator is \(-q(qG_{11}+2h_k)\). Interchanging \(k,l\) supplies the other term. This proves (F6), including the signs and the diagonal case.

Fix a sum \(h\). Each frequency \(k\) belongs to just one unordered pair of this sum. Thus every pole \(-2h_k/G_{11}\) is used by exactly one row of (F6). The diagonal case doubles its residue. There are at most \(N\) distinct such poles, none equal to zero. Their absolute values and pairwise separations are bounded below by \(K_0^{-C}\), and their sizes are at most \(C K_0\).

To quantify the independence take any combination \(\sum_{k+l=h}c_{kl}R_{kl}(q)\), over unordered pairs. Multiply it by \(q\prod_k(qG_{11}+2h_k)\), with one factor for each participating index. The result is a polynomial of degree at most \(N+1\). Its values at the sample points \(q_a\) are bounded by \(\exp(CN\log K_0)\) times the maximum of the unmultiplied absolute samples. Polynomial interpolation from the first \(N+2\) of those points gives the same type of bound at every pole: the sample nodes are separated by at least 1 and all distances have polynomial upper bounds. At the pole of \(k\) only the term of its one pair survives. Its coefficient has magnitude at least \(\exp(-CN\log K_0)\), since \(d_k,k^{\mathsf T}Bl\) have positive polynomial lower bounds and all the other factors are bounded below by inverse polynomials. Hence every \(|c_{kl}|\) is at most \(\exp(CN\log K_0)\) times the maximum absolute sample. The scalar factors in (F5) and the two projection amplitudes also have inverse-polynomial lower bounds.

Different sums use disjoint direction sets. It follows that the full \(n\)-row matrix of coefficients \([\alpha^2\delta]\partial_v F_{kl}\), with the directions of (F1) as columns, has least row singular value at least \(\exp(-CN\log K_0)\), since the exponentially smaller replacement error in Section 2 remains negligible in operator norm. By Cauchy–Binet choose \(n\) columns whose absolute determinant is at least \(\exp(-C n N\log K_0)\), absorbing the number of minors since the number of available columns is \(O(n)\).

## 4. The reference coefficient

Use these chosen columns as vector fields in (E5) of GE. On the cometrics (F2) at \(v=0\), every entry of that Jacobian starts in order at least two in \(\alpha\), and its \(\alpha^2\) coefficient vanishes at \(\delta=0\) before differentiation in \(\delta\). For the determinant, therefore, the coefficient of \(\alpha^{2n}\delta^n\) is exactly the determinant found in Section 3. No other mixed terms contribute at this bidegree. In summary,
\[
            \left|[\alpha^{2n}\delta^n]\mathcal J\right|
                          \ge \exp(-C n N\log K_0).              \tag{F7}
\]
The same reasoning for the square gives the squared lower bound at bidegree \((4n,2n)\), if a single-valued sign-independent determinant is desired. This completes the reference estimate.
