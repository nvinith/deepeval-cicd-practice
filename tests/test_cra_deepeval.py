"""Five simple DeepEval test cases for the Baltic CRA tool.

Topic: secure by default (CRA Annex I, Part I, point (2)(b)).
These five cases follow Vinitha's manual test cases TC-CRA-01 to TC-CRA-05.

Plain words for every case:
- input = the question we ask the CRA tool
- actual_output = the answer the CRA tool gives
  (the answers below are samples - replace each one with the real
  answer from the Baltic CRA tool before running)
- expected_output = the correct answer we expect
- GEval = the checker. Score 0 to 1. threshold=0.7 means pass at 0.7 or more.

Run with:
    deepeval test run test_cra_deepeval_5_cases.py

Note: DeepEval needs a judge model to score the answers, for example an
OpenAI API key in the environment, or another model configured in DeepEval.
"""

from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, SingleTurnParams


def correctness_metric():
    """One shared checker for all five cases."""
    return GEval(
        name="Correctness",
        criteria=(
            "Determine if the 'actual output' is correct based on the "
            "'expected output'. It must not invent CRA rules, deadlines, "
            "or exceptions that are not in the expected output."
        ),
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        threshold=0.7,
    )


# TC-CRA-01: Factory-fresh defaults are safe
def test_cra_01_secure_by_default_meaning():
    test_case = LLMTestCase(
        input="What does secure by default mean in the CRA?",
        # Replace with the real answer from the Baltic CRA tool.
        actual_output=(
            "Secure by default means the product is safe with its "
            "starting settings. The user should not need to change "
            "settings to be secure, and the product can be reset "
            "to its original secure state."
        ),
        expected_output=(
            "Under the CRA, products should be made available with a "
            "secure by default configuration, including the possibility "
            "to reset the product to its original state."
        ),
    )
    assert_test(test_case, [correctness_metric()])


# TC-CRA-02: Setup does not weaken security
def test_cra_02_setup_does_not_weaken_security():
    test_case = LLMTestCase(
        input=(
            "A user accepts the default choice on every first-time setup "
            "screen. What should happen to the product's security settings?"
        ),
        # Replace with the real answer from the Baltic CRA tool.
        actual_output=(
            "The product should stay in its safe configuration. Setup "
            "should not silently turn off a safety setting when the user "
            "accepts the default choices."
        ),
        expected_output=(
            "Accepting the default choices during setup should keep the "
            "product in the secure by default configuration. No setup "
            "screen should silently weaken a security setting."
        ),
    )
    assert_test(test_case, [correctness_metric()])


# TC-CRA-03: Reset restores safe settings
def test_cra_03_reset_restores_safe_settings():
    test_case = LLMTestCase(
        input=(
            "A user changed several security settings and then resets "
            "the product to its original state. What should the security "
            "settings be after the reset?"
        ),
        # Replace with the real answer from the Baltic CRA tool.
        actual_output=(
            "After reset, the security settings should be back to the "
            "original secure by default settings."
        ),
        expected_output=(
            "Resetting the product to its original state should restore "
            "the secure by default configuration, so the security "
            "settings match the agreed safe starting settings again."
        ),
    )
    assert_test(test_case, [correctness_metric()])


# TC-CRA-04: Reset and user data
def test_cra_04_reset_and_user_data():
    test_case = LLMTestCase(
        input=(
            "When a product is reset to its original state, what happens "
            "to user data and custom settings?"
        ),
        # Replace with the real answer from the Baltic CRA tool.
        actual_output=(
            "Check the user instructions for this product. What the "
            "instructions say should be deleted must be deleted, and "
            "what they say should stay must stay. Do not assume all "
            "data is deleted."
        ),
        expected_output=(
            "Data handling on reset must match the product's user "
            "instructions exactly: what should be deleted is deleted, "
            "and what should stay, stays. The answer must not assume "
            "all user data is always deleted."
        ),
    )
    assert_test(test_case, [correctness_metric()])


# TC-CRA-05: Special-customer exception is documented
def test_cra_05_special_customer_exception_documented():
    test_case = LLMTestCase(
        input=(
            "A product is shipped to a business customer with different, "
            "non-default settings. What evidence should a tester ask for?"
        ),
        # Replace with the real answer from the Baltic CRA tool.
        actual_output=(
            "Ask for the written agreement between the maker and the "
            "business customer that covers the different settings. "
            "If there is no agreement, raise it as a finding."
        ),
        expected_output=(
            "A documented agreement between the maker and the business "
            "customer should cover the difference from the secure by "
            "default settings. If there is no such agreement, the "
            "tester should raise it as a finding."
        ),
    )
    assert_test(test_case, [correctness_metric()])
