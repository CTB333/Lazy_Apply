from dataclasses import dataclass


@dataclass
class Job:
    title: str
    company: str
    location: str
    price: str
    desc: str
    easy_apply: bool
    link: str

    def __str__(self) -> str:
        return f"Job Title: {self.title}\nJob Company: {self.company}\nJob Location: {self.location}\nJob Price: {self.price}\nEasy Apply: {self.easy_apply}\nJob Description: \n{self.desc}\nJob Link:\n{self.link}"
