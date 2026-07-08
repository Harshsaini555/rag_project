try:
	# Preferred: community package
	from langchain_community.document_loaders import TextLoader
except Exception:
	# Fallback to langchain package
	from langchain.document_loaders import TextLoader

data = TextLoader("notes.txt")

docs = data.load()

print(docs[0].page_content)