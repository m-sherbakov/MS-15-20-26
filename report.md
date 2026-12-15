# Отчет по ДЗ 5

Я нарешал на **10**

## на 4

initialize

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}'

Ответ:
{"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}

notifications/initialized

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

Ответ:

HTTP/1.1 202 Accepted
content-length: 0

tools/list

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

Ответ:

HTTP/1.1 200 OK
{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}}]}}

tools/call

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ping","arguments":{}}}'

Ответ:

HTTP/1.1 200 OK
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}


В inputSchema у ping нет аргументов (properties пустой), поэтому передал {}

![](screenshots/01-ping.png)

## на 6

Добавил поиск клуба в tools.py и подключил его в server.py.

Тесты:

.venv/bin/python -m unittest discover -s tests -v

test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

Ran 4 tests in 0.000s

OK

![](screenshots/02-tests.png)

Перезапустил сервер и снова сделал initialize и notifications/initialized.

Список инструментов:

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

В списке теперь есть ping и lookup_club_room. Полный ответ на скрине ниже

Поиск orbit:

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'


{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}


Поиск ORBIT:

curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'


{"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}


![](screenshots/03-lookup.png)

## на 8

Делал на своем Mac через Docker Desktop.

Dockerfile:

FROM python:3.14-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY server.py tools.py schedule.json ./

CMD ["python", "server.py", "--host", "0.0.0.0", "--port", "8000"]

Команды:

docker build -t club-mcp .
docker run -d --name club-mcp -p 127.0.0.1:8000:8000 club-mcp
docker ps


Контейнер запустился, вывод docker ps на скрине.

![](screenshots/04-docker.png)

Повторил те же запросы curl, что и в пункте 6. В списке есть ping и lookup_club_room. Для orbit снова получил Б-204, isError: false

![](screenshots/05-docker-lookup.png)

## на 10

Использовал GitHub Copilot в VS Code (Agent). Добавил MCP сервер http://127.0.0.1:8000/mcp. Все запускал на ноутбуке

Спросил: «Где встречается клуб с идентификатором orbit?»

Copilot вызвал lookup_club_room с аргументом club_id = orbit, получил Б-204 и ответил.

![](screenshots/06-copilot.png)
