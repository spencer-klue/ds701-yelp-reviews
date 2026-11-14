# Dataset: Yelp Reviews

Source: the DS701 course site. Download: `https://tools4ds.github.io/ds701/data/review.json`

- Yelp reviews: 10,000 reviews of 524 businesses by 5,679 users, 2005 to 2015.
- Fields described in the brief: star rating (1 to 5), review text (median about 90 words), date, and funny, useful and cool vote counts.
- Format: one JSON record per line, 9.1 MB.
- Load with `pd.read_json(..., lines=True)`.

## Columns

| Column | Type as loaded by pandas | Description |
| --- | --- | --- |
| `votes` | `object` | funny, useful and cool vote counts |
| `user_id` | `str` | uswer ID number |
| `review_id` | `str` | review ID number|
| `stars` | `int64` | star rating (1 to 5) |
| `date` | `datetime64[us]` | date |
| `text` | `str` | review text (median about 90 words) |
| `type` | `str` | all types are labeled "review" |
| `business_id` | `str` | business ID number |
