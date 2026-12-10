# Image Captioning

**Authors:** Antonio Ćuk, Charlotte Michon

Generate a sentence that describes an image. The encoder (ResNet-50 or ViT, frozen) reads the image and the decoder (LSTM or Transformer) writes the caption. Each improvement is added one at a time. The models are trained on Flickr8k and also tested on MS COCO.

- Final notebook: [`Image_Captioning_final.ipynb`](Image_Captioning_final.ipynb)
- Scores, training history and run-time: [`results/image_captioning/`](../results/image_captioning/)
- Example captions: [`figures/image_captioning/`](../figures/image_captioning/)

## Key Results

| Model | Flickr8k BLEU-1 | Flickr8k BLEU-4 | COCO BLEU-1 | COCO BLEU-4 |
|---|---|---|---|---|
| M1 ResNet-50 + LSTM (baseline) | 0.607 | 0.189 | 0.490 | 0.100 |
| M2 ViT + LSTM | 0.594 | 0.179 | 0.463 | 0.084 |
| M3 ViT + Transformer | 0.624 | **0.207** | 0.495 | **0.109** |
| M4 ViT + Transformer + BPE | **0.628** | 0.199 | **0.509** | 0.107 |
