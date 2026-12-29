# EH. A uniform power bound on short symmetry orbits and coherent sheets

## 1. Geometric hypotheses

Let \(d\ge2\), \(Q=d+1\), and \(Y\) be a fixed nonabelian torsion-free finitely generated nilpotent group of homogeneous growth degree \(Q\) with a word metric. Let \(A\) be a connected graph with a regular location map \(f:A\to Y\), meaning bounded jumps and uniformly bounded point fibers. Let \(\pi:A\to\mathbb Z^d\) be Lipschitz. No probability weights are needed in this chapter. The main examples have \(\pi\) lifting all coordinate paths with unit step cost. Write \(B(x,r)=B_A(x,r)\). Then
\[
                       |B(x,r)|\le C(1+r)^Q .
\]
We seek upper counts on the states in a subset \(E\subset A\). The intrinsic distances between states always use the whole graph.

Fix positive constants \(L,\tau,\eta\), with \(L\ge1\), and a scale cap \(S\ge1\), possibly infinite. For each \(x\in E\) impose the following properties for \(1\le r\le S\), with integer radii sufficient.

* For every label \(p\) with \(\|p-\pi(x)\|_1\le\tau r\), at least \(\eta r\) states of \(B(x,r)\) have that label.
* There is a path from \(x\) of jumps at most \(L\), remaining in \(E\), with labels within \(L\) of \(\pi(x)\), reaching distance at least \(r/L\) from \(x\). The path may depend on \(x,r\).

**Theorem EH.** There are \(C',\delta>0\) depending only on the stated bounds and target, with
\[
        |E\cap B(o,R)|\le C'(1+R)^{Q-\delta}
                             \qquad(1\le R\le S).                \tag{EH1}
\]
The same conclusion holds if the second condition only requires the path to lie within fixed distance \(L\) of \(E\). All constants are uniform in the cap \(S\), the subset and the ambient graph. This is a strict exponent drop relative to the ambient growth degree.

**Corollary EH1.** Fix any bound \(L\ge1\). Suppose that \(\pi\) admits lifts of all lattice paths with unit step cost. The set of states \(x\) admitting some label-preserving automorphism \(g_x\) with infinite orbit and \(d_A(x,g_x x)\le L\) satisfies
\[
    |E\cap B(o,R)|\le C_L(1+R)^{d+1-\delta},\qquad
    |\pi(E\cap B(o,R))|\le C_L(1+R)^{d-\delta}.                   \tag{EH2}
\]
This includes the union over **all** such automorphisms, with no group orbit-count assumption. It strengthens the little-oh bounds in [EF](regular_fast.md). A corresponding estimate for the number of fast orbits of any one \(g\) is \(O_L(R^{d-\delta})\).

Indeed at \(x\) take the indicated \(g_x\), whose orbit through any vertex is infinite since \(A\) is locally finite and connected. For a label within \(r/3\) lift it from \(x\) to \(y\) within \(r/3\). The distinct states \(g_x^j y\) through \(\lfloor r/(3L)\rfloor\) are inside \(B(x,r)\) by the isometry and retain that label. All \(g_x^j x\) are in \(E\), at mutual consecutive distances at most \(L\) and with unbounded distances from \(x\). This gives the theorem. Each label present in \(E\cap B(o,R)\) contributes \(\gtrsim_L R\) fast states in \(B(o,2R)\) by these powers starting at a chosen representative. Likewise for each orbit of one \(g\). This proves the further assertions.

**Corollary EH2.** Suppose the projection has [bounded endpoint congestion](regular_escape.md) with constant \(B\), with unit-cost label lifts as above. Fix a label radius \(T\). For each large \(R\), take the union \(E_R\) of all components over lattice radius-\(T\) balls with \(A\)-diameter at least \(R\). Then
\[
                |E_R\cap B(o,R)|\le C_{B,T}(1+R)^{Q-\delta}.      \tag{EH3}
\]
In particular the same bound holds for states belonging to such components over individual unit cubes. There is no automorphism hypothesis.

Indeed from each state of \(E_R\) one can follow a confined path to distance \(r/3\) for \(1\le r\le R\). Every state on this path is in \(E_R\). Within the radius-\(r/3\) portion, at least \(c_T r\) different states lie over one common label, by considering distinct distances and the bounded number of labels in the patch. That common label may differ from \(\pi(x)\) by \(2T\). Use bounded congestion to send all these states to any label at distance at most \(r/(4B)\) from \(\pi(x)\). For all large \(r\) the cost is at most \(r/4+2BT\), leaving the endpoints inside \(B(x,r)\) with multiplicities at most \(B\). Decrease \(\eta,\tau\) at bounded radii and use the elementary lift of the single requested label. The theorem applies with cap \(R\).

## 2. Missing mass at each large scale

We prove that some constants \(\theta,c>0\) and \(R_0<\infty\) work simultaneously at all \(x\in E\) and \(R_0\le r\le S\) so that
\[
 \#\{y\in B(x,r):d_A(y,E)>\theta r\}\ge c r^Q .                 \tag{EH4}
\]
The first hypothesis gives \(|B(x,r)|\ge c_0 r^Q\) at every \(x\in E\) and every indicated scale by summing over labels. More generally, for a set of labels \(\mathcal L\subset B(\pi(x),\tau r)\),
\[
             |B(x,r)\cap\pi^{-1}(\mathcal L)|\ge\eta r|\mathcal L|.
\]
This second inequality is needed since states outside \(E\) need not have any corresponding volume lower bound.

Suppose (EH4) fails. Choose \(R_i\to\infty\), \(R_i\le S_i\), \(x_i\in E_i\), and numbers \(\theta_i,c_i\downarrow0\) with fewer than \(c_i R_i^Q\) distant vertices, where distant means at distance greater than \(\theta_i R_i\) from \(E_i\). We can choose scales
\[
         s_i\to\infty,\quad s_i/R_i\to0,\quad
          \theta_i R_i/s_i\to0,\quad c_i R_i^Q/s_i^Q\to0 .
\]
For example take \(R_i\max(R_i^{-1/2},\theta_i^{1/2},c_i^{1/(2Q)})\). In every bounded \(s_i\)-scaled neighborhood of \(x_i\), the total number of distant vertices is \(o(s_i^Q)\). Consider the pointed subsets \(E_i\), with metric from \(A_i\) rescaled by \(1/s_i\).

For each fixed \(r>0\), any \(s_i r\)-separated subset of \(E_i\) in a bounded scaled ball of radius \(M\) has cardinality \(O_M(r^{-Q})\) for \(0<r\le1\), by disjoint ambient balls of radius \(s_i r/3\) with the common lower volume estimate at centers in \(E_i\). Diagonal convergence on finite nets gives a proper metric space \(Z\). Keep also the restrictions to \(E_i\) of the translated, rescaled label and location maps. The latter have target the graded Carnot group \(G\) by [Breuillard and Le Donne, Theorem 2.2](https://arxiv.org/pdf/1204.1613#page=5). Denote the limits by \(P:Z\to\mathbb R^d\) and \(F:Z\to G\). Both are Lipschitz.

The limit has two-sided Ahlfors \(Q\)-regular volume bounds. For an explicit argument, project all nondistant vertices to nearest points of \(E_i\), retaining their mass \(s_i^{-Q}\) per vertex. These measures are uniformly bounded on bounded balls because each projected distance is at most \(\theta_i R_i=o(s_i)\). Extract weak local limits on the compact balls by the same net approximation. For balls about any approximating points in \(E_i\), the lower estimate from a slightly smaller radius holds up to \(c_i R_i^Q/s_i^Q=o(1)\) missing mass. The upper estimate follows from a slightly larger ambient ball. This proves the assertions on the limit measure and, by ordinary covering and packing, on \(\mathcal H^Q\) on \(Z\). In contrast with the full graph limit used in NC there is no geodesicity assertion on \(Z\), nor is one needed.

The label map \(P\) is a Lipschitz quotient. To see this for \(z\in Z\), choose approximants \(z_i\in E_i\). For any target \(v\in\mathbb R^d\) different from \(P(z)\), let \(r=2\|v-P(z)\|_1/\tau\). At each sufficiently small fixed \(\epsilon>0\), all labels within scaled distance \(\epsilon\) of \(v\) are eligible for the first hypothesis at radius \(\lfloor s_i r\rfloor\). They produce at least \(c_{r,\epsilon}s_i^{d+1}\) distinct states in that ball, with \(c_{r,\epsilon}>0\). At least one is nondistant. Its nearest point in \(E_i\) has the same scaled label up to \(o(1)\). Compactness, followed by \(\epsilon\downarrow0\), supplies the exact lift within distance \(r\). Every ball centered in \(E_i\) has the lower volume needed for this argument, with no simultaneous choices of paths.

For any distinct finite list of points in \(Z\) separated by more than \(r>0\), whose \(F\)-images lie in one group ball of radius \(r\), disjoint ambient balls about their approximants as above map into one ball of radius \(O(s_i r)\). Thus the length of the list is bounded by one constant independent of \(r\). This is exactly (NC2) of [NC](../dcet21/nil_collapse.md). Also every fiber through \(z\in Z\) contains a nondegenerate continuum through \(z\). Follow the paths of the second hypothesis from \(z_i\) to their first exit from the scaled open unit ball, using \(r=\lceil 2L s_i\rceil\). Replace each point by a point of \(E_i\) within \(L\) if needed. Their mesh tends to zero and their labels vary by \(o(1)\) at the chosen scaling. A convergent subsequence as compact sets yields the continuum.

These are precisely the inputs of the contradiction in Sections 3–4 of NC. To recall the logic, the \(Q\)-dimensional ball covers show that nearly every label fiber in a fixed compact ball has finite one-dimensional measure. Its nontrivial connected subset supports a rectifiable curve. On such a curve some horizontal coordinate of \(F\) varies, since the projection into a nonabelian Carnot group has bounded point fibers and a Lipschitz curve with constant horizontal part is constant. At points of positive one-dimensional variation this coordinate lifts a small interval in the label fiber with linear distance cost. Fubini gives one such uniform condition on a set of positive \(Q\)-measure. At a density point the next tangent satisfies the interval lifting property on every fiber, so the combined labels and this horizontal coordinate give a Lipschitz quotient onto \(\mathbb R^Q\). A bi-Lipschitz section on a positive-measure subset, extracted as in NC by separation of the finite local fibers, would give a Lipschitz map of this subset into \(G\) with the stated packing property. Differentiating the horizontal coordinates and blowing up at a density point produces a Lipschitz map on \(\mathbb R^Q\) with finite fibers whose horizontal part is linear of rank less than \(Q\). This forces a whole line to be constant. The contradiction establishes (EH4).


## 3. Iterating the volume loss

Let \(E_0=E\cap B(o,R)\), \(R\le S\), assumed nonempty, and put
\[
                     V(t)=|\{x:d_A(x,E_0)\le t\}|.
\]
At an integer scale \(R_0\le r\le R\), choose a maximal \(3r\)-separated subset of \(E_0\) of cardinality \(n_r\). Its radius-\(r\) balls are disjoint, and its radius-\(4r\) balls cover the radius-\(r\) neighborhood of \(E_0\). Hence \(V(r)\le C_1 n_r r^Q\). By (EH4) the disjoint balls contain at least \(c n_r r^Q\) vertices counted in \(V(r)\) but absent from \(V(\theta r)\), since \(E_0\subset E\). Consequently
\[
                    V(\lfloor\theta r\rfloor)\le (1-c/C_1)V(r).
\]
Decrease \(\theta\) to a number in \((0,1/2)\) if needed. Starting at \(\lfloor R\rfloor\), the iteration lasts at least \(c_2\log R-O(1)\) steps since \(\lfloor\theta r\rfloor\ge\theta r/2\) until a fixed threshold. The initial volume is \(O((1+R)^Q)\) by the ambient upper bound. Thus \(V(0)\le C'(1+R)^{Q-\delta}\) for some \(\delta>0\). This proves EH. \(\square\)

## 4. Boundary of the result

The exponent is existential. This proof does not exclude a fast set of growth \(R^{d+1-\delta}\), or an incidence graph with no such symmetry. In particular (EH3) assumes bounded endpoint congestion, which is additional to signed balance. Neither EH, EF nor EV excludes every realization on a physical support quasi-isometric to the critical Heisenberg product. The unrestricted signed question and removal of the relative-index assumption in the finite-orbit problem remain open.
