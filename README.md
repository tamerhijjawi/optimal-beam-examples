# Optimal Beam structural engineering examples

How much does deflection change when you replace a W12×26 with a W12×30? Run the same load case in Python, Postman or an AI assistant, then compare the results with the [Beam Calculator](https://optimalbeam.com/beam-calculator.php).

[API playground](https://optimalbeam.com/developers) · [MCP setup](https://optimalbeam.com/developers#mcp) · [Verification cases](https://optimalbeam.com/verification/)

## Explore the structural benchmarks

Run either notebook in Colab or download it for Jupyter with Python 3, NumPy and Matplotlib. Both include the plots and worked results. All calculations run offline by default.

| Notebook | Experiment | Run |
|---|---|---|
| [Beam deflection](notebooks/beam-deflection.ipynb) | Increase the span by 20% at constant load per metre. Compare shear, moment and deflection, then optionally check the solution against the REST API. | [Open in Colab](https://colab.research.google.com/github/tamerhijjawi/optimal-beam-examples/blob/main/notebooks/beam-deflection.ipynb) |
| [Pratt vs Howe](notebooks/pratt-vs-howe.ipynb) | Reverse the interior diagonals and solve for the axial forces, support reactions and displacement by virtual work. | [Open in Colab](https://colab.research.google.com/github/tamerhijjawi/optimal-beam-examples/blob/main/notebooks/pratt-vs-howe.ipynb) |

The [benchmark dataset](benchmarks/v1/) includes 16 models and 142 checks in JSON and CSV. Cite [Zenodo DOI 10.5281/zenodo.25813979](https://doi.org/10.5281/zenodo.25813979) for version 1.0.0. The benchmark data and documentation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two notebooks use [Apache 2.0](notebooks/LICENSE).

## Run the beam comparison

Download [beam.py](beam.py) and run it with Python 3.9 or newer. It uses the standard library and two free REST calculations. No API key or installation of a local solver is required.

```sh
python3 beam.py
```

The example uses a 20 ft simply supported beam with a 1 kip/ft uniform load over the full span, E = 29,000 ksi and strong-axis bending. Self-weight is excluded so the load stays the same for both shapes.

| Result | W12×26 | W12×30 |
|---|---:|---:|
| Reaction at each support | 10 kip upward | 10 kip upward |
| Peak moment at 10 ft | 50 kip·ft | 50 kip·ft |
| Midspan deflection magnitude | ≈ 0.609 in | ≈ 0.522 in |

The script checks the reactions against wL/2 and the peak moment against wL²/8. Both depend on the loads and supports for this determinate beam. Deflection also depends on the section stiffness. Compare the [W12×26](https://optimalbeam.com/steel-beam-sizes/aisc/w-shapes/w12x26/) and [W12×30](https://optimalbeam.com/steel-beam-sizes/aisc/w-shapes/w12x30/) properties or try a different span in the [Deflection Calculator](https://optimalbeam.com/beam-deflection-calculator).

## Explore all ten operations in Postman

Import the [Postman collection](https://raw.githubusercontent.com/tamerhijjawi/optimal-beam-examples/main/Optimal-Beam.postman_collection.json) by URL. Use Collection Runner in the desktop app and run the requests in order. The first analysis passes a temporary result ID to the second request within the run. A complete run uses five REST calculations.

| Folder | Try it | Review on the website |
|---|---|---|
| Beam analysis | Analyze a beam, retrieve a diagram, compare two shapes | [Beam Calculator](https://optimalbeam.com/beam-calculator.php) |
| Steel section properties | Search the catalogue, read dimensions, find alternatives and compare properties | [Steel Beam Sizes](https://optimalbeam.com/steel-beam-sizes/) |
| Preliminary steel design | Size a Canadian W beam, check a W460×60 and estimate its span limit | [Size a beam](https://optimalbeam.com/steel-beam-size-calculator) · [Check capacity](https://optimalbeam.com/load-capacity-calculator) |

The design example assumes continuous restraint. In the [member check](https://optimalbeam.com/developers#check_steel_beam), change `bracing` from `continuous` to `supports` to model restraint at the supports alone. Examine the governing check and exclusions each time. A successful HTTP request can return a failed engineering check.

## Connect an AI assistant

Use the [client instructions](https://optimalbeam.com/developers#mcp) for your assistant. For a generic Streamable HTTP client, add the following remote server without authentication.

```text
https://mcp.optimalbeam.com/agent/mcp
```

> Use Optimal Beam to compare AISC v16 W12×26 and W12×30 on a simply supported 20 ft span. Use E = 29,000 ksi and a 1 kip/ft uniform load over the entire span. Exclude self-weight. Show both midspan deflections, the support reactions and the peak moments. Explain the difference and link to the editable beams.

## Scope and privacy

Use non-confidential inputs. Keep result IDs and returned model links private. Links can contain readable inputs, and result IDs expire. The examples call a hosted service subject to [usage limits and API terms](https://optimalbeam.com/developers#api-terms).

Elastic analysis does not establish member capacity. Preliminary steel checks cover only their stated scope. Verify assumptions, combinations, restraints and excluded checks with a qualified engineer before design use.
