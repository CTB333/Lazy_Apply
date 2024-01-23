from dataclasses import dataclass, field
import copy
from typing import List, Union
import uuid


def default_field(obj):
    return field(default_factory=lambda: copy.copy(obj))


@dataclass
class Project:
    name: str
    bullets: List[str] = default_field([])
    desc: Union[str, None] = None
    full_desc: str = ""
    id: str = field(default="")

    def __post_init__(self):
        self.id = str(uuid.uuid4())

    def __str__(self) -> str:
        string = f"Project: {self.name}\n"

        if len(self.bullets) > 0:
            bullets = "\n".join(self.bullets)
            string += "Key Points:\n" + bullets + "\n"

        string += f"Desc: {self.desc}\nMy Description: {self.full_desc}"
        return string

    def data_str(self):
        string = f"{self.name} {self.desc} {self.full_desc}"
        if len(self.bullets) > 0:
            bullets = "".join(self.bullets)
            string += bullets
        return string


def project_pkp():
    return Project(
        "PKP",
        desc="I spearheaded the development of a cutting-edge mobile ticketing services application designed to captivate new customers through a blend of enticing and relevant features. The project commenced with minimal initial specifications, evolving into a robust application through an iterative prototyping process.",
        full_desc="""
            PKP is a personal project of mine that I worked on for a few years. The goal was to release a competitor to event brite and other ticket selling apps on the market. Over the course of the project I was introduced to many new technologies/concepts/strategies and frameworks to bring production value to the startup. I developed many prototypes within Figma to plan out the UX design of the application and brought a few prototypes to life with React and React Native which allowed some Typescript code sharing between the web, iphone and android applications and used Node.JS, MongoDB, Socket.io, express and many more packages for the backend services. This was one of the first projects I ever worked on and had to learn how to nail down requirments with the client and communicate why or why not certain features should be done a certain way or not included to avoid letting the scope of the project get too large.
        """,
        bullets=[
            "Developed usable functionality in React Native, incorporating user feedback to enhance user experience continually.",
            "Engineered a robust multi-tiered architecture using Node.js, and MongoDB, and integrated Stripe's payment gateway for seamless transactions.",
        ],
    )


def project_flip_gpt():
    return Project(
        "FlipGPT",
        desc="Led a team in a 24-hour hackathon to create an innovative AI-powered study tool, resembling Quizlet, supporting students' academic habits. Despite challenging conditions we successfully integrated ChatGPT, designed and developed a holistic RIT-themed UI, and overcame time constraints, resulting in a valuable and prize-winning tool.",
        full_desc="""
            This was a project put together by myself and three other developers in a 24 hour time period. For an event held by RIT that offered students a chance to build any application that they wanted. My team decided to build an academic study tool, one that I even used to help pass a few exams later in the year, similar to quizlet but powered with AI, ChatGPT to be specific. FlipGPT is a project that creates flashcards around a given subject to help students study and retain more information. With a stunning UX, also themed to match RIT's colors and 'brick like' style and designed in Figma, FlipGPT made studying far easier for all users. At the end of the 24 hour period we presented our project and won one of the awards in the event for the UI design. The application was created with a custome Node.js API, to communicate with ChatGPT, and React with Typescript, to create reusable components and a performant website for users.
        """,
        bullets=[
            "Leveraged ChatGPT via a custom Node.js API for dynamic content generation.",
            "Crafted an aesthetically pleasing RIT-themed UI with highly interactive components using React in Typescript.",
        ],
    )


def project_falconer():
    return Project(
        "Falconer",
        desc="Contributed to the development of an e-services platform showcasing the efficiency of an agile development environment. The project, centered around Falconry, involved coordinating tasks through Slack and Trello.",
        full_desc="""
            Falconer is a project created for a intro to web development class, the focus of the project based class was to create a e-commerce store, using a new language, framework and working practice. The project was created with Angular and Java Spring Boot to create a website that users could sponsor Falcons and keep tabs on how they are being treated. While giving administration control over the site. As a team we learned to use an Agile methodology for the first time and found ourselves in a good groove working well together to complete the project on time over the course of 4 sprints. We used the applications Trello and Slack to help keep track of tasks that needed to be completed and to streamline communication.
        """,
        bullets=[
            "Utilized Java with SpringBoot for data persistence and an Angular application for the user interface."
        ],
    )


def project_comix():
    return Project(
        "COMIX",
        desc="Challenged to showcase proficiency in software design patterns, our team developed a CLI library system incorporating seven distinct patterns. Leveraged advanced patterns including Mediator, Factory, and Command to enhance the CLI functionality and user experience.",
        full_desc="""
            COMIX is a project made for a class to demonstrate our understanding and ability to take advantage of common sub-system design patterns and practices within software archetecture. The project required us to create a library system where users could access and modify different data points of a book,  create their own collections and sort the listings in many different ways. We chose to create a CLI in Java and hold our data in an SQL database so that we could best suit our requirments in our given timeframe and we leveraged many patterns to create a easy user experience. Some of the patterns that we used in the development were the Mediator, Factory, Strategy, Command, Adapter and a few other patterns. Our team completed this project successfully by adopting an Agile Scrum practice to help us manage our tasks and bugs using Trello to keep track of our progress and Slack to streamline our communications.
        """,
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
