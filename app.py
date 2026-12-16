
from hindsight_memory import (
    retain_failure,
    recall_failure,
    reflect_failure
)


def main():
    print("===== DeployWise AI =====")
    print("Deployment Memory System")

    choice = input(
        "\n1. Store Failure\n"
        "2. Recall Failure\n"
        "3. Reflect on Failures\n"
        "Enter your choice: "
    )

    if choice == "1":
        error = input("Enter deployment error: ")
        cause = input("Enter root cause: ")
        solution = input("Enter solution: ")
        deployment = input("Enter deployment name: ")

        retain_failure(error, cause, solution, deployment)

    elif choice == "2":
        query = input("Enter search query: ")
        recall_failure(query)

    elif choice == "3":
        query = input("What do you want to learn from previous failures? ")
        reflect_failure(query)

    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
