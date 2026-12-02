"""COMP 370 — Part C: validation, coverage and daily post volume."""

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import re
import math
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
RESULTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

# 1. Validate the annotated dataset
print("--- Dataset Validation ---")
df = pd.read_csv(DATA / "annotated" / "final_dataset.csv")
print(df.shape)
print(df.columns)
print(df.head())
print(df.isna().sum())
print(df["movie"].value_counts())
print(df["topic"].value_counts())
print("Duplicate IDs:", df["id"].duplicated().sum())

# 2. Read original collection and filtering statistics
with open(DATA / "filtered_data" / "filter_report.json", encoding="utf-8") as f:
    report = json.load(f)

coverage = pd.DataFrame([
    {
        "movie": movie,
        "raw_posts": stats["raw"],
        "original_filtered_posts": stats["final"],
    }
    for movie, stats in report.items()
])

# 3. Validate timestamps and count filtered posts within Days 1–10 (UTC)
release_dates = {
    "spiderman_bnd": "2026-07-31",
    "odyssey": "2026-07-17",
    "moana": "2026-07-10",
}

daily_counts = {}
print("\n--- Timestamp Validation ---")

for movie, release in release_dates.items():
    with open(DATA / "filtered_data" / f"{movie}_filtered.json", encoding="utf-8") as f:
        posts = json.load(f)["posts"]

    timestamps = pd.to_datetime(
        [p["record"]["createdAt"] for p in posts],
        utc=True,
        format="mixed",
    )
    release_date = pd.Timestamp(release, tz="UTC")
    days = (timestamps.normalize() - release_date).days + 1
    valid_days = days[(days >= 1) & (days <= 10)]

    daily_counts[movie] = (
        pd.Series(valid_days)
        .value_counts()
        .reindex(range(1, 11), fill_value=0)
        .sort_index()
    )

    print(f"\n{movie}")
    print("Earliest:", timestamps.min())
    print("Latest:", timestamps.max())
    print("Posts per day:")
    print(pd.Series(days).value_counts().sort_index())
    print("Outside window:", ((days < 1) | (days > 10)).sum())

# Export daily volumes for the strict ten-day window.
daily_volume = pd.DataFrame(daily_counts)
daily_volume.index.name = "day_since_release"
print("\n--- Daily Post Volume ---")
print(daily_volume)
daily_volume.to_csv(RESULTS / "daily_volume.csv")

# 4. Calculate coverage. Raw counts remain original collection statistics;
# filtered counts use the strict ten-day UTC window, matching the plot.
coverage["filtered_posts"] = coverage["movie"].map(daily_volume.sum())
coverage["raw_share_pct"] = (
    coverage["raw_posts"] / coverage["raw_posts"].sum() * 100
)
coverage["filtered_share_pct"] = (
    coverage["filtered_posts"] / coverage["filtered_posts"].sum() * 100
)
coverage["retention_pct"] = (
    coverage["filtered_posts"] / coverage["raw_posts"] * 100
)
coverage = coverage.round(2)

print("\n--- Corrected Movie Coverage ---")
print(coverage.to_string(index=False))
coverage.to_csv(RESULTS / "volume.csv", index=False)

# 5. Plot filtered post volumes over the first ten release days.
ax = daily_volume.rename(columns={
    "spiderman_bnd": "Spider-Man",
    "odyssey": "The Odyssey",
    "moana": "Moana",
}).plot(marker="o", figsize=(8, 5))

ax.set_xlabel("Day since release")
ax.set_ylabel("Number of filtered posts")
ax.set_title("Social Media Coverage After Release")
ax.set_xticks(range(1, 11))
ax.grid(alpha=0.2)

plt.tight_layout()
plt.savefig(FIGURES / "daily_volume.png", dpi=300)
plt.close()

print("\nSaved:")
print(RESULTS / "volume.csv")
print(RESULTS / "daily_volume.csv")
print(FIGURES / "daily_volume.png")


# Topic distribution

topic_overall = df["topic"].value_counts().to_frame("count")

topic_overall["percentage"] = (
    topic_overall["count"] / len(df) * 100
).round(2)

print("\n--- Overall Topic Distribution ---")
print(topic_overall)

topic_overall.to_csv(RESULTS / "topic_overall.csv")


# Topic counts by movie

topic_counts = pd.crosstab(df["topic"], df["movie"])

print("\n--- Topic Counts by Movie ---")
print(topic_counts)

topic_counts.to_csv(RESULTS / "topic_counts.csv")


# Topic percentages by movie

topic_percentages = (
    topic_counts.div(topic_counts.sum(axis=0), axis=1) * 100
).round(2)

print("\n--- Topic Percentages by Movie ---")
print(topic_percentages)

topic_percentages.to_csv(RESULTS / "topic_percentages.csv")

# Grouped bar chart: topic counts by movie

topic_order = topic_overall.index.tolist()
topic_counts_plot = topic_counts.loc[topic_order].rename(columns={
    "spiderman_bnd": "Spider-Man",
    "odyssey": "The Odyssey",
    "moana": "Moana"
})

topic_counts_plot = topic_counts_plot[
    ["Spider-Man", "The Odyssey", "Moana"]
]

ax = topic_counts_plot.plot(
    kind="bar",
    figsize=(10, 6)
)

ax.set_title("Topic Distribution by Movie")
ax.set_xlabel("Topic")
ax.set_ylabel("Number of annotated posts")
ax.legend(title="Movie")
plt.xticks(rotation=45, ha="right")
ax.grid(axis="y", alpha=0.2)

plt.tight_layout()
plt.savefig(FIGURES / "topic_distribution_grouped.png", dpi=300)
plt.close()

# Match annotated posts with engagement metadata

metadata = []

for movie in release_dates:
    with open(
        DATA / "filtered_data" / f"{movie}_filtered.json",
        encoding="utf-8"
    ) as f:
        posts = json.load(f)["posts"]

    for post in posts:
        metadata.append({
            "movie": movie,
            "text": post["record"]["text"],
            "likes": post["likeCount"],
            "reposts": post["repostCount"],
            "replies": post["replyCount"],
            "quotes": post["quoteCount"]
        })

metadata_df = pd.DataFrame(metadata)

engagement_df = df.merge(
    metadata_df,
    on=["movie", "text"],
    how="left",
    validate="one_to_one"
)

print("\n--- Engagement Metadata Validation ---")
print("Shape:", engagement_df.shape)
print(engagement_df.isna().sum())
print(engagement_df.head())

engagement_df.to_csv(
    RESULTS / "annotated_with_engagement.csv",
    index=False
)

# Topic engagement analysis

engagement_df["total_engagement"] = (
    engagement_df["likes"]
    + engagement_df["reposts"]
    + engagement_df["replies"]
    + engagement_df["quotes"]
)

topic_engagement = engagement_df.groupby("topic").agg(
    post_count=("id", "count"),
    total_engagement=("total_engagement", "sum"),
    mean_engagement=("total_engagement", "mean"),
    median_engagement=("total_engagement", "median"),
    max_engagement=("total_engagement", "max"),
    mean_likes=("likes", "mean"),
    mean_reposts=("reposts", "mean"),
    mean_replies=("replies", "mean"),
    mean_quotes=("quotes", "mean")
)

topic_engagement = topic_engagement.sort_values(
    "mean_engagement", ascending=False
).round(2)

print("\n--- Topic Engagement ---")
print(topic_engagement.to_string())

topic_engagement.to_csv(RESULTS / "topic_engagement.csv")

# Engagement by movie and topic

movie_topic_engagement = engagement_df.groupby(
    ["movie", "topic"]
).agg(
    post_count=("id", "count"),
    total_engagement=("total_engagement", "sum"),
    mean_engagement=("total_engagement", "mean"),
    median_engagement=("total_engagement", "median"),
    max_engagement=("total_engagement", "max")
).round(2)

print("\n--- Engagement by Movie and Topic ---")
print(movie_topic_engagement.to_string())

movie_topic_engagement.to_csv(
    RESULTS / "movie_topic_engagement.csv"
)

# Movie-level engagement analysis

movie_engagement = engagement_df.groupby("movie").agg(
    post_count=("id", "count"),
    total_engagement=("total_engagement", "sum"),
    mean_engagement=("total_engagement", "mean"),
    median_engagement=("total_engagement", "median"),
    mean_likes=("likes", "mean"),
    mean_reposts=("reposts", "mean"),
    mean_replies=("replies", "mean"),
    mean_quotes=("quotes", "mean"),
    total_likes=("likes", "sum"),
    total_reposts=("reposts", "sum"),
    total_replies=("replies", "sum"),
    total_quotes=("quotes", "sum")
).round(2)

movie_engagement = movie_engagement.rename(index={
    "spiderman_bnd": "Spider-Man",
    "odyssey": "The Odyssey",
    "moana": "Moana"
})

print("\n--- Movie Engagement ---")
print(movie_engagement.to_string())

movie_engagement.to_csv(RESULTS / "movie_engagement.csv")

# TF-IDF Analysis

def tokenize(text):
    text = text.lower()

    # Remove user mentions
    text = re.sub(r"(?<!\w)@[\w.-]+", " ", text)

    # Remove URLs
    text = re.sub(
        r"(?:https?://|www\.)\S+|"
        r"(?:[a-z0-9-]+\.)+[a-z]{2,}/\S*",
        " ",
        text
    )

    # Extract words and remove punctuation
    tokens = re.findall(r"[^\W_]+", text)

    # Remove standalone numbers
    tokens = [word for word in tokens if not word.isnumeric()]

    return tokens


# Pool all posts within each topic
topic_documents = df.groupby("topic")["text"].apply(" ".join)

# Calculate term frequencies for each topic
term_frequencies = {
    topic: Counter(tokenize(text))
    for topic, text in topic_documents.items()
}

# Number of documents (categories)
N = len(term_frequencies)

# Document frequency: number of categories containing each word
document_frequency = Counter()

for counts in term_frequencies.values():
    document_frequency.update(counts.keys())


# Calculate TF-IDF using the lecture formula
tfidf_results = []

for topic, counts in term_frequencies.items():
    scores = []

    for word, tf in counts.items():
        document_freq = document_frequency[word]
        idf = math.log2(N / document_freq)
        score = tf * idf

        scores.append({
            "topic": topic,
            "word": word,
            "tf": tf,
            "df": document_freq,
            "idf": idf,
            "tfidf": score
        })

    # Select the ten highest-scoring words
    scores.sort(key=lambda x: (-x["tfidf"], x["word"]))

    for rank, item in enumerate(scores[:10], start=1):
        item["rank"] = rank
        tfidf_results.append(item)


# Create and save results
tfidf_df = pd.DataFrame(tfidf_results)

tfidf_df = tfidf_df[
    ["topic", "rank", "word", "tf", "df", "idf", "tfidf"]
].round(4)

print("\n--- TF-IDF Analysis ---")
print("Number of category documents:", N)

for topic, group in tfidf_df.groupby("topic"):
    print(f"\n{topic}")
    print(group[["rank", "word", "tf", "df", "tfidf"]]
          .to_string(index=False))

tfidf_df.to_csv(RESULTS / "tfidf.csv", index=False)

# Figure 3: Mean and median engagement

engagement_plot = topic_engagement[
    ["mean_engagement", "median_engagement"]
].rename(columns={
    "mean_engagement": "Mean",
    "median_engagement": "Median"
}).sort_values("Mean", ascending=True)

ax = engagement_plot.plot(
    kind="barh",
    figsize=(8, 5),
    width=0.76
)

ax.set_title("Mean and Median Engagement by Topic")
ax.set_xlabel("Interactions per post")
ax.set_ylabel("")
ax.legend(loc="lower right")
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

for bars in ax.containers:
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=8)

ax.set_xlim(0, engagement_plot.to_numpy().max() * 1.16)

plt.tight_layout()
plt.savefig(
    FIGURES / "topic_engagement.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Figure 4: mean and median engagement by movie

movie_engagement_plot = movie_engagement[
    ["mean_engagement", "median_engagement"]
].rename(columns={
    "mean_engagement": "Mean",
    "median_engagement": "Median"
})

ax = movie_engagement_plot.plot(
    kind="bar",
    figsize=(8, 5)
)

ax.set_title("Mean and Median Engagement per Post by Movie")
ax.set_xlabel("Movie")
ax.set_ylabel("Interactions per post")
ax.legend()
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

for bars in ax.containers:
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=8)

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(FIGURES / "movie_engagement.png", dpi=300, bbox_inches="tight")
plt.close()

# Figure 5: mean interaction type per post by movie

interaction_plot = movie_engagement[
    ["mean_likes", "mean_reposts", "mean_replies", "mean_quotes"]
].rename(columns={
    "mean_likes": "Likes",
    "mean_reposts": "Reposts",
    "mean_replies": "Replies",
    "mean_quotes": "Quotes"
})

ax = interaction_plot.plot(
    kind="bar",
    figsize=(9, 5)
)

ax.set_title("Mean Interaction Type per Post by Movie")
ax.set_xlabel("Movie")
ax.set_ylabel("Average interactions per post")
ax.legend(title="Interaction type")
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(FIGURES / "movie_interaction_types.png", dpi=300, bbox_inches="tight")
plt.close()