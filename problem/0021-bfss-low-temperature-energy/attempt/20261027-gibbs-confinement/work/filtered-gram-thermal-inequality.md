# Filtered Gram thermal inequality and its limitation

Let H>=0 be a finite-window Hamiltonian commuting with the physical Gauss projection Pi, J:E->P H an isometry, G=J*Pi J, and A=J*Pi H Pi J. For a Borel energy cutoff E_c, set S=1_[0,E_c](H), B=J*Pi S Pi J, and D=J*Pi S H S Pi J. Then

0 <= D <= E_c B <= E_c G <= E_c I.

Furthermore, the high-energy Gram remainder G-B=J*Pi(1-S)Pi J is positive, and
A >= E_c(G-B).

Consequently, for any positive density sigma on E, the unnormalized projected filtered trace satisfies

Tr(sigma B) >= Tr(sigma G) - Tr(sigma A)/E_c,

and the normalized filtered projected state, whenever its success probability b=Tr(sigma B)>0, has energy at most E_c. Its entropy cannot be inferred from b alone: a rank-one filter may have b bounded below while destroying extensive source entropy.

A sharper finite-temperature inequality follows directly from scalar functional calculus:
for beta>0 and E_c>0,

J*Pi exp(-beta H) Pi J >= exp(-beta E_c) B,

and, for any beta>0, alpha>0,

J*Pi 1_[E_c,infty)(H) Pi J <= exp(alpha E_c) J*Pi exp(-alpha H) Pi J.

These are valid without inverse Gram matrices or spectral gaps. They give only one-sided estimates. In particular, no lower bound on B or its entropy-weighted trace follows from a lower bound on G alone. A two-dimensional counterexample takes H=diag(0,L), Pi=I, J mapping a one-dimensional source into the high-energy vector: G=1 but B=0 for E_c<L. Tensoring this construction produces exponentially large source spaces with the same failure.

For BFSS the previously established local-singlet gap and charged overlap imply B <= (1-delta)I for E_c<kappa_q M^2. This is an upper bound, and cannot be reversed. A successful rank amplifier therefore needs a genuinely new lower thermal-Gram bound together with an energy upper comparison, not a projection-probability estimate alone.

All statements here are finite-dimensional spectral calculus and do not establish the BFSS rank limit.