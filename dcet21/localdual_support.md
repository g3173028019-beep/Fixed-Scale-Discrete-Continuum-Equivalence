# All larger scalar placement dimensions without extra states

## 1. Fixed unitary data

In the scalar version of [UD1](../dcet2/duality.md) and [UD2](../dcet2/duality_dimension.md), one keeps the entire Hilbert space, its unit vector, commuting multiplication operators and the full Laplacian with domain. Tensoring with a new unobserved factor would change the equivalence. We instead change the orthonormal basis on the very same space. This proves an analogue of [PR](../dcet2/placement_realizations.md) and [PL](../dcet2/placement_lift.md) without adding a single state.

For a scalar presentation take the joint graph \(X\), joining two distinct indices if some specified matrix has a nonzero entry there. It is connected because the root is cyclic under the coordinate multiplications. It is infinite in positive smooth dimension. Allow any connected countable bounded-degree joint graph before imposing a Euclidean placement. All finite-support vectors belong to the domains and are preserved as a set by the action in the sense that each image has finite support. At each placement the sites must have prescribed positive separation and all the operators have a common finite jump bound. Write
\[
           V_X(t)=\sup_x|B_X(x,t)|,\qquad
           \rho(X)=\limsup_{t\to\infty}\frac{\log V_X(t)}{\log t}
\]
and \(e(X)\) for the least positive placement dimension, possibly infinite. The argument works for any collection of self-adjoint matrices with these properties on an infinite space and a specified scalar root. It requires freedom of unitary conjugation fixing the root. Entrywise nonnegativity is not imposed.

**Theorem LS.** If the least scalar placement dimension of the full operator system is a finite integer \(m\), then the finite intrinsic placement dimensions of its scalar presentations are exactly
\[
                            \{m,m+1,\ldots\}.                         \tag{LS1}
\]
A connected bounded-degree presentation of infinite placement dimension exists as well. Write \(\rho_*=\inf_X\rho(X)\) for the infimum over all presentations with bounded-degree support. For each finite \(\sigma>\rho_*\), the exact attainable pairs \((\rho(X),e(X))\) with first entry \(\sigma\) are
\[
 \begin{cases}
  (\sigma,\lceil\sigma\rceil),&\sigma\notin\mathbb Z,\\
  (\sigma,\sigma),\quad(\sigma,\sigma+1),&\sigma\in\mathbb Z .
 \end{cases}                                                        \tag{LS2}
\]
At a finite attained integer endpoint \(\rho_*=k\) the value \(e=k+1\) always occurs. The value \(e=k\) occurs exactly if \(m=k\). At an attained nonintegral endpoint only the ceiling occurs. No positive exponent below \(\rho_*\) is possible. In the smooth case \(q(x)\le \rho_*\) by the anchored word count of UD2. In particular if \(m=q(x)\) is attained, the entire pair spectrum from \(\rho=q(x)\) upward is decided.

In fact one may start from a given \(X\) with finite exponent \(\rho\) and realize all the stated pairs strictly above \(\rho\), and \((\rho,\rho+1)\) at integral \(\rho\), by a finite number of layers of disjoint two-state rotations. The layers may each have countably many pairs. They use no additional Hilbert space. The new matrix coefficients of the Laplacian need not obey a bound on their growth with radius.

## 2. Adding edges by local rotations

**Lemma LS3.** On the same vertex set let \(X'\) be any graph obtained by adding edges of uniformly bounded degree to \(X\), leaving all root incidences unchanged. There is a unitary fixing the root such that the joint graph of the conjugated operators contains \(X\) and has distances comparable, by bounded multiplicative constants, to those in \(X'\).

**Proof.** Greedily color the added edges by finitely many colors, so each color is a matching. For each color rotate all its pairs independently and take the product of these layers in a fixed order. Both the unitary and its inverse have uniformly finite row and column sizes, with propagation at most the number of layers in \(X'\), and map the finite-support domain onto itself. Conjugate also the self-adjoint domains, preserving any core property. All new edges have bounded length in \(X'\).

For every old edge \(x\sim z\) fix a witnessing operator. The corresponding conjugated entry is a trigonometric polynomial of finitely many angles and is nonzero when they vanish. For each new edge \(x,y\), choose a former neighbor \(z\) of \(x\). It is different from \(y\). The conjugated entry at \(y,z\) for that same old witness of \(x,z\) is not identically zero. Rotate only \(x,y\) and its sine coefficient is nonzero. Choose the angles so all these countably many entries are nonzero simultaneously. Each nonvanishing condition is dense open in the compact product of circles, so Baire suffices. This proves preservation of the old edges and a path of length at most two for each new one. \(\square\)

Omitting finitely many desired edges incident to the root also works up to a constant, since the old connected graph joins their finitely many endpoints. In particular, if \(X\) admits a Lipschitz map to a connected bounded-degree graph \(H\) with bounded point multiplicities and coarsely dense image, an equivalent scalar presentation quasi-isometric to \(H\) exists. Join all pairs whose images are within \(2C+1\) for a coarse density bound \(C\). Degrees are bounded, and following nearest image points along each geodesic in \(H\) proves quasi-isometry. Apply LS3. Both the upper uniform exponent and least separated placement dimension are preserved by quasi-isometries of bounded-degree graphs, by lifting placements and splitting uniformly bounded fibers using fixed residues.

## 3. An augmentation at any larger real exponent

Let \(X\) be infinite with \(1\le\rho=\rho(X)<\infty\). Take a pointed local limit \((Y,y)\) along a sequence of distinct vertices tending to infinity. This requires only diagonal extraction of isomorphism types of finite rooted balls, by the common degree bound. For each radius infinitely many vertices of \(X\) have the limit ball at this radius. Put
\[
       b(t)=|B_Y(y,t)|,\qquad
       \delta=\limsup_{t\to\infty}\frac{\log b(t)}{\log t}.
\]
We have \(1\le\delta\le\rho\). Indeed \(Y\) has vertices at every positive distance from the root, and \(b(t)\le V_X(t)\). Choose increasing integers \(R_j\to\infty\) with \(R_j\ge3\), \(b(R_j)=R_j^{\delta+o(1)}\). They can grow arbitrarily fast. For each \(j\) take a finite balanced rooted binary tree on \(M_j\ge2\) vertices, with
\[
                         M_j=R_j^{\sigma-\delta+o(1)}                \tag{LS3}
\]
for a fixed \(\sigma\ge\rho\). Height is at most \(C\log(2M_j)\).

Each vertex of the \(j\)-th tree corresponds to a marked pair \((u,v)\) in \(X\). Choose an increasing sequence of integers \(T_j\) with \(T_j\ge \max(2^{j+M_j},10R_j)\). Take distinct centers \(u\) with balls of radius \(10T_j\) equal to the limit ball there. Require that all different centers from trees \(j,j'\), including \(j=j'\), have mutual distance in the old graph greater than \(20\max(T_j,T_{j'})\). Also stay that far from the root with the corresponding index. Induct over the finite choices in each successive tree. Infinitely many candidates and finiteness of every excluded ball suffice. Take \(v\) at old distance exactly \(R_j\) from its own \(u\). For each parent and child add one edge from the parent's \(v\) to the child's \(u\). Denote the resulting graph by \(X'\). The added degree is at most two.

The original radius-\(R_j\) balls of all these \(M_j\) centers are disjoint and fit in a single \(X'\)-ball of radius at most
\[
                           r_j=C R_j\log(2M_j)
\]
by following the tree and traversing each marked pair along an old geodesic. Therefore
\[
                         V_{X'}(r_j)\ge M_j b(R_j).                \tag{LS4}
\]
This yields exponent at least \(\sigma\).

**Upper count.** Consider an arbitrary \(X'\)-ball of radius \(t\ge 2\). Every vertex there is in an old \(t\)-ball around the starting vertex or some endpoint of a used added edge, by looking at the last new edge of a path. For \(T_j\le t\) there are at most \(C\log^2(2+t)\) marked pairs over all those trees by the choice of \(T_j\). Even allowing all their \(t\)-balls costs at most \(C\log^2(2+t)V_X(t)\).

For \(T_j>t\) at most one such tree can contribute a used edge, and if it does no other tree can. Indeed two used edges can be connected by a path of length at most \(2t\) through the center. To change trees there would have to be an old segment between marked pairs of different trees. On leaving the high tree such a segment is longer than \(2t\). The same separation prevents moving between different marked pairs of that high tree by old paths alone. If \(2t<R_j\), even the two ends of one pair cannot be crossed on old segments. In this case all used added edges are contained in one star with at most two edges, since the parent and child ends at a given marked pair are distinct. This costs at most \(C V_X(t)\). If \(R_j\le2t\), either end of each contributing pair has its \(t\)-ball inside the old \(3t\)-ball at the center \(u\), with count \(b(3t)\). Altogether
\[
    V_{X'}(t)\le C\log^2(2+t)V_X(t)
                 +C\sup_{j:R_j\le2t<T_j\cdot 2} M_j b(3t),          \tag{LS5}
\]
with an empty supremum zero. Since \(M_j\le C_\epsilon R_j^{\sigma-\delta+\epsilon}\) and \(b(3t)\le C_\epsilon t^{\delta+\epsilon}\), this bounds the upper exponent by \(\sigma\).

## 4. Controlling the critical integer

For a noninteger \(\sigma>\rho\) take \(M_j=\lceil R_j^{\sigma-\delta}\rceil+2\) and use the placement theorem [P](../dcet2/placement.md) on the resulting graph. That theorem also fixes \(e\) for any attained nonintegral endpoint.

For an integer \(\sigma=k\ge\rho\) use
\[
 M_j=\max\left\{2,\left\lceil
            \frac{R_j^k\log^{k+2}R_j}{b(R_j)}\right\rceil\right\}.
\]
This satisfies (LS3). By (LS4), \(V_{X'}(r_j)/r_j^k\to\infty\), since \(\log(2M_j)=O(\log R_j)\). Hence \(e(X')=k+1\) by packing and P. This includes the case \(k=\delta=\rho\).

For the other choice at an integer \(k>\rho\), fix \(B>2k+2\). Take
\[
         M_j=\left\lfloor\inf_{t\ge R_j/2}
                         \frac{t^k}{\log^B(2+t)b(3t)}\right\rfloor .
\]
The infimum is at least \(R_j^{k-\delta-o(1)}\), by bounding \(b(3t)\le C_\epsilon t^{\delta+\epsilon}\) and the logarithm by a small power. Evaluation at \(R_j\) gives the upper bound \(R_j^{k-\delta+o(1)}\). Discard initial choices if needed so \(M_j\ge 2\). Thus (LS3) holds. This time (LS5) is \(O(t^k/\log^B(2+t))\), using \(\rho<k\) also in its first term. The logarithmic form of P yields \(e(X')=k\). All exponent and dimensional conclusions pass to the actual joint graph by LS3.

## 5. Proof of LS and consequences

Take an initial presentation with exponent strictly below any given \(\sigma>\rho_*\), and use Sections 3–4. At an attained integer endpoint \(k\), begin with that presentation to obtain \(k+1\). The lower value occurs exactly if the minimum scalar placement dimension is \(k\), since every placement in dimension \(k\) has exponent at most \(k\). Conversely all restrictions follow from P. This proves (LS2).

An optimal scalar presentation with dimension \(m\) has \(\rho\le m\). For any integer \(k>m\), choose \(\sigma=k-1/2\) and apply the construction. This proves (LS1). To obtain infinite exponent, superpose a bounded-degree infinite binary tree on the same countably many vertices and use LS3, omitting the finitely many new root incidences if needed. This proves LS.

In particular, every fixed smooth embedding of a closed flat torus by angular characters containing a lattice basis has scalar minimum \(d\), by the Fourier basis and the \(d\)-coordinate lower bound of UD2. Even when every generator and the Laplacian must have bounded jumps, that very same marked full operator system admits joint graphs of uniform exponent \(d\) requiring \(d\) or \(d+1\) coordinates, and every pair in (LS2) above \(d\). The same conclusions hold whenever the embedding and metric attain \(n=q\) by another scalar basis. Nothing here changes the spectral resolution, adds states or gives the heat operators themselves bounded propagation.
