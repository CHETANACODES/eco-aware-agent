# Eco-Aware Agent
An intelligent agent designed to assist with environmental sustainability by providing general information and executing precise carbon/energy calculations.

## 🚀 Key Concepts Demonstrated
* **Agent System**: Uses a routing architecture to decide between conversational responses and tool execution.
* **Security Features**: Implements input validation via `security.py` to ensure data integrity.
* **Agent Skills**: Features modular skill-based tools for environmental impact calculations.

## 🛠️ Architecture
- **Brain (`agent_logic.py`)**: Uses Llama 3.1 to route user queries.
- **Hands (`tools.py`)**: Executes specific environmental math.
- **Security (`security.py`)**: Sanitizes inputs to prevent invalid processing.

## ⚙️ How to Setup
1. Install [Ollama](https://ollama.com/) and run `ollama pull llama3.1`.
2. Install requirements: `pip install ollama`.
3. Run the agent: `python main.py`.