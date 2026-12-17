from flask import Flask  # flask 모듈에서 Flask를 불러온다.

app = Flask(__name__)

@app.route('/')   # 주소로 접속하면 hello를 반환합니다.
def hello():
    return "hello"

@app.route('/1')  # /1에 접속하였을 때 1page ok를 출력합니다.
def test1page():
    return "1page ok"

@app.route('/2')  # /2에 접속하였을 때 2page ok를 출력합니다.
def test2page():
    return "2page ok"

def main():     # main 함수 생성하기
    # 1024보다 작은 포트(80 등)는 컴퓨터에 따라 관리자 권한이 필요해서 8000번을 씁니다.
    # 윈도우에서는 원하면 port=80으로 바꿔도 됩니다. (80번을 다른 프로그램이 쓰고 있으면 실행되지 않습니다.)
    # debug=True는 연습용입니다. 다른 사람에게 공개하는 서버에서는 꼭 끄세요.
    app.run(debug=True,port=8000)   # flask 웹서버를 실행한다.
    
if __name__== '__main__':   # 코드 실행시 main 함수 실행하기
    main()