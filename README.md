# PC-676 · Minimum work for prescribed Brownian traps

**Ziyu Wang, Fordham University** · [Sources](SOURCES.md) · [Work log](log.md)

Candidate partial result for [Physics Commons PC-676](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676). Read [the note](PC-676.pdf). The corresponding TeX source and required figure are beside it.

- Pages 2–5 give the monotonicity, endpoint jumps, uniqueness criterion and global algorithm for a force tilting a convex trap.
- Pages 6–7 develop an anharmonic example, a uniform force-error bound and an excess-work certificate. The shaded band on page 1 has half width twice the force-error bound because both the function and its chord can differ from their approximations.
- Pages 8–11 give a second-order search and a minimizing limit under growth and regularity assumptions. Its rate is per block. Total work evaluations can be exponential.

[Download the complete package](PC-676.zip) to get the original submission folder layout. The commands below use the root copies of the files.

## Reproduce

From this directory run

```sh
python3 verify.py
python3 pde_check.py
python3 plot.py
tectonic PC-676.tex
```

The first script uses the Python standard library. It checks rational inequalities and ordered occupation products for 729 six-step schedules with three settings. Compare to check_output.txt. The second requires NumPy and SciPy. It approximates the Fokker–Planck equation with reflecting boundaries and integrates the jump and continuous work. Compare to numerical_output.txt. The third requires NumPy and Matplotlib and is optional because the figure is included. XeLaTeX twice is an alternative to Tectonic.

No checking program for this problem. These are local checks of constants and identities, not formal verification of the proof. The notes use rescaled time and specify the potential offset when reporting absolute work. Prepared with OpenAI Codex.

The research text is licensed under CC BY 4.0 and the Python scripts under MIT. See [LICENSE](LICENSE). Independent review and priority assessment are pending.
