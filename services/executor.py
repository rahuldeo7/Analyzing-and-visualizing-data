def run_code_safely(code_str, df):
    local_vars = {'df': df}
    try:
        exec(code_str, {}, local_vars)
        return local_vars
    except Exception as e:
        return {'error': str(e)}
