from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime

app = Flask(__name__)
CORS(app)  # This allows your HTML to talk to the Flask server

@app.route('/save', methods=['POST'])
def save_data():
    try:
        data = request.json
        expense = data.get('expense', '')
        category = data.get('category', '')
        
        # Create a formatted string with timestamp
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        entry = f"{timestamp} | Expense: {expense} | Category: {category}\n"
        
        # Append to file
        with open('data.txt', 'a') as f:
            f.write(entry)
        
        return jsonify({'success': True, 'message': 'Data saved'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)