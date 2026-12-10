# Full Fine-Tuning vs. LoRA

**Author:** Charlotte Michon

Text classification on AG News (4 news topics: World, Sports, Business, Sci/Tech) with `distilbert-base-uncased`. We compare the base model without fine-tuning, full fine-tuning and LoRA, with the same data, splits and evaluation.

- Final notebook: [`DistilBERT_AG_News.ipynb`](DistilBERT_AG_News.ipynb)
- Scores: [`results/distilbert_ag_news/`](../results/distilbert_ag_news/), figures: [`figures/distilbert_ag_news/`](../figures/distilbert_ag_news/)

## Key Results

Test set (7600 articles), our run on CPU:

| Experiment | Accuracy | Macro-F1 | Trainable parameters | Training time |
|---|---|---|---|---|
| Base model | 0.2350 | 0.1303 | | |
| Full fine-tuning | 0.9075 | 0.9073 | 100% | 74.5 min |
| LoRA | 0.9072 | 0.9072 | 1.09% | 61.5 min |
