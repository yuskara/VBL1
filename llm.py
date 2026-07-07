import subprocess
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='frontend')

def llm_query(system_instructions, user_prompt, model, max_tokens=100):
    prompt = f"System:\n{system_instructions}\n\nUser:\n{user_prompt}"

    try:
        result = subprocess.run(
            ['ollama', 'run', model, prompt],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
            text=True,
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        error_message = e.stderr.strip() or e.stdout.strip()
        print(f"Error while querying Ollama: {error_message}")
        return f"Ollama hata: {error_message}"
    except FileNotFoundError:
        return 'Ollama CLI bulunamadi. Lutfen "ollama" komutunun yüklü oldugundan emin olun.'
    except Exception as e:
        print(f"Unknown error while querying Ollama: {e}")
        return str(e)

@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/query', methods=['POST'])
def query():
    data = request.get_json()
    model = data.get('model','')
    system = data.get('system', '')
    prompt = data.get('prompt', '')
    result = llm_query(system, prompt, model)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)

