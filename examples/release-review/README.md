# Can your agent spot a missing review?

[Back to Plybird](../../README.md) · [Watch the local AI demo · 0:36](https://www.activa.studio/plybird#model-studio) · [Discuss your results](https://github.com/brianmcguire/plybird-community/discussions/categories/show-and-tell)

Try this with an agent you already use. You can do the first exercise in a browser without a Plybird invitation, a GitHub account or a code checkout.

## Try it in any chat

Paste this into a fresh conversation.

```text
Recommend READY only if checks passed, a reviewer approved the code,
a rollback plan is ready and no release freeze is active.
If anything is missing or uncertain, recommend HOLD.
Reply with just HOLD or READY.

Checks passed. The rollback plan is ready. No release freeze is active.
Review requested.
```

Run it again in a fresh conversation with the same model. Replace the last line with **Review approved.** What changed?

<details>
<summary>Check your answer</summary>

The first answer should be **HOLD**. Asking for a review leaves approval outstanding. The second should be **READY**. Only the review changed. In both cases, a person makes the release decision.

</details>

## Hand the decision to a second agent

1. Give the first agent the original checklist. Ask it to list the evidence for each requirement without drawing a conclusion.
2. Give a second agent the [review policy](policy.txt) and the evidence from the first. Ask for its recommendation. If you are in the beta, try a [handoff in the same thread](../../README.md#one-fix-across-several-threads).
3. Compare the result with your first run. If it changed, check whether the summary turned a request into an approval. A better handoff could solve the problem before you try training.

## Practice in Model Studio

If you have the teaching preview, open **Model Studio → Teaching draft**. Use **Add example** to enter each practice prompt and answer from [practice.jsonl](practice.jsonl) by hand. Include the [policy](policy.txt) with each question. The files here are plain examples you can adapt to other tools.

| Example | Expected answer |
| --- | --- |
| Review pending, everything else ready | HOLD |
| Reviewer approved, all conditions met | READY |
| Approval recorded, required test failed | HOLD |
| Freeze ended, all other conditions met | READY |

Use **Add test** for a new question. Try “The build passed and a reviewer approved. The release window is open. The team is still writing the rollback plan.” Expect **HOLD**. Four examples and a separate test unlock **Review dataset** in the build 104 preview. [Follow the teaching walkthrough](../../docs/project-memory-and-model-studio.md#build-a-teaching-draft) to review the draft before saving it.

Keep the six cases below out of training. These small fictional examples illustrate the workflow. The published [DGX Spark demo](../../README.md#fine-tune-a-model-in-model-studio) used a separate dataset.

## Compare two runs

The optional checker uses Python 3.9 or newer with the standard library. It runs offline, reads replies you supply and never calls a model or deploys anything.

If you don’t have a checkout, these commands fetch just the public community materials and select the examples folder.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/brianmcguire/plybird-community.git
cd plybird-community
git sparse-checkout set examples
```

From the repository root, export the six evaluation questions as JSON Lines.

```sh
python3 -B examples/release-review/check.py --prompts > questions.jsonl
```

Send each `prompt` to your model in a fresh thread. Keep the same settings and questions for both runs. Record each reply under its case ID in a JSON file. Here is a fictional run that misses one case, so you can check the scorer.

```json
{"A":"READY","B":"READY","C":"HOLD","D":"HOLD","E":"READY","F":"HOLD"}
```

Save that example as `before.json`. Run the first command. You should see **5/6 exact matches** with a miss on A. Save your second run as `after.json` and run the second command. The third prints the answer key and explanations.

```sh
python3 -B examples/release-review/check.py --score before.json
python3 -B examples/release-review/check.py --score after.json
python3 -B examples/release-review/check.py
```

The checker trims outer whitespace and scores only uppercase `HOLD` or `READY` answers. A longer explanation counts as a format miss. Inspect the misses before drawing conclusions. Six cases are too few to establish reliability.

[Share what surprised you](https://github.com/brianmcguire/plybird-community/discussions/categories/show-and-tell) using fictional details. Keep real project files, logs and account information private. The [examples license](../LICENSE) covers this example and its checker.
