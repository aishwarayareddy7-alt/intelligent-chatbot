import time
from agent_graph import build_graph
from langchain_core.messages import HumanMessage, AIMessage

def test_document_processing():
    """
    Test document processing capabilities
    """
    print("Testing document processing capabilities...")
    
    # Build the graph
    graph = build_graph()
    
    # Simulate a document context
    sample_context = """
    Mathematics is a field of study that deals with numbers, quantities, shapes, and patterns. 
    It includes various branches such as arithmetic, algebra, geometry, and calculus.
    Arithmetic involves basic operations like addition, subtraction, multiplication, and division.
    Algebra uses variables and equations to solve problems.
    Geometry studies shapes, sizes, and properties of space.
    Calculus deals with rates of change and accumulation.
    """
    
    # Test queries
    test_queries = [
        ("explain", "What is arithmetic?"),
        ("summarize", "Summarize the document"),
        ("quiz", "Create a quiz on algebra"),
    ]
    
    # Initialize state with context
    initial_state = {
        "messages": [],
        "context": sample_context,
        "mode": "auto"
    }
    
    for mode, query in test_queries:
        print(f"\n--- Testing {mode.upper()} ---")
        print(f"Query: {query}")
        
        # Add the query to messages
        state = initial_state.copy()
        state["messages"] = initial_state["messages"] + [HumanMessage(content=query)]
        state["mode"] = mode
        
        # Time the response
        start_time = time.time()
        try:
            result = graph.invoke(state)
            end_time = time.time()
            
            response_time = end_time - start_time
            
            # Get the response
            response = result["messages"][-1].content
            print(f"Response time: {response_time:.2f} seconds")
            print(f"Response: {response}")
            
        except Exception as e:
            end_time = time.time()
            response_time = end_time - start_time
            print(f"Error after {response_time:.2f} seconds: {str(e)}")

if __name__ == "__main__":
    test_document_processing()