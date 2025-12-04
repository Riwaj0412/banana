import requests

# getting the API

API_URL = "https://marcconrad.com/uob/banana/api.php"


def fetch_puzzle_data():
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            data = response.json()
            solution = str(data['solution'])
            image_url = data['question']

            image_response = requests.get(image_url)
            if image_response.status_code == 200:
                return image_response.content, solution

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

    return None, None


def is_answer_correct(user_guess, actual_solution):
    return user_guess == actual_solution
