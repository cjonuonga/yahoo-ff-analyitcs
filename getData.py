import pandas as pd

# Process each season
all_standings = []

for year in [23, 24, 25]:
    print(f"\n📊 Processing 20{year}...")
    
    # Read matchup data
    matchup_data = pd.read_csv(f"seasonrecord{year}.csv")
    
    # Calculate wins, losses, and total points per manager
    df = matchup_data.groupby('manager').agg({
        'win': lambda x: (x == True).sum(),  # Count wins
        'points': 'sum'  # Sum all points
    }).reset_index()
    
    # Rename columns
    df.columns = ['manager', 'wins', 'total_points']
    
    # Calculate losses
    total_games = matchup_data['week'].nunique()
    df['losses'] = total_games - df['wins']
    
    # Add season
    df['season'] = 2000 + year
    
    # Reorder columns
    df = df[['manager', 'season', 'wins', 'losses', 'total_points']]
    
    # Append to list
    all_standings.append(df)
    
    # Save individual file
    df.to_csv(f'standings{year}.csv', index=False)
    print(f"  ✅ {len(df)} managers")
    print(df.sort_values('wins', ascending=False).to_string(index=False))

# Combine all seasons
combined = pd.concat(all_standings, ignore_index=True)
combined.to_csv('all_standings.csv', index=False)

print("\n🎉 All standings files created!")
print(f"\nTotal records: {len(combined)}")