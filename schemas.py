from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    kyc_status: Optional[str]=None
    is_2fa_enabled: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    kyc_status: Optional[str]=None
    is_2fa_enabled: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    is_crypto: Optional[Union[int, float]]=None
    withdrawal_fee: Optional[float]=None
    min_deposit: Optional[float]=None
    created_at: Optional[Any]=None


class ReadAssets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    is_crypto: Optional[Union[int, float]]=None
    withdrawal_fee: Optional[float]=None
    min_deposit: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Wallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    available_balance: Optional[float]=None
    locked_balance: Optional[float]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None


class ReadWallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    available_balance: Optional[float]=None
    locked_balance: Optional[float]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    side: Optional[str]=None
    type: Optional[str]=None
    price: Optional[float]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    side: Optional[str]=None
    type: Optional[str]=None
    price: Optional[float]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Trades(BaseModel):
    taker_order_id: Optional[Union[int, float]]=None
    maker_order_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    executed_price: Optional[float]=None
    executed_amount: Optional[float]=None
    created_at: Optional[Any]=None


class ReadTrades(BaseModel):
    taker_order_id: Optional[Union[int, float]]=None
    maker_order_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    executed_price: Optional[float]=None
    executed_amount: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    tx_hash: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    tx_hash: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class KycProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    document_type: Optional[str]=None
    document_id_hash: Optional[str]=None
    verification_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadKycProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    document_type: Optional[str]=None
    document_id_hash: Optional[str]=None
    verification_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    tx_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    kyc_status: Optional[str]=None
    is_2fa_enabled: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    kyc_status: Optional[str]=None
    is_2fa_enabled: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWallets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    available_balance: Optional[Any]=None
    locked_balance: Optional[Any]=None
    address: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWalletsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    available_balance: Optional[Any]=None
    locked_balance: Optional[Any]=None
    address: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    side: Optional[str]=None
    type: Optional[str]=None
    price: Optional[Any]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    side: Optional[str]=None
    type: Optional[str]=None
    price: Optional[Any]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    symbol: Optional[str]=None
    name: Optional[str]=None
    is_crypto: Optional[Union[int, float]]=None
    withdrawal_fee: Optional[Any]=None
    min_deposit: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: Union[int, float] = Field(...)
    symbol: Optional[str]=None
    name: Optional[str]=None
    is_crypto: Optional[Union[int, float]]=None
    withdrawal_fee: Optional[Any]=None
    min_deposit: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostKycProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    document_type: Optional[str]=None
    document_id_hash: Optional[str]=None
    verification_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutKycProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    document_type: Optional[str]=None
    document_id_hash: Optional[str]=None
    verification_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrades(BaseModel):
    taker_order_id: Optional[Union[int, float]]=None
    maker_order_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    executed_price: Optional[Any]=None
    executed_amount: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTradesId(BaseModel):
    id: Union[int, float] = Field(...)
    taker_order_id: Optional[Union[int, float]]=None
    maker_order_id: Optional[Union[int, float]]=None
    pair_symbol: Optional[str]=None
    executed_price: Optional[Any]=None
    executed_amount: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    asset_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    tx_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWalletsIdQueryParams(BaseModel):
    """Query parameter validation for get_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWalletsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetKycProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_kyc_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteKycProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_kyc_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTradesIdQueryParams(BaseModel):
    """Query parameter validation for get_trades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTradesIdQueryParams(BaseModel):
    """Query parameter validation for delete_trades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
