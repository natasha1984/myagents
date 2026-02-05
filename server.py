"""
Multi-Agent Chat Server
A Flask-based web server for chatting with multiple AI agents
"""
import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from agents import AgentManager

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize agent manager
agent_manager = AgentManager()

# Store conversation history (in production, use a database)
conversations = {}


@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('chat.html')


@app.route('/api/agents', methods=['GET'])
def list_agents():
    """List all available agents"""
    agents = agent_manager.list_agents()
    return jsonify({
        "success": True,
        "agents": agents
    })


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    
    agent_id = data.get('agent_id', 'github')
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    if not message:
        return jsonify({
            "success": False,
            "error": "Message is required"
        }), 400
    
    # Get or create conversation history
    if session_id not in conversations:
        conversations[session_id] = {}
    
    if agent_id not in conversations[session_id]:
        conversations[session_id][agent_id] = []
    
    # Get response from agent
    response = agent_manager.chat(
        agent_id,
        message,
        conversations[session_id][agent_id]
    )
    
    # Update conversation history
    conversations[session_id][agent_id].append({
        "role": "user",
        "content": message
    })
    conversations[session_id][agent_id].append({
        "role": "assistant",
        "content": response
    })
    
    return jsonify({
        "success": True,
        "response": response,
        "agent_id": agent_id
    })


@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    data = request.json
    session_id = data.get('session_id', 'default')
    agent_id = data.get('agent_id')
    
    if session_id in conversations:
        if agent_id and agent_id in conversations[session_id]:
            conversations[session_id][agent_id] = []
        else:
            conversations[session_id] = {}
    
    return jsonify({
        "success": True,
        "message": "History cleared"
    })


if __name__ == '__main__':
    port = int(os.getenv('PORT', 8080))
    host = os.getenv('HOST', '0.0.0.0')
    
    print(f"Starting Multi-Agent Chat Server on {host}:{port}")
    print(f"Available agents: {agent_manager.list_agents()}")
    print(f"\n🌐 Open your browser to: http://localhost:{port}")
    
    app.run(host=host, port=port, debug=True)
