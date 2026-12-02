# Automated Question Generation (AQG) using NLP

## 📌 Project Overview

This project focuses on learning and implementing **Natural Language Processing (NLP)** techniques for Automated Question Generation (AQG).

It contains basic Python scripts in the `tutorial` folder that demonstrate different NLP concepts and practical implementations used during the learning process.

The project also includes two final implementations of the Automated Question Generation system:

- **AGQv1:** Generates questions based on context entered directly by the user.
- **AGQv2:** Generates questions automatically by reading context from a `.txt` file.

The main objective is to generate meaningful questions from a given text using NLP techniques and a pre-trained T5 model.
 ----------------------------------------
| py -m pip install -r requirements.txt  |
| py -m spacy download en_core_web_sm    |
 ----------------------------------------
## 📂 Project Structure

```text
Automated-Question-Generation/
│
├── tutorial/
│   ├── tokenization.py
│   ├── sentence_tokenization.py
│   ├── stopwords.py
│   ├── stemming.py
│   ├── lemmatization.py
│   └── other NLP practice scripts
│
├── AGQv1.py
├── AGQv2.py
├── context.txt
├── requirements.txt
└── README.md
```

*Note: The tutorial folder contains Python practice scripts for learning NLP. The filenames shown above are examples; adjust them to match your actual files.*
