# RNN Remake: Full Wikipedia Run (9 December 2026)

Results of the full run of [`RNN_Language_Modeling_remake_full.ipynb`](../../1_RNN2026/RNN_Language_Modeling_remake_full.ipynb).

- All 24 code cells ran in full mode, and the 8 models were trained for 5 epochs.
- The scores are **identical to the first run of 3 December 2026**, kept in [`../rnn_results/`](../rnn_results/).
- Compared with the remake presented in class, the code adds a smoke mode, extra checks and the saving of the figures. The analysis was updated with the measured values and training times.

## Content

- `results.csv`: test scores of all the models
- `histories.json`, `word2vec_histories.json`: losses per epoch
- `learning_curves.png`, `perplexity.png`, `attention.png`: figures
- `generation.json`: generated text examples
- `configuration.json`, `timings.json`, `environment-lock.txt`: settings, run-times and library versions
- `article_manifest.json`, `data_summary.csv`: Wikipedia articles used and their split
- `full_run.log`, `run_complete.json`, `RNN_remake_full_validation.txt`, `analysis_updates.json`: log and checks of the run

The corpus text, the model checkpoints and the virtual environment are not in git (see `outputs/` in `.gitignore`). Dependencies: [`1_RNN2026/requirements-rnn.txt`](../../1_RNN2026/requirements-rnn.txt).
