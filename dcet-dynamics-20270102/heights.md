# One scalar on two spheres, four and six readings

**Four readings are sharp on open families in every dimension $N\ge3$.** In dimension four both spherical splits $2+2$ and $1+3$ work, with the common normalized inverse squared radii $(1/2,2)$ and amplitude ratio $1:1/4$. Start with §§1–2 and §§6–7. Five positive gap settings suffice by §8. Section 9 gives exact polynomial generation at every depth for any number of distinct first energies. Section 10 settles the two-circle order. The universal four-reading question above dimension two remains open.

For the distinct-energy problem in [the January note](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/distinct-heights.md), six scalar readings force the least smooth dimension, with arbitrary competitors. This includes coincidences among the quadratic energies, equal gradient scales and equal amplitudes. A four-reading test leaves a single unknown quadratic defect. Its exact equations, including its Rayleigh quotient, are derived below. Six readings give two extra first-order equations for this defect and force it to vanish except possibly in the equal-scale equal-amplitude case, where a pole argument still gives the sharp dimension.

## 1. Normalization and recorded vectors

Let $x=a y_1$, $y=c y_2$ for the two unit heights of the independent sphere factors of dimensions $m,n\ge1$, with amplitudes $a,c>0$. Denote the original positive generator by $L_0$ and the inverse squared radii by $w_0,v_0$. Thus the first energies are $m w_0,n v_0$, assumed distinct. Our single scalar is $f=x+y$, or a known nonconstant affine likelihood encoding. Divide $L_0$ and its gradient pairing by $\sqrt{w_0v_0}$, so in these units
$$
 wv=1,\quad \lambda=mw,\quad \mu=nv,\quad
 b=w-v,\quad d=\mu-\lambda\ne0,\quad N=m+n,\quad M=N-bd=mw^2+nv^2.
$$
For algebraic convenience multiply the normalized generator and gradient pairing further by $w+v$. Write $L$ for this last positive generator, $\Gamma$ for its gradient pairing. These common changes of units do not change any dimensions. Put
$$
 g=w x-v y,\qquad
 C=(w+v)(w a^2+v c^2),\qquad B=(w+v)(w^2a^2-v^2c^2),\qquad K=C+bB.
$$
On both the product and any smooth competitor matching all pair gaps, $x,y$ are the two projected spectral components of $f$. This follows by uniqueness of the finite spectral measure of the pair correlation. In particular
$$
                    Lf=N f-dg,\qquad Lg=M g-d f.                \tag{H1}
$$
All rescaled pairings and generator identities use these same units. The product has
$$
 \Gamma(f,f)=C-f^2-g^2,\quad
 \Gamma(f,g)=B-2fg-bg^2,\quad
 \Gamma(g,g)=K-f^2-2bfg-(1+b^2)g^2.                             \tag{H2}
$$

Compare stationary mixed positive-gap readings through order $2j$. The closed linear spans of scalar word vectors of depth at most $j$ agree isometrically by reversal and concatenation. Arbitrary spectral factors at each seam are permitted by the heat spectral calculus or finite interpolation on reached inputs. On the product every depth has only finitely many energies by the product polynomial action. The Gram comparison therefore identifies exactly these finite spaces on both models, intertwining spectral factors, and intertwining $M_f$ up to the next available depth. Equivalently take the argument of [F1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/finiteband.md). These statements use only positive gaps. Analytic continuation on each positive gap and strong continuity at zero recover coalesced gaps. All comparisons apply to smooth ordinary heat on closed connected manifolds with probability volume.

Define on either model
$$
                 R=C-f^2-\Gamma(f,f),\qquad D=R-g^2 .
$$
On the reference $R=g^2$. The point of this particular quadratic is that its **multiplier** has scalar cost two by the double commutator, even though the separate spectral components $x,y$ are known initially only as vectors. On any competitor $R$ itself transfers at depth two. Products $f^2,fg,R$ are the images of the three binary quadratic monomials. At depth three the cubic monomials transfer to
$$
                         f^3,\qquad f^2g,\qquad fR,\qquad gR .   \tag{H3}
$$
Here $gR=M_Rg$. No spectral separation of the quadratic or cubic energies is needed.

## 2. What is fixed at four readings

At depth two, applying $L$ to $fg$ and $R$ gives the following pointwise identities on the competitor. Define $H=LD$ and $K_0=K-f^2-2bfg-(1+b^2)R$. Then
$$
 \begin{aligned}
 \Gamma(f,f)&=C-f^2-R,\\
 \Gamma(f,g)&=B-2fg-bR+dD/2,\\
 \Gamma(g,g)&=K_0+H/2-MD,\\
 LR&=2M R-2d fg-2K_0 .
 \end{aligned}                                                   \tag{H4}
$$
For example $L(fg)=(Lf)g+fLg-2\Gamma(f,g)$ contains $-dg^2$ in the first term whereas its transferred reference expression has $-dR$. This accounts for the $dD/2$ in (H4). The third equation follows from $L(g^2)=2gLg-2\Gamma(g,g)$ and the last. It is precisely the unobserved equality $D=0$ that would recover the two separate spherical gradient equations.

At four readings the untransferred fourth moments can be expressed in terms of $T=\int D^2$. With $J=N+6$,
$$
 \begin{aligned}
  &\int D=\int f^2D=\int RD=0,\\
  &\int fgD=\frac{d}{2J}T,\\
  &\int |\nabla D|^2=
       \left(\frac{4M}{3}+\frac{4bd}{J}-\frac{4d^2}{3J}\right)T .
 \end{aligned}                                                   \tag{H5}
$$
For the direct four-reading calculation return temporarily to the normalized generator before multiplying by $w+v$. Write $D_0=D/(w+v)^2$, and write $X=x^2+D_0$, $Y=y^2+D_0$, $Z=xy-D_0$ for the transferred products. These identities follow from $f^2,fg,R$ by the linear change of coordinates. They have centered energies
$$
              q=2(\lambda+w),\qquad r=2(\mu+v),\qquad s=\lambda+\mu ,
$$
respectively, and the three centered vectors are orthogonal even at coincidences. Put $\alpha=\int XD_0$, $\beta=\int YD_0$, $\gamma=\int ZD_0$, $t=\int D_0^2$, $p=\int D_0 LD_0/(w+v)$ in terms of our final $L$. Then
$$
 \alpha+\beta+2\gamma=0,\quad
 p-4\lambda t/3=2(q-4\lambda/3)\alpha,\quad
 p-4\mu t/3=2(r-4\mu/3)\beta,                                   \tag{H6}
$$
and
$$
 q\alpha-s\gamma-p=(\lambda+\mu/3)(\alpha-\gamma-t).
$$
Indeed $\int f^2D=0$ follows from matching $\int (fg)^2=\int f^2R$. For the other equations use the integrated eigenfunction identities for $x^2$ against $x^2$ and $xy$. The first energy pairing has value $4\lambda\int x^4/3$, the second $(\lambda+\mu/3)\int x^3y$, by integration by parts. Subtract their product-model values and use $x^2=X-D_0$, $xy=Z+D_0$. The $y$ equation is identical. The determinant in the displayed order on $(\alpha,\beta,\gamma,p)$ is $-8J/3$. These equations yield
$$
             (\alpha,\beta,\gamma)
                     =\frac{dt}{J}\big(v,-w,(w-v)/2\big) .
$$
They give (H5) after rescaling. In particular
$\int RD=(w+v)^2(w^2\alpha+v^2\beta-2\gamma)=0$.


## 3. The transport identities at six readings

Assume now six-reading agreement. At depth three use (H3). In the expressions for $L(fR)$ and $L(gR)$ one must replace reference $g^2$ by $R$ and $g^3$ by $gR$, keeping all coefficients. Since $L(fR)=(Lf)R+fLR-2\Gamma(f,R)$, and similarly for $gR$, this gives
$$
 \begin{aligned}
 \Gamma(f,R)&=2(B-bR)g-4fR,\\
 \Gamma(g,R)&=2g K_0+(d-6b)fD .
 \end{aligned}                                                   \tag{H7}
$$
For the second line, the coefficient of $fg$ in $LR$ is $4b-2d$, so the actual $gLR$ differs from its transferred expression by $-(4b-2d)fD$. Also $2gK_0$ differs from its transferred expression by $4bfD$. Subtracting the gradients of $g^2$ using (H4) gives
$$
 \boxed{\begin{aligned}
   \Gamma(f,D)&=-(4f+dg)D,\\
   \Gamma(g,D)&=-g H+((d-6b)f+2Mg)D .
 \end{aligned}}                                                   \tag{H8}
$$

We give a moment calculation that excludes nonzero $D$ when $b\ne0$. It uses only integration by parts, positivity and (H1)–(H8). In particular it needs no curvature bounds. Use the real moments
$$
 A=\int fgD=\frac{dT}{2J},\qquad
 P=\int f^2D^2,\quad Q=\int fgD^2,\quad G=\int g^2D^2,
$$
$$
 S=\int RD^2,\qquad V=\int fgRD,\qquad U=\int f^3gD .
$$
The following scalar identities will be used:
$$
 \begin{aligned}
 BA&=bV, &\qquad \int R^2D&=0,\\
 CT&=(J+3)P+dQ+S, & (J+2)U&=2AC+dP/2-2V,\\
 0&=3BT-3dG/2-(J+4)Q-3bS+(J+4)V,\\
 0&=-BT+3dG/2+(J+4)Q+(b-d/2)S .
 \end{aligned}                                                   \tag{H9}
$$
The two remaining linear equations are
$$
 \begin{aligned}
 0={}&-5KT+5P+(d-2b)Q+(5b^2-bd+N+5)S-8bV,\\
 0={}&4AK-BT+(d/2-b)P+bS-4U+(-4b^2+bd-J)V .
 \end{aligned}                                                   \tag{H10}
$$
A positive square gives a further sign constraint,
$$
             \int |2D\nabla g-g\nabla D|^2=12(2b-d)V.            \tag{H11}
$$

### 3.1. Derivation and reproducible elimination

Here are explicit reduction rules for checking these equations. For any polynomial integrand in $f,g,D,H$ use brackets for its integral **minus** its reference integral with $D=H=0$. Thus terms with a factor $D$ or $H$ already denote actual integrals. The depth-three Gram equalities imply the following reductions. Start with $Z=\int g^4D$. The even moments of positive weight up to six with no $H$ and no $D$ are
$$
 \begin{array}{c|rrrrrrr}
   & g^j&f g^{j-1}& f^2g^{j-2}&f^3g^{j-3}&f^4g^{j-4}&f^5g^{j-5}&f^6 \\ \hline
 j=2&0&0&0\\
 j=4&T&-A&0&0&0\\
 j=6&-2Z-G&-2V+Q&P&-U&0&0&0
 \end{array}
$$
where a row means the bracket of the indicated monomial. With a single $D$, the length-three list at weight four for $(g^2,fg,f^2)D$ is $(-T,A,0)$ and the length-five list at weight six for $(g^4,fg^3,f^2g^2,f^3g,f^4)D$ is $(Z,V-Q,-P,U,0)$. Also $\int D^3=S-G$. These reductions follow by expanding the products of the ten vectors
$$
                1,f,g,f^2,fg,R,f^3,f^2g,fR,gR .
$$
For example $\int f^2 R^2$ is a square norm of $fR$, and $\int f^2g^2R$ comes from pairing $f^2g$ with $gR$. Their difference gives $\int f^2 RD=0$.

For a variable $i=f,g,D$ and a polynomial $P_0$ put
$$
       E_i(P_0)=\left[P_0 Li-
           \sum_{j=f,g,D}(\partial_jP_0)\Gamma(i,j)\right]=0 .
$$
These equations hold by the chain rule and symmetry of heat, including on the reference. Use (H1), (H4), (H8) on the right. To eliminate $H$ paired with $f^j g^{4-j}$, use $E_D(f^j g^{4-j})$. Explicitly, for $k=4-j$,
$$
 (k+1)\int H f^j g^k=
 \int D\left[-j(4f+dg)f^{j-1}g^k+
                  k((d-6b)f+2Mg) f^j g^{k-1}\right].
$$
Zero prefactors mean that term is omitted. No $|\nabla D|^2$ occurs here.

1. With these rules $E_g(f^2g^3)=2(BA-bV)=0$. The two equations $E_f(fg^4),E_f(D^2f)$ then have left sides
$$
       -CT+(J+3)P+dQ-Z-G,\qquad -CT+(J+3)P+dQ+S.
$$
   Hence $Z=-G-S$ and $\int R^2D=0$. Use this substitution henceforth.
2. The remaining equations of (H9) are $E_f(Df^2g),E_f(Dg^3),E_f(D^2g)$ in order. The equations (H10) are $E_g(g^5)$ and $E_g(fg^4)$.
3. To check (H11), eliminate $\int g^2|\nabla D|^2$ by $E_D(Dg^2)$, and then eliminate $\int Hg^2D$ and $\int HD^2$ by $E_g(Dg^3)$ and $E_g(D^2g)$ respectively. The expanded square after reduction is
$$
 30KT-30P+(12b-6d)Q-6(5b^2-bd+N+5)S+(72b-12d)V .
$$
   Subtracting $-6$ times the first left side in (H10) gives (H11).

## 4. Positivity eliminates the defect at unequal scales

Suppose $D\not\equiv0$, hence $T>0$. We have $P>0$ as well. Indeed if $f$ vanished on an open set, (H1) and $d\ne0$ would give $g=0$ there and the nonzero eigenfunction $x$ would vanish there, impossible by unique continuation. The other positivity constraint needed is
$$
                         PG\ge Q^2.                              \tag{H12}
$$

Use the abbreviations
$$
       u=b/d,\qquad t=d^2,\qquad e=V/d,\qquad h=4u+1 .
$$
Here $t>0$ and $M=N-ut>0$. Equation (H9) gives
$$
        BT=2Jb e,\quad CT=(J+3)P+dQ+S,\quad
        hS=(2Jh+8)e,                                             \tag{H13}
$$
and (H11) gives $(2u-1)e\ge0$.

If $e=0$, (H11) gives $2D\nabla g=g\nabla D$ identically. Pairing with $\nabla f$ and using (H4),(H8) gives
$$
                       D(2B+(d-2b)R)=0 .
$$
Here $B=0$ by (H13). If $d\ne2b$ this forces $R$ to vanish on a nonempty open set. But $R$ is a finite spectral sum with nonzero mean. For such a sum, vanishing on a patch forces each energy component to vanish there by applying the powers of $L$ and inverting the Vandermonde system, contrary to unique continuation. The same argument handles $h=0$ since it implies $e=0$.

If $2u=1$, (H11) again gives the displayed pointwise relation, so $B=0$, hence $e=0$ by (H13) since $b\ne0$, and $S=0$. Substituting in the first equation of (H10) gives $dQ=-(J+2)P$. The last equation of (H9) now gives $tG=2(J+4)(J+2)P/3$. This violates (H12) since $2(J+4)<3(J+2)$ for $J>2$.

Assume now $b\ne0$ and $e h(2u-1)\ne0$. Eliminate $BT,CT,U$ from (H10) by (H9),(H13), obtaining
$$
 \begin{aligned}
 0={}&-5(J+2)P-(2u+4)dQ+[N+(5u^2-u)t]S-(10Ju^2+8u)te,\\
 0={}&(5/2-u)P+2dQ/(J+2)+(u+2/(J+2))S\\
     &\hspace{30mm}+[-J(2u+1)+tu+8/(J+2)]e .
 \end{aligned}                                                   \tag{H14}
$$
The determinant in $P,dQ$ is $-u(2u-1)$. Use $S=(2J+8/h)e$ and the last equation of (H9) for $G$. In terms of
$$
                  z=\frac{2e}{h(2u-1)}
$$
the solution is
$$
            P=\frac{zP_*}{N+8},\qquad dQ=-zQ_*,\qquad
            tG=\frac{zG_*}{3}.                                  \tag{H15}
$$
For clarity, the needed coefficient for $P$ is
$$
              P_*=-h(N+8)M-18N+(24u-12)t.                        \tag{H16}
$$
If $h>0$, then $z>0$ by (H11). For $u\le1/2$ the coefficient $P_*$ is strictly negative. For $u>1/2$ use $ut=N-M$, $h>3$, and $M=mw^2+nv^2\ge2\sqrt{mn}\ge2$. Then $P_*<-3(N+8)M+6N-24M<0$ as well. Both contradict $P>0$.

If $h<0$ write $s=-h>0$. Now $z<0$ and $P_*<0$. The other two combinations of the coefficients of (H15), obtained directly by substitution in (H14) and (H9), are
$$
 \begin{aligned}
 P_*-Q_*={}&2Ns+6N+\tfrac34(s+3)^2t,\\
 G_*-3(N+8)Q_*+(N+6)P_*={}&
 4N^2s+6N(N-2)+24Ns\\
 &+t\left(\tfrac74Ns^2+\tfrac{13}2 Ns
                 +\tfrac{27}4N+9s^2+13s-18\right).
 \end{aligned}                                                   \tag{H17}
$$
Both are strictly positive. For the second line this is direct when $N\ge3$; at $N=2$ one has $m=n=1$ and $d=-b$, hence $s=3$. Thus $Q_*<P_*<0$ and $G_*>3(N+8)Q_*$. Multiplying the latter inequality by the negative $P_*$ gives
$$
                  P_*G_*<3(N+8)P_*Q_*<3(N+8)Q_*^2,
$$
contrary to (H12),(H15). This proves $D=0$ whenever $b\ne0$. If $b=0$ but $B\ne0$, (H13) and $T>0$ contradict each other. The remaining case is exactly $w=v=1$ and $a=c$.

## 5. The balanced case and the smooth minimum

When $D=0$, (H4) reduces to the reference equations (H2). Inverting the linear change recovers
$$
 \Gamma(x,x)=(w+v)w(a^2-x^2),\quad
 \Gamma(y,y)=(w+v)v(c^2-y^2),\quad \Gamma(x,y)=0 .
$$
The eigen-equations and these pairings give a triangular operator on the polynomial spaces with strictly positive diagonal off the constants. Stationarity fixes the joint moments, compactness fixes the joint law, and invariance of these finite polynomial spaces fixes every mixed word. At a joint maximum $(a,c)$, attained by compactness and equality of the law, the pole argument in [the height theorem §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/height-selector.md) gives orthogonal Hessian ranges of dimensions $m,n$. Thus every competitor has dimension at least $N$.

In the balanced case $b=B=0$ let $f_0>0$ be the maximum of the nonconstant centered $f$. At any maximizing point (H7) gives $R=0$ because $\Gamma(f,R)=-4fR$. Thus $C=f_0^2$ by (H4). Use the metric corresponding to the current generator and denote the Hessian endomorphism of $f$ by $J_f$. We have $\nabla R=0$ there and
$$
                       J_R=-2f_0 J_f-2J_f^2 .
$$
Twice differentiating the pairing identity gives $J_fJ_R+J_RJ_f=-4f_0 J_R$. Thus the only possible eigenvalues of $J_f$ are $0,-f_0,-2f_0$. Denote the multiplicities of the two nonzero values by $n_1,n_2$. From (H1) and (H4), using $K=C$,
$$
               (n_1+2n_2) f_0=N f_0-dg,\qquad
               4 f_0^2 n_2=LR=-2d f_0g .
$$
Elimination gives $n_1=N$, already enough for the required lower bound. This balanced argument uses only the first equation of (H7) beyond the four-reading test. It does not assert equality of all higher words in this case.

Consequently **six scalar readings at mixed positive gaps suffice to force the exact least smooth dimension $m+n$** for all distinct first energies. A binary probability mark obtained by a known nonconstant affine encoding gives the same conclusion by taking marginals and linear combinations. For sufficiently small amplitudes, three readings fail when $N>2$ by the two-circle variance substitution in [distinct heights](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/distinct-heights.md).


## 6. Four readings are sharp on open families in dimension four

There is a stronger conclusion for the original four-reading question. The defect need not first be eliminated. **For both unordered decompositions $4=2+2=1+3$, four scalar readings force dimension four on a nonempty open family of choices of energies and amplitudes.** No assumption on spectral completeness, multiplicity or curvature of the competing manifold is required. A common explicit choice, in the normalization of §1, is
$$
          (w,v)=(1/2,2),\qquad (a,c)=(1,1/4),\qquad
                        (m,n)=(2,2)\text{ or }(1,3).             \tag{H18}
$$
A sufficiently small affine rescaling gives a legitimate binary likelihood with the same conclusion. Three readings fail by the two-circle substitution, so the minimum reading order here is exactly four. This section uses (H1) and (H4) only, together with one recorded norm. It is independent of the six-reading elimination in §§3–5.

### 6.1. A Hessian obstruction in arbitrary dimension

Take a point at which $|f|$ is largest. Negate $x,y,f,g$ simultaneously if necessary so that $f$ there is $F>0$. This preserves the identities in use and the recorded even moments. Write
$$
 z=g/F,\quad \rho=C/F^2,\quad q_0=b-d/2,\quad
 E=N-dz,\quad k=2+dz .
$$
The equations $\Gamma(f,f)=\Gamma(f,g)=0$ give
$$
     R=C-F^2,\qquad (B/C-q_0)\rho=2z-q_0+dz^2/2.                \tag{H19}
$$
The Hessian of $f$ has eigenvalues $-F\alpha_i$ with $\alpha_i\ge0$. For testing dimension at most $r$ we may pad with zero eigenvalues to length $r$. From $Lf$ and $LR$ in (H4) one obtains
$$
 \sum_i\alpha_i=E,\qquad
 \sum_i\alpha_i^2=H_*=
     N-2dz+M z^2+\tfrac12(N+M)(\rho-1-z^2).                    \tag{H20}
$$
Indeed $L\Gamma(f,f)=-2\operatorname{tr}(J_f^2)$ at a critical point by ordinary differentiation. Substitution of $\Gamma(f,f)=C-f^2-R$ gives $\operatorname{tr}(J_f^2)=F Lf+(LR)/2$. At this point $K_0=b(B-2fg-bR)=-bdD/2$, yielding (H20). Thus $E\ge0$ and $E^2/r\le H_*\le E^2$.

Differentiating the second pairing in (H4), using $\nabla R=0$ at this point, shows that if $\nabla g\ne0$ one of the $\alpha_i$ is $k$. In particular $H_*<k^2$ excludes this case. If $\nabla g=0$, put
$$
 u=g-q_0 f,\qquad
 A_*=(M+q_0d)z-(d+q_0N),\qquad B_*=(2+dq_0)z.
$$
There is a cancellation of the entire unobserved quadratic:
$$
      \Gamma(f,u)=B-q_0 C+q_0 f^2-2fg-dg^2/2 .                  \tag{H21}
$$
In variables $f,u$ the two partial derivatives of the right side at our point are $-F B_*$ and $-Fk$. Twice differentiating, using both criticalities, gives in an eigenbasis of $J_f$
$$
        (k-2\alpha_i)\frac{(J_u)_{ii}}F=B_*\alpha_i,
        \qquad \sum_i\frac{(J_u)_{ii}}F=-A_* .                 \tag{H22}
$$
Zero padding is harmless here, by padding the diagonal of $J_u$ as well. No simultaneous diagonalization has been assumed.

If $B_* k\ne0$ then no $\alpha_i$ is $k/2$. Thus the second criticality imposes the extra trace constraint
$$
                       A_*=B_*\sum_i\frac{\alpha_i}{2\alpha_i-k}.
                                                                     \tag{H23}
$$
These tests are algebraic even in arbitrary dimension. A further upper bound for $\rho$ comes from any recorded $\|f h\|_2^2/\|h\|_2^2\le F^2$ with $h$ in the span of $x,y$.

### 6.2. The three-dimensional competitor

Take $r=3$. Write $P=(E^2-H_*)/2$, $t=k/2$, and let $J_3$ be the product of the three $\alpha_i$. Their monic polynomial is
$$
                    p(T)=T^3-E T^2+PT-J_3 .
$$
The logarithmic derivative formula in (H23) gives
$$
         J_3=t^3-E t^2+Pt-
                  \frac{B_*t(3t^2-2Et+P)}{3B_*-2A_*}            \tag{H24}
$$
when the displayed denominator is nonzero. The necessary discriminant condition for three real roots is
$$
             \mathcal D=18EPJ_3-4E^3J_3+E^2P^2-4P^3-27J_3^2
                               \ \ge\ 0.                         \tag{H25}
$$

For (H18) we have $C=25/16$, $B=0$. Substitution gives the following two cases, in the order $(2,2)$ and $(1,3)$:
$$
 \begin{array}{c|cc}
      & (2,2)&(1,3)\\ \hline
 d & 3&11/2\\
 \rho &(3z^2+4z+6)/6&(11z^2+8z+17)/17\\
 E&4-3z&4-11z/2\\
 H_*&(129z^2-44z+96)/24&(319z^2-244z+136)/34\\
 3H_*-E^2 &(57z^2+148z-32)/8&(-143z^2+1528z-272)/68\\
 E^2-H_* &(87z^2-532z+288)/24&(3z-4)(473z-204)/68\\
 H_*-k^2 &-z(87z+332)/24&-z(1419z+1984)/68\\
 B_* &-7z&-171z/8\\
 3B_*-2A_*&-2(10z+9)&-(335z+184)/8 .
 \end{array}                                                    \tag{H26}
$$
In the first case the recorded bound with $h=x$ gives
$$
         F^2\ge 3/5+1/48=149/240,\qquad \rho\le375/149 .
$$
This excludes $z\le-8/3$, since there $\rho\ge25/9$. Now the signs of $E$, $3H_*-E^2$ and $E^2-H_*$ in the table force $1/5<z<2/3$. In the second case the same three signs alone force $9/50<z<1/2$. In both cases $k>0$, $H_*<k^2$, and both $B_*$ and $3B_*-2A_*$ are nonzero. Hence the criticality and division steps in (H22)–(H24) are justified.

### 6.3. Exact sign certificate

From (H24) the two discriminants (H25) are respectively
$$
 -\frac{(843z^2-388z+48)P_1(z)}{110592(10z+9)^2},
 \qquad
 -\frac{(17237z^2-3512z+272)P_2(z)}{1257728(335z+184)^2},
$$
where
$$
 \begin{aligned}
 P_1(z)={}&4093803 z^6-8877324z^5-16885220z^4+13123680z^3\\
          &+11628720z^2-5500224z+559872,\\
 P_2(z)={}&17640206793z^6+8501615056z^5-37298424720z^4\\
          &-5038982720z^3+21512118720z^2-6097247744z+469650432 .
 \end{aligned}
$$
The two quadratic factors are strictly positive by their negative discriminants. On the respective closed intervals $[a_j,b_j]=[1/5,2/3],[9/50,1/2]$, both sextics are strictly positive. A small integer check is to expand $(1+s)^6P_j((a_j+b_js)/(1+s))$. Every coefficient is positive. To make the arithmetic reproducible, for each row of (H26) the following exact rational pseudocode checks the sign from the displayed sextic coefficients $p_i$ in increasing order.
~~~
for k in 0,...,6:
    total = 0
    for i in 0,...,6:
        for h in max(0,k+i-6),...,min(i,k):
            total += p[i]*binom(i,h)*b**h*a**(i-h)*binom(6-i,k-h)
    assert total > 0
~~~
Thus $\mathcal D<0$, impossible. This rules out every competitor of dimension at most three.

The exclusions persist on an open neighborhood of each parameter choice. Indeed (H19) expresses $\rho$ as a quadratic in $z$ with positive leading coefficient bounded away from zero near either choice. The recorded norm bound keeps $z$ in a common compact interval. A sequence of feasible parameters converging to (H18) would have a subsequential limiting $z$ satisfying all weak trace and norm inequalities. The strict signs established there would force (H24) for the tail, hence a nonnegative limiting discriminant, a contradiction. This also allows small independent changes in both amplitudes and the ratio of the two distinct energies.

## 7. A sharp four-reading family in every smooth dimension

For **every $n\ge2$** take $m=1$ and the same fixed $(w,v,a,c)=(1/2,2,1,1/4)$ as in (H18). Four scalar readings force dimension $n+1$. The result persists on a parameter neighborhood for each fixed $n$. This argument replaces the cubic discriminant by a convexity inequality independent of the number of unknown Hessian eigenvalues.

Suppose a competitor has dimension at most $n$, and use the notation of §6.1 with $r=n$. Here
$$
  d=(4n-1)/2,\quad q_0=-(4n+5)/4,\quad B=0,\quad
  E=n+1-dz,\quad B_*=-z(4n-3)(4n+7)/8 .
$$
The spread condition $nH_*-E^2\ge0$ becomes
$$
 (24n^2-26n+5)z^2-(144n^2+84n-20)z
                               +16n^2+36n+20\le0 .
$$
Thus $z>0$ and $k>0$. In fact **every** $\alpha_i<k/2$. To verify this, write $t=k/2$. If $t\le E/n$ then
$$
       (n-1)(H_*-t^2)-(E-t)^2
$$
need not exclude an eigenvalue above $t$. We therefore first verify $t>E/n$. The difference $nt-E=-1+(n+2)dz/2$ vanishes at $z_0=4/((n+2)(4n-1))$. The strict inequality below implies $nH_*-E^2<0$ at $z_0$. The spread is a concave quadratic with positive derivative at $z_0$, by the displayed coefficients, so its nonnegative interval lies to the right of $z_0$.

The strict inequality needed is
$$
                     (n-1)(H_*-t^2)-(E-t)^2<0 .                \tag{H27}
$$
Indeed multiplying that left side by $-16(4n+5)$ gives
$$
 \begin{aligned}
 &(64n^4+304n^3+508n^2-147n)z^2\\
 &\hspace{12mm}-(704n^2+144n-200)z+64n^2+80n .
 \end{aligned}
$$
Its leading coefficient is positive and its discriminant equals $-64(n-1)$ times
$$
       256j^5+4352j^4+22176j^3+45472j^2+34285j+3275,
                         \qquad j=n-2 .
$$
Thus (H27) holds. Since $t>E/n$, any eigenvalue at least $t$ would force $H_*\ge t^2+(E-t)^2/(n-1)$ by the sum of squares of the remaining $n-1$ eigenvalues, a contradiction.

In particular $\nabla g=0$ at this maximum, since otherwise $k$ would be an eigenvalue in the normalized list. We have $E>0$ as well. Indeed $E=0$ forces every $\alpha_i=0$, hence $H_*=0$, contradicting the strict sign in (H29) below. Applying Jensen to $s\mapsto1/(k-2s)$ with weights $\alpha_i/E$ in (H23) gives
$$
                  -\frac{A_*}{B_*}
                    =\sum_i\frac{\alpha_i}{k-2\alpha_i}
                    \ \ge\ \frac{E^2}{kE-2H_*}.                  \tag{H28}
$$
The denominator on the right is positive and $B_*<0$. But direct substitution gives the opposite strict sign:
$$
        A_*(2H_*-kE)-B_*E^2=\frac{5z}{16(4n+5)}\,Q_n(z)>0 .       \tag{H29}
$$
Here the quadratic $Q_n$ can be specified by the following coefficients of
$(1+s)^2(4n-1)^2 Q_n(2(n+1)s/((4n-1)(1+s)))$, in increasing order:
$$
 \begin{aligned}
 &8(2n+1)(4n-1)^2(8n^2-10n+7),\\
 &20(4n-1)(16n^4-48n^3+91n^2+48n-7),\\
 &1000n(2n+1)(4n-1).
 \end{aligned}
$$
They are all positive for $n\ge2$; for the middle term use $16n^2-48n+91>0$. This proves positivity throughout $0\le z\le(n+1)/d$, including the endpoints. Equation (H28) would require the left side of (H29) to be nonpositive. This proves the theorem. All exclusions persist under sufficiently small perturbations for fixed $n$, by the same compactness argument as in §6.3, retaining the strict upper bound $\alpha_i<k/2$ on any limiting feasible list.

## 8. Only five positive gap settings are needed

In all of the four- and six-reading statements it suffices to know joint binary distributions at schedules of the stated orders with successive gaps from $1,2,3,4,5$ in any one fixed positive sampling unit. Marginals of such schedules are included. Thus centered products of $f$ on each measured schedule are available. This latter convention avoids treating a centered word as a single all-plus event.

On the product write the orthogonal height polynomials in the two variables by total grade. Multiplication by $f$ on a single grade-$j$ product label produces at most two grade-$(j+1)$ terms and at most two grade-$(j-1)$ terms. This follows from orthogonality, parity and degree on each height interval. The labels are eigenfunctions. The test below always removes lower terms **as vectors** before filtering the upper energies; energy coincidences between grades are harmless.

At grade zero the nonconstant step spectrum of $f$ has at most two values. The positive test $\langle f,K_1P(K_1)^2 f\rangle=0$, with $K_1$ the one-tick heat and $P$ the monic polynomial of these two roots, uses at most gap five. Injectivity of $K_1$ forces the same spectral support on the competitor. Gaps one and two suffice for interpolation on this two-point set, recovering $x,y$ and the whole grade-one Gram matrix.

Suppose one now multiplies each identified grade-one label by $f$ and subtracts its known mean, forming separate residuals. For each residual the new reference spectrum has at most two energies. The same test on that residual uses at most four readings, with only the central gap needing up to five. In expanding the residual, its previous grade-one input is a combination of positive powers one and two of the step on $f$. The mean subtraction introduces a constant with no letter. Cross Gram entries of the filtered residuals use positive powers one or two on either side of their central seam, totaling at most four. Cross terms with lower labels also agree by the same interpolation. This identifies the complete grade-two space because $f^2,fg,R$ have already transferred. In particular centered $X,Y,Z$ from §2 are available regardless of quadratic energy collisions.

For six readings, multiply each of those three centered labels by $f$ separately and subtract its prescribed lower grade-one vector. The subtraction is made in both models with the same known coefficients. The grade-three residual on the reference again has at most two energies. Its positive test uses at most six readings. Every nonconstant tail before the central seam is built out of multiplications by $f$ with intervening powers one and two, since each earlier two-energy residual has that interpolation. Lower terms subtracted within the tails obey the same rule, with any terminal wait on $1$ deleted. Cross entries again use at most four at the central seam after filtering. Interpolation on the individual spectra thus gives the entire depth-three identification, including $L$ on that space. There is no need to filter all six possible odd-grade energies with a single polynomial. As in F1, orthogonality or linear relations on these spans transfer by equality of their Gram matrices.


## 9. Generation despite collisions for any number of distinct first energies

The five-gap argument is part of a more general theorem. Take $k$ independent height factors, $w_i>0$, first energies $\lambda_i=m_iw_i$ pairwise distinct, and a single nonzero-amplitude sum. The reference scalar word space through depth $j$ equals the entire polynomial space of total degree at most $j$. Moreover for each $j$, joint measurements of order at most $2j$ and successive gaps $1,\ldots,2k+1$ give the whole depth-$j$ isometry with its heat and generator actions, regardless of higher energy coincidences. This includes every rank in this product class. As before this is an identification of **vectors**, not automatic recovery of their pointwise multiplication on another model.

Use the tensor products $P_\alpha$ of the orthogonal interval polynomials. Their energies and one-step increments are
$$
 E_\alpha=\sum_i \big(\lambda_i\alpha_i+w_i\alpha_i(\alpha_i-1)\big),
 \qquad
 E_{\alpha+e_i}-E_\alpha=\lambda_i+2w_i\alpha_i ,
$$
and each permitted raising coefficient of $M_f$ is nonzero. Suppose grade $j-1$ has been reached, subtract the known lowering terms after multiplication by $f$, and project each resulting raising vector to each of its energies.

If these vectors do not span grade $j$, there is a nonzero missing vector supported on a single energy in that grade, since the span is spectrally invariant. Among all its nonzero coefficients and indices $i$ with $\alpha_i>0$, minimize the **last added energy**
$$
                      \lambda_i+2w_i(\alpha_i-1).
$$
For the projected raising vector from $\alpha-e_i$, orthogonality forces another nonzero coefficient at $\beta=\alpha-e_i+e_h$, $h\ne i$, satisfying
$$
                    \lambda_h+2w_h\alpha_h
                                =\lambda_i+2w_i(\alpha_i-1).
$$
If $\alpha_i\ge2$, the last added energy in direction $i$ at $\beta$ is strictly smaller, impossible. If $\alpha_i=1$ and $\alpha_h\ge1$, the last added energy at $\alpha$ in direction $h$ is strictly smaller, also impossible. The only remaining case gives $\lambda_i=\lambda_h$, excluded. This proves spanning.

Each individual raising residual has at most $k$ energies. Use its own polynomial of distinct heat roots in the positive test of §8, and interpolate by powers $1,\ldots,k$ at each stage. As in §8, the filtered vectors constructed earlier have representatives with only those intervening powers. In a filtered residual the subtracted lower vector can first be spectrally propagated in its already identified space and then represented there, avoiding added waits. Central powers after joining two filtered residuals sum to at most $2k$, and the single positive support test needs at most $2k+1$. Thus induction transfers the claimed spaces with this one gap bound at all orders. The number of dimensions identified through depth $j$ is exactly $\binom{j+k}{k}$.


## 10. The circle exception and a general sharp-order boundary

For $m=n=1$ the minimum smooth dimension is two. The exact certificate order is two if $\sqrt{\lambda/\mu}$ is irrational and four if it is rational. In the irrational case no single circle can have both energies, since its nonzero frequencies are integer multiples of a single reciprocal radius. In the rational case take integers $p<q$ with the prescribed ratio after ordering energies. The mark
$$
                      a\cos(p\theta)+c\sin(q\theta)
$$
on the appropriately rescaled circle has the two required variances and energies. It has the same centered moments through order three at all gaps. Indeed each third-order integral vanishes by orthogonality except possibly the resonance $q=2p$, and then the sine is orthogonal to the square of the cosine. The range is contained in $[-a-c,a+c]$, so the same probability encoding is valid. A single value at one time always has a constant one-dimensional competitor for its binary word of length one.

In fact dimension one is excluded at order four for **every pair** of positive sphere dimensions in this problem. In a putative circle realization the lower and higher components have respective frequencies $p,q$ as above and are nonzero real single harmonics. Their product has a nonzero component at frequency $p+q>2p$, which cannot cancel against the lower component squared. But $f$ times the lower component is transferred at depth two, and its only positive reference energies are the sum of the two first energies and the lower square's energy, at most four times the lower first energy. The frequency $p+q$ exceeds both allowed square roots in circle units. This contradiction proves the claim.

The results leave the universal four-reading question open for distinct energies when $m+n>2$. A possible failure must satisfy (H4)–(H6) with $T>0$ and admit a real nonnegative Hessian list obeying (H19)–(H22) at a largest absolute value. The six-reading theorem gives a uniform upper bound of six, independently of the sphere dimensions. The sharp examples in §§6–7 show that order four is attainable in dimension four and, more generally, in each smooth dimension at least three.
