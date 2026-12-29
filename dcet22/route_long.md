# RL. Cubic circuit length and a Lorentz comparison in sixteen coordinates

## 1. Result and parameters

We strengthen [RM](route_mesh.md) by allowing the circuits of a frequency window of lower radius \(R\) to have any fixed power length \(R^t\) strictly below the cubic scale. When \(t>1\), actual intermediate shifts can meet and cross the low-frequency sector. We keep the accumulated suppression of the walks that reach this sector, correct the new boundary terms in the existing auxiliary channels, and enlarge the reservoir weights over which the terminal equations can be solved. No limiting identity is used for any observation.

**Theorem RL.** Take the setting of RM, including [CS1](../dcet2/circuits.md), and let \(p=p_*\) be the finite-difference exponent, \(m=d+p\), \(k>p\) an integer and \(n=d+1+k\). The full lattice conclusion of RM, including its complete band, bounded representatives, positive semidefinite reversible steps and all nonempty mixed gaps, holds with the following improved rates.

* For a chosen \(0<\sigma\le1\), the bound \(s_j(L_f)\le C_f j^{-\sigma/d}\) holds if some \(1<t<3\) satisfies
\[
                  d\sigma<t(k-p),\qquad tp+d<3k.                 \tag{RL1}
\]
* If \(d<3(k-p)\), there is one model with
\[
                   s_j(L_f)\le C_f j^{-1/d}/\log(2+j) .          \tag{RL2}
\]
In particular all \(S_{d,q}\), \(q>1\), are realized simultaneously.

For one heat on the square four-torus \(p=9,m=13\). At the existing upper dimension **15** every \(\sigma<13/18\) is available, hence every prescribed ordinary Schatten class \(S_u\) for \(u>72/13\). At dimension **16** the logarithmic assertion holds. More generally when \(p=9r\) in dimension four, including \(r\) independent multiples of a fixed form, \(n=m+3\) suffices for (RL2). The integer minimum for mere compactness remains between 13 and 15 in the one-step example.

Use the mesh and Fourier notation of RM. In the power case set \(a=1,b=\sigma\). In the logarithmic case choose \(1<t<3\) with \(d<t(k-p)\), then \(1<a<\sqrt2\) sufficiently close to one so that \(ad<t(k-p)\) and \(a(t-1)<2\), and put \(b=a\). In both cases choose \(p/k<\gamma<1\) sufficiently close to \(p/k\), then real \(A,\beta\) with
\[
 \begin{split}
     t\gamma+bd/k &<t,\qquad
     \max(a,t,t\gamma+d/k)<A<\beta<3,\qquad a(\beta-1)<2 .
 \end{split}                                                      \tag{RL3}
\]
In the wide case \(t\gamma+d/k<t\), so the choices are possible by also taking \(a<t\). Fix \(L=\lfloor R^t\rfloor\). The first inequality gives depth for the matched-grid Fourier algorithm in RM §3, including identity padding. The second gives total position bound \(O(R^A)\) including offsets and velocity. It is now allowed to exceed \(R^2\). The number of windows, states and all channel rows in a scale is polynomial in \(R\), independently of the eventual auxiliary threshold \(H\). From here on \(p\) denotes a frequency rather than \(p_*\).

## 2. Normalizing by accumulated heat

The finite displacements for the state group still have bounded coordinate shifts in velocity \(v\). The list of possible principal and first-reversal raw origins consists of offsets \(\zeta=0\) or a single observed signed shift, with initial state \((F,v)=(0,\zeta)\). As in [CU §3](../dcet2/circuits_upper.md), one forward update at step \(j\), with shift \(s'\in\mathcal O\cup\{0\}\), changes the state by right multiplication by \((P_j,s')\). In particular \(F\) is incremented by \(P_j(\cdot+v)-P_j(v)\), and \(v\) by \(s'\). The shifted input in a raw slot of index \(q\) is \(p=q+v\). For a history \(w\) of \(r\le L\) such updates from a fixed origin let
\[
      C_w=\tfrac12\sum_{i=0}^{r-1} P_{j_i}(v_i),\qquad
      D_w(q)=\tfrac12\sum_{i=0}^{r-1} P_{j_i}(q+v_i)
                  =\tfrac12 F(q)+ C_w .                        \tag{RL4}
\]
The velocity immediately before update \(i\) is \(v_i\). Expressions here include walks that cross the whole central frequency box, even though some output columns will be masked later.

For a fixed sufficiently small \(c_0>0\) define
\[
       \rho_R=c_0 R^{3-t},\qquad
       d_R(r)=c_0 R^2\mathbf1_{\{r\ge1\}}+r\rho_R .
\]
For each positive circuit depth \(\ell\le L\) use **all** states with histories of length at most \(\ell\), including the degree-zero origins. For such a state put
\[
          B_{\ell,\zeta,g}
             =\max_{w:\,w\to(\zeta,g),\ |w|\le \ell}
                       (d_R(|w|)-C_w).                           \tag{RL5}
\]
A depth-dependent maximum is used because appending an update to a history of length exactly \(L\) is not always possible inside the window. The state set is nested, and \(B_\ell\) is nondecreasing for each fixed state. We use \(B_0=0\) at the initial principal root. In this chapter the letter \(B\) in (RL5) denotes a scalar offset. We denote the slot unitaries of RM by \(U_\ell\), with \(F_\ell=U_\ell F_{\ell+1}\). The polynomial \(F\) in (RL4) is separate from the synthesis matrices \(F_\ell\).

On the support of \(w_\omega(q+\zeta)\), write \(r_q=|q+\zeta|\ge c R\). Each displacement has bounded norm and for all large lattice points \(p\) every \(P_j(p)\) is at least \(c' |p|^2\). For one sufficiently small constant \(c_1>0\) the following hold for \(r\ge1\).
\[
 \begin{array}{ll}
 r\le c_1 r_q:&D_w(q)\ge c_2 r r_q^2,\quad |q+v|\asymp r_q,\\
 r>c_1r_q:&D_w(q)\ge c_3(r_q^3+|q+v|^3).
 \end{array}                                                      \tag{RL6}
\]
The first estimate holds because every contributing displacement is still small relative to \(r_q\). In the second, the first \(c_1r_q\) points pay order \(r_q^3\). If \(|q+v|>2r_q\) then there were at least \(c|q+v|\) steps and the last sufficiently small fixed multiple of \(|q+v|\) points pay order \(|q+v|^3\). All intermediate terms are nonnegative on the lattice. Thus for small fixed \(c_0\), \(D_w(q)-d_R(r)\) retains half the lower bounds in (RL6), since \(r\rho_R\le c_0 R^3\) and \(\rho_R=o(R^2)\).

Set \(H_*=H+W_0\) at the outer split from [KT §4](../dimensions_20261227/kernel_anytime.md), with \(W_0\) greater than the head and correction widths as there. In each state use
\[
   (H_{\ell,\zeta,g}u)_q=
       w_\omega(q+\zeta)\exp[-F(q)/2+B_{\ell,\zeta,g}]
       \mathbf1_{\{\|q+v\|_\infty>H_*\}} u_{q+v}.                 \tag{RL7}
\]
For a degree-zero origin no positive history has that same state. Indeed the top even-degree terms of any nonempty sum have positive leading part. Its normalization is one and it has no low-frequency incidences because the window starts far enough above \(H_*\), taking the ramp start \(R_0\) of RM larger by a fixed factor if necessary. For any other state (RL6) implies the coefficient bound \(e^{-cR^2}\) everywhere on the profile. More precisely it is \(O(e^{-c|q+v|^2})\) and, if \(|q+v|<c_4 R\) for small \(c_4>0\), it is \(O(e^{-cR^3})\). These bounds hold before applying the indicator.

Under a direct update the unmasked scalar coefficient to the new state is
\[
      \exp(B_{\ell,\zeta,g}-P_j(v)/2-B_{\ell+1,\zeta,g'})
           \ \le\ e^{-\rho_R}.                                  \tag{RL8}
\]
Appending the update to the maximizing history in (RL5) proves this bound. When the source is of degree zero the additional factor \(e^{-c_0R^2}\) is also present. A copy of the same state from an earlier depth to a later depth has scalar ratio at most one by monotonicity. This is important for adjoint transport.


## 3. The Hermitian recurrence without a layer-by-layer loss

Use depth zero for the ordinary Fourier synthesis \(F_0\) of each window. At each positive depth \(\ell\) include the signed-copy rows of the block \(a_\ell F_\ell H_{\ell,\zeta,g}\) with
\[
                     a_\ell=R^{-B_*}\quad(\ell\ge1),\qquad a_0=1 .
\]
Here \(B_*>0\) is a fixed large constant. All copies share that scalar amplitude. The same basis and frame are used for each step. At each scale the number of states, depths and slots is polynomial in \(R\), by CU §1 and (RL3). The first Gram matrix contributed by one block is diagonal by unitarity and the single input per nonzero raw slot. The weighted Gram from a signed pair vanishes. Summing over all scales with an incidence at frequency \(p\) costs at most
\[
                  C\sum_{R\ge c |p|^{1/t}} R^{C_3-2B_*}.
\]
Here \(a<t\) and the scales grow at least geometrically. Take \(B_*\) sufficiently large and \(H\) large afterwards, so the entire cost is at most \(\nu b_p^2/8\) using the polynomial bound on \(b_p^{-1}\) in RM §2. Where \(b_p=0\), (RL7) is zero. This choice works before the final Gram corrections and simplex groups and is independent of the subsequent reservoir placement.

Fix a step \(j\) and suppress it. Use the real observed basis on the high Fourier space. At positive depths the scalar tuples of each signed copy are constant over slots. Write \(D\) for the matrix with rows \((1,\pm c_0' e_i)\), where \(c_0'>0\) is the allowed tuple amplitude of KT. It has full column rank. Take
\[
                         T=(D^*D)^{-1}D^*,\qquad \mathcal P=DT .
\]
Then \(TD=I\), and \(\mathcal P\) is an orthogonal projection. This choice replaces the first signed-pair inverse for the unit entry. At the root the phase tuple still depends on the slot. The symbol \(\mathcal F\) denotes the full feature matrix in RM §4 and \(\mathcal G\) its target.

Install all direct couplings and incoming-adjoint cancellations as in RM §4, at first using the direct transfer (RL8) even at masked slots. In other words the incoming equations use the actual masked rows, and the requested direct term is its scalar coefficient times its **destination** masked raw matrix. The difference from the actual desired direct term is retained as a new residual. We treat this residual in Section 5. At positive depths every such direct requirement is a raw successor multiplied by a slot-independent copy-column coefficient matrix. Resolve it with \(T\), and use the slot factor \(U_\ell\) and its adjoint as before. On the first edge the direct coefficient is constant as well. Incoming adjoints from the root at the next step act via the identity \(U_0^* F_0=F_1\) on a cyclic shift in raw slots. The shifted profiles and inputs are precisely the degree-zero origins \((0,\zeta)\) with profile \(w_\omega(q+\zeta)\). Their mask is one on support by the low split. All these contributions are included in the next layer. Real cosine and sine letters give fixed linear combinations of these shifts.

Here is a uniform bound for the remaining recursion. On an edge from a positive-depth state \(g\) to a state \(h\) one step later, strip off \(U_\ell\) and write the copy coefficient as \(X_\ell(g,h)\), including the offset \(\zeta\) in state names. Denote a missing block by zero. For \(\ell\ge2\) the incoming-adjoint cancellation has exactly the form
\[
 X_\ell(g,h)=Y_\ell(g,h)
       -\frac{a_{\ell-1}}{a_{\ell+1}}
            e^{B_{\ell-1,h}-B_{\ell+1,h}} X_{\ell-1}(h,g)^*\mathcal P ,
                                                                  \tag{RL9}
\]
where \(Y\) is the resolved direct coefficient. Indeed \(U_{\ell-1}^*F_{\ell-1}=F_\ell\), the signed tuples are constant, and the two raw matrices of state \(h\) differ exactly by the normalization ratio, with the same mask. The scalar coefficient has modulus at most one. When a state is absent from the earlier list no returning term is needed. No sum over multiple incoming states occurs in (RL9), because a returning term is assigned back to its own earlier state. There can be only finitely many direct terms per ordered pair, so
\[
   \|Y_\ell(g,h)\|\le C R^{C_4}e^{-\rho_R},\qquad
   \max_{\ell,g,h}\|X_\ell(g,h)\|\le C R^{C_4}(1+L)e^{-\rho_R}.
\]
Only the first two edges incur the potentially polynomial loss from \(a_0=1\) and the bounded root tuple. All couplings are therefore smaller than any inverse power of \(R\), even for \(t\) very close to three. All state displacements in (RL9) are generator moves or their reverses, with the fixed first-reversal exceptions. The row and column degrees are uniformly bounded.

We record a stronger estimate needed at a terminal slot. Every edge with a degree-zero state at either end has norm \(O(e^{-cR^2})\). Directs into degree zero are impossible and directs out of degree zero have the extra bound from (RL8). The first reversal also has this extra bound. Then (RL9) preserves it, decreasing \(c\) if necessary. At depth \(L\), after cancellation by \(U_{L-1}^*F_{L-1}=I\), each entry of the feature matrix and remaining requirement belongs to a frequency within a fixed distance of \(p=q+v\). The requirement at that index satisfies
\[
  C e^{-c|p|^2}\quad\text{except that an incoming degree-zero term may use }
                        C e^{-c R^2},\quad |p|\le C R^a .         \tag{RL10}
\]
Indeed a direct requirement at the actual last slot uses the true half multiplier there, and incoming terms with positive-degree state include the raw factor in (RL6). When \(|p|<c_4 R\) all contributions are \(O(e^{-cR^3})\), with \(c_4\) sufficiently small. For the direct term this uses its positive-degree source. There is no unmasked degree-zero incidence at such a slot. These bounds refer to all targets still to be handled.


## 4. Reservoir weights adapted to the frequency

Choose the beginning height \(s_0(R)=\lceil20\sqrt d\,R^a\rceil\) of RM §5, retaining its line paths and (RM5). Now every circuit location \(y\) has potential \(D(y)\le C R^A\) by (RL3). Continue to use the location law \(\mu(y)\) and geometric walk of RM for the low and mean channels. For **ordinary corrections and simplex groups only**, replace the replication factor on \(\mathcal R_p\) by
\[
 \begin{split}
    \Phi(p)&=\big(\|p\|_\infty-H_1\big)_+^\beta,\\
    u_p(y)&=\mathbf1_{\mathcal R_p}(y)
                  \exp\big[-c_\mu(D(y)-\Phi(p))_+\big],\qquad
    \theta_p(y)=u_p(y)/\|u_p\|_2,\qquad c_\mu=-\tfrac12\log\rho .
 \end{split}                                                      \tag{RL11}
\]
Here \(\theta_p(y)\) is a replication factor distinct from the angle in KT, and \(H_1=C_5(1+H)\) is the fixed multiple used in the clipping of RM §5. Take \(C_5\) fixed sufficiently large. The anchor at \((0,0,p)\) and lattice ball counts give
\[
             e^{-C(1+|p|)}\le \|u_p\|_2\le C(1+|p|)^C .
\]
At \(\|p\|_\infty\le H_1\) the factor is exactly \(\sqrt{\mu(y)}\) everywhere. At bounded distances in space and in frequency, on the respective supports every ratio of these factors is bounded by
\[
                     C\exp\big(C(1+|p|)^{\beta-1}+C(1+|p|)\big).
                                                                  \tag{RL12}
\]
This follows from the finite-difference bound for \(\Phi\), the Lipschitz property of \(D\) and the norm bounds. The exponent is \(o(|p|^2)\). On points of the same sheet use the sharper fixed ratio at bounded spatial displacements.

The ordinary simplex groups are already present at **every** location for a fixed-width shell \(\|p\|_\infty=H_*+O(1)\), with total squared amplitude proportional to \(b_p^2\mu(y)\) there. Use them also for the couplings of Section 5. All shell frequencies used are outside the boundary head, so \(b_p=1\) there for large \(H\). Choose the shell width larger than \(2J_0+2\), and \(W_0\) large enough that the whole shell satisfies these assertions. These choices are independent of the scales of the circuit. There are polynomially many such frequencies in \(1+H\). Increase the ramp start multiplier of Section 2 so that \(c_4 R\ge 4\sqrt d\, H_1\) on every active scale. The factor \(c_4\) can be fixed in (RL6) before this choice.

## 5. Removing the new interior mask errors

Consider a direct update at an internal block. Its target uses the masked source slot at \(p=q+v\); (RL8) times the actual successor uses the masked destination at \(p+s'\). They differ only if one of these is inside the sup-norm box through \(H_*\) and the other outside. In that event both indices are in the fixed shell of Section 4. Since \(|p|<c_4R\), the source history, even before its mask, has magnitude \(O(e^{-cR^3})\) by (RL6). It cannot be a degree-zero origin. Thus the entire remaining requirement in each positive internal block, for a shell target frequency \(p'\), is of the form
\[
                 E_{\ell,\cdot}= F_\ell e_{q_0}\,c,
         \qquad \|c\|\le C e^{-c'R^3},\qquad
                 q_0=p'-v-s'.                                  \tag{RL13}
\]
There is one such term for each relevant shift and signed copy. Here \(c\) is a row in the \(1+m_0\) feature columns for \(p'\). We use the ordinary complex calculation before realification. The same proof treats a missing or zero component as a zero term.

Fix this frequency \(p'\), copy, state and offset through all later depths. At a circuit row with slot \(u\), depth \(l\) and this fixed state and copy write \(A_{l,u}\) for its full feature row in \(\mathcal F\). At every such slot choose the simplex group \(r(l,u)\) of frequency \(p'\) at exactly that location. Its feature block at \(p'\) is an invertible square matrix \(R_{r(l,u)}\). These groups can coincide and may be used repeatedly. Because the copy tuple is constant and the states are nested,
\[
  A_{l,u}=\alpha_l\sum_{u'} U_l(u,u') A_{l+1,u'},\qquad
             \alpha_l=e^{B_{l,g}-B_{l+1,g}}\le1
                             \quad(l\ge\ell).                    \tag{RL14}
\]
This identity involves the very same state, with the same mask. It is not a direct heat update.

For an edge from any circuit row \(i\) to such a group \(r\), specifying a row \(Z\) means adding the coupling \(Z R_r^{-1}\) and its adjoint. Its direct contribution on \(i\) equals \(Z\) at the desired frequency. Its adjoint contributes the matrix \(Z^* A_i\) to the corresponding group charge, meaning the group equation left multiplied by \(R_r^*\).

Install \(Z=E_{\ell,u}\) from each starting row to its own group. For every later transfer set
\[
            E_{l+1}=\alpha_l U_l^* E_l .
\]
For each \(u,u'\) add the two opposite rows from circuit row \((l+1,u')\),
\[
 \begin{array}{ll}
   -\alpha_l\overline{U_l(u,u')} E_{l,u} &\text{to }r(l,u),\\
   +\alpha_l\overline{U_l(u,u')} E_{l,u} &\text{to }r(l+1,u').
 \end{array}
\]
All these extra direct contributions sum to zero at their source. By (RL14) the negative group contributions cancel exactly the previous charge \(E_{l,u}^* A_{l,u}\) at the old group. Summing the positive ones leaves the charge \(E_{l+1,u'}^* A_{l+1,u'}\) at the new group. When groups coincide this is simply addition of matrices in the same equation. Every spatial displacement is bounded by the slot rule of RM §3 with fixed state. The use of the **conjugated** entries in the direct rows is needed for the adjoint cancellation.

At the end,
\[
               E_L=\left(\prod_{l=\ell}^{L-1}\alpha_l\right)
                                                   e_{q_0}c
\]
by \(U_l^* F_l=F_{l+1}\) and \(F_L=I\). The terminal feature row there has only the raw input \(q_0+v=p'-s'\), or is zero. Consequently every remaining group charge is between frequencies at bounded distance in the shell. This is the reason for moving transpose charges before applying any reservoir estimates.

At all stages the rows \(E_l\) have norm at most \(C e^{-c'R^3}\) by unitarity and the bound on \(\alpha_l\). The inverse simplex matrices at these locations have norm at most a polynomial in \(H\) times \(\exp(CR^A)\), since \(D(y)\le C R^A\) and the shell has full replication. Any bounded number of these losses is absorbed by the cubic decay, as are the polynomial counts of terms, updates and slots at one scale. Therefore the installed operator has norm smaller than every inverse power of \(H\), and the residual group charges just found are bounded by \(C e^{-c''R^3}\mu(y)\), including after summing within the scale. This solves every interior discrepancy with no new spatial variable.


## 6. Finishing the weighted Hermitian equations

The near compression and the outer target \(\mathcal G\) of RM §6 still apply. All rows meeting the near split have common replication \(\sqrt{\mu(y)}\). In particular no new circuit incidence touches a near column because of (RL7). The ordinary and compressed Gram identities hold with all the normalized replications (RL11), so \(\mathcal F^*\mathcal G\) is Hermitian as before. Every installed coupling so far is Hermitian and the internal requirements have been met. The additional shell charges are already on simplex groups.

Use \(R_{p,y}\) for the feature matrix of the simplex at \(y\in\mathcal R_p\). On its positive-amplitude support,
\[
      \|R_{p,y}^{-1}\|\le C(1+|p|)^C/\theta_p(y),\qquad
               \|R_{p,y}\|\le C\theta_p(y).
\]
Choose once a power \(\lambda\) with
\[
                  \max(1,\beta-1)<\lambda<2/a
\]
by (RL3). In particular \(\lambda<2\). At every remaining nonreservoir row \(i\) with demand at \(p\), choose a nearby group at \(y'\in\mathcal R_p\). All frequency indices in its feature row and in that demand differ by a bounded amount. The required proximity follows from the finite-width shift rule for replicated rows and from (RM5) for terminal raw rows. We claim
\[
 \begin{split}
     \|\mathcal H'_{i,p}\|&\le C e^{-c|p|^\lambda}\theta_p(y'),\\
     \|\mathcal F_i\|&\le
          C\exp\big(C(1+|p|)^{\beta-1}+C(1+|p|)\big)\theta_p(y').
 \end{split}                                                     \tag{RL15}
\]
For replicated rows this is (RL12) and the Gaussian multiplier estimate, adjusting constants. For terminal rows with \(|p|\ge c_4R\) the inequality \(\Phi(p)\ge c R^\beta\) puts every such \(y'\) inside its plateau, by \(\beta>A\), so \(1/\theta_p(y')\) is at most polynomial in \(|p|\). Use the bounded feature norm and (RL10) with \(a\lambda<2\). For \(|p|<c_4R\) the demand and **every nonzero feature** at this terminal row have norm \(O(e^{-cR^3})\) by (RL6), with a fixed decrease of \(c_4\) to allow all the bounded relative shifts. Dividing by \(\theta_p(y')\) costs at most \(C(1+|p|)^C\exp(CR^A)\). This proves (RL15).

Couple the row to the group by \(\mathcal H'_{i,p} R_{p,y'}^{-1}\) and its adjoint. The couplings are bounded by \(Ce^{-c'|p|^\lambda}\). The resulting residual \(\mathcal H''\) is supported entirely on simplex groups. The estimates (RL15) and (RL12), and \(\lambda>\max(1,\beta-1)\), now imply
\[
         \|T_{(p,y),q}\|\le C e^{-c|p|^\lambda}\theta_p(y)^2,
               \qquad T_{(p,y),q}=R_{p,y}^*\mathcal H''_{(p,y),q},
                        \qquad |p-q|\le C .                       \tag{RL16}
\]
This includes existing group requirements, which carry their own half heat, and the shell corrections of Section 5, which are bounded by \(C e^{-c'R^3}\mu(y)\) with \(|p|=O(H)\) and \(R\ge cH\). The counts of contributing channels per location are polynomial in \(1+H\). Every nonzero outer requirement has \(|p|\ge cH\), so these factors are absorbed uniformly.

The same-route estimate replacing the last sum of RM is
\[
             \sum_{y:\,w\text{ visited}} u_p(y)^2
                  \le C(1+|p|)^C e^{C(1+|p|)}\,
                     \exp[-2c_\mu(D(w)-\Phi(p))_+] .             \tag{RL17}
\]
Indeed for a path satisfying (RM7), if \(D(w)\ge\Phi(p)\) then
\[
  (D(y)-\Phi(p))_+\ge D(w)-\Phi(p)+c_1 |y-w|_1-C(1+|p|).
\]
Sum the exponential over lattice displacements. If \(D(w)<\Phi(p)\), use the bound on \(\|u_p\|_2^2\) from Section 4. The same estimate holds for paths that initially move from one of two nearby lists to the other, alternate the two lists and erase loops as in [CR §5](../equivalence_20261227b/compact_reservoirs.md), because their potential inequality uses only a bounded extra displacement. For a path beginning on the \(q\)-list in a pair \(p,q\), divide by \(\|u_q\|_2^2\) and use the version with \(\Phi(q)\). At the endpoint or visited position, (RL12) compares the corresponding exponential weights, also when \(w\) lies on just one sheet, since the formulas for the weights with the indicators removed extend everywhere.

For each pair route the charges (RL16) toward a common root along these paths. Their sums with the adjoint signs are zero from Hermiticity of \(\mathcal F^*\mathcal H''\). The total absolute flow on an edge from a \(p\)-vertex at \(w\) to a \(q\)-vertex at \(z\) is bounded by
\[
                   C e^{-c'|p|^\lambda} \theta_p(w)\theta_q(z)
\]
by (RL17) and (RL12), reducing \(c'\) to absorb the lower powers in (RL12). This estimate gives absolute convergence, the divergence equations and, on conjugating by \(R_{p,w}^{-*}\) and \(R_{q,z}^{-1}\), a superpolynomially small Hermitian correction. For \(p=q\) use the same paths for the skew parts, keeping the Hermitian parts on the diagonal. This proves the required high equations. Since the number and sizes of state copies at any location are still polynomial in \(1+H\) and displacements are bounded independently of \(H\), all operator norms satisfy the required superpolynomial bound after the common low threshold is chosen large.

## 7. Stochastic realization and rates

The plateau weights were used in high frame coordinates only. The law of the sites, the location walk, the conditional head fractions and the bounds on conditional labels are exactly those of RM §6. In particular the comparability of **stationary** masses on every required displacement does not involve \(\Phi(p)\). Thus the bracket argument there gives positive reversible half-steps, and squaring yields the claimed exact all-order comparisons and the prescribed cutoffs. The principal Fourier rows have the original profiles. Nonprincipal weighted Gram estimates and the phase commutator calculation of RM §6 give (RL1)–(RL2) with no loss of the singular-value exponent. This proves Theorem RL. \(\square\)

The cost at \(m+2\) in (RL1) depends on having reserved *different* slot boxes for every window of a scale in the auxiliary \(z\)-coordinate, even though only one window mixes at a time. Sharing those boxes by depth separation improves (RL1) whenever the total offset condition is binding.
