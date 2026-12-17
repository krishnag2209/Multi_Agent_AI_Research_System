import time
from agents import llm2



try:
    response = llm2.invoke(
        "Explain artificial intelligence in two sentences."
    )

    print(response.content)

except Exception as e:
    print(type(e).__name__)
    print(str(e))

