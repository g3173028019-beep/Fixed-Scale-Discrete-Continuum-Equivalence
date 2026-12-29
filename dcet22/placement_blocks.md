# A sharp finite encoding and one universal critical carrier

## 1. Matching upper theorem

Use the normalization, the bounded-degree blocks \(G(S)\), and the one-ended graph of [PE](placement.md). Recall that \(a=N^{10}\), \(L=N^5\), \(\Delta=\Delta_n(S)\), the decoration edge length is \(u=\lceil\ell(N)^{b/(n-1)}\rceil\), and its unsubdivided side is \(k=\lfloor a/(4n\Delta u)\rfloor\).

**Theorem PEB.** For every \(n\ge2\), every \(b\ge0\) and every sufficiently large \(N\), the optimal integer jump of this block satisfies
\[
     J_n(G(S))\asymp_{n,b}
              \max\left\{1,\frac{J_n(S)}{\Delta_n(S)\ell(N)^{b/n}}\right\}.
                                                               \tag{PEB1}
\]
There is a single one-ended bounded-degree graph \(X_{n,b}\) with \(V_X(r)\asymp r^n/\ell(r)^b\) and
\[
 e(X_{n,b})=\begin{cases}
    n&\text{if } F_n(N)=O(\ell(N)^{b/n}),\\
    n+1&\text{otherwise}.
 \end{cases}                                                       \tag{PEB2}
\]
In particular this universal construction at \(b=n+1\) always admits the lower placement dimension by [PU3](../dcet21/power_uniform.md). It encodes every finite metric space up to a factor two in its distances. The algebra of the upper construction uses \(n\ge2\), so no analogous bandwidth assertion follows for the line.

## 2. Folding a subdivided grid

For each integer \(u\ge1\) and \(k\ge1\) the grid cube of original side \(k\) in dimension \(n\), with every edge replaced by a path of length \(u\), has a bounded-occupancy unit-jump map to an integer box of side at most \((k+1)\lceil u^{1/n}\rceil\). The occupation bound depends only on \(n\). At original grid vertices \(q\) use the positions \(l q\), \(l=\lceil u^{1/n}\rceil\le u\). Associate to \(q\) the disjoint integer cell \(l q+\{0,\ldots,l-1\}^n\).

For each original edge in a positive coordinate direction, starting at \(q\), use a walk of \(u-l\) steps inside the cell which returns to \(lq\), and then the straight path along that axis to the endpoint of length \(l\). For the returning walk take the first \(\lfloor(u-l)/2\rfloor\) edges of a path visiting all \(l^n\) points of the cell without repetition and starting at its zero corner. Such a path follows the one-dimensional order and then runs through successive coordinate layers alternately forward and backward by induction. Its length \(l^n-1\) suffices since \(l^n\ge u\). Reverse that initial segment and, if needed, insert one stationary step at the turnaround. These image coincidences are allowed before residue separation. At most \(n\) edges have any given starting cell, and each returning walk visits any address at most three times. Straight paths have uniformly bounded occupancy as well. Thus every input vertex is assigned, with bounded occupancy uniformly in \(u,k\).

## 3. Arbitrary wiring between the decorations

Choose an injective integer placement \(p\) of \(S\) with Lipschitz constant at most \(2J_n(S)\). In each coordinate replace the distinct coordinate values by their increasing integer ranks starting at zero. The new map is still injective, and coordinate distances do not increase, since the previous values were integers. Thus its Lipschitz constant is still at most \(2J_n(S)\). Its diameter is at most \(N\), so it is also \(2J_n(S)\)-Lipschitz for the truncated metric \(d'\), using \(J_n(S)\ge1\).

Choose a common cell length \(W=10(k+1)\lceil u^{1/n}\rceil\), enlarging to the next multiple of \(m=10N^2\) if needed. For \(N\) sufficiently large this gives
\[
                      W\asymp_{n,b}\frac{a}{\Delta\ell(N)^{b/n}},
                  \qquad m=o(L),\quad m=o(W) .
\]
Indeed \(W\gtrsim N^{10-1/n}/\ell(N)^{b/n}\) before enlargement. Give every unsubdivided vertex \(v\) of all the binary trees a distinct integer \(i_v\in\{0,\ldots,m-1\}\) and set
\[
                   y_v=W p(x)+i_v(1,\ldots,1)
\]
if \(v\) is in the tree at \(x\). Each such vertex now has a different residue from all others in **every** coordinate. Place the decoration at \(x\) by Section 2, translated to have its initial corner at \(y_{o_x}\). The decoration boxes are disjoint by the choice of \(W\) and injectivity of \(p\).

Call the unsubdivided tree edges and leaf-to-leaf connectors the links. If a link between original vertices \(v,w\) has prescribed path length \(s\), then
\[
          \|y_v-y_w\|_\infty\le C_{n,b} A s,\qquad
           A=\max\{1,J_n(S)/(\Delta\ell(N)^{b/n})\}.
\]
A tree edge has \(s=L\) and costs at most \(m\) in coordinate difference. A connector has \(s=\lceil a d'(x,x')\rceil\), so the bound follows from the estimate on \(W\). To realize all links simultaneously, orient them arbitrarily and draw the \(n\) successive axis segments in order from \(y_v\) to \(y_w\). Assign to each segment at least \(\lfloor s/n\rfloor\) steps, distributing the remainder so exactly \(s\) steps are used. Each assigned count \(t\) is at least \(s/(2n)\) for sufficiently large \(N\).

For a segment of integer length \(h\ge t\) use \(t\) steps along its integer points with equal spacing rounded down. This visits no address twice and has jumps at most \(\lceil h/t\rceil\). For \(h<t\), spend the first \(t-h\) steps going out along that same line, then back to the starting point, with one hold if the length is odd. Then use \(h\) unit steps to the endpoint. Each point on this segment walk is used at most four times. In both cases the jump is at most \(C'_{n,b}A\).

For any address \(z\) and segment direction \(i\), fix some coordinate \(j\ne i\). Every link whose \(i\)-segment visits \(z\) has its \(j\)-coordinate equal to \(z_j\) throughout that segment. This coordinate comes from one of its two endpoints. The residue determines a unique tree vertex. That vertex has uniformly bounded incident link count. Consequently the total multiplicity for all the wiring, including all direction changes and repeated walk positions, is bounded in terms of \(n\) alone. This argument applies also to returns along a segment and does not require disjointness from the decoration boxes. Combining the two gives a bounded-occupancy map with jumps \(O_{n,b}(A)\). Assigning distinct residues in uniformly bounded lattice blocks gives the claimed integer injection. Its diameter from the attaching vertex is \(O_{n,b}(A a N)\) by the diameter bound on the graph. The lower estimate is PE and unit separation.

## 4. A universal carrier

Use the universal rational-metric graph in PE Section 5, with each block attached at a ray address at least \(10N^{11}\) and at least twice the preceding address of the same class. The extra dyadic boxes have the explicit placement of Section 2 within \(O_n(s)\) of the attaching vertex. If (PE1) holds then \(A\) is uniformly bounded over all blocks by definition of \(F_n\). Place the ray along the first coordinate axis with a fixed integer stride \(H\) sufficiently large in terms of this bound. Translate each block to place its attaching vertex at the image of its ray address. At jump zero on an attaching edge, the two vertices have coincident images before the final residue separation. Each block lies in a ball of radius less than \(H/10\) times its attaching address. Hence the images of any two blocks from the same geometrically separated list are disjoint. Allowing both lists and the ray gives uniformly bounded occupancy. Residue separation proves the first case of (PEB2). Conversely, a finite jump bound in \(n\) dimensions implies (PE1) by restriction to the rational-metric blocks and ceiling approximation. Packing and [P](../dcet2/placement.md) prove the alternatives.

For a finite comparison of worst cases let \(\widehat F_{n,b}(N)\) be the supremum of the minimum jump in \(n\) dimensions over all the encoded blocks for \(2\le |S|\le N\), using any fixed finite substitute (for instance a single edge) below the finite construction threshold. Then
\[
        \widehat F_{n,b}(N)\asymp_{n,b}
            \max\left\{1,\sup_{2\le m\le N}
                       \frac{F_n(m)}{\ell(m)^{b/n}}\right\}.
\]
For the direction involving all sizes, the potentially larger normalization at \(m\) compared with a smaller represented size only decreases the quotient. The two suprema therefore agree up to the harmless fixed-size part. In particular no power can be saved on these blocks without saving it on the finite placement ratio. \(\square\)
