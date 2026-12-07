import pytest
import desktop.winround as mod

CASES = [
    ("wrs_device_pixel", (1,)),
    ("wrs_safe_inset", (1,)),
    ("wrs_theme_shadow", (1,)),
    ("wrs_maximize_off", (1,)),
    ("wrs_supersample", (1,)),
    ("wrs_dpi_recalc", (1,)),
    ("load_winround", (1,)),
    ("build_winround", (1,)),
    ("render_winround", (1,)),
    ("validate_winround", (1,)),
    ("metrics_winround", (1,)),
    ("audit_winround", (1,)),
    ("fallback_winround", (1,)),
    ("determinism_winround", (1,)),
    ("replay_winround", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
