# Walkthrough

## 1. Data
![Data profile](1_data.png)
Raw synthetic data: 200 rows, 6 columns, with missing values planted on purpose.

## 2. Preparation
![Preparation summary](2_preparation.png)
192 clean rows, split into 153 training and 39 test orders.

## 3. Model
![Model code](3_model.png)
Logistic regression in a pipeline. On training data it scores below the baseline (69.89% vs 72.56%).

## 4. Results
![Test results](4_results.png)
Accuracy 71.79%, same as the baseline. All 11 large orders are predicted small.

## 5. One failure
![Failure example](5_failure.png)
ORD-061 was a large order. The model gave it a 0.477 chance, just under the 0.5 threshold, and called it small.

# Press ctrl and click on .png