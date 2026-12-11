# Indoor PM: neural networks and mass balance model (R5–R7)
 
Code, configuration and aggregated results for the manuscript
 
Peixoto, M. B.; Reis Jr, N. C.; Goulart, E. V.; Furieri, B.; Santos, J. M. **Integrating neural networks with a mass balance model to estimate particulate matter infiltration factors in residential environments.** Submitted to *Environmental Modelling & Software*.
 
<img width="1920" height="819" alt="graphical_abstract_Artigo2" src="https://github.com/user-attachments/assets/b58f6645-a3dd-48bc-ad6c-7e5b388f9b27" />

The study compares a conventional mass balance model (MBM) with a hybrid model (MBM + MLP) in which a multilayer perceptron estimates the time-varying infiltration factor Finf(t) and effective removal rate k′(t) under physical constraints. Hourly PM₁, PM₂.₅ and PM₁₀ from three naturally ventilated residences (R5, R6 and R7) are analysed with chronological 60/20/20 training, validation and test partitions, a one-step protocol (A) and a recursive protocol (B).
 
The repository contains the archived execution of the pipeline with five seeds.It reproduces the results presented in the submitted manuscript, among other analyses and visualizations.
 
## Repository structure
 
| Path | Content |
|---|---|
| `notebooks/Pipeline_R5_R7_3_sementes_600_MBB.ipynb` | Full pipeline (censoring, MBM, MBM + MLP, Optuna, three seeds, paired MBB with 600 replicates, statistical tests, figures). |
| `notebooks/Pipeline_R5_R7_3_sementes_1000_MBB.ipynb` | Same pipeline configured for 1,000 MBB replicates. |
| `notebooks/Pipeline_MBM_MLP_R1_R8_Censur_5_sementes_600_MBB.ipynb` | Full pipeline (censoring, MBM, MBM + MLP, Optuna, three seeds, paired MBB with 600 replicates, statistical tests, figures). |
| `scripts/` | Checkpoint import with SHA-256 check, metric audit, replicate verification, 1,000-replicate consolidation, tables and figures, PurpleAir download. |
| `results/tables/` | Aggregated tables of the five seed run (Protocol B): Finf and k′ with 1,000 MBB replicates, selected configurations, test metrics, ablation. |
| `results/figures/` | Figures generated from the three-seed run. |
| `data/README.md` | How to obtain the input data from PurpleAir and prepare the input spreadsheets. |
| `docs/` | Provenance (RASTREABILIDADE.md), verification log (RESULTADO_VERIFICACAO.md), software environment and SHA-256 manifest. |
 
The notebooks are distributed without outputs. .
 
## Main settings seed run
 
- Residences R5, R6, R7; fractions PM₁, PM₂.₅, PM₁₀; protocols A and B (9 residence–fraction scenarios per protocol).
- 12-hour input windows; chronological 60/20/20 split; Optuna (TPE) restricted to training and validation data, 20 trials per case.
- Seeds 42, 123, 2024, 31415 and 777 for tuning and final training; the hybrid prediction is the mean of the seed trajectories.
- Paired circular moving-block bootstrap with 12-example blocks for Protocol B: 600 replicates in the original run, extended to 1,000 by adding 400 replicates (point models were not retrained in the extension; see `docs/RASTREABILIDADE.md`).
- Percentile 95% confidence intervals, centred bootstrap tests with Holm correction, and Diebold–Mariano tests with HAC variance.
 
## Installation
 
```bash
git clone https://github.com/MelinaPeixoto/indoor-pm-neural-networks-mass-balance-model.git
cd indoor-pm-neural-networks-mass-balance-model
python -m venv .venv
source .venv/bin/activate            # Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
 
Python 3.12 was used. Exact versions of the resumed run are recorded in `docs/ambiente_retomada_1000.json`.
 
## Reproducing the results
 
**Full rerun from the input data.** Obtain the PurpleAir data as described in `data/README.md`, place `R5_padronizada.xlsx`, `R6_padronizada.xlsx` and `R7_padronizada.xlsx` in `data/`, and run `notebooks/Pipeline_R5_R7_3_sementes_600_MBB.ipynb` (or the 1,000-replicate version) from top to bottom. A full run is computationally expensive because each bootstrap replicate retrains the network for every seed.
 
**Verification from the archived checkpoint.** The archived intermediate files of the three-seed run (`Checkpoint_R5_R7_3sementes_1000MBB_com_tabelas.zip`, SHA-256 `16e5143cab9d5f91290b6a55701e8708a6fff6f993b93b357a8b6750fb3831b6`) contain individual residential time series and serialized models and are therefore not public. With a copy of this file, the results can be verified as follows:
 
```bash
python scripts/preparar_dados_locais.py /path/to/Checkpoint_R5_R7_3sementes_1000MBB_com_tabelas.zip
python scripts/auditar_resultados.py        # recomputes the test metrics (Table 6 of this run)
python scripts/retomar_mbb_1000.py verify   # recomputes one bootstrap replicate per scenario
python scripts/consolidar_mbb_1000.py       # consolidates the 1,000 replicates
MPLBACKEND=Agg python scripts/figuras_e_tabelas_artigo.py
```
 
`python scripts/auditar_pacote.py` checks that the public package contains no data files, serialized models or notebook outputs.
 
## Data availability
 
- **Particulate matter (PM₁, PM₂.₅, PM₁₀), indoor and outdoor:** PurpleAir sensors, 11 February to 15 May 2022. PurpleAir's terms of service do not allow redistribution of the raw sensor data. The data can be retrieved through the PurpleAir API with `scripts/download_purpleair_data.py` (see `data/README.md`). The sensor indices are not published because they could reveal the location of the participating households.
- **Meteorological data:** historical hourly records of INMET automatic station A817 (Instituto Nacional de Meteorologia), publicly available from the INMET historical data portal (https://portal.inmet.gov.br).
- **Results:** aggregated tables and figures of the three-seed run are in `results/`.
- Processed residential time series and model checkpoints are not public, for the same privacy reason.
 
## Licence and citation
 
Code is released under the MIT License (`LICENSE`). PurpleAir data are subject to PurpleAir's terms. If you use this code, please cite the article above and the archived release of this repository (Zenodo DOI given on the release page).
 
**Contact (corresponding author):** Jane M. Santos, jmarysantos@yahoo.com.br or jane.m.santos@ufes.br.
 


