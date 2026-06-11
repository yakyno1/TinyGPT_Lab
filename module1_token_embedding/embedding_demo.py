import torch
import torch.nn as nn

embedding = nn.Embedding(
    num_embeddings=10,
    embedding_dim=4
)

token_ids = torch.tensor([1,2,3])

output = embedding(token_ids)

print(output)
print(output.shape)