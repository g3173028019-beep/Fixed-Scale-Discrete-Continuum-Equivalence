# A spectral filling condition for reconstruction from uniform jumps

## 1. Statement

Fix the smooth observation problem of [J](sharp.md). Assume the one-point full gradient rank hypothesis or the global drift identity of [TV](../dcet22/post_transverse.md). Assume either bounded individual transition rank or the measured path expansion (PX1)–(PX2) of [PX](../dcet22/post_paths.md). The reached multiplicities may be arbitrarily large, and individual spectral gaps may be arbitrarily small.


Use the paired features of [MP](../dcet22/lead_packets.md) or PX. The feature support of \(v\in H_\lambda\) is the support of its pairings with those features on its energy. Identify \(H_\lambda\) with its injective image under this map. For an integer \(k\) and each index set \(A\) of size at most \(k\) let
\[
                 E_A=\{v\in H_\lambda:\operatorname{supp}z(v)\subset A\},
 \qquad \mathcal E_k=\bigoplus_{|A|\le k} E_A .
\]
Retain separate copies of overlapping spaces. The synthesis \(V_k:\mathcal E_k\to H_\lambda\) adds them. Use the sum of Hilbert norms as the coefficient norm on these lists. Empty summands may be dropped. For fixed \(k\) the dimension is polynomial in \(1+\lambda\) when the overlap test passes.

Call a relation short if it has uniformly boundedly many nonzero summands and is killed by synthesis. For \(l\ge k\), define \(F_{k,l,m}(\lambda)\) to be the least \(C\) such that every \(x\in\ker V_k\), included in \(\mathcal E_l\), is a sum of relations each using at most \(m\) summands, of total coefficient norm at most \(C\|x\|_1\). Take infinity on failure. The definitions use only the feature spaces and their ordinary Hilbert inner product.

**Theorem JJ.** Suppose the overlap test of MP or PX passes. Assume for every fixed positive \(k\) there are finite \(l\ge k,m,C\) with
\[
             F_{k,l,m}(\lambda)\le C e^{C(1+\lambda)}
                           \quad\text{at all levels}.             \tag{JJ1}
\]
Then the following are equivalent.

1. The free high-rank minimum is finite.
2. \(J(n)\) holds at some finite \(n\), with no bound on reference times, no mark estimates across models and no complementary spectral constraint.
3. Each individual energy has a Parseval family with a common finite bound on the number of feature pairings per row.
4. The simultaneous projected vector criterion UJ7 holds at some finite exponent.

In particular (JJ1) isolates a sufficient condition for reconstruction without compactness of the marks. It can be tested by finite-dimensional linear algebra on a countable family of finite problems. There is no sparsity hypothesis on the sum of all the relations. No equality of the least integers between the first two statements is inferred by this proof.

## 2. Proof

The implication \(1\Rightarrow2\) is restriction. Statement 2 implies 4 by [JA1](audit_j.md). For \(4\Rightarrow3\) take a finite Parseval family at each energy from the convex combination. Every active feature corresponds to some \(P_i\) acting nontrivially on the tested vector. Thus at least one projected word of a fixed bounded length acts nontrivially there. At each step through this bounded depth, distinct terminal energies give independent vectors. By UJ7 there are uniformly boundedly many possible intermediate levels of every nonzero product. Thus only uniformly many complete specifications can occur, including all letter choices. Bounded reuse and the bounded rank of each \(P_i\) give the support bound. This proof includes the original transition case. It also gives the overlap bound from UJ7 by applying the fixed-length test to the initial projections, as in [UG-P](../dcet21/unbounded_new_gram.md). Thus if overlap fails, both 1 and 2 are impossible without a filling hypothesis.

For \(3\Rightarrow1\) first reduce the families to polynomial cardinality by conic Carathéodory. Take the union of these **pure** families in each dyadic packet of MP. In (MP1) the commutator \(DG-GD\) is identically zero. Every column of \(RA_p-Y_p\), at a fixed output level, is a formal relation among the chosen frame vectors and the features. Its ordinary coefficient norm is at most \(C e^{C(1+\lambda)}\), since the frame and feature counts are polynomial, the marks on the smooth source are bounded and (PX2) and energy comparability bound the individual weighted terms. For comparability here use [SC](../dcet22/lead_scale.md) and PX §2, or [VP](../dcet22/post_visible.md) in the visible setting. Their hypotheses at this point are bounded overlap and the preliminary Parseval families, independently of (MP1). Each of the participating vectors has bounded support, including the features themselves by overlap.

Take \(k\) dominating these support sizes. At each level add as auxiliary coordinates an orthonormal basis of each \(E_A\) with \(|A|\le l\), including any repeated directions. Each original row or feature is a combination of at most \(k\) new basis vectors with coefficients bounded by its norm. Lift each such equality by one short null. Apply (JJ1) to the resulting combination in \(\mathcal E_k\) and split each summand in each resulting short relation into its at most \(l\) orthonormal coordinates. Thus the entire column becomes a sum of nulls of uniformly bounded arity with total coefficient norm at most \(C'e^{C'(1+\lambda)}\). Finite-dimensional compact convexity reduces the number of summands to a polynomial. This is exactly the required congruence in an enlarged formal coordinate list.

Adding these auxiliary coordinates does not require adding them to the Parseval family. Extend \(G\) by zeros, keep \(R=GV^*\), where \(V\) now includes all auxiliary columns, and retain the same \(Y_p\). Use [DMP](../dcet22/dual_review_mp.md) or PX §4 on the original family. The extended synthesis has the same products with the original formal columns. The extra slots enter the zero-synthesis correction \(I-RV\) in MP §4. All added columns have norm one, bounded feature support and polynomial count, so the estimates there still hold. Every new singleton is assigned its own identifier and the addresses of its bounded list of active features. The proof of MP §§5–7 is unchanged, giving a finite-dimensional realization. This proves JJ. \(\square\)

For a concrete finite test of (JJ1), take orthonormal bases on all summands. For each index subset of size at most \(m\) take an orthonormal basis of its nullspace. Concatenate the resulting columns as \(A\), a matrix into \(\mathcal E_l\). Let \(B\) be a Hilbert isometry onto the included \(\ker V_k\). Then the condition at these fixed \(k,l,m\), allowing a change in the exponential constants, is precisely
\[
             AA^+B=B,\qquad \|A^+ B\|\le C e^{C(1+\lambda)}.      \tag{JJ2}
\]
The first equation tests solvability. The second uses the norm of the least Hilbert-norm lift, not the condition number on the entire image of \(A\). The conversions between list norms and Hilbert norms and between local orthonormal coefficients and short lists cost only polynomial factors at fixed \(k,l,m\). This proves equivalence.

## 3. A bounded cut-rank hypothesis that guarantees the filling estimate

There is a direct structural way to obtain (JJ1), with no lower bound on a Gram singular value specified in advance. Fix a level, let \(I\) be its finite feature index set, and write \(Z v=z(v)\) for the vector of feature pairings. Its range \(C\subset\mathbb R^I\) is a linear subspace. Write \(H:\mathbb R^I\to\mathbb R^I/C\) for the quotient map and use the notation \(H_A=H(\mathbb R^A)\). For every cut \(A,A^c\) put
\[
                   \kappa(A)=\dim(H_A\cap H_{A^c}).
\]
The cut rank can be obtained directly from the feature directions. The formulas are
\[
 \kappa(A)=\dim\operatorname{span}(r_i:i\in A)
    +\dim\operatorname{span}(r_i:i\notin A)-\dim H_\lambda ,
 \qquad
 \kappa(A)\le \operatorname{rank}(\langle r_i,r_j\rangle)_{i\in A,j\notin A}.
                                                               \tag{JJ3}
\]
To check the equality, the dimension of \(C\cap\mathbb R^A\) is \(\dim H_\lambda-\dim\operatorname{span}(r_i:i\notin A)\). Insert this and its companion in the dimension formula for \(H_A\cap H_{A^c}\). For the inequality the orthogonal projection of either feature span into the other has rank at least the dimension of the intersection. For two nonorthogonal independent features the off-diagonal rank can be one while \(\kappa=0\).

**Theorem JT.** Suppose that on each level there is a rooted binary tree with the individual feature indices as its leaves. For every cut below a tree edge require \(\kappa(A)\le w\), for one fixed integer \(w\). Then (JJ1) holds for every \(k\), with \(l=k(1+3w)\) and arity at most three, whenever the feature lower frame bound costs at most exponential in the energy. This last bound is automatic under the overlap test of JJ, including the controlled path expansion. Even an unbalanced tree is sufficient. For the standalone estimate without overlap use the [pruning argument](check_jt.md) at the end of the independent check.

In particular, in the presence of bounded cut ranks, \(J(n)\) at some finite \(n\) is equivalent to all-order existence at some finite dimension **without** a compactness assumption on marks or times, even when the energy multiplicities and redundancy grow arbitrarily. One can take any tree of bounded matroid branch-width of the vector family, in the explicit convention of (JJ3). The cumulatively unbounded number of independent relations on a single level is allowed.

**Proof of the lower frame bound.** By bounded overlap and coloring, \(\|Z\|\le C_0\). Its lower bound is (SG3) for the ordinary blocks. More generally for (PX1)–(PX2) express a multiplier at the input level as synthesis of the reversed directions after weighting its feature evaluations. The synthesis norm is bounded by coloring. Hence \(\sum_p\|A_p v\|^2\le C e^{C(1+\lambda)}\|Z v\|^2\). The opposite lower bound \(c(1+\lambda)^{-C}\|v\|^2\) for this sum is the same sublevel-set argument as [SG §2](../dcet22/lead_sparse.md). This proves \(\|Z^{-1}\|_{C\to H_\lambda}\le C e^{C(1+\lambda)}\). No inverse of the quotient map \(H\) on a chosen minor has been estimated.

**Construction of a linear lift on a cut.** For a tree node with descendant set \(A\) the vectors
\[
      H(\mathbf1_A x),\quad x\in C,\quad \|x\|_2\le1,\quad
                                        |\operatorname{supp}x|\le k
\]
belong to \(H_A\cap H_{A^c}\) because \(Hx=0\). Denote the dimension of their span by \(w_A\le w\), with zero for the root. Take a basis from this compact family of maximal absolute determinant relative to any coordinates on its span. For a basis vector retain \(\mathbf1_A x\) as its chosen preimage. Linear extension gives a map \(T_A\) into \(\mathbb R^A\) on that span. It is a right inverse there. Its image is supported on one fixed set of at most \(k w\) coordinates for the whole cut. By Cramer's rule, each of the displayed vectors has coefficients at most one in absolute value in this basis, since replacing a column cannot increase the determinant. Thus on any \(k\)-sparse \(x\in C\),
\[
           \|t_A(x)\|_2\le w\|x\|_2,\qquad
              t_A(x)=T_A H(\mathbf1_A x).
\]
When \(w_A=0\) use zero. The estimate only concerns the data arriving from the sparse inputs. This is why an ill-conditioned quotient matrix is harmless.

**Telescoping on the tree.** Put \(x_A=\mathbf1_A x-t_A(x)\in C\). The root gives \(x\). At a split \(A=A_1\sqcup A_2\) put
\[
       y_A(x)=x_A-x_{A_1}-x_{A_2}
              =t_{A_1}(x)+t_{A_2}(x)-t_A(x).
\]
At a leaf put \(y_A(x)=x_A\). Thus \(\sum_A y_A(x)=x\), with \(A\) running over all nodes. The supports of \(x_A\) have size at most \(k(1+w)\), and each \(y_A\) uses a fixed set of size at most \(3kw\) at an internal node, or its leaf at a leaf. All norms are bounded by \(C(1+w)\|x\|_2\). Each map \(x\mapsto y_A(x)\) is linear on the span of all the permitted sparse inputs, since its constituent maps were fixed before the input was chosen.

Apply this to a relation \(\sum_j v_j=0\) in \(\ker V_k\), using the individual vectors from distinct summands and \(x_j=Z v_j\). Replace a vector in \(C\) by its inverse image under \(Z\), in the formal summand indicated by its support. The split equation uses four summands. Factor it into two three-term relations by first summing the two child vectors. Their sum is supported within the input set of at most \(k\) indices plus at most \(2kw\) fixed indices. All summands belong to \(\mathcal E_l\). Changing a support tag, for example from the supplied input tag to the actual support, costs a two-term null. Use a common tag for \(y_A(x_j)\) at any node, independent of \(j\), given by the fixed set just constructed. The sum of these final vectors over \(j\) at that tag vanishes identically by linearity. Thus telescoping gives the original relation as a sum of the short ones. The total coefficient norm costs at most
\[
       C(1+w)|I|\ \|Z\|\ \|Z^{-1}\|_{C\to H_\lambda}
                    \sum_j\|v_j\| .
\]
Here a binary tree with no unary vertices has at most \(2|I|-1\) nodes. Under bounded overlap the size of \(I\) is polynomial in \(1+\lambda\) by coloring and Weyl. This proves (JJ1). \(\square\)

## 4. Why arbitrary cut width cannot be silently discarded

The next calculation proves a failure of the sufficient filling hypothesis even for the incidence data of the realizable abstract example [UX](../dcet21/unbounded_new.md). Thus it distinguishes the task of filling *all* sparse relations from filling the particular columns in MP.

On \(Y=(\mathbb Z/L\mathbb Z)^2\) with nearest-neighbor edges, put \(N=L^2\), \(P=I-\mathbf1\mathbf1^*/N\) and \(H=P\mathbb R^Y\). Use the normalized edge differences as feature vectors. In this notation the support of a vector is the number of edges on which its difference is nonzero. The \(N\) vectors \(P e_y\) have support four and form a Parseval family. Their sum is zero.

Fix \(l\ge4\) and \(m\). If \(L>2l\), every \(v\in H\) of support at most \(l\) has a unique lift \(\widetilde v\) with \(P\widetilde v=v\) and at most \(l^2\) nonzero entries. Indeed all rows free of changed horizontal edges and all columns free of changed vertical edges are constant, and their constants agree at intersections. Subtract that common constant from the whole array. The remaining possible positions belong to at most \(l\) exceptional rows crossed with at most \(l\) exceptional columns. Uniqueness follows since a difference of two lifts is constant and their supports cannot cover \(Y\). On each fixed \(E_A\), \(|A|\le l\), this lifting is linear since the common clean lines can be chosen from \(A\) alone.

Consequently the scalar functional that sums the coordinates of all these lifts on \(\mathcal E_l\) kills every null with at most \(m\) participants when \(m l^2<N\). The sum of their lifts is a constant, and it vanishes somewhere. But on the formal relation \(\sum_y P e_y=0\) of support-four inputs, with one support tag for each vertex, the functional takes value \(N\). Hence the unstabilized obstruction is quantitative:
\[
                         F_{4,l,m}=\infty
                 \qquad(L>2l,\quad m l^2<L^2).
\]
In particular no fixed \(l,m\) gives (JJ1) on this sequence. The same-level Gram matrix here has a uniformly local factorization via vertex incidences, and the actual multiplier columns do have short relations. The obstruction therefore invalidates a proposed proof of an unrestricted converse by universal sparse filling. It does not disprove the UJ7 converse itself. These are finite-dimensional spectral packets, with no claim of a compact Riemannian Laplacian producing them.
