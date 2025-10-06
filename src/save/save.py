import os

def save_graph(data: bytes, output_path: str = "./output/graph.png"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(data)
    return output_path
