#!/bin/bash
# Kiro Utils Environment Setup Script

UTILS_DIR="$HOME/.kiro/kiro-utils"
VENV_DIR="$UTILS_DIR/venv"

# 가상환경 생성 (없으면)
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# 가상환경 활성화
source "$VENV_DIR/bin/activate"

# 필수 패키지 설치
pip install --quiet pandas openpyxl requests xlrd pathlib

echo "Kiro Utils environment ready at: $UTILS_DIR"
echo "To activate: source ~/.kiro/kiro-utils/venv/bin/activate"
