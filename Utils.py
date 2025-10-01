#!/usr/bin/env python
# coding: utf-8

# In[1]:


# utils.py
import csv, json
from datetime import datetime

def log_result(csv_path, query_name, payload):
    """(xvi) Append results to a CSV log without overwriting previous entries."""
    with open(csv_path, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        # store JSON so complex objects (lists/dicts) are preserved
        w.writerow([datetime.now().isoformat(timespec='seconds'), query_name, json.dumps(payload, ensure_ascii=False)])

