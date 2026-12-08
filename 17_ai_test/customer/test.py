import requests

url = 'http://host3.dreamhack.games:16756/char/0'

list = []

for i in range(0, 25):
    res = requests.get(f'http://host3.dreamhack.games:16756/char/{i}')
    if(res.status_code == 404):
        print(' ', end = '')
        continue
    print(res.text[981:982:], end = '')

#htr?erlaiH_ll ae_{syID_s}


JSESSIONID=DE90350FAB67E96F158BC82108595733; admin_session_token=REh7ZjRhMjExMGM5OGUxNmMzMWE3YmM4NTE2MGI3MmVhOTF9
