from .config import *
import json

FILE_NAME = "gen-lang-client.json"

def load_google_json():
    data = {
        "type": GOOGLE_TYPE,
        "project_id": GOOGLE_PROJID,
        "private_key_id": GOOGLE_PKEYID,
        "private_key": GOOGLE_PKEY,
        "client_email": GOOGLE_CLIENT_EMAIL,
        "client_id": GOOGLE_CLIENT_ID,
        "auth_uri": GOOGLE_AUTH_URI,
        "token_uri": GOOGLE_TOKEN_URI,
        "auth_provider_x509_cert_url": GOOGLE_AUTH_CERT,
        "client_x509_cert_url": GOOGLE_CLIENT_CERT,
        "universe_domain": GOOGLE_UNIVERSE,
    }

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=2)