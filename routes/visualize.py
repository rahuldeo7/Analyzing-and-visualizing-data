from flask import Blueprint, request, jsonify
from services.plot_helper import create_plot
from routes.upload import data_store

visualize_bp = Blueprint('visualize', __name__)

@visualize_bp.route('/', methods=['POST'])
def visualize():
    data = request.get_json()
    session_id = data['session_id']
    columns = data['columns']

    df = data_store.get(session_id)
    if df is None:
        return jsonify({'error': 'Invalid session ID'}), 400

    image_data = create_plot(df, columns)
    return jsonify({'image': image_data})
