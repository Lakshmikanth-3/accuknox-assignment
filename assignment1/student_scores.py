"""Task 2: get test scores from an API, find the average and draw a bar chart.

Start the API first, in another terminal: python scores_api.py
"""

import matplotlib.pyplot as plt
import requests

API_URL = "http://127.0.0.1:8000/students"
CHART_FILE = "scores.png"


def fetch_students(url):
    """Step 1: get the students from the API, as a list of {"name": ..., "score": ...}."""
    response = requests.get(url, timeout=20)
    response.raise_for_status()  # raises an error if the API did not answer "OK"
    return response.json()


def calculate_average(students):
    """Step 2: add up the scores and divide by the number of students."""
    total = 0
    for student in students:
        total = total + student["score"]
    return total / len(students)


def draw_chart(students, average, file):
    """Step 3: draw one bar per student, and a line at the average."""
    names = []
    scores = []
    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, scores, width=0.6, color="#2a78d6")
    plt.bar_label(bars, padding=3)  # write the score above each bar
    plt.axhline(average, color="black", linestyle="--", label=f"Average: {average:.1f}")
    plt.ylim(0, 120)  # leaves space above the bars for the legend
    plt.title("Test scores by student")
    plt.ylabel("Score (out of 100)")
    plt.legend()
    plt.savefig(file, dpi=150, bbox_inches="tight")
    plt.close()


def main():
    try:
        students = fetch_students(API_URL)
    except requests.RequestException as error:
        print("Could not get the scores:", error)
        return
    if not students:
        print("The API returned no students.")
        return

    average = calculate_average(students)
    draw_chart(students, average, CHART_FILE)
    print(f"Average score of {len(students)} students: {average:.1f}")
    print("Chart saved as", CHART_FILE)


if __name__ == "__main__":
    main()
