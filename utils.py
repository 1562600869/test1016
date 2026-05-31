#!/usr/bin/env python3
import re
from datetime import datetime


PET_TYPES = {'狗', '猫', '兔', '仓鼠', '鸟', '其他'}
MOODS = {'开心', '正常', '焦虑', '生病'}


def validate_pet_type(pet_type):
    return pet_type in PET_TYPES


def validate_mood(mood):
    return mood in MOODS


def validate_daily_fee(fee):
    return isinstance(fee, int) and fee > 0


def validate_date(date_str):
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, date_str):
        return False
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def calculate_days(start_date, end_date):
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    delta = end - start
    return delta.days + 1


def format_fee(cents):
    yuan = cents / 100
    return f'¥{yuan:.2f}'
