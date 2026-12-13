from Scrach.Phase4.VectorStore import add_chunks, retrive, create_collection
from Scrach.Phase4.articlefortest import article
from Scrach.Phase4.chunking import split_into_chunks

def Final_formated_source(question):
    # chunks_from_chunking = []
    collection_question = create_collection()
    for x in article(question):
        chunk = split_into_chunks(x["CleanText"])
        collection_from_vectorstore = add_chunks(chunk, x["URL"], x["Title"], collection_question)
        # chunks_from_chunking.extend(chunk)
    top6_results_from_vectorstore = retrive(question, collection_question)
    num_count = 1
    final_formated_string = ""
    for i in range(len(top6_results_from_vectorstore["documents"][0])):
        metadata = top6_results_from_vectorstore["metadatas"][0][i]
        final_formated_string += f"SOURCE {num_count}\n"
        final_formated_string += f"Title: {metadata['Title']}\n"
        final_formated_string += f"URL: {metadata['Url']}\n"
        final_formated_string += f"Content: {top6_results_from_vectorstore["documents"][0][i]}\n"
        final_formated_string += f"Distance: {top6_results_from_vectorstore["distances"][0][i]}\n"
        final_formated_string += "=+#=" *50
        final_formated_string += "\n"
        num_count += 1
    return final_formated_string, collection_question.name
# final_formated_source = Final_formated_source()
# print(final_formated_source)




