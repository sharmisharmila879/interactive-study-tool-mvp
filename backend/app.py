    from flask import Flask, request, jsonify, send_file
    from flask_cors import CORS
    import os
    import tempfile
    import json

    # Optional: requires 'openai' package and OPENAI_API_KEY env var.
    try:
        import openai
    except Exception:
        openai = None

    app = Flask(__name__)
    CORS(app)

    OPENAI_KEY = os.environ.get("OPENAI_API_KEY")

    def call_openai(prompt, model="gpt-4o-mini"):
        if openai is None or not OPENAI_KEY:
            # Mock response when API key not present
            return {"text": "This is a mock LLM response. Set OPENAI_API_KEY to get real responses."}
        openai.api_key = OPENAI_KEY
        resp = openai.ChatCompletion.create(model=model, messages=[{"role":"user","content":prompt}], max_tokens=500)
        return {"text": resp.choices[0].message.content}

    @app.route("/api/ingest", methods=["POST"])
    def ingest():
        # Accepts JSON with 'text' field or uploaded PDF file (simple)
        data = request.json or {}
        text = data.get("text", "")
        # In a full implementation, you'd parse PDF, chunk text, embed into a vector DB.
        # For MVP we just save the text to a temporary file and return an ID.
        doc_id = "doc_" + str(abs(hash(text)) % (10**8))
        tmp = tempfile.mkdtemp()
        path = os.path.join(tmp, doc_id + ".txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return jsonify({"doc_id": doc_id, "message":"ingested (local file)", "path": path})

    @app.route("/api/qa", methods=["POST"])
    def qa():
        body = request.json or {}
        query = body.get("query", "")
        doc_text = body.get("text", "")
        prompt = f"""You are an assistant that answers student questions based on the provided chapter and videos.

Chapter:\n{doc_text}\n\nQuestion: {query}"""
        resp = call_openai(prompt)
        return jsonify({"answer": resp["text"]})

    @app.route("/api/audio-dialogue", methods=["POST"])
    def audio_dialogue():
        body = request.json or {}
        topic = body.get("topic", "Explain the core concept.")
        # Create a two-person dialogue using the LLM (mocked if no key)
        prompt = f"""Generate a natural two-person dialogue between a Teacher and a Student about: {topic}. Keep it short (5-8 turns) and label speakers."""
        resp = call_openai(prompt)
        dialogue = resp["text"]
        return jsonify({"dialogue": dialogue})

    @app.route("/api/video-summary", methods=["POST"])
    def video_summary():
        body = request.json or {}
        video_text = body.get("transcript", "")
        prompt = f"""Create a concise video summary (bullet points) and 60-second study tip for this transcript:\n\n{video_text}"""
        resp = call_openai(prompt)
        return jsonify({"summary": resp["text"]})

    if __name__ == "__main__":
        app.run(host="0.0.0.0", port=8080, debug=True)
