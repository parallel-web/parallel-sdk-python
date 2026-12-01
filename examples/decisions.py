#!/usr/bin/env -S rye run python

from typing import Dict, Optional

from parallel import Parallel
from parallel.types.decision_state_param import DecisionStateParam
from parallel.types.decision_create_params import Questions


def main() -> None:
    website: Dict[str, Optional[DecisionStateParam]] = {
        "url": "https://example.com",
        "expected_headings": ["Example Domain"],
    }
    state: Dict[str, Optional[DecisionStateParam]] = {"website": website}
    questions: Dict[str, Questions] = {
        "page_title": {
            "type": "choice",
            "instructions": "Which title appears on the website in state?",
            "criteria": {"example_domain": "Example Domain", "other": "A different title"},
        },
        "example_domain": {
            "type": "noul",
            "instructions": "The website in state is intended for use in documentation examples.",
        },
    }
    with Parallel() as client:
        response = client.decisions.create(questions=questions, state=state)
        print(response.answers)


if __name__ == "__main__":
    main()
