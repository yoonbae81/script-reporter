from .base import BaseAdapter

class ConsoleAdapter(BaseAdapter):
    def send(self, data):
        import json
        print(f"__RESULT__ {json.dumps(data, ensure_ascii=False)}")
