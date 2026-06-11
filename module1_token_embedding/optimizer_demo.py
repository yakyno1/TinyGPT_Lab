import torch

x = torch.tensor(
    [10.0],
    requires_grad=True
)

optimizer = torch.optim.SGD(
    [x],
    lr=0.1
)

for step in range(5):

    optimizer.zero_grad()

    loss = x * x

    loss.backward()

    optimizer.step()

    print(
        f"step={step}",
        f"x={x.item():.4f}",
        f"loss={loss.item():.4f}"
    )