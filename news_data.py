"""The nine verified stories drawn in this entry (29 November 2026).

Each tuple is (region tag, headline, supporting detail). The picture was
rendered from exactly these nine stories, in this order, on 29 November
2026; the Qatar GP line reports the pole result only, because the main
race runs after build time. Sources: BBC, Al Jazeera, The Hindu, USGS, RTM.
"""
from __future__ import annotations

DATE = "29 November 2026"
CONCEPT = "minimal-light"
STORIES = [
    ("QATAR GP", "Russell takes Qatar GP pole", "Antonelli beaten in qualifying; race tonight"),
    ("MYANMAR", "Airstrikes kill at least 30", "Three strikes hit homes, reports say"),
    ("TAIWAN", "Taipei mayor Chiang re-elected", "China presses 'reunification' after polls"),
    ("GAZA", "Strike kills two clinic workers", "MSF condemns the attack"),
    ("TECH", "OpenAI countersues Apple", "Anthropic denies sabotage-training claim"),
    ("AFGHANISTAN", "Blast near school kills 10 students", "110 hurt in the east; depot blast blamed"),
    ("SPAIN", "Spain votes; far right eyes first role", "Socialists seek a new term as polls tip rivals"),
    ("ISRAEL", "Netanyahu offers Eisenkot first turn as PM", "Unity-government bid to break the deadlock"),
    ("BRITAIN", "Cyberattack knocks DWP systems offline", "Pensions and benefits hit; probe under way"),
]


def validate():
    """Check the story list is complete and well formed; return it."""
    if len(STORIES) != 9:
        raise ValueError(f"expected 9 stories, found {len(STORIES)}")
    for tag, head, detail in STORIES:
        if not tag or not head or not detail:
            raise ValueError(f"incomplete story: {(tag, head, detail)}")
    return STORIES
