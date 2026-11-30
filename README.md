# triage-demo

A tiny order-cart library with a pytest suite and a CI workflow. It is a demo target for a CI failure triage tool
(a diploma project): the `main` branch is always green, and the `scenario/NN` branches each hold one commit with a
failing build, so that the tool has failures whose cause is known.
