# Exam Coach configurations

- system_prompt.txt: frozen original prompt used for benchmark C; do not relabel v2 as C.
- system_prompt_live_v2.txt: separate post-benchmark prompt intervention for live practice.
- sample_questions.md: generated practice examples, not authentic past exams.
- TRANSCRIPTS.md and transcript_*.json: actual original/v2 conversations and known failures.

Run: python demo/03_exam_coach/test_coach.py
V2: python demo/03_exam_coach/test_coach_v2.py

These scripts skip existing transcript files to preserve evidence. Move old files to an explicitly named archive if collecting a new run. The scripts use Florian BM25 and Ollama; they are API tests, not Open WebUI UI tests.

V2 tested safer answer withholding and grounded correction, but partial-credit grading remains unreliable. See the transcript review before presenting. In Open WebUI create a model preset based on qwen2.5:3b, attach only the course knowledge collection and paste the chosen prompt. Never attach the answer key or benchmark outputs.

## Separate live-model test

`python demo/03_exam_coach/test_coach_dolphin.py` tests the installed dolphin-llama3:8b against the same v2 cases. Actual outputs and review: DOLPHIN_TRANSCRIPTS.md and transcript_dolphin_*.json. It responds semantically to student attempts but omits citations and fails strict partial-credit grading. This is not benchmark C and is not a proof of native WebUI behavior.
