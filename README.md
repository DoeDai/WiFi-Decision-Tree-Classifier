# COMP70050 Introduction to ML — Decision Tree Coursework

**Authors:** Bernard Moy, Tony Dai, Zehao Wang

**Date:** Oct 2025


## 1. Description
This project created a Decision Tree learning algorithm to predict room number based on the Wifi Signal around the house.
The main file is the **Jupyter notebook**, **Decision_tree.ipynb**, with core implementation, including:

- Data loading and preprocessing
- Recursive tree construction
- Pruning
- Cross-validation
- Performance visualization

The implementation only uses **standard Python libraries**, **NumPy**, and **Matplotlib**.


## 2. Project Structure

```
DecisionTreeCoursework/
│
├── Decision_tree.ipynb
├── Visual.py
├── wifi_db
│   ├── clean_dataset.txt
│   └── noisy_dataset.txt
└── README.md
```

- **Decision_tree.ipynb**: Main notebook containing all main implementation: data loading, decision tree training, evaluation, pruning, and analysis.

- **Visual.py**: Standalone Python file for decision trees visualization, using Matplotlib

- **wifi_db/** — Folder containing the clean and noisy datasets used for training and evaluation. Can be replaced with other dataset.


## 3. Requirements
Only **standard Python libraries**, **NumPy**, **Jupyter** and **Matplotlib** are used.

### Dependencies

- Python 3.8+
- numpy
- matplotlib
- Jupyter Notebook for interactive execution

**All these packages should be available in the DoC machine in  the following Python virtual environment already:**
```bash
$ source /vol/lab/ml/intro2ml/bin/activate
```

To install all dependencies at once, run:

```bash
    pip install -r requirements.txt
```

Alternatively, if you prefer to install manually:
```bash
    pip install numpy matplotlib jupyter
```


## 4. How to Run
### 4.1 Open Decision_tree.ipynb in Jupyter Notebook or VS Code.

Launch Jupyter Notebook：
### If jupyter is on PATH:
```bash
    jupyter notebook Decision_tree.ipynb
```

#### If “jupyter is not recognized” (Windows) or command not found:
```bash
    python -m notebook Decision_tree.ipynb
```

Your browser will open the notebook. In the menu, select: 
1. Run --> Run All Cells
2. Then all cell will run in order and produce results.
3. The final nested cross-validation process takes approximately one minute to compute the evaluation results.

> The dataset folder `wifi_db/` must be in the same directory as the notebook.
> The first Cell of the Jupyter Notebook specify the dataset file location, stored in variable **clean_dataset_file_path** & **clean_dataset_file_path**. You can replace the location with you dataset location.

## 5. Execution Flow
1. Load data from dataset, for both clean and noisy, or the dataset with the specified location.
2. Define the class for decision tree nodes, and helper functions for entropy, information gain and find optimal split. 
3. Define Main decision tree learning function.
4. Define Decision tree classifier function, using the trained decision tree.
5. Do a temperor test with visualization, train a decision tree with most of clean dataset, only leave sample 0, 501, 977, 1001, 1325, 1501 for testing. Show the final decision tree and prediction.
6. Define function for pruning using the prune_recursive() function, that accepts a node and a validation dataset and returns the pruned tree. 
7. Define helper functions for Evaluation, pruning, Confusion matrix, accuracy, precision, recall, F1.
8. Perform a 10 fold cross validation on the clean and noisy datasets. Show the metrics including accuracy, percision, recalls, F1 and tree depths. Also plot heatmaps for confusion matrices.
9. Perform a nested 10-fold cross validation with pruning. For each train-test split, the train data is split into 9 folds containing an inner train and inner validation data for pruning, then the pruned tree is evaluated based on the test sets. Show the same pair of metrics again, and plot the heatmaps for the confusion matrices. 
**(The nested cross-validation process takes approximately one minute to compute the evaluation results.
)**

