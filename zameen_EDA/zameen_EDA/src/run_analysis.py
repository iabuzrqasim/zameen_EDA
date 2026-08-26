from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


SRC_DIR = Path(__file__).parent


def _load_module(filename):
    module_name = Path(filename).stem.replace('-', '_')
    spec = spec_from_file_location(module_name, SRC_DIR / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


loading = _load_module('02_data_loading.py')
missing_values = _load_module('03_missing_values.py')
cleaning = _load_module('04_data_cleaning.py')
features = _load_module('05_feature_engineering.py')
analysis = _load_module('06_analysis.py')


def run(dataset_path, visuals_dir):
    raw_data = loading.load_raw_data(dataset_path)
    data = loading.prepare_data(raw_data)
    print(f'Raw shape: {raw_data.shape}; selected shape: {data.shape}')
    print(missing_values.missing_value_report(data).to_string())
    data = missing_values.treat_missing_values(data)
    data = cleaning.clean_data(data)
    data = features.engineer_features(data)
    saved_files = analysis.create_visualizations(data, visuals_dir)
    print(f'Final shape: {data.shape}')
    print(f'Saved {len(saved_files)} visualizations to {visuals_dir}')
    return data


if __name__ == '__main__':
    project_root = Path(__file__).parents[1]
    dataset = Path(sys.argv[1]) if len(sys.argv) > 1 else (
        project_root / 'data' / 'raw' / 'scraped_zameen_data.xlsx'
    )
    run(dataset, project_root / 'visuals')
