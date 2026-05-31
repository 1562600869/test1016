#!/usr/bin/env python3
import argparse
import sys

from handlers import (
    handle_add_pet,
    handle_checkin,
    handle_daily_log,
    handle_checkout,
    handle_current
)
from utils import validate_date


def main():
    parser = argparse.ArgumentParser(description='家庭宠物寄养管理系统')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    add_pet_parser = subparsers.add_parser('add-pet', help='添加宠物信息')
    add_pet_parser.add_argument('name', help='宠物名字')
    add_pet_parser.add_argument('--type', required=True, choices=['狗', '猫', '兔', '仓鼠', '鸟', '其他'], help='宠物类型')
    add_pet_parser.add_argument('--breed', required=True, help='品种')
    add_pet_parser.add_argument('--age', type=int, required=True, help='年龄')
    add_pet_parser.add_argument('--owner', required=True, help='主人姓名')
    add_pet_parser.add_argument('--phone', required=True, help='联系电话')

    checkin_parser = subparsers.add_parser('checkin', help='宠物入住登记')
    checkin_parser.add_argument('pet_id', help='宠物ID')
    checkin_parser.add_argument('--date', required=True, help='入住日期 YYYY-MM-DD')
    checkin_parser.add_argument('--pickup-date', required=True, help='预计接走日期 YYYY-MM-DD')
    checkin_parser.add_argument('--daily-fee', type=int, required=True, help='日费（整数分）')

    daily_log_parser = subparsers.add_parser('daily-log', help='记录每日情况')
    daily_log_parser.add_argument('pet_id', help='宠物ID')
    daily_log_parser.add_argument('--date', required=True, help='日期 YYYY-MM-DD')
    daily_log_parser.add_argument('--food', required=True, help='饮食情况')
    daily_log_parser.add_argument('--behavior', required=True, help='行为表现')
    daily_log_parser.add_argument('--mood', required=True, choices=['开心', '正常', '焦虑', '生病'], help='心情状态')

    checkout_parser = subparsers.add_parser('checkout', help='办理离店结算')
    checkout_parser.add_argument('pet_id', help='宠物ID')

    subparsers.add_parser('current', help='查看当前在住宠物')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == 'add-pet':
        handle_add_pet(args.name, args.type, args.breed, args.age, args.owner, args.phone)
    elif args.command == 'checkin':
        if not validate_date(args.date) or not validate_date(args.pickup_date):
            print('错误：日期格式无效，请使用 YYYY-MM-DD 格式')
            sys.exit(1)
        handle_checkin(args.pet_id, args.date, args.pickup_date, args.daily_fee)
    elif args.command == 'daily-log':
        if not validate_date(args.date):
            print('错误：日期格式无效，请使用 YYYY-MM-DD 格式')
            sys.exit(1)
        handle_daily_log(args.pet_id, args.date, args.food, args.behavior, args.mood)
    elif args.command == 'checkout':
        handle_checkout(args.pet_id)
    elif args.command == 'current':
        handle_current()


if __name__ == '__main__':
    main()
