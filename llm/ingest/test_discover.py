from llm.config.settings import load_settings
from llm.ingest.discover import discover_documents

settings = load_settings()
docs = discover_documents(settings)

print(f"Trovati {len(docs)} documenti")

for d in docs:
    print(d.path)