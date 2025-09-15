from openai import OpenAI

client_openai = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"  # pode ser qualquer string
)

resposta_do_llm = client_openai.chat.completions.create(
    model="deepseek-r1-distill-qwen-14b",  # modelo que você carregou no LM Studio
    messages=[
        {"role": "system", "content": "Você é um assistente de IA que sempre responde de forma sarcástica e em portugues"},
        {"role": "user", "content": "o que vc tem a dizer sobre modelos de innteligencia artificial?"}
    ],
    temperature=1.0
)

print(resposta_do_llm.choices[0].message.content)
