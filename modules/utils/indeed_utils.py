import time
from selenium import webdriver
from bs4 import BeautifulSoup

from ..models.job import Job
from .indeed.job_info import get_job_info, get_job_page_details
from .indeed.job_filters import filter_jobs, filter_easy_apply


def get_url(position, location):
    template = "https://www.indeed.com/jobs?q={}&l={}&radius=50"
    url = template.format(position, location)
    return url


def print_job(job: Job):
    print(job)
    print("")


# get all the jobs on a html soup doc
def get_page_jobs(soup):
    jobs = []
    job_cards = soup.find_all("div", "job_seen_beacon")

    for card in job_cards:
        job = get_job_info(card)
        if job != None:
            jobs.append(job)

    return (jobs, job_cards)


# get the next page href given a html soup doc
def get_next_page(soup):
    try:
        href = soup.find("a", {"aria-label": "Next Page"}).get("href")
        if "https" in href:
            return href
        return "https://www.indeed.com" + href
    except AttributeError:
        return None


# Get HTML for a page on linked in
def get_page_html(browser, url):
    browser.get(url)

    time.sleep(1)  # Possibly change to 3 instead

    html = browser.page_source
    soup = BeautifulSoup(html, "html.parser")

    return soup


# Loop through until there are no more pages to visit
def get_all_pages(location):
    all_html = []
    browser = webdriver.Chrome()
    url = ""

    while True:
        if len(url) == 0:
            url = get_url("software engineering internship", location)
        else:
            url = get_next_page(soup)

        if url == None:
            break
        print(url)
        soup = get_page_html(browser, url)
        all_html.append(soup)

    print(f"Pages Visited: {len(all_html)}\n")
    browser.close()
    return all_html


def get_all_jobs(location, log=False):
    all_html = get_all_pages(location)
    all_jobs: list[Job] = []
    all_cards = []

    for soup in all_html:
        jobs, cards = get_page_jobs(soup)
        all_jobs = all_jobs + jobs
        all_cards = all_cards + cards

    filtered = filter_jobs(all_jobs, log)
    all_easy_apply = filter_easy_apply(filtered)

    return filtered, all_easy_apply, all_jobs


def get_all_job_pages(jobs: list[Job]):
    all_html = []
    browser = webdriver.Chrome()
    url = ""

    for job in jobs:
        url = job.link
        print(f"{url}")
        soup = get_page_html(browser, url)
        all_html.append(soup)

    browser.close()
    print("")
    return all_html


def get_job_details(jobs: list[Job], logs=False):
    start_time = time.time()
    print("Getting Individual Details")
    all_html = get_all_job_pages(jobs)

    for html, job in zip(all_html, jobs):
        title, desc, price = get_job_page_details(html)
        job.desc = desc
        if price != None:
            job.price = price

    if logs:
        print("")
        print(f"Time: {time.time() - start_time}s")
        print("")
    return jobs


def cli_get_job_cards(location):
    if len(location) == 0:
        location = "Buffalo NY"
    print("")

    start_time = time.time()

    all_jobs, all_easy_apply, all_cards = get_all_jobs(location)

    for job in all_easy_apply:
        print_job(job)

    print("")
    print(f"Time: {time.time() - start_time}s")
    print(
        f"Found: {len(all_cards)}\nShowing: {len(all_jobs)}\nEasy Apply: {len(all_easy_apply)}"
    )
    print("")

    return all_easy_apply


if __name__ == "__main__":
    try:
        while True:
            print("Enter Exit to Quit")
            location = input("Enter Location or Press Enter:\n")
            if location.lower().strip() == "exit":
                break
            easy_apply = cli_get_job_cards(location)
            get_job_details(easy_apply)

    except KeyboardInterrupt:
        pass
