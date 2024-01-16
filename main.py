from __future__ import annotations
from modules.utils.ai.chat_bot import ChatBot
from modules.models.job import Job
from modules.utils.indeed_utils import get_all_jobs
from modules.utils.indeed.job_filters import filter_easy_apply


def get_model():
    return ChatBot()


def show_easy_apply(all_jobs: list[Job], all_easy_apply: list[Job]):
    print("---- Easy Apply ----\n")
    for job in all_easy_apply:
        print(job, end="\n\n")
    print(f"\nTotal: {len(all_jobs)}\tEasy Apply: {len(all_easy_apply)}\n")


def print_tally(
    filtered: list[Job],
    all_easy_apply: list[Job],
    all_jobs: list[Job],
):
    print(
        f"\nTotal: {len(all_jobs)}\tShowing: {len(filtered)}\tEasy Apply: {len(all_easy_apply)}\n"
    )


def print_jobs(jobs: list[Job]):
    for job in jobs:
        print(job, end="\n\n")


def main():
    try:
        while True:
            print("Enter Exit to Quit")
            location = input("Enter Location or Press Enter:\nInput: ")
            if location.lower().strip() == "exit":
                break

            chat_bot = get_model()
            filtered, all_easy_apply, all_jobs = get_all_jobs(location)

            print_jobs(filtered)
            print_tally(filtered, all_easy_apply, all_jobs)

            while True:
                command = input(
                    "S - Search a new location\nA - Show All\nE - Show Easy Apply\nF - Show Filtered\nInput: "
                )

                if "S" == command:
                    break

                if "A" == command:
                    print_jobs(all_jobs)
                    print_tally(all_jobs, filter_easy_apply(all_jobs), all_jobs)

                if "E" == command:
                    show_easy_apply(all_jobs, all_easy_apply)

                if "F" == command:
                    print_jobs(filtered)
                    print_tally(filtered, all_easy_apply, all_jobs)

    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
