import base64
import requests

graph = """graph TD
    A[config.py: Brain Settings] --> B[train.py: The Teacher]
    C[environment.py: The Simulator] --> B
    D[model.py: The Neural Network] --> B
    B -->|Plays 150,000 times| E[(fully_trained.zip)]
    E --> F[evaluate.py: The Tester]
    F --> G(evolution.gif)"""

encoded = base64.b64encode(graph.encode('utf-8')).decode('utf-8')
url = f"https://mermaid.ink/img/{encoded}"
response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
if response.status_code == 200:
    with open("architecture.png", "wb") as f:
        f.write(response.content)
    print("Success")
else:
    print(f"Failed: {response.status_code}")
