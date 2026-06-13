from hamfl.utils.figures import save_placeholder_figure


def test_placeholder_figure_generation(tmp_path):
    path = save_placeholder_figure(tmp_path / "placeholder.png", "Placeholder", "plot")
    assert path.exists()
    assert path.stat().st_size > 0
