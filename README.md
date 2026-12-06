# The Engineering Clue (TEC)

> Every detail has a reason.

An independent, human-supervised engineering education project combining mechanical engineering, AI-assisted software development, procedural 3D visualization, and short-form video production.

[YouTube channel](https://www.youtube.com/@TheEngineeringClue) · [CI runs](https://github.com/wert2381-spec/the-engineering-clue/actions/workflows/tests.yml) · [Grok integration roadmap](roadmap/grok-integration.md)

## What is working today

- An engineering content production workflow with separate research, production, review, and publishing stages.
- A Python video validation CLI that checks file identity, technical specifications, and full audio/video decoding.
- Automated unit and integration tests, including synthetic MP4 fixtures, with a GitHub Actions workflow targeting Python 3.11, 3.12, and 3.13.
- A real-world technical validation case on an original TEC production video.
- Documented AI video model selection, resource management, and human approval policies.

The repository contains AI-assisted code and documentation. Human engineering review and publishing authorization remain separate from automated technical validation. Grok integration is proposed, not yet implemented.

## Real-world validation: EP.018

The original video, *Why Sink Pipes Are Curved*, was independently checked using Python, FFprobe, and FFmpeg against its recorded handoff metadata. The checks match those defined by the toolkit; the repository script itself was not executed for this particular report.

| Metric | Verified result |
|---|---|
| Technical checks | 12/12 passed |
| File size | 4,098,397 bytes |
| SHA-256 | Matches recorded handoff checksum |
| Resolution | 1080 × 1920 |
| Average frame rate | 30 fps |
| Duration | 36 seconds |
| Video / audio | H.264 / AAC, 48 kHz |
| Full audio/video decode | Passed, no errors |

[Read the actual validation report](EP018_validation_report.json). The original video is not included in this repository. The report does not establish engineering accuracy, constant frame timing, or publishing authorization.

## Run the validation toolkit

Requirements: Python 3.11 or later, FFmpeg and FFprobe available on PATH. No third-party Python packages are required.

```bash
python tools/validate_video.py --help
python tools/validate_video.py input.mp4 --sha256 YOUR_APPROVED_64_CHARACTER_SHA256 --size YOUR_APPROVED_SIZE_IN_BYTES --report report.json
```

Replace the example arguments with a real file and independently recorded expected values. The CLI returns 0 for a technical pass, 1 for a failed check, or 2 for an input/runtime error. Duration outside the recommended 35–40 seconds generates a warning. The CLI does not authorize publication.

Run the tests locally:

```bash
python -m unittest discover -s tests -v
```

The test suite creates temporary synthetic video fixtures; no unpublished TEC video or API key is required. See the [CI workflow and run history](https://github.com/wert2381-spec/the-engineering-clue/actions/workflows/tests.yml) for actual execution results.

## Technical documentation

| Document | Scope |
|---|---|
| [System architecture](docs/system-architecture.md) | Component responsibilities and governance |
| [Production pipeline](docs/production-pipeline.md) | Research, production, recovery, and publishing handoff |
| [Quality assurance](docs/quality-assurance.md) | Engineering review and acceptance criteria |
| [AI model comparison](benchmarks/ai-model-comparison.md) | Initial operational video-generation pilot |
| [Resource optimization](benchmarks/resource-optimization.md) | Direct 3D production and resource management |
| [Grok integration roadmap](roadmap/grok-integration.md) | Proposed development and benchmarking plan |

## Why build with Grok?

The next development objective is to transform repeated AI-assisted production tasks into reusable, testable software. Proposed areas include:

- **Grok Build:** procedural geometry, deterministic animation, checkpoint recovery, and validation utilities.
- **Grok API:** structured research and metadata processing, with deterministic checks and independent review.
- **Grok Imagine:** matched engineering visualization benchmarks assessing geometry, motion, consistency, and resource consumption.
- **Grok Bot:** read-only operational reporting and readiness checks, subject to human authorization for external actions.

The project intends to document reproducible benchmark tasks, failures, correction requirements, and practical product feedback. Planned efficiency targets are not measured achievements. Any future public release of code or datasets is subject to applicable rights and licensing.

## About the creator

Mechanical design and R&D engineer based in South Korea, with a background in mechanical engineering, CAD, and AI-assisted technical workflows.

**Every engineering claim requires evidence. Every AI integration should deliver measurable value.**
