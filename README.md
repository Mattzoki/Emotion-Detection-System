# Emotion Detection System

My final assignment for *Introduction to Human Language Technology* (MA Text Mining, Vrije Universiteit Amsterdam). It builds and compares emotion classifiers for short conversational utterances, using the seven labels anger, disgust, fear, joy, neutral, sadness and surprise.

The full report is `Final Assignment Report - Matt.pdf`.

## What it does

- Combines **MELD**, **WASSA** and tweet emotion data, plus annotated chat conversations with a Llama chatbot, into one training set with a stratified 4:1 train/dev split.
- Measures annotation quality with inter-annotator agreement (Fleiss' Kappa of about 0.49, which is moderate).
- Trains two bag-of-words **LinearSVC** classifiers:
  - **Precision model:** n-grams up to 5, stop-word removal that keeps negations and intensifiers, an intensifier feature, exclamation marks, and C = 0.27.
  - **Recall model:** minimum frequency filtering, n-grams up to 3, text length, an emotion-word list, class weights `balanced` and C = 0.07.
- Compares the models per class and examines hard sentences where the SVMs, BERT and Llama disagree.

## Results (dev set)

| Model | Macro F1 | Weighted F1 |
| --- | --- | --- |
| Precision classifier | 0.41 | 0.49 |
| Recall classifier | 0.48 | 0.54 |

The recall classifier handles minority classes such as fear and surprise better. Both struggle with subjective or ambiguous sentences, which matches the low annotator agreement.

## Layout

| Path | Contents |
| --- | --- |
| `Final Assignment Report - Matt.pdf` / `.docx` | Report |
| `ma-hlt-labs/lab5.final_assignment/` | `Precision_Model.ipynb`, `Recall_Model.ipynb`, utility scripts and adjudicated annotations |
| `ma-hlt-labs/lab0.llama/` | Llama chat and annotation notebooks and the annotated conversations |
| `ma-hlt-labs/lab1`–`lab4` | Course lab notebooks (toolkits, word meaning, machine learning, contextualised models) |
| `Powerpoints/` | Course slides |

The lab folders come from the course's [ma-hlt-labs](https://github.com/cltl/ma-hlt-labs) repository.

## Running

```bash
pip install scikit-learn pandas numpy matplotlib nltk spacy jupyter
```

Open `Precision_Model.ipynb` or `Recall_Model.ipynb` in `ma-hlt-labs/lab5.final_assignment/`.
