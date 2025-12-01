import os
from langchain_ollama import ChatOllama

def test_ollama():
    """
    Test if Ollama is working correctly with the llama3.2 model
    """
    try:
        # Initialize the LLM
        llm = ChatOllama(
            model="llama3.2",
            temperature=0.3,
            base_url="http://localhost:11434"
        )
        
        # Test query
        response = llm.invoke("What is mathematics?")
        print("Ollama is working correctly!")
        print("Response:", response.content)
        return True
    except Exception as e:
        print(f"Error testing Ollama: {str(e)}")
        return False

if __name__ == "__main__":
    test_ollama()