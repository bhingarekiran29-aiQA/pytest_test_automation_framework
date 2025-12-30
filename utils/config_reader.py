import yaml

def load_config(env):
    with open(f"config/{env}.yaml") as f:
        return yaml.safe_load(f)
