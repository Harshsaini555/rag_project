from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("GRU.pdf")

docs = data.load()

# print 12th page content
print(docs[12].page_content)