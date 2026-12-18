import pytest
from my_etl_pipeline.pipeline import SimpleETLPipeline, ETLError

def test_pipeline_transform():
    pipeline = SimpleETLPipeline(db_name=":memory:")
    raw_data = [{"name": "  alice ", "val": 100}]
    transformed = pipeline.transform_data(raw_data)
    
    assert transformed[0]["name"] == "Alice"
    assert transformed[0]["val"] == pytest.approx(110.0)

def test_pipeline_invalid_extract():
    pipeline = SimpleETLPipeline()
    with pytest.raises(ETLError):
        pipeline.extract_data("invalid input string")