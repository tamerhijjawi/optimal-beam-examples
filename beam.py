"""Compare the same 20 ft beam with two steel sections. Python 3.9+."""
import json
import math
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://mcp.optimalbeam.com/api/v1/"
SPAN_FT, LOAD_KIP_FT = 20, 1
SHAPES = [{"library": "aisc-v16", "slug": slug} for slug in ("w12x26", "w12x30")]
BEAM = {
    "units": "imperial", "length": SPAN_FT, "selfWeight": "excluded",
    "supports": [{"type": "pinned", "position": 0}, {"type": "roller", "position": SPAN_FT}],
    "distributedLoads": [{"start": 0, "end": SPAN_FT,
                          "startLoad": LOAD_KIP_FT, "endLoad": LOAD_KIP_FT}],
    "sections": [{"start": 0, "end": SPAN_FT, "elasticModulus": 29000, "steelSection": SHAPES[0]}],
}


def call(operation, body):
    request = Request(API + operation, data=json.dumps(body).encode(),
                      headers={"Content-Type": "application/json", "Accept": "application/json",
                               "User-Agent": "OptimalBeam-PublicExample/1.0"})
    with urlopen(request, timeout=45) as response:
        return json.load(response)


def check_response(result):
    reactions = sorted((r for r in result["reactions"] if r["kind"] == "force"),
                       key=lambda r: r["position"])
    moment = result["diagrams"]["moment"]
    peak = moment["maximumAbsolute"]
    expected_reaction = -LOAD_KIP_FT * SPAN_FT / 2  # positive points down
    expected_moment = LOAD_KIP_FT * SPAN_FT**2 / 8
    if len(reactions) != 2 or any(
        r["unit"] != "kip" or not math.isclose(r["value"], expected_reaction, abs_tol=1e-5)
        for r in reactions
    ):
        raise ValueError("Reactions differ from the simply supported solution.")
    if (moment["unit"] != "kip·ft" or result["units"]["position"] != "ft"
            or not math.isclose(peak["value"], expected_moment, abs_tol=1e-4)
            or not math.isclose(peak["position"], SPAN_FT / 2, abs_tol=1e-4)):
        raise ValueError("Check the peak bending moment, location and units.")
    print(f"Each support: {-expected_reaction:g} kip upward")
    print(f"Peak moment: {peak['value']:g} {moment['unit']} at {peak['position']:g} ft")


def main():
    print("Elastic analysis. Uniform load, self-weight excluded.")
    check_response(call("analyze_beam", BEAM))
    comparison = call("compare_steel_sections", {"model": BEAM, "candidates": SHAPES})
    for row in comparison["candidates"]:
        delta = row["metrics"]["deflection"]
        print(f"{row['id']} | deflection magnitude {abs(delta):.3f} {comparison['units']['deflection']}")
    print("Deflection alone does not establish member capacity.")


if __name__ == "__main__":
    try:
        main()
    except HTTPError as exc:
        message = " Check the usage limits before retrying." if exc.code == 429 else ""
        sys.exit(f"Optimal Beam returned HTTP {exc.code}.{message}")
    except (URLError, TimeoutError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Unable to verify this example: {exc}")
