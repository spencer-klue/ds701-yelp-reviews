# Questions

## Q1

Can the words in a review predict whether it receives at least one funny vote, and which terms carry the strongest predictive signal?

## Q2

Do reviews of businesses with more reviews receive more useful votes per review, and what descriptive patterns might help explain the observed association? 

## Q3

Would a review have received more useful votes if it had mentioned price instead of not mentioning price?

## Causal question

**Which question is causal:** Q3: Would a review have received more useful votes if it had mentioned price instead of not mentioning price?

**Treatment:**
Whether the review mentions price

**Outcome:**
The number of useful votes received by the review

**Planned adjustments:**
Adjust for star rating and business identity as potential confounders. Also include review posting date to account for calendar timing and differences in the time available to accumulate votes.

Under the proposed DAG, do not adjust for review length when estimating the total effect because it is a mediator. Do not adjust for funny or cool votes because they are downstream outcomes of the treatment.


**Causal diagram:**
```mermaid
flowchart LR
    S["Star rating"] --> T["Price mention (treatment)"]
    S --> Y["Useful votes (outcome)"]
    B["Business"] --> T
    B --> Y
    D["Review posting date"] --> Y
    T --> M["Review length (mediator)"]
    M --> Y
    T --> Y
    T --> V["Funny / Cool votes"]
```
