from sentence_transformers import SentenceTransformer, util


#create a list of sentence related to car racing and also unrelated to car racing
sentences = ["I love formula 1 racing", 
              "Formula 1 is my favorite sport",
              "I enjoy watching car racing", 
              "I am a big fan of formula 1", 
              "I have a pet cat", 
              "I love pizza", 
              "I am getting my cat food",
               "my pet barks at strangers"]            


query = "I cant wait for the formaula 1 season to start"

#load the pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')
#encode the query and sentences into embeddings
query_embedding = model.encode(query)
sentence_embeddings = model.encode(sentences)

results = util.semantic_search(query_embedding, sentence_embeddings, top_k=5)
print("raw results from semantic search:", results)  # This will print the raw results from the semantic search, which includes the indices of the most similar sentences and their similarity scores.
print("="*50)  # This will print the raw results from the semantic search, which includes the indices of the most similar sentences and their similarity scores.
print("Query:", query)
print("Top 3 most similar sentences:")
for result in results[0]:
    print(f"Sentence: {sentences[result['corpus_id']]}, Similarity Score: {result['score']:.4f}")   
