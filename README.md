# event boundary analysis

![alt text](sentenceexample.png)
![alt text](ebexample.png)

## requirements:
- numpy, pandas, matplotlib, scikit-learn, scipy, ipykernel, pyYAML

## steps
### semantic centrality analysis
- split txt file into sentences
- import google use to calculate cosine similarity between sentences
- plot semantic centrality heatmap, network, degree distribution

### event boundary agreement
- participant_score_check.ipynb to determine participant scores of 4 or above
- input sorted csv file to eventboundary.ipynb and check agreement ratio
- eventboundary_batch to loop over n stories