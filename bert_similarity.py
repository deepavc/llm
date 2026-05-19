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