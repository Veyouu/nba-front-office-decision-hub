"""Record independently checked venue outliers; never change source records."""
import csv
from pathlib import Path

INPUT = Path('data/processed/venue/venue_outlier_review.csv')
OUTPUT = Path('data/processed/venue/special_venue_evidence.csv')
EVIDENCE = {
    '0022200439': ('Arena Ciudad de Mexico', 'Mexico City', 'https://www.nba.com/news/spurs-heat-meet-in-nba-mexico-city-game-in-2022'),
    '0022200635': ('Alamodome', 'San Antonio', 'https://statsdmz.nba.com/pdfs/20230113/20230113_GSWSAS.pdf'),
    '0022201199': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20230406/20230406_PORSAS_book.pdf'),
    '0022201214': ('Moody Center', 'Austin', 'https://www.nba.com/game/min-vs-sas-0022201214'),
    '0022301229': ('T-Mobile Arena', 'Las Vegas', 'https://statsdmz.nba.com/pdfs/20231207/20231207_INDMIL.pdf'),
    '0022301230': ('T-Mobile Arena', 'Las Vegas', 'https://statsdmz.nba.com/pdfs/20231207/20231207_NOPLAL.pdf'),
    '0022300965': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20240315/20240315_DENSAS.pdf'),
    '0022300981': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20240317/20240317_BKNSAS.pdf'),
    '0022400795': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20250220/20250220_PHXSAS.pdf'),
    '0022400802': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20250221/20250221_DETSAS.pdf'),
    '0022500798': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20260219/20260219_PHXSAS_book.pdf'),
    '0022500815': ('Moody Center', 'Austin', 'https://statsdmz.nba.com/pdfs/20260221/20260221_SACSAS.pdf'),
}


def main():
    with INPUT.open(newline='', encoding='utf8') as f:
        rows = [r for r in csv.DictReader(f) if r['status'] == 'unusual_venue_needs_review']
    if {r['nba_game_id'] for r in rows} != set(EVIDENCE):
        raise ValueError('Evidence IDs do not exactly cover the outlier queue')
    for r in rows:
        venue, city, url = EVIDENCE[r['nba_game_id']]
        if (r['source_venue'], r['source_city']) != (venue, city):
            raise ValueError(f'Venue mismatch: {r["nba_game_id"]}')
        r.update(official_venue=venue, official_city=city, official_evidence=url,
                 status='venue_corroborated_neutral_definition_open')
    with OUTPUT.open('x', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print('Venue corroborated for', len(rows), 'unusual-site games; neutral definition still requires review.')


if __name__ == '__main__':
    main()
