from flask import Blueprint, request, jsonify
from services.gpt_handler import ask_gpt
from services.summarizer import summarize_dataframe
from routes.upload import data_store

query_bp = Blueprint('query', __name__)

@query_bp.route('/', methods=['POST'])
def query():
    data = request.get_json()
    session_id = data['session_id']
    prompt = data['prompt']

    df = data_store.get(session_id)
    if df is None:
        return jsonify({'error': 'Invalid session ID'}), 400

    summary = summarize_dataframe(df)
    result = ask_gpt(prompt, summary)
    return jsonify(result)
