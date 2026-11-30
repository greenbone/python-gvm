# SPDX-FileCopyrightText: 2025 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later

from copy import deepcopy

from gvm.errors import InvalidArgumentType, RequiredArgument


class GmpModifyAgentControllerScanConfigTestMixin:
    def test_modify_agent_control_scan_config_full(self):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": 30},
                        {"cron": "0 22 * * *", "max_delay_seconds": 60},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }

        self.gmp.modify_agent_control_scan_config(
            "3b4be213-281f-49ee-b457-5a5f34f71510",
            config=config,
        )

        self.connection.send.has_been_called_with(
            b'<modify_agent_control_scan_config agent_control_id="3b4be213-281f-49ee-b457-5a5f34f71510">'
            b"<config_defaults>"
            b"<agent_defaults>"
            b"<agent_control>"
            b"<retry>"
            b"<attempts>6</attempts>"
            b"<delay_in_seconds>60</delay_in_seconds>"
            b"<max_jitter_in_seconds>10</max_jitter_in_seconds>"
            b"</retry>"
            b"</agent_control>"
            b"<agent_script_executor>"
            b"<bulk_size>1</bulk_size>"
            b"<bulk_throttle_time_in_ms>100</bulk_throttle_time_in_ms>"
            b"<indexer_dir_depth>10</indexer_dir_depth>"
            b'<scheduler_cron_time is_list="1">'
            b"<item><cron>0 23 * * *</cron>"
            b"<max_delay_seconds>30</max_delay_seconds></item>"
            b"<item><cron>0 22 * * *</cron>"
            b"<max_delay_seconds>60</max_delay_seconds></item>"
            b"</scheduler_cron_time>"
            b"</agent_script_executor>"
            b"<heartbeat>"
            b"<interval_in_seconds>600</interval_in_seconds>"
            b"<miss_until_inactive>1</miss_until_inactive>"
            b"</heartbeat>"
            b"</agent_defaults>"
            b"<agent_control_defaults>"
            b"<update_to_latest>1</update_to_latest>"
            b"</agent_control_defaults>"
            b"</config_defaults>"
            b"</modify_agent_control_scan_config>"
        )

    def test_modify_agent_control_scan_config_zero_max_delay_raises(self):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": 0},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {"update_to_latest": True},
        }

        with self.assertRaises(InvalidArgumentType):
            self.gmp.modify_agent_control_scan_config(
                "3b4be213-281f-49ee-b457-5a5f34f71510",
                config=config,
            )

    def test_modify_agent_control_scan_config_negative_max_delay_raises(self):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": -1},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {"update_to_latest": True},
        }

        with self.assertRaises(InvalidArgumentType):
            self.gmp.modify_agent_control_scan_config(
                "3b4be213-281f-49ee-b457-5a5f34f71510",
                config=config,
            )

    def test_modify_agent_control_scan_config_invalid_max_delay_type_raises(
        self,
    ):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": "30"},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {"update_to_latest": True},
        }

        with self.assertRaises(InvalidArgumentType):
            self.gmp.modify_agent_control_scan_config(
                "3b4be213-281f-49ee-b457-5a5f34f71510",
                config=config,
            )

    def test_modify_agent_control_scan_config_missing_max_delay(self):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *"},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {"update_to_latest": True},
        }

        self.gmp.modify_agent_control_scan_config(
            "3b4be213-281f-49ee-b457-5a5f34f71510",
            config=config,
        )

        self.connection.send.has_been_called_with(
            b'<modify_agent_control_scan_config agent_control_id="3b4be213-281f-49ee-b457-5a5f34f71510">'
            b"<config_defaults><agent_defaults><agent_control><retry>"
            b"<attempts>6</attempts>"
            b"<delay_in_seconds>60</delay_in_seconds>"
            b"<max_jitter_in_seconds>10</max_jitter_in_seconds>"
            b"</retry></agent_control><agent_script_executor>"
            b"<bulk_size>1</bulk_size>"
            b"<bulk_throttle_time_in_ms>100</bulk_throttle_time_in_ms>"
            b"<indexer_dir_depth>10</indexer_dir_depth>"
            b'<scheduler_cron_time is_list="1">'
            b"<item><cron>0 23 * * *</cron></item>"
            b"</scheduler_cron_time></agent_script_executor>"
            b"<heartbeat><interval_in_seconds>600</interval_in_seconds>"
            b"<miss_until_inactive>1</miss_until_inactive></heartbeat>"
            b"</agent_defaults><agent_control_defaults>"
            b"<update_to_latest>1</update_to_latest>"
            b"</agent_control_defaults></config_defaults>"
            b"</modify_agent_control_scan_config>"
        )

    def test_modify_agent_control_scan_config_none_max_delay(self):
        config = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": None},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {"update_to_latest": True},
        }

        self.gmp.modify_agent_control_scan_config(
            "3b4be213-281f-49ee-b457-5a5f34f71510",
            config=config,
        )

        self.connection.send.has_been_called_with(
            b'<modify_agent_control_scan_config agent_control_id="3b4be213-281f-49ee-b457-5a5f34f71510">'
            b"<config_defaults><agent_defaults><agent_control><retry>"
            b"<attempts>6</attempts>"
            b"<delay_in_seconds>60</delay_in_seconds>"
            b"<max_jitter_in_seconds>10</max_jitter_in_seconds>"
            b"</retry></agent_control><agent_script_executor>"
            b"<bulk_size>1</bulk_size>"
            b"<bulk_throttle_time_in_ms>100</bulk_throttle_time_in_ms>"
            b"<indexer_dir_depth>10</indexer_dir_depth>"
            b'<scheduler_cron_time is_list="1">'
            b"<item><cron>0 23 * * *</cron></item>"
            b"</scheduler_cron_time></agent_script_executor>"
            b"<heartbeat><interval_in_seconds>600</interval_in_seconds>"
            b"<miss_until_inactive>1</miss_until_inactive></heartbeat>"
            b"</agent_defaults><agent_control_defaults>"
            b"<update_to_latest>1</update_to_latest>"
            b"</agent_control_defaults></config_defaults>"
            b"</modify_agent_control_scan_config>"
        )

    def test_modify_agent_control_scan_config_with_missing_element_raises(self):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        # max_jitter_in_seconds is missing
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }

        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b",
                config=cfg,
            )

    def test_modify_agent_control_scan_config_missing_id_raises(self):
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "",  # missing id
                config={
                    "agent_defaults": {
                        "agent_control": {
                            "retry": {
                                "attempts": 6,
                                "delay_in_seconds": 60,
                                "max_jitter_in_seconds": 10,
                            }
                        },
                        "agent_script_executor": {
                            "bulk_size": 2,
                            "bulk_throttle_time_in_ms": 300,
                            "indexer_dir_depth": 100,
                            "scheduler_cron_time": [
                                {
                                    "cron": "0 */12 * * *",
                                    "max_delay_seconds": 30,
                                }
                            ],
                        },
                        "heartbeat": {
                            "interval_in_seconds": 300,
                            "miss_until_inactive": 1,
                        },
                    },
                    "agent_control_defaults": {
                        "update_to_latest": True,
                    },
                },
            )

    def test_modify_agent_control_scan_config_missing_config_raises(self):
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b",
                config=None,  # missing config
            )

    def test_modify_agent_control_scan_config_config_not_mapping_raises(self):
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=123
            )

    def test_modify_agent_control_scan_config_agent_control_not_mapping_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": "oops-not-a-mapping",
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_scheduler_empty_list_raises(self):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_scheduler_with_empty_item_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "", "max_delay_seconds": 30},
                        {"cron": "   ", "max_delay_seconds": 30},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_agent_control_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                # "agent_control": missing
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_retry_block_raises(self):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    # "retry": {}
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_retry_attempts_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        # "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_retry_delay_raises(self):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        # "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_retry_max_jitter_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        # "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_agent_script_executor_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                # "agent_script_executor": missing,
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_bulk_size_raises(self):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    # "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_bulk_throttle_time_in_ms_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    # "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_indexer_dir_depth_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    # "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_heartbeat_block_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                # "heartbeat": missing,
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_heartbeat_interval_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    # "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_heartbeat_miss_until_inactive_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    # "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": True,
            },
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_agent_control_defaults_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            # "agent_control_defaults": missing,
        }
        with self.assertRaises(RequiredArgument):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_missing_update_to_latest_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 2,
                    "bulk_throttle_time_in_ms": 300,
                    "indexer_dir_depth": 100,
                    "scheduler_cron_time": [
                        {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 300,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                # "update_to_latest": True,
            },
        }
        with self.assertRaises(InvalidArgumentType):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_wrong_update_to_latest_raises(
        self,
    ):
        cfg = {
            "agent_defaults": {
                "agent_control": {
                    "retry": {
                        "attempts": 6,
                        "delay_in_seconds": 60,
                        "max_jitter_in_seconds": 10,
                    }
                },
                "agent_script_executor": {
                    "bulk_size": 1,
                    "bulk_throttle_time_in_ms": 100,
                    "indexer_dir_depth": 10,
                    "scheduler_cron_time": [
                        {"cron": "0 23 * * *", "max_delay_seconds": 30},
                        {"cron": "0 22 * * *", "max_delay_seconds": 60},
                    ],
                },
                "heartbeat": {
                    "interval_in_seconds": 600,
                    "miss_until_inactive": 1,
                },
            },
            "agent_control_defaults": {
                "update_to_latest": "test",
            },
        }
        with self.assertRaises(InvalidArgumentType):
            self.gmp.modify_agent_control_scan_config(
                "fb6451bf-ec5a-45a8-8bab-5cf4b862e51b", config=cfg
            )

    def test_modify_agent_control_scan_config_file_search_serialization(self):
        agent_config = {
            "agent_control": {
                "retry": {
                    "attempts": 6,
                    "delay_in_seconds": 60,
                    "max_jitter_in_seconds": 10,
                }
            },
            "agent_script_executor": {
                "bulk_size": 2,
                "bulk_throttle_time_in_ms": 300,
                "indexer_dir_depth": 100,
                "scheduler_cron_time": [
                    {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                ],
            },
            "heartbeat": {"interval_in_seconds": 300, "miss_until_inactive": 1},
        }

        cases = (
            (None, b""),
            ({}, b"<file_search/>"),
            (
                {"excluded_paths": []},
                b'<file_search><excluded_paths is_list="1"/></file_search>',
            ),
            (
                {
                    "excluded_paths": [
                        r"C:\ProgramData\Example\Cache",
                        r"C:\\ProgramData\\Example\\Cache",
                        r"\\server\share",
                        "/opt/<private> & cache",
                    ]
                },
                b'<file_search><excluded_paths is_list="1">'
                rb"<item>C:\ProgramData\Example\Cache</item>"
                rb"<item>C:\\ProgramData\\Example\\Cache</item>"
                rb"<item>\\server\share</item>"
                b"<item>/opt/&lt;private&gt; &amp; cache</item>"
                b"</excluded_paths></file_search>",
            ),
        )
        for file_search, expected_xml in cases:
            with self.subTest(file_search=file_search):
                config = deepcopy(agent_config)
                if file_search is not None:
                    config["file_search"] = deepcopy(file_search)
                unchanged = deepcopy(config)
                self.gmp.modify_agent_control_scan_config(
                    "3b4be213-281f-49ee-b457-5a5f34f71510",
                    config={
                        "agent_defaults": config,
                        "agent_control_defaults": {"update_to_latest": False},
                    },
                )

                self.connection.send.has_been_called_with(
                    b'<modify_agent_control_scan_config agent_control_id="3b4be213-281f-49ee-b457-5a5f34f71510">'
                    b"<config_defaults><agent_defaults>"
                    b"<agent_control><retry>"
                    b"<attempts>6</attempts>"
                    b"<delay_in_seconds>60</delay_in_seconds>"
                    b"<max_jitter_in_seconds>10</max_jitter_in_seconds>"
                    b"</retry></agent_control>"
                    b"<agent_script_executor>"
                    b"<bulk_size>2</bulk_size>"
                    b"<bulk_throttle_time_in_ms>300</bulk_throttle_time_in_ms>"
                    b"<indexer_dir_depth>100</indexer_dir_depth>"
                    b'<scheduler_cron_time is_list="1"><item>'
                    b"<cron>0 */12 * * *</cron>"
                    b"<max_delay_seconds>30</max_delay_seconds>"
                    b"</item></scheduler_cron_time>"
                    b"</agent_script_executor>"
                    b"<heartbeat><interval_in_seconds>300</interval_in_seconds>"
                    b"<miss_until_inactive>1</miss_until_inactive></heartbeat>"
                    + expected_xml
                    + b"</agent_defaults><agent_control_defaults>"
                    b"<update_to_latest>0</update_to_latest>"
                    b"</agent_control_defaults></config_defaults>"
                    b"</modify_agent_control_scan_config>"
                )
                self.assertEqual(config, unchanged)

    def test_modify_agent_control_scan_config_invalid_file_search_raises(self):
        agent_config = {
            "agent_control": {
                "retry": {
                    "attempts": 6,
                    "delay_in_seconds": 60,
                    "max_jitter_in_seconds": 10,
                }
            },
            "agent_script_executor": {
                "bulk_size": 2,
                "bulk_throttle_time_in_ms": 300,
                "indexer_dir_depth": 100,
                "scheduler_cron_time": [
                    {"cron": "0 */12 * * *", "max_delay_seconds": 30}
                ],
            },
            "heartbeat": {"interval_in_seconds": 300, "miss_until_inactive": 1},
        }

        invalid_values = (
            (None, RequiredArgument),
            ("not-a-mapping", RequiredArgument),
            ([], RequiredArgument),
            ({"excluded_paths": None}, InvalidArgumentType),
            ({"excluded_paths": "/opt/private"}, InvalidArgumentType),
            ({"excluded_paths": b"/opt/private"}, InvalidArgumentType),
            ({"excluded_paths": 42}, InvalidArgumentType),
            ({"excluded_paths": {"path": "/opt/private"}}, InvalidArgumentType),
            ({"excluded_paths": [42]}, InvalidArgumentType),
            ({"excluded_paths": [None]}, InvalidArgumentType),
            ({"excluded_paths": ["/opt/private", False]}, InvalidArgumentType),
        )
        for file_search, error in invalid_values:
            with self.subTest(file_search=file_search):
                config = deepcopy(agent_config)
                config["file_search"] = file_search
                with self.assertRaises(error):
                    self.gmp.modify_agent_control_scan_config(
                        "3b4be213-281f-49ee-b457-5a5f34f71510",
                        config={
                            "agent_defaults": config,
                            "agent_control_defaults": {
                                "update_to_latest": False
                            },
                        },
                    )
                self.connection.send.has_not_been_called()
