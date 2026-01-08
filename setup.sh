#!/bin/bash

# AI-DLC Setup Script

echo "🔧 software development AI-DLC 설정을 시작합니다..."

# 현재 디렉토리 확인
if [ ! -d "~/.kiro" ]; then
    echo "📁 home 디렉토리에 .kiro 디렉토리를 생성합니다..."
    mkdir -p ~/.kiro/steering
fi

# AI-DLC 규칙 복사
echo "📋 AI-DLC 규칙을 복사합니다..."
cp -R "$(dirname "$0")/aidlc-rules/aws-aidlc-rules/"* ~/.kiro/steering/
cp -R "$(dirname "$0")/aidlc-rules/aws-aidlc-rule-details/"* ~/.kiro/

#TODO 유틸리티 경로 설정 지금 이상함
# 유틸리티 복사
echo "🛠️ 유틸리티를 복사합니다..."
if [ ! -d "~/.kiro/kiro-utils" ]; then
    mkdir -p ~/.kiro/kiro-utils
fi
cp -R "$(dirname "$0")/utils/"* .kiro/utils/

# 권한 설정
echo "🔐 실행 권한을 설정합니다..."
find .kiro/utils -name "*.sh" -exec chmod +x {} \;
find .kiro/utils -name "kiro-read" -exec chmod +x {} \;

echo "✅ AI-DLC 설정이 완료되었습니다!"
echo ""
echo "📖 사용법:"
echo "1. kiro-cli 실행"
echo "2. '/context show'로 규칙 로드 확인"
echo "3. 'Using AI-DLC, implement'로 시작"
echo ""
echo "📁 생성된 파일:"
echo "- ~/.kiro/steering/core-workflow.md (워크플로우 규칙)"
echo "- ~/.kiro/common , ~/.kiro/construction , ~/.kiro/inception , ~/.kiro/operations (상세 규칙)"
echo "- ~/.kiro/utils/ (데이터 소스 유틸리티)"
