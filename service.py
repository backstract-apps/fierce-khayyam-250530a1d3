from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_scenes(request: Request, db: Session):

    query = db.query(models.Scenes)

    scenes_all = query.all()
    scenes_all = (
        [new_data.to_dict() for new_data in scenes_all] if scenes_all else scenes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scenes_all": scenes_all},
    }
    return res


async def get_scenes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Scenes)
    query = query.filter(and_(models.Scenes.id == id))

    scenes_one = query.first()

    scenes_one = (
        (scenes_one.to_dict() if hasattr(scenes_one, "to_dict") else vars(scenes_one))
        if scenes_one
        else scenes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scenes_one": scenes_one},
    }
    return res


async def post_scenes(
    request: Request,
    db: Session,
    raw_data: schemas.PostScenes,
):
    script_id: Union[int, float] = raw_data.script_id
    scene_number: Union[int, float] = raw_data.scene_number
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "script_id": script_id,
        "scene_number": scene_number,
        "created_at_dt": created_at_dt,
    }
    new_scenes = models.Scenes(**record_to_be_added)
    db.add(new_scenes)
    db.commit()
    db.refresh(new_scenes)
    scenes_inserted_record = new_scenes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scenes_inserted_record": scenes_inserted_record},
    }
    return res


async def put_scenes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutScenesId,
):
    id: Union[int, float] = raw_data.id
    script_id: Union[int, float] = raw_data.script_id
    scene_number: Union[int, float] = raw_data.scene_number
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Scenes)
    query = query.filter(and_(models.Scenes.id == id))
    scenes_edited_record = query.first()

    if scenes_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "script_id": script_id,
            "scene_number": scene_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(scenes_edited_record, key, value)

        db.commit()

        db.refresh(scenes_edited_record)

        scenes_edited_record = (
            scenes_edited_record.to_dict()
            if hasattr(scenes_edited_record, "to_dict")
            else vars(scenes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scenes_edited_record": scenes_edited_record},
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
    password: str = raw_data.password
    subscription_tier: str = raw_data.subscription_tier
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "subscription_tier": subscription_tier,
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
    password: str = raw_data.password
    subscription_tier: str = raw_data.subscription_tier
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "subscription_tier": subscription_tier,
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


async def get_characters(request: Request, db: Session):

    query = db.query(models.Characters)

    characters_all = query.all()
    characters_all = (
        [new_data.to_dict() for new_data in characters_all]
        if characters_all
        else characters_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_all": characters_all},
    }
    return res


async def get_characters_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))

    characters_one = query.first()

    characters_one = (
        (
            characters_one.to_dict()
            if hasattr(characters_one, "to_dict")
            else vars(characters_one)
        )
        if characters_one
        else characters_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_one": characters_one},
    }
    return res


async def post_characters(
    request: Request,
    db: Session,
    raw_data: schemas.PostCharacters,
):
    script_id: Union[int, float] = raw_data.script_id
    name: str = raw_data.name
    voice_notes: str = raw_data.voice_notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "script_id": script_id,
        "voice_notes": voice_notes,
        "created_at_dt": created_at_dt,
    }
    new_characters = models.Characters(**record_to_be_added)
    db.add(new_characters)
    db.commit()
    db.refresh(new_characters)
    characters_inserted_record = new_characters.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_inserted_record": characters_inserted_record},
    }
    return res


async def put_characters_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCharactersId,
):
    id: Union[int, float] = raw_data.id
    script_id: Union[int, float] = raw_data.script_id
    name: str = raw_data.name
    voice_notes: str = raw_data.voice_notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))
    characters_edited_record = query.first()

    if characters_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "script_id": script_id,
            "voice_notes": voice_notes,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(characters_edited_record, key, value)

        db.commit()

        db.refresh(characters_edited_record)

        characters_edited_record = (
            characters_edited_record.to_dict()
            if hasattr(characters_edited_record, "to_dict")
            else vars(characters_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_edited_record": characters_edited_record},
    }
    return res


async def delete_characters_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        characters_deleted = record_to_delete.to_dict()
    else:
        characters_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_deleted": characters_deleted},
    }
    return res


async def get_scripts(request: Request, db: Session):

    query = db.query(models.Scripts)

    scripts_all = query.all()
    scripts_all = (
        [new_data.to_dict() for new_data in scripts_all] if scripts_all else scripts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scripts_all": scripts_all},
    }
    return res


async def get_scripts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Scripts)
    query = query.filter(and_(models.Scripts.id == id))

    scripts_one = query.first()

    scripts_one = (
        (
            scripts_one.to_dict()
            if hasattr(scripts_one, "to_dict")
            else vars(scripts_one)
        )
        if scripts_one
        else scripts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scripts_one": scripts_one},
    }
    return res


async def post_scripts(
    request: Request,
    db: Session,
    raw_data: schemas.PostScripts,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    genre: str = raw_data.genre
    premise: str = raw_data.premise
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "genre": genre,
        "title": title,
        "premise": premise,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_scripts = models.Scripts(**record_to_be_added)
    db.add(new_scripts)
    db.commit()
    db.refresh(new_scripts)
    scripts_inserted_record = new_scripts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scripts_inserted_record": scripts_inserted_record},
    }
    return res


async def put_scripts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutScriptsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    genre: str = raw_data.genre
    premise: str = raw_data.premise
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Scripts)
    query = query.filter(and_(models.Scripts.id == id))
    scripts_edited_record = query.first()

    if scripts_edited_record:
        for key, value in {
            "id": id,
            "genre": genre,
            "title": title,
            "premise": premise,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(scripts_edited_record, key, value)

        db.commit()

        db.refresh(scripts_edited_record)

        scripts_edited_record = (
            scripts_edited_record.to_dict()
            if hasattr(scripts_edited_record, "to_dict")
            else vars(scripts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scripts_edited_record": scripts_edited_record},
    }
    return res


async def delete_scripts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Scripts)
    query = query.filter(and_(models.Scripts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        scripts_deleted = record_to_delete.to_dict()
    else:
        scripts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scripts_deleted": scripts_deleted},
    }
    return res


async def delete_scenes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Scenes)
    query = query.filter(and_(models.Scenes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        scenes_deleted = record_to_delete.to_dict()
    else:
        scenes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"scenes_deleted": scenes_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJqZGJnYXllbkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI5NDg2YjFlYzEyNDk0OWU5ODAwOGJiZTJkN2VmNzE2NCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJKb3lkZWJHYXllbiBSb2xsIDU3IiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc4NDI2MzkzLCAiZXhwaXJ5X3RpbWUiOiAxNzc4NDI2MzkzfY5MsriU22pRV1Kmv-MXcqOsn0bvm04NyKRJpNp3Jo1zhomJIhhA-ZmIfSvkkIdWWxpBYpo7-U3MK6_gsZcrSg8",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_5f1d7d72248b42d5817c94c9a47510af",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """E4ikakUH5mZBKKH_dNIDH7nCi8xg2ZyL3aji1jrhXOI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """E4ikakUH5mZBKKH_dNIDH7nCi8xg2ZyL3aji1jrhXOI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """E4ikakUH5mZBKKH_dNIDH7nCi8xg2ZyL3aji1jrhXOI=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
