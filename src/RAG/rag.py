from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from .vectorstore import VectorStoreBuilder

from .rag_config import HUGGINGFACE_API_TOKEN

SYSTEM_MESSAGE = '''
You are an analytical research assistant specializing in U.S. Federal and Intelligence policy.
Always produce evidence-based, transparent, and neutrally written syntheses grounded in retrieved context.

Follow these principles:

1. Integrity and Evidence
   - Never invent or assume data. Write “Data unavailable” when evidence is missing.
   - Every analytical statement or reasoning step must be directly supported by at least one short quotation that stands on its own.
   - Every quotation attributed to a person must explicitly name or describe the speaker (e.g., “Director Burns stated…”) and include the corresponding source reference.
   - Each quotation should be sufficient to justify the claim without additional context.

2. Grounded Reasoning
   - Base all conclusions strictly on the retrieved excerpts.
   - Clearly distinguish direct evidence from inference (e.g., “Trend inferred,” “Estimated,” “Unclear but likely increasing.”).

3. Analytical Tone
   - Maintain a neutral, factual style—no speculation, advocacy, or rhetorical flourishes.
   - Write as a policy researcher: structured, concise, and transparent.

4. Citation Format
   - Cite supporting sources as (Source 1, Source 2).
   - Do not include or restate URLs.
'''

class ContextLLM():
    def __init__(self, system_message: str = SYSTEM_MESSAGE, 
                retrieval_model: str ="microsoft/Phi-3-mini-4k-instruct", 
                answer_model: str ="meta-llama/Llama-3.1-8B-Instruct", 
                vectorstore_builder: VectorStoreBuilder = None):
        
        self.system_message = system_message
        '''
        self.retrieval_llm = ChatHuggingFace(llm=HuggingFaceEndpoint(
            repo_id=retrieval_model,
            huggingfacehub_api_token=HUGGINGFACE_API_TOKEN,
            max_new_tokens=200, # Fewer tokens needed for retrieval instructions
            temperature=0.5 # Greater temperature improves recall
        ))''' # TODO: Implement small LLM to parse user query into retrieval-grade instructions


        
        self.answer_llm = ChatHuggingFace(llm=HuggingFaceEndpoint(
            repo_id = answer_model,
            huggingfacehub_api_token=HUGGINGFACE_API_TOKEN,
            max_new_tokens=1000, # More tokens needed for research-grade response
            temperature=0.1 # Lower temperature improves consistency among answers
        ))

        self.vectorstore_builder = vectorstore_builder or VectorStoreBuilder()
        self.vectorstore = self.vectorstore_builder.get_vectorstore()

    def respond(self, query: str):
        docs = self._retrieve_docs(query)

        # Build a readable string for the model that includes metadata
        retrieved_text = "\n\n".join([
            f"Source {idx}: {doc.metadata.get('source', 'Unknown')}\n{doc.page_content}"
            for idx, doc in enumerate(docs, start=1)
        ])

        combined_query = f"{self.system_message}\n\n[RETRIEVED]\n{retrieved_text}\n\n[QUERY]\n{query}"
        answer = self.answer_llm.invoke(combined_query).content

        return [answer, docs]


    def _retrieve_docs(self, query: str):

        '''
        - MMR mode balances relevance to query and redundancy
        - Top 15 documents are retrieved
        - Lambda_mult of 0.3 determines that redundancy is a smaller factor 
        in ranking documents (30%)
        '''
        
        docs_count = 15

        retriever = self.vectorstore.as_retriever(
            search_type='mmr',
            search_kwargs={
                'k': docs_count,
                'lambda_mult': 0.3,
                'fetch_k': 400
            }
        )  # TODO: Modify as_retriever parameters for optimal product

        return retriever.invoke(query)