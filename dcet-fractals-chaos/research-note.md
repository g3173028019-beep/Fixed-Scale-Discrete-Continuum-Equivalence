# A contracting heat mode forces branching histories

This note uses one time step from the [DCET observation protocol](../dcet22/README.md). A single exact positive-energy heat mode already forces a Cantor set of distinguishable observation histories, and a binary observation of the stationary chain has positive entropy rate. The conclusions apply to each exact microscopic realization individually, in every placement dimension.

## Theorem

Let \(P\) be a reversible Markov transition on countably many sites of strictly positive stationary mass \(\pi_x\). Let \(g\) be the bounded real mark corresponding under the band isometry to a nonconstant normalized heat eigenfunction of energy \(\lambda>0\). At a listed time \(t>0\), exact action gives \(Pg=\rho g\), where \(\rho=e^{-t\lambda}\), \(\pi g=0\), and \(\pi(g^2)=1\). Repeat this same step. Give the one-sided sequences of marks the product topology, and let \(\sigma\) drop the first mark.

1. The support of the stationary mark histories contains a compact set on which \(\sigma^2\) is conjugate to the full one-sided binary shift. Its union with its one-step image is a compact invariant subsystem of entropy at least \((\log 2)/2\) per step.
2. Write \(R=\sup g-\inf g\). Some scalar threshold \(u\) gives a stationary binary record \(Y_j=\mathbf1_{\{g(X_j)>u\}}\) with entropy rate at least \(2(1-\rho^2)/R^2\) nats per step.
3. With the history distance \(q^k\) for first disagreement at index \(k\), \(0<q<1\), the compact set in part 1 has Hausdorff dimension \(\log 2/(2|\log q|)\). Its Cantor topology follows from the exact dynamics. Its numerical dimension uses the chosen resolution of time histories.

### Proof

Stationarity and the exact band action give a strict variance identity,
\[
   \sum_x\pi_x\,\operatorname{Var}_{P(x,\cdot)} g
        =\|g\|_2^2-\|Pg\|_2^2=1-\rho^2>0.
\]
Consequently some site \(x\) has two possible successors \(b,c\) with different marks. Reversibility and positive masses give both return edges to \(x\). Independently choosing either excursion \(x,b,x\) or \(x,c,x\) at each return produces the histories
\[
   (g(x),g(i_0),g(x),g(i_1),g(x),\ldots),\qquad i_j\in\{b,c\}.
\]
Every finite prefix has positive stationary probability, so every such sequence belongs to the support. The odd coordinates decode the choices continuously, even when a successor equals \(x\). This gives the conjugacy. Among histories of length \(2m+1\) there are \(2^m\) patterns separated at some coordinate by \(|g(b)-g(c)|\). This proves the entropy bound on the invariant union. The usual full-shift entropy calculation counts binary cylinders. [Background on symbolic dynamics](https://s-schmieding.github.io/SDnotes.pdf)

For the stationary-law claim, put \(p_x(u)=P(x,\{g>u\})\). By conditioning on \(X_{j-1}\) in addition to the thresholded past, the Markov property gives
\[
  h(Y)\ \ge\ \sum_x\pi_x H_{\rm bin}(p_x(u)).
\]
Indeed the same lower bound holds for every finite-past conditional entropy before taking its limit. For two independent draws \(G,G'\) of the successor mark from \(x\), integration over \(u\) between the extrema of \(g\) gives
\[
   \int p_x(u)(1-p_x(u))\,du
       =\tfrac12\mathbb E_x |G-G'|
       \ge \operatorname{Var}_x(g)/R .
\]
The inequality uses \(|G-G'|\le R\). Since \(-\log p\ge1-p\), binary entropy is at least \(2p(1-p)\). Integrating, summing with weights \(\pi_x\), and dividing by the interval length proves that some threshold attains the claimed lower bound. This argument matters because the set of paths that keep returning to the selected site can itself have stationary measure zero.

If two choice sequences first disagree at index \(j\) starting from zero, the mark histories first disagree at \(2j+1\). Thus a cylinder fixing \(m\) choices has diameter \(q^{2m+1}\). Its fair binary mass is \(2^{-m}\). Covering by the \(2^m\) cylinders gives the dimension upper bound, and the same cylinder mass bound on arbitrary balls gives the matching lower bound. Taking \(q=1/3\), for example, yields a noninteger dimension at every microscopic spacing. The fair mass here measures the constructed Cantor set. The entropy estimate in part 2 uses the actual stationary law.

## What the equivalence generates and what it obstructs

The contraction forces two distinguishable possibilities at one step. Atomicity makes those choices actual positive-probability transitions, and reversibility makes each choice repeatable after two steps. No extra symbolic variable, self-similar spatial set or postulated coding between the discrete and continuum sides enters the construction. It works on a four-dimensional continuum whenever the specified nonconstant band admits an exact DCET realization. The finite words can be read with just three sites at their original fixed spacing.

There are two obstructions. First, every uniformly separated subset of Euclidean space has finitely many sites in a bounded ball. The site set is countable and has spatial Hausdorff dimension zero. The theorem's Cantor set belongs to the space of histories. Second, a deterministic stationary step preserves the \(L^2\) norm of each mark, contradicting the variance identity for this mode. On a reversible atomic model such a deterministic step is an involution, since detailed balance supplies the reverse of every arrow. On the observed heat band itself the linear evolution contracts distances on centered modes. On each compact forward-invariant subset its topological entropy is zero: a single finite initial \(\varepsilon\)-net controls all future times by nonexpansion.

The project equates specified stationary words with positive gaps. The binary threshold is a derived readout on each realizing chain. Equality of the prescribed words supplies neither a particular threshold shared across models nor an identification of their full path laws. The entropy bound depends on the realized mark range. The symbolic subsystem and the positive stationary entropy hold for every realization, while assigning a spatial fractal dimension to the continuum or a particular history metric requires further structure.
