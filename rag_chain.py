import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

# CHANGE THESE TWO LINES TO IMPORT FROM LANGCHAIN-CLASSIC:
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

load_dotenv()

def get_rag_response(user_query):
    # 1. Initialize the same embedding model used during ingestion
    embeddings = OpenAIEmbeddings()
    
    # 2. Load the locally saved FAISS vector database
    # allow_dangerous_deserialization=True is required to safely read local pickle files
    db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    
    # 3. Convert the database into a retriever to fetch top 3 matching chunks
    retriever = db.as_retriever(search_kwargs={"k": 3})
    
    # 4. Setup the Language Model (Using gpt-4o-mini for fast, cost-effective responses)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)
    
    # 5. Create a strict system prompt to avoid AI hallucinations
    system_prompt = (
        "You are an expert assistant specialized in Tamil Nadu Government Schemes.\n"
        "Answer the user's question accurately using ONLY the provided context below. "
        "If you do not know the answer or if it's not in the context, say 'I cannot find that information in the official scheme directory.'\n\n"
        "Context:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    # 6. Assemble and execute the LangChain retrieval workflow
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    response = rag_chain.invoke({"input": user_query})
    
    # Return both the text answer and the supporting source chunks for the UI to display
    return response["answer"], response.get("context", [])