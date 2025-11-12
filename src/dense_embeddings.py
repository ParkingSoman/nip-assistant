from langchain_core.embeddings import Embeddings
from google import genai

class GeminiEmbeddings(Embeddings):
    def __init__(self, model="gemini-embedding-001"):
        self.client = genai.Client(vertexai=True)
        self.model = model
    
    def embed_query(self, text):
        res = self.client.models.embed_content(
            model=self.model,
            contents=text
        )

        return res.embeddings[0].values
    
    def embed_documents(self, texts: list[str]): #TODO: Batch embedding
        res = self.client.models.embed_content(
            model=self.model,
            contents=texts
        )

        return [item.values for item in res.embeddings]
