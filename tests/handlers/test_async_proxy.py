import sys

import pytest
from pywhatwgurl import URL

from zapros import Request, Response
from zapros._handlers._mock import Mock as ZaprosMock, MockMiddleware, MockRouter
from zapros._handlers._proxy import ProxyMiddleware


async def test_http_proxy_lowercase(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_http_proxy_uppercase(monkeypatch):
    monkeypatch.setenv("HTTP_PROXY", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_https_proxy_lowercase(monkeypatch):
    monkeypatch.setenv("https_proxy", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("https://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_https_proxy_uppercase(monkeypatch):
    monkeypatch.setenv("HTTPS_PROXY", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("https://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_all_proxy_uppercase(monkeypatch):
    monkeypatch.setenv("ALL_PROXY", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_all_proxy_lowercase(monkeypatch):
    monkeypatch.setenv("all_proxy", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_scheme_specific_proxy_overrides_all_proxy(monkeypatch):
    monkeypatch.setenv("ALL_PROXY", "http://all-proxy.local:8080")
    monkeypatch.setenv("http_proxy", "http://http-proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://http-proxy.local:8080/"


async def test_no_proxy_env(monkeypatch):
    monkeypatch.delenv("http_proxy", raising=False)
    monkeypatch.delenv("HTTP_PROXY", raising=False)
    monkeypatch.delenv("ALL_PROXY", raising=False)
    monkeypatch.delenv("all_proxy", raising=False)

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {})
    assert proxy_url == {}


async def test_no_proxy_exact_match(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "example.com")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is None


async def test_no_proxy_lowercase(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("no_proxy", "example.com")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is None


async def test_no_proxy_wildcard(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "*")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is None


async def test_no_proxy_subdomain_match(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", ".example.com")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://sub.example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is None


async def test_no_proxy_multiple_entries(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "localhost,127.0.0.1,example.com")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is None


async def test_no_proxy_no_match(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "other.com,another.com")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert proxy_url is not None
    assert str(proxy_url) == "http://proxy.local:8080/"


async def test_proxy_already_set_in_context(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")

    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)

    handler = MockMiddleware(router)
    proxy_handler = ProxyMiddleware(handler)

    request = Request(URL("http://example.com/path"), "GET")
    request.context["network"] = {"proxy": {"url": URL("http://custom-proxy.local:9090")}}

    response = await proxy_handler.ahandle(request)

    assert response.status == 200
    mock.verify()
    proxy_url = request.context.get("network", {}).get("proxy", {}).get("url")
    assert str(proxy_url) == "http://custom-proxy.local:9090/"


async def _env_proxy_for(url: str) -> object:
    router = MockRouter()
    mock = ZaprosMock().respond(Response(status=200)).once().mount(router)
    proxy_handler = ProxyMiddleware(MockMiddleware(router))

    request = Request(URL(url), "GET")
    await proxy_handler.ahandle(request)

    mock.verify()
    return request.context.get("network", {}).get("proxy", {}).get("url")


async def test_cgi_ignores_uppercase_http_proxy(monkeypatch):
    # httpoxy: under CGI, a client's "Proxy:" header becomes HTTP_PROXY
    monkeypatch.setenv("REQUEST_METHOD", "GET")
    monkeypatch.setenv("HTTP_PROXY", "http://attacker.example:8080")

    assert await _env_proxy_for("http://example.com/path") is None


async def test_cgi_falls_back_to_all_proxy(monkeypatch):
    monkeypatch.setenv("REQUEST_METHOD", "GET")
    monkeypatch.setenv("HTTP_PROXY", "http://attacker.example:8080")
    monkeypatch.setenv("ALL_PROXY", "http://proxy.local:8080")

    assert str(await _env_proxy_for("http://example.com/path")) == "http://proxy.local:8080/"


@pytest.mark.skipif(sys.platform == "win32", reason="env var names are case-insensitive on Windows")
async def test_cgi_keeps_lowercase_http_proxy(monkeypatch):
    monkeypatch.setenv("REQUEST_METHOD", "GET")
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")

    assert str(await _env_proxy_for("http://example.com/path")) == "http://proxy.local:8080/"


async def test_cgi_keeps_uppercase_https_proxy(monkeypatch):
    monkeypatch.setenv("REQUEST_METHOD", "GET")
    monkeypatch.setenv("HTTPS_PROXY", "http://proxy.local:8080")

    assert str(await _env_proxy_for("https://example.com/path")) == "http://proxy.local:8080/"


async def test_no_proxy_domain_matches_subdomain(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "example.com")

    assert await _env_proxy_for("http://sub.example.com/path") is None


async def test_no_proxy_does_not_match_partial_label(monkeypatch):
    monkeypatch.setenv("http_proxy", "http://proxy.local:8080")
    monkeypatch.setenv("NO_PROXY", "example.com,.other.com")

    assert str(await _env_proxy_for("http://badexample.com/path")) == "http://proxy.local:8080/"
    assert str(await _env_proxy_for("http://badother.com/path")) == "http://proxy.local:8080/"
