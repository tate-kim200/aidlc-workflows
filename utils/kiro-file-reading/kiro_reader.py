#!/usr/bin/env python3
"""
Universal File Reader for Kiro
Excel, CSV, JSON, Google Drive 파일을 읽는 통합 유틸리티
"""

import pandas as pd
import json
import requests
import re
import sys
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime, date

class KiroFileReader:
    def __init__(self):
        self.downloads_dir = Path.home() / ".kiro" / "kiro-utils" / "downloads"
        self.downloads_dir.mkdir(exist_ok=True)
    
    def read_excel(self, file_path, sheet_name=None):
        """Excel 파일 읽기"""
        try:
            if sheet_name:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                # datetime 객체를 문자열로 변환
                df = df.astype(str)
                return {sheet_name: df.to_dict('records')}
            else:
                # 모든 시트 읽기
                xl_file = pd.ExcelFile(file_path)
                result = {}
                for sheet in xl_file.sheet_names:
                    df = pd.read_excel(file_path, sheet_name=sheet)
                    # datetime 객체를 문자열로 변환
                    df = df.astype(str)
                    result[sheet] = df.to_dict('records')
                return result
        except Exception as e:
            return {"error": str(e)}
    
    def read_csv(self, file_path):
        """CSV 파일 읽기"""
        try:
            df = pd.read_csv(file_path)
            return df.to_dict('records')
        except Exception as e:
            return {"error": str(e)}
    
    def read_json(self, file_path):
        """JSON 파일 읽기"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            return {"error": str(e)}
    
    def download_gdrive_file(self, url, filename=None):
        """구글 드라이브 파일 다운로드"""
        try:
            # 파일 ID 추출
            file_id_match = re.search(r'/file/d/([a-zA-Z0-9-_]+)', url)
            if not file_id_match:
                return {"error": "Invalid Google Drive URL"}
            
            file_id = file_id_match.group(1)
            download_url = f"https://drive.google.com/uc?export=download&id={file_id}"
            
            response = requests.get(download_url, stream=True)
            
            if not filename:
                filename = f"gdrive_{file_id}.json"
            
            file_path = self.downloads_dir / filename
            
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            return str(file_path)
        except Exception as e:
            return {"error": str(e)}
    
    def read_file(self, path_or_url, sheet_name=None):
        """통합 파일 읽기"""
        # Google Drive URL인지 확인
        if "drive.google.com" in str(path_or_url):
            downloaded_path = self.download_gdrive_file(path_or_url)
            if isinstance(downloaded_path, dict) and "error" in downloaded_path:
                return downloaded_path
            path_or_url = downloaded_path
        
        file_path = Path(path_or_url)
        
        if not file_path.exists():
            return {"error": f"File not found: {file_path}"}
        
        # 파일 확장자에 따라 적절한 리더 선택
        suffix = file_path.suffix.lower()
        
        if suffix in ['.xlsx', '.xls']:
            return self.read_excel(file_path, sheet_name)
        elif suffix == '.csv':
            return self.read_csv(file_path)
        elif suffix == '.json':
            return self.read_json(file_path)
        else:
            return {"error": f"Unsupported file type: {suffix}"}

def main():
    if len(sys.argv) < 2:
        print("Usage: python kiro_reader.py <file_path_or_url> [sheet_name]")
        sys.exit(1)
    
    reader = KiroFileReader()
    file_path = sys.argv[1]
    sheet_name = sys.argv[2] if len(sys.argv) > 2 else None
    
    result = reader.read_file(file_path, sheet_name)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
