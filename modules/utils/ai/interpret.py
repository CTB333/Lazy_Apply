from .chat_bot import ChatBot
from modules.models.project import Project, get_projects


def get_model():
    return ChatBot()


def get_projects_text(projects: list[Project]):
    project_texts = list()

    for project in projects:
        project_texts.append(project.id + " - " + project.full_desc.strip())

    project_text = "\n" + "\n\n-----\n\n".join(project_texts)
    return project_text


def interpret_desc(desc):
    model = get_model()
    prompt = f"""
      Please find the relevant information that would be important for a new
      canidate to know from this job posting, I want you to give me a three lists, one for the skills wanted, one for their technology stack wanted and one for the primary responsibilities of the job. Lastly includeone or two sentances summarizing what the company or job posting focuses on.
      {desc}
    """
    requirments = model.ask_question(prompt)
    return requirments


def interpret_project_value(requirments: str, all_projects: list[Project], logs=False):
    model = get_model()
    project_text = get_projects_text(all_projects)
    value_prompt = f"""
      Given the requirements that I give you, would the projects that I give you be valuable to have on a resume sent to a job with these requirments? 

      I want you to respond with either a yes, a no, or a partially. I want you to include the id of the project and the name of the project as well as a strength rating for how well this project would satisfy the given requirments out of five, only include the number of your rating in the final output. Each projects output should be separated by 3 #'s. Here is an example response of the format I want you to respond in:
      (Yes/Partially/No) - (project id) - (project name) - (rating)

      ###

      (Yes/Partially/No) - (project id) - (project name) - (rating)

      The projects that I give you will be in the format:
      (project id) - (project description)

      Here are the requirments: 
      {requirments.strip()}

      Here are the projects: 
      {project_text.strip()}
    """.strip()

    valuable = model.ask_question(value_prompt)

    if logs:
        print("\n" + valuable, end="\n\n")

    return interpret_value_results(valuable)


def interpret_value_results(value: str):
    results = dict()
    projects = value.split("###")

    for project in projects:
        peices = project.strip().split(" - ")
        id = peices[1]
        rating = int(peices[3])
        results[id] = False
        if rating >= 3:
            results[id] = True

    return results


def separate_value_projects(
    results: dict, projects: list[Project], logs=False
) -> list[Project]:
    valued = list()
    for project in projects:
        if results[project.id] == True:
            valued.append(project)
    return valued


def rewrite_projects(requirments: str, all_projects: list[Project], logs=False) -> str:
    model = get_model()
    project_text = get_projects_text(all_projects)
    proj_prompt = f"""
            I want you to write one short to medium paragraph as if you were an highley experienced software engineer. Take the information from each of the projects that I give you and write a paragraph that explains the premise of the project and only the technologies are stated to be used in each project. I am also going to provide you with some requirments from a job posting, if there are any matching technologies or skills in the project that are relative to the job posting then add emphasis to them as if you are an expert in each technology or skill, but do not try and add any of the skills mentioned in the requirments to your response if the project does not explicitly mention those skills or technologies. I do not want to see any mention of how certain parts of the project align or highlight certain skills or technologies that are listed in the requirments. Your output should not have any relation to what is in the requirments, your output should be entirley focused on the project and the project only.

            The projects that I give you will be in the format:
            (project id) - (project description)

            I want your response to include the project id and then your generated paragraph. For each project that you have a response for, separate it and the next one with three #'s. Here is an example response of the format I want you to respond in:
            (project id) - (paragraph)

            ###

            (project id) - (paragraph)

            Requirments: 
            {requirments}

            Project: 
            {project_text}
        """.strip()

    paragraphs = model.ask_question(proj_prompt)

    if logs:
        print(paragraphs)
    return paragraphs


def requirments_projects(desc: str, logs=False):
    projects = get_projects()
    results = interpret_project_value(desc, projects, logs)
    projects = separate_value_projects(results, projects, logs)
    if logs:
        print(results, end="\n\n")
    return rewrite_projects(desc, projects)


if __name__ == "__main__":
    desc = """
      Skills Wanted:
      - Computer skills and technical aptitude
      - Strong data-gathering skills
      - Strong analytical aptitude for problem-solving
      - Programming skills, such as Java or Angular
      - Experience using databases and computer operating systems
      - Strong written and verbal communication skills

      Technology Stack Wanted:
      - Java
      - Angular
      - Databases
      - Computer operating systems
    """.strip()
    requirments_projects(desc)
