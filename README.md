# Multi-Agent Chat Server

A Python-based web server that provides a chat interface to interact with multiple AI agents.

## Features

- Web-based chat interface
- Support for multiple AI agents
- GitHub Copilot / OpenAI integration
- Secure credential management

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file from the example:
   ```bash
   cp .env.example .env
   ```

3. Add your API credentials to `.env`:
   - For GitHub Models API: Add your GitHub token
   - For OpenAI: Add your OpenAI API key

4. Run the server:
   ```bash
   python server.py
   ```

5. Open your browser and navigate to `http://localhost:8080`

## Configuration

Edit the `.env` file to configure:
- API credentials
- Server port and host
- Agent preferences
