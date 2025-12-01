import time
from agent_graph import build_graph
from langchain_core.messages import HumanMessage

def test_chatbot_speed():
    """
    Test the full chatbot speed with caching
    """
    print("Testing full chatbot speed with caching...")
    
    # Build the graph
    graph = build_graph()
    
    # Test queries
    test_queries = [
        "What is mathematics?",
        "What is mathematics?",  # Repeat to test caching
        "Explain calculus",
        "Create a quiz on algebra",
        "Summarize quantum physics"
    ]
    
    # Initialize state
    initial_state = {
        "messages": [],
        "context": "",
        "mode": "auto"
    }
    
    total_time = 0
    
    for i, query in enumerate(test_queries):
        print(f"\nTest {i+1}: {query}")
        
        # Add the query to messages
        state = initial_state.copy()
        state["messages"] = initial_state["messages"] + [HumanMessage(content=query)]
        
        # Time the response
        start_time = time.time()
        try:
            result = graph.invoke(state)
            end_time = time.time()
            
            response_time = end_time - start_time
            total_time += response_time
            
            # Get the response
            response = result["messages"][-1].content
            print(f"Response time: {response_time:.2f} seconds")
            print(f"Response length: {len(response)} characters")
            print(f"Response: {response[:100]}...")
            
        except Exception as e:
            end_time = time.time()
            response_time = end_time - start_time
            total_time += response_time
            print(f"Error after {response_time:.2f} seconds: {str(e)}")
    
    print(f"\nTotal time for all queries: {total_time:.2f} seconds")
    print(f"Average time per query: {total_time/len(test_queries):.2f} seconds")

if __name__ == "__main__":
    test_chatbot_speed()