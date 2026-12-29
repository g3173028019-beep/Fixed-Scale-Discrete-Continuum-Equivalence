# KP. Packing narrow Fourier windows in every spatial coordinate

## 1. Result

In [RL](route_long.md) there is a regime where the location of the last Fourier slot is too costly if every window has a separate auxiliary box. We use all spatial coordinates for the window offsets, including the velocity and depth. A path for a terminal frequency must then keep track of its velocity offset long enough for neighboring frequency sheets to remain close. The following construction does this with bounded multiplicity even when both velocity and depth are shared.

Use the same compact-error problem and the finite positive half-kernel hypothesis of [RM](route_mesh.md). Write \(p_*=p\) only in the dimension inequalities, \(m=d+p_*\), \(n=d+1+k\), \(k>p_*\).

**Theorem KP.** Every conclusion of RL for narrow windows holds for any fixed \(0<\sigma\le1\) for which
\[
       \exists\,1<t<3:\qquad d\sigma<t(k-p_*),\qquad
                         (m+1)t+d<3n.                            \tag{KP1}
\]
In particular, for one quadratic heat step on the square four-torus, in 15 Euclidean coordinates,
\[
       s_j(M_{Uf}U-U M_f)\le C_f j^{-\sigma/4}
                     \qquad\text{for each chosen }\sigma<41/56,
                                                                   \tag{KP2}
\]
simultaneously for the finitely many observed basis functions, hence every observed \(f\). This gives any prescribed Schatten class \(S_u\) with \(u>224/41\), at fixed positive spacing with full cutoff and all mixed positive-gap identities. The previously available Lorentz assertion in dimension 16 is unchanged. No optimum within dimension 15 is asserted.

## 2. Windows, positions and the capacity inequality

Keep \(L=\lfloor R^t\rfloor\), the narrow windows of mesh \(\asymp R^\sigma\), the frame and the internal solver of RL. Choose \(p_*/k<\gamma<1\) and \(t<A<\beta<3\) such that
\[
             t\gamma+\sigma d/k<t,\qquad
                         n A>(d+1)t+kt\gamma+d .                 \tag{KP3}
\]
These strict choices are possible by (KP1). The wide-window parameter \(a\) of RL is one here, so \(\beta-1<2\) suffices. From now on \(p\in\mathbb Z^d\) denotes a frequency. All scales \(R\) are large dyadic powers. The bounds below are uniform as the fixed auxiliary cutoff \(H\) grows.

At a scale \(R\) there are \(O(R^{d(1-\sigma)})\) windows. A window has \(M=O(R^{\sigma d})\) slots, and the matched routing of [RM §3](route_mesh.md) gives a \(z\)-box of side
\[
                   W=C R^{t\gamma+\sigma d/k}
\]
including the state scatter. The state velocity \(v\) is at most \(C L\) in sup norm, and the terminal inputs are \(q+v+O(1)\) with \(|q|\le C R\). The velocity box and the depth interval thus have side \(O(L)\). At this stage use only velocity offsets from a grid \(B\mathbb N_0^d\) with \(B\) a power of two and \(B\asymp L\), the constant large enough that velocity boxes about distinct offsets are disjoint. Use depth shifts separated by \(4B\), and disjoint integer \(z\)-boxes of side \(\lceil W\rceil\). Inside a block of side \(C R^A\) in every coordinate there is room for
\[
            \gtrsim (R^A/B)^{d+1}(R^A/W)^k
                        \gg R^{d(1-\sigma)}
\]
triples of offsets. This is precisely (KP3). Choose a distinct triple for every window. At a fixed scale the terminal height \(s_*\) determines the selected depth interval. Within one interval and velocity offset \(a_*\in B\mathbb N_0^d\), the \(z\)-box separates the window, and each terminal \(z\)-position determines the raw slot \(q\) by the separation in RM §3. We use \(z\) for the actual translated position including state scatter. The additional coordinates at the terminal are \(s_*,a_*+v\), in the order \((s,z,\text{velocity})\).

Choose a fixed multiple \(T_R\asymp R^A\) large enough for the velocity merging below, common to all windows of the scale. Put all terminal heights above \(2T_R\) by translating the entire scale in \(s\). Separate the scales by disjoint \(z\)-regions with margin \(10T_R\) on each side of their own scale block, by cumulative offsets along the first \(z\)-axis. This keeps coordinate magnitudes \(O(R^A)\), by geometric growth of the scales. All internal couplings have the original displacement since each triple of translations is fixed over its whole window. Multiplicity at each position is bounded by the previous constant.

## 3. The terminal sheets

Write \(Y=\mathbb Z\times\mathbb Z^k\times\mathbb Z^d\) for the location grid. We need sets \(E_p\subset Y\) indexed by frequencies \(p\), with the following properties.

* Only boundedly many different \(p\)'s use a given location.
* \(E_p\) contains the anchor \((0,0,p)\). Every terminal incidence with index \(p\) lies at bounded distance from \(E_p\).
* For each fixed \(C\), \(\|p-p'\|_\infty\le C\) implies bounded Hausdorff distance between \(E_p,E_{p'}\).
* Every point of \(E_p\) has a bounded-jump path inside \(E_p\) to the anchor along which, at every visited \(w\) from a starting point \(y\),
\[
 D(w)+c_1\|y-w\|_1\le D(y),\qquad
 D(s,z,v')=C_s |s|+\|z\|_1+\|v'\|_1,                             \tag{KP4}
\]
for fixed \(C_s,c_1>0\).

Begin with the full baseline \(\{(s,z,p):s\in\mathbb Z,\ z\in\mathbb Z^k\}\) for each \(p\). It supplies the anchors and its own paths by moving the first \(k+1\) coordinates monotonically to zero. The rest of \(E_p\) consists of the following paths, more precisely all the positions of each path at ages when \(p\) is allowed. For each available terminal triple \((s_*,z,a_*)\) with slot \(q\) write
\[
       y(j,p)=(s_*-j,\ Z_j(z),\ p+A_j(a_*)-Q_j(q)),
                          \qquad 0\le j\le T_R,                  \tag{KP5}
\]
where \(j\) is an integer age. Include \(y(j,p)\) if \(\|p\|_\infty\le C_0 B+j\), with \(C_0\) large enough for all terminal incidences at that scale. The terminal \(p=q+v+O(1)\) thus has an allowed point at age zero, at bounded distance from the corresponding circuit row. Use an integral path \(Q_j(q)\) from \(q\) to zero in the first \(B\) ticks, then keep it zero. Move each coordinate toward zero at unit speed until it vanishes. Since \(t>1\), the initial bound \(|q|\le C R\) fits within \(B\).

For \(0\le j\le B\) set \(A_j(a_*)=a_*\). For \(j\ge B\) merge offsets dyadically. For \(h=2^l B\le j<2h\) write componentwise
\[
 a_h=h\lfloor a_*/h\rfloor,\qquad
 A_j(a_*)=a_h+(j-h)(a_{2h}-a_h)/h .
\]
Each coordinate is integral and has speed at most one, also at each change of scale. Take \(T_R\) a power-of-two multiple of \(B\), strictly greater than all offset coordinates, so \(A_{T_R}=0\). It can be chosen of order \(R^A\) as required. For fixed \(j\ge B\) every coordinate of \(A_j\) lies in at most two residue classes modulo \(2h\). Hence for fixed velocity location \(v'\) there are only boundedly many possible differences \(p=v'-A_j\) of norm at most \(C_0 B+j=O(h)\), independently of \(R,j\).

The paths of many unrelated terminal heights can overlap. To separate their **ages**, for \(j\le B\) put \(Z_j(z)=z\). At later ages use the two-clock part of [D §2](../dimensions_20261227/duality_max.md) at clock value \(l=j-B\). Keep \(Z_j(z)=z\) for \(l=0,1\). For \(2q'\le l<4q'\) with \(q'\) dyadic take the cell of side \(2q'\) containing the original \(z\). Let its center be \(c_i=(2h_i+1)q'\) and let \(\eta_i=1\) for even \(h_i\), \(-1\) otherwise. With \(w=l-2q'\) set
\[
    (Z_j)_2=c_2+\eta_2\max(w-q',0),\qquad
    (Z_j)_i=c_i+\eta_i\min(w,q')\quad(i\ne2).
\]
No type offsets are used. This changes by at most one in each coordinate, including at a doubling of the side length, and stays within \(2(j+1)\) of the initial \(z\) in sup norm. At a fixed resulting location, only boundedly many ages \(j>B+1\) can occur. Indeed in the first half the second coordinate is an odd multiple of \(q'\), and in the second half the first is an odd multiple of \(2q'\). The indicated nonzero coordinate determines the dyadic scale in each case. The other coordinate determines \(w\) up to a bounded list via the center and sign. This works for negative coordinates as well. The layers above age \(B\) therefore reuse positions for only boundedly many distinct ages, regardless of the number of original windows. Their different original \(z\)'s need not be counted because \(Q_j=0\) there.

## 4. Verification of the sheet geometry

At a fixed location at most one scale supplies (KP5) by the \(z\)-margins. At ages \(j\le B+1\) the depth coordinate determines at most one \(s_*\) because adjacent heights differ by \(4B\). Then \(j\) is fixed. In this early region the velocity offsets \(a_*\) within \(O(B)\) of the location number only \(O(1)\) by grid spacing. Here \(Z_j=z\), so for any such \(a_*\) the terminal slot \(q\) is unique. Thus there are boundedly many proposed \(p\)'s. At later ages apply the two-clock bound and the residue count for \(A_j\). The baseline contributes only one further \(p\).

For the Hausdorff assertion take a point of \(E_p\) and \(\|p-p'\|_\infty\le C\). If the point uses (KP5) at age \(j\), increase the age by at most \(\lceil C\rceil\) until \(p'\) is allowed. At \(T_R\) both offsets \(A_j,Q_j\) vanish, so the baseline is available there for every \(p'\), even if the cutoff for \(p'\) was not reached. All coordinate speeds are bounded, proving one direction, and the other is identical. The statement for the baseline itself is immediate. This argument explains why a sharp age-independent cutoff on frequencies at the boundary of a velocity box would not suffice.

For (KP4) move forward in age to \(T_R\), where the point joins the baseline exactly. The frequency eligibility is preserved since the cap increases with age. Throughout these paths the first coordinate is positive and decreases by one each tick. The sum of the absolute changes in all other coordinates is at most \(k+2d\). Taking \(C_s=k+2d+2\) gives a decrease of at least two per tick with step length at most \(1+k+2d\). On the baseline the decrease is at least the step length. This proves (KP4). There is no mass penalty per *initial slot* for many coalescing paths, since the reservoir is a set of distinct locations and one route to the anchor is chosen from each such location. In particular the sums controlling the completion never multiply by the number of possible representations of a point.

## 5. Finishing the comparison

Enlarge \(E_p\) to \(\mathcal R_p\) by exactly the crosses and connectors of RM §5. The velocity axes still belong to the second block and the anchor is unchanged. On the cross and connector paths the weighted norm \(D\) changes the constant linear allowance in \(1+|p|\) only. Thus (RM7) and the bounded pairwise displacements are unchanged. Use the stationary probability proportional to \(\rho^{D}\), and the same plateau formula (RL11) with this \(D\). The reference walk of RM §6 uses \(\rho^{C_s}\) on the depth axis. Its gap is uniformly positive and all relevant bounded-distance entries of its fixed power are bounded below independently of \(H\).

The check of [KRA](critical_review_route.md) and RL §§2–7 now applies. Every terminal location has \(D(y)=O(R^A)\) with \(\beta>A\), so (RL15) holds with some \(\max(1,\beta-1)<\lambda<2\). The shell correction follows the same state and slot paths inside a single window, hence is unaffected by the translations. The charge routing uses the modified (RM7), bounded Hausdorff displacement between adjacent sheets, the same anchor mass bounds and the polynomial counts at every location. None of its estimates uses that \(E_p\) was originally the graph of a unique decoded frequency at a location. A fixed bound on the number of such frequencies suffices. Thus all simultaneous step, complete cutoff, positivity, compactness and singular-value assertions hold as stated.

At \(d=4,p_*=9,k=10\), (KP1) reads \(4\sigma<t,\ 14t+4<45\). Taking \(t\) strictly below \(41/14\) gives (KP2), with \(4/(41/56)=224/41\). Neither threshold is claimed at equality. \(\square\)
