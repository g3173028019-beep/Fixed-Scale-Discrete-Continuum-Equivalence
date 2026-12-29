# Draft at review transition. Intrinsic count of bounded-change label dimension

On the reached space take the real observed multipliers \(A_i\), including \(A_0=I\), recovered as \(T^{-1}(TA_i)\) for the injective heat step. Write \(P_\lambda\) for whole spectral projections, \(P_0=|1\rangle\langle1|\). In every energy block choose \(m_\lambda=\operatorname{rank}P_\lambda\) independent paths
\[
                  w=P_\lambda A_{i_j}\cdots P_{\mu} A_{i_1}P_0
\]
spanning that block. They exist because their closed span is invariant under every spectral projection and every observed multiplier, hence equals the reached space. Each block is finite dimensional. Let \(u_\lambda(x)\) be a formal linear combination of its chosen paths. Use the rank data
\[
                  r_{\lambda\mu}^i(x,y)=
                  \operatorname{rank}(u_\lambda(x)^* A_i u_\mu(y)).
\]
These are zero-or-one tests of contractions of linear combinations of spectral words, not merely the separate block ranks.

For the first \(N\) whole energy blocks and \(M_N\) total dimensions, take \(m_\lambda\) coefficient columns per block, nonzero and mutually orthogonal by the \(i=0\) tests. Place the columns injectively in \([0,M_N L]_{\mathbb Z}^s\). Require the corresponding ranks to vanish for every \(i\) between columns farther than \(L\) in sup norm. The least feasible integer \(L_s(N)\ge1\) is a finite semialgebraic minimization using the intrinsic Gram matrices. The optimal real orthogonal label dimension is exactly
\[
                    \min\{s\ge1:\sup_N L_s(N)<\infty\}.
\]
Indeed bounded fibers can be made injective by fixed scaling and residues. In finite sets compress every coordinate gap exceeding \(L\) to \(L\), preserving injection and never increasing distances. Thus the prescribed box is harmless and \(L_s(N)\) nondecreasing. Conversely center each solution at the unit and normalize every column. For any fixed energy, once every intermediate energy of its selected spanning paths is included, all its columns lie within \(L\) times the longest such path length of the unit. Expand each path in the current basis. Every nonzero term follows allowed edges. Any farther column would be orthogonal to all the spanning paths. Thus each fixed energy eventually has only finitely many possible positions. Diagonal subselection and compactness of the orthogonal groups give a common infinite solution. All required vanishing entries pass by closedness. Fold signed coordinates into nonnegative ones by doubling and using parity.

For the energy-controlled variant restrict slots at \(\lambda\) to \(C^{-1}(1+\lambda)\le1+\|p\|_\infty^2\le C(1+\lambda)\) instead of the finite box, with common \(C,L\), and omit centering. For the SF extension index permit any finite set of distinct slots per energy in those annuli, isometries \(Q_\lambda\) into them, and symmetric matrices \(B_i\) on their union with common norm bound \(M\) and displacement \(L\). Require \((B_i)_{\mu\lambda}Q_\lambda=Q_\mu(P_\mu A_i|_{H_\lambda})\) for all included pairs. The least \(s\) with fixed integers \(C,L,M\) passing every prefix is exactly the SF frame index by compression and the same finite-annulus diagonal compactness, using that all finite compressions have norm at most \(M\). Auxiliary energies with zero physical block can be discarded by compression. This counts a sufficient frame hypothesis, without claiming it necessary for arbitrary chains.

This is a draft. No additional development performed after the review transition.
