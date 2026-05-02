#!/bin/bash

# 1. Start the FastAPI backend in the background (the '&' makes it run in the background)
uvicorn app.main:app --host 0.0.0.0 --port 8000 &

# 2. Start the Streamlit frontend in the foreground
streamlit run app/streamlit_app.py --server.port 8501 --server.address 0.0.0.0