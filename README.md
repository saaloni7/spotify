SQL Analysis: Identifying Viral Potential Tracks

To identify sleeper hits with high viral potential, SQL was used to compare individual track popularity against the overall popularity of the artist. This difference is referred to as the Viral Gap.

 Viral Gap Logic

Viral Gap = Track Popularity − Artist Popularity

A positive viral gap indicates a track performing better than the artist’s average popularity.

These tracks are strong candidates for organic growth and viral marketing campaigns.

SQL Queries Used:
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

Output Insight
This query returns the top 10 tracks where:

The song has significant popularity (track_popularity > 50)

The song outperforms the artist’s overall fame

Higher viral_gap values highlight hidden viral potential

Business Value

Helps marketing teams prioritize promotion budgets

Identifies emerging tracks before they peak

Supports data-driven playlist and campaign strategies
