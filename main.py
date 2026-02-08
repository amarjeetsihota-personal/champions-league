from ucl_manager import UCLManager


def run_app():
    # TIP: For the drill, he can get a free key at football-data.org
    API_KEY = "YOUR_API_KEY_HERE"
    manager = UCLManager(API_KEY)

    print("=== UCL Data Tool v1.0 ===")

    while True:
        command = input("\nEnter command (get_data, print_data, exit): ").lower().strip()

        if command == "get_data":
            print("Fetching data from API...")
            if manager.fetch_to_csv():
                print("Success! Data saved to ucl_data.csv")

        elif command == "print_data":
            data = manager.read_csv_data()
            if data:
                # Pretty print the rows
                for row in data:
                    print(f"{row[0]:<5} {row[1]:<25} Pts: {row[2]:<5}")
            else:
                print("No data found. Run 'get_data' first.")

        elif command == "exit":
            print("Goodbye!")
            break

        else:
            print("Unknown command. Try again.")


if __name__ == "__main__":
    run_app()