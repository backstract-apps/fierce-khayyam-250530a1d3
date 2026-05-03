from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Scripts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    genre: Optional[str]=None
    premise: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadScripts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    genre: Optional[str]=None
    premise: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Scenes(BaseModel):
    script_id: Optional[Union[int, float]]=None
    scene_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadScenes(BaseModel):
    script_id: Optional[Union[int, float]]=None
    scene_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Characters(BaseModel):
    script_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    voice_notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCharacters(BaseModel):
    script_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    voice_notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostScenes(BaseModel):
    script_id: Optional[Union[int, float]]=None
    scene_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutScenesId(BaseModel):
    id: Union[int, float] = Field(...)
    script_id: Optional[Union[int, float]]=None
    scene_number: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCharacters(BaseModel):
    script_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    voice_notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCharactersId(BaseModel):
    id: Union[int, float] = Field(...)
    script_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    voice_notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostScripts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    genre: Optional[str]=None
    premise: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutScriptsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    genre: Optional[str]=None
    premise: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetScenesIdQueryParams(BaseModel):
    """Query parameter validation for get_scenes_id"""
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


class GetCharactersIdQueryParams(BaseModel):
    """Query parameter validation for get_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCharactersIdQueryParams(BaseModel):
    """Query parameter validation for delete_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetScriptsIdQueryParams(BaseModel):
    """Query parameter validation for get_scripts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteScriptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_scripts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteScenesIdQueryParams(BaseModel):
    """Query parameter validation for delete_scenes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
