import os
from dotenv import load_dotenv
load_dotenv()

COLLECTION_NAME = "nip_docs"
DOCS_LIST = "langchain_docs.txt"

QDRANT_URL = "https://44a0da53-35cf-44a6-b812-3104617e2110.us-east-1-1.aws.cloud.qdrant.io"
QDRANT_API_KEY = os.environ["QDRANT_API_KEY"]

HUGGINGFACE_API_TOKEN = os.environ["HUGGINGFACEHUB_API_TOKEN"]