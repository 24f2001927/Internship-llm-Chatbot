# AI Chat Bot - Web Interface

A modern chat interface powered by LLM (Llama-3.3-70B-Instruct) with tool selection, source tracking, and dark/light theme support.

## Features

✨ **Smart Tool Selection**
- Automatically detects the best tool for queries
- Support for: Web Search, Calculator, Science, Code

📝 **Rich Chat Interface**
- Clean, modern UI with message history
- Real-time streaming responses
- Tool selection badges with sources

🌓 **Theme Support**
- Light and Dark modes
- Persistent theme preference
- Smooth transitions

🔧 **Available Tools**
- **Web Search**: Search across the web for information
- **Calculator**: Perform mathematical calculations
- **Science**: Science and scientific knowledge
- **Code**: Programming and code-related queries

## Tech Stack

- **Backend**: Python 3.x with Flask
- **Frontend**: HTML, CSS, JavaScript (embedded in single HTML file)
- **LLM**: Llama-3.3-70B-Instruct via OpenAI-compatible API
- **Styling**: CSS3 with CSS Variables for theming

## Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure API:**
   - Update the API key and base URL in `app.py` if needed
   - Default: `http://dgx5.humanbrain.in:8999/v1`

3. **Run the application:**
```bash
python app.py
```

4. **Access the chat interface:**
   - Open your browser
   - Navigate to `http://localhost:5000`

## Usage

1. **Type a question**: Click on the message input field and type your question
2. **Send message**: Press Enter or click the send button
3. **View response**: The AI will respond with:
   - Answer to your question
   - Tool used for processing
   - Sources referenced
4. **Toggle theme**: Click the sun/moon icon to switch between light and dark modes

## Project Structure

```
UI-chatbotV2/
├── app.py                 # Flask backend with LLM integration
├── templates/
│   └── index.html        # Frontend with embedded CSS and JavaScript
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## API Endpoints

### GET `/`
- Returns the main chat interface HTML

### POST `/api/chat`
- Sends a user message and receives AI response
- Body: `{"message": "user query"}`
- Response includes: answer, tool used, sources, timestamp

### GET `/api/tools`
- Returns available tools and their descriptions

## Customization

### Add More Tools
Edit the `TOOLS` dictionary in `app.py`:
```python
TOOLS = {
    "tool_key": {
        "name": "Tool Name",
        "description": "Tool description",
        "icon": "🎯"
    }
}
```

### Change LLM Model
Update the `model` parameter in the `chat()` function:
```python
response = client.chat.completions.create(
    model="your-model-name",
    ...
)
```

### Customize Theme
Modify CSS variables in `index.html`:
```css
:root {
    --primary-color: #0066cc;
    --secondary-color: #00a8ff;
    --background: #ffffff;
    --surface: #f5f5f5;
    --text: #1a1a1a;
    --text-light: #666666;
}
```

## Troubleshooting

1. **Connection refused**: Ensure Flask app is running on port 5000
2. **API errors**: Check the base_url and api_key in `app.py`
3. **Theme not persisting**: Ensure browser allows localStorage

## License

Open source - feel free to modify and distribute

## Support

For issues or questions, refer to the code comments or modify as needed for your use case.
