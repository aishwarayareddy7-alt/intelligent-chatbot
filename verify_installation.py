import os
import sys

print("1. Checking Python version...")
print(sys.version)

print("\n2. Checking Imports...")
try:
    import streamlit
    print("   - streamlit: OK")
    import langchain
    print("   - langchain: OK")
    import langgraph
    print("   - langgraph: OK")
    import langchain_google_genai
    print("   - langchain_google_genai: OK")
    import pypdf
    print("   - pypdf: OK")
    import faiss
    print("   - faiss: OK (cpu)")
except ImportError as e:
    print(f"   !! IMPORT ERROR: {e}")
    sys.exit(1)

print("\n3. Checking Graph Construction...")
try:
    # Set a dummy key for graph construction test if not present
    if "GOOGLE_API_KEY" not in os.environ:
        os.environ["GOOGLE_API_KEY"] = "dummy_key"
        print("   - Set dummy GOOGLE_API_KEY for build test")
    
    from agent_graph import build_graph
    graph = build_graph()
    print("   - Graph built successfully: OK")
except Exception as e:
    print(f"   !! GRAPH ERROR: {e}")
    sys.exit(1)

print("\n4. Checking PDF Utility...")
try:
    from utils import extract_text_from_pdf
    print("   - Utils imported: OK")
except Exception as e:
    print(f"   !! UTILS ERROR: {e}")
    sys.exit(1)

print("\n✅ VERIFICATION SUCCESSFUL! The app is ready to run.")
