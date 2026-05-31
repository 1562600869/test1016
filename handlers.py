#!/usr/bin/env python3
from datetime import datetime

from models import (
    add_pet,
    get_pet,
    add_checkin,
    get_checkin,
    update_checkin,
    get_active_checkins,
    add_daily_log,
    get_daily_logs
)
from utils import calculate_days, format_fee, validate_pet_type, validate_mood, validate_daily_fee


def handle_add_pet(name, pet_type, breed, age, owner, phone):
    if not validate_pet_type(pet_type):
        print(f'错误：宠物类型无效，只能是：狗/猫/兔/仓鼠/鸟/其他')
        return
    pet_id = add_pet(name, pet_type, breed, age, owner, phone)
    print(f'宠物添加成功！')
    print(f'ID: {pet_id}')
    print(f'名字: {name}')
    print(f'类型: {pet_type}')
    print(f'品种: {breed}')
    print(f'年龄: {age}岁')
    print(f'主人: {owner}')
    print(f'电话: {phone}')


def handle_checkin(pet_id, checkin_date, pickup_date, daily_fee):
    if not validate_daily_fee(daily_fee):
        print(f'错误：日费必须是正整数')
        return

    pet = get_pet(pet_id)
    if not pet:
        print(f'错误：找不到 ID 为 {pet_id} 的宠物')
        return

    existing_checkin = get_checkin(pet_id)
    if existing_checkin and not existing_checkin['checked_out']:
        print(f'错误：宠物 {pet["name"]} 已在住')
        return

    add_checkin(pet_id, checkin_date, pickup_date, daily_fee)
    print(f'宠物入住登记成功！')
    print(f'宠物: {pet["name"]} ({pet["type"]})')
    print(f'入住日期: {checkin_date}')
    print(f'预计接走日期: {pickup_date}')
    print(f'日费: {format_fee(daily_fee)}')


def handle_daily_log(pet_id, date, food, behavior, mood):
    if not validate_mood(mood):
        print(f'错误：心情状态无效，只能是：开心/正常/焦虑/生病')
        return

    pet = get_pet(pet_id)
    if not pet:
        print(f'错误：找不到 ID 为 {pet_id} 的宠物')
        return

    checkin = get_checkin(pet_id)
    if not checkin or checkin['checked_out']:
        print(f'错误：宠物 {pet["name"]} 未在住')
        return

    add_daily_log(pet_id, date, food, behavior, mood)
    print(f'每日日志记录成功！')
    print(f'宠物: {pet["name"]}')
    print(f'日期: {date}')
    print(f'饮食: {food}')
    print(f'行为: {behavior}')
    print(f'心情: {mood}')


def handle_checkout(pet_id):
    pet = get_pet(pet_id)
    if not pet:
        print(f'错误：找不到 ID 为 {pet_id} 的宠物')
        return

    checkin = get_checkin(pet_id)
    if not checkin:
        print(f'错误：宠物 {pet["name"]} 没有入住记录')
        return

    if checkin['checked_out']:
        checkout_date = checkin.get('checkout_date', '未知日期')
        print(f'该宠物已于 {checkout_date} 办理离店')
        return

    checkin_date = checkin['checkin_date']
    today = datetime.now().strftime('%Y-%m-%d')
    days = calculate_days(checkin_date, today)
    daily_fee = checkin['daily_fee']
    total_fee = days * daily_fee

    update_checkin(pet_id, {'checked_out': True, 'checkout_date': today, 'total_fee': total_fee})

    print(f'宠物离店结算完成！')
    print(f'宠物: {pet["name"]}')
    print(f'主人: {pet["owner"]}')
    print(f'入住日期: {checkin_date}')
    print(f'离店日期: {today}')
    print(f'居住天数: {days}天')
    print(f'日费: {format_fee(daily_fee)}')
    print(f'总费用: {format_fee(total_fee)}')

    logs = get_daily_logs(pet_id)
    if logs:
        print(f'\n期间日志记录 ({len(logs)}条):')
        for date in sorted(logs.keys()):
            log = logs[date]
            print(f'  {date}: 心情[{log["mood"]}] - 饮食: {log["food"]} | 行为: {log["behavior"]}')


def handle_current():
    active_checkins = get_active_checkins()

    if not active_checkins:
        print('当前没有在住宠物')
        return

    print(f'当前在住宠物 ({len(active_checkins)}只):')
    print('-' * 60)

    for pet_id, checkin in active_checkins.items():
        pet = get_pet(pet_id)
        if pet:
            print(f'ID: {pet_id}')
            print(f'名字: {pet["name"]}')
            print(f'类型: {pet["type"]} | 品种: {pet["breed"]}')
            print(f'主人: {pet["owner"]} | 电话: {pet["phone"]}')
            print(f'入住日期: {checkin["checkin_date"]}')
            print(f'预计接走: {checkin["pickup_date"]}')
            print(f'日费: {format_fee(checkin["daily_fee"])}')

            logs = get_daily_logs(pet_id)
            if logs:
                print(f'日志记录: {len(logs)}条')
                latest_date = sorted(logs.keys())[-1]
                latest_log = logs[latest_date]
                print(f'最新状态 ({latest_date}): 心情[{latest_log["mood"]}]')
            print('-' * 60)
