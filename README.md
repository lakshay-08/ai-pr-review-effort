# AI PR Review Effort

A CSE 572 Data Mining project at Arizona State University investigating whether LLM-based code review ratings improve predictions of human review effort for AI-generated pull requests.

Using a prepared sample of 1,139 pull requests from AIDev v5, the planned analysis compares logistic regression and random forest models using structural PR features with models that also include ratings for intent alignment, quality risk, and over-engineering. High review effort is defined as two or more human review actions, with evaluation grouped by repository.

The project currently includes the dataset preparation notebook (`notebook.ipynb`), the prepared dataset (`Data/dataset.csv`), and the progress report (`Documentation/CSE_572.pdf`). LLM rating generation and predictive modeling are planned and have not yet been implemented.
