from langchain_chroma import Chroma
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter, CharacterTextSplitter
from langchain_core.documents import Document

import os

# for video reader -> jsonl
import jsonlines

from chatbot.vectorize_docs.setup import (
                                        PERSIST_DIRECTORY,
                                        MANUAL_COLLECTION_NAME,
                                        VIDEO_COLLECTION_NAME,
                                        DOC_MANUAL,
                                        DOC_VIDEO
                                    )

from chatbot.vectorize_docs.auxiliar_tasks import (mostrar_error,
                                                    msg_start,
                                                    msg_finished)

class Vectorizer:
    
    def __init__(self, model_rag): #, model_routing):
        self.model_embeddings_rag = model_rag

        self.manual = ManualVector(
            model_embedding=self.model_embeddings_rag, 
            )

        self.video = VideoVector(
            model_embedding=self.model_embeddings_rag, 
            )

# parent
class Vector:
    
    def __init__(self, model_embedding, collection_name, path_input_doc):
        self.persist_directory = PERSIST_DIRECTORY
        self.model_embedding = model_embedding
        self.collection_name = collection_name
        self.path_input_doc = path_input_doc

    def chroma_create_or_load(self):
        return Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.model_embedding,
                collection_name=self.collection_name
            )

    def load(self):

        # show_message LOADING
        msg_start(f"Load DB for {self.collection_name}")

        # load
        vector_db = self.chroma_create_or_load()

        # show_message LOADED
        msg_finished(f"Load DB for {self.collection_name}")

        return vector_db

    def create(self):

        # show message initializing
        msg_start(f"Creation DB for {self.collection_name}")

        # read file
        doc_readed = self.own_read_docs()
        
        # set up chunkenizer
        splitter = self.own_set_splitter()
        
        # chunkenize
        splits_done = self.own_split(doc_readed, splitter)

        # save chunks into db
        vector_db = self.save_chunks(splits_done)

        # show message initialized
        msg_finished(f"Creation DB for {self.collection_name}")

        return vector_db

    def own_read_docs(self):
        print("Edit this func my friend")
        return None
    
    def own_set_splitter(self):
        print("Edit this func my friend")
        return None
    
    def own_split(self, doc_readed, splitter):
        print("Edit this func my friend")
        return doc_readed

    def save_chunks(self, splits_done):

        # create db if not exists
        final_db = self.chroma_create_or_load()
        final_db.delete_collection() # if exists delete it

        # initialize
        final_db = self.chroma_create_or_load()

        batch_size = 16

        # Insert in batches
        for i in range(0, len(splits_done), batch_size):
            batch = splits_done[i : i + batch_size]
            final_db.add_documents(batch)
            print(f"Batch {i // batch_size + 1} agregado")

        return final_db

    def create_or_load(self):
        
        import chromadb

        client = chromadb.PersistentClient(path=self.persist_directory)                            
        
        try:
            coll = client.get_collection(self.collection_name)
            
            # The DB exists
            return self.load()

        except:

            # The DB does not exists
            return self.create()

# filhos
class ManualVector(Vector):

    def __init__(self, model_embedding):
        super().__init__(
            model_embedding=model_embedding, 
            collection_name=MANUAL_COLLECTION_NAME,
            path_input_doc=DOC_MANUAL)

    def own_read_docs(self):

        markdown_text = ""
        try:
            with open(self.path_input_doc, 'r', encoding='utf-8') as f:
                markdown_text = f.read()
        except FileNotFoundError:
            mostrar_error(f"Error: The file '{self.path_input_doc}' was not found.")

        return markdown_text

    def own_set_splitter(self):

        headers_to_split_on = [
                ("#", "Header 1"),
                ("##", "Header 2"),
                ("###", "Header 3"),
                ("####", "Header 3"),
                ("#####", "Header 4"),
                ]

        manual_markdown_splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=headers_to_split_on,
            strip_headers=False
        )

        return manual_markdown_splitter

    def own_split(self, doc_readed, splitter):
        return splitter.split_text(doc_readed)

class VideoVector(Vector):

    def __init__(self, model_embedding):
        super().__init__(
            model_embedding=model_embedding, 
            collection_name=VIDEO_COLLECTION_NAME,
            path_input_doc=DOC_VIDEO)

    def own_read_docs(self):

        try:
            video_docs = []
            with jsonlines.open(self.path_input_doc, mode='r') as reader:
                for doc_dict in reader:
                    video_docs.append(Document(**doc_dict))
        except:
            # mi mostrar_error es mostrar_error(string): raise RuntimeError(string)
            mostrar_error(f"Error: The file '{self.path_input_doc}' was not found.")

        return video_docs

    def own_set_splitter(self):

        video_splitter = RecursiveCharacterTextSplitter(
            chunk_size = 2000, chunk_overlap=500
            )

        return video_splitter

    def own_split(self, doc_readed, splitter):
        return splitter.split_documents(doc_readed)