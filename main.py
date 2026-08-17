# import os
# from google import genai
# from google.genai import types

# # Create Gemini client
# client = genai.Client(
#     api_key=
# )

# # Chat configuration
# config = types.GenerateContentConfig(
#     system_instruction="You are a helpful assistant."
# )

# # Create chat
# chat = client.chats.create(
#     model="gemini-3.6-flash",
#     config=config,
# )

# # Chat loop
# while True:
#     user_input = input("Ask a question (or type 'exit' to quit): ")

#     if user_input.lower() == "exit":
#         print("Goodbye!")
#         break

#     try:
#         response = chat.send_message(user_input)
#         print("\nGemini:", response.text)
#         print()

#     except Exception as e:
#         print(f"\nError: {e}\n")

