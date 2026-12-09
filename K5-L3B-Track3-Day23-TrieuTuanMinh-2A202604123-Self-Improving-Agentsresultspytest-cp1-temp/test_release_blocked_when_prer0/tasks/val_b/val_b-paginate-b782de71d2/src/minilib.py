def paginate_log_lines_b782de71d2(items, offset=0, size=77):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
