# Open API 기본

# ===========================================================
#  1. Open API란?
#  - ( API  , Application Programming Interface ): 프로그램 간에 기능 또는 데이터를 주고받기 위한 인터페이스
#  - ( open API ): 다른 프로그램에서 사용할 수 있도록 공개된 API
#
#  [Open API 사용 순서]
#  1) Open API 제공 서비스 확인
#  2) API 사용 신청
#  3) API 인증키 발급
#  4) API 요청(Request)
#  5) 서버로부터 데이터 응답(Response): 대부분 XML, JSON 형식
# ===========================================================

import requests
import webbrowser

# ===========================================================
# 1. 랜덤 강아지 사진 가져오기
# - https://dog.ceo
# ===========================================================

def get_dog_image():
    try:
        url = "https://dog.ceo/api/breeds/image/random"
        response = requests.get(url, timeout = 10)

        if response.status_code != 200:
            print(f'요청 실패 상태 코드: {response.status_code}')
            return
        response.json()

        data = response.json()
        print(data['message'])

    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")

# get_dog_image()


# ===========================================================
#  2. 랜덤 고양이 사진 가져오기
#  - https://thecatapi.com/
# ===========================================================

def get_cat_image():
    try:
        url = "https://api.thecatapi.com/v1/images/search"
        response = requests.get(url)

        data = response.json()
        print(data)
        webbrowser.open(data)
    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")

# get_cat_image()


# ===========================================================
#  3. 대학 검색하기
#  - https://github.com/Hipo/university-domains-list
# ===========================================================

def get_univ_list(country="Korea, Republic of"):
    try:
        url = "http://universities.hipolabs.com/search"

        params = {
            'country': country
        }
        response = requests.get(url, params=params, timeout=10)

        data = response.json()  
        print(data)
        print(f'{len(data)}개')
        for i in range(len(data)):
            print(data[i]['name'])

        # 대학 수: 개

    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")
        
# get_univ_list()
# get_univ_list("United States")


# ===========================================================
#  4. 날씨 조회하기
#  - https://open-meteo.com/
# ===========================================================

def get_weather(lat, lon):
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "precipitation", "wind_speed_10m"],
            "timezone": "Asia/Tokyo"
                        
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        print(data)

        # 측정 일시
        print(data["current"]["time"])
        # 기온
        print(data["current"]["temperature_2m"])
        # 풍속
        print(data["current"]["wind_speed_10m"])


    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")

get_weather(lat=37.3416467, lon=126.8310305)