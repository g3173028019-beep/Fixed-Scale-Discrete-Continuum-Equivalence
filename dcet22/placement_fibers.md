# Optimal displacement on finite sectors and anchored fibers

## 1. Statement

Use minimum nonzero distance one throughout, with arbitrary infinite distances between components. Let \(X\) be a countable graph of uniform polynomial growth \(V_X(r)=O((1+r)^q)\), and let \(\xi:X\to A\) be any function. Assume
\[
           W_\xi(r):=\sup_{x,a}|B_X(x,r)\cap \xi^{-1}(a)|
                          \le C(1+r)^p,\qquad 0<p<k ,
                                                                   \tag{EF1}
\]
where \(k\ge1\) is an integer. No jump bound is required on \(\xi\).

**Theorem EF.** For any subset \(E\subset X\) with at most \(N\) members of each fiber there is \(J_E:E\to\mathbb Z^k\) with
\[
   (\xi,J_E)\text{ injective},\quad
   \|J_E(x)\|_\infty\le C' N^{1/k},\quad
   \|J_E(x)-J_E(y)\|_\infty\le C'_\gamma d_X(x,y)^\gamma
                                                                   \tag{EF2}
\]
for any prescribed \(p/k<\gamma<1\). The constants depend only on \(p,q,k,\gamma\) and the growth constants. A single choice of maps for each \(E\) can have a common bound of this kind for *every* such \(\gamma\), with a constant depending on \(\gamma\). A chosen root in \(E\) may be sent to zero by translation. In particular a ball of radius \(L\) fits at **the exact spatial scale \(L^{p/k}\)**, with constants independent of \(L\) and without any slowly varying loss in this radius. This order is sharp if one such fiber in the ball has size comparable to \(L^p\).

The distinction from [PF](../dcet2/placement.md) is that the radius exponent attains the packing threshold. The map may change with the sector. Within each sector the regularity exponent is larger than \(p/k\). Uniformly attaining that exponent on **all pairs** in general is impossible even for ordinary placement, by Section 4.

## 2. The finite-sector mechanism

Begin with the proof of PF, but start from the constant map **at the least dyadic radius \(R=2^s\ge N^{1/k}\)**. Here it matters that the density is controlled in each fiber separately. This radius works even if the total size is arbitrarily larger than \(N\). At target scale \(R=2^s\), decrease to \(R/2\) using source radius
\[
                   H_s=R^{k/p}/s^{8/p},\qquad \delta_s=s^{-2}.
\]
The uniform density cap \(A_s\ge1\) at scale \(R\) means at most \(A_s R^k\) points in any one fiber in any translate of a closed cube of side \(R\). Apply the random field of [P, Lemma P1](../dcet2/placement.md) at radius \(H_s\), using independent copies for each of the \(k\) coordinates. The deterministic slope of the displacement is
\[
                   O(R\log(2+H_s)/H_s)
                          =O\big(R^{1-k/p}s^{1+8/p}\big).
\]
The expectation at a target cube of side \((1+\delta_s)R/2\) is at most \(M=A_s(1+\delta_s)^k(R/2)^k\), by integration as in P. The conflict count in any one fiber is \(O(W_\xi(2H_s))=O(R^k/s^8)\), since each vertex uses only seeds within \(H_s\). Coloring and Hölder's inequality give a probability at most \(\exp(-c s^4)\) of exceeding \((1+\delta_s)M\). Use test cubes on the mesh \(\delta_s R/4\). There are at most \(O(A_s R^k)\) candidate vertices in the tested fiber. Each can share seeds with \(O((1+H_s)^q)\) vertices over all fibers. Each vertex contributes to at most \(O(\delta_s^{-k})\) tests in its own fiber. Thus the log dependency degree is \(O(s)\) for bounded \(A_s\). The symmetric local lemma gives a simultaneous choice for all these tests. Since every closed cube of side \(R/2\) fits inside a tested one, the new cap is \(A_s(1+\delta_s)^{k+1}\). The infinite product of these factors is finite, fixing the cap bound in advance.

Use a fixed sufficiently large bottom index. If the starting index is smaller, increase it to the bottom index. The floor and bounded residue coding within each fiber then give injectivity. The sum of all displacements at one vertex is at most twice the starting radius, proving the size assertion. At two vertices at distance \(D\ge1\) the sum is bounded by
\[
              C\sum_{s\ge1}\min\{2^s,\,
                      D\,2^{s(1-k/p)}s^{1+8/p}\}
                  \le C' D^{p/k}\log(2+D)^{(p+8)/k}.             \tag{EF3}
\]
Split the sum at the least dyadic radius above the right-hand scale without its prefactor. The second geometric bound with a polynomial weight follows by summing the ratio tail in the index. This proves the asserted simultaneous Hölder estimates. Apply the argument first to finite subsets with the ambient distance and then extract diagonally from the bounded integer boxes, which have size depending on \(N\) but not on the subset. This proves EF. \(\square\)

### A simpler variant

For only one prescribed \(\gamma>p/k\), keep the radius schedule in PF. The sum of all displacements is geometric in their **target** scales whatever the correlation radii. Consequently the same choice of initial level already gives (EF2) for that \(\gamma\). The schedule above is useful when \(\gamma\) is allowed to approach its infimum.

## 3. Application to polynomial spectral circuits

In [RM Section 3](route_mesh.md) and [RL](route_long.md), take \(\xi(F,v)=v\) in the polynomial group, and put \(p=p_*\), \(k>p\). Every history of length at most \(L\) and every reverse copy lies over a group sector of radius \(C L\) with \(O(L^p)\) states per velocity, by the finite-difference box bound. Use EF **separately in each window and with the same copy on its reversed histories**. The auxiliary boxes at different scales are disjoint by RM, and one common state placement can be used for all windows at a fixed scale. No jump estimate compares the maps chosen on distinct sectors. All the pairwise estimates within a sector hold uniformly, including the bound at the identity. Consequently the angular mesh length there can be chosen
\[
                       D=\lceil C_1 L^{p/k}\rceil .
\]
This is optimal for the sector containing a whole word ball of the state group, because the ball has cardinality \(\asymp L^{p+d}\) and at most \(O(L^d)\) velocities by [CPV](../dcet2/circuits_polyvolume.md). One velocity therefore has \(\gtrsim L^p\) states. This packing assertion is conditional on including the whole ball. A smaller subset of reachable histories may cost less.

The matched-grid permutation algorithm and the angular Walsh or Fourier layers in RM therefore use depth \(O(L^{p/k}M^{1/k}\log(2+M))\) for a window of \(M\) slots. For the separable Fourier algorithm the logarithm can also be removed, as detailed in [the layout refinement](placement_fourier.md). This controls the geometric and circuit costs. The heat suppression and reservoir inequalities in the cited theorems remain separate constraints.

## 4. Endpoint Hölder regularity fails on the whole space

For every real \(p>1\) and integer \(k>p\) there is a connected bounded-degree graph with \(V_X(r)\asymp r^p\) and a constant label \(\xi\) on which no injective map to \(\mathbb Z^k\) can have modulus \(o((r\log(2+r))^{p/k})\). This statement concerns one common modulus controlling all pairs at all sufficiently large distances.

Use the family of cubic expanders and subdivision construction of [PX](../dcet2/placement_examples.md) with \(m\) base vertices and
\[
            L=\left\lceil(m/(\log m)^p)^{1/(p-1)}\right\rceil .
\]
One may take a sequence of even \(m\)'s comparable to \(2^{(p-1)j}\) with consecutive ratios tending to \(2^{p-1}\). Put \(D=L\log m\). Then \(mL\asymp D^p\), \(D_{j+1}/D_j\to2\). The proof in PX uses only positive powers, and applies also to this real exponent. At \(r\le L\) every ball has size \(O(r)\), through \(cD\) it has size \(O(L\sqrt m)=O(L^p)\) for small fixed \(c\), and thereafter the total size \(O(D^p)\) suffices. Attach the blocks at heights \(\lceil D_j\rceil\) of a ray as in PX, giving the claimed uniform two-sided supremal growth.

For the asserted obstruction, assume an increasing modulus \(\omega\) controls the jumps between any two sites at distance \(\le r\). Original neighbors in a subdivided block have image distance at most \(\omega(L)\). Integrating the edge-expansion bound above and below a coordinate median gives a ball of radius \(C_k\omega(L)\) containing at least half the original vertices. Its enlargement by \(\omega(L)\) contains all the interiors of their incident subdivided edges. Consequently
\[
                       \omega(L)^k\gtrsim mL
                              \asymp (L\log L)^p .
\]
This proves the obstruction. The conclusion also follows for a putative asymptotic little-o bound on individual distances with uniformly bounded edge jumps, by taking the nondecreasing envelope. The example explains why (EF2) controls the **sector diameter** sharply even though no one global endpoint Hölder bound is generally available.



## 5. No logarithmic loss relative to a prescribed origin

One can strengthen the finite-sector result in (EF2) to a **single** global placement with the optimal radial exponent, while keeping the larger modulus on all pairs. This also upgrades the power-law case of [PA](../dcet2/placement_anchored.md) when anchoring to one common origin or when the labels have bounded cumulative low-height counts. Merely bounding the number of vertices in each translate of a height-sized seed cube is a different hypothesis.

Let \(m:X\to [1,\infty)\) have Lipschitz constant one, with
\[
         \#\{x:\xi(x)=a,\ m(x)\le T\}\le C T^p
                             \qquad (a\in A,\ T\ge1).             \tag{EF4}
\]
Then there is a single \(J:X\to\mathbb Z^k\) for which \((\xi,J)\) is injective, such that
\[
               \|J(x)\|_\infty\le C' m(x)^{p/k}                 \tag{EF5}
\]
and the modulus on all pairs is bounded as in (EF3). For \(m(x)=1+d(x,o)\) on a connected graph the assertion follows from (EF1), including \(J(o)=0\) after translation. In particular every connected graph of uniform ball growth \(O(r^p)\) with \(0<p<k\) admits an injective Lipschitz placement with this optimal root-ball upper exponent in dimension \(k\).

**Proof.** The needed refinement of the admission rule in PA is an inner exclusion region. Use the source radii and displacements of Section 2 for each finite set \(Y\), and let \(M_s=2^{sk/p}\). Use active sets \(D_s=\{x\in Y:m(x)\ge M_s\}\). At step \(s\to s-1\) displace by \(R_s U_s(x)\) on the old set \(D_s\), tapering linearly from one at \(M_s\) to zero at \(M_{s-1}\). Use zero below \(M_{s-1}\). Starting above the largest height, each new vertex of \(D_{s-1}\setminus D_s\) receives at most \(R_s\) displacement on admission. The taper contributes at most \(C R_s/M_s\) to the slope and so obeys (EF3).

The important change is to add the scalar height coordinate **within** the target first axis. More precisely, begin with the seed
\[
                    f(x)=B\,m(x)^{p/k} e_1
\]
for a large constant \(B\), and use the same nonnegative displacements. Before admission the first coordinate of every vertex is its seed value. Thus all vertices from one dyadic height shell \(D_{s-1}\setminus D_s\) remain at every later step in the fixed first-coordinate interval
\[
                   [B R_{s-1},(B+2)R_s].
\]
This observation alone does not make admissions entirely disjoint at consecutive scales. We therefore run the density test separately on the colors of the **height shells**. Use three colors \(s\bmod 3\), as an extra part of the label. All new vertices in the current shell have the same color. All old vertices of this color have height at least \(M_{s+2}\) and hence first coordinate at least \(B R_{s+2}\). No translate of a cube of side \(R_{s-1}\) contains both an old and a new vertex of that color. By (EF4) the whole arriving shell contains at most \(C R_s^k\) sites per original label. Therefore its new normalized density at radius \(R_{s-1}\) is at most \(2^k C\). In the cap recursion this gives
\[
            A_{s-1}\le
                         \max\{2^k C,\ (1+\delta_s)^{k+1}A_s\}.
\]
The choice for the old sets comes from the local lemma with the refined labels, whose within-fiber bounds only improve. The estimates for the slope and density are unchanged. Starting the cap at \(\max\{1,2^k C\}\) gives a bounded product, with no unsummable admission charge.

The seed obeys the better all-pair modulus \(B d(x,y)^{p/k}\) by concavity. At each point the sum of the displacement bounds is at most twice the largest moving radius, which is \(O(m(x)^{p/k})\). At the bottom level the excluded low vertices are bounded in number per original label by (EF4), and the three colors cost a factor three in occupancy. Apply residue coding separately within each original label and take the diagonal limit now using (EF5). This proves the claim. \(\square\)

The colored-shell argument also works for arbitrary vector-valued seed maps satisfying the two geometric conditions of bounded new-shell density and separation of nonconsecutive shells of the same color on each fiber. For example, any seed bounded by \(C m^{p/k}\) may be added to the first-axis seed by increasing \(B\), assuming it satisfies the desired pairwise modulus. The size bound on the new displacement is unchanged.
