from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier


THRESHOLD = 0.30


def make_logistic_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", LogisticRegression(max_iter=10000, random_state=42)),
    ])


def make_tuned_logistic_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", LogisticRegression(C=10.0, class_weight="balanced", max_iter=10000, random_state=42)),
    ])
    

def make_decision_tree_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", DecisionTreeClassifier(max_depth=6, min_samples_leaf=40, random_state=42)),
    ])


def make_random_forest_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestClassifier(random_state=42)),
    ])


def make_tuned_random_forest_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestClassifier(max_depth=6, min_samples_leaf=40, random_state=88)),
    ])


def make_mlp_pipeline(preprocessor):
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", MLPClassifier(max_iter=500, random_state=42)),
    ])


def all_pipelines(preprocessor):
    return {
        "Logistic Regression": make_logistic_pipeline(preprocessor),
        "Tuned Logistic Regression": make_tuned_logistic_pipeline(preprocessor),
        "Decision Tree": make_decision_tree_pipeline(preprocessor),
        "Tuned Random Forest": make_tuned_random_forest_pipeline(preprocessor),
        "MLP Neural Network": make_mlp_pipeline(preprocessor),
    }
