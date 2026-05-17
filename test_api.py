import requests

def test_api_status():

    url = "https://www.scorebat.com/video-api/v3/"

    response = requests.get(url)

    assert response.status_code == 200