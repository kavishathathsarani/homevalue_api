import joblib
from pathlib import Path
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

MODEL_PATH = Path(__file__).resolve().parent.parent / "gradient_boosting_model.pkl"

def _patch_sklearn_model(obj):
    """Recursively patch SimpleImputer objects for scikit-learn compatibility"""
    if isinstance(obj, SimpleImputer):
        # Add missing _fill_dtype attribute for newer scikit-learn versions
        if not hasattr(obj, '_fill_dtype'):
            obj._fill_dtype = obj._fit_dtype
    elif isinstance(obj, (Pipeline, ColumnTransformer)):
        # Recursively patch all transformers
        if hasattr(obj, 'named_steps'):
            for step in obj.named_steps.values():
                _patch_sklearn_model(step)
        elif hasattr(obj, 'transformers_'):
            for _, transformer, _ in obj.transformers_:
                _patch_sklearn_model(transformer)

model = joblib.load(MODEL_PATH)
_patch_sklearn_model(model)
