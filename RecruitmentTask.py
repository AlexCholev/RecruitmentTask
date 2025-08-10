# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 21:45:23 2025

@author: CholewinAM
"""

import pandas as pd
import re
# from solution import add_virtual_column

# Compile regex once outside the function for performance
_COL_NAME_RE = re.compile(r'^[A-Za-z_]+$')
_ROLE_RE = re.compile(r'^[A-Za-z0-9_+\-* ()]+$')

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # Validate column names
    for col in df.columns:
        if not _COL_NAME_RE.match(str(col)):
            return pd.DataFrame([])
    
    # Validate role string
    if not _ROLE_RE.match(role):
        return pd.DataFrame([])
    
    # Extract tokens that look like variables and check if all exist
    for token in re.findall(r'[A-Za-z_]+', role):
        if token not in df.columns:
            return pd.DataFrame([])
    
    # Compute the new column
    try:
        result_df = df.copy()
        result_df[new_column] = result_df.eval(role)
        return result_df
    except Exception:
        return pd.DataFrame([])


