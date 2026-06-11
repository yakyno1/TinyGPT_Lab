text = "我 喜欢 苹果"

tokens = text.split()

vocab = {
    "我": 1,
    "喜欢": 2,
    "苹果": 3
}

token_ids = [vocab[token] for token in tokens]

print("text:", text)
print("tokens:", tokens)
print("token_ids:", token_ids)