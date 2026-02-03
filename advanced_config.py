"""
TALKIE CONFIGURATION SYSTEM
Manage settings and preferences
"""
import json
import os
from datetime import datetime

class Config:
    """Configuration management"""
    
    DEFAULT_CONFIG = {
        'general': {
            'app_name': 'Talkie Advanced',
            'version': '2.0',
            'debug_mode': False
        },
        'detection': {
            'min_confidence': 0.7,
            'max_hands': 1,
            'static_image_mode': False
        },
        'recognition': {
            'buffer_size': 10,
            'enable_smoothing': True,
            'confidence_threshold': 0.5
        },
        'tts': {
            'enabled': True,
            'rate': 150,
            'volume': 1.0
        },
        'training': {
            'test_size': 0.2,
            'random_state': 42,
            'default_model': 'RandomForest',
            'n_estimators': 100
        },
        'paths': {
            'data_dir': 'data',
            'models_dir': 'models',
            'logs_dir': 'logs',
            'config_dir': 'config'
        },
        'performance': {
            'show_fps': True,
            'log_performance': True,
            'max_fps': 30
        }
    }
    
    def __init__(self, config_file='config/talkie_config.json'):
        self.config_file = config_file
        self.config = self._load_config()
    
    def _load_config(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except:
                return self.DEFAULT_CONFIG.copy()
        
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
        self._save_config()
        return self.DEFAULT_CONFIG.copy()
    
    def _save_config(self):
        """Save configuration to file"""
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key, default=None):
        """Get config value"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default
    
    def set(self, key, value):
        """Set config value"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self._save_config()
    
    def get_section(self, section):
        """Get entire section"""
        return self.config.get(section, {})
    
    def reset_to_defaults(self):
        """Reset to default configuration"""
        self.config = self.DEFAULT_CONFIG.copy()
        self._save_config()

class ProfileManager:
    """Manage user profiles"""
    
    def __init__(self, profiles_dir='profiles'):
        self.profiles_dir = profiles_dir
        os.makedirs(profiles_dir, exist_ok=True)
    
    def create_profile(self, name, description=''):
        """Create new profile"""
        profile = {
            'name': name,
            'description': description,
            'created': datetime.now().isoformat(),
            'gestures': [],
            'models': [],
            'settings': {}
        }
        
        filename = os.path.join(self.profiles_dir, f'{name}.json')
        with open(filename, 'w') as f:
            json.dump(profile, f, indent=2)
        
        return profile
    
    def load_profile(self, name):
        """Load profile"""
        filename = os.path.join(self.profiles_dir, f'{name}.json')
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
        return None
    
    def list_profiles(self):
        """List all profiles"""
        profiles = []
        for file in os.listdir(self.profiles_dir):
            if file.endswith('.json'):
                name = file[:-5]
                profile = self.load_profile(name)
                if profile:
                    profiles.append(profile)
        return profiles
    
    def delete_profile(self, name):
        """Delete profile"""
        filename = os.path.join(self.profiles_dir, f'{name}.json')
        if os.path.exists(filename):
            os.remove(filename)
            return True
        return False
    
    def add_gesture_to_profile(self, profile_name, gesture_name):
        """Add gesture to profile"""
        profile = self.load_profile(profile_name)
        if profile and gesture_name not in profile['gestures']:
            profile['gestures'].append(gesture_name)
            filename = os.path.join(self.profiles_dir, f'{profile_name}.json')
            with open(filename, 'w') as f:
                json.dump(profile, f, indent=2)
            return True
        return False

class PresetManager:
    """Manage preset configurations"""
    
    PRESETS = {
        'high_accuracy': {
            'detection.min_confidence': 0.9,
            'recognition.buffer_size': 15,
            'training.test_size': 0.1
        },
        'fast_recognition': {
            'detection.min_confidence': 0.5,
            'recognition.buffer_size': 5,
            'performance.max_fps': 60
        },
        'balanced': {
            'detection.min_confidence': 0.7,
            'recognition.buffer_size': 10,
            'performance.max_fps': 30
        },
        'power_saving': {
            'detection.min_confidence': 0.6,
            'recognition.buffer_size': 8,
            'performance.max_fps': 15
        }
    }
    
    @staticmethod
    def apply_preset(config, preset_name):
        """Apply preset to configuration"""
        if preset_name not in PresetManager.PRESETS:
            return False
        
        preset = PresetManager.PRESETS[preset_name]
        for key, value in preset.items():
            config.set(key, value)
        
        return True
    
    @staticmethod
    def list_presets():
        """List available presets"""
        return list(PresetManager.PRESETS.keys())
