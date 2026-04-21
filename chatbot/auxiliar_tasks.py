from chatbot.models import Mensaje
from langchain_core.messages import AIMessage, HumanMessage

from collections import Counter

def chroma_router(inputs, router_db):
    query = inputs["input_query"]
    
    results = router_db.similarity_search(query, k=3)
    
    votes = [doc.metadata["route"] for doc in results]
    
    vote_counts = Counter(votes)
    winner = vote_counts.most_common(1)[0][0]

    print(f"chroma: {winner == "MANUAL_ROUTE"}")
    return winner == "MANUAL_ROUTE"

def check_for_uri(input: dict) -> bool:
    return bool(input.get("image_uri"))

def return_video_link(docs):
    return list({(doc.metadata['source'], doc.metadata['title']) for doc in docs})

def has_history(input: dict) -> bool:
    return len(input.get("chat_history", [])) > 0

async def fetch_history_for_chain(input_dict, limit = 10):
    idConversacion = input_dict.get("idConversacion")

    messages_data = Mensaje.objects.filter(
        conversacion__id_conversacion=idConversacion
    ).order_by('-fecha_envio').values('contenido_mensaje', 'chatbot_mensaje')[:limit]

    history_buffer = []

    async for data in messages_data:
        if data['chatbot_mensaje']:
            history_buffer.append(AIMessage(content=data['contenido_mensaje']))
        else:
            history_buffer.append(HumanMessage(content=data['contenido_mensaje']))

    return list(reversed(history_buffer))
