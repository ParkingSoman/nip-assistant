import os

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from langchain_qdrant import QdrantVectorStore
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import RetrievalMode

from langchain_qdrant import FastEmbedSparse
from .dense_embeddings import GeminiEmbeddings

from .config import *

class VectorStoreBuilder():
    def __init__(self, docs_list=DOCS_LIST, qdrant_url=QDRANT_URL, 
                 api_key=QDRANT_API_KEY, collection_name = COLLECTION_NAME, 
                 dense_embeddings=None, sparse_embeddings=None):
        self.qdrant_url = qdrant_url
        self.api_key = api_key
        self.docs_list = docs_list
        self.collection_name = collection_name
        self.dense_embeddings = dense_embeddings or GeminiEmbeddings()
        # TODO: Try using BM25 rather than FastEmbedSparse for better results? 
        # You already use semantic info within dense embeddings, your 
        # sparse embeddings should be purely lexical to balance it out
        self.sparse_embeddings = sparse_embeddings or FastEmbedSparse(model_name="prithivida/Splade_PP_en_v1")
        self.client = QdrantClient(url=self.qdrant_url, api_key=self.api_key) #TODO: Do not pass api key, may get logged
        self.urls = list()
        self.vectorstore = self._load_vectorstore()

    def get_vectorstore(self):
        return self.vectorstore
    
    def get_urls(self):
        if len(self.urls) == 0:
            with open(self.docs_list, "r") as f:
                return [line.strip() for line in f if line.strip()]
            
        return self.urls
         
    def _get_chunks(self, chunk_size=1200, chunk_overlap=200):
        splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap,
                                                  separators=["\n\n", "\n", ".", " "]) 

        chunks = []
        for url in self.get_urls():
            print(f"📥 Loading {url}")
            docs = WebBaseLoader(url).load()
            chunks.extend(splitter.split_documents(docs))

        return chunks

    '''
    TODO: Make a separate script which simply adds documents to the database so I don't have to erase it each time.
    I will have to erase it some times when trying out new embedding algorithms and stuff so also make an easy way to
    automatically add all the documents back when that happens.
    '''
    def _load_vectorstore(self, force_recreate: bool = False):    
        vectorstore = QdrantVectorStore.construct_instance(
            embedding=self.dense_embeddings,
            retrieval_mode=RetrievalMode.HYBRID,
            sparse_embedding=self.sparse_embeddings,
            client_options={"url": self.qdrant_url, "api_key": self.api_key},
            collection_name=self.collection_name,
            force_recreate=force_recreate
        )

        if force_recreate:
            vectorstore.add_documents(self._get_chunks()) 
        '''
            TODO
            This is not necessary now, but will become necessary with more documents, 
            Loading all chunks into python before sending may be bad. If you have 1 
            TB of documents, then a certain # of chunks should be loaded, then 
            added into vectorstore, then the chunk list should be restarted again. Essentially batching uploads.
            Otherwise the program may crash. I don't know when this is necessary to implement though...
        '''

        print(f"✅ Loaded existing Qdrant collection '{COLLECTION_NAME}'")
        return vectorstore