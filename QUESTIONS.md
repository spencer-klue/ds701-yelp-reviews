# Questions

## Q1

How well do the TF-IDF features predict at least one funny vote on a review, against the majority vote class baseline, and which terms carry the strongest predictive signal?

## Q2

Do the reviews cluster into interpretable topics, and how do those topics relate to the vote types and drift over the decade?

## Q3

Would a review have received more useful votes if it had mentioned price instead of not mentioning price?

## Causal question

**Which question is causal:** Q3: Would a review have received more useful votes if it had mentioned price instead of not mentioning price?

Unit: A single review

**Treatment:**
Whether the review mentions price: "$" sign, the word "dollar/s" present in the review, a number reflecting the price of an item, the word "cost/s", descriptive words related to pricing such as "cheap" or "expensive".

**Outcome:**
The number of useful votes received by the review

**Planned adjustments:**

- Confounders: Date, User, Stars, Business
- Mediator: Length
- Collider: funny and cool vote counts, Length

We want the total effect of mentioning price on useful votes. Using the backdoor rule from class, we adjust for the set S that blocks every backdoor path from price mention to useful votes and must not contain any descendants of price mention. We only adjust for confounders, never for mediators or colliders caused by price mention so our adjustment set is S = {user, business, star rating, date}

Our confounders are a common cause of price mention and useful votes. Each fork creates an open backdoor path, such as the path, price mention <- business -> useful votes, this path is a backdoor one so conditioning on business blocks it. 

Confounder relationships:

- User: users that write thorough reviews are more likely to mention more context about why they rated the business that star so their review will most likely contain price and other factors that impacted their experience at the business, voters will most likely find reviews with specific reasons more useful. We must also consider that users with some measure of status, carry a following of voters and will receive more votes regardless of review content.

- Business: Businesses that are known for expensive services or goods will most likely have prices discussed in the review. Popular businesses also attract more readers that will vote.

- Star rating: We are assuming star rating is decided before the review is written so a low rating leads to a complaint about the value of a good or service. Voters will also respond differently to 1 star and 5 star reviews.

- Date: Price changes over time, a business may have increased price overtime which may lead to more price mentions on later reviews and older reviews have had more time to collect more useful votes.

Star Rating is also a collider on price mention <- business -> star rating <- user -> useful votes so conditioning on it opens that collider but the path will stay blocked because business and user are also in the adjustment set so they are adjusted for which blocks the backdoor path.

A path is blocked if at least one node in the middle of it is blocked, so adjusting for a collider is safe as long as another adjusted node still blocks its path. Length and funny/cool votes are different because price mention causes them, so they are descendants of the treatment and the backdoor rule says we never adjust for those.


Non-Adjustable nodes:

- Review length: This is a mediator on the chain price mention -> length -> useful votes so adjusting for it will block that effect that we want to measure. It is a mediator because price mention will increase the length of a review and a longer review might produce a useful vote. It is also a collider on the path price mention -> length <- user -> useful votes, that path is neither causal or backdoor and is blocked by default, adjusting for length would open it so we leave it untouched.

- Funny and cool votes: This is a descendant of price mention. The descendants of the treatment are its results, not its causes so adjusting for them does not remove confounding. It either blocks a part of the effect we want or opens a fake path through the collider. The backdoor rule says S must contain no descendants of X. It sits on the path price mention -> funny/cool <- user -> useful votes, so conditioning on it will open that path. 

Limitation: Adjusting for our confounders will be our biggest limitation. We decided to approach this first checkpoint by defining our questions based off domain knowledge, not based on relationships we discovered from the data. A causal question comes from reasoning about how the world works, not from a pattern in the data. Whether our data is in favor of our reasoning or not is something we will have to be transparent about regardless of if we want a desirable outcome. The question comes first and then the ability to answer that question is determined by what our data tells us and the assumptions in our DAG. How we justify and treat it is what matters, not necessarily if what we assumed beforehand is correct. 


This is the proposed Causal DAG related to Q3.


**Causal diagram:**
![Causal diagram](figures/causal_dag.png)

