import pytest
import os
from app import app

@pytest.fixture
def client():
    # Set test environment variables
    os.environ['BACKEND_URL'] = 'http://localhost:8080'
    os.environ['FLASK_DEBUG'] = 'false'
    
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_page(client):
    """Test that index page loads"""
    response = client.get('/')
    assert response.status_code == 200

def test_api_proxy_invalid_type(client):
    """Test that invalid analysis type returns 400"""
    response = client.post('/api/ai/invalid', json={'text': 'test'})
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_api_proxy_valid_types(client):
    """Test that valid analysis types are accepted"""
    valid_types = ['classify', 'sentiment', 'summarize', 'intent']
    for analysis_type in valid_types:
        response = client.post(f'/api/ai/{analysis_type}', json={'text': 'test'})
        # Will be 502 if backend is down, which is expected in tests
        assert response.status_code in [200, 502]

def test_static_css(client):
    """Test that CSS file is served"""
    response = client.get('/static/css/styles.css')
    assert response.status_code == 200

def test_static_js(client):
    """Test that JS file is served"""
    response = client.get('/static/js/app.js')
    assert response.status_code == 200