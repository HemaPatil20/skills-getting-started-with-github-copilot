from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


INITIAL_ACTIVITIES = deepcopy(activities)


@pytest.fixture()
def client():
    with TestClient(app) as test_client:
        yield test_client

    activities.clear()
    activities.update(deepcopy(INITIAL_ACTIVITIES))