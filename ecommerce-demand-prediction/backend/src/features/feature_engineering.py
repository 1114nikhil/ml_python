def create_features(df):
    df['day_of_week'] = df['day_of_week']
    df['is_weekend'] = df['is_weekend']
    return df