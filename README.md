# awesome-unity

**Developer preview · MIT**

## Purpose

Calculate frame-rate-independent movement toward a target. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [Unity time and frame rate management](https://docs.unity3d.com/Manual/time-per-frame-updates.html)
- [Vector3.MoveTowards](https://docs.unity3d.com/ScriptReference/Vector3.MoveTowards.html)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This numeric exercise does not open Unity, render a scene, process collisions, use physics or validate a game build.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

