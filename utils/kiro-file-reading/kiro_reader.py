#!/usr/bin/env python3
"""
Universal File Reader for Kiro
Excel, CSV, JSON, Google Drive, Google Sheets 파일을 읽는 통합 유틸리티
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
    
    def read_google_sheets(self, url, sheet_name=None):
        """Google Sheets 읽기 (공개 URL 우선, 실패시 API 사용)"""
        try:
            # URL에서 SHEET_ID와 GID 추출
            sheet_id_match = re.search(r'/spreadsheets/d/([a-zA-Z0-9-_]+)', url)
            if not sheet_id_match:
                return {"error": "Invalid Google Sheets URL"}
            
            sheet_id = sheet_id_match.group(1)
            gid_match = re.search(r'[#&]gid=([0-9]+)', url)
            gid = gid_match.group(1) if gid_match else '0'
            
            # 1. 공개 CSV URL로 시도
            csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid={gid}"
            
            try:
                df = pd.read_csv(csv_url)
                df = df.astype(str)  # 일관성을 위해 문자열로 변환
                return {"sheet_data": df.to_dict('records')}
            except Exception as csv_error:
                print(f"Public CSV access failed: {csv_error}", file=sys.stderr)
                
                # 2. Google Sheets API v4 사용
                return self._read_with_sheets_api(sheet_id, gid, sheet_name)
                
        except Exception as e:
            return {"error": str(e)}
    
    def _read_with_sheets_api(self, sheet_id, gid, sheet_name=None):
        """Google Sheets API v4를 사용한 읽기"""
        try:
            # Google API 클라이언트 라이브러리 import
            from googleapiclient.discovery import build
            from google.oauth2.service_account import Credentials
            
            # 서비스 계정 키 파일 경로
            service_account_path = Path.home() / ".kiro" / "kiro-utils" / "google-service-account.json"
            
            if not service_account_path.exists():
                return {"error": "Google Sheets API requires service account key file at ~/.kiro/kiro-utils/google-service-account.json"}
            
            # 인증 설정
            credentials = Credentials.from_service_account_file(
                str(service_account_path),
                scopes=['https://www.googleapis.com/auth/spreadsheets.readonly']
            )
            
            service = build('sheets', 'v4', credentials=credentials)
            
            # 시트 메타데이터 가져오기
            spreadsheet = service.spreadsheets().get(spreadsheetId=sheet_id).execute()
            sheets = spreadsheet.get('sheets', [])
            
            # GID로 시트 찾기
            target_sheet = None
            for sheet in sheets:
                if str(sheet['properties']['sheetId']) == gid:
                    target_sheet = sheet['properties']['title']
                    break
            
            if not target_sheet:
                target_sheet = sheets[0]['properties']['title'] if sheets else 'Sheet1'
            
            # 데이터 읽기
            range_name = f"{target_sheet}!A1:ZZ1000"  # 충분히 큰 범위
            result = service.spreadsheets().values().get(
                spreadsheetId=sheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            if not values:
                return {"sheet_data": []}
            
            # DataFrame으로 변환
            df = pd.DataFrame(values[1:], columns=values[0])
            df = df.astype(str)  # 일관성을 위해 문자열로 변환
            
            return {"sheet_data": df.to_dict('records')}
            
        except ImportError:
            return {"error": "Google API client libraries not installed. Run: pip install google-api-python-client google-auth"}
        except Exception as e:
            return {"error": f"Google Sheets API error: {str(e)}"}
    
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
        # Google Sheets URL인지 확인
        if "docs.google.com/spreadsheets" in str(path_or_url):
            return self.read_google_sheets(path_or_url, sheet_name)
        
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
