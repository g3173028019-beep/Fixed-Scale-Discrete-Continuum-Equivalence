# Diluting additional edges in a graph of word histories

This is a conditional geometric result toward the sharp upper growth problem. The sharp spectral and floor bounds are in [GF](degree_growth_floor.md). The following lemma does not yet convert the probability construction of [D](degree.md) into a model with base arbitrarily close to \(p\).

## 1. A graph lemma

Let \(X\) be a countable vertex set with two edge sets. The first is a forest of rooted trees with at most \(p\ge2\) children per vertex. The second consists of additional edges of degree at most \(D\). For each \(L\ge2\) one can replace each vertex by a common finite path of copies so the new graph has uniform exponential growth base at most
\[
           p\exp\big(O_p(\log L/L)\big)
\]
and contracts onto the original graph by contracting those paths. The copies allow propagation along the entire first forest at every copy index. For each additional edge there is one pair of copies directly joined. The degree bound before contraction is independent of the number of additional edges meeting one original vertex.

**Proof.** Color the additional edges so that two distinct edges of one color have all their endpoints at forest distance at least \(L\) from each other, assigning infinite distance across components. This uses finitely many colors by greedy coloring, since each edge conflicts with at most \(2D\) times the largest radius-\(L\) forest ball size. Give each vertex copies indexed by an integer interval containing \(L,2L,\ldots,cL\) for the \(c\) colors. Join consecutive copies. A forest move can preserve the copy index or change it by one. Install each additional edge at the index \(iL\) of its color \(i\).

Project a shortest walk onto \(X\). Between any two consecutive additional moves the projected walk uses only forest moves or stays put. Two different additional edges of one color then cost at least \(L\) intervening steps by separation of their endpoints. Different colors cost at least \(L\) steps by the copy-index difference. A shortest walk cannot use a single additional edge twice consecutively in that list. If the intervening forest walk ends at the same endpoint where it started there is a removable loop, and if it ends at the other endpoint it returns to the previous vertex in the full graph even before the second traversal. Thus a shortest walk of length at most \(k\) has at most \(1+\lfloor k/L\rfloor\) additional moves.

For each segment of length \(t\) containing only forest and copy moves there are at most \(C_p p^t\) possible projected endpoints and at most \(2t+1\) possible copy indices. At a given full endpoint there is at most one additional edge. With \(j\) additional moves there are at most \(\binom{k+1}{j+1}\) lists of intervening lengths of total at most \(k-j\). The product of the factors \(2t+1\) over the \(j+1\) segments is at most \((1+2k/(j+1))^{j+1}\) by the arithmetic–geometric mean. Hence the number of possible endpoints is at most
\[
   p^k\sum_{0\le j\le1+\lfloor k/L\rfloor}
          \binom{k+1}{j+1}
          \left(C_p(1+2k/(j+1))\right)^{j+1}.
\]
The estimate \(\binom{n}{h}\le(en/h)^h\) gives the claimed uniform exponential bound, independently of the number of colors. Contracting each finite copy path and removing multiple edges recovers the original graph. \(\square\)

## 2. The unresolved operator requirement

The proposed use of the forest is that the \(p\) maps \(M_{f_i}K\), including the unit, generate one forward child each before any decomposition. Every auxiliary edge would be restricted to its assigned copy index. Merely duplicating an arbitrary reversible model along the paths does not work. A required term supported only on one additional edge generally occurs in the multiplier equations at every copy, and reversibility forces a transpose term. The signed path formula (D11) in [the sparse lemma](degree_sparse.md) does concentrate each transpose term at one designated copy, but this by itself does not concentrate the simultaneous full requirements or align all their subsequent residuals with separated indices. The proof of D also squares a half step, which can double the logarithmic growth rate. Neither issue is resolved by the graph lemma. In particular no generic upper bound \(p+\epsilon\) or claim of attaining \(p\) follows from this argument alone.
