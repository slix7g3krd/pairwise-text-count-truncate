import pytest
import mobile.textcount as mod

CASES = [
    ("txc_grapheme_count", (1,)),
    ("txc_codepoint_cut", (1,)),
    ("txc_paste_preclip", (1,)),
    ("txc_recount_content", (1,)),
    ("txc_ime_commit", (1,)),
    ("txc_draft_normalized", (1,)),
    ("load_textcount", (1,)),
    ("build_textcount", (1,)),
    ("render_textcount", (1,)),
    ("validate_textcount", (1,)),
    ("metrics_textcount", (1,)),
    ("audit_textcount", (1,)),
    ("fallback_textcount", (1,)),
    ("determinism_textcount", (1,)),
    ("replay_textcount", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
