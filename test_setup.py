try:
    import streamlit
    import langgraph
    import langchain
    import langchain_google_genai
    import pypdf
    print("All dependencies are installed correctly!")
except ImportError as e:
    print(f"Import Error: {e}")
    print("Please run: pip install -r requirements.txt")
