import requests
import time
import os
import sqlite3
import json
import pandas as pd
import streamlit as st
from transformers import pipeline

MODEL_NAME = "Qwen/Qwen3-1.7B"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "raceInfo.db")
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS RaceInfo (
        raceYear INTEGER,
        raceRound INTEGER,
        dataJson TEXT,
        raceResult TEXT
    )
""")
rows = cur.fetchall()

raceYear = 2026
raceRound = 10
data = 0
raceResult = []
resultData = 0
offset = 0
lapData = []  

@st.cache_resource(show_spinner="모델 불러오는 중...")
def get_generator():
    return pipeline("text-generation", model=MODEL_NAME, dtype="auto")

def summarize():
    info = getRaceName() + "\n"
    for res in raceResult:
        name = res["Driver"]["givenName"] + " " + res["Driver"]["familyName"]
        info += f'{name} ({res["Constructor"]["name"]}): 출발 {res["grid"]}위, 최종 {res["position"]}위, {res["points"]}점, 상태 {res["status"]}\n'

    pipe = get_generator()
    messages = [
        {"role": "system", "content": "경기 결과와 주목할 선수를 한국어로 자세히 설명해줘. 이름과 수치는 그대로 쓰고, 자료에 없는 사고나 전략은 추측하지 마."},
        {"role": "user", "content": info}
    ]

    result = pipe(messages, max_new_tokens=600, do_sample=False,
                  tokenizer_encode_kwargs={"enable_thinking": False})

    return result[0]["generated_text"][-1]["content"]


def initialScreen():
    pass

def streamlitScreenLayout():
    st.title("F1 race config")
    st.divider()
    raceYear = st.selectbox("select year", ["2026", "2025", "2024", "2023"])
    raceRound = st.selectbox("select round", ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"])
    show = st.button("show")
    
    return raceYear, raceRound, show

def streamlitTabLayout():
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["레이스 정보", "레이스 결과", "랩 기록", "드라이버 정보", "AI 경기 요약"])

    with tab1:
        st.header(f"{getRaceName()}", divider="red")

        left, right = st.columns(2)
        left.info(f"**Circuit**\n\n{getRaceCurcuit()}")
        right.info(f"**Country**\n\n{getRaceCountry()}")

        left, middle, right = st.columns(3)
        left.metric("경기 날짜", data["MRData"]["RaceTable"]["Races"][0]["date"])
        middle.metric("총 랩 수", getRaceRound())
        right.metric("참가 선수 수", len(raceResult))

        st.subheader("포디움")
        left, middle, right = st.columns(3)

        res = raceResult[0]
        left.subheader("1위")
        left.write(f'**{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}**')
        left.caption(res["Constructor"]["name"])

        res = raceResult[1]
        middle.subheader("2위")
        middle.write(f'**{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}**')
        middle.caption(res["Constructor"]["name"])

        res = raceResult[2]
        right.subheader("3위")
        right.write(f'**{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}**')
        right.caption(res["Constructor"]["name"])

        st.subheader("우승 기록")
        winTime = raceResult[0]["Time"]["time"]
        gap = raceResult[1]["Time"]["time"]

        left, right = st.columns(2)
        left.metric("우승자의 경기 시간", winTime, border=True)
        right.metric("2위와의 차이", gap, border=True)

        fastestLap = None
        bestDrivers = []
        bestChange = 0
        for res in raceResult:
            if "FastestLap" in res and res["FastestLap"]["rank"] == "1":
                fastestLap = res

            if int(res["grid"]) > 0 and res["positionText"].isdigit():
                change = int(res["grid"]) - int(res["position"])
                if change > bestChange:
                    bestChange = change
                    bestDrivers = [res]
                elif change == bestChange and change > 0:
                    bestDrivers.append(res)

        left, right = st.columns(2)
        with left:
            with st.container(border=True):
                st.subheader("패스티스트 랩")
                if fastestLap is not None:
                    st.metric("랩 타임", fastestLap["FastestLap"]["Time"]["time"])
                    st.write(f'**{fastestLap["Driver"]["givenName"]} {fastestLap["Driver"]["familyName"]}**')
                    st.caption(f'{fastestLap["Constructor"]["name"]} · {fastestLap["FastestLap"]["lap"]}랩')

        with right:
            with st.container(border=True):
                st.subheader("최다 순위 상승")
                st.metric("상승한 순위", f"+{bestChange}")
                for res in bestDrivers:
                    st.write(f'**{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}**')
                    st.caption(f'{res["grid"]}위 → {res["position"]}위 · {res["Constructor"]["name"]}')

    with tab2:
        st.header("Race Result", divider="red")
        st.subheader("드라이버 순위")
        resultData = pd.DataFrame([
            {
                "순위": int(res["position"]),
                "드라이버": f'{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}',
                "팀": res["Constructor"]["name"],
                "기록 / 상태": res["Time"]["time"] if "Time" in res else res["status"],
                "포인트": float(res["points"]),
            }
            for res in raceResult
        ])
        st.dataframe(resultData)

        st.subheader("팀 순위")
        teamPoints = {}
        for res in raceResult:
            team = res["Constructor"]["name"]
            if team not in teamPoints:
                teamPoints[team] = 0
            teamPoints[team] += float(res["points"])

        teamList = []
        for team in teamPoints:
            teamList.append({
                "팀": team,
                "포인트": teamPoints[team],
            })

        teamData = pd.DataFrame(teamList)
        teamData = teamData.sort_values("포인트", ascending=False)
        teamData["순위"] = range(1, len(teamData) + 1)
        teamData = teamData[["순위", "팀", "포인트"]]
        st.dataframe(teamData, hide_index=True)
    with tab3:
        page = st.pills(
            "laps",
            options=list(range(1, getRaceRound() + 1)),
            default=1,
            selection_mode="single",
            key=f"lap_{raceYear}_{raceRound}"
        )
        if page is not None:
            st.header(f"{page} 랩", divider="red")
            # 1랩은 인덱스 0
            tab3Data = getRaceInfoPerLaps(page - 1)
            resultData = pd.DataFrame([{
                "순위": int(res["position"]),
                "이름": res["driverId"],
                "기록": res["time"],
                "순위 변화": getPositionChange(res, page),
            }
            for res in tab3Data])
            st.dataframe(resultData, hide_index=True)
            st.caption("이전 랩 대비 순위 변화 (첫 랩은 ―)")

    with tab4:
        st.header("드라이버 정보", divider="red")

        driverList = []
        for res in raceResult:
            name = f'{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}'
            driverList.append(name)

        driverName = st.selectbox("드라이버 선택", driverList, key=f"driver_{raceYear}_{raceRound}")

        for res in raceResult:
            name = f'{res["Driver"]["givenName"]} {res["Driver"]["familyName"]}'
            if name == driverName:
                with st.container(border=True):
                    left, right = st.columns([4, 1])
                    left.subheader(name)
                    left.caption(res["Constructor"]["name"])
                    right.metric("차량 번호", f'#{res["number"]}')

                    st.divider()
                    left, right = st.columns(2)
                    left.write(f'**국적**\n\n{res["Driver"]["nationality"]}')
                    right.write(f'**생년월일**\n\n{res["Driver"]["dateOfBirth"]}')

                st.subheader("경기 기록")
                left, middle, right = st.columns(3)
                left.metric("출발 순위", f'{res["grid"]}위', border=True)
                middle.metric("최종 순위", f'{res["position"]}위', border=True)
                right.metric("획득 포인트", res["points"], border=True)

                left, right = st.columns(2)
                left.info(f'**주행 랩 수**\n\n{res["laps"]}랩')
                right.info(f'**경기 상태**\n\n{res["status"]}')

    with tab5:
        if st.button("AI 요약 생성"):
            with st.spinner("요약하는 중..."):
                st.write(summarize())


def infoInput():
    global raceYear, raceRound
    raceYear = int(input())
    raceRound = int(input())
    return raceYear, raceRound

def getApi():
    global data, raceResult
    loading = st.progress(0, text="경기 데이터를 확인하는 중...")
    try:
        version = "1.0.0"
        url = f"https://api.jolpi.ca/ergast/f1/{raceYear}/{raceRound}/laps/"

        def fetch(offset):
            res = requests.get(
                url,
                headers={"User-Agent": f"F1_summary/{version}"},
                params={"limit": 100, "offset": offset},
                timeout=20,
            )
            res.raise_for_status()
            return res.json()

        data = fetch(0)
        races = data["MRData"]["RaceTable"]["Races"]
        if races == [] or races[0]["Laps"] == []:
            st.info("경기 데이터가 없습니다.")
            return 0

        laps = races[0]["Laps"]
        total = int(data["MRData"]["total"])
        loaded = min(100, total)
        loading.progress(int(loaded / total * 90), text=f"랩 기록 불러오는 중... {loaded}/{total}개")

        for offset in range(100, total, 100):
            print(offset)
            time.sleep(0.25)
            next_page = fetch(offset)
            next_laps = next_page["MRData"]["RaceTable"]["Races"][0]["Laps"]

            for new_lap in next_laps:
                if laps[-1]["number"] == new_lap["number"]:
                    laps[-1]["Timings"].extend(new_lap["Timings"])
                else:
                    laps.append(new_lap)

            loaded = min(offset + 100, total)
            loading.progress(int(loaded / total * 90), text=f"랩 기록 불러오는 중... {loaded}/{total}개")

        loading.progress(90, text="레이스 결과를 불러오는 중...")
        url = f"https://api.jolpi.ca/ergast/f1/{raceYear}/{raceRound}/results/"
        res = requests.get(url, headers={"User-Agent": f"F1_summary/{version}"}, timeout=20)
        res.raise_for_status()
        results = res.json()["MRData"]["RaceTable"]["Races"]
        if results == [] or results[0]["Results"] == []:
            st.info("레이스 결과가 없습니다.")
            return 0
        raceResult = results[0]["Results"]

        loading.progress(95, text="경기 데이터를 저장하는 중...")
        cur.execute(
            "INSERT INTO RaceInfo VALUES (?, ?, ?, ?)",
            (raceYear, raceRound, json.dumps(data), res.text)
        )

        conn.commit()
        loading.progress(100, text="불러오기 완료!")
        return 1
    finally:
        loading.empty()

def isRaceInDB(raceYear, raceRound):
    global data, raceResult
    cur.execute(f"SELECT * FROM raceInfo WHERE raceYear = {raceYear} AND raceRound = {raceRound}")
    rows = cur.fetchall()
    if rows == []:
        return 0
    data = json.loads(rows[0][2])
    raceResult = json.loads(rows[0][3])
    raceResult = raceResult["MRData"]["RaceTable"]["Races"][0]["Results"]
    return 1

def getRaceName():
    return data["MRData"]["RaceTable"]["Races"][0]["raceName"]

def getRaceCurcuit():
    return data["MRData"]["RaceTable"]["Races"][0]["Circuit"]["circuitName"]

def getRaceCountry():
    return data["MRData"]["RaceTable"]["Races"][0]["Circuit"]["Location"]["country"]

def getRaceInfoPerLaps(laps):
    return data["MRData"]["RaceTable"]["Races"][0]["Laps"][laps]["Timings"]

def getRaceRound():
    return len(data["MRData"]["RaceTable"]["Races"][0]["Laps"])

def getPositionChange(driver, lap):
    if lap == 1:
        return "―"

    # 이전 랩의 인덱스는 현재 랩 - 2
    beforeLap = getRaceInfoPerLaps(lap - 2)
    for res in beforeLap:
        if res["driverId"] == driver["driverId"]:
            beforeRank = int(res["position"])
            nowRank = int(driver["position"])
            change = beforeRank - nowRank
            if change > 0:
                return f"▲{change}"
            if change < 0:
                return f"▼{-change}"
    return "―"

raceYear, raceRound, show = streamlitScreenLayout()
print(raceYear, raceRound)

# infoInput()
if show:
    st.session_state["selectedRace"] = (raceYear, raceRound)

if st.session_state.get("selectedRace") == (raceYear, raceRound):
    hasData = isRaceInDB(raceYear, raceRound)
    if hasData == 0:
        with st.spinner("불러오는 중..."):
            hasData = getApi()
    if hasData == 1:
        streamlitTabLayout()

conn.close()

# def get_rest_api_data():
#     URL = "https://rest-api-test-self.vercel.app/api/5"
#     res = requests.get(URL)
#     _data = res.json()['completed']

#     _resultData = pd.DataFrame([
#         {
#             'ID': _data[i]['id'],
#             'TITLE':_data[i]['title'],
#             'PRIORITY':_data[i]['priority'],
#             'DUE DATE': _data[i]['due']['date'],
#             'ASSIGNEE': _data[i]['assignee']['name']
#         }
#         for i in range(0, 5)
#     ])
#     st.dataframe(_resultData)

# get_rest_api_data()

# 기능 구현
# 그 천천히 차면서 기록 볼 수 있도록 하기
# 화살표로 넘기면서 볼 수 있도록 하기

# ____________________________________________________________________________________________________________


