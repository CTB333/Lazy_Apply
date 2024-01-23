from __future__ import annotations
from ...models.job import Job


def is_word_in_sentance(word: str, sentance: str, case_sensitive=True):
    if word in sentance and case_sensitive:
        return True

    if word.lower() in sentance.lower() and not case_sensitive:
        return True

    return False


def includes_keywords(string="", keywords: list[str] = []):
    for word in keywords:
        if is_word_in_sentance(word, string, False):
            return True
    return False


def mentions_software(job: Job):
    if includes_keywords(
        job.title,
        [
            "software",
            "developer",
            "front-end",
            "back-end",
            "software engineer",
            " cs ",
            "computer science",
        ],
    ):
        return True

    if includes_keywords(
        job.desc,
        [
            "software developer",
            "front-end",
            "back-end",
            "software engineer",
        ],
    ):
        return True

    return False


def mentions_intern(job: Job):
    if includes_keywords(job.desc, ["intern", "co-op"]):
        return True
    if includes_keywords(job.title, ["intern", "co-op"]):
        return True

    return False


def filter_jobs(jobs: list[Job], log=False) -> list[Job]:
    filtered = []

    if log:
        print(f"Filtering: {len(jobs)}")

    for job in jobs:
        # If there is no mention of software keywords anywhere in the job skip
        if not mentions_software(job):
            if log:
                print(f"Skipping: {job.title}")
            continue

        # If it is not hourly and there is no mention of intern keywords in the job skip
        if not includes_keywords(job.price, ["an hour"]) and not mentions_intern(job):
            if log:
                print(f"Skipping: {job.title} {job.price}")
            continue

        if includes_keywords(job.title, ["Electrical Engineer"]):
            if log:
                print(f"Skipping: {job.title}")
            continue

        filtered.append(job)

    if log:
        print(f"Now: {len(filtered)}")
        print("")

    return filtered


def filter_easy_apply(jobs: list[Job]) -> list[Job]:
    filtered = []

    for job in jobs:
        if job.easy_apply:
            filtered.append(job)

    return filtered
