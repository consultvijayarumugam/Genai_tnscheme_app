import os
from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

def build_faiss_db():
    print("🚀 Step 1: Scraping Tamil Nadu Government Schemes website...")
    url = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
    
    loader = WebBaseLoader(url)
    docs = loader.load()
    
    print("✂️ Step 2: Chunking document content into text snippets...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    splits = text_splitter.split_documents(docs)
    print(f"Generated {len(splits)} chunks.")
    
    print("🤖 Step 3: Computing embeddings and compiling FAISS index...")
    embeddings = OpenAIEmbeddings()
    
    # Create the FAISS vector database from our document chunks
    db = FAISS.from_documents(splits, embeddings)
    
    # Save the index locally so we don't have to scrape the site every time
    db.save_local("faiss_index")
    print("✅ FAISS local index successfully created and saved to 'faiss_index/'!")

if __name__ == "__main__":
    build_faiss_db()