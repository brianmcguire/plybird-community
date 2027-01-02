# Contributing to Plybird’s community repo

You can contribute without a beta invitation. This repository welcomes documentation fixes, fictional examples and improvements to the [offline checker](examples/release-review/README.md).

## Where to start

- [Ask a question](https://github.com/brianmcguire/plybird-community/discussions/categories/q-a) or [show a workflow](https://github.com/brianmcguire/plybird-community/discussions/categories/show-and-tell).
- [Report a bug](https://github.com/brianmcguire/plybird-community/issues/new?template=bug.yml) with the platform, build if known, steps, expected result and what actually happened.
- [Suggest an idea](https://github.com/brianmcguire/plybird-community/discussions/categories/ideas) or [request a specific change](https://github.com/brianmcguire/plybird-community/issues/new?template=feature.yml).
- For private reports, security concerns or access questions, [contact Activa Studio privately](SECURITY.md).

## Send a small change

1. Fork this community repository. Make one focused change on a branch.
2. For a new test, explain which single fact changes the decision. Use fictional data and keep evaluation cases separate from training examples.
3. Check the links you changed. For changes to the examples, run `python3 -B examples/release-review/check.py` and `python3 -B -m unittest discover -s examples/release-review` from the repository root.
4. Open a pull request with a short explanation and the checks you ran. Contributions under `examples/` use the [examples license](examples/LICENSE).

Everything posted here is public. Share only material you have permission to publish. Keep credentials, logs, private messages, email addresses, pairing codes, app binaries, model weights and private project files out of issues, discussions and pull requests.
