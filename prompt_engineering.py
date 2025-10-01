from google import genai
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    response=client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
    return response.text

def silly_prompt():
    print("Welcome to the ai prompt Engineering tutorial") 
    print("We will learn about clarity , specificity and contextual information")
    vague_prompt=input("please enter vague prompt")
    print("you vague prompt is:", vague_prompt)
    vague_prompt=generate_response(vague_prompt)
    print("AI response to the vague prompt")
    print(vague_prompt)

    specific_prompt=input("now make the prompt more specific")
    print("your specific is:", specific_prompt)
    specific_prompt=generate_response(specific_prompt)
    print(specific_prompt)

    contextual_prompt=input("now add contextual to your specific prompt")
    print("your contextual prompt:", contextual_prompt)
    contextual_prompt=generate_response(contextual_prompt)
    print(" AI response to the contextual prompt")
    print(contextual_prompt)

    print("reflection")
    print("1. how did the AI response change when the prompt was made more specific")
    print("2. How did the AI response improve with the added context")
    print("which prompt produced the most relevant and tailored response and why")

silly_prompt()

