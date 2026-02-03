"""
TALKIE CONFIGURATION MANAGEMENT
JSON-based configuration system for advanced settings
"""

import json
import os
from pathlib import Path
from typing import Any, Dict

class ConfigManager:
    """Manage Talkie configuration and settings"""
    
    CONFIG_FILE = "talkie_config.json"
    
    DEFAULT_CONFIG = {
        "gesture_collection": {
            "samples_per_gesture": 100,
            "confidence_threshold": 0.7,
            "frame_skip": 1,
            "resolution": "640x480",
            "flip_camera": True
        },
        "model_training": {
            "algorithm": "RandomForest",
            "test_split": 0.2,
            "random_state": 42,
            "hyperparameters": {
                "RandomForest": {
                    "n_estimators": 100,
                    "max_depth": 20,
                    "min_samples_split": 5
                },
                "SVM": {
                    "kernel": "rbf",
                    "C": 1.0,
                    "gamma": "scale"
                }
            },
            "cross_validation": False,
            "cv_folds": 5
        },
        "recognition": {
            "buffer_size": 10,
            "smoothing": True,
            "display_confidence": True,
            "min_confidence": 0.6,
            "fps_limit": 30
        },
        "tts": {
            "enabled": True,
            "rate": 150,
            "volume": 1.0,
            "engine": "default"
        },
        "ui": {
            "theme": "cyan",
            "show_stats": True,
            "progress_bars": True
        },
        "logging": {
            "enabled": True,
            "log_file": "talkie_session.log",
            "log_level": "INFO"
        },
        "performance": {
            "max_memory_mb": 512,
            "num_threads": 4,
            "gpu_enabled": False
        },
        "advanced": {
            "gesture_sequences": False,
            "multi_hand": False,
            "hand_pose_estimation": False,
            "body_detection": False
        }
    }
    
    def __init__(self):
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}. Using defaults.")
                return self.DEFAULT_CONFIG.copy()
        else:
            self.save_config(self.DEFAULT_CONFIG)
            return self.DEFAULT_CONFIG.copy()
    
    def save_config(self, config: Dict[str, Any] = None):
        """Save configuration to file"""
        config = config or self.config
        try:
            with open(self.CONFIG_FILE, 'w') as f:
                json.dump(config, f, indent=2)
            print(f"✓ Configuration saved to {self.CONFIG_FILE}")
        except Exception as e:
            print(f"✗ Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value using dot notation (e.g., 'model.algorithm')"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default
    
    def set(self, key: str, value: Any):
        """Set configuration value using dot notation"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()
    
    def get_section(self, section: str) -> Dict[str, Any]:
        """Get entire configuration section"""
        return self.config.get(section, {})
    
    def set_section(self, section: str, values: Dict[str, Any]):
        """Update entire configuration section"""
        self.config[section].update(values)
        self.save_config()
    
    def reset_to_defaults(self):
        """Reset configuration to defaults"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save_config()
    
    def print_config(self):
        """Pretty print configuration"""
        import json
        print(json.dumps(self.config, indent=2))

# Global config instance
config = ConfigManager()

if __name__ == "__main__":
    config.print_config()
