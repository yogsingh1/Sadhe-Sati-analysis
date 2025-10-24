"""
SADE SATI CALCULATOR FOR NATIONS
================================
Calculate Sade Sati (7.5-year Saturn transit) periods for any country
Based on Vimshottari Dasha system (120-year cycle)

Usage: python sade_sati_calc.py
"""

from datetime import datetime, timedelta

def calculate_sade_sati_periods(formation_date, moon_sign_degrees=0):
    """
    Calculate Sade Sati periods for countries based on Saturn's 30-year cycle
    
    Parameters:
    formation_date: Country's independence/formation date (YYYY-MM-DD)
    moon_sign_degrees: Moon's position in degrees at formation (optional)
    
    Returns: Dictionary with Sade Sati periods
    """
    try:
        formation = datetime.strptime(formation_date, '%Y-%m-%d')
    except ValueError:
        return {"error": "Date format must be YYYY-MM-DD"}
    
    # Saturn takes approximately 30 years to complete one zodiac cycle
    # Sade Sati = 3 houses × 2.5 years each = 7.5 years
    saturn_cycle_years = 30
    sade_sati_duration_years = 7.5
    
    years_since_formation = (datetime.now() - formation).days / 365.25
    
    sade_sati_periods = []
    
    for cycle in range(5):
        sade_sati_start_year = formation.year + (cycle * saturn_cycle_years) + 12
        sade_sati_end_year = int(sade_sati_start_year + sade_sati_duration_years)
        
        current_year = datetime.now().year
        if sade_sati_end_year < current_year:
            status = "COMPLETED"
        elif sade_sati_start_year <= current_year <= sade_sati_end_year:
            status = "ONGOING"
        else:
            status = "FUTURE"
        
        period_data = {
            'cycle': cycle + 1,
            'start_year': sade_sati_start_year,
            'end_year': sade_sati_end_year,
            'period': f"{sade_sati_start_year}-{sade_sati_end_year}",
            'status': status,
            'duration_years': sade_sati_duration_years
        }
        
        sade_sati_periods.append(period_data)
    
    return {
        'country_formation_date': formation_date,
        'country_age_years': round(years_since_formation, 1),
        'saturn_cycle_years': saturn_cycle_years,
        'sade_sati_duration_years': sade_sati_duration_years,
        'sade_sati_periods': sade_sati_periods
    }

# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    print("\n" + "="*70)
    print("SADE SATI CALCULATOR FOR NATIONS")
    print("="*70)
    
    countries = {
        'India': '1947-08-15',
        'USA': '1776-07-04',
        'China (PRC)': '1949-10-01',
        'Israel': '1948-05-14',
        'Sri Lanka': '1948-02-04',
        'Russia (USSR)': '1922-12-30',
        'Germany': '1871-01-18',
        'Japan': '1947-05-03',
        'South Korea': '1948-08-15',
        'Pakistan': '1947-08-14'
    }
    
    for country, date in countries.items():
        result = calculate_sade_sati_periods(date)
        
        print(f"\n{country.upper()}")
        print(f"Formation: {date}")
        print(f"Age: {result['country_age_years']} years")
        print("Sade Sati Periods (Next 5 Cycles):")
        print("-" * 70)
        
        for period in result['sade_sati_periods'][:3]:
            status_symbol = "✓" if period['status'] == "COMPLETED" else "●" if period['status'] == "ONGOING" else "○"
            print(f"{status_symbol} Cycle {period['cycle']}: {period['period']} ({period['status']})")
    
    print("\n" + "="*70)
    print("LEGEND: ✓ = Completed | ● = Ongoing | ○ = Future")
    print("="*70)
    
    print("\n\nCALCULATE FOR YOUR OWN COUNTRY:")
    print("-" * 70)
    user_country = input("Enter country name: ").strip()
    user_date = input("Enter formation/independence date (YYYY-MM-DD): ").strip()
    
    if user_date:
        result = calculate_sade_sati_periods(user_date)
        if 'error' in result:
            print(f"Error: {result['error']}")
        else:
            print(f"\n{user_country.upper()} - SADE SATI PERIODS")
            print(f"Formation: {user_date}")
            print(f"Country Age: {result['country_age_years']} years\n")
            
            for period in result['sade_sati_periods'][:3]:
                status_symbol = "✓" if period['status'] == "COMPLETED" else "●" if period['status'] == "ONGOING" else "○"
                print(f"{status_symbol} Cycle {period['cycle']}: {period['period']} - {period['status']}")
    
    print("\n" + "="*70)
