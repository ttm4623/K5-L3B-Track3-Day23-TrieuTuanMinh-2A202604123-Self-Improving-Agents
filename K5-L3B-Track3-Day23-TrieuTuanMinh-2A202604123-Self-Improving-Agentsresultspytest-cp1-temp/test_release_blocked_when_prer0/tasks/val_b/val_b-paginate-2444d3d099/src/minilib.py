def paginate_log_lines_2444d3d099(items, offset=0, size=85):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
