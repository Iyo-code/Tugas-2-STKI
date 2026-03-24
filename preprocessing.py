import os
import re
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

# =========================
# LOAD CORPUS
# =========================
def natural_sort_key(filename):
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', filename)]

def load_corpus(folder_path):
    documents = []
    filenames = []

    files = sorted(os.listdir(folder_path), key=natural_sort_key)

    for filename in files:
        if filename.endswith(".txt"):
            path = os.path.join(folder_path, filename)

            with open(path, 'r', encoding='utf-8') as file:
                text = file.read()

                documents.append(text)
                filenames.append(filename)

    return documents, filenames

# =========================
# PREPROCESSING
# =========================

# buat stemmer
factory = StemmerFactory()
stemmer = factory.create_stemmer()


def preprocess_text(text):
    # 1. case folding (huruf kecil semua)
    text = text.lower()

    # 2. hapus simbol/angka
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # 3. tokenizing (pecah jadi kata)
    tokens = text.split()

    # 4. stemming (WAJIB)
    tokens = [stemmer.stem(word) for word in tokens]

    return tokens