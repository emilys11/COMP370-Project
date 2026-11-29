# Part C — Analysis working notes and handover inventory

Team 17 · COMP 370 · Spider-Man: Brand New Day, The Odyssey, Moana

Status: computational outputs prepared; human interpretation, Results prose, review and GitHub submission still to be completed. This is a record of the analysis workflow, not report-ready findings or a message to teammates.

## Inputs and scope

- `data/annotated/final_dataset.csv`: 501 manually assigned labels, eight categories, 167 posts per movie; no missing cells or duplicate IDs in the validation output.
- `data/filtered_data/filter_report.json`: original raw and filtered counts.
- `data/filtered_data/*_filtered.json`: publication timestamps and engagement metadata.
- Course references: final project handout (Project 2, Final Report Details, Fine Print); Lesson 52 slides 8–13 for TF-IDF; Lesson 51 slide 10 for mean/median; `Logistics/role_breakdown.md` for team responsibilities.

## Record of methodological decisions

| Item | Adopted approach |
|---|---|
| Coverage | Report original raw counts and use filtered counts as the primary visibility measure. The equally sized annotated sample is not used to estimate overall coverage. |
| Time window | Day 1 = UTC calendar date of release; include Days 1–10. Use `record.createdAt`, not author creation time. Release dates: Moana July 10, Odyssey July 17, Spider-Man July 31, 2026. |
| Boundary correction | Two Spider-Man posts at 2026-08-10 00:00 UTC are outside the window; exclude from filtered coverage and temporal analysis. Original filtered files are unchanged. Neither post matches the 501 annotated rows. Raw counts remain as recorded in the original filter report, without an independent raw timestamp correction. |
| Topic distribution | Retain all eight human-assigned topics, including Not about the film. Overall denominator = 501; movie-specific denominator = 167. Overall percentages describe the balanced sample, not platform-wide topic prevalence. |
| Metadata join | Exact movie + post text match against filtered JSON; one-to-one merge; 501 matches, zero missing interaction fields in the output. |
| Engagement | Likes + reposts + replies + quotes, with equal weight. Compare mean and median per post, with totals, maxima and individual mean interaction counts for context. Additional breakdown by movie and topic. |
| TF-IDF | Pool all posts in each topic into one document (N = 8). Raw term count times log2(8 / number of categories containing term); no IDF smoothing or normalization. Rank within topic, descending score, alphabetical tie-break. Export ten words per topic. |
| Tokenization | Lowercase; remove URL and mention patterns; extract Unicode alphanumeric word tokens (excluding underscore); remove purely numeric tokens; keep hashtags as words, movie names and common English words. No stemming or lemmatization. Hyphens and apostrophes split tokens. |
| LLM characterization | GPT-6.2 in ChatGPT; approved 40–60-word summary prompt and eight generated summaries in `llm_summaries.md`. Review against original category texts. Not eight independently logged API calls; do not claim that they were. |
| Figures | Daily volume line chart, grouped topic counts by movie (equal sample sizes; consistent movie colors), optional mean/median engagement grouped horizontal bars. The third figure's format was suggested by AI from the already agreed metrics; report editor decides inclusion. |

## Limitations / items for human review

- Coverage is the collected and filtered Bluesky dataset, not a census of all posts or moviegoers. Query terms, dates and uneven filtering can affect comparison; see role breakdown and coordinate with Data owner.
- Raw counts and corrected filtered counts have slightly different boundary handling. The original filtered total is 7,982; strict-window total is 7,980.
- The balanced sample gives each movie equal representation. Pooled topic and engagement statistics do not directly estimate platform-wide prevalence.
- Some posts remain irrelevant despite filtering (36 of 501 assigned Not about the film). Keep these labels in the sample and acknowledge the limitation; this is not a reason to silently remove or relabel them.
- Engagement values are captured at collection time; interaction types have equal weight by design, are not unique users, and do not directly measure sentiment. Small movie-topic cells and extreme posts can affect means. Compare means with medians and inspect unusual results yourself.
- TF-IDF measures distinctiveness rather than importance. Some common-looking, rare, misspelled or split tokens may appear among the top words. Ties are resolved alphabetically, which can matter for small categories. No manual removal of selected results after seeing the rankings.
- LLM summaries need human review; they are descriptions of posts, not independently verified movie facts or measured sentiment. Review all eight for factual grounding and representativeness before including them.
- Annotation involved single human labels and ambiguous boundary cases. No formal agreement estimate was produced by this analysis. Coordinate with the codebook owner about reporting the actual annotation process.

## Output inventory

All paths relative to repository root.

| File | Contents |
|---|---|
| `src/analysis.py` | Reproducible analysis and plotting code (latest local version to be committed) |
| `results/volume.csv` | Raw, original filtered and strict-window filtered totals, shares, retention |
| `results/daily_volume.csv` | Daily filtered counts by movie |
| `results/topic_overall.csv` | Overall topic counts and percentages |
| `results/topic_counts.csv` | Topic counts by movie |
| `results/topic_percentages.csv` | Within-movie topic percentages |
| `results/annotated_with_engagement.csv` | 501 matched annotated posts with four interaction counts |
| `results/topic_engagement.csv` | Pooled engagement metrics by topic |
| `results/movie_topic_engagement.csv` | Engagement metrics by movie and topic |
| `results/tfidf.csv` | Eight sets of ten ranked words, TF, DF, IDF and score |
| `results/llm_summaries.md` | Eight generated summaries, model and prompt |
| `results/figures/daily_volume.png` | Figure 1 |
| `results/figures/topic_distribution_grouped.png` | Figure 2 |
| `results/figures/topic_engagement.png` | Optional Figure 3; regenerate locally with plotting snippet |
| `results/analysis_notes.md` | This working record |

## AI-use record (for group disclosure, not a polished disclosure section)

- ChatGPT: assistance with HTML annotation utility, CSV handling and checking its behavior; the tool itself does not perform classification.
- ChatGPT: eight required topic summaries, using the approved prompt documented in `llm_summaries.md`.
