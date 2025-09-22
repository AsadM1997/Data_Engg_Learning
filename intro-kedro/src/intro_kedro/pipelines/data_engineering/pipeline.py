"""
This is a boilerplate pipeline 'data_engineering'
generated using Kedro 0.19.14
"""

from kedro.pipeline import node, Pipeline, pipeline  # noqa
from .nodes import split_data

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        node(
            func=split_data,
            inputs="iris_data"
            ,outputs=dict(
                train_x="train_x",
                train_y="train_y",
                test_x="test_x",
                test_y="test_y",
                ),
            name="split_data_node"
        )
    ])
