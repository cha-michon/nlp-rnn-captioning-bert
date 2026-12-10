# RNN Language Model

**Authors:** Antonio Ćuk, Charlotte Michon, Manuel Couto Casalderrey

Predict the next word of a text with an RNN, on 600 English and 600 French Wikipedia articles. We compare LSTM vs. GRU and 1-hot vs. Word2Vec input, then add causal attention and train a bilingual English + French model.

- Final notebook: [`RNN_Language_Modeling_remake_full.ipynb`](RNN_Language_Modeling_remake_full.ipynb)
- Data exploration: [`RNN_data_exploration.ipynb`](RNN_data_exploration.ipynb)
- Scores and run outputs: [`results/rnn_remake_results/`](../results/rnn_remake_results/)

## Key Results

Test perplexity on English (lower is better):

| Model | 1-hot | Word2Vec |
| --- | --- | --- |
| LSTM | 162.54 | 124.42 |
| GRU | 126.87 | 109.94 |
| GRU + Word2Vec + attention | | **84.29** |

Bilingual model vs. one model per language (same joint vocabulary):

| Test set | One language | Bilingual |
| --- | --- | --- |
| English | 122.75 | 132.84 |
| French | 91.59 | 78.62 |
