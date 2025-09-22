"""Project pipelines."""

from kedro.pipeline import Pipeline
from intro_kedro.pipelines.data_engineering.pipeline import create_pipeline  # 👈 Correct path

def register_pipelines() -> dict[str, Pipeline]:
    data_engineering_pipeline = create_pipeline()

    return {
        "data_engineering": data_engineering_pipeline,
        "__default__": data_engineering_pipeline,
    }
