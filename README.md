# Flask 웹서버 만들기 (28차시)

파이썬 Flask로 간단한 웹서버를 만들고, 마지막에는 전국 대학교 433곳이 표시된 지도 페이지를 띄워 보는 수업 자료입니다.

## 수업 순서

| 순서 | 파일 | 배우는 것 | 열어 볼 주소 |
|---|---|---|---|
| 1 | `main28-1.py` | Flask 앱을 만들고 첫 주소(`/`)에 글자를 돌려줍니다. `app.run()`으로 서버를 켭니다. | `http://127.0.0.1:8000/` |
| 2 | `main28-2.py` | 주소(라우트)를 여러 개 만듭니다. 주소마다 다른 함수가 응답합니다. | `/`, `/1`, `/2` |
| 3 | `main28-3.py` | `render_template()`으로 `templates` 폴더의 HTML 파일(대학교 지도)을 보여줍니다. | `/`, `/map` |

## 폴더 구조

```
Flask_Webserver/
├── main28-1.py
├── main28-2.py
├── main28-3.py
├── requirements.txt
├── test_routes.py
└── templates/          ← 이름이 꼭 templates(s 포함)여야 합니다.
    └── uni_map.html
```

Flask의 `render_template()`은 실행하는 파이썬 파일 옆의 **`templates`** 폴더에서만 HTML 파일을 찾습니다. 폴더 이름을 `template`처럼 바꾸거나 HTML 파일을 다른 곳에 두면 `/map`에서 오류가 납니다.

## 설치하기

파이썬 3이 설치되어 있어야 합니다. 이 폴더에서 터미널(명령 프롬프트)을 열고 아래 순서대로 입력합니다.

### 윈도우

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

PowerShell에서는 두 번째 줄을 `venv\Scripts\Activate.ps1`로 입력합니다.

### macOS / 리눅스

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

가상환경이 켜지면 줄 앞에 `(venv)`가 보입니다. 터미널을 새로 열 때마다 두 번째 줄(가상환경 켜기)을 다시 입력합니다.

## 실행하기

```bash
python main28-1.py
```

(macOS / 리눅스에서 `python`이 없다고 나오면 `python3`으로 입력합니다.)

터미널에 아래와 비슷한 글이 나오면 서버가 켜진 것입니다. PIN 숫자는 실행할 때마다 다릅니다.

```
 * Serving Flask app 'main28-1'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:8000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: xxx-xxx-xxx
```

`WARNING`은 연습용 서버라는 안내이므로 수업에서는 그대로 두어도 됩니다. 웹브라우저 주소창에 아래 주소를 입력해 확인합니다.

| 실행한 파일 | 주소 | 화면에 나오는 것 |
|---|---|---|
| `main28-1.py` | `http://127.0.0.1:8000/` | `hello` |
| `main28-2.py` | `http://127.0.0.1:8000/1` | `1page ok` |
| `main28-2.py` | `http://127.0.0.1:8000/2` | `2page ok` |
| `main28-3.py` | `http://127.0.0.1:8000/map` | 전국 대학교 지도(파란 표시 433개). 표시를 누르면 대학 이름이 나옵니다. |

서버를 끌 때는 터미널에서 `Ctrl` + `C`를 누릅니다. 다음 파일을 실행하기 전에 앞의 서버를 꼭 끕니다.

아직 만들지 않은 주소(예: `main28-1.py`를 실행하고 `/1`에 접속)를 열면 `Not Found`가 나옵니다. 정상입니다.

### 포트 번호를 8000으로 쓰는 이유

1024보다 작은 포트(80 등)는 리눅스 같은 일부 컴퓨터에서 관리자 권한이 있어야 열 수 있습니다. 그래서 코드에서 `port=8000`을 씁니다. 윈도우에서는 원하면 `port=80`으로 바꿔도 되고, 그때 주소는 `http://127.0.0.1/`입니다. 다만 다른 프로그램이 80번을 쓰고 있으면 서버가 켜지지 않습니다.

## 잘 되는지 한 번에 확인하기 (선택)

서버를 켜지 않고도 세 파일의 주소가 잘 응답하는지 확인할 수 있습니다.

```bash
python test_routes.py
```

마지막 줄에 `OK`가 나오면 모두 정상입니다.

## 문제가 생겼을 때

| 증상 (터미널·화면에 나오는 글) | 원인 | 해결 방법 |
|---|---|---|
| `Address already in use`<br>`Port 8000 is in use by another program. Either identify and stop that program, or start the server with a different port.` | 8000번 포트를 이미 다른 프로그램이 쓰고 있습니다. 앞에서 켠 서버를 끄지 않은 경우가 가장 많습니다. | 앞의 서버 터미널에서 `Ctrl` + `C`로 끄고 다시 실행합니다. 그래도 안 되면 코드의 `port=8000`을 `port=8001`처럼 바꾸고 주소도 `:8001`로 엽니다. |
| `Permission denied` 한 줄만 나오고 꺼짐 | 1024보다 작은 포트(예: `port=80`)를 관리자 권한 없이 열려고 했습니다. | `port=8000`으로 되돌립니다. `sudo`로 실행하지 않습니다. 디버그 모드 서버를 관리자 권한으로 켜면 위험합니다. |
| `/map`에서 `jinja2.exceptions.TemplateNotFound: uni_map.html` | `templates` 폴더 이름이 틀렸거나, `uni_map.html`이 그 안에 없습니다. | 실행하는 `main28-3.py`와 같은 위치에 `templates` 폴더(s 포함)가 있고, 그 안에 `uni_map.html`이 있는지 확인합니다. |
| `/map`이 하얀 빈 화면 (F12 개발자 도구 Console에 `L is not defined`) | 지도 그리는 프로그램(Leaflet 등)을 인터넷(CDN)에서 받아오는데, 인터넷이 끊겼거나 학교망에서 막혔습니다. | 인터넷 연결을 확인하고 새로고침합니다. 학교망에서 막혔다면 다른 네트워크에서 열어 봅니다. |
| 파란 표시는 보이는데 바탕 지도가 회색 | 바탕 지도 그림(OpenStreetMap)을 받아오지 못했습니다. | 인터넷 연결을 확인합니다. 표시를 누르면 대학 이름은 그대로 볼 수 있습니다. |
| `ModuleNotFoundError: No module named 'flask'` | Flask가 설치되지 않았거나, 가상환경을 켜지 않았습니다. | 가상환경을 켠 뒤(`(venv)` 확인) `pip install -r requirements.txt`를 다시 입력합니다. |

## 디버그 모드 주의

세 파일 모두 `app.run(debug=True, ...)`로 되어 있습니다. 디버그 모드는 코드를 고치면 서버가 저절로 다시 켜지고, 오류가 나면 브라우저에 자세한 내용을 보여 주므로 연습할 때 편리합니다.

하지만 디버그 모드의 오류 화면에서는 서버 컴퓨터의 파이썬 코드를 실행할 수 있습니다. 그래서 아래 두 가지는 하지 않습니다.

- `debug=True`인 채로 `app.run(host="0.0.0.0")`처럼 다른 컴퓨터에서 접속할 수 있게 열지 않습니다. 같은 네트워크의 누구나 내 컴퓨터를 조작할 수 있게 됩니다.
- `sudo`나 관리자 권한으로 실행하지 않습니다.

친구들에게 보여 주는 등 다른 사람이 접속하는 서버라면 `debug=False`로 바꿉니다.
