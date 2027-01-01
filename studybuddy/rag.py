from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from studybuddy.kb import build_index, get_retriever
from studybuddy.llm import get_llm

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer only from the context below. If the answer is not in it, "
        'say "I don\'t know from these notes." End with the sources you used.\n\n'
        "Context:\n{context}",
    ),
    ("human", "{question}"),
])


def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )


def build_rag_chain(k: int = 4, search_type: str = "similarity"):
    store = build_index()
    retriever = get_retriever(store, search_type=search_type, k=k)
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | rag_prompt
        | get_llm()
        | StrOutputParser()
    )
    return chain, retriever


def ask_notes(question: str, k: int = 4):
    """Returns (answer_text, list_of_source_docs)."""
    chain, retriever = build_rag_chain(k=k)
    docs = retriever.invoke(question)
    answer = chain.invoke(question)
    return answer, docs