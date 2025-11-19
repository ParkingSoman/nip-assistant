import os
from dotenv import load_dotenv
load_dotenv()

COLLECTION_NAME = "nip_docs"
DOCS_LIST = "langchain_docs.txt"

QDRANT_URL = "https://44a0da53-35cf-44a6-b812-3104617e2110.us-east-1-1.aws.cloud.qdrant.io"
QDRANT_API_KEY = os.environ["QDRANT_API_KEY"]

HUGGINGFACE_API_TOKEN = os.environ["HUGGINGFACEHUB_API_TOKEN"]

# Google Auth Stuff
GOOGLE_TYPE = os.environ["GOOGLE_TYPE"]
GOOGLE_PROJID = os.environ["GOOGLE_PROJID"]
GOOGLE_PKEYID = os.environ["GOOGLE_PKEYID"]
GOOGLE_PKEY = os.environ["GOOGLE_PKEY"]
GOOGLE_CLIENT_EMAIL = os.environ["GOOGLE_CLIENT_EMAIL"]
GOOGLE_CLIENT_ID = os.environ["GOOGLE_CLIENT_ID"]
GOOGLE_AUTH_URI = os.environ["GOOGLE_AUTH_URI"]
GOOGLE_TOKEN_URI = os.environ["GOOGLE_TOKEN_URI"]
GOOGLE_AUTH_CERT = os.environ["GOOGLE_AUTH_CERT"]
GOOGLE_CLIENT_CERT = os.environ["GOOGLE_CLIENT_CERT"]
GOOGLE_UNIVERSE = os.environ["GOOGLE_UNIVERSE"]
