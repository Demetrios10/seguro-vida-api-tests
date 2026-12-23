import socket
import threading
import time

import pytest
import uvicorn
from playwright.sync_api import sync_playwright

from app.main import criar_app


@pytest.fixture(scope="session")
def base_url():
    # Porta efêmera reservada antes de iniciar o servidor: evita colisões na CI.
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(criar_app(), log_level="warning", lifespan="off"))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + 10
            while not server.started and thread.is_alive() and time.monotonic() < deadline:
                time.sleep(0.02)
            if not server.started:
                pytest.fail("API de teste não iniciou")
            yield f"http://127.0.0.1:{port}"
        finally:
            server.should_exit = True
            thread.join(timeout=10)
            if thread.is_alive():
                pytest.fail("API de teste não encerrou")


@pytest.fixture(scope="session")
def playwright_driver():
    with sync_playwright() as driver:
        yield driver


@pytest.fixture
def api(playwright_driver, base_url):
    context = playwright_driver.request.new_context(
        base_url=base_url,
        extra_http_headers={"Accept": "application/json"},
        timeout=5000,
    )
    try:
        yield context
    finally:
        context.dispose()
