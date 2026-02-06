from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import json
from datetime import datetime
import wikipedia

app = Flask(__name__)

# Initialize OpenAI client
client = OpenAI(
    api_key="EMPTY",
    base_url="http://dgx5.humanbrain.in:8999/v1"
)

# Tool definitions for the chatbot
TOOLS = {
    "web_search": {
        "name": "Web Search",
        "description": "Search across the web for information",
        "icon": "🔍"
    },
    "wikipedia": {
        "name": "Wikipedia",
        "description": "Search Wikipedia for facts and information",
        "icon": "📖"
    },
    "calculator": {
        "name": "Calculator",
        "description": "Perform mathematical calculations",
        "icon": "🔢"
    },
    "science": {
        "name": "Science",
        "description": "Science and scientific knowledge",
        "icon": "🧪"
    },
    "code": {
        "name": "Code",
        "description": "Programming and code-related queries",
        "icon": "💻"
    }
}

def determine_tool(user_message):
    """Determine which tool would be best for the user's query"""
    message_lower = user_message.lower()
    
    keywords = {
        "calculator": ["calculate", "math", "solve", "+", "-", "*", "/", "equation", "number"],
        "wikipedia": ["wikipedia", "define", "what is", "who is", "about", "explain", "tell me about"],
        "web_search": ["search", "find", "google", "web", "latest", "news", "current"],
        "science": ["science", "biology", "physics", "chemistry", "atom", "molecule", "reaction", "element"],
        "code": ["code", "program", "python", "javascript", "java", "function", "class", "debug", "error"]
    }
    
    for tool, keywords_list in keywords.items():
        if any(keyword in message_lower for keyword in keywords_list):
            return tool
    
    return "web_search"  # Default tool

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '')
        
        if not user_message.strip():
            return jsonify({'error': 'Empty message'}), 400
        
        # Determine the best tool for this query
        selected_tool = determine_tool(user_message)
        tool_info = TOOLS[selected_tool]
        
        # Search Wikipedia if tool is selected
        wikipedia_context = ""
        sources = ['LLM Model: Llama-3.3-70B-Instruct']
        
        if selected_tool == "wikipedia":
            try:
                # Search Wikipedia
                wikipedia.set_lang('en')
                search_results = wikipedia.search(user_message)
                
                if search_results:
                    try:
                        page = wikipedia.page(search_results[0])
                        wikipedia_context = f"\n\nWikipedia Reference:\n{page.summary[:500]}..."
                        sources.append(f"Wikipedia: {page.title}")
                    except wikipedia.exceptions.DisambiguationError:
                        # If disambiguation, try the first suggestion
                        try:
                            page = wikipedia.page(search_results[0], auto_suggest=False)
                            wikipedia_context = f"\n\nWikipedia Reference:\n{page.summary[:500]}..."
                            sources.append(f"Wikipedia: {page.title}")
                        except:
                            pass
                    except wikipedia.exceptions.PageError:
                        pass
            except Exception as e:
                print(f"Wikipedia search error: {e}")
        
        # Create system prompt with tool context
        system_prompt = f"""You are a helpful assistant. 
The user is asking a question that appears to be related to: {tool_info['name']}.
Provide a helpful and accurate response. 
If you're providing information from external sources, mention them.
Keep your response concise and informative.{wikipedia_context}"""
        
        # Call the LLM
        response = client.chat.completions.create(
            model="Llama-3.3-70B-Instruct",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.1,
            max_tokens=512
        )
        
        assistant_message = response.choices[0].message.content
        
        # Prepare response with tool info and sources
        return jsonify({
            'success': True,
            'tool_selected': selected_tool,
            'tool_name': tool_info['name'],
            'tool_icon': tool_info['icon'],
            'answer': assistant_message,
            'sources': sources,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tools', methods=['GET'])
def get_tools():
    """Return available tools"""
    return jsonify(TOOLS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
