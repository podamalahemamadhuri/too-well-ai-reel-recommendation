from data import sample_reels, recommended_reels


def test_sample_reels_exist():
    assert len(sample_reels) >= 6


def test_reels_have_required_fields():
    for reel in sample_reels:
        assert "id" in reel
        assert "title" in reel
        assert "content" in reel
        assert "category" in reel


def test_hype_reel_exists():
    hype_reels = [
        reel for reel in recommended_reels
        if reel.get("is_hype") is True
    ]

    assert len(hype_reels) > 0


def test_non_hype_recommendations_exist():
    safe_reels = [
        reel for reel in recommended_reels
        if reel.get("is_hype") is False
    ]

    assert len(safe_reels) > 0