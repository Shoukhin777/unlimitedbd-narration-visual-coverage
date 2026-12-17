# UnlimitedBD Narration Visual Coverage

Created and owned by Shoukhin.

Compare timed narration concepts against annotated shots to identify uncovered claims and prolonged visual mismatch.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "min_coverage": 0.8,
  "narration": [
    {
      "start_ms": 0,
      "end_ms": 1000,
      "concept": "router"
    }
  ],
  "shots": [
    {
      "start_ms": 0,
      "end_ms": 1000,
      "concepts": [
        "router"
      ]
    }
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Requires trusted human or external semantic annotations; no speech recognition, vision inference or verification of narration truth. Coverage is not aesthetic certification.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#VideoQuality #Storytelling #Timeline #Narration #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
