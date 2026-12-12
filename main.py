# Final Project 2 - Voting System
# Author: Trevin Sabin
# Based on my original Lab 1 voting assignment.
# ChatGPT provided button connections, coding errors

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtWidgets import QPushButton, QLineEdit
from PyQt6.QtWidgets import QRadioButton, QMessageBox
from voting import record_vote, get_results


def main() -> None:
    """Create and run the voting system."""
    app = QApplication(sys.argv)

    window = QWidget()
    window.setWindowTitle("Voting System")
    window.resize(450, 430)

    title = QLabel("Welcome to the Voting System", window)
    title.setGeometry(100, 20, 300, 30)

    id_label = QLabel("Enter Voter ID:", window)
    id_label.setGeometry(25, 70, 120, 30)

    voter_id = QLineEdit(window)
    voter_id.setGeometry(150, 70, 250, 30)

    candidate_label = QLabel("Select a candidate:", window)
    candidate_label.setGeometry(25, 120, 200, 30)

    laurent_button = QRadioButton("Laurent", window)
    laurent_button.setGeometry(25, 160, 150, 30)

    kwasi_button = QRadioButton("Kwasi", window)
    kwasi_button.setGeometry(25, 200, 150, 30)

    jessica_button = QRadioButton("Jessica", window)
    jessica_button.setGeometry(25, 240, 150, 30)

    submit_button = QPushButton("Submit Vote", window)
    submit_button.setGeometry(25, 300, 180, 40)

    results_button = QPushButton("View Results", window)
    results_button.setGeometry(220, 300, 180, 40)

    message = QLabel("", window)
    message.setGeometry(25, 350, 400, 50)
    message.setWordWrap(True)

    def submit_vote() -> None:
        """Check voter information and submit a vote."""
        identification = voter_id.text().strip()

        if identification == "":
            message.setText("Please enter a voter ID.")
            return

        if laurent_button.isChecked():
            candidate = "Laurent"
        elif kwasi_button.isChecked():
            candidate = "Kwasi"
        elif jessica_button.isChecked():
            candidate = "Jessica"
        else:
            message.setText("Please select a candidate.")
            return

        try:
            record_vote(identification, candidate)
            message.setText("Vote submitted successfully!")
            voter_id.clear()

        except ValueError as error:
            message.setText(str(error))

        except OSError:
            message.setText("Unable to save vote.")

    def show_results() -> None:
        """Display the current voting results."""
        try:
            results = get_results()
            QMessageBox.information(window, "Election Results", results)

        except OSError:
            message.setText("Unable to read voting results.")

    # Connect buttons to their functions.
    submit_button.clicked.connect(submit_vote)
    results_button.clicked.connect(show_results)

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()