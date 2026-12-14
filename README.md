# Axelrod (1986) norms and metanorms: replication project

Authors: Arsen Botsko, Ivan Zarytskyi, Solomiia Hadiychuk

Paper: R. Axelrod, "An Evolutionary Approach to Norms", American Political Science Review 80(4), 1986, 1095-1111.
Compared with: J. M. Galán and L. R. Izquierdo, "Appearances Can Be Deceiving", JASSS 8(3) 2, 2005.

| File | What it is |
|---|---|
| 1_summary_Axelrod1986.pdf / .md | Summary of the paper (2 pages max) |
| 2_report_replication.pdf / .md | Report: how my model works, results, comparison, extension, conclusions |
| 3_slides.pdf / .md | 5-minute presentation (rebuild: `pandoc 3_slides.md -t beamer -o 3_slides.pdf --pdf-engine=xelatex`) |
| axelrod.py | The model: Norms and Metanorms games, many runs at once with numpy |
| Axelrod_norms_replication_Botsko.ipynb | All experiments with outputs (about 25 minutes to run) |
| figures/, results/ | Saved plots and CSV tables |

Run: open the notebook from this folder (it imports axelrod.py); needs only numpy and matplotlib (`pip install -r requirements.txt`).
