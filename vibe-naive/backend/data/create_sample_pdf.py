"""Generates backend/data/sample_docs/sample_rag_knowledge.pdf (run once)."""
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

CONTENT = [
    ("1. Introduction to Artificial Intelligence",
     "Artificial Intelligence (AI) is the field of computer science that builds systems able to perform tasks that normally need human intelligence, such as understanding language, recognising images, making decisions and learning from data. Modern AI is mostly based on machine learning, where a program learns patterns from examples instead of following hand-written rules. Deep learning, a branch of machine learning, uses neural networks with many layers and powers most of today's AI breakthroughs."),
    ("2. Introduction to Large Language Models",
     "A Large Language Model (LLM) is a neural network trained on huge amounts of text to predict the next word in a sentence. By doing this at scale, it learns grammar, facts and reasoning patterns. Examples include Llama, GPT and Claude. LLMs can answer questions, summarise text and write code. However, an LLM only knows what it saw during training, and it can produce confident but wrong answers, which is called hallucination. It also cannot see your private documents."),
    ("3. What is Retrieval-Augmented Generation?",
     "Retrieval-Augmented Generation (RAG) is a technique that gives an LLM access to external knowledge at question time. Instead of relying only on what the model memorised, the system first retrieves relevant passages from a document collection and then asks the LLM to answer using those passages. RAG reduces hallucination, lets the model use private or recent data, and avoids the cost of retraining the model."),
    ("4. What is Naive RAG?",
     "Naive RAG is the simplest form of RAG. It follows a straight pipeline with no extra tricks: the user question is converted to an embedding, the most similar chunks are retrieved from a vector database, the chunks are inserted into a prompt, and the LLM generates the answer. Naive RAG does not use reranking, query rewriting, hybrid search or agents. It is the best starting point for learning how RAG works."),
    ("5. RAG Architecture",
     "A RAG system has two flows. The ingestion flow runs when documents are added: the document is loaded, split into chunks, each chunk is converted into an embedding, and the embeddings are stored in a vector database. The question-answering flow runs when a user asks something: the question is embedded, a similarity search finds the top matching chunks, a prompt is built from those chunks and the question, and the LLM produces the final answer."),
    ("6. Document Ingestion",
     "Document ingestion is the process of preparing documents so they can be searched. For a PDF, the first step is text extraction, where a library such as PyPDF reads the text on each page. The extracted text is then cleaned, split into chunks, embedded and stored along with metadata such as the file name and page number. Ingestion is done once per document, not once per question."),
    ("7. Text Chunking",
     "Text chunking means splitting long text into smaller pieces. This is needed because embedding models and LLMs have limited input sizes, and because small focused chunks give more precise search results. A common setting is a chunk size of about 500 to 1000 characters with a small overlap of 50 to 100 characters. The overlap keeps sentences that fall on a boundary from losing their meaning. Recursive character splitters try to break text at paragraphs, then sentences, then words."),
    ("8. Embeddings",
     "An embedding is a list of numbers that represents the meaning of a piece of text. Texts with similar meaning have embeddings that are close together in vector space. The model all-MiniLM-L6-v2 from Sentence Transformers produces embeddings with 384 dimensions and runs fast on a normal laptop. The same embedding model must be used for both document chunks and user questions, otherwise the vectors cannot be compared."),
    ("9. Vector Databases",
     "A vector database stores embeddings and can quickly find the ones closest to a query vector. ChromaDB is an open-source vector database that is easy to run locally and can persist data on disk. Along with each vector, it stores the original chunk text and metadata, so the application can show the source of every answer. Deleting a document means deleting all of its vectors from the database."),
    ("10. Similarity Search",
     "Similarity search compares the question embedding with all stored chunk embeddings and returns the closest ones. Closeness is usually measured with cosine similarity, which looks at the angle between two vectors, or with Euclidean distance. A smaller distance means the chunk is more related to the question. The search returns the top K results, where K is often 3 to 5."),
    ("11. Context Retrieval",
     "Context retrieval is the step where the top matching chunks are fetched and prepared for the LLM. The chunks are placed in the prompt as context, together with the user question and clear instructions such as: answer only from the context, and say so if the answer is not available. This grounding instruction is what keeps the model from inventing facts. Showing the retrieved chunks to the user also helps them verify the answer."),
    ("12. Advantages and Limitations of Naive RAG",
     "Advantages: Naive RAG is simple to build and easy to understand, works with private documents, gives answers with traceable sources, and needs no model training. Limitations: retrieval quality depends entirely on chunking and embeddings, so relevant information can be missed. It cannot combine facts spread over many documents well, does not rewrite poor questions, and has no reranking step to fix wrong matches. If the retrieved chunks are irrelevant, the answer will be poor. Advanced RAG methods exist to address these problems."),
]


def build_pdf(output_path):
    styles = getSampleStyleSheet()
    story = [Paragraph("RAG Knowledge Guide", styles["Title"]), Spacer(1, 12)]
    for heading, body in CONTENT:
        story += [Paragraph(heading, styles["Heading2"]), Paragraph(body, styles["BodyText"]), Spacer(1, 10)]
    SimpleDocTemplate(str(output_path), pagesize=A4).build(story)


if __name__ == "__main__":
    build_pdf(Path(__file__).parent / "sample_docs" / "sample_rag_knowledge.pdf")
    print("Sample PDF created.")
