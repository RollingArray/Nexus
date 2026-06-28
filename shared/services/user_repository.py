"""
User Repository

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides persistent storage and
retrieval of DataLense users.

This repository is the single
source of truth for user data.
"""

import json
import os

from dataclasses import asdict

from datetime import datetime

from shared.config.constants import (
    SYSTEM_USER_ID,
    SYSTEM_USER_NAME,
    USERS_DIR,
    USERS_PATH
)

from shared.domain.models.user_model import (
    UserModel
)


# ============================================================
# USER REPOSITORY
# ============================================================

class UserRepository:

    def __init__(self):

        os.makedirs(
            USERS_DIR,
            exist_ok=True
        )

        self._initialize_repository()

    # ========================================================
    # INITIALIZE REPOSITORY
    # ========================================================

    def _initialize_repository(
        self
    ):

        if not os.path.exists(
            USERS_PATH
        ):

            with open(

                USERS_PATH,

                "w",

                encoding="utf-8"

            ) as file:

                json.dump(

                    [],

                    file,

                    indent=4
                )

        users = self._read()

        if any(

            user.user_id == "USR_0001"

            for user in users

        ):

            return

        users.append(

            UserModel(

                user_id=
                    SYSTEM_USER_ID,

                email=
                    None,

                display_name=
                    SYSTEM_USER_NAME,

                created_on=
                    datetime.now(),

                last_login=
                    datetime.now()
            )

        )

        self._write(
            users
        )
        
    # ========================================================
    # GET ALL USERS
    # ========================================================

    def get_all(
        self
    ) -> list[UserModel]:

        return self._read()

    # ========================================================
    # FIND USER
    # ========================================================

    def find_by_user_id(
        self,
        user_id: str
    ) -> UserModel | None:

        for user in self._read():

            if (
                user.user_id ==
                user_id
            ):

                return user

        return None

    # ========================================================
    # FIND EMAIL
    # ========================================================

    def find_by_email(
        self,
        email: str
    ) -> UserModel | None:

        normalized_email = (
            email
            .strip()
            .lower()
        )

        for user in self._read():

            if not user.email:

                continue

            if (
                user.email.strip().lower() ==
                normalized_email
            ):

                return user

        return None


    # ========================================================
    # ADD USER
    # ========================================================

    def add(
        self,
        user: UserModel
    ):

        users = self._read()

        users.append(
            user
        )

        self._write(
            users
        )

    # ========================================================
    # UPDATE USER
    # ========================================================

    def update(
        self,
        user: UserModel
    ):

        users = self._read()

        for index, existing_user in enumerate(users):

            if (
                existing_user.user_id ==
                user.user_id
            ):

                users[index] = user

                break

        self._write(
            users
        )

    # ========================================================
    # READ
    # ========================================================

    def _read(
        self
    ) -> list[UserModel]:

        if not os.path.exists(
            USERS_PATH
        ):

            return []

        if os.path.getsize(
            USERS_PATH
        ) == 0:

            return []

        with open(
            USERS_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            try:

                data = json.load(
                    file
                )

            except json.JSONDecodeError:

                return []

        return [

            UserModel(**item)

            for item in data
        ]

    # ========================================================
    # WRITE
    # ========================================================

    def _write(
        self,
        users: list[UserModel]
    ):

        with open(
            USERS_PATH,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(

                [

                    asdict(user)

                    for user in users

                ],

                file,

                indent=4,

                default=str
            )
    
    # ========================================================
    # USER LOOKUP
    # ========================================================

    def get_display_name_lookup(
        self
    ) -> dict[str, str]:

        return {

            user.user_id:
                user.display_name

            for user in
            self.get_all()
        }