from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama


llm=Ollama(model="gemma4:e4b-it-qat"  ,
    base_url="http://host.docker.internal:11434")
loader=TextLoader("policy.txt",encoding="utf-8")
docs=loader.load()


splitter=CharacterTextSplitter(chunk_size=200,chunk_overlap=20)
chunks=splitter.split_documents(docs)

embeddings = OllamaEmbeddings(model="nomic-embed-text"  ,
    base_url="http://host.docker.internal:11434")
vectorstore=Chroma.from_documents(chunks,embeddings)

qa=RetrievalQA.from_chain_type(

    llm=llm,
    retriever=vectorstore.as_retriever()


)

def run_rag(question:str):
    return qa.run(question)
