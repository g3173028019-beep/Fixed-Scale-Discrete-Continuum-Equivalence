# Bounded degree, finite propagation and every positive-gap word

26 December 2026. This strengthens [the finite-level construction C4](dimension_count_chain.md) to a uniform degree bound. The geometry is a bounded enlargement of a binary tree. Its sites also admit a placement in the hyperbolic plane with a prescribed positive separation and bounded geodesic jumps. The construction leaves open the same question on a separated Euclidean set for this particular band. For a different family of smooth sources [C3](dimension_count.md) already excludes every such Euclidean realization.

**Theorem C5.** Use the smooth flat four-dimensional quotient and the complete two-dimensional observed band of C4. Set
\[
           L=64,\qquad \eta=(3/4)^L,\qquad
                         \tau=L R^2\log(4/3).
\]
There is a countably infinite, reversible, positive semidefinite stochastic operator \(P\) with uniformly bounded row support and a complete cutoff through \(\eta\) equal to \(\operatorname{span}\{1,Y\}\). With \(1\leftrightarrow1,\ \sqrt2\cos x\leftrightarrow Y\), the restricted transitions and **every** stationary word at strictly positive integer waits agree exactly. The transition is noncompact with infinitely many unobserved modes. Its support is contained in a ball of \(L\) edges in a fixed bounded-degree graph. The observed variable has three values and fourth moment 1024, so the equivalence fails at coincident times.

As in C4 the source has a four-dimensional ambient metric but only its even circle sector is reached by this band. Both the ratio \(\tau/R^2\) and the sequence of rates below are construction choices. The graph is specified by a countable pattern, probabilities and finite matrices. No site-to-manifold point map is used in any identity.

## 1. A bounded-degree system of clusters

Set
\[
        d=1/256,\qquad r=d/(1-d)=1/255 .
\]
Let \(h\) range over the empty word \(\varnothing\) and the finite binary words beginning with 0. A nonempty word has parent \(h^-\) obtained by deleting the last letter. Give these words positive masses \(v_h\), with
\[
      v_{h0}=r v_h,\qquad v_{h1}=d v_h\quad(h\ne\varnothing),
           \qquad v_0=r v_\varnothing .
\]
Normalize to total mass 1, possible because the mass before normalization is \(1+r/(1-r-d)\) for \(v_\varnothing=1\). A cluster is a pair \((h,j)\) with integer type \(j\ge1\) and mass
\[
                 \pi(h,j)=v_h p_j,\qquad p_j=(1-d)d^{j-1}.
\]
The vertices of the cluster tree are these pairs. In each fixed word connect consecutive types by a vertical edge. Also connect type-one vertices to their type-one parent in the word tree. The root is \((\varnothing,1)\). For every cluster the sum of masses of its children divided by its own mass is at most \(r+2d<1/64\).

We need one more partition into bounded sets. Call the type-one clusters heads. Assign every other cluster to a head as follows:
\[
  \begin{array}{ll}
    (h,2)\mapsto(h^-,1) &\text{using }\varnothing^-=\varnothing,\\
    (h,j)\mapsto(h0\,1^{j-3},1) & (j\ge3).
  \end{array}
 \tag{1}
\]
Each head together with its assigned clusters forms a set of size at most four. Call its conditional averaging projection \(E_1\). An important identity is that the head has conditional mass exactly \(1-d\) in every such set.

Indeed a nonempty target word \(u\) has at most three sources besides its head. Its two children at type 2 contribute a mass ratio \(d(r+d)\) relative to the head. The unique decomposition \(u=h0\,1^k\) at its last zero gives one more source of type \(k+3\), with relative mass \(d^{k+2}/(r d^k)=d(1-d)\). Their sum is \(d(1+r)=r\). The empty target receives types 2 at the empty word and at 0, giving the same ratio. Thus the head share is \(1/(1+r)=1-d\).

For \(n\ge2\), let \(S_n\) consist of the clusters of the two types \(n-1,n\). Let \(E_n\) be conditional averaging on the vertical pairs \(\{(h,n-1),(h,n)\}\) within \(S_n\), extended by zero off \(S_n\). Also set \(S_1\) equal to all clusters. Define
\[
              s_1=1,\qquad s_n=p_{n-1}+p_n\quad(n\ge2).
 \tag{2}
\]
Thus \(s_n\) is the mass of \(S_n\). For \(n\ge2\), consecutive supports \(S_n,S_{n+1}\) intersect exactly in the clusters of type \(n\). For \(n=1\) the intersection includes both types 1 and 2, and the conditional multiplication between these two channels is nonzero only at type 1. The \(E_n\)-average of the indicator of type \(n\) on \(S_n\) is \(p_n/s_n\). Its \(E_{n+1}\)-average on \(S_{n+1}\) is \(p_n/s_{n+1}\). This includes \(n=1\) by (1).

## 2. A positive motion with a controlled spectral gap

Define a reversible nearest-neighbor walk \(D_0\) on the cluster tree. Move to the parent with probability \(p=2/5\) at every nonroot cluster, move from a cluster to each child with probability \(p\) times the child-to-parent mass ratio, and use the remaining probability to hold. The root has no parent move. Write \(V F(x)=F(\operatorname{parent}(x))\) off the root and zero there. Then \(\|V\|\le1/8\) on \(L^2(\pi)\) by the child mass sum. With \(\Pi_o\) the projection onto the root coordinate,
\[
               D_0=I-p(I-V)^*(I-V)+p\Pi_o .
\]
This follows by expansion, since \(V^*V\) is multiplication by the child mass ratio sum. Thus \(D_0\ge(1-p(9/8)^2)I>0\). On the orthogonal complement of constants its norm is at most \(1-p(7/8)^2\): otherwise a vector of larger Rayleigh quotient and the constant span a two-dimensional subspace violating that bound everywhere, yet containing a vector vanishing at the root.

Put
\[
    D=\tfrac9{10}D_0+\tfrac1{10}E_1,\qquad
    B=D^L,\quad B_1=E_1D^{L-2}E_1,\qquad B_n=E_n\quad(n\ge2).
 \tag{3}
\]
These are self-adjoint positive semidefinite, and each \(B_n\) preserves constants on its own support. The norm of \(D\) on the orthogonal complement of constants is at most
\[
        \theta=\tfrac9{10}(1-p(7/8)^2)+\tfrac1{10}
                       =0.724375<3/4 .
\]
The following inequalities are **entrywise**. The holding probabilities of \(D\) exceed \(1/2\) by the bound \(r+2d<1/64\), and \(D\ge E_1/10\). Also \(D\ge E_n/4\) for \(n\ge2\), since it has down and up entries at least \(0.36\) and \(0.36d\) on the vertical pairs while the corresponding conditional probabilities are \(1/(1+d),d/(1+d)\). Consequently
\[
               B_1\le100 B,\qquad B_n\le2^{L+1}B\quad(n\ge2).
 \tag{4}
\]
For the first inequality compare the two outside steps of \(D^L\). For the second use the holding bound on \(L-1\) steps.

## 3. Only finitely many labels at a cluster

Use the same conditional probability at every cluster. Let \(Y=0,+32,-32\) with probabilities \(1023/1024,1/2048,1/2048\), and let \(\xi,\zeta\) be two independent symmetric signs independent of \(Y\). There are twelve sites per cluster, with individual mass equal to the cluster mass times this conditional probability. Put \(A_1=Y\) everywhere. For \(n\ge2\), the function \(A_n\) is present only on \(S_n\).

At a cluster of type \(j\), only the marked pair \(j,j+1\) has a nonzero entry under compressed multiplication by \(Y\) between nonconstant labels. The intended value is
\[
       C_j=\frac{\sqrt{s_j s_{j+1}}}{\sqrt2\,p_j},\qquad
       C_1=\frac1{\sqrt2}\sqrt{\frac{1+d}{1-d}},\qquad
       C_{j\ge2}=\frac{1+d}{\sqrt{2d}} .
 \tag{5}
\]
Both constants are less than 12. At type 1 set
\[
               A_2=C_1\frac{Y^2-1}{1023}
                        +\sqrt{1-C_1^2/1023}\,\xi.
\]
At type \(j\ge2\) set
\[
    A_j=32\mathbf 1_{\{Y\ne0\}}\xi,\qquad
    A_{j+1}=32\mathbf 1_{\{Y\ne0\}}
           \left((C_j/32)\operatorname{sign}(Y)\xi
                       +\sqrt{1-C_j^2/1024}\,\zeta\right).
\]
Together with 1 these active labels are orthonormal in each conditional space. Their centered multiplication entries are exactly
\[
      \mathbb E(Y A_n)=\delta_{n1},\qquad
      \mathbb E(Y A_n A_m)=C_j\mathbf 1_{\{\{n,m\}=\{j,j+1\}\}} .
 \tag{6}
\]
For type 1 use \(\mathbb E Y^2=1,\ \mathbb E Y^4=1024\) and symmetry. For the other types use the two centered orthogonal signs and symmetry of \(Y\). The absolute square of any active label is at most 2048 by Cauchy–Schwarz.

## 4. One transition and all strictly positive waits

For a function \(F\) on the sites of the clusters write \(F_0=\mathbb E(F\mid\text{cluster})\) and \(F_n=\mathbb E(A_n F\mid\text{cluster})\) on \(S_n\). Define
\[
       PF=B F_0+\sum_{n\ge1}\eta^{n^2} A_n B_n F_n
 \tag{7}
\]
with absent labels read as zero. There are at most three terms in the sum at any one site. This is an orthogonal sum of \(B\), the operators \(\eta^{n^2}B_n\) on their coefficient spaces and zero on the remaining subspace. It is self-adjoint, positive semidefinite and fixes constants.

For a transition from a site in cluster \(x\) to one in cluster \(y\), divide its matrix entry by the conditional mass of the destination site. Its difference from \(B(x,y)\) has modulus bounded, by (4) and (6), by
\[
       2048\left(100\eta+2^{L+1}\frac{\eta^4}{1-\eta^5}\right)B(x,y)
                        <0.0021 B(x,y).
\]
Here \((n+1)^2-n^2\ge5\) for \(n\ge2\), and the strict numerical inequality is rational. Thus \(P\) is stochastic with exactly the same allowed cluster pairs as \(B\).

On the orthogonal complement of the constant in the mean space the norm is at most \(\theta^L<\eta\). In the first coefficient space the constant gives the mode \(Y\) at \(\eta\), and all other multipliers are at most \(\eta\theta^{L-2}<\eta\). Every higher coefficient space has norm at most \(\eta^4\), with infinite multiplicity of \(\eta^4\) since there are infinitely many vertical pairs for \(E_2\). This proves the full cutoff and noncompactness. The local orthogonal remainders give an infinite-dimensional kernel.

Use the cosine basis of equation (1) in [C4](dimension_count_chain.md), setting
\[
            Ue_0=1,\qquad Ue_n=s_n^{-1/2}\mathbf 1_{S_n}A_n .
\]
The conditional orthogonality and the support masses prove isometry, and \(PU=UK\). For the upward component of \(PM_Y Ue_n\), before multiplying by its eigenvalue, the coefficient at \(n+1\) is
\[
        s_n^{-1/2} C_n\,p_n/s_{n+1}
                       =2^{-1/2}s_{n+1}^{-1/2}
\]
throughout \(S_{n+1}\). This uses the second averaging identity after (2). The reverse component from \(n+1\) to \(n\) has coefficient \(s_{n+1}^{-1/2} C_n p_n/s_n=2^{-1/2}s_n^{-1/2}\). For the reverse component into 1, the rightmost \(E_1\) of \(B_1\) already produces that constant and the other factors preserve it. The mean comes only from \(Y Ue_1\) and equals 1. Also \(Ue_1=Y\). These are exactly the cosine products of C4, so
\[
                        PM_Y U=UKM_f .
\]
Every strictly positive wait annihilates the multiplication defect. Propagate a word from the right, using this identity and \(PU=UK\), and take the final scalar product by isometry. This proves exact agreement at every length with strictly positive gaps.

## 5. Graph geometry at fixed positive spacing

The elementary cluster graph uses the tree edges in Section 1 and all edges within each averaging set (1). A cluster has at most four tree neighbors and at most three others in its averaging set. All edges of this graph occur positively in \(D\), and \(D\) has positive holding. Join all distinct sites within one cluster and every pair of sites of adjacent clusters. Giving these edges length \(a>0\) yields a graph of minimum spacing \(a\) and degree at most \(11+12\cdot7=95\). By (7) each transition travels at most \(La=64a\). A row has at most
\[
                 12\left(1+7\sum_{j=0}^{L-1}6^j\right)
\]
positive entries, independent of the site.

Project each cluster to its own head if it is a head and otherwise to its assigned head in (1). A fiber has at most 48 sites. An edge of the cluster graph changes the projected word by at most two word-tree edges. For the vertical edge from type 1 to 2 the projections are \(h,h^-\). For type 2 to 3 they are \(h^-,h0\), and for higher vertical steps the projected word gains one final 1. The other edges change the projection by at most one. Conversely each site is within one elementary edge of its projected head cluster, and the head edges realize the entire word tree. Thus graph balls grow exponentially, with an upper bound uniform over the center from the degree bound and a lower bound from the two forward choices at each nonempty head. This is a spatially local realization with bounded degree in a geometry different from a Euclidean lattice.

### A separated placement in the hyperbolic plane

Use the upper half-plane metric \(H^2(du^2+dv^2)/v^2\), \(H>0\). For the empty head use center \((1/2,2)\). To the other heads \(h=0b_1\cdots b_j\) assign the midpoint \(u_h\) of the dyadic interval of length \(2^{-j}\) encoded by the bits \(b_1,\ldots,b_j\), and height \(v_h=2^{-j}\). A parent and child center have hyperbolic distance at most \(H(\log 2+1/2)\) by a vertical segment followed by a horizontal segment. Every word has at most 48 sites assigned via the projection. Place them horizontally at its height, on distinct offsets \((i-23.5)v_h/100\) with \(0\le i\le47\) integral, using the corresponding height and center also at the empty word.

At the same height the horizontal separation is at least \(v_h/100\). At different heights the distance is at least \(H\log 2\) by the vertical part of the line element. The exact equal-height distance at horizontal difference \(b\) is \(2H\operatorname{arsinh}(|b|/(2v_h))\), obtained by integrating along the semicircle orthogonal to the boundary. To justify minimality, a real fractional linear transformation of positive determinant taking the endpoints of that semicircle on the real axis to \(0,\infty\) preserves the displayed metric by differentiation and sends the semicircle to a vertical geodesic. Thus
\[
      H=\frac{a}{2\operatorname{arsinh}(1/200)}
\]
gives separation at least \(a\). Every point is within \(H/4\) of its word center. Hence every transition has hyperbolic length at most
\[
              H\big(2 L(\log2+1/2)+1/2\big).
\]
This is one finite bound at fixed \(a\). The placement is a separated subset, with no assertion of covering the hyperbolic plane. The same placement is possible inside any higher-dimensional hyperbolic space containing a totally geodesic copy of the plane.

The source radius \(R\) can be prescribed independently of this placement, taking \(\tau=64R^2\log(4/3)\). Therefore a single fixed ratio of the retained wavelength \(2\pi R\) to the upper jump bound may be chosen as large as desired. There is no relation of isometry between the microscopic metric and the geometry of the observed values. In particular the three-valued probe exceeds the continuum range. The comparison concerns the complete low spectral action and the specified positive-gap words only. \(\square\)

### Verification

The [exact checks](dimension_count_checks.py) verify the rational positivity reserves of C4 and C5, the child and averaging mass identities, the two kinds of marked-pair Gram and multiplication matrices over exact radicals, and the corresponding adjacent transfer constants. The relative transition correction bounds are below \(0.05149\) in C4 and \(0.002067\) in C5. The infinite-dimensional spectral and word statements follow from the orthogonal decomposition and algebra above. A finite truncation of the tree would change its boundary probabilities and is not used as a surrogate.
