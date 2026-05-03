# Why This Repository Exists

Choosing an electricity plan looks simple right up to the moment you try to do it seriously.

Every operator claims to be competitive. Some advertise a cheap fixed term, others push lower energy prices, and the solar-friendly plans usually promise to reward exported surplus. On paper, all of that sounds comparable. In practice, it is not. A household does not consume the same amount every month, does not use energy at the same hour every day, and does not export the same solar surplus across the year. Once self-consumption enters the picture, the usual back-of-the-envelope comparison stops being useful.

This repository was created to solve that exact problem: turn a vague question, "which energy operator is better for my home?" into a repeatable calculation based on real monthly data, produce a results table that is easy to compare in Power BI, and keep the whole workflow accessible to people who are not especially technical.

## The Practical Frustration

Most energy comparisons fail for a boring reason: they flatten reality.

They assume one representative month. They ignore the difference between peak, shoulder, and valley consumption. They treat exported energy as a marketing bullet instead of an actual line item. And they rarely help if your home both consumes from the grid and produces electricity through solar panels.

That leaves a homeowner with spreadsheets, PDFs, tariff tables, and a lot of manual arithmetic. The process becomes slow enough that people often stop at "good enough" instead of reaching a defensible answer.

Just as importantly, many tools that try to help introduce a different problem: they expect the person using them to be comfortable with databases, APIs, or software that is harder to maintain than the energy comparison itself.

This repository is a response to that friction. It is intentionally small, but it is aimed at a real decision: compare several operators against the same household profile, see what the bill would have looked like month by month, keep the output structured enough for visual comparison over time, and make the input maintenance simple enough that someone can update it directly from an energy bill.

## The Core Idea

The project combines two simple inputs.

That simplicity is part of the motivation. The repository is meant to stay usable by someone with basic spreadsheet skills, not just by someone comfortable writing code.

The first is monthly household usage, including:

- the billing month
- contracted power
- consumption split by tariff period
- exported surplus energy
- total energy consumed

Most of that information can be taken directly from a regular electricity bill, which keeps the monthly update process low-friction and understandable.

![alt text](images/image-2.png)

On my energy bill, the recorded consumption does not include the energy I consume directly from my solar surplus. That is why I take my total consumption from my solar panel app:

![alt text](images/image-1.png)

The second is a catalog of operator tariffs, including:

- fixed daily charges
- energy prices by period
- compensation for exported surplus

From there, the script calculates a comparable monthly result for every operator. It estimates:

- own consumption inferred from total use minus metered grid-period consumption
- savings attributed to that own consumption
- fixed cost
- variable cost
- compensation for exported surplus
- final monthly cost

Own consumption is useful here, but it is not the barrier to entry. If you have access to your solar gateway data through an app, you can include the information needed to estimate it and get a richer comparison. If you do not, the rest of the repository still reflects the broader goal: keep the input model close to what an ordinary household can realistically collect.

The important part is not the math by itself. The important part is consistency. Every operator is evaluated against the same usage history, which makes the comparison meaningful and makes downstream reporting much easier.

## Why That Matters

Energy pricing is one of those domains where small differences accumulate quietly.

An operator with a slightly higher fixed term may still be cheaper over the year if the variable price is lower in the periods where the household actually consumes energy. A solar-focused tariff may look attractive until the export compensation is too small to offset a worse import price. A flat-rate offer may be comforting but still underperform a more tailored plan when examined month by month.

Without a reproducible calculation, those tradeoffs stay fuzzy. With one, they become visible.

That is the motivation behind the repository. It is less about building a large application and more about creating a trustworthy decision aid. The value comes from being able to say, with data, "for this household profile and these months, this is how each operator performs," and then explore that comparison visually instead of manually.

## A Small Tool With a Clear Point of View

There is a deliberate bias in this repository toward clarity over abstraction.

The data lives in CSV files because they are easy to inspect and update. The calculation lives in a single Python script because the logic should be readable without navigating a framework. The output is another CSV because the end goal is not ceremony, it is comparison, portability, and easy import into Power BI.

This is also why the repository does not try to hide everything behind a more elaborate application. A CSV can be updated by anyone who has access to the bill. Optional solar details can be added when available. The technical layer is there to automate the comparison, not to make the process harder to understand.

## Why The Output Format Matters

The results file is not just a by-product. It is the interface.

Each row represents one operator in one month, with the cost components broken out into comparable fields. That shape makes it straightforward to load the CSV into Power BI and answer practical questions such as:

- which operator is cheapest across the full period
- which operator wins only in high-surplus months
- how fixed and variable costs evolve over time
- whether compensation for exported energy changes the ranking

That matters because the best operator is not always the same in every month. A dataset that is structured by month and operator makes trend lines, rankings, filters, and year-over-year comparisons much easier to build. In other words, the repository is not only calculating costs, it is preparing a decision-ready dataset.

That design makes the repository useful for personal analysis, but also easy to adapt. If tariff assumptions change, operator rows can be updated. If a new month arrives, another usage row can be added. If someone wants to test a new provider, they do not need to rewrite the project; they just extend the input data.

## What This Repository Really Documents

At a technical level, this repository documents a calculation pipeline that transforms raw usage and tariff inputs into a Power BI-friendly comparison table. If you prefer not to use Power BI, I have added a small helper script to visualize the results as HTML line charts using the Python library Plotly.

At a practical level, it documents a habit: do not choose an energy contract from slogans when you can choose it from your own data.

That is the motivation for the project, and it is the reason the repository exists in its current form. It is a compact way to answer a recurring household question with something better than intuition, and with an output that is ready for side-by-side analysis over time.

Example result Power BI:
![alt text](images/image.png)

Example results with plotly:
![alt text](images/image-3.png)

