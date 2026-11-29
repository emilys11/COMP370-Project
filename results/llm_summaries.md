# LLM Topic Summaries

## Generation details

- Provider: OpenAI
- Model: GPT-6.2
- Interface: ChatGPT
- Input source: `results/annotated_with_engagement.csv` (the original `text` and manually assigned `topic` columns; 501 posts)
- Method: All original post texts were read by category, using the same approved prompt template for each of the eight categories in one ChatGPT session. Engagement metrics and TF-IDF scores were not used as summary inputs. No links were followed, no external information was retrieved, and no topic labels were changed.
- Output: One 40–60-word representative summary per topic. These are LLM-generated descriptions, not independently verified sentiment measurements or factual verification of claims in the posts.

## Exact approved prompt template

```text
Below are social media posts manually assigned to
the topic "[TOPIC]" in a study of three movie releases.

Produce a representative summary of the content
of these posts in 40–60 words.

Describe recurring subjects and perspectives.
Include contrasting viewpoints where present.

Use only the supplied posts. Do not introduce
external information, infer unsupported conclusions,
or reclassify any posts.

Posts:
[POSTS]
```

`[TOPIC]` denotes the existing category name; `[POSTS]` denotes all original post texts assigned to that category in the source CSV. The template was approved by the user and applied within a single conversation, not through eight separately logged API calls.

## 1. Adaptation (96 posts)

Posts question the necessity of Disney’s live-action Moana, often criticizing its timing, similarity to the original, and perceived commercial motivations, although some appreciate its changes. Discussions of The Odyssey debate Nolan’s faithfulness to Homer and his modern reinterpretation of the epic. Spider-Man discussions focus on comic-book differences and franchise continuity.

## 2. Box office (43 posts)

Posts discuss opening-weekend earnings, production budgets, box office records, and commercial expectations. Spider-Man and The Odyssey receive attention for reported financial successes, while Moana’s reported underperformance prompts discussions about remake fatigue, production costs, release timing, and Disney’s future strategy. Comparisons with previous blockbusters and remakes provide additional context.

## 3. Cast (36 posts)

Discussions focus on casting choices, performances, supporting characters, and cameos. Tom Holland receives praise for his portrayal of Spider-Man, alongside Sadie Sink and Jon Bernthal. The Odyssey’s ensemble attracts appreciation and debate over representation. Moana prompts contrasting reactions, with praise for Catherine Laga’aia and criticism of Dwayne Johnson’s performance.

## 4. Not about the film (36 posts)

These posts use movie titles or associated figures in discussions extending beyond the films themselves. Content includes gaming streams, comic-book events, podcast promotion, jokes, unrelated films, personal conversations, and social commentary. Some mention filmmaking or audience reactions incidentally while primarily focusing on other entertainment, activities, or broader subjects.

## 5. Release and promotion (62 posts)

Posts express anticipation, announce cinema visits, and share promotional material, interviews, press coverage, and behind-the-scenes content. Spider-Man and The Odyssey generate excitement among fans, while Moana attracts both enthusiastic and skeptical prospective viewers. Discussions also cover screening formats, merchandise, commercial partnerships, release competition, and production-related news.

## 6. Story and craft (90 posts)

Discussions examine narrative structure, characterization, themes, cinematography, music, dialogue, and visual effects. The Odyssey draws praise for spectacle and storytelling alongside criticism of sound mixing and dialogue. Spider-Man prompts discussion of emotional depth, action, and character development, while Moana generates reactions to its music, CGI, costumes, and visual presentation.

## 7. Verdict (116 posts)

Posts provide ratings, recommendations, short reviews, and comparisons with previous films. Spider-Man receives frequent praise for its emotional impact and place within the franchise. The Odyssey attracts enthusiastic reviews alongside more reserved assessments of Nolan’s work. Moana receives substantial criticism, although some viewers defend its entertainment value and family appeal.

## 8. Viewing experience (22 posts)

Posts document movie attendance and cinema experiences through viewing logs, screening details, and personal anecdotes. Discussions include IMAX and 70mm screenings, projection problems, advertisements, audience behavior, family outings, and theater attendance. Some celebrate immersive or shared viewing experiences, while others criticize technical difficulties or uncomfortable cinema environments.
