from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1235/v1",
    api_key="local",
    timeout=120,
    max_retries=0
)

models = client.models.list()

for model in models.data:
    print(model.id)