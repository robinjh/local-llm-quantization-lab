![Local LLM Quantization Lab](docs/cover.svg)

# Local LLM Quantization Lab
Aggregate measurement report for local consumer GPUs: RTX 3080 10 GB and RTX 5080 16 GB. No model weights, binaries, prompts, answer text, third-party dataset files, endpoint or private paths are redistributed. The code here independently validates aggregate counts and generates a lightweight Markdown result table. This is a measurement archive, **not** an end-to-end reproducible model runner.

## Results
- 12 public GSM8K100 conditions (1,200 measured model responses). 5080 Muse variant T3 + 5L measured 97/100 vs T3 baseline 98/100, 795 to 172 seconds (4.62x); lineages/implementations matter and bit width alone is not isolated.
- 3080 Gemma E4B Q2 vs Q4: 71/100 to 93/100, 3,270 to 4,236 MiB observed VRAM. 3080 OmniCoder9B Q6/Q4 KV 96/100.
- Same-model concurrency in a separate synthetic workload: about 62 to 106 tokens/s at c1 to c4; p95 grew from 1.26s to 3.58s. Not a claim of system-wide energy or latency.
- 48 synthetic code-choice and 48 static bug-localization cases in a separate report. Code formatting and completion caps affect strict accuracy.
- GSM8K originated from the public [OpenAI GSM8K repository](https://github.com/openai/grade-school-math); only measurement aggregates, no copyrighted question or answer text.

## Reproduce the tables
Python 3.10+ standard library. `python validate.py` and `python summarize.py`. Exact live rerun requires independent access to the original public datasets, licensed local models and compatible runtime. Individual raw inference logs are not distributed. No synthetic quality metric should imply general LLM ability.


## Publication scope
Personal educational home-lab project, AI-assisted implementation and verification. Results are limited to the stated experiments, not production guarantees. Original implementation and approved synthetic fixtures/aggregate measurements are published; private data and third-party model weights, binaries and media are not. Dependencies and upstream sources retain their own licenses. No open-source license is granted for the original code by this portfolio publication.

**Verification:** [local checks and limits](VERIFICATION.md).
