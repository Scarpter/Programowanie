from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).parent.parent.parent  # ROOT/src/polliradar/

RAW_DATA_PATH = ROOT / 'data/raw'

# for file in RAW_DATA_PATH.glob('*.csv'):
#     print(file.name)

file_names = map(lambda x: x.name, RAW_DATA_PATH.glob('*.csv'))

def _match_filenames(filename:str) -> tuple[str, str, str]:
    match = re.fullmatch(r'(.*)_(\d)_(\d).csv',filename)
    return filename, match.group(1), match.group(2), match.group(3)

metadata= map(_match_filenames, file_names)
metadata_df=pd.DataFrame.from_records(metadata)
metadata_df.columns = ['genus', 'subject_id', 'measurement_id']

print(metadata_df.head())
print(metadata_df.groupby(['genus', 'subject_id']).count())
print(metadata_df[['genus','subject_id']].drop_duplicates().groupby('genus').count())

