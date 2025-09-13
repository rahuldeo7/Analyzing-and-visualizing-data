def summarize_dataframe(df):
    summary = {
        'columns': list(df.columns),
        'dtypes': df.dtypes.astype(str).to_dict(),
        'sample': df.head(3).to_dict(orient='records'),
        'describe': df.describe().to_dict()
    }
    return summary
