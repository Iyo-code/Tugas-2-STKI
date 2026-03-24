import pandas as pd


# =========================
# VOCABULARY
# =========================
def build_vocabulary(processed_corpus):
    vocab = set()

    for doc in processed_corpus:
        for term in doc:
            vocab.add(term)

    return sorted(list(vocab))


# =========================
# INCIDENCE MATRIX
# =========================
def build_incidence_matrix(processed_corpus, vocabulary, filenames):
    matrix = []

    for term in vocabulary:
        row = []
        for doc in processed_corpus:
            if term in doc:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)

    # pakai nama dokumen sebagai kolom
    df = pd.DataFrame(matrix, index=vocabulary, columns=filenames)

    return df


# =========================
# INVERTED INDEX
# =========================
def build_inverted_index(processed_corpus, filenames):
    inverted_index = {}

    for i, doc in enumerate(processed_corpus):
        for term in doc:
            if term not in inverted_index:
                inverted_index[term] = set()

            inverted_index[term].add(filenames[i])

    return inverted_index