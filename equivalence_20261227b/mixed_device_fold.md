# A bounded-fibre folding of two indices into three with variable width

**Lemma DF.** There is a map \(F:\mathbb N_0^2\to\mathbb Z^3\) with uniformly bounded fibres and a uniform bound on the sup distance of images of nearest neighbors, satisfying
\[
                 \|F(u,m)\|_\infty\le
     C\left[\sqrt{1+m+u}+u^{2/3}(1+m+u)^{1/6}\right].            \tag{D13}
\]
The last exponent is important. The row index can exceed the desired spatial radius when the other index is small. A separate square-root fold in each variable would use a fourth coordinate.

**Proof.** Put \(p=1+m+u,\ s=\sqrt p,\ w=\lfloor s\rfloor\). For \(w^2\le p<(w+1)^2\) define
\[
   Z(p)=
    \begin{cases}
        p-w^2 & w\ \text{even},\\
        (w+1)^2-p & w\ \text{odd}.
    \end{cases}
\]
This function has absolute slope one on each interval, with jumps of size two at the joins after even \(w\) and zero at the other joins. In particular its differences over unit integer changes are bounded by three. It satisfies \(0\le Z(p)\le2w+1\).

Take a continuous piecewise-linear function \(X:[0,\infty)\to[0,\infty)\) whose values at even integers are zero and at each odd integer \(j\) are \(j^2\). On each unit interval
\[
    c(1+t)^2\le |X'(t)|\le C(1+t)^2,\qquad
                X(t)\le|X'(t)|
\]
on its interior, using fixed absolute constants. Define the increasing parameter
\[
          t=\begin{cases}u/s,&u\le s,\\ (u/s)^{1/3},&u\ge s.\end{cases}
\]
In particular \(t\le s^{1/3}\). Set
\[
                     F(u,m)=
                   \big(\lfloor sX(t)\rfloor,\ w,\
                              \lfloor st+Z(p)\rfloor\big).       \tag{D14}
\]
The size estimate follows from \(s(1+t)^2\le C(s+u^{2/3}s^{1/3})\).

First regard \(u,p\) as independent real variables with \(0\le u\le p,\ p\ge1\). At fixed \(p\), the derivative of \(sX(t)\) in \(u\) is 1 on \(0\le t\le1\) and \(X'(t)/(3t^2)\) for \(t>1\), bounded above in modulus and bounded away from zero on each branch. The derivative of \(st\) in \(u\) is bounded by one. At fixed \(u\) and \(t>1\),
\[
           \partial_p(sX(t))=(X(t)-tX'(t)/3)/(2s),\qquad
                  \partial_p(st)=t/(3s) .
\]
The first is bounded since \((1+t)^3\le C s\). For \(t\le1\) both functions are simply \(u\). Continuity at changes of branch, and the bounds for \(Z,w\) under unit integer steps of \(p\), prove the claimed displacement in the original variables. When increasing \(u\) by one one can first increase \(p\) and then \(u\).

Fix a triple of integer output coordinates \((x,w,z)\) in the image. Then \(s\in[w,w+1)\), and the third coordinate implies
\[
                        z-2w-1\le st<z+1 .
\]
Since \(t\le (w+1)^{1/3}\) and \(z\le(w+1)^{4/3}+2w+1\), the possible \(t\)'s lie in an interval of bounded length, independently of the output. They meet only boundedly many unit branches of \(X\).

Fix one branch. For two preimages there use subscripts 1 and 2. We have \(|s_1 X(t_1)-s_2 X(t_2)|\le1\). By constant slope on the branch and \(X/|X'|\le1\),
\[
         |t_1-t_2|\le (1+|s_1-s_2|)/w .
\]
It follows that
\[
 \begin{split}
  |s_1 t_1-s_2 t_2|
     &\le 2+\big(2+(w+1)^{1/3}\big)|s_1-s_2|\\
     &\le 2+\frac{2+(w+1)^{1/3}}{2w}|p_1-p_2|.
 \end{split}
\]
The two \(p\)'s are in the same interval of \(Z\), so \(|Z(p_1)-Z(p_2)|=|p_1-p_2|\). Equal third output coordinates give \(|p_1-p_2|\le1+|s_1t_1-s_2t_2|\). For all sufficiently large \(w\) this bounds \(|p_1-p_2|\) by six. Small \(w\) allow only boundedly many integer pairs. For each fixed \(p\) and branch, the lower derivative bound of \(sX(t)\) in \(u\) and the first output coordinate bound the number of possible integer \(u\)'s by an absolute constant. The fibre is uniformly bounded. \(\square\)

For a lattice realization, the finite displacement constant here can be reduced to one cell step by dividing the three output coordinates by a sufficiently large fixed integer and taking floors. This only changes the fibre bound by a fixed factor. In applications to the [joint upper theorem](mixed_device.md) this same integer is also used to keep exponential decay faster than the inverse square root of the chosen stationary masses.

## Extension to any integer \(h\ge2\)

There is a bounded-fibre, bounded-displacement map \(F_h:\mathbb N_0^2\to\mathbb Z^{h+1}\) with
\[
           \|F_h(u,m)\|_\infty
               \le C_h\left[(1+m+u)^{1/h}
                          +u^{2/3}(1+m+u)^{1/(3h)}\right].       \tag{D15}
\]
Here are the changes in the proof. Keep \(p=1+m+u\) and now put \(s=p^{1/h}\), \(w=\lfloor p^{(h-1)/h}\rfloor\), \(a_j=\lceil j^{h/(h-1)}\rceil\). For \(a_w\le p<a_{w+1}\) define \(Z(p)\) alternately as \(p-a_w\) for even \(w\) and \(a_{w+1}-p\) for odd \(w\). The length of the interval is \(O_h(s)\). Two successive lengths differ by \(O_h(1)\) since the function \(x^{h/(h-1)}\) has bounded second derivative on \(x\ge1\). Consequently the changes of \(Z\) over integer steps are bounded. Keep \(X,t\) as before with the new \(s\). Use
\[
      F_h(u,m)=\big(\lfloor sX(t)\rfloor,\
             \gamma_{h-1}(w),\ \lfloor st+Z(p)\rfloor\big).
\]
Here \(\gamma_{h-1}\) is the injective nearest-neighbor enumeration in [FE Section 6](five_max.md), of radius \(O_h((1+w)^{1/(h-1)})=O_h(s)\). This gives (D15). At fixed \(u\) the derivatives in \(p\) of the first and last smooth expressions now use \(ds/dp=(h s^{h-1})^{-1}\), and \(t\le s^{(h-1)/3}\), giving the same uniform bounds. The remaining displacement estimates are unchanged.

For the fibre estimate, equality of the middle coordinates fixes \(w\), hence confines \(p\) to an interval of length \(O_h(s)\). Put \(s_*=a_w^{1/h}\), so \(s\asymp_h s_*\) and the variation of \(s\) on this interval is \(O_h(s_*^{2-h})\). The third output coordinate in the three-part expression fixes \(st\) up to \(O_h(s_*)\). Therefore \(t\) varies by at most
\[
      O_h(1)+O_h(s_*^{(h-1)/3+2-h-1})=O_h(1).
\]
On a fixed branch the first coordinate bounds \(|t_1-t_2|\le (1+|s_1-s_2|)/s_*\) as before. Then
\[
  |s_1t_1-s_2t_2|\le
           C_h+C_h(1+s_*^{(h-1)/3})s_*^{1-h}|p_1-p_2|.
\]
The second coefficient tends to zero. Comparing the last output coordinates now bounds \(|p_1-p_2|\) on that branch by a fixed constant. The derivative in \(u\) at fixed \(p\) is the same as in DF, giving the uniform fibre bound.
