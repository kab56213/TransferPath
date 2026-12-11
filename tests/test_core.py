import pandas as pd
from src.ranking import calculate_match_score, rank_schools
from src.data_cleaning import clean_school_data
from src.transfer_requirements import analyze_readiness


def test_perfect_score():
    assert calculate_match_score(dict(net_price=10000,state='VA',completion_rate=1,median_earnings_10yr=80000),dict(budget=10000,state='VA')) == 100


def test_missing_data():
    assert calculate_match_score({},dict(budget=10000,state='VA')) == 15


def test_ranking_order():
    schools = pd.DataFrame([dict(name='A',net_price=30000),dict(name='B',net_price=10000)])
    assert rank_schools(schools,dict(budget=10000)).iloc[0]['name'] == 'B'


def test_cleaning():
    assert clean_school_data({'school.ownership':1})['ownership'] == 'Public'
    assert clean_school_data({})['net_price'] is None


def test_readiness():
    result = analyze_readiness('Cornell', {'calculus-2':'completed','calculus-3':'planned'})
    assert result['readiness_percent'] == 25
    assert result['accounted_for_percent'] == 50


def test_unavailable():
    assert not analyze_readiness('Virginia Tech', {})['available']
    assert not analyze_readiness('Unknown', {})['available']
