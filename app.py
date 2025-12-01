import streamlit as st
import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from agent_graph import build_graph
from utils import extract_text_from_pdf

# Load environment variables (backup)
load_dotenv()

# Page Config
st.set_page_config(page_title="Intelligent Study Assistant", page_icon="🎓", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .stChatMessage {
        border-radius: 10px;
        padding: 10px;
        margin-bottom: 10px;
    }
    .stChatMessage.user {
        background-color: #e6f7ff;
    }
    .stChatMessage.assistant {
        background-color: #f0f2f6;
    }
    h1 {
        color: #4F8BF9;
    }
    /* Sidebar chat history styles */
    .chat-history-item {
        padding: 10px;
        margin: 5px 0;
        border-radius: 5px;
        cursor: pointer;
        transition: background-color 0.2s;
    }
    .chat-history-item:hover {
        background-color: #f0f2f6;
    }
    .chat-history-item.active {
        background-color: #e6f7ff;
        font-weight: bold;
    }
    .sidebar-header {
        font-size: 16px;
        font-weight: bold;
        margin-bottom: 10px;
    }
    /* ChatGPT-like input box */
    div[data-testid="stChatInput"] {
        position: fixed;
        bottom: 20px;
        width: calc(100% - 300px); /* Adjust based on sidebar width */
        max-width: 800px;
        margin-left: auto;
        margin-right: auto;
        left: 0;
        right: 0;
        z-index: 999;
        background-color: white;
        padding: 10px;
        border-radius: 8px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    /* Main container adjustments */
    .main-content {
        padding-bottom: 100px; /* Space for fixed input */
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state variables
if "mode" not in st.session_state:
    st.session_state["mode"] = "auto"
if "context" not in st.session_state:
    st.session_state["context"] = ""
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []  # Store conversation titles
if "current_chat_index" not in st.session_state:
    st.session_state["current_chat_index"] = 0

st.title("🎓 Intelligent Study Assistant")
st.markdown("Your AI-powered companion for explaining concepts, summarizing notes, and generating quizzes.")

# Create layout with sidebar for chat history and main area for chat
sidebar_col, main_col = st.columns([1, 3])

with sidebar_col:
    with st.container():
        st.markdown('<div class="sidebar-header">📝 Chat History</div>', unsafe_allow_html=True)
        
        # New Chat button
        if st.button("➕ New Chat", key="new_chat"):
            # Save current chat if it has messages
            if st.session_state["messages"]:
                # Create a title based on the first message
                first_message = st.session_state["messages"][0].content if st.session_state["messages"] else "Untitled Chat"
                title = first_message[:30] + "..." if len(first_message) > 30 else first_message
                st.session_state["chat_history"].insert(0, {
                    "title": title,
                    "messages": st.session_state["messages"].copy(),
                    "context": st.session_state["context"]
                })
            
            # Start new chat
            st.session_state["messages"] = []
            st.session_state["current_chat_index"] = -1  # -1 means new chat
            st.rerun()
        
        st.divider()
        
        # Display chat history
        for i, chat in enumerate(st.session_state["chat_history"]):
            is_active = (i == st.session_state["current_chat_index"])
            button_type = "secondary" if not is_active else "primary"
            
            # Create a container for each chat item
            chat_container = st.container()
            with chat_container:
                if st.button(f"💬 {chat['title']}", key=f"chat_{i}", type=button_type):
                    st.session_state["messages"] = chat["messages"].copy()
                    st.session_state["context"] = chat["context"]
                    st.session_state["current_chat_index"] = i
                    st.rerun()
        
        st.divider()
        
        # Clear All button
        if st.button("🗑️ Clear All", key="clear_all"):
            st.session_state["messages"] = []
            st.session_state["context"] = ""
            st.session_state["chat_history"] = []
            st.session_state["current_chat_index"] = 0
            st.rerun()
        
        st.divider()
        
        # File Upload
        st.markdown('<div class="sidebar-header">📁 Document</div>', unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Upload PDF Notes", type=["pdf"])
        if uploaded_file:
            with st.spinner("Processing PDF..."):
                text = extract_text_from_pdf(uploaded_file)
                st.session_state["context"] = text
                st.success("PDF Processed!")
                with st.expander("View Extracted Text"):
                    st.text(text[:500] + "...")
        else:
            st.session_state["context"] = ""
        
        # Show chat history count
        if st.session_state["messages"]:
            st.divider()
            st.write(f"💬 Messages: {len(st.session_state['messages'])}")

with main_col:
    # Display Chat History
    st.subheader("Conversation")
    chat_container = st.container()
    with chat_container:
        # Add spacing at the top
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
        
        for msg in st.session_state["messages"]:
            if isinstance(msg, HumanMessage):
                with st.chat_message("user"):
                    st.write(msg.content)
            elif isinstance(msg, AIMessage):
                with st.chat_message("assistant"):
                    st.write(msg.content)
    
    # Add some spacing before the input
    st.markdown("<div style='height: 80px;'></div>", unsafe_allow_html=True)
    
    # Chat Input - now styled to be fixed at bottom
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to history
        st.session_state["messages"].append(HumanMessage(content=prompt))
        with st.chat_message("user"):
            st.write(prompt)
            
        # Prepare state for the graph
        initial_state = {
            "messages": st.session_state["messages"],
            "context": st.session_state.get("context", ""),
            "mode": st.session_state.get("mode", "auto")
        }
        
        # Run the graph
        with st.spinner("Thinking..."):
            try:
                graph = build_graph()
                result = graph.invoke(initial_state)
                
                # Get the last message from the result
                last_msg = result["messages"][-1]
                
                # Add AI response to history
                st.session_state["messages"].append(last_msg)
                with st.chat_message("assistant"):
                    st.write(last_msg.content)
                    
                # If this is a new chat (not from history), update the title
                if st.session_state["current_chat_index"] == -1 and len(st.session_state["messages"]) == 2:
                    # Create a title based on the first message
                    first_message = st.session_state["messages"][0].content
                    title = first_message[:30] + "..." if len(first_message) > 30 else first_message
                    st.session_state["chat_history"].insert(0, {
                        "title": title,
                        "messages": st.session_state["messages"].copy(),
                        "context": st.session_state["context"]
                    })
                    st.session_state["current_chat_index"] = 0
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
