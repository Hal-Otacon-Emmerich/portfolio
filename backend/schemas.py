from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from typing import Literal

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)



class ListIDs(CamelModel):
    ids: list[str]

class Localized(CamelModel):
    ru: str
    en:str

Text = str | Localized

class StackGroup(CamelModel):
    id: str
    category: str
    lines: list[str]

class ContactLink(CamelModel):
    id: str
    label: str
    value: Text
    href: str

class Profile(CamelModel):
    name: Text
    headline: Text
    status: Text
    location: Text
    primary_stack: str
    secondary_stack: str
    about: Text
    resume_url: Localized
    contacts: list[ContactLink]
    
class Metric(CamelModel):
    id: str
    value: str
    label: Text


class TimelineEvent(CamelModel):
    date: Text
    label: Text
    current: bool | None = None


class Experience(CamelModel):
    id: str
    period: Text
    role: Text
    company: Text
    summary: Text
    pitch: Text
    facts: list[SpecRow]
    stack: list[str]
    metrics: list[Metric]
    task: Text
    done: list[Text]
    challenge: Text
    learned: Text
    timeline: list[TimelineEvent]
    recommendation_url: str | None = None
    verification: str

ExternalLinkKind = Literal['github', 'demo']

class ExternalLink (CamelModel):
    kind: ExternalLinkKind
    href: str

ProjectVariant = Literal['light', 'dark', 'draft']

class SpecRow (CamelModel):
    label: Text
    value: Text

class ProjectBase (CamelModel):
    slug: str
    code: str
    number: str
    status: Text
    variant: ProjectVariant
    title: Text
    summary: Text
    specs: list[SpecRow]
    links: list[ExternalLink]

class DiagramNode (CamelModel):
    id: str
    label: Text
    emphasis: bool | None = None

class DiagramModule (CamelModel):
    id: str
    category: Text
    name: str

class ProjectDetailFields (CamelModel):
    manualTitle: list[str]
    alias: list[str]
    drawing_title: Text
    chain: list[DiagramNode]
    modules: list[DiagramModule]
    specCode: str
    specTitle: list[str]
    spec: list[SpecRow]
    challenge: Text
    repo_url: str | None = None
    repo_label: Text

class ProjectSummary(ProjectBase):
    has_detail: bool

class ProjectRecord(ProjectBase):
    detail: ProjectDetailFields | None

class ProjectDetail(ProjectSummary, ProjectDetailFields):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class User(BaseModel):
    username: str