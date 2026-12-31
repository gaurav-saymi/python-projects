logs = [
    "INFO | sshd | Service started",
    "ERROR | nginx | Connection refused",
    "WARNING | sshd | Failed login attempt",
    "INFO | cron | Job completed",
    "ERROR | sshd | Authentication failed",
    "  INFO | nginx | Worker started  ",
    "INVALID LOG ENTRY",
    "DEBUG | cron | Test message",
    "WARNING | nginx | High memory usage",
    "ERROR | mysql | Database unavailable",
    "INFO | mysql | Connection established",
    "ERROR | cron | Job execution failed"
]

def process_logs(logs):
    # creating 2 empty lists as requirement is to separate the bad data and the good data
    valid_logs = []
    invalid_logs = []

    # using for loop to go through each item in the logs list
    for data in logs:
        words = data.split('|') # using the split method on each item and assingning it to a new variable so a new list is created for each item in logs
        words = [item.strip() for item in words] # using list comprehension to remove trailing spaces and store the cleaned fields back in words.
        
        # print(repr(words[0])) # repr shows unambigious display or a develper oriented representation
        # print(words)

        # checking if the length of the lists created is equal to three.
        # Requirement is that good data length will only be equal to 3, have the INFO, ERROR or warning and not be empty.
        # The all built in function returns True if there is a value present. We are checking to see if that is False.
        if len(words) != 3 or words[0] not in ["INFO", "ERROR", "WARNING"] or not all(words):
            invalid_logs.append(data) # we are appending data here since we want the original data to be recorded for invalid logs.

        # finally adding items left to the valid data set.
        else:
            valid_logs.append((words[0], words[1], words[2]))

    print(f'{len(valid_logs) + len(invalid_logs) == len(logs)}')
    return valid_logs, invalid_logs
        

valid_logs, invalid_logs = process_logs(logs)
print(f'Valid logs: {valid_logs}')
print(f'Invalid logs: {invalid_logs}')