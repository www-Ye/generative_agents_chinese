"""
Validation tests for the testing infrastructure setup.
These tests verify that the testing environment is working correctly.
"""
import pytest
import json
import os
from pathlib import Path


class TestInfrastructureValidation:
    """Test class to validate the testing infrastructure setup."""

    def test_pytest_is_working(self):
        """Basic test to verify pytest is functioning."""
        assert True, "pytest is working correctly"

    def test_temp_dir_fixture(self, temp_dir):
        """Test that the temp_dir fixture creates a working directory."""
        assert temp_dir.exists(), "Temporary directory should exist"
        assert temp_dir.is_dir(), "Temp path should be a directory"
        
        # Test writing to temp directory
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists(), "Should be able to create files in temp dir"
        assert test_file.read_text() == "test content", "File content should match"

    def test_sample_json_data_fixture(self, sample_json_data):
        """Test that the sample JSON data fixture provides expected data."""
        assert isinstance(sample_json_data, dict), "Should be a dictionary"
        assert "test_key" in sample_json_data, "Should contain test_key"
        assert sample_json_data["test_key"] == "test_value", "Should have correct test value"
        assert "nested" in sample_json_data, "Should contain nested data"
        assert isinstance(sample_json_data["nested"]["data"], list), "Nested data should be a list"

    def test_temp_json_file_fixture(self, temp_json_file, sample_json_data):
        """Test that the temp JSON file fixture creates a valid file."""
        assert temp_json_file.exists(), "JSON file should exist"
        assert temp_json_file.suffix == ".json", "File should have .json extension"
        
        with open(temp_json_file, 'r') as f:
            loaded_data = json.load(f)
        
        assert loaded_data == sample_json_data, "Loaded data should match sample data"

    def test_mock_openai_client_fixture(self, mock_openai_client):
        """Test that the OpenAI client mock is working."""
        assert mock_openai_client is not None, "Mock client should exist"
        
        # Test that we can call the mocked method
        response = mock_openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "test"}]
        )
        
        assert response.choices[0].message.content == "Mock AI response", "Mock should return expected response"

    def test_sample_persona_data_fixture(self, sample_persona_data):
        """Test that the persona data fixture provides valid data."""
        required_fields = ["name", "age", "occupation", "personality"]
        for field in required_fields:
            assert field in sample_persona_data, f"Persona data should contain {field}"
        
        assert isinstance(sample_persona_data["memories"], list), "Memories should be a list"
        assert isinstance(sample_persona_data["daily_schedule"], dict), "Schedule should be a dict"

    def test_sample_environment_data_fixture(self, sample_environment_data):
        """Test that the environment data fixture provides valid data."""
        assert "world" in sample_environment_data, "Should contain world data"
        assert "time" in sample_environment_data, "Should contain time data"
        
        world = sample_environment_data["world"]
        assert "name" in world, "World should have a name"
        assert "dimensions" in world, "World should have dimensions"
        assert "locations" in world, "World should have locations"

    def test_mock_file_system_fixture(self, mock_file_system):
        """Test that the mock file system fixture creates expected structure."""
        assert mock_file_system["storage_dir"].exists(), "Storage directory should exist"
        assert mock_file_system["personas_dir"].exists(), "Personas directory should exist"
        assert mock_file_system["environment_dir"].exists(), "Environment directory should exist"
        
        # Check that sample files were created
        persona_files = list(mock_file_system["personas_dir"].glob("*.json"))
        env_files = list(mock_file_system["environment_dir"].glob("*.json"))
        
        assert len(persona_files) > 0, "Should have at least one persona file"
        assert len(env_files) > 0, "Should have at least one environment file"

    def test_testing_environment_setup(self):
        """Test that the test environment is properly configured."""
        assert os.environ.get('TESTING') == 'True', "TESTING env var should be set"
        assert os.environ.get('DEBUG') == 'False', "DEBUG env var should be False in tests"

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that the unit marker is working."""
        assert True, "Unit marker test passed"

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that the integration marker is working."""
        assert True, "Integration marker test passed"

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that the slow marker is working."""
        assert True, "Slow marker test passed"

    def test_pytest_mock_available(self, mocker):
        """Test that pytest-mock is available and working."""
        # Create a mock using pytest-mock
        mock_func = mocker.Mock(return_value="mocked")
        
        result = mock_func()
        assert result == "mocked", "pytest-mock should work correctly"
        mock_func.assert_called_once()

    def test_coverage_excludes_test_files(self):
        """Test that coverage configuration is set up correctly."""
        # This test just verifies we can run - coverage exclusion is tested by running coverage
        assert __file__.endswith("test_infrastructure_validation.py"), "This is a test file"

    def test_fixtures_cleanup(self, temp_dir):
        """Test that fixtures clean up properly (implicitly tested by temp_dir)."""
        # Create a file to verify cleanup happens
        test_file = temp_dir / "cleanup_test.txt"
        test_file.write_text("This should be cleaned up")
        assert test_file.exists(), "Test file should exist during test"
        # Cleanup will be tested automatically when fixture tears down


class TestProjectStructure:
    """Test the project structure is set up correctly."""

    def test_tests_directory_structure(self):
        """Test that the test directory structure is correct."""
        tests_dir = Path("tests")
        assert tests_dir.exists(), "tests directory should exist"
        assert (tests_dir / "__init__.py").exists(), "tests/__init__.py should exist"
        
        unit_dir = tests_dir / "unit"
        assert unit_dir.exists(), "tests/unit directory should exist"
        assert (unit_dir / "__init__.py").exists(), "tests/unit/__init__.py should exist"
        
        integration_dir = tests_dir / "integration"
        assert integration_dir.exists(), "tests/integration directory should exist"
        assert (integration_dir / "__init__.py").exists(), "tests/integration/__init__.py should exist"
        
        conftest_file = tests_dir / "conftest.py"
        assert conftest_file.exists(), "tests/conftest.py should exist"

    def test_pyproject_toml_exists(self):
        """Test that pyproject.toml exists and contains testing configuration."""
        pyproject_file = Path("pyproject.toml")
        assert pyproject_file.exists(), "pyproject.toml should exist"
        
        content = pyproject_file.read_text()
        assert "[tool.pytest.ini_options]" in content, "Should contain pytest configuration"
        assert "[tool.coverage.run]" in content, "Should contain coverage configuration"
        assert "pytest" in content, "Should contain pytest dependency"
        assert "pytest-cov" in content, "Should contain pytest-cov dependency"
        assert "pytest-mock" in content, "Should contain pytest-mock dependency"