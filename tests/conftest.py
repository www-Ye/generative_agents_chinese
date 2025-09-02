"""
Shared pytest fixtures for the Reverie simulation testing suite.
"""
import pytest
import tempfile
import shutil
import os
import json
from pathlib import Path
from unittest.mock import Mock, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def sample_json_data():
    """Provide sample JSON data for testing."""
    return {
        "test_key": "test_value",
        "nested": {
            "data": [1, 2, 3],
            "flag": True
        }
    }


@pytest.fixture
def temp_json_file(temp_dir, sample_json_data):
    """Create a temporary JSON file with sample data."""
    json_file = temp_dir / "test_data.json"
    with open(json_file, 'w') as f:
        json.dump(sample_json_data, f)
    return json_file


@pytest.fixture
def mock_openai_client():
    """Mock OpenAI client for testing."""
    mock_client = Mock()
    mock_response = Mock()
    mock_response.choices = [Mock()]
    mock_response.choices[0].message = Mock()
    mock_response.choices[0].message.content = "Mock AI response"
    mock_client.chat.completions.create.return_value = mock_response
    return mock_client


@pytest.fixture
def mock_django_settings():
    """Mock Django settings for testing."""
    with pytest.MonkeyPatch().context() as m:
        mock_settings = MagicMock()
        mock_settings.DEBUG = False
        mock_settings.DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        }
        m.setattr('django.conf.settings', mock_settings)
        yield mock_settings


@pytest.fixture
def sample_persona_data():
    """Provide sample persona data for testing."""
    return {
        "name": "Test Persona",
        "age": 30,
        "occupation": "Software Developer",
        "personality": "Friendly and analytical",
        "memories": ["First day at work", "Meeting with team"],
        "current_location": "Office",
        "daily_schedule": {
            "09:00": "Start work",
            "12:00": "Lunch break",
            "17:00": "End work"
        }
    }


@pytest.fixture
def sample_environment_data():
    """Provide sample environment data for testing."""
    return {
        "world": {
            "name": "The Ville",
            "dimensions": {"width": 100, "height": 100},
            "locations": {
                "office": {"x": 10, "y": 20, "type": "workplace"},
                "home": {"x": 50, "y": 60, "type": "residence"},
                "park": {"x": 80, "y": 30, "type": "recreation"}
            }
        },
        "time": {
            "current": "09:00",
            "day": 1,
            "step": 0
        }
    }


@pytest.fixture
def mock_file_system(temp_dir):
    """Create a mock file system structure for testing."""
    # Create directory structure
    storage_dir = temp_dir / "storage" / "test_simulation"
    storage_dir.mkdir(parents=True)
    
    personas_dir = storage_dir / "personas"
    environment_dir = storage_dir / "environment"
    personas_dir.mkdir()
    environment_dir.mkdir()
    
    # Create sample files
    persona_file = personas_dir / "test_persona.json"
    env_file = environment_dir / "0.json"
    
    persona_data = {
        "name": "Test Agent",
        "scratch": {"currently": "working"}
    }
    
    env_data = {
        "maze": {"width": 10, "height": 10},
        "tiles": []
    }
    
    with open(persona_file, 'w') as f:
        json.dump(persona_data, f)
    
    with open(env_file, 'w') as f:
        json.dump(env_data, f)
    
    return {
        "storage_dir": storage_dir,
        "personas_dir": personas_dir,
        "environment_dir": environment_dir
    }


@pytest.fixture
def mock_simulation_config():
    """Provide mock simulation configuration."""
    return {
        "simulation_name": "test_simulation",
        "step": 0,
        "maze_name": "test_maze",
        "personas": ["persona1", "persona2"],
        "curr_time": {"hour": 9, "minute": 0},
        "sec_per_step": 10,
        "steps_per_save": 100
    }


@pytest.fixture(autouse=True)
def setup_test_environment():
    """Automatically set up test environment for all tests."""
    # Set environment variables for testing
    os.environ['TESTING'] = 'True'
    os.environ['DEBUG'] = 'False'
    
    yield
    
    # Clean up
    if 'TESTING' in os.environ:
        del os.environ['TESTING']
    if 'DEBUG' in os.environ:
        del os.environ['DEBUG']


@pytest.fixture
def mock_path_finder():
    """Mock path finder for navigation testing."""
    mock_pf = Mock()
    mock_pf.find_path.return_value = [(0, 0), (1, 0), (2, 0)]
    mock_pf.get_neighbors.return_value = [(1, 0), (0, 1)]
    return mock_pf


@pytest.fixture
def captured_logs(caplog):
    """Convenience fixture for log capture testing."""
    return caplog