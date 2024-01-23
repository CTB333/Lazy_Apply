from __future__ import annotations
from modules.utils.ai.chat_bot import ChatBot
from modules.models.job import Job
from modules.models.project import get_projects
from modules.utils.ai.interpret import requirments_projects, interpret_desc
from modules.utils.indeed_utils import get_all_jobs, get_job_details
from modules.utils.indeed.job_filters import filter_easy_apply

import time


def get_model():
    return ChatBot()


def format_resume(job: Job):
    desc = interpret_desc(job.desc)
    job.desc = desc
    text = requirments_projects(job.desc)
    print(job)
    print("")
    print(text)
    print("\n\n--------\n\n")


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
        f"\nTotal: {len(all_jobs)}\tPossible: {len(filtered)}\tEasy Apply: {len(all_easy_apply)}\n"
    )


def print_jobs(jobs: list[Job]):
    for job in jobs:
        print(job, end="\n\n-------------\n\n")


def main():
    try:
        while True:
            print("Enter Exit to Quit")
            location = input("Enter Location or Press Enter:\nInput: ")
            if location.lower().strip() == "exit":
                break

            start_time = time.time()
            filtered, all_easy_apply, all_jobs = get_all_jobs(location)

            if len(all_easy_apply) == 0:
                print_jobs(filtered)
                print_tally(filtered, all_easy_apply, all_jobs)
                return

            all_easy_apply = get_job_details(all_easy_apply)

            for job in all_easy_apply:
                format_resume(job)

            print("")
            print(f"Time: {time.time() - start_time}s")
            print("")
            # while True:
            #     command = input(
            #         "S - Search a new location\nA - Show All\nE - Show Easy Apply\nF - Show Filtered\nInput: "
            #     )

            #     if "S" == command:
            #         break

            #     if "A" == command:
            #         print_jobs(all_jobs)
            #         print_tally(all_jobs, filter_easy_apply(all_jobs), all_jobs)

            #     if "E" == command:
            #         show_easy_apply(all_jobs, all_easy_apply)

            #     if "F" == command:
            #         print_jobs(filtered)
            #         print_tally(filtered, all_easy_apply, all_jobs)

    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
