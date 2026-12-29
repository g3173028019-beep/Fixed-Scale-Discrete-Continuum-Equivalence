# A point-separating four-dimensional band on a bounded-degree countable graph

This is the main constructive extension of [C5](dimension_count_tree.md). It matches the first **complete** heat band of a square four-torus, and every stationary tensor in that band at distinct observation instants. The retained functions separate all continuum points. Their positive-gap half words reach the entire continuum \(L^2\) space. The graph has fixed nonzero spacing and bounded jump radius. Its volume growth is exponential, in agreement with the exclusion of a uniformly four-dimensional growth bound in [C6](dimension_count_flat.md).

**Theorem C7.** Fix \(R>0\), set \(\eta=(3/4)^{64}\), and take \(\tau=64 R^2\log(4/3)\). On the square four-torus with each circle of radius \(R\) the complete band of heat multipliers at least \(\eta\) consists of the unit and four first sine-cosine pairs. There is a countably infinite connected graph of maximum elementary degree at most 1404 with a reversible positive semidefinite transition \(P\) such that

* its entire band of multipliers at least \(\eta\) is the same nine-dimensional invariant Hilbert space up to a unital isometry,
* all stationary words on that band with strictly positive integer gaps agree, for every length and all arguments,
* each jump has graph length at most \(256a\), where the elementary edge length \(a>0\) is arbitrary,
* the transition is noncompact and has infinite-dimensional kernel.

An additional static fourth moment separates the two systems. The elementary graph, all conditional probabilities and the transition are specified below using the cluster motion of C5. No point-to-point identification is supplied. The finite set of actual discrete observation values cannot be the point evaluations of the continuum phases.

## 1. A full circle, including both signs of every frequency

Use the clusters \((h,j)\), masses \(\pi(h,j)\), types \(p_j\), supports \(S_n\) of masses \(s_n\), averages \(E_n\), and motions \(B,B_n\) of [C5, Sections 1–2](dimension_count_tree.md). They depend only on the fixed number \(d=1/256\) and the tree rule there. Recall \(S_1\) is the whole cluster set, \(S_n\) for \(n\ge2\) has types \(n-1,n\), and their successive marked interactions occur only at type \(n\). In each such intersection the fraction of mass seen by the respective conditional averages is \(p_n/s_n\) and \(p_n/s_{n+1}\). Replace only the conditional spaces and their labels as follows.

In type \(j\), let the following three independent random variables give \(2\cdot11\cdot2=44\) sites with the indicated positive conditional masses:

* \(D\in\{0,1\}\) with \(\Pr(D=1)=1/1024\),
* \(z\) uniform on the eleventh roots of unity,
* \(\sigma\in\{-1,1\}\) with \(\mathbb E\sigma=C_j/32\), where
\[
            C_j=\frac{\sqrt{s_js_{j+1}}}{p_j},\qquad
            C_1=\sqrt{\frac{1+d}{1-d}},\qquad
            C_{j\ge2}=\frac{1+d}{\sqrt d}<17 .
\]
Write \(Y=A_1=32Dz\) on every cluster. At type 1 put \(A_2=32Dz^2\sigma\). At type \(j\ge2\) put \(A_j=32Dz^3,\ A_{j+1}=32Dz^4\sigma\). At every type use \(A_{-n}=\overline{A_n}\) for the active indices. Thus the active nonconstant labels are those with support \(S_{|n|}\). Put \(A_0=1\).

The labels at a cluster are orthonormal in its complex \(L^2\). Indeed all their powers of \(z\) are distinct modulo 11 and every nonconstant label has squared norm \(32^2\mathbb E D=1\). The matrix of conditional multiplication by \(Y\) has only the following nonzero entries, with the arrow denoting input and output:
\[
       -1\longrightarrow 0,\quad 0\longrightarrow1
                      \quad\text{of weight }1,
       \qquad
       j\longrightarrow j+1,\quad -(j+1)\longrightarrow -j
                      \quad\text{of weight }C_j.
 \tag{1}
\]
The allowed residues in type 1 are \(0,\pm1,\pm2\). In other types they are \(0,\pm1,\pm3,\pm4\). Multiplying by \(z\) increases the residue by one, giving exactly the four indicated entries. The two nontrivial weights are \(32^3\mathbb E(D\sigma)=C_j\). For \(\overline Y\) the arrows reverse.

For each label let \(F_n=\mathbb E(\overline{A_n}F\mid\text{cluster})\) on its support. Use the operator
\[
                P_\circ F=B F_0+
                 \sum_{n\in\mathbb Z\setminus\{0\}}
                     \eta^{n^2} A_n B_{|n|} F_n .
 \tag{2}
\]
Only active terms are used. Conjugate labels pair into real kernel entries. In a matrix entry divided by the conditional destination mass the total correction to \(B\) has magnitude at most
\[
     2\cdot 1024\left(100\eta+2^{65}
                   \frac{\eta^4}{1-\eta^5}\right)B(x,y)
                  <0.0021 B(x,y)
\]
by (4) of C5. In particular positivity survives the two signs. The operator fixes constants and is self-adjoint positive semidefinite by the orthogonal coefficient decomposition. From the same bounds as in C5 the only multipliers at least \(\eta\) occur on \(1,Y,\overline Y\), with \(1,\eta,\eta\). Its complement has norm strictly below \(\eta\). The infinite-rank projection at level \(|n|=2\) gives an infinite multiplicity at \(\eta^4\), and the conditional orthogonal remainders give infinite nullity.

## 2. Multiplication and propagation

For the continuum circle write \(e_n(x)=e^{inx}\) for all \(n\in\mathbb Z\), \(K_\circ e_n=\eta^{n^2}e_n\). Define the isometry
\[
       U_\circ e_0=1,\qquad
       U_\circ e_n=s_{|n|}^{-1/2}\mathbf 1_{S_{|n|}} A_n\quad(n\ne0).
\]
Orthogonality and normalization follow from the conditional labels and support masses. Every coefficient is constant on its own support, so \(P_\circ U_\circ=U_\circ K_\circ\). For the two adjacent nonzero labels of magnitudes \(j,j+1\), applying the output average after (1) gives the respective coefficients
\[
      s_j^{-1/2} C_j\,p_j/s_{j+1}=s_{j+1}^{-1/2},\qquad
      s_{j+1}^{-1/2} C_j\,p_j/s_j=s_j^{-1/2}.
\]
For the output of magnitude one the rightmost \(E_1\) of \(B_1\) takes that average, and all remaining factors fix the resulting constant. The two arrows involving zero already have the correct constant coefficients. Therefore on the entire circle space
\[
       P_\circ M_Y U_\circ=U_\circ K_\circ M_{e_1},
          \qquad
       P_\circ M_{\overline Y} U_\circ=U_\circ K_\circ M_{e_{-1}} .
 \tag{3}
\]
These identities are exact before taking any stationary inner products.

## 3. Four independent factors

Take the product probability of four copies of the sites, and \(P=P_\circ^{\otimes4}\), \(U=U_\circ^{\otimes4}\). The space of sites is countable. Tensoring (3) with the ordinary intertwining on the other factors gives \(PM_{f'}U=UKM_f\) for every member of the specified torus band, where \(e_{\pm e_j}\) corresponds to \(Y_j,\overline{Y_j}\), respectively. The identification preserves conjugation, hence restricts to real spaces. The complement of the nine displayed modes has norm bounded by the larger of \(\eta^2\) and the one-factor complementary norm, strictly below \(\eta\). Thus this is the **whole** retained band. Every positive wait annihilates the multiplication defect by (3), giving all the stated correlations by successive propagation and the isometric final pairing. The continuum coordinate phases separate points and their products generate every character. In fact every character can be reached up to a nonzero scalar using successive multiplications by signed first phases with one heat step after each.

For the corresponding real first-mode basis \(c_j=\sqrt2\cos x_j,\ s_j=\sqrt2\sin x_j\), the continuum identity \((c_j^2+s_j^2)/2=1\) becomes the random variable \(|Y_j|^2=1024D_j\) on the chain. Its second moment is 1024 rather than 1. The fourth tensor therefore disagrees as required by [H2](countable_boundary.md). The observation at any one instant in the positive-gap protocol is a single linear band factor.

## 4. Geometry and scale

Use the elementary cluster graph of C5. It has at most seven other cluster neighbors and each cluster now has 44 sites. Connect sites in a common cluster or in neighboring clusters. Its degree is at most \(43+44\cdot7=351\). On four copies take the Cartesian product graph with edge length \(a>0\). The maximum degree is at most 1404, and every product transition travels at most \(4\cdot64\) elementary edges. The observed step can update all four factors at once. This bound on elementary graph degree is distinct from the larger but still uniform finite row-support bound on \(P\). The graph is connected, and the transition has all the elementary moves in its support by the strict positivity comparison with \(B\) and the holding probabilities in each factor.

For an optional ambient placement use the hyperbolic-plane construction in C5, now assigning at most \(44\cdot4=176\) sites to one projected head. Replace the horizontal offsets there by \((i-87.5)v_h/400\), \(0\le i\le175\), and the hyperbolic radius by \(H=a/(2\operatorname{arsinh}(1/800))\). The same calculation gives separation at least \(a\) and single-factor jump length at most \(H(128(\log2+1/2)+1/2)\). Four copies in the Riemannian product of four hyperbolic planes preserve separation, and at most double the one-factor jump bound in the product distance. The ambient dimension here is eight, with non-Euclidean geometry. It is a placement, not a unique microscopic dimension.

The shortest retained wavelength \(2\pi R\) can exceed any prescribed multiple of the graph jump bound by a single finite choice of \(R\) at fixed \(a\), with \(\tau/R^2=64\log(4/3)\). The time ratio is fixed and the rates in (2) are deliberately matched to the cosine and sine heat multipliers. No claim of a freely prescribed dimensionless time or a universal microscopic law is made. \(\square\)

The [finite verification](dimension_count_checks.py) checks the modular character differences, conditional multiplication entries and normalization transfers of the full circle at representative types, including the special first type. It also checks the inherited rational mass, cutoff and entrywise positivity estimates. The proof of the infinite spectral and word assertions is analytic and uses no finite tree truncation.
