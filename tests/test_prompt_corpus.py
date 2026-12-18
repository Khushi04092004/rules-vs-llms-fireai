from project_a.prompts import PROMPTS, prompt_categories


def test_prompt_corpus_has_fifty_cases():
    assert len(PROMPTS) == 50
    assert len(set(PROMPTS)) == 50


def test_prompt_corpus_contains_hinglish_and_incomplete_inputs():
    counts = prompt_categories()
    assert counts["hinglish"] >= 5
    assert counts["incomplete"] >= 3
