import streamlit as st
from preprocessing import load_corpus, preprocess_text
from indexing import build_vocabulary, build_incidence_matrix, build_inverted_index
from retrieval import boolean_retrieval

# =========================
# CONFIG PAGE
# =========================
st.set_page_config(page_title="IR System", layout="wide")

# =========================
# LOAD DATA
# =========================
corpus, filenames = load_corpus("corpus")
processed_corpus = [preprocess_text(doc) for doc in corpus]

vocab = build_vocabulary(processed_corpus)
inc_matrix = build_incidence_matrix(processed_corpus, vocab, filenames)
inv_index = build_inverted_index(processed_corpus, filenames)

# =========================
# SIDEBAR
# =========================
st.sidebar.title("⚙️ Menu")
menu = st.sidebar.radio("Pilih Menu:", ["Search", "Vocabulary", "Incidence Matrix", "Inverted Index"])

# =========================
# HEADER
# =========================
st.title("📚 Sistem Temu Kembali Informasi")
st.write("Menggunakan Boolean Retrieval Model")

# =========================
# MENU: SEARCH
# =========================
if menu == "Search":
    st.subheader("🔍 Pencarian Dokumen")

    query = st.text_input("Masukkan Query", placeholder="contoh: fuzzy AND learning")

    if st.button("Cari"):
        result = boolean_retrieval(query, inv_index)

        st.write("### 📄 Hasil:")

        if result:
            for doc in result:
                st.success(doc)

                # tampilkan isi dokumen
                index = filenames.index(doc)
                st.write(corpus[index])
                st.divider()
        else:
            st.warning("Tidak ditemukan dokumen.")

# =========================
# MENU: VOCABULARY
# =========================
elif menu == "Vocabulary":
    st.subheader("📖 Vocabulary (Kata Unik)")
    st.write(vocab)

# =========================
# MENU: INCIDENCE MATRIX
# =========================
elif menu == "Incidence Matrix":
    st.subheader("📊 Incidence Matrix")
    st.dataframe(inc_matrix)

# =========================
# MENU: INVERTED INDEX
# =========================
elif menu == "Inverted Index":
    st.subheader("🔁 Inverted Index")

    for term, docs in inv_index.items():
        st.write(f"**{term}** → {sorted(list(docs))}")