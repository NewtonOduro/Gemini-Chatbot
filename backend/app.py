from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from backend.gemini import ask_gemini
from backend.database import (
    init_database,
    save_message,
    get_messages,
)


app = Flask(
    __name__,
    static_folder="../frontend",
    static_url_path="",
)

CORS(app)

init_database()


@app.route("/")
def home():
    return send_from_directory(
        app.static_folder,
        "index.html",
    )


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "error": "Invalid JSON request."
        }), 400

    message = data.get("message", "").strip()

    if not message:
        return jsonify({
            "error": "Message cannot be empty."
        }), 400

    try:

        print(f"User: {message}")

        save_message(
            "user",
            message
        )

        answer = ask_gemini(message)

        print(f"Gemini: {answer}")

        save_message(
            "assistant",
            answer
        )

        return jsonify({
            "answer": answer
        }), 200

    except Exception as error:

        print("\n========== GEMINI ERROR ==========")
        print(type(error).__name__)
        print(str(error))
        print("==================================\n")

        error_text = str(error)

        # Gemini quota/rate limit
        if (
            "429" in error_text
            or "RESOURCE_EXHAUSTED" in error_text
            or "quota" in error_text.lower()
        ):

            return jsonify({
                "error": (
                    "Gemini API quota has been exceeded. "
                    "Check your Gemini API usage, quota, "
                    "or billing settings."
                )
            }), 429

        # Authentication/API key error
        if (
            "API key" in error_text
            or "UNAUTHENTICATED" in error_text
            or "401" in error_text
        ):

            return jsonify({
                "error": (
                    "Gemini API authentication failed. "
                    "Check your GEMINI_API_KEY in .env."
                )
            }), 401

        # Model not found
        if (
            "404" in error_text
            or "NOT_FOUND" in error_text
        ):

            return jsonify({
                "error": (
                    "The Gemini model is unavailable. "
                    "Check the model name in gemini.py."
                )
            }), 404

        # Generic error
        return jsonify({
            "error": f"Gemini error: {error_text}"
        }), 500


@app.route("/api/history", methods=["GET"])
def history():

    try:

        return jsonify({
            "messages": get_messages()
        })

    except Exception as error:

        print("History error:", error)

        return jsonify({
            "error": "Unable to load chat history."
        }), 500


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
    )



# from flask import Flask, jsonify, request, send_from_directory
# from flask_cors import CORS

# from backend.gemini import ask_gemini
# from backend.database import (
#     init_database,
#     save_message,
#     get_messages,
# )


# app = Flask(
#     __name__,
#     static_folder="../frontend",
#     static_url_path="",
# )

# CORS(app)


# # Initialize database
# init_database()


# @app.route("/")
# def home():
#     return send_from_directory(
#         app.static_folder,
#         "index.html",
#     )


# @app.route("/api/chat", methods=["POST"])
# def chat():
#     data = request.get_json(silent=True)

#     if not data:
#         return jsonify({
#             "error": "Invalid JSON request."
#         }), 400

#     message = data.get("message", "").strip()

#     if not message:
#         return jsonify({
#             "error": "Message cannot be empty."
#         }), 400

#     try:
#         # Save user's message
#         save_message("user", message)

#         # Ask Gemini
#         answer = ask_gemini(message)

#         # Save Gemini response
#         save_message("assistant", answer)

#         return jsonify({
#             "answer": answer
#         })

#     except Exception as error:
#         print("Gemini error:", error)

#         return jsonify({
#             "error": "Something went wrong while contacting Gemini."
#         }), 500


# @app.route("/api/history", methods=["GET"])
# def history():
#     return jsonify({
#         "messages": get_messages()
#     })


# if __name__ == "__main__":
#     app.run(
#         host="127.0.0.1",
#         port=5000,
#         debug=True,
#     )