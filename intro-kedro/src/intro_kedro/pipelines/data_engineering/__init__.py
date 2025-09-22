# """
# This is a boilerplate pipeline 'data_engineering'
# generated using Kedro 0.19.14
# """

# from .pipeline import create_pipeline

# __all__ = ["create_pipeline"]

# __version__ = "0.1"

"""Project pipelines."""

from kedro.pipeline import Pipeline
from intro_kedro.pipelines.data_engineering import pipeline as de_pipeline
# Add more as needed, e.g.:
# from intro_kedro.pipelines.data_science import pipeline as ds_pipeline

def register_pipelines() -> dict[str, Pipeline]:
    return {
        "data_engineering": de_pipeline.create_pipeline(),
        "__default__": de_pipeline.create_pipeline(),
    }

