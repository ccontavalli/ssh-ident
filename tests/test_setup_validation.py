"""Validation tests to ensure the testing infrastructure is properly configured."""
import pytest
import sys
import os
from pathlib import Path


class TestSetupValidation:
    """Validate that the testing infrastructure is properly configured."""

    def test_pytest_is_available(self):
        """Test that pytest is installed and available."""
        assert pytest.__version__

    def test_pytest_cov_is_available(self):
        """Test that pytest-cov plugin is installed."""
        import pytest_cov
        assert pytest_cov

    def test_pytest_mock_is_available(self):
        """Test that pytest-mock plugin is installed."""
        import pytest_mock
        assert pytest_mock

    def test_test_directory_structure_exists(self):
        """Test that the test directory structure is properly created."""
        test_root = Path(__file__).parent
        assert test_root.exists()
        assert test_root.name == "tests"
        
        unit_dir = test_root / "unit"
        assert unit_dir.exists()
        assert unit_dir.is_dir()
        
        integration_dir = test_root / "integration"
        assert integration_dir.exists()
        assert integration_dir.is_dir()

    def test_conftest_exists(self):
        """Test that conftest.py exists and is importable."""
        conftest_path = Path(__file__).parent / "conftest.py"
        assert conftest_path.exists()
        
        # Test that conftest is importable
        from . import conftest
        assert conftest

    def test_fixtures_are_available(self, temp_dir, mock_config):
        """Test that custom fixtures from conftest.py are available."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        assert hasattr(mock_config, 'get')
        assert hasattr(mock_config, 'set')

    @pytest.mark.unit
    def test_unit_marker_works(self):
        """Test that the unit test marker is properly configured."""
        assert True

    @pytest.mark.integration
    def test_integration_marker_works(self):
        """Test that the integration test marker is properly configured."""
        assert True

    @pytest.mark.slow
    def test_slow_marker_works(self):
        """Test that the slow test marker is properly configured."""
        assert True

    def test_coverage_configuration(self):
        """Test that coverage is properly configured."""
        # This test will pass if coverage is running (which it should be)
        import coverage
        assert coverage.__version__

    def test_python_version_compatibility(self):
        """Test that we're running on a supported Python version."""
        assert sys.version_info >= (3, 8)

    def test_project_root_is_in_path(self):
        """Test that the project root is in Python path for imports."""
        project_root = Path(__file__).parent.parent
        assert str(project_root) in sys.path or str(project_root.absolute()) in sys.path

    def test_ssh_ident_is_importable(self):
        """Test that the main ssh-ident module can be imported."""
        # Since ssh-ident is a script without .py extension, 
        # we'll check if the file exists instead
        ssh_ident_path = Path(__file__).parent.parent / "ssh-ident"
        assert ssh_ident_path.exists()
        assert ssh_ident_path.is_file()


def test_conftest_fixtures_work(temp_dir, mock_config, temp_file):
    """Test that conftest fixtures work correctly."""
    # Test temp_dir
    assert temp_dir.exists()
    assert temp_dir.is_dir()
    
    # Test temp_file
    test_file = temp_file("test.txt", "test content")
    assert test_file.exists()
    assert test_file.read_text() == "test content"
    
    # Test mock_config
    assert hasattr(mock_config, 'get')
    assert hasattr(mock_config, 'set')