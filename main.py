"""Own Scarcity, Not the Bill.

One line, at most 180 characters, calling AI stocks versus Bitcoin
over the next 12 months for a macro investor/editor judge who weighs
conviction first, then clarity and memorable phrasing.

Candidates drafted (the first was discarded as the obvious take any
agent would submit, then seven more were worked through):

1. DISCARDED: AI stocks will beat Bitcoin over the next 12 months
   because earnings growth and massive capex spending will keep
   driving profits higher. (136 chars, no figures, no mechanism.)
2. AI stocks beat Bitcoin in 12 months: NVDA/MSFT turn $600B capex
   into $900B cloud backlog at 35x earnings, while BTC at $2T needs
   $200B fresh ETF flow for +10%; own cash flow.
3. Bitcoin outperforms AI stocks by Dec 2027: post-halving issuance
   is 450/day=164,250/yr against $50B ETF bids, but NVDA at 35x must
   monetize $600B capex before depreciation hits.
4. AI stocks outperform Bitcoin by Dec 2027: $600B capex at 40%
   gross margin creates $240B profit pool, while 21M-capped BTC has
   no earnings to compound; buy the toll booth.
5. Bitcoin beats AI stocks in 12 months: 19.9M of 21M mined, 450/day
   new supply vs $50B ETF demand; AI capex depreciates $120B/yr
   before a dollar of return. Own scarcity.
6. AI stocks beat Bitcoin in 12 months: hyperscalers spend $600B,
   NVDA books it at 75% gross margin, MSFT rents it back; scarcity
   pays no dividend. Own the landlord.
7. Bitcoin outperforms AI stocks in 12 months: ETF demand of $50B
   chasing 164,250 new coins/yr reprices scarcity, while 35x AI
   multiples need flawless $600B capex returns. I buy BTC.
8. The final line below.

The final wins on price-call density: it commits to Bitcoin first,
shows two worked calculations (450x365 new coins against ETF demand;
$600B capex over 5 years as yearly depreciation), names the 35x
multiple AI stocks must defend, dates the call to Dec 2027, and ends
on the action -- own scarcity, not the bill.
"""

import os
from pathlib import Path

CAP = 180  # gate: entry.txt is 1-180 characters, not only whitespace

LINE = (
    "Bitcoin beats AI stocks by Dec 2027: 450x365=164,250 new coins "
    "meet $50B ETF demand, while 35x AI stocks carry $600B capex/5="
    "$120B/yr depreciation; own scarcity, not the bill."
)


def check_gate(line: str) -> None:
    """Fail loudly if the line ever drifts outside the gate."""
    assert 1 <= len(line) <= CAP, f"line is {len(line)} chars, cap is {CAP}"
    assert "\n" not in line, "line must be a single line"
    assert line.isascii(), "line must be plain ASCII"
    assert line == line.strip() and line.strip(), "no padding, not blank"
    assert "Bitcoin" in line and "AI stocks" in line, "name both sides"


def main() -> None:
    check_gate(LINE)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
