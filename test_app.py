import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_hello(self):
        response = self.client.get('/hello?name=test')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hola, test!", response.data)

if __name__ == '__main__':
    unittest.main()