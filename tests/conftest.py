"""Shared pytest fixtures and configuration."""
import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file in the temp directory."""
    def _create_temp_file(name="test_file", content=""):
        file_path = temp_dir / name
        file_path.write_text(content)
        return file_path
    return _create_temp_file


@pytest.fixture
def mock_env_vars():
    """Mock environment variables."""
    original_env = os.environ.copy()
    yield os.environ
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_home_dir(temp_dir, monkeypatch):
    """Mock the home directory."""
    home_path = temp_dir / "home"
    home_path.mkdir()
    monkeypatch.setenv("HOME", str(home_path))
    return home_path


@pytest.fixture
def mock_ssh_dir(mock_home_dir):
    """Create a mock .ssh directory."""
    ssh_dir = mock_home_dir / ".ssh"
    ssh_dir.mkdir()
    return ssh_dir


@pytest.fixture
def mock_config():
    """Create a mock configuration object."""
    config = Mock()
    config.get = MagicMock(return_value=None)
    config.set = MagicMock()
    return config


@pytest.fixture
def sample_ssh_key(mock_ssh_dir):
    """Create a sample SSH key file."""
    key_path = mock_ssh_dir / "id_rsa"
    key_path.write_text("-----BEGIN RSA PRIVATE KEY-----\nMOCK_KEY_CONTENT\n-----END RSA PRIVATE KEY-----\n")
    key_path.chmod(0o600)
    return key_path


@pytest.fixture
def sample_ssh_config(mock_ssh_dir):
    """Create a sample SSH config file."""
    config_path = mock_ssh_dir / "config"
    config_path.write_text("""Host example.com
    HostName example.com
    User testuser
    IdentityFile ~/.ssh/id_rsa

Host *.internal
    ProxyCommand ssh gateway.internal nc %h %p
""")
    return config_path


@pytest.fixture(autouse=True)
def reset_modules():
    """Reset module imports between tests."""
    import sys
    modules_to_remove = [m for m in sys.modules if m.startswith('ssh_ident')]
    for module in modules_to_remove:
        del sys.modules[module]


@pytest.fixture
def capture_stdout():
    """Capture stdout output."""
    import io
    import sys
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    yield sys.stdout
    sys.stdout = old_stdout