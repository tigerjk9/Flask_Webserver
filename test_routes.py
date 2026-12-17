# 세 수업 파일의 주소가 잘 응답하는지 확인하는 테스트입니다.
# 실행: python test_routes.py   (서버를 켜지 않아도 됩니다.)
import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_app(name):   # 파일 이름에 '-'가 있어서 import 대신 경로로 불러옵니다.
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module   # Flask가 templates 폴더 위치를 찾을 수 있게 등록합니다.
    spec.loader.exec_module(module)
    return module.app.test_client()


class RouteTest(unittest.TestCase):
    def check(self, name, path, text):
        res = load_app(name).get(path)
        self.assertEqual(res.status_code, 200)
        self.assertIn(text, res.get_data(as_text=True))

    def test_28_1(self):
        self.check("main28-1", "/", "hello")

    def test_28_2(self):
        for path, text in [("/", "hello"), ("/1", "1page ok"), ("/2", "2page ok")]:
            self.check("main28-2", path, text)

    def test_28_3(self):
        self.check("main28-3", "/", "hello")
        self.check("main28-3", "/map", "서울대학교")
        body = load_app("main28-3").get("/map").get_data(as_text=True)
        self.assertEqual(body.count("L.marker("), 433)   # 대학교 433곳 표시


if __name__ == "__main__":
    unittest.main()
