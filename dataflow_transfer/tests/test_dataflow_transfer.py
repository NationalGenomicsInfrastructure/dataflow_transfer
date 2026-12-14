import tempfile
from unittest.mock import patch

import pytest

from dataflow_transfer import dataflow_transfer


def test_transfer_runs_aborts_when_mount_missing():
    with tempfile.TemporaryDirectory() as not_a_mount:
        conf = {
            "required_mounts": ["/", not_a_mount],
            "sequencers": {"NovaSeqXPlus": {"sequencing_path": not_a_mount}},
        }
        with patch.object(dataflow_transfer, "find_runs") as mock_find_runs:
            with pytest.raises(RuntimeError, match="not available"):
                dataflow_transfer.transfer_runs(conf)
            mock_find_runs.assert_not_called()


def test_transfer_runs_proceeds_when_mounts_present():
    conf = {
        "required_mounts": ["/"],
        "sequencers": {"NovaSeqXPlus": {"sequencing_path": "/seq"}},
    }
    with patch.object(dataflow_transfer, "find_runs", return_value=[]) as mock_find:
        dataflow_transfer.transfer_runs(conf)
        mock_find.assert_called_once_with("/seq", [])


def test_transfer_runs_without_required_mounts_config():
    conf = {"sequencers": {}}
    dataflow_transfer.transfer_runs(conf)
