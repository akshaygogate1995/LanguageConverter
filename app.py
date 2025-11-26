
        import os
        from flask import Flask, request, jsonify
        from werkzeug.exceptions import BadRequest
        import openai

        # Read API key from environment
        OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        if not OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY environment variable is not set.")

        # Configure OpenAI
        openai.api_key = OPENAI_API_KEY

        app = Flask(__name__)

        @app.route('/health', methods=['GET'])
        def health():
            return jsonify({"status": "ok"})

        @app.route('/translate', methods=['POST'])
        def translate():
            try:
                payload = request.get_json(force=True)
            except BadRequest:
                return jsonify({"error": "Invalid JSON body"}), 400

            if not payload:
                return jsonify({"error": "Missing JSON body"}), 400

            text = payload.get('text')
            target_language = payload.get('target_language')

            if not text:
                return jsonify({"error": "'text' is required"}), 400
            if not target_language:
                return jsonify({"error": "'target_language' is required"}), 400

            prompt = f"Translate the following text to {target_language}.

Text: {text}

Provide only the translated output without additional commentary."

            try:
                # ChatCompletion (legacy) for compatibility with simple examples
                response = openai.ChatCompletion.create(
                    model="gpt-4",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0
                )
                translated_text = response.choices[0].message["content"].strip()
            except Exception as e:
                return jsonify({"error": f"Translation failed: {str(e)}"}), 500

            return jsonify({"translated_text": translated_text})

        if __name__ == '__main__':
            app.run(host='0.0.0.0', port=5000)
