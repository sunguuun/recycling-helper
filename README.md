# 분리배출 도우미

쓰레기 사진을 업로드하면 사전 학습된 CLIP 이미지-텍스트 모델이 8개 분류 중 하나로 zero-shot 추정하고, 상위 3개 후보·신뢰도·배출 방법을 표시하는 로컬 웹앱입니다.

결과는 AI의 추정이며 세부 분리배출 기준은 지역(지자체)마다 다를 수 있습니다. 실제 배출 전 지역 안내를 확인하세요.

## 요구 환경

- Windows 노트북
- Python 3.13 이상 권장
- 기본적으로 CPU에서 동작합니다. GPU는 사용하지 않습니다.

## 설치

PowerShell에서 이 폴더로 이동한 뒤 실행합니다.

```powershell
python -m pip install -r requirements.txt
```

## 모델 준비

분류 모델은 `openai/clip-vit-base-patch32`입니다. 별도 학습은 하지 않습니다. 첫 분류 요청 시 Hugging Face에서 모델 파일을 자동 다운로드해 사용자 캐시에 저장합니다. 이후에는 캐시된 모델을 사용합니다.

첫 실행 시 인터넷 연결이 필요하며, 모델 파일은 프로젝트 폴더에 저장되지 않습니다. 네트워크가 제한된 환경에서는 모델을 미리 다운로드하거나 Hugging Face 캐시를 준비해야 합니다.

## 실행

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

브라우저에서 http://127.0.0.1:8000 을 엽니다. 사진을 선택하면 미리보기가 나타나고, `분류하기` 버튼으로 결과를 확인할 수 있습니다. 종료하려면 실행 중인 PowerShell 창에서 `Ctrl+C`를 누릅니다.

## 파일 구성

- `app.py`: FastAPI 웹 서버 및 이미지 업로드 API
- `classifier.py`: CLIP zero-shot 분류와 배출 방법 데이터
- `static/`: HTML, CSS, JavaScript 화면
- `requirements.txt`: Python 의존성
