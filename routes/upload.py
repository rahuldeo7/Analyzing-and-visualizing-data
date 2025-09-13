from flask import Blueprint, request, jsonify
import pandas as pd
import uuid
import os

upload_bp = Blueprint('upload', __name__)
data_store = {}

@upload_bp.route('/', methods=['POST'])
def upload_file():
    file = request.files['file']
    if not file:
        return jsonify({'error': 'No file uploaded'}), 400

    session_id = str(uuid.uuid4())
    df = pd.read_csv(file)
    data_store[session_id] = df

    return jsonify({
        'session_id': session_id,
        'columns': list(df.columns)
    })
