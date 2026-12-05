from typing import Optional

import httpx

from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse
from pw_client.core.quiz.schema import (
    Chapter,
    Question,
    QuizDetail,
    QuizResult,
    Result,
    Section,
    SolutionDescription,
    Subject,
    SubTopic,
    Topic,
)


def _to_str(value):
    return str(value) if value is not None else None


def _build_image_url(base_url: Optional[str], key: Optional[str]) -> Optional[str]:
    if base_url and key:
        return f"{base_url}{key}"
    return None


def parse_quiz_details(response: httpx.Response) -> list[QuizDetail]:
    data = read_json(response)
    if response.status_code == 201:
        return [
            QuizDetail(
                id=test.get("exerciseId").get("_id"),
                name=test.get("exerciseId").get("name"),
                total_attempts=test.get("exerciseId").get("totalAttempts"),
                difficulty_level=test.get("exerciseId").get("difficultyLevel"),
                slug=test.get("exerciseId").get("slug"),
                status=test.get("exerciseId").get("visibleStatus"),
                student_count=test.get("exerciseId").get("studentCount"),
                student_mapping_id=test.get("testStudentMapping").get("_id"),
                student_mapping_status=test.get("testStudentMapping").get(
                    "testActivityStatus"
                ),
                student_mapping_source=test.get("testStudentMapping").get("testSource"),
                tag1=test.get("tag1"),
                tag2=test.get("tag2"),
            )
            for test in data.get("data")
        ]
    else:
        raise InvalidResponse(
            f"quiz_details: unexpected status {data.get('error').get('message')}"
        )


def parse_quiz_result(response: httpx.Response, *, test_mapping_id: str) -> QuizResult:
    data = read_json(response)
    if response.status_code == 200:
        sections_raw = data.get("data", {}).get("sections", [])
        sections = []

        for sec in sections_raw:
            sec_model = Section(
                id=sec.get("sectionId", {}).get("_id") or "unknown",
                total_questions=_to_str(sec.get("totalQuestions")),
                un_attempted_questions=_to_str(sec.get("unAttemptedQuestions")),
                correct_questions=_to_str(sec.get("correctQuestions")),
                incorrect_questions=_to_str(sec.get("inCorrectQuestions")),
                questions_review=_to_str(sec.get("questionsUnderReview")),
            )

            for sub in sec.get("subjects", []):
                sub_model = Subject(
                    id=sub.get("subjectId", {}).get("_id") or "unknown",
                    total_questions=_to_str(sub.get("totalQuestions")),
                    un_attempted_questions=_to_str(sub.get("unAttemptedQuestions")),
                    correct_questions=_to_str(sub.get("correctQuestions")),
                    incorrect_questions=_to_str(sub.get("inCorrectQuestions")),
                    questions_review=_to_str(sub.get("questionsUnderReview")),
                    subject_name=sub.get("subjectId", {}).get("name"),
                )

                for ch in sub.get("chapters", []):
                    ch_model = Chapter(
                        id=ch.get("chapterId", {}).get("_id") or "unknown",
                        total_questions=_to_str(ch.get("totalQuestions")),
                        un_attempted_questions=_to_str(ch.get("unAttemptedQuestions")),
                        correct_questions=_to_str(ch.get("correctQuestions")),
                        incorrect_questions=_to_str(ch.get("inCorrectQuestions")),
                        questions_review=_to_str(ch.get("questionsUnderReview")),
                        chapter_name=ch.get("chapterId", {}).get("name"),
                        chapter_id=ch.get("chapterId", {}).get("_id") or "unknown",
                    )

                    for top in ch.get("topics", []):
                        top_model = Topic(
                            id=top.get("topicId", {}).get("_id") or "unknown",
                            total_questions=_to_str(top.get("totalQuestions")),
                            un_attempted_questions=_to_str(
                                top.get("unAttemptedQuestions")
                            ),
                            correct_questions=_to_str(top.get("correctQuestions")),
                            incorrect_questions=_to_str(top.get("inCorrectQuestions")),
                            questions_review=_to_str(top.get("questionsUnderReview")),
                            topic_name=top.get("topicId", {}).get("name"),
                        )

                        for st in top.get("subTopics", []):
                            st_model = SubTopic(
                                id=st.get("subTopicId", {}).get("_id") or "unknown",
                                total_questions=_to_str(st.get("totalQuestions")),
                                un_attempted_questions=_to_str(
                                    st.get("unAttemptedQuestions")
                                ),
                                correct_questions=_to_str(st.get("correctQuestions")),
                                incorrect_questions=_to_str(
                                    st.get("inCorrectQuestions")
                                ),
                                questions_review=_to_str(
                                    st.get("questionsUnderReview")
                                ),
                                subtopic_name=st.get("subTopicId", {}).get("name"),
                            )
                            top_model.sub_topics.append(st_model)

                        ch_model.topics.append(top_model)

                    sub_model.chapters.append(ch_model)

                sec_model.subjects.append(sub_model)

            sections.append(sec_model)

        questions_raw = data.get("data", {}).get("questions", [])
        questions = []

        for q in questions_raw:
            q_data = q.get("question", {})
            your_result_data = q.get("yourResult", {})

            image_ids = q_data.get("imageIds", {})
            en_image = image_ids.get("en", {}) if isinstance(image_ids, dict) else {}

            sol_desc_list = []
            for sol_desc in q_data.get("solutionDescription", []):
                sol_img_ids = sol_desc.get("imageIds", {})
                sol_en = (
                    sol_img_ids.get("en", {}) if isinstance(sol_img_ids, dict) else {}
                )
                sol_desc_model = SolutionDescription(
                    sol_image_name=_to_str(sol_en.get("name")),
                    sol_image_url=_build_image_url(
                        sol_en.get("baseUrl"), sol_en.get("key")
                    ),
                )
                sol_desc_list.append(sol_desc_model)

            options = {
                opt.get("_id"): opt.get("texts", {}).get("en")
                for opt in q_data.get("options", [])
                if opt.get("_id")
            }

            solutions = q_data.get("solutions", [])

            your_result_model = Result(
                is_under_review=_to_str(your_result_data.get("isUnderReview")),
                status=_to_str(your_result_data.get("status")),
                marked_solutions=your_result_data.get("markedSolutions", []),
                marked_solution_text=_to_str(
                    your_result_data.get("markedSolutionText")
                ),
                score=_to_str(your_result_data.get("score")),
                score_str=_to_str(your_result_data.get("scoreStr")),
                time_taken=_to_str(your_result_data.get("timeTaken")),
            )

            question_model = Question(
                id=q_data.get("_id") or "unknown",
                q_type=_to_str(q_data.get("type")),
                q_number=_to_str(q_data.get("questionNumber")),
                pos_marks=_to_str(q_data.get("positiveMarks")),
                neg_marks=_to_str(q_data.get("negativeMarks")),
                image_name=_to_str(en_image.get("name")),
                image_url=_build_image_url(
                    en_image.get("baseUrl"), en_image.get("key")
                ),
                options=options,
                diff_level=_to_str(q_data.get("difficultyLevel")),
                topic_name=_to_str(q_data.get("topicId", {}).get("name")),
                section_id=_to_str(q_data.get("sectionId")),
                subject_id=_to_str(q_data.get("subjectId")),
                chapter_id=_to_str(q_data.get("chapterId")),
                subtopic_id=_to_str(q_data.get("subTopicId")),
                solutions=solutions,
                solution_description=sol_desc_list,
                your_result=your_result_model,
            )
            questions.append(question_model)

        return QuizResult(id=test_mapping_id, sections=sections, questions=questions)
    else:
        raise InvalidResponse(
            f"quiz_result: unexpected status {data.get('error').get('message')}"
        )
