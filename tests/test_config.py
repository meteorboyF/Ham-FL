from hamfl.config import load_config


def test_load_config():
    cfg = load_config("configs/default.yaml")
    assert cfg.scheduler.alpha > 0
    assert cfg.raw["project"] == "HAM-FL"
