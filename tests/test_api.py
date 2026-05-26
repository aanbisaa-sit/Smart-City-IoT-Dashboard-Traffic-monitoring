def test_health(client):
    assert client.get("/health").status_code == 200
    assert client.get("/health").json()["status"] == "healthy"

def test_register(client):
    r = client.post("/api/v1/auth/register", json={"username":"test","email":"t@test.com","password":"pass123"})
    assert r.status_code == 201

def test_login(client):
    client.post("/api/v1/auth/register", json={"username":"admin","email":"a@test.com","password":"admin123","role":"admin"})
    r = client.post("/api/v1/auth/login", data={"username":"admin","password":"admin123"})
    assert r.status_code == 200
    assert "access_token" in r.json()
