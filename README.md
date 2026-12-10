# Artificial Intelligence Methods for Natural Language Processing: Assignments

[Repository `nlp-rnn-captioning-bert`](https://github.com/cha-michon/nlp-rnn-captioning-bert), with projects as notebooks.

**Context:**
Group assignments for INFO2049 AI Methods for NLP (ULiège, 2026).

- `1_RNN2026`: language model with an RNN
- `2_Img_Caption2026`: image captioning
- `3_Bert2026`: BERT fine-tuning, full fine-tuning vs LoRA

## Folders Structure

```text
nlp-rnn-captioning-bert/
├── 1_RNN2026/
│   ├── RNN_Language_Modeling_final.ipynb   RNN language model (final notebook)
│   ├── RNN_data_exploration.ipynb                exploration of the Wikipedia data
│   ├── requirements-rnn.txt
│   └── archive_RNN/                              older versions of RNN assignment
|
├── 2_Img_Caption2026/
│   ├── Image_Captioning_final.ipynb              image captioning (final notebook)
│   └── archive_ImgCap/                           older versions of Img Captioning assignment
|
├── 3_Bert2026/
│   ├── DistilBERT_AG_News.ipynb                  full fine-tuning vs LoRA (final notebook)
│   └── archive_BERT/                             older versions of BERT assignment 
|
├── figures/                                      figures of the notebooks (png, pdf)
├── results/                                      scores and run outputs (csv, json)
├── reports/                                      HTML and PDF exports of the notebooks
├── references/                                   course notebooks 
├── outputs/                                      caches and model checkpoints (not in git)
├── make_zip.py                                   builds the zip to submit
├── requirements.txt
└── README.md
```

`1_RNN2026` is the work of Antonio Ćuk, Manuel Couto Casalderrey and Charlotte Michon, `2_Img_Caption2026` of Antonio Ćuk and Charlotte Michon, and `3_Bert2026` of Charlotte Michon.


## Project Overview

The course INFO2049 covers NLP methods from word representations to Transformers. Each assignment asks us to **build, train and compare** NLP models in a notebook, with explanations, scores and run-times. All the notebooks follow the same structure: set-up, data, models, experiments, results, analysis.

The descriptions below are summarised from the assignment statements by Prof. Ashwin Ittoo and Danial Ramezani.


### 1. RNN Language Model

- Predict the next word of a text with an RNN, on English and French Wikipedia articles.
- Baseline: compare LSTM vs. GRU, and 1-hot vs. Word2Vec input, with the perplexity.
- Enhancements: causal attention (inspired by Salton et al., 2017) and a bilingual English + French model.

### 2. Image Captioning

- Generate a sentence that describes an image, with an encoder (vision) and a decoder (language).
- Baseline: frozen ResNet-50 + LSTM, trained on Flickr8k and also tested on MS COCO.
- Enhancements, one at a time: ViT encoder, Transformer decoder, BPE tokens. Scores: BLEU, precision, recall, F1.

### 3. Full Fine-Tuning vs. LoRA

- Text classification on AG News (4 news topics) with DistilBERT.
- Three experiments: base model without fine-tuning, full fine-tuning, and LoRA.
- Compare accuracy, macro-F1, trainable parameters and training time.


## Python environment

Python 3.12, runs locally on CPU. From the repository root, in PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

In VS Code, select the `.venv` kernel (Select Kernel, top right) in the notebooks.


## Sources

- Course [INFO2049 Artificial Intelligence Methods for Natural Language Processing](https://www.programmes.uliege.be/cocoon/20262027/en/cours/INFO2049-1.html), ULiège, Prof. Ashwin Ittoo: lectures, and assignment statements by Prof. Ittoo and Danial Ramezani.
- Course notebooks by Danial Ramezani (teaching assistant), in [`references/`](references/).

**Datasets:** 
- [Wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia), 
- [Flickr8k](https://www.kaggle.com/datasets/adityajn105/flickr8k), 
- [MS COCO](https://cocodataset.org/#download), [AG News](https://huggingface.co/datasets/fancyzhx/ag_news).

More sources are listed at the end of each notebook.


## Authors

| Name | GitHub |
| --- | --- |
| Antonio Ćuk | [ToncoBalonco](https://github.com/ToncoBalonco) |
| Manuel Couto Casalderrey | [Manucou](https://github.com/Manucou) |
| Charlotte Michon | [cha-michon](https://github.com/cha-michon) |

Assignments by Prof. Ashwin Ittoo and Danial Ramezani. Course notebooks by Danial Ramezani (teaching assistant).
