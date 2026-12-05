from typing import List, Optional, Dict

from pydantic import BaseModel, ConfigDict, Field


class QuizDetail(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    name: Optional[str] = Field(None)
    total_attempts: Optional[int] = Field(None)
    difficulty_level: str
    slug: Optional[str] = Field(None)
    status: Optional[str] = Field(None)
    student_count: Optional[int] = Field(None)
    student_mapping_id: Optional[str] = Field(None)
    student_mapping_status: Optional[str] = Field(None)
    student_mapping_source: Optional[str] = Field(None)
    tag1: Optional[str] = Field(None)
    tag2: Optional[str] = Field(None)


class SubTopic(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    total_questions: Optional[str] = Field(None)
    un_attempted_questions: Optional[str] = Field(None)
    correct_questions: Optional[str] = Field(None)
    incorrect_questions: Optional[str] = Field(None)
    questions_review: Optional[str] = Field(None)
    subtopic_name: Optional[str] = Field(None)


class Topic(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    total_questions: Optional[str] = Field(None)
    un_attempted_questions: Optional[str] = Field(None)
    correct_questions: Optional[str] = Field(None)
    incorrect_questions: Optional[str] = Field(None)
    questions_review: Optional[str] = Field(None)
    topic_name: Optional[str] = Field(None)
    sub_topics: List[SubTopic] = Field(default_factory=list)


class Chapter(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    total_questions: Optional[str] = Field(None)
    un_attempted_questions: Optional[str] = Field(None)
    correct_questions: Optional[str] = Field(None)
    incorrect_questions: Optional[str] = Field(None)
    questions_review: Optional[str] = Field(None)
    chapter_name: Optional[str] = Field(None)
    chapter_id: Optional[str] = Field(None)
    topics: List[Topic] = Field(default_factory=list)


class Subject(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    total_questions: Optional[str] = Field(None)
    un_attempted_questions: Optional[str] = Field(None)
    correct_questions: Optional[str] = Field(None)
    incorrect_questions: Optional[str] = Field(None)
    questions_review: Optional[str] = Field(None)
    subject_name: Optional[str] = Field(None)
    chapters: List[Chapter] = Field(default_factory=list)


class Section(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    total_questions: Optional[str] = Field(None)
    un_attempted_questions: Optional[str] = Field(None)
    correct_questions: Optional[str] = Field(None)
    incorrect_questions: Optional[str] = Field(None)
    questions_review: Optional[str] = Field(None)
    subjects: List[Subject] = Field(default_factory=list)


class SolutionDescription(BaseModel):
    model_config = ConfigDict(frozen=True)
    sol_image_name: Optional[str] = Field(None)
    sol_image_url: Optional[str] = Field(None)


class Result(BaseModel):
    model_config = ConfigDict(frozen=True)
    is_under_review: Optional[str] = Field(None)
    status: Optional[str] = Field(None)
    marked_solutions: List[str] = Field(default_factory=list)
    marked_solution_text: Optional[str] = Field(None)
    score: Optional[str] = Field(None)
    score_str: Optional[str] = Field(None)
    time_taken: Optional[str] = Field(None)


class Question(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    q_type: Optional[str] = Field(None)
    q_number: Optional[str] = Field(None)
    pos_marks: Optional[str] = Field(None)
    neg_marks: Optional[str] = Field(None)
    image_name: Optional[str] = Field(None)
    image_url: Optional[str] = Field(None)
    options: Dict[str, str] = Field(default_factory=dict)
    diff_level: Optional[str] = Field(None)
    topic_name: Optional[str] = Field(None)
    section_id: Optional[str] = Field(None)
    subject_id: Optional[str] = Field(None)
    chapter_id: Optional[str] = Field(None)
    subtopic_id: Optional[str] = Field(None)
    solutions: List[str] = Field(default_factory=list)
    solution_description: List[SolutionDescription] = Field(default_factory=list)
    your_result: Optional[Result] = Field(None)


class QuizResult(BaseModel):
    model_config = ConfigDict(frozen=True)
    id: str
    sections: List[Section] = Field(default_factory=list)
    questions: List[Question] = Field(default_factory=list)
