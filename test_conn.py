import requests
import socket

def test_url(url):
    try:
        r = requests.get(url, timeout=2)
        print(f"URL {url} -> SUCCESS ({r.status_code})")
    except Exception as e:
        print(f"URL {url} -> FAILED: {e}")

ips = ["127.0.0.1", "[::1]", "localhost", "172.17.158.41"]
for ip in ips:
    test_url(f"http://{ip}:8080/api/v1/health")
