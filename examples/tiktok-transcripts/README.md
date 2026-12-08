# TikTok transcripts of whole accounts, most viewed first

Turn the newest videos of any TikTok account into a CSV of transcripts with the [TikTok Transcript Scraper](https://apify.com/fguiraud/tiktok-transcript-scraper) Actor: what each video says, its opening line (hook), caption, hashtags, views and likes. Useful to study what the best-performing videos of a creator or a competitor actually say.

![Sample output: real results from a run of the Actor](../../assets/outputs/output-tiktok-transcript-scraper.png)

```bash
python account_transcripts.py @nasa --videos 6
```

Real `tiktok_transcripts.csv` from that command (December 2026, shortened):

| author | date | views | likes | seconds | hook | transcript |
|---|---|---|---|---|---|---|
| nasa | 2026-12-04 | 1,000,000 | 19,600 | 91 | This week at NASA, spacecraft are on the | This week at NASA, spacecraft are on the move. Some are arriving, some are just passing through… |
| nasa | 2026-11-20 | 559,500 | 10,300 | 100 | Whether we're exploring the farthest regions of space or | Whether we're exploring the farthest regions of space or bringing science… |
| nasa | 2026-11-16 | 473,500 | 26,800 | 63 | | You have to be a pilot to be an astronaut. Myth. I'm a biomedical engineer… |
| nasa | 2026-11-19 | 411,500 | 8,293 | 177 | The mission is | The mission is controlled at the Caltech Jet Propulsion Laboratory… |

Of the 6 newest videos, 4 had speech and were transcribed; the 2 with music only were skipped and **not billed**. The run cost $0.067: $0.009 per video with the first minute included, plus $0.006 for each extra minute of the longer videos.

## How it works

- TikTok's own captions are used when the video has them (about 1 second per video); otherwise open-source Whisper transcribes the audio. Every video with speech gets a transcript, not only those with captions.
- Single video links work too: `python account_transcripts.py https://www.tiktok.com/@nasa/video/7715524278552235278`.
- **Monitor accounts**: set `"onlyNewVideos": True` in the script and schedule it (Apify Console → Schedules, or cron). Each run returns only the videos posted since the last one, and nothing is billed twice.
- **Hashtags and searches**: run any TikTok hashtag or search scraper first, then pass its dataset to the Actor with `datasetId`. The video link in each row is transcribed, whatever the field is called.

## Use cases

- **Hooks and scripts**: the opening lines of a creator's most viewed videos.
- **Competitor research**: a searchable log of what brands say in their videos.
- **Repurposing**: turn your own TikToks into captions, posts and newsletters.
- **AI pipelines**: clean text for ChatGPT, Claude or a vector database.

Full field reference: [`sample-output.json`](sample-output.json) (real items from the same run) and the [Actor page](https://apify.com/fguiraud/tiktok-transcript-scraper). The same engine handles [Instagram Reels](https://apify.com/fguiraud/instagram-reels-transcript-scraper) and [Facebook videos and Reels](https://apify.com/fguiraud/facebook-video-transcript-scraper).
