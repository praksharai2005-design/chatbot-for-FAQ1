from app import app


def test_password_question_matches_account_faq():
    client = app.test_client()
    response = client.post("/api/chat", json={"question": "I forgot my password"})
    data = response.get_json()
    assert response.status_code == 200
    assert data["matched"] is True
    assert "Forgot password" in data["answer"]


def test_empty_question_is_rejected():
    response = app.test_client().post("/api/chat", json={"question": "  "})
    assert response.status_code == 400


def test_paraphrased_billing_question_matches_billing_faq():
    data = app.test_client().post(
        "/api/chat", json={"question": "change payment details"}
    ).get_json()
    assert data["matched"] is True
    assert data["faq"]["question"] == "How can I update my billing information?"


def test_unknown_question_gets_fallback():
    data = app.test_client().post(
        "/api/chat", json={"question": "What is the weather on Mars?"}
    ).get_json()
    assert data["matched"] is False


def test_new_security_question_gets_answered():
    data = app.test_client().post(
        "/api/chat", json={"question": "How do I enable 2FA?"}
    ).get_json()
    assert data["matched"] is True
    assert "Two-factor authentication" in data["answer"]
