#!/bin/bash

# Data Engineering AI-DLC Setup Script
# 데이터 엔지니어링 특화 AI-DLC 워크플로우 설정

echo "🔧 데이터 엔지니어링 AI-DLC 설정을 시작합니다..."

# 현재 디렉토리 확인
if [ ! -d ".kiro" ]; then
    echo "📁 .kiro 디렉토리를 생성합니다..."
    mkdir -p .kiro/steering
fi

# 데이터 엔지니어링 AI-DLC 규칙 복사
echo "📋 데이터 엔지니어링 AI-DLC 규칙을 복사합니다..."
cp -R "$(dirname "$0")/aidlc-rules/"* .kiro/steering/

# 유틸리티 복사
echo "🛠️ 데이터 소스 읽기 유틸리티를 복사합니다..."
if [ ! -d ".kiro/utils" ]; then
    mkdir -p .kiro/utils
fi
cp -R "$(dirname "$0")/utils/"* .kiro/utils/

# 권한 설정
echo "🔐 실행 권한을 설정합니다..."
find .kiro/utils -name "*.sh" -exec chmod +x {} \;
find .kiro/utils -name "kiro-read" -exec chmod +x {} \;

echo "✅ 데이터 엔지니어링 AI-DLC 설정이 완료되었습니다!"
echo ""
echo "📖 사용법:"
echo "1. kiro-cli 실행"
echo "2. '/context show'로 규칙 로드 확인"
echo "3. 'Using AI-DLC, 데이터 파이프라인을 설계해줘'로 시작"
echo ""
echo "📁 생성된 파일:"
echo "- .kiro/steering/aws-aidlc-rules/ (워크플로우 규칙)"
echo "- .kiro/steering/aws-aidlc-rule-details/ (상세 규칙)"
echo "- .kiro/utils/ (데이터 소스 유틸리티)"
