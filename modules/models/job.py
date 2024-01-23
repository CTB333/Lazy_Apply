from dataclasses import dataclass, field
import uuid


@dataclass
class Job:
    title: str
    company: str
    location: str
    price: str
    desc: str
    easy_apply: bool
    link: str
    id: str = field(default="")

    def __post_init__(self):
        self.id = str(uuid.uuid4())

    def __str__(self) -> str:
        return f"Job Id: {self.id}\nJob Title: {self.title}\nJob Company: {self.company}\nJob Location: {self.location}\nJob Price: {self.price}\nEasy Apply: {self.easy_apply}\nJob Link:\n{self.link}\nJob Description: \n{self.desc}\n"
