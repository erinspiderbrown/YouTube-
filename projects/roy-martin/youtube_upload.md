# Roy Martin: YouTube upload (8 Dec 2026)

- Video: https://youtu.be/qwY8j6Ae1n4 (The Erin Brown), title "The Fastest High Schooler America Forgot", category 17, tags from upload_meta.md.
- Uploaded with Composio YOUTUBE_MULTIPART_UPLOAD_VIDEO (account youtube_orison-shawy), privacy private, because Upload-Post's free plan hit its 10-uploads-a-month limit.
- Thumbnail: the user's own (thumbnail_user.jpg), set with YOUTUBE_UPDATE_THUMBNAIL.
- Captions: captions.srt (191 cues, from make_captions_martin.py), uploaded 11:12 UTC, status serving.
- Processing: succeeded.
- Release: 6:00 AM Mountain = 2026-12-08 13:00 UTC. YouTube's own publishAt could not be set (the Composio proxy uses the other YouTube account and got 403; YOUTUBE_UPDATE_VIDEO has no publishAt field), so scheduled task trig_01HHnMtxouU8pGkJNtFpSkb4 sets the video public at 13:00 UTC and reports back.
- **Published 2026-12-08 13:00 UTC** by the scheduled task: YOUTUBE_UPDATE_VIDEO privacy public; confirmed public and processed.
- TikTok (Erin Spider Brown): vidIQ post 43952b5c (media cec044c0), vertical with tiktok_cover.jpg (from the user's thumbnail, tools/thumb_to_tiktok_cover.py) on the first 1.2 s, published 8 Dec ~15:25 UTC.
- Facebook (E.Diamondz, page 506309812910570): FACEBOOK_CREATE_VIDEO_POST with the hosted 16:9 MP4 (Higgsfield media 0b8527ff), video 1765886174503428; user's thumbnail set as preferred. Caption = TikTok caption without #5MinutePlus + YouTube link (8 Dec ~16:10 UTC).
