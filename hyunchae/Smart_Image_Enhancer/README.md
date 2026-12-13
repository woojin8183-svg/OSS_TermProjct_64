# Smart Image Enhancer

Python, OpenCV, NumPy, Pillow, Tkinter를 이용한 데스크톱 이미지 보정 프로그램입니다.

## 주요 기능
- JPG, JPEG, PNG, BMP, TIFF, WEBP 이미지 불러오기
- 밝기, 대비, 채도, 선명도 조절
- 흑백 변환, 블러, 윤곽선 추출, 자동 보정
- 한글이 포함된 Windows 경로에서 이미지 읽기,저장 지원

## 실행 환경
- Python 3.10 이상 권장
- Windows에서는 Python 설치 후 `py` 명령어 사용 가능

## 설치
프로젝트 폴더에서 터미널을 열고 실행하세요.

```powershell
py -m pip install -r requirements.txt
```

## 실행
```powershell
py main.py
```

Python 버전을 지정하려면 예를 들어 다음과 같이 실행합니다.

```powershell
py -3.14 main.py
```

<img width="1917" height="1018" alt="screenshot" src="https://github.com/user-attachments/assets/0480e224-1581-4383-bdd0-c29fbf263aca" />

<img width="1917" height="1010" alt="screenshot2" src="https://github.com/user-attachments/assets/357d33f4-e236-4f10-8602-1243d3eec59d" />

<img width="1917" height="1016" alt="screenshot3" src="https://github.com/user-attachments/assets/9289dc5d-fee6-4c5c-8f80-3a90ea4358ef" />

## 완성본 

<img width="4000" height="6000" alt="enhanced_image" src="https://github.com/user-attachments/assets/7b5b3d59-a057-4433-9fb8-7b6a223ede12" />

## 사용 방법
1. 사진 불러오기를 눌러 이미지 파일을 선택합니다.
2. 오른쪽 슬라이더로 밝기, 대비, 채도, 선명도를 조절합니다.
3. 이미지 효과 버튼으로 흑백, 블러, 윤곽선, 자동 보정을 적용합니다.
4. 결과 저장을 눌러 보정된 이미지를 저장합니다.

## 사용 패키지
- OpenCV 
- NumPy
- pillow
- Tkinter
- 
## 참고
- OpenCV: https://opencv.org/
- Pillow: https://python-pillow.org/
- NumPy: https://numpy.org/
