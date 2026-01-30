from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    status: str = raw_data.status
    tx_hash: str = raw_data.tx_hash
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "status": status,
        "tx_hash": tx_hash,
        "user_id": user_id,
        "asset_id": asset_id,
        "created_at": created_at,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    kyc_status: str = raw_data.kyc_status
    is_2fa_enabled: Union[int, float] = raw_data.is_2fa_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "created_at": created_at,
        "kyc_status": kyc_status,
        "password_hash": password_hash,
        "is_2fa_enabled": is_2fa_enabled,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    kyc_status: str = raw_data.kyc_status
    is_2fa_enabled: Union[int, float] = raw_data.is_2fa_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "created_at": created_at,
            "kyc_status": kyc_status,
            "password_hash": password_hash,
            "is_2fa_enabled": is_2fa_enabled,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_wallets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    wallets_one = query.first()

    wallets_one = (
        (
            wallets_one.to_dict()
            if hasattr(wallets_one, "to_dict")
            else vars(wallets_one)
        )
        if wallets_one
        else wallets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_one": wallets_one},
    }
    return res


async def post_wallets(
    request: Request,
    db: Session,
    raw_data: schemas.PostWallets,
):
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    available_balance: float = raw_data.available_balance
    locked_balance: float = raw_data.locked_balance
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "address": address,
        "user_id": user_id,
        "asset_id": asset_id,
        "created_at": created_at,
        "locked_balance": locked_balance,
        "available_balance": available_balance,
    }
    new_wallets = models.Wallets(**record_to_be_added)
    db.add(new_wallets)
    db.commit()
    db.refresh(new_wallets)
    wallets_inserted_record = new_wallets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_inserted_record": wallets_inserted_record},
    }
    return res


async def put_wallets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWalletsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    available_balance: float = raw_data.available_balance
    locked_balance: float = raw_data.locked_balance
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))
    wallets_edited_record = query.first()

    if wallets_edited_record:
        for key, value in {
            "id": id,
            "address": address,
            "user_id": user_id,
            "asset_id": asset_id,
            "created_at": created_at,
            "locked_balance": locked_balance,
            "available_balance": available_balance,
        }.items():
            setattr(wallets_edited_record, key, value)

        db.commit()

        db.refresh(wallets_edited_record)

        wallets_edited_record = (
            wallets_edited_record.to_dict()
            if hasattr(wallets_edited_record, "to_dict")
            else vars(wallets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_edited_record": wallets_edited_record},
    }
    return res


async def delete_wallets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wallets_deleted = record_to_delete.to_dict()
    else:
        wallets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_deleted": wallets_deleted},
    }
    return res


async def get_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrders,
):
    user_id: Union[int, float] = raw_data.user_id
    pair_symbol: str = raw_data.pair_symbol
    side: str = raw_data.side
    type: str = raw_data.type
    price: float = raw_data.price
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "side": side,
        "type": type,
        "price": price,
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "pair_symbol": pair_symbol,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrdersId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    pair_symbol: str = raw_data.pair_symbol
    side: str = raw_data.side
    type: str = raw_data.type
    price: float = raw_data.price
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "side": side,
            "type": type,
            "price": price,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "pair_symbol": pair_symbol,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res


async def post_assets(
    request: Request,
    db: Session,
    raw_data: schemas.PostAssets,
):
    symbol: str = raw_data.symbol
    name: str = raw_data.name
    is_crypto: Union[int, float] = raw_data.is_crypto
    withdrawal_fee: float = raw_data.withdrawal_fee
    min_deposit: float = raw_data.min_deposit
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "symbol": symbol,
        "is_crypto": is_crypto,
        "created_at": created_at,
        "min_deposit": min_deposit,
        "withdrawal_fee": withdrawal_fee,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def put_assets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAssetsId,
):
    id: Union[int, float] = raw_data.id
    symbol: str = raw_data.symbol
    name: str = raw_data.name
    is_crypto: Union[int, float] = raw_data.is_crypto
    withdrawal_fee: float = raw_data.withdrawal_fee
    min_deposit: float = raw_data.min_deposit
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "symbol": symbol,
            "is_crypto": is_crypto,
            "created_at": created_at,
            "min_deposit": min_deposit,
            "withdrawal_fee": withdrawal_fee,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()

        db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def get_kyc_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.KycProfiles)
    query = query.filter(and_(models.KycProfiles.id == id))

    kyc_profiles_one = query.first()

    kyc_profiles_one = (
        (
            kyc_profiles_one.to_dict()
            if hasattr(kyc_profiles_one, "to_dict")
            else vars(kyc_profiles_one)
        )
        if kyc_profiles_one
        else kyc_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kyc_profiles_one": kyc_profiles_one},
    }
    return res


async def post_kyc_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostKycProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    document_type: str = raw_data.document_type
    document_id_hash: str = raw_data.document_id_hash
    verification_date: str = convert_to_datetime(raw_data.verification_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "document_type": document_type,
        "document_id_hash": document_id_hash,
        "verification_date": verification_date,
    }
    new_kyc_profiles = models.KycProfiles(**record_to_be_added)
    db.add(new_kyc_profiles)
    db.commit()
    db.refresh(new_kyc_profiles)
    kyc_profiles_inserted_record = new_kyc_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kyc_profiles_inserted_record": kyc_profiles_inserted_record},
    }
    return res


async def put_kyc_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutKycProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    document_type: str = raw_data.document_type
    document_id_hash: str = raw_data.document_id_hash
    verification_date: str = convert_to_datetime(raw_data.verification_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.KycProfiles)
    query = query.filter(and_(models.KycProfiles.id == id))
    kyc_profiles_edited_record = query.first()

    if kyc_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "document_type": document_type,
            "document_id_hash": document_id_hash,
            "verification_date": verification_date,
        }.items():
            setattr(kyc_profiles_edited_record, key, value)

        db.commit()

        db.refresh(kyc_profiles_edited_record)

        kyc_profiles_edited_record = (
            kyc_profiles_edited_record.to_dict()
            if hasattr(kyc_profiles_edited_record, "to_dict")
            else vars(kyc_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kyc_profiles_edited_record": kyc_profiles_edited_record},
    }
    return res


async def delete_kyc_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.KycProfiles)
    query = query.filter(and_(models.KycProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        kyc_profiles_deleted = record_to_delete.to_dict()
    else:
        kyc_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kyc_profiles_deleted": kyc_profiles_deleted},
    }
    return res


async def get_trades_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))

    trades_one = query.first()

    trades_one = (
        (trades_one.to_dict() if hasattr(trades_one, "to_dict") else vars(trades_one))
        if trades_one
        else trades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_one": trades_one},
    }
    return res


async def post_trades(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrades,
):
    taker_order_id: Union[int, float] = raw_data.taker_order_id
    maker_order_id: Union[int, float] = raw_data.maker_order_id
    pair_symbol: str = raw_data.pair_symbol
    executed_price: float = raw_data.executed_price
    executed_amount: float = raw_data.executed_amount
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "pair_symbol": pair_symbol,
        "executed_price": executed_price,
        "maker_order_id": maker_order_id,
        "taker_order_id": taker_order_id,
        "executed_amount": executed_amount,
    }
    new_trades = models.Trades(**record_to_be_added)
    db.add(new_trades)
    db.commit()
    db.refresh(new_trades)
    trades_inserted_record = new_trades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_inserted_record": trades_inserted_record},
    }
    return res


async def put_trades_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTradesId,
):
    id: Union[int, float] = raw_data.id
    taker_order_id: Union[int, float] = raw_data.taker_order_id
    maker_order_id: Union[int, float] = raw_data.maker_order_id
    pair_symbol: str = raw_data.pair_symbol
    executed_price: float = raw_data.executed_price
    executed_amount: float = raw_data.executed_amount
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))
    trades_edited_record = query.first()

    if trades_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "pair_symbol": pair_symbol,
            "executed_price": executed_price,
            "maker_order_id": maker_order_id,
            "taker_order_id": taker_order_id,
            "executed_amount": executed_amount,
        }.items():
            setattr(trades_edited_record, key, value)

        db.commit()

        db.refresh(trades_edited_record)

        trades_edited_record = (
            trades_edited_record.to_dict()
            if hasattr(trades_edited_record, "to_dict")
            else vars(trades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_edited_record": trades_edited_record},
    }
    return res


async def delete_trades_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trades_deleted = record_to_delete.to_dict()
    else:
        trades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_deleted": trades_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    asset_id: Union[int, float] = raw_data.asset_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    status: str = raw_data.status
    tx_hash: str = raw_data.tx_hash
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "status": status,
            "tx_hash": tx_hash,
            "user_id": user_id,
            "asset_id": asset_id,
            "created_at": created_at,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_assets(request: Request, db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def delete_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res


async def get_kyc_profiles(request: Request, db: Session):

    query = db.query(models.KycProfiles)

    kyc_profiles_all = query.all()
    kyc_profiles_all = (
        [new_data.to_dict() for new_data in kyc_profiles_all]
        if kyc_profiles_all
        else kyc_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kyc_profiles_all": kyc_profiles_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_wallets(request: Request, db: Session):

    query = db.query(models.Wallets)

    wallets_all = query.all()
    wallets_all = (
        [new_data.to_dict() for new_data in wallets_all] if wallets_all else wallets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_all": wallets_all},
    }
    return res


async def get_orders(request: Request, db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_trades(request: Request, db: Session):

    query = db.query(models.Trades)

    trades_all = query.all()
    trades_all = (
        [new_data.to_dict() for new_data in trades_all] if trades_all else trades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_all": trades_all},
    }
    return res
