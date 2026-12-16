#!/bin/bash
# filepath: backend/startup.sh

echo "Starting application..."

# Warte auf die Datenbank (optional)
echo "Waiting for database..."
sleep 5

# Starte die Anwendung
echo "Starting uvicorn server..."
exec uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload