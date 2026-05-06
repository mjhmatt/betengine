-- ============================================================
-- LESSON: SQL Essentials
-- ============================================================
-- Run these in psql:
--   docker exec -it betengine-db psql -U betengine
-- Copy-paste each section and observe the results.
-- ============================================================

-- PART 1: CREATE TABLES
-- ============================================================

CREATE TABLE teams (
    id SERIAL PRIMARY KEY,           -- Auto-incrementing integer
    name VARCHAR(100) NOT NULL UNIQUE,
    league VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE matches (
    id SERIAL PRIMARY KEY,
    home_team_id INTEGER REFERENCES teams(id),
    away_team_id INTEGER REFERENCES teams(id),
    home_goals INTEGER DEFAULT 0,
    away_goals INTEGER DEFAULT 0,
    status VARCHAR(20) DEFAULT 'upcoming',
    kickoff TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE bets (
    id SERIAL PRIMARY KEY,
    match_id INTEGER REFERENCES matches(id),
    user_name VARCHAR(50) NOT NULL,
    prediction VARCHAR(20) NOT NULL,
    stake DECIMAL(10,2) NOT NULL CHECK (stake > 0),
    odds DECIMAL(6,2) NOT NULL CHECK (odds > 1),
    status VARCHAR(20) DEFAULT 'pending',
    placed_at TIMESTAMP DEFAULT NOW()
);

-- Check: \dt should now show 3 tables

-- PART 2: INSERT DATA
-- ============================================================

INSERT INTO teams (name, league) VALUES
    ('Arsenal', 'Premier League'),
    ('Chelsea', 'Premier League'),
    ('Liverpool', 'Premier League'),
    ('Man City', 'Premier League'),
    ('Barcelona', 'La Liga'),
    ('Real Madrid', 'La Liga');

INSERT INTO matches (home_team_id, away_team_id, status, kickoff) VALUES
    (1, 2, 'finished', '2026-05-01 15:00:00'),
    (3, 4, 'finished', '2026-05-01 17:30:00'),
    (5, 6, 'upcoming', '2026-05-15 20:00:00');

-- Set scores for finished matches
UPDATE matches SET home_goals = 3, away_goals = 1 WHERE id = 1;
UPDATE matches SET home_goals = 2, away_goals = 2 WHERE id = 2;

INSERT INTO bets (match_id, user_name, prediction, stake, odds) VALUES
    (1, 'punter1', 'HOME_WIN', 50.00, 2.10),
    (1, 'punter2', 'DRAW', 30.00, 3.50),
    (2, 'punter1', 'DRAW', 25.00, 3.20);

-- PART 3: SELECT (Reading Data)
-- ============================================================

-- All teams
SELECT * FROM teams;

-- Just names and leagues
SELECT name, league FROM teams;

-- Filter with WHERE
SELECT * FROM teams WHERE league = 'Premier League';

-- Count
SELECT COUNT(*) FROM teams;

-- PART 4: JOINs (The Important Bit)
-- ============================================================

-- Get match details with team names
SELECT
    m.id,
    t1.name AS home_team,
    t2.name AS away_team,
    m.home_goals,
    m.away_goals,
    m.status
FROM matches m
JOIN teams t1 ON m.home_team_id = t1.id
JOIN teams t2 ON m.away_team_id = t2.id;

-- Get all bets with match and team info
SELECT
    b.id AS bet_id,
    b.user_name,
    t1.name AS home,
    t2.name AS away,
    b.prediction,
    b.stake,
    b.odds,
    b.stake * b.odds AS potential_payout
FROM bets b
JOIN matches m ON b.match_id = m.id
JOIN teams t1 ON m.home_team_id = t1.id
JOIN teams t2 ON m.away_team_id = t2.id;

-- PART 5: Aggregation
-- ============================================================

-- Total staked per user
SELECT user_name, COUNT(*) AS total_bets, SUM(stake) AS total_staked
FROM bets
GROUP BY user_name;
