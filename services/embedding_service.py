from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

class EmbeddingService:

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name = 'sentence-transformers/all-MiniLM-L6-v2',
            model_kwargs = {"device" : "cpu"},
            encode_kwargs = {"normalize_embeddings": True}    
        )

    def generate_embeddigns(self, text) : 
        return self.embeddings.embed_query(text)


    def generate_document_embeddings(self, document) :
        return self.embeddings.embed_documents(document)
