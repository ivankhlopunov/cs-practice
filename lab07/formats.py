import json

def csv_to_records(text: str) -> list[dict]:
    if not text.strip():
        return []
    
    lines = text.strip().splitlines()
    captions = [item.strip() for item in lines[0].split(",")]
    
    records = []
    
    for line in lines[1:]:
        if not line.strip():
            continue
        
        values = [item.strip() for item in line.split(",")]
        record = {}
        
        for key, value in zip(captions, values):
            record[key.strip()] = value.strip()
            
        records.append(record)
        
    return records


def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_key = None
    
    for line in lines:
        line = line.split("#")[0].strip()
        
        if not line:
            continue
        
        if line.startswith("- "):
            if current_list is not None:
                settings[current_list].append(line[2:].strip())
                
        elif ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            
            if value == "":
                settings[key] = []
                current_list = key
                
            elif value.isdigit():
                settings[key] = int(value)
                current_list = None
                
            elif value.replace(".", "", 1).replace(".", "", 1).isdigit():
                settings[key] = float(value.replace(",", "."))
                current_list = None
                
            elif value.lower() in ("true", "yes"):
                settings[key] = True
                current_list = None
                
            elif value.lower() in ("false", "no"):
                settings[key] = False
                current_list = None
                
            else:
                settings[key] = value
                current_list = None
                
    return settings


def merge_by_key(rows: list[dict], extra: dict, key: str = id) -> list[dict]:
    result = []
    
    for row in rows:
        new_row = extra.get(row.get(key), {}).copy()
        new_row.update(row)
        result.append(new_row)
        
    return result


def records_to_json(records: list[dict]) -> str:
   return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
