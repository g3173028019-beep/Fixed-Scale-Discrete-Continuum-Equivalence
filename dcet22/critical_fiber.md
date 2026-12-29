# KF2. Conditional dispersion on a single angular fiber

## 1. Main obstruction at the smaller endpoint

Keep the full Laurent rows, arbitrary scalar nonidle propagations and reversible idle of [KW](critical_windows.md). Write \(m=3d+1\). The physical sites have bounded unit-ball occupancy in \(\mathbb R^m\), and jumps are uniformly bounded. There is **no** upper bound on label count, shape, coefficient sizes, the number of time powers, or angular multiplicity in a row. For a rational linear form \(\ell\) with \(\max_i|\ell(e_i)|=1\) and any real \(\alpha\), set
\[
                     u=\ell(v)-\alpha,\qquad z=\ell(w)-bu .
\]
We may vary \(\alpha\) with the entire test, and \(\ell\) within any fixed denominator bound. There is no bound on \(|\alpha|\).

**Theorem KF2.** Given any fixed \(K\ge1\) and \(\delta>0\), there are \(c>0,R_0<\infty\) such that in every radius-\(R\) physical ball, \(R\ge R_0\), centered at a nonzero row and with the equations on its interior, one row has \(K+1\) occupied labels satisfying
\[
   \max_i\ell(v_i)-\min_i\ell(v_i)\le\delta,\qquad
     |\ell(w_i)-b_i(\ell(v_i)-\alpha)-
           \ell(w_j)+b_j(\ell(v_j)-\alpha)|\ge c R
                                             \quad(i\ne j).      \tag{KF21}
\]
The constants depend on the uniform geometric bounds, \(d,K,\delta\) and a bound on the denominator of \(\ell\). The witnesses may be restricted to the same physical graph component within the test ball. In particular for \(\ell(v)=v_1,\ \delta<1\), all witnesses have exactly the **same** integer \(v_1\), while the other angular and central coordinates and all heat powers are arbitrary. The new feature beyond KW is that dispersion cannot be attributed to a large number of different angular positions, even if that number diverges everywhere. It is compulsory in an arbitrarily thin angular slice.

For the first square four-torus with compact multiplication errors this is necessary at a hypothetical thirteen-dimensional placement for every simultaneous cleared Laurent chart supplied by [FD](../equivalence_20261227b/focus_torus_algebra_denominator.md). It applies in particular to all ordinary common right denominators at each test radius. The statement is invariant under a common right monomial translation after varying \(\alpha\), since its induced shear is included in the test. No identification of individual atomic sites with angular points or group labels is part of the observations.

## 2. The simple argument for an integral axis

When \(\ell(v)=v_1\), split each physical row into individual angular positions \(v_1\). Place each resulting nonempty packet at \((x,v_1)\in\mathbb R^{m+1}\) where \(x\) is its original location. Occupancy in unit balls stays uniformly bounded even though one original site can have arbitrarily many angular positions. Each letter maps a packet into a sum of neighboring packets at the same translated position, because the angular increment is fixed. The idle preserves the additional coordinate, so its matrix is reversible on each layer with the original masses there. Restricting away from zero packets is legitimate since only linear equations and symmetric edge weights are needed. A finite physical test uses only finitely many new sites near each fixed seed. Equivalently the proof may retain all zero vertices in the lifted ball.

Use KW with the same variable \(u=v_1-\alpha\), whose exact transformation is \(u\mapsto u+\nu_1,\ z\mapsto z-u\) by the group law. Its proof is unchanged at any \(\alpha\) since it requires an integer clock, not integrality of \(u\). A ball of lifted radius \(R\) projects inside an original ball of radius \(R\), and every lifted site has a single \(u\). Hence the width in KW2 must be due exclusively to \(z\). This proves the assertion for an integral coordinate. A fixed rational direction also works by first rescaling the added spatial coordinate by the lattice denominator.

## 3. A conditional rational obstruction with no angular support count

At the critical dimension \(m\), one may also remove the angular count \(|I_y|\le K\) in [KC1](critical_clock.md), retaining an arbitrary finite number of angular positions per row and only \(|I_{y,u}|\le K\) at each fixed angular position. In particular a single bounded-degree rational central coding for each angular position, even with unrelated numerator gaps and unrelated denominators, forces \(n\ge3d+2\).

Indeed split positions by the integral angular coordinate as in Section 2 and apply KC to the resulting system in \(m+1\) dimensions. The passage from (KC1) to separate equations for these angular positions is exact by the independent horizontal degrees proved in KC §2. No bound on the number of original positions in a row is used. This also exhibits why the discrete algebra of amplitude corrections and the geometric lifting are complementary: one theorem covers rational slices of actual Laurent supports, and the other treats exact one-axis rational coefficients at each integral position.
