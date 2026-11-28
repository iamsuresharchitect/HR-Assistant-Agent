# HR Assistant Agent (AutoGen + Anthropic Claude)

My first AutoGen agent: an `AssistantAgent` with the system message
"You are an HR assistant." that writes a 5-line job description for a
Junior Python Developer. Built with Anthropic Claude instead of OpenAI.

## Setup (Windows PowerShell)
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -U -r requirements.txt
copy .env.example .env   # then put your ANTHROPIC_API_KEY in .env
python hr_agent.py
```

## Setup (macOS / Linux)
```bash
python -m venv venv
source venv/bin/activate
pip install -U -r requirements.txt
cp .env.example .env     # then put your ANTHROPIC_API_KEY in .env
python hr_agent.py
```

The API key is read from `.env` (git-ignored) and never hard-coded.
