import sys
from sms.api import app
from sms.cli import run_cli

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "cli":
        run_cli()
    else:
        print("Starting Flask API server... Use 'python main.py cli' for CLI mode.")
        app.run(debug=True, port=5000)
