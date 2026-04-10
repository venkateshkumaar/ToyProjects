# ToyProjects
network-monitor 

# Step 1
python -m venv .venv

# Step 2
.venv/Script/activate <- windows
source .venv/bin/activate <- Linux/Mac

# Step 3
pip install -r requirements.txt

#  Step 4
flask --app app.py --debug run <- terminal-1
uvicorn fastapi_app:app --reload <- terminal-2
>>>>>>> 41f64f6 (so far stable prototype)
