from preprocessing import load_corpus, preprocess_text
from indexing import build_vocabulary, build_incidence_matrix, build_inverted_index
from retrieval import boolean_retrieval

# =========================
# LOAD CORPUS
# =========================
corpus, filenames = load_corpus("corpus")

# =========================
# PREPROCESSING
# =========================
processed_corpus = [preprocess_text(doc) for doc in corpus]

# =========================
# VOCABULARY
# =========================
vocab = build_vocabulary(processed_corpus)

print("\n=== VOCABULARY ===")
print(vocab)

# =========================
# INCIDENCE MATRIX
# =========================
inc_matrix = build_incidence_matrix(processed_corpus, vocab, filenames)

print("\n=== INCIDENCE MATRIX ===")
print(inc_matrix)

# =========================
# INVERTED INDEX
# =========================
inv_index = build_inverted_index(processed_corpus, filenames)

print("\n=== INVERTED INDEX ===")
for term, docs in inv_index.items():
    print(f"{term} -> {sorted(list(docs))}")

# =========================
# BOOLEAN RETRIEVAL (QUERY)
# =========================
print("\n=== BOOLEAN RETRIEVAL ===")

while True:
    query = input("\nMasukkan query (atau 'exit'): ")

    if query.lower() == "exit":
        print("Program selesai.")
        break

    result = boolean_retrieval(query, inv_index)

    print("Hasil dokumen:")
    print(sorted(result))