# Escape through variable cutsets at the exact exponential rate

## 1. From reachable dimensions to branching

Let a locally finite support graph carry a reversible comparison at a single step with every positive-gap word, for \(b\ge1\) nonconstant eigenprobes and the unit. Put \(p=b+1\), and let \(h_x\) be the forced evaluation rows in [E](generic_growth.md). The only extra assumption is
\[
   \dim\operatorname{span}\{B_w h_x: |w|=k\}\ge c_x p^k
                    \quad(k\ge1),\qquad B_i=M_{f_i}K .             \tag{GC1}
\]
Here \(B_w\) is the product in word order and \(0<c_x\le1\). By [EA](generic_algebra.md) and [CE](curvature_surface.md), a generic smooth source in every dimension at least two has \(c_x=1\) for nonconstant rows, \(c_x=1/2\) otherwise. Only the actual support graph is used, with loops ignored in computing distances.

**Theorem EX.** For any vertex \(o\) and finite set \(F\) separating it from infinity,
\[
                \sum_{y\in F}p^{-\operatorname{dist}(o,y)}
                                   \ge c_o(1-p^{-1}).             \tag{GC2}
\]
Equivalently, a flow of strength at least \(c_o(1-p^{-1})\) can escape from \(o\) to infinity with throughput at each vertex \(y\) at most \(p^{-\operatorname{dist}(o,y)}\). For a set of crossing edges separating \(o\) from infinity there is also an estimate with the **rank of the crossing matrix**. If \(S\) is any finite set containing \(o\) and \(R=\operatorname{dist}(o,S^c)\), then
\[
     \operatorname{rank} P_{S,S^c}\ \ge\ 
                           c_o(1-p^{-1})p^R/p .                  \tag{GC3}
\]
In particular there can be no line of finite regions joined by increasingly remote bounded separators, even if the volumes of balls about every site grow exponentially. On trees the bound (GC2) is the critical cutset estimate at branching number at least \(p\). The result applies to general graphs without a tree assumption. For positive semidefinite steps see also the independent [odd-cycle obstruction CT](curvature_cuts.md).

**Proof.** The row identity
\[
                     B_i h_x=\sum_y P_{xy}g_i(y)h_y,\qquad g_0=1,
\]
follows from the propagated multiplication relation and reversibility. Suppose \(o\notin F\), since otherwise (GC2) is automatic. Let \(S\) be the finite component of \(o\) after deletion of \(F\). Expand each word from \(o\) one transition at a time, **stopping upon first hitting \(F\)**. All paths not stopped end in \(S\), contributing in a space of dimension at most \(|S|\). Those stopped at \(y\) after \(t\) steps have \(t\ge\operatorname{dist}(o,y)\). The remaining \(k-t\) letters take \(h_y\) into the span of at most \(p^{k-t}\) words. Thus
\[
 c_o p^k\le |S|+\sum_{y\in F}\sum_{t=\operatorname{dist}(o,y)}^k p^{k-t}.
\]
Divide by \(p^k\) and take the upper bound by geometric series, then let \(k\) increase. This proves (GC2). It is the first-hit decomposition, rather than a ball size estimate, that controls separators with different distances.

For (GC3) stop at the first exit from the given finite \(S\). For a fixed last letter \(i\), the space of immediate exit contributions is spanned by
\(\sum_{y\notin S}P_{xy}g_i(y)h_y\) with \(x\in S\). Its dimension is at most the rank of \(P_{S,S^c}\), independently of the preceding path. Sum over the \(p\) last letters and over the possible exit times \(t\ge R\) as above. This gives (GC3).

For the flow interpretation, truncate at an arbitrary distance \(N\), attach a sink just beyond that sphere, and split each vertex into an incoming and outgoing copy with the stated capacity between them. Give all other arcs capacity two, including both directions of graph edges. The source is before the split at \(o\). Any cut of capacity less than two consists of split arcs and therefore separates the original root from infinity. The elementary finite max-flow min-cut theorem gives the stated flow in every truncation. Take a coordinatewise convergent diagonal subsequence, scaling all flows down to the same prescribed strength. Vertex conservation away from the root passes by local finiteness. Conversely sum the conservation law over the finite root component for any separator. This proves the equivalence. \(\square\)

## 2. A consequence for arbitrary finite regions

At generic metrics one obtains a further bound for the outer vertex boundary \(\partial S=B_1(S)\setminus S\). Write \(r(S)=\dim\operatorname{span}\{h_x:x\in S\}\) and \(m(S)=\dim(\operatorname{span}\{h_x:x\in S\}\cap V)\), \(V=\operatorname{span}\{1,f_i\}\). Then
\[
                     |\partial S|\ge (p-1)r(S)-\binom{m(S)}2 .
                                                                    \tag{GC4}
\]
Indeed the enlarged row span on \(S\cup\partial S\) contains the images of the old span by every \(B_i\). Their joint span has dimension \(p r(S)-\binom{m(S)}2\) by the exact symmetric-square calculation in CE. The exterior rows can increase rank by at most \(|\partial S|\). In particular any sequence of finite sets of growing size with boundary negligible relative to size must have \(r(S)=o(|S|)\). Almost all independent directions supported there are then orthogonal to the entire observed representation. These directions are not asserted to be killed by the step.

The joint statement has content even if one allows arbitrary duplication of sites. Such duplication can create large regions of highly dependent rows. It cannot make the weighted cuts in (GC2) arbitrarily small. No lower bound on edge probabilities entered these estimates.

## 3. A bounded-degree obstruction at the critical branching rate

Write \(D\) for the uniform upper bound on the **number of other neighbors** and suppose now that the operator is positive semidefinite. Then every diagonal entry is strictly positive, since a zero diagonal of a positive matrix forces that entire row zero. At generic metrics one has
\[
                           D\ge p+1 .
\]
The elementary ball count gives this bound as in E. We strengthen it when the graph is locally tree-like.

**Theorem EX2.** For \(p\ge2\) and \(D=p+1\), for every integer \(R\) there must be an induced tree ball of radius \(R\) somewhere. More precisely the critical degree is impossible as soon as every vertex lies within a uniformly bounded distance of a cycle of uniformly bounded length, ignoring loops. This conclusion uses no positivity of the operator beyond the comparison. For a positive semidefinite step, CT3 simultaneously forces infinitely many disjoint odd cycles.

*Proof of the uniform-cycle implication.* Root the graph anywhere and consider the tree of nonbacktracking paths starting there. After the first step there are at most \(p\) choices at each extension. Only shortest paths matter for counting a sphere. Suppose every vertex is within distance \(M\) of a cycle of length at most \(L\). After any nonempty shortest path at least one descendant slot in the next \(H=2M+2L+4\) generations is absent from its tree of shortest extensions. Otherwise all nonbacktracking walks of length at most \(H\) starting with this prefix extend it as shortest paths, and all vertices reached before depth \(H\) have full degree. To see the issue with the incoming edge, take a simple route from the current vertex to the nearby cycle. If its first edge is the incoming edge, this argument does not directly produce a forbidden extension. Instead move forward \(M+1\) arbitrary shortest steps, permissible under the full extension assumption. From the resulting endpoint take a shortest route of length at most \(M\) to such a cycle. Cancel any final backtracking segment with the just added path. The remaining path still extends the original prefix strictly. Traverse the cycle in a direction avoiding immediate backtracking upon entry. A full traversal is nonbacktracking but cannot be shortest. Its length is at most \(H\) past the original prefix, a contradiction. Therefore every \(H\) generations the number of shortest path descendants is at most \(p^H-1\). Counting spheres gives exponential growth rate strictly less than \(p\), contrary to (GC1). This proves the implication.

If for some \(R\) every induced radius-\(R\) ball has a cycle, bounded degree bounds the length of one there by the volume bound \(1+(p+1)\sum_{j=0}^{R-1}p^j\). This is the excluded uniform-cycle hypothesis. Every connected locally finite component under discussion is infinite by (GC1). Hence the asserted tree balls occur. \(\square\)

A tree ball in an infinite graph need not contain any bridge of the full graph. This is why CT2 by itself does not eliminate the remaining critical-degree case.
