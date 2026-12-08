"""Transcribe the newest videos of TikTok accounts and save them to a CSV, most viewed first.

Each row has the opening line (hook), the full transcript, the caption, hashtags, views and likes,
so you can see what the best-performing videos of a creator or a competitor actually say.

Usage:
    python account_transcripts.py @nasa @natgeo           # 10 newest videos of each account
    python account_transcripts.py @nasa --videos 30
    python account_transcripts.py https://www.tiktok.com/@nasa/video/7679847738871270670   # single videos
"""
import argparse
import csv
import os

from apify_client import ApifyClient

parser = argparse.ArgumentParser()
parser.add_argument("targets", nargs="+", help="@accounts, profile links or video links")
parser.add_argument("--videos", type=int, default=10, help="newest videos per account")
parser.add_argument("--out", default="tiktok_transcripts.csv")
args = parser.parse_args()

videos = [t for t in args.targets if "/video/" in t]
accounts = [t for t in args.targets if t not in videos]

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("fguiraud/tiktok-transcript-scraper").call(run_input={
    "sources": [{"url": u} for u in videos],
    "profiles": accounts,
    "maxVideosPerProfile": args.videos,
    "onlyNewVideos": False,  # True in a scheduled run: only videos posted since the last run (never billed twice)
})

rows = []
for item in client.dataset(run.default_dataset_id).iterate_items():
    if item.get("status") != "ok":
        print("skipped:", item.get("source"), "-", item.get("error"))
        continue
    if not item.get("text"):  # music only: no speech, not billed
        continue
    v = item.get("video") or {}
    rows.append({
        "author": v.get("author"),
        "date": v.get("uploadDate"),
        "views": v.get("views"),
        "likes": v.get("likes"),
        "seconds": round(item.get("durationSeconds") or 0),
        "hook": item.get("hook"),
        "caption": v.get("caption"),
        "hashtags": " ".join("#" + h for h in v.get("hashtags") or []),
        "transcript": item.get("text"),
        "url": item.get("source"),
    })

rows.sort(key=lambda r: r["views"] or 0, reverse=True)
with open(args.out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["url"])
    writer.writeheader()
    writer.writerows(rows)
print(f"{len(rows)} transcripts saved to {args.out}")
