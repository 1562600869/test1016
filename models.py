#!/usr/bin/env python3
import json
import os
from pathlib import Path


DATA_FILE = Path.home() / '.home_kennel.json'


def init_data():
    if not DATA_FILE.exists():
        data = {
            'pets': {},
            'checkins': {},
            'daily_logs': {},
            'next_pet_id': 1
        }
        save_data(data)
    return load_data()


def load_data():
    if not DATA_FILE.exists():
        return init_data()
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_pet(name, pet_type, breed, age, owner, phone):
    data = load_data()
    pet_id = str(data['next_pet_id'])
    data['pets'][pet_id] = {
        'id': pet_id,
        'name': name,
        'type': pet_type,
        'breed': breed,
        'age': age,
        'owner': owner,
        'phone': phone
    }
    data['next_pet_id'] += 1
    save_data(data)
    return pet_id


def get_pet(pet_id):
    data = load_data()
    return data['pets'].get(pet_id)


def get_all_pets():
    data = load_data()
    return data['pets']


def add_checkin(pet_id, checkin_date, pickup_date, daily_fee):
    data = load_data()
    data['checkins'][pet_id] = {
        'pet_id': pet_id,
        'checkin_date': checkin_date,
        'pickup_date': pickup_date,
        'daily_fee': daily_fee,
        'checked_out': False
    }
    save_data(data)


def get_checkin(pet_id):
    data = load_data()
    return data['checkins'].get(pet_id)


def get_active_checkins():
    data = load_data()
    return {k: v for k, v in data['checkins'].items() if not v['checked_out']}


def update_checkin(pet_id, checkin_data):
    data = load_data()
    if pet_id in data['checkins']:
        data['checkins'][pet_id].update(checkin_data)
        save_data(data)


def add_daily_log(pet_id, date, food, behavior, mood):
    data = load_data()
    if pet_id not in data['daily_logs']:
        data['daily_logs'][pet_id] = {}
    data['daily_logs'][pet_id][date] = {
        'date': date,
        'food': food,
        'behavior': behavior,
        'mood': mood
    }
    save_data(data)


def get_daily_logs(pet_id):
    data = load_data()
    return data['daily_logs'].get(pet_id, {})
