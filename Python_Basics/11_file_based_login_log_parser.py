# Objective: To read login events from a text file, extract relevant information and organise the events by username.

# Accept the log file path from the user
log_file_path = input ("\n Please enter the log file path: ")

# Initialise an empty dictionary to store login events
logs = {}
    
try:
    # Open the log file in read mode
    with open (log_file_path, "r") as file_path:

        # Read the file line by line
        for file_add in file_path:
            # Split each log entry into individual fields
            login_details = file_add.split()

            # Skip blank lines
            if not login_details:
                continue

            # Extract date, time, username, IP addresses and event details
            login_date = login_details[0]
            login_time = login_details[1]
            alert_type = login_details[2]
            login_user = login_details[4].split("=")
            ipadd = login_details[5].split("=")

            # Check whether the username already exists
            if login_user[1] not in logs:

                # Create a new list containing the first event
                logs [login_user[1]] = [{"IP": ipadd[1],
                                        "Status": login_details[3],
                                        "Login Date" : login_date,
                                        "Login Time": login_time,
                                        "Alert Type": alert_type} ]
            else: 
                 # Append subsequent events to the existing user's list
                logs [login_user[1]].append({"IP":ipadd[1], 
                                             "Status" : login_details[3], 
                                             "Login Date": login_date, 
                                             "Login Time": login_time, 
                                             "Alert Type": alert_type})

    # Display the processed login events        
    print("\n========== LOGIN LOG ANALYSIS ==========")

    if not logs:
        print("\nNo login events found in the provided file.")

    else:
        print(f"\nTotal unique users observed: {len(logs)}")

    for username, events in logs.items():
        print(f"\n{'-' * 45}")
        print(f"Username: {username}")
        print(f"Total events: {len(events)}")

        for event in events:
                print(f"\n  Date       : {event['Login Date']}")
                print(f"  Time       : {event['Login Time']}")
                print(f"  Event      : {event['Status']}")
                print(f"  Alert      : {event['Alert Type']}")
                print(f"  IP Address : {event['IP']}")
    print("\n========== ANALYSIS COMPLETED ==========\n")

except FileNotFoundError:
    print("\nError: The specified log file could not be found.")

except IndexError:
    print("\nError: One or more log entries have an unexpected format.")