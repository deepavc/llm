#pip install transformers torch sentence-transformers

#huggingface transformers library for bert similarity

from sentence_transformers import SentenceTransformer, util

# create list of tuple with two different sentences related to each other and also unrelated     to each other   
sentences = [("The cat is on the table", "The cat is on the table"),
             ("The cat is on the table", "The dog is on the table"),    
                ("The cat is on the table", "The cat is under the table"),
                ("The cat is on the table", "The cat is on the roof"),
                ("The cat is on the table", "I have a pet"),
                ("The cat is on the table", "i love pizza"),
                ("The cat is on the table", "I am getting my cat food"),
                ("The cat is on the table", "my pet barks at strangers")]
# load the pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')

for sentence1, sentence2 in sentences:    
    embedding1 = model.encode(sentence1)
    embedding2 = model.encode(sentence2)
    weights = util.cos_sim(embedding1, embedding2)
    print(f"Sentence 1: {sentence1}")
    print(f"Sentence 2: {sentence2}")
    print(f"Similarity Score: {weights.item():.4f}")
    print("-" * 50)


#  explain cosine similarity and how it is calculated in the context of sentence embeddings.
#  Cosine similarity is a measure of similarity between two non-zero vectors in an inner product space. 
#  It is defined as the cosine of the angle between them, which ranges from -1 to 1. In the context of sentence embeddings, 
#  each sentence is represented as a high-dimensional vector in a continuous vector    
#  space. The cosine similarity between two sentence embeddings is calculated using the formula: 
#           
#        cosine_similarity = (A . B) / (||A|| * ||B||)                                                                              
#                                                                                                                           
#  where A and B are the sentence embeddings, A . B is the dot product of the two vectors,
#  and ||A|| and ||B|| are the magnitudes (or norms) of the vectors. T
#  The resulting cosine similarity score indicates how similar the two sentences are in terms of their semantic meaning. 
#  A score close to 1 indicates high similarity, while a score close to -1 indicates low similarity.   
#  In the provided code snippet, the `util.cos_sim` function from the `sentence_transformers` 
#  library is used to calculate the cosine similarity between the two sentence embeddings. 
#  The resulting similarity score is printed for each pair of sentences, allowing us to compare their semantic similarity
#  based on their embeddings.
#       
#                   