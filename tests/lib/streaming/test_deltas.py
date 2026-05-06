from __future__ import annotations

from openai.lib.streaming._deltas import accumulate_delta
from openai.lib.streaming._assistants import accumulate_delta as accumulate_assistant_delta


def test_accumulate_delta_merges_duplicate_indexed_entries_in_initial_list() -> None:
    assert accumulate_delta(
        {},
        {
            "tool_calls": [
                {
                    "index": 0,
                    "id": "functions.list_files:0",
                    "function": {"name": "list_files"},
                    "type": "function",
                },
                {
                    "index": 0,
                    "function": {"arguments": ' {"'},
                },
            ],
        },
    ) == {
        "tool_calls": [
            {
                "index": 0,
                "id": "functions.list_files:0",
                "function": {"name": "list_files", "arguments": ' {"'},
                "type": "function",
            },
        ],
    }


def test_assistant_accumulate_delta_merges_duplicate_indexed_entries_in_initial_list() -> None:
    assert accumulate_assistant_delta(
        {},
        {
            "tool_calls": [
                {
                    "index": 0,
                    "id": "functions.list_files:0",
                    "function": {"name": "list_files"},
                    "type": "function",
                },
                {
                    "index": 0,
                    "function": {"arguments": ' {"'},
                },
            ],
        },
    ) == {
        "tool_calls": [
            {
                "index": 0,
                "id": "functions.list_files:0",
                "function": {"name": "list_files", "arguments": ' {"'},
                "type": "function",
            },
        ],
    }
