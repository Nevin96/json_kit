

def apply_filters(rows,params:dict):
    filtered = rows

    for key,val in params.items():
        if key.startswith('_'):
            continue
        filtered = [
            row for row in filtered
            if str(row.get(key)) == val
        ]
    return filtered
def apply_sorting(rows,params:dict):
    sort_key = params.get('_sort')
    if not sort_key:
        return rows
    order = params.get('_order','asc').lower()
    reverse = order=='desc'
    try:
        return sorted(
            rows,
            key = lambda row: row.get(sort_key),
            reverse=reverse
        )
    except Exception:
        return rows

def apply_pagination(rows,params: dict):
    try:
        page = int(params.get('_page',1))
        limit = int(params.get('_limit',len(rows)))
    except ValueError:
        return rows
    start = (page - 1) * limit
    end = start + limit
    return rows[start:end]
def apply_expand(rows,db,params:dict):
    expand = params.get('_expand')
    if not expand:
        return rows
    expanded_row = []
    for row in rows:
        new_row = row.copy()
        fk = f"{expand}_id"
        if fk in row:
            related_table = expand + "s"
            related = db.get_by_id(related_table,row[fk])
            new_row[expand] = related
        expanded_row.append(new_row)
    return expanded_row
def apply_fields(rows,params:dict):
    fields = params.get('_fields')
    if not fields:
        return rows
    field_list = [f.strip() for f in fields.split(',')]
    projected = []
    for row in rows:
        projected.append({
            key : row[key] 
            for key in field_list
            if key in row
            })
    return projected
    
    