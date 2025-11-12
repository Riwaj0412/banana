import requests

# This is the base URL. It returns JSON.
API_URL = "https://marcconrad.com/uob/banana/api.php"

try:
    response = requests.get(API_URL)

    if response.status_code == 200:

        # --- THIS IS THE CORRECT LOGIC ---
        data = response.json()

        # The API gives us the URL to the image and the solution
        image_url = data['question']
        solution = data['solution']
        # --- END OF LOGIC ---

        print("--- SUCCESS ---")
        print("The puzzle is an image at this URL:", image_url)
        print("The solution to the puzzle is:", solution)

    else:
        print(f"Error: API returned status code {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Network Error: {e}")
