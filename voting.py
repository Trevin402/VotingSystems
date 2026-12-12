# Starting code: Original Lab 1 - Voting System
# ChatGPT provided code for CSV file handling,
# voter ID validation, ercentage calculations

import csv


def load_votes() -> list:
    """Read previously saved votes."""
    votes = []

    try:
        with open("votes.csv", "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 2:
                    votes.append(row)

    except FileNotFoundError:
        pass

    return votes


def record_vote(voter_id: str, candidate: str) -> None:
    """Validate and save a new vote."""
    voter_id = voter_id.strip()

    if voter_id == "":
        raise ValueError("Please enter a voter ID.")

    if candidate not in ["Laurent", "Kwasi", "Jessica"]:
        raise ValueError("Invalid candidate.")

    votes = load_votes()

    for vote in votes:
        if vote[0] == voter_id:
            raise ValueError("This voter ID has already voted.")

    with open("votes.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([voter_id, candidate])


def get_results() -> str:
    """Count and return the election results."""
    laurent = 0
    kwasi = 0
    jessica = 0

    votes = load_votes()

    for vote in votes:
        if vote[1] == "Laurent":
            laurent += 1
        elif vote[1] == "Kwasi":
            kwasi += 1
        elif vote[1] == "Jessica":
            jessica += 1

    total = laurent + kwasi + jessica

    # ChatGPT provided percentage calculation code.
    if total > 0:
        laurent_percent = laurent / total * 100
        kwasi_percent = kwasi / total * 100
        jessica_percent = jessica / total * 100
    else:
        laurent_percent = 0
        kwasi_percent = 0
        jessica_percent = 0
    if total == 0:
        leader = "No votes submitted"
    elif laurent > kwasi and laurent > jessica:
        leader = "Laurent"
    elif kwasi > laurent and kwasi > jessica:
        leader = "Kwasi"
    elif jessica > laurent and jessica > kwasi:
        leader = "Jessica"
    else:
        leader = "Tie"

    return (f"Laurent: {laurent} ({laurent_percent:.1f}%)\n"
            f"Kwasi: {kwasi} ({kwasi_percent:.1f}%)\n"
            f"Jessica: {jessica} ({jessica_percent:.1f}%)\n"
            f"Total votes: {total}\n"
            f"Leading candidate: {leader}")