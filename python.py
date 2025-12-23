import pandas as pd
import matplotlib.pyplot as plt
import psycopg2
from psycopg2 import Error

try:
    # 1. Connect to your Spotify Database
    conn = psycopg2.connect(
        dbname="spotify", 
        user="postgres", 
        password="saloni", 
        host="localhost"
    )

    # 2. Viral Potential Query
    # Identifying tracks that are more popular than the artist's general fame
    query = """
    SELECT 
        track_name, 
        artist_name, 
        track_popularity, 
        artist_popularity,
        (track_popularity - artist_popularity) AS viral_gap
    FROM spotify_tracks
    WHERE track_popularity > 50 
    ORDER BY viral_gap DESC
    LIMIT 10;
    """

    # 3. Load into Pandas
    df = pd.read_sql_query(query, conn)

    if df.empty:
        print("No data found. Check your table name and filters.")
    else:
        # 4. Create the Visualization
        plt.figure(figsize=(12, 7))
        bars = plt.bar(df['track_name'], df['viral_gap'], color='#1DB954') # Spotify Green
        
        # Add labels and styling
        plt.title('Top 10 Viral Sleeper Hits (Viral Gap Analysis)', fontsize=14, fontweight='bold')
        plt.ylabel('Viral Gap (Track Pop - Artist Pop)', fontsize=12)
        plt.xlabel('Track Name', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.axhline(0, color='black', linewidth=0.8) # Baseline
        
        # Add grid for readability
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        # 5. Save for GitHub README
        # 'bbox_inches' ensures no labels are cut off in the saved file
        plt.tight_layout()
        plt.savefig('viral_potential_chart.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Chart 'viral_potential_chart.png' generated successfully!")

except (Exception, Error) as error:
    print("Error while connecting to PostgreSQL:", error)

finally:
    if conn:
        conn.close()