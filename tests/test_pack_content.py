from cert_pepper.ingestion.acronyms import parse_acronyms
from cert_pepper.ingestion.exam_yaml import parse_exam_yaml
from cert_pepper.ingestion.flashcards import parse_flashcards
from cert_pepper.ingestion.questions import parse_all_questions
from cert_pepper_content_secot_plus import get_content_root


def test_pack_content_exists_and_parses():
    root = get_content_root()

    assert root.exists()
    assert (root / "exam.yaml").exists()
    assert (root / "practice-questions").exists()
    assert (root / "flashcards" / "key-concepts.md").exists()
    assert (root / "acronyms.md").exists()

    exam = parse_exam_yaml(root / "exam.yaml")
    questions = parse_all_questions(root / "practice-questions")
    flashcards = parse_flashcards(root / "flashcards" / "key-concepts.md")
    acronyms = parse_acronyms(root / "acronyms.md")

    assert exam.code == "SOT-001"
    assert len(exam.domains) == 6
    assert len(questions) == 600
    assert {
        domain_number: sum(1 for q in questions if q.domain_number == domain_number)
        for domain_number in range(1, 7)
    } == {1: 100, 2: 100, 3: 100, 4: 100, 5: 100, 6: 100}
    assert len(flashcards) == 390
    assert len(acronyms) == 97


def test_question_bank_has_no_duplicate_question_tuples():
    root = get_content_root()
    questions = parse_all_questions(root / "practice-questions")

    seen: set[tuple[str, str, str, str, str, str, str]] = set()
    duplicates: list[int] = []
    for question in questions:
        key = (
            " ".join(question.stem.split()),
            " ".join(question.option_a.split()),
            " ".join(question.option_b.split()),
            " ".join(question.option_c.split()),
            " ".join(question.option_d.split()),
            question.correct_answer,
            " ".join(question.explanation.split()),
        )
        if key in seen:
            duplicates.append(question.number)
        seen.add(key)

    assert duplicates == []
