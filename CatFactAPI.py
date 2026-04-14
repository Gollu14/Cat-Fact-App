import requests

def get_random_fact():
    """Fetch a random cat fact from the Official Cat API."""
    url = "https://catfact.ninja/fact"
    response = requests.get(url)

    if response.status_code == 200:
        # One line to print the JSON response:
        print(f"Full JSON Response: {response.json()}")

        fact_data = response.json()
        return f"{fact_data['setup']} - {fact_data['punchline']}"
    else:
        return "Failed to retrieve a fact."
    
def main():
    print("Welcome to the Random Cat Fact Generator!")

    while True:
        user_input = input("Press Enter to get a new fact, or type 'q'/'exit' to quit").strip().lower()

        if user_input in ("q", "exit"):
            print("Goodbye!")
            break

        fact = get_random_fact()
        print(fact)

if __name__ == "__main__":
    main()