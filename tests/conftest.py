import os

for name in ("MONGODB_URI", "COSMOS_ENDPOINT", "COSMOS_KEY", "APPLICATIONINSIGHTS_CONNECTION_STRING"):
    os.environ[name] = ""
