# Classical Magnetism and Magnons {#session-6}

What happens on the repulsive side of the Hubbard model, and what are the excitations of the magnets that it gives? In Session 5 the Hubbard model [(1.7)](#eq-1-7) with an attractive interaction gave a superconductor. Here we change the sign of the interaction, and the same Hamiltonian gives magnetism.

We start from the mean-field treatment of Section [1.14](#sec-1-14), which showed that a magnet is a symmetry-broken state. First we solve the Hubbard chain numerically, and we will see that the ferromagnet and the antiferromagnet are two self-consistent solutions of the same Hamiltonian, which compete in energy. Then we will find the value of the interaction above which a uniform magnetization appears, which is the Stoner criterion. This threshold is in the regime where mean-field theory stops being reliable, so after that we leave mean field. We then take one electron per site and an interaction much larger than the hopping. The electrons stop moving, and only their spins are left. The Hamiltonian of these spins is the Heisenberg model.

After this we will ask about the *excitations* on top of a magnetically ordered state. These are magnons, the magnetic analogue of a phonon, and we will construct them with the Holstein-Primakoff transformation. In an antiferromagnet they mix creation and annihilation operators, as in the Bogoliubov-de Gennes Hamiltonian of Section [5.8](#sec-5-8). Once magnons have a band structure, the tools of Session 3 apply to them too, which are the Chern number [(3.4)](#eq-3-4), the bulk-boundary correspondence of Section [3.7](#sec-3-7) and the Haldane model of Section [3.10b](#sec-3-10b). This gives topological magnon bands. All the magnets of this session break time-reversal symmetry. The quantum magnets that do not break it, with their spinons, are only previewed here.

![Where Session 6 sits in the course. The left column is what we take from before, the middle one what this session builds, and the right one where it comes back. The Hubbard model of Session 1 enters in two ways, through mean field (the first two boxes) and through its strongly interacting limit, which is the Heisenberg model.](figures/web/session06/session_map.svg){#sch:s06:session_map alt="A concept map in three columns. The Hubbard model of Session 1, the Bogoliubov transformation of Session 5 and the Chern number of Session 3 point to five concepts of this session, which point to Sessions 7, 8 and 9."}

::: comesback
- In Section [7.10](#sec-7-10) the Heisenberg chain is solved with DMRG, without any mean-field step.
- In Section [8.1](#sec-8-1) magnets that do not break time-reversal symmetry have spinons instead of magnons, and in Section [8.7](#sec-8-7) the Holstein-Primakoff expansion fails for them.
- In Section [9.5b](#sec-9-5b) the Stoner criterion comes back as a divergence of the spin response.
:::
