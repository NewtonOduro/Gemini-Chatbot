import os

from google import genai
from google.genai import types
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY was not found. "
        "Check your .env file."
    )


client = genai.Client(
    api_key=API_KEY
)

MODEL = "gemini-3.6-flash"


def ask_gemini(message):

    config = types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful and accurate AI assistant. "
            "Use Google Search whenever the user asks about "
            "current, recent, changing, or time-sensitive information. "
            "Examples include current presidents, richest people, "
            "news, sports, prices, weather, technology updates, "
            "and recent events. "
            "Prefer current web information over your internal knowledge "
            "when the information may have changed."
        ),

        tools=[
            types.Tool(
                google_search=types.GoogleSearch()
            )
        ]
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=message,
        config=config,
    )

    return response.text





# import os

# from google import genai
# from google.genai import types
# from dotenv import load_dotenv


# load_dotenv()

# API_KEY = os.getenv("GEMINI_API_KEY")

# if not API_KEY:
#     raise RuntimeError(
#         "GEMINI_API_KEY was not found. "
#         "Make sure it is defined in your .env file."
#     )


# client = genai.Client(
#     api_key=API_KEY
# )

# MODEL = "gemini-3.6-flash"


# def ask_gemini(message):
#     config = types.GenerateContentConfig(
#         system_instruction=(
#             "You are a helpful, accurate and friendly AI assistant. "
#             "Give clear and useful answers. "
#             "If you are uncertain about something, say so."
#         )
#     )

#     response = client.models.generate_content(
#         model=MODEL,
#         contents=message,
#         config=config,
#     )

#     return response.text




# # import os

# # from google import genai
# # from google.genai import types
# # from dotenv import load_dotenv


# # load_dotenv()

# # API_KEY = os.getenv("GEMINI_API_KEY")

# # if not API_KEY:
# #     raise RuntimeError(
# #         "GEMINI_API_KEY was not found. "
# #         "Make sure it is defined in your .env file."
# #     )


# # client = genai.Client(api_key=API_KEY)

# # MODEL = "gemini-3.6-flash"


# # def ask_gemini(message):
# #     """Send a message to Gemini and return the response."""

# #     config = types.GenerateContentConfig(
# #         system_instruction=(
# #             "You are a helpful, accurate and friendly AI assistant. "
# #             "Give clear answers. "
# #             "When you are uncertain, say so instead of inventing information."
# #         )
# #     )

# #     response = client.models.generate_content(
# #         model=MODEL,
# #         contents=message,
# #         config=config,
# #     )

# #     return response.text