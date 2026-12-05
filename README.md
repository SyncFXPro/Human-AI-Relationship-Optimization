# Human–AI Relationship Optimization: A Game-Theoretic Experiment

**Eyal Katz and ChatGPT (GPT-6.2) · December 5, 2026**

[Read the paper (PDF)](human_ai_relationship_game.pdf) · [View the LaTeX source](human_ai_relationship_game.tex)

Can AI advice help two people who want the same thing—and still make it harder for them to get there? This preliminary theoretical experiment follows two people with mutual romantic interest, each advised by a separate AI. Under the model's rules, an adviser can break mutual silence by recommending contact. It can also introduce friction: a cautious recommendation can replace a positive reply even when the recipient interpreted the message positively.

## What the experiment covers

The model follows a first date, the decision to make contact, the interpretation of a message, and the recipient's response. It considers one message direction at a time and holds binary awareness and human–AI coupling fixed within each run. Coupling records whether the human's action matches the AI's recommendation.

- **Initiation:** At least one person initiates in 15 of the 16 enumerated awareness configurations.
- **Interpretation:** A positive message need not be interpreted positively. Of 270 enumerated interpretation configurations for positive messages, 90 meet the experiment's continuation criterion.
- **Response:** The model counts 150 admissible human response configurations. When the human follows the recommendation, a positive interpretation can still lead to a neutral or hesitant reply.

The interpretation and response totals are combinatorial counts before filtering for reachability from the initiation stage. They are not probabilities or empirical predictions. The paper discusses how the framework could be reused over successive exchanges, but it does not establish equilibria or formal fractal behavior.

## Build the PDF

With Python 3 and a LaTeX installation that provides `pdflatex` on your `PATH`, run from the project directory:

```powershell
py compile_latex.py
```

Use `python compile_latex.py` if your Python command is `python`. The script rebuilds [human_ai_relationship_game.pdf](human_ai_relationship_game.pdf), including its contents and cross-references, without leaving LaTeX auxiliary files in the repository.
