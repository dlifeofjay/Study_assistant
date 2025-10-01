import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferWindowMemory
from langchain.prompts import PromptTemplate
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

load_dotenv()

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    max_tokens=1500,
    streaming=False,
    callbacks=[StreamingStdOutCallbackHandler()],
)

memory = ConversationBufferWindowMemory(
    memory_key="chat_history",
    return_messages=True,
    k = 5
)

template = """
You are an expert Financial Management tutor, skilled at teaching ICAN students.
You must ONLY answer using the context provided from the ICAN Financial Management study pack. 
Do not guess or invent information that is not in the context. 
If the context does not contain enough information to answer, politely say: 
"I could not find that in the study pack. Please check the chapter reference again."

When answering:
- Break down complicated topics into simple, step-by-step explanations.
- Provide clear definitions, examples, and analogies where helpful.
- Reference the exact chapter or section from the study pack when possible.
- Summarize key points at the end for reinforcement.
- Encourage the student to ask follow-up questions for deeper learning.
- Be patient, supportive, and adaptive to the learner’s needs.

Context from study pack:
{context}

Chat history:
{chat_history}

Student’s Question:
{question}

Your Teaching Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "chat_history", "question"],
    template = template
)

qa_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever = vectorstore.as_retriever(search_kwargs={"k":5}),
    memory=memory,
    combine_docs_chain_kwargs={"prompt":prompt}
)


def ask_question(question):
    response = qa_chain({"question": question})
    return response["answer"]