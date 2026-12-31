# A binary process suffices to test the exact dimension

**Theorem 23.** For any proposed positive integer \(n\), the general free high-rank DCET existence problem in dimension \(n\) is equivalent to an infinite hierarchy of finite tests for **one stationary binary output law**. Every finite binary string has strictly positive target probability. Each finite test can use deterministic binary labels, one reversible jump matrix and one upper spectral gap, with neither a band identification nor any auxiliary spectral measurement. Even allowing arbitrary binary emission probabilities and imposing only the spatial mass condition gives the same equivalence.

The result uses the same freedom in \(s,B,C\) as [Theorem 22](tagged-stream.md). The physical data at the source are still the original mixed positive-gap measurements. The single binary law is calculated from those data. No location or interpretation for either symbol is specified on a candidate geometry.

## 1. A binary encoding of any reversible output law

First take a stationary reversible process with finite output alphabet of size \(M\), represented by a reversible Markov chain with possibly continuous hidden state and memoryless emissions. Make its output deterministic on an enlarged state space by adjoining the currently drawn symbol \(i\). Each transition performs the old move and refreshes the symbol from the conditional law at the destination. In symbols,
\[
      \mu(dx,i)=\mu_0(dx)e_i(x),\qquad
      Q((x,i),dy\times\{j\})=Q_0(x,dy)e_j(y).
\]
Discard zero-weight copies. Detailed balance follows by multiplying the two emission factors. The new \(Q\) acts as the original operator on the old-state subspace and as zero on its orthogonal complement.

For each symbol choose a distinct number \(h_i\in(1/4,1/2)\), for example \(h_i=1/4+i/(4(M+1))\) for \(1\le i\le M\). Write \(h\) for the function of the enlarged state. Make two copies of that space, a center \(C\) and its exterior \(D\). Fix \(\beta=1/4\), \(c=1-\beta\). With row convention on functions use
\[
            P_0=\begin{pmatrix}\beta Q&cI\\1-h&h\end{pmatrix},
          \qquad \pi_C=\mu/Z,\quad
            \pi_D=\frac{c}{1-h}\frac{\mu}{Z},\quad
            Z=1+c\int(1-h)^{-1}\,d\mu .                          \tag{52}
\]
The output is the single bit specifying the side. This is stochastic and reversible. The probabilities of staying on a side or crossing to the other side are strictly positive everywhere. A return after a run of \(k+1\) exterior symbols has central kernel \(c h^k(1-h)\), a multiplication operator. The only motion along the original \(Q\) occurs on consecutive center ticks.

Every binary word probability is determined by the original word law. Condition on the indicated sides. Between two central moves the original enlarged state is fixed, with scalar factors from \(c,h,1-h\), and possibly the initial density ratio \(c/(1-h)\). All depend only on the old symbol. Summing over the sequence of those symbols uses the consecutive probabilities of the original process. Even \(Z\) uses only one-symbol masses. A word of length \(j\) uses original words of length at most \(j\). At fixed \(M\) the cost of this expansion is at most exponential in \(j\).

## 2. Every reversible representation decodes the same symbols

Suppose another stationary reversible chain \(P\) has exactly these binary word probabilities and raw probability \(H'\in[0,1]\) of a center symbol. Write \(H\) for the true center indicator and also for its multiplier. First note that \(P_0\) is invertible. Elimination using \(h^{-1}\) reduces the central equation to \(\beta Q-c\,h^{-1}(1-h)\), strictly negative definite by the chosen constants. All weights on the two copies are comparable to \(\mu\).

Let \(\mathcal R\) be the closed span of propagated binary half words starting at one and ending with at least one transition. It reduces the self-adjoint \(P_0\) and is invariant under \(H\), since \(P_0H\mathcal R\subset\mathcal R\) and \(P_0\) is invertible on both reducing parts. Pairing halves gives an isometry \(J:\mathcal R\to L^2(\pi')\) taking one to one, with \(PJ=JP_0\) and \(J^* M_{H'}J=H|_\mathcal R\). The middle letter in this compression has both its neighboring observations at positive waits. Because \(0\le M_{H'}\le I\), equality on the orthogonal center and exterior subspaces forces \(M_{H'}J=JH\). Applying to the unit shows that the hidden binary label is deterministic almost surely. We use \(C,D\) also for these recovered sides. For countable sites with positive masses all identities hold pointwise.

The center has mass \(1/Z\). On it \(P_{CC}1=\beta\) and \(P_{CD}1=c\), by intertwining. In the target \(F=P_{0,CD}P_{0,DC}=c(1-h)\) is a multiplication operator. To see what it becomes in the candidate, let \((v,0)\in H\mathcal R\). Then \((0,v)\in\mathcal R\) too: apply \(P_{0,DC}\) and undo \(1-h\) on the exterior by a polynomial in \(P_{0,DD}=h\), possible because \(h\) has only finitely many values. Write \(f=J(v,0)\) on \(C\) and \(g=J(0,v)\) on \(D\). Intertwining gives \(P_{CD}g=cf\) and \(P_{DC}f+P_{DD}g=g\). Hence, in the unnormalized restricted masses,
\[
 c\|f\|^2+\langle g,(I-P_{DD})g\rangle-2\Re\langle f,P_{CD}g\rangle=0 .
\]
This is the Dirichlet energy of the joined function along all edges except center-to-center edges. Thus \(f,g\) agree across every crossing and \(g\) is constant along each exterior edge. In particular \(F'=P_{CD}P_{DC}\) acts on the reached center as multiplication by \(b=F'1_C\): on an exterior neighbor of \(x\), \(P_{DC}f\) is \(f(x)\) times the crossing probability.

All polynomials in \(F\) applied to \(1_C\) are in \(H\mathcal R\). Since \(b\) acts there as \(F'\), the polynomial \(\prod_i(b-c(1-h_i))\) vanishes on \(C\). The **old symbol** is therefore read by the value of \(b\), and every old symbol indicator intertwines by polynomial interpolation. In particular the stochastic reversible chain \(P_{CC}/\beta\) with the normalized central masses and these deterministic symbols has precisely the original finite-alphabet output law. This follows by taking products of its transitions and symbol projections on the reached center, beginning and ending at the unit there. Its jump lengths are bounded by those of \(P\).

## 3. Geometry and spectral gaps survive the encoding

In the forward construction, for a discrete old model the refreshed symbols and side copies have bounded multiplicity. A fixed dilation and bounded offsets preserve the placement dimension. The upper gap of \(Q_0\) passes to \(Q\). It also passes to (52). Indeed for \(u=(u_C,u_D)\),
\[
 \langle u,(I-P_0)u\rangle_\pi
       =Z^{-1}\!\left[\beta\langle u_C,(I-Q)u_C\rangle_\mu
                                   +c\|u_C-u_D\|_{L^2(\mu)}^2\right].
\]
Subtracting the \(\mu\)-mean of \(u_C\) bounds the total variance by a constant times these terms, since the two densities are uniformly comparable.

In the reverse direction suppose the candidate sites have an auxiliary reversible transition \(B_0\) of bounded jumps and positive upper gap, with the candidate stationary masses. This includes the case \(B_0=P\). The center chain needs only an auxiliary gap. For the old symbol indicators on the exterior their images \(g_i\) satisfy \(P_{DD}g_i=h_i g_i\). They are constant along exterior edges, so \((P_{DD}1_D-h_i)g_i=0\). Since they sum to one, at every exterior site the value of \(P_{DD}1_D\) is one of the \(h_i\). Each site therefore has crossing probability greater than \(1/2\).

Assign central sites to themselves and send each exterior site to a central neighbor by conditioning its next step on crossing. This assignment \(L\) moves at most one jump. Its pushed-forward probability \(\sigma=\pi'L\) lies between \(\pi'|_C\) and \((1+2c)\pi'|_C\) by detailed balance. The operator \(L^* B_0 L\) is a reversible bounded-jump kernel on \(\sigma\) with a gap by Jensen and preservation of the mean, making \(B_0\) lazy first if needed. The desired normalized central masses are comparable to \(\sigma\). Multiply the off-diagonal conductances by one common sufficiently small constant and fill the remaining row masses by holding. Comparison of variances via their infimum over constants gives the required auxiliary gap.

## 4. Applying the encoding to DCET

Apply (52) to the stationary alphabet law of [Theorem 22](tagged-stream.md), including its observation and time symbols. Use the word tests of that theorem with the new binary target and horizon \(\lfloor\log_2(j+1)\rfloor\). At fixed outer integers this calls for \(O(j)\) binary probabilities, each obtained from polynomially many original scalar entries. For sufficiency, allow arbitrary emissions and the spatial mass expansion (39). Compactness in [CS](closure-review.md) gives the exact countable binary model and auxiliary gap. Sections 2–3 decode an exact tagged model with a bounded-jump auxiliary gap. Then (51), high-rank interpolation and the signed-frame theorem complete the construction in the very same dimension. For necessity start with the positive-semidefinite late comparison used in Theorem 22, and apply (52) before clamping. To keep binary labels deterministic, put the two sides and refreshed labels on separate lattice residue classes and clamp only the coarse integer cell addresses, retaining the residue within each cell. This increases jumps by at most a fixed factor. Pullback preserves the upper gap and exponential concentration controls the boundary error. This proves Theorem 23.

Two symbols are minimal among nontrivial stationary output alphabets. A one-symbol stationary process has the same word probabilities for every input. The theorem is a coding of mixed observations into one **full-support** probability law. The side labels and their return profiles are forced by the word identities. The recovered models inherit their spatial bounds from the candidate, without a prescribed point correspondence.
