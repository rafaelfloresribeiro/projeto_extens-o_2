#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -d "venv" ]; then
    echo "Configurando ambiente pela primeira vez..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    echo "Ambiente pronto!"
else
    source venv/bin/activate
fi

cd src
python3 main.py
