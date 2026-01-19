from rag_store import add_documents

def load_knowledge():
    add_documents([
        "Revenue growth indicates strong market demand.",
        "High debt combined with negative growth increases financial risk.",
        "Cash flow stability is critical for long-term sustainability.",
        "Declining margins may indicate operational inefficiencies.",
        "Consistent profit growth improves investor confidence."
    ])

    print(" RAG knowledge loaded")