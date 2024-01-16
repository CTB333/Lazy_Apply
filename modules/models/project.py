from dataclasses import dataclass, field
import copy
from typing import List, Union


def default_field(obj):
    return field(default_factory=lambda: copy.copy(obj))


@dataclass
class Project:
    name: str
    bullets: List[str] = default_field([])
    desc: Union[str, None] = None
    full_desc: str = ""

    def __str__(self) -> str:
        string = f"Project: {self.name}\n"

        if len(self.bullets > 0):
            bullets = "\n".join(self.bullets)
            string += "Key Points:\n" + bullets + "\n"

        string += f"Desc: {self.desc}\nMy Description: {self.full_desc}"
        return string


def project_pkp():
    return Project(
        "PKP",
        desc="I spearheaded the development of a cutting-edge mobile ticketing services application designed to captivate new customers through a blend of enticing and relevant features. The project commenced with minimal initial specifications, evolving into a robust application through an iterative prototyping process.",
        full_desc="",
        bullets=[
            "Developed usable functionality in React Native, incorporating user feedback to enhance user experience continually.",
            "Engineered a robust multi-tiered architecture using Node.js, and MongoDB, and integrated Stripe's payment gateway for seamless transactions.",
        ],
    )


def project_flip_gpt():
    return Project(
        "FlipGPT",
        desc="Led a team in a 24-hour hackathon to create an innovative AI-powered study tool, resembling Quizlet, supporting students' academic habits. Despite challenging conditions we successfully integrated ChatGPT, designed and developed a holistic RIT-themed UI, and overcame time constraints, resulting in a valuable and prize-winning tool.",
        full_desc="",
        bullets=[
            "Leveraged ChatGPT via a custom Node.js API for dynamic content generation.",
            "Crafted an aesthetically pleasing RIT-themed UI with highly interactive components using React in Typescript.",
        ],
    )


def project_falconer():
    return Project(
        "Falconer",
        desc="Contributed to the development of an e-services platform showcasing the efficiency of an agile development environment. The project, centered around Falconry, involved coordinating tasks through Slack and Trello.",
        full_desc="",
        bullets=[
            "Utilized Java with SpringBoot for data persistence and an Angular application for the user interface."
        ],
    )


def project_comix():
    return Project(
        "COMIX",
        desc="Challenged to showcase proficiency in software design patterns, our team developed a CLI library system incorporating seven distinct patterns. Leveraged advanced patterns including Mediator, Factory, and Command to enhance the CLI functionality and user experience.",
        full_desc="",
        bullets=[
            "Employed SQL for persistent data across clients and Java for seamless database interaction",
            "Adopted an Agile Scrum process, managing tasks and bugs collaboratively with Trello.",
        ],
    )


def get_projects():
    pkp = project_pkp()
    falconer = project_falconer()
    comix = project_comix()
    flip = project_flip_gpt()

    return [flip, pkp, comix, falconer]
