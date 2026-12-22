import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY is not found in .env")

client= OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

def ask_questions(question):
     response=client.responses.create(
        model="openrouter/free",
        temperature=0.7,
        max_output_tokens=500,
        input= [{"role":"system",
        
        "content":"you are an helpfull AI assistant,Give the clear and simple answers."},
        {"role":"user",
         "content":question
        }    
    ]
)
     print(response.output_text)
     print(f"input_tokens:{response.usage.input_tokens}")
     print(f"output_tokens:{response.usage.output_tokens}")

     response=client.responses.create(
         model="openrouter/free",
         temperature=0.3,
         instructions="you are the helpfull assistant.",
         input="explain llm using python concept" 


     )
     print(response.output_text)
     
def main():

    print("\n==== OPENROUTER Q&A APP ====")
    print("Type 'exit' to quit.")
    while True:
        question = input("You:").strip()
        if question.lower()=="exit":
            print("thankyou for using Q&A app")
            break
        if not question:
            print("enter valid question")
            continue
        try: 
            answer=ask_questions(question)
            print("\nAI:",answer)
        except Exception as e:
            print("\n ERROR",e)
            

if __name__ == "__main__":
    main()
    