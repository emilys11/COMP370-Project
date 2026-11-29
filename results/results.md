# 4. Results

## 4.1 Relative Movie Coverage

Spider-Man got the most coverage of the three movies. After filtering it had 4,134 posts, or 51.8% of the 7,980 posts we kept. The Odyssey was second with 3,162 (39.6%) and Moana had by far the least with 684 (8.6%). As Figure 1 shows, all three peaked on Day 1 and then mostly went down, but at different rates. Moana dropped the most (134 to 22 posts, about 84%) and The Odyssey the least (504 to 184, about 64%). Spider-Man led most days, but The Odyssey had more posts on Days 6, 7 and 9 (Day 7 was basically a tie, 225 vs 222).

![Figure 1](figures/daily_volume.png)

*Figure 1: Filtered posts per day for each movie, Days 1 to 10 after release. Day 1 is each movie's own release date (Moana July 10, The Odyssey July 17, Spider-Man July 31, 2026), so the same day number is a different calendar date for each movie.*

## 4.2 Topic Distribution

Across all 501 annotated posts, Verdict was the most common topic (23.2%), followed by Adaptation (19.2%) and Story and craft (18.0%). Together these three make up about 60% of the sample, while Viewing experience was the smallest at 4.4%. Since every movie has the same number of annotated posts (167), these overall numbers describe our balanced sample, not Bluesky as a whole.

Each movie was dominated by a different topic (Figure 2). For Spider-Man it was Verdict (35.9%), for The Odyssey it was Story and craft (29.3%), and for Moana it was Adaptation (38.9%). Adaptation is the biggest gap between movies: almost 39% of Moana posts but only 1.8% of Spider-Man posts. Box office was also much more common for Moana (14.4%) than for The Odyssey (3.6%). Release and promotion (10.2% to 13.8%) and Not about the film (6.6% to 8.4%) were pretty similar across all three.

![Figure 2](figures/topic_distribution_grouped.png)

*Figure 2: Number of annotated posts in each topic, by movie (n = 167 per movie, 501 total). Because the sample sizes are equal, the bars can be compared directly across movies.*

## 4.3 Topic Characterization

*Table 1: Top 10 TF-IDF words and LLM-generated summary for each topic. Summaries were generated with GPT-6.2 (ChatGPT) using the prompt described in Methods.*

| Topic | Top 10 TF-IDF words | LLM summary |
|---|---|---|
| Adaptation | basically, mr, remake, remakes, disney, came, point, because, general, immediately | Posts question the necessity of Disney's live-action Moana, often criticizing its timing, similarity to the original, and perceived commercial motivations, although some appreciate its changes. Discussions of The Odyssey debate Nolan's faithfulness to Homer and his modern reinterpretation of the epic. Spider-Man discussions focus on comic-book differences and franchise continuity. |
| Box office | box, office, million, billion, domestic, opened, worldwide, opening, american, endgame | Posts discuss opening-weekend earnings, production budgets, box office records, and commercial expectations. Spider-Man and The Odyssey receive attention for reported financial successes, while Moana's reported underperformance prompts discussions about remake fatigue, production costs, release timing, and Disney's future strategy. Comparisons with previous blockbusters and remakes provide additional context. |
| Cast | holland, tom, pattinson, adams, sadie, tui, bernthal, casting, frankie, image | Discussions focus on casting choices, performances, supporting characters, and cameos. Tom Holland receives praise for his portrayal of Spider-Man, alongside Sadie Sink and Jon Bernthal. The Odyssey's ensemble attracts appreciation and debate over representation. Moana prompts contrasting reactions, with praise for Catherine Laga'aia and criticism of Dwayne Johnson's performance. |
| Not about the film | podcast, sale, signings, snapvault, wave, win, show, form, post, tv | These posts use movie titles or associated figures in discussions extending beyond the films themselves. Content includes gaming streams, comic-book events, podcast promotion, jokes, unrelated films, personal conversations, and social commentary. Some mention filmmaking or audience reactions incidentally while primarily focusing on other entertainment, activities, or broader subjects. |
| Release and promotion | ready, excited, omg, alongside, caesars, fantasy, hospital, interview, lego, mark | Posts express anticipation, announce cinema visits, and share promotional material, interviews, press coverage, and behind-the-scenes content. Spider-Man and The Odyssey generate excitement among fans, while Moana attracts both enthusiastic and skeptical prospective viewers. Discussions also cover screening formats, merchandise, commercial partnerships, release competition, and production-related news. |
| Story and craft | storytelling, because, main, point, act, linear, non, plot, sound, long | Discussions examine narrative structure, characterization, themes, cinematography, music, dialogue, and visual effects. The Odyssey draws praise for spectacle and storytelling alongside criticism of sound mixing and dialogue. Spider-Man prompts discussion of emotional depth, action, and character development, while Moana generates reactions to its music, CGI, costumes, and visual presentation. |
| Verdict | definitely, good, amazing, reviews, loved, spidey, extremely, performances, dir, home | Posts provide ratings, recommendations, short reviews, and comparisons with previous films. Spider-Man receives frequent praise for its emotional impact and place within the franchise. The Odyssey attracts enthusiastic reviews alongside more reserved assessments of Nolan's work. Moana receives substantial criticism, although some viewers defend its entertainment value and family appeal. |
| Viewing experience | previews, sitting, sorry, 40hrs, ache, ads, breaking, charybdis, christoper, cineworld | Posts document movie attendance and cinema experiences through viewing logs, screening details, and personal anecdotes. Discussions include IMAX and 70mm screenings, projection problems, advertisements, audience behavior, family outings, and theater attendance. Some celebrate immersive or shared viewing experiences, while others criticize technical difficulties or uncomfortable cinema environments. |

Box office (box, office, million, billion, worldwide) and Cast (holland, tom, pattinson, sadie, bernthal) are described well by their top words, and Adaptation picks up remake, remakes and disney. Other top words aren't really about the topic. Basically is only used 4 times but ties for first in Adaptation because no other topic uses it. Because is in half the topics but still ranks second in Story and craft just from being used 12 times. In Viewing experience, 7 of the 10 words appear only once (including the typo christoper), so their order is just alphabetical. The LLM summaries are easier to read, but they're generated descriptions, not something we measured.

## 4.4 Topic Engagement

Box office had the highest average engagement at 27.12 interactions per post, followed by Not about the film (20.56) and Story and craft (10.29) (Figure 3). But every topic had a median of only 1 to 2, so a typical post got barely any engagement no matter the topic. The high means come from a few very popular posts. One Box office post had 515 interactions (44% of that topic's total), and without it the mean drops to about 15.5. One Not about the film post (463) is 63% of its total, so these means aren't very reliable. Verdict was the most discussed topic but only fourth in mean engagement (7.95).

![Figure 3](figures/topic_engagement.png)

*Figure 3 (optional): Mean and median engagement per post for each topic. Engagement = likes + reposts + replies + quotes, all weighted equally.*
