"""
One-time project setup script.

Run with: python setup.py
"""

import os, subprocess, sys

# ── 1. Create all directories ────────────────────────────────────────

DIRS = [
    'pipeline', 'api/routes', 'data/raw', 'data/vectorstore',
    'evaluation', 'frontend',
]

for d in DIRS:
    os.makedirs(d, exist_ok=True)
    print(f'  created  {d}/')

# ── 2. Create virtual environment ────────────────────────────────────

print('\nCreating virtual environment...')
subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)

# ── 3. Determine pip path ────────────────────────────────────────────

pip = 'venv/bin/pip' if os.name != 'nt' else 'venv\\Scripts\\pip'

# ── 4. Install dependencies ───────────────────────────────────────────

packages = [

    # RAG / LangChain
    'langchain==0.2.16',
    'langchain-openai==0.1.23',
    'langchain-anthropic==0.1.23',
    'langchain-community==0.2.16',
    'chromadb==0.5.3',

    # Web scraping
    'requests==2.32.3',
    'beautifulsoup4==4.12.3',
    'lxml==5.2.2',
    'pdfplumber==0.11.1',

    # API
    'fastapi==0.112.0',
    'uvicorn[standard]==0.30.5',
    'pydantic==2.8.2',
    'python-dotenv==1.0.1',
    'sqlalchemy==2.0.31',
    'psycopg2-binary==2.9.9',

    # Evaluation
    'ragas==0.1.14',
    'datasets==2.20.0',
]

subprocess.run([pip, 'install'] + packages, check=True)

# ── 5. Write requirements.txt ─────────────────────────────────────────

subprocess.run([pip, 'freeze'], stdout=open('requirements.txt', 'w'), check=True)

# ── 6. Create .gitignore ──────────────────────────────────────────────

with open('.gitignore', 'w') as f:
    f.write('venv/\n.env\ndata/raw/\ndata/vectorstore/\n__pycache__/\n*.pyc\n')

# ── 7. Create .env template ───────────────────────────────────────────

if not os.path.exists('.env'):
    with open('.env', 'w') as f:
        f.write('OPENAI_API_KEY=your_openai_key_here\n')
        f.write('ANTHROPIC_API_KEY=your_anthropic_key_here\n')
        f.write('DATABASE_URL=postgresql://user:password@localhost/gvsu_chatbot\n')

    print('\n  .env template created — fill in your API keys!')

print('\n✅  Setup complete. Activate venv: source venv/bin/activate')