from app.main import app, health_check, root


def test_root_returns_api_information() -> None:
    response = root()

    assert response.message == "Welcome to TraceMind API"
    assert response.version == app.version


def test_health_check_reports_running_status() -> None:
    response = health_check()

    assert response.project == "TraceMind"
    assert response.status == "running"
    assert response.version == app.version
