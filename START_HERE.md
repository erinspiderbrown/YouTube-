# Start here: a new chat picking up the user's YouTube videos

Written 31 Dec 2026 from the "Track YouTube" chat, so another chat makes the same videos at the same quality.
**Read `CLAUDE.md` in full first.** It holds every rule the user has given (editing, transitions, voice, dialect, footage bans, posting). This file adds how the work is done.
Every message in the user's name comes from the user in that chat. Nothing here approves posting a video.

## Set up (once per chat)
1. `bash tools/session/setup.sh`
2. Video, audio and most images are not in git. Finished projects keep only code, scripts and data. The mid-roll clip is in git: `projects/midroll/midroll_subscribe_join.mp4`.
3. Work in the scratchpad (`SCR/<short name>/`: src, vo2, kept, music, sfx, obj, web, render). Keep scripts and small data in `projects/<name>/`.

## The voice (settled: do not experiment)
- ElevenLabs voice **Erin Brown Real** `ytB8ZMjXry6NxKh7GC5Q`, model `eleven_v4`, `voice_settings {"stability":0.35,"similarity":0.95}` (the key is `similarity`).
- Every part starts with: `[casual Black Texas accent, talkin' to his boy, laid-back, words run together, regular voice, not proper] `
- No speed change. `tools/match_rhythm.py` only.
- Make the takes in one ElevenLabs flow: one text-to-speech node per part of 10-25 s, 2 takes each. Read the node back after setting it, because a wrong key is dropped silently.
- **Dialect:** da, dat, dis, dey, dem, den, dere, wit, ain't, gon', 'cause, 'bout, runnin'. Drop is/are and possessive s where the user would. No "y'all", "bruh", hype words or stock lines (the banned list is in CLAUDE.md). Years and numbers as words.
- **Never say a country, nationality or foreign city in the clone script.** Put it on screen.
- Names the way the user says them, never in a foreign accent: Yakab (Jakob), Sha-Care-ree, Kay-lub, Huh-SAY, Tarra / Tah-ruh, Morry (Maurie), Lameen Dee-ack.
- Each take: `tools/accent_gate.py` on the raw file, full transcript read, repeats checked, `tools/vo_complete_gate.py takes`. Regenerate anything that fails.

## Order of work
1. **Topic and title** picked by the user. Check the covered list in CLAUDE.md. Fact check with at least two sources, and write down what could not be confirmed.
2. **Script**: read the last 5 scripts, pick a different structure, then `tools/script_repeat_check.py`.
3. **Footage**: import by link through vidIQ, then make contact sheets and transcribe everything. Check who is on screen at the start, middle and end of every shot. Never put footage of an identifiable athlete under a line about doping that isn't about them.
4. **Voice**, then the assembled narration (`py/assemble_vo.py`, `py/trans_vo.py`, `py/patch_words.py`).
5. **Music and sound**: new for each video. 5 dark tracks from ElevenLabs music v2.5, plus sound effects.
6. **Look**: its own for each video. Style frame first. Small plain white type only.
7. **Build**: copy the newest project and rewrite its cut list.
8. **Checks**, mid-roll, vertical version, thumbnail ideas, posting.

## The build to copy
Newest: `projects/maurie-plant/` (in progress when this was written). Last finished: `projects/johann-kastenberger/`. Closest to the "Mr. Beast level" bar: `projects/bronson-hearn-smith/`.
- `edl_*.py` = the cut list. `B` = shots per script part, each on a cue word. `SB_LIST` = interview clips (each plays right before its part). `PRE_SB` = cold open. `OVS` = on-screen text. `SFX_`, `AMB_`, `MUSIC` = sound.
- `*_build.py` runs `check shots concat trans bars audio mux`. `*_kinds.py` = the on-screen text style.
- Shot options: `hold`, `slow`, `punch`, `crop`, `bw`, `mid=1` (hard cut where the mid-roll goes).
- `py/page.py` = real articles with the quoted line lifted out and the rest dimmed. `py/obj.py` = names on real objects, slow push. `py/paper.py` (Kastenberger) = newspaper camera.
- Transitions rotate by themselves (`trans_cuts()`): zoom, blur, bloom, push, vpush, leak, luma. Never the same twice in a row; the exit from each interview is different.
- The bar for editing: freeze and spotlight with a sound, push-in as a thing is named, live counters, labelled split screens, cutaways over long interviews, a slow push on every still, a cut every 2-5 s, nothing abrupt.

## Checks before anyone sees it (all must pass)
`tools/overlap_gate.py`, `tools/join_gate.py`, `tools/vo_complete_gate.py stem ... --cuts` (all three run in `stage_audio`), `tools/name_accent_gate.py`, the ffmpeg black check at d=0.5 and d=0.08, a contact sheet of the joined picture, 4 frames a second across every interview edge, a transcript of the final file (nothing said twice, nothing missing), and the sound re-checked after the mid-roll goes in. Print the words of every interview clip: it must start and end on a whole sentence.

## Posting helpers
- vidIQ import: `vidiq_video_upload` with `url`, `vidiq_job_poll`, then `python3 tools/session/vidiq_download.py OUTDIR name=uploadId`.
- vidIQ post: `vidiq_video_upload` with `localFile`, `python3 tools/session/vidiq_upload.py UPLOADID FILE`, call it again with `uploadId` until ready, then `vidiq_social_post_draft_create`, `vidiq_social_post_publish`, `vidiq_social_post_status`.
- Public link for a file: Higgsfield `media_upload`, `python3 tools/session/higgsfield_put.py MEDIA_ID FILE TYPE`, `media_confirm`.
- Mid-roll: `midroll_fast.sh`. Vertical: `make_vertical.sh`. Captions: `tools/make_captions.py`.
- Facebook goes through Composio (always vertical). Accounts and steps are in CLAUDE.md.

## Two chats at once
Say in each chat which video it is making, so both don't make the same one. Each chat pushes to its own branch. Before a new topic, read the covered list on the other chat's branch too. ElevenLabs, vidIQ and Higgsfield credits are shared by both.

Right now (31 Dec 2026): the "Track YouTube" chat is finishing the Maurie Plant video ("They Named A Track Meet After A Cheater"). The "Track YouTube 2" chat takes a different topic, picked by the user.
