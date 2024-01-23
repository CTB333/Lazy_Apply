from ...models.job import Job


def get_container_strings(container, errMsg=None, leave_out=list([])):
    text = ""

    try:
        for string in container.strings:
            text = text + string.strip() + " "
    except AttributeError:
        return errMsg

    text = text.strip()

    if len(text) > 0:
        return text

    return errMsg


def get_job_pay(card):
    container = card.find(
        "div", "heading6 tapItem-gutter metadataContainer noJEMChips salaryOnly"
    )

    return get_container_strings(container, "No $$ Knowledge")


def get_job_desc(card):
    container = card.find("div", "heading6 tapItem-gutter result-footer").div.ul

    return get_container_strings(container, "No Description")


def get_job_info(card):
    atag = card.h2.a
    aspan = atag.span

    job_title = aspan.get("title")
    job_company = card.find("span", {"data-testid": "company-name"}).text.strip()
    job_location = card.find("div", {"data-testid": "text-location"}).text.strip()
    job_pay = get_job_pay(card)
    job_desc = get_job_desc(card)
    job_link = "https://www.indeed.com" + atag.get("href")
    job_easy_apply = card.find("span", {"data-testid": "indeedApply"})

    return Job(
        job_title,
        job_company,
        job_location,
        job_pay,
        job_desc,
        job_easy_apply != None,
        job_link,
    )


def get_job_page_details(html):
    price = None
    title = html.find(
        "h1", {"data-testid": "jobsearch-JobInfoHeader-title"}
    ).text.strip()
    desc = html.find("div", {"id": "jobDescriptionText"}).text.strip()

    salary_div = html.find("div", {"id": "salaryInfoAndJobType"})
    span = salary_div.span

    if span != None:
        price = span.text.strip()

    return (title, desc, price)
