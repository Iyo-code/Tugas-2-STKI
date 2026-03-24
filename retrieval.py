from preprocessing import preprocess_text

def boolean_retrieval(query, inverted_index):
    # split manual dulu (biar operator kebaca)
    raw_tokens = query.lower().split()

    # pisahkan operator
    operators = []
    terms = []

    for token in raw_tokens:
        if token in ["and", "or", "not"]:
            operators.append(token)
        else:
            # preprocess tiap term
            processed = preprocess_text(token)
            if processed:
                terms.append(processed[0])

    # ambil semua dokumen
    all_docs = set()
    for docs in inverted_index.values():
        all_docs.update(docs)

    result = set()

    # =========================
    # AND
    # =========================
    if "and" in operators:
        result = inverted_index.get(terms[0], set()).copy()

        for term in terms[1:]:
            result = result.intersection(inverted_index.get(term, set()))

    # =========================
    # OR
    # =========================
    elif "or" in operators:
        for term in terms:
            result = result.union(inverted_index.get(term, set()))

    # =========================
    # NOT
    # =========================
    elif "not" in operators:
        if terms:
            result = all_docs - inverted_index.get(terms[0], set())

    # =========================
    # SINGLE TERM
    # =========================
    else:
        if terms:
            result = inverted_index.get(terms[0], set())

    return list(result)