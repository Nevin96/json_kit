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