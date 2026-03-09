
---

## Content Generation — Anti-Patterns

- DON'T process videos entirely in memory. DO use subprocess calls to FFmpeg/yt-dlp.
- DON'T re-encode when you only need to cut. DO use FFmpeg stream-copy (`-c copy`).
- DON'T call LLM for every pipeline step. DO use LLM only where judgment is needed.
- DON'T build custom transcription. DO use Supadata or Whisper API.
- DON'T store assets with UUIDs. DO use descriptive naming: `{source_id}_{clip_index}_{start}s.mp4`.
- DON'T auto-publish without review. DO output to review queue, human approves.
- DON'T download same video twice. DO cache by video_id.
- DON'T hardcode prompts in Python. DO store as versioned files in `prompts/`.

## Content Generation — Architecture Notes

- Sequential pipeline, not agents. download -> transcribe -> detect -> cut.
- One LLM call per video. Only moment detection needs AI.
- FFmpeg is the workhorse. Never load video bytes into Python.
- Cost awareness. Track per-video cost: transcript API + LLM call.
- Disk space management. Cache management is essential on limited storage.
- Prompt versioning is critical. Version, diff, test against known-good transcripts.
