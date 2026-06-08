import json
import os

# Save checkpoint
def save_checkpoint(session_id, question_no):

    data = {
        "session_id": session_id,
        "question_no": question_no
    }

    with open(f"{session_id}.json", "w") as file:
        json.dump(data, file)

    print(f"Checkpoint Saved: Question {question_no}")


# Recover checkpoint
def recover_session(session_id):

    filename = f"{session_id}.json"

    if os.path.exists(filename):

        with open(filename, "r") as file:
            data = json.load(file)

        print("\nRecovery Successful!")
        print(f"Resume from Question {data['question_no'] + 1}")

        return data["question_no"]

    else:
        print("No Previous Session Found")
        return 0


# Main Program
session_id = "INT_1001"

print("Interview Started")

for question in range(1, 6):

    answer = input(f"\nQuestion {question}: Enter Answer: ")

    save_checkpoint(session_id, question)

    # Simulate crash at Question 3
    if question == 3:
        print("\n*** SYSTEM CRASHED ***")
        break


# Recovery
print("\nRestarting System...")
recover_session(session_id)