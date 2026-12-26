
import os
import csv
import secrets
import django

from pathlib import Path
from datetime import date, datetime
from django.db import transaction


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "delfa_platform.settings")
django.setup()

from users.models import User, Role, UserRole, Student, Parent


families = [
    {
        "scenario": "Один ребенок",
        "parents": [
            {
                "username": "parent_smirnov",
                "first_name": "Александр",
                "middle_name": "Сергеевич",
                "last_name": "Смирнов",
                "birth_date": date(1985, 4, 12),
            }
        ],
        "children": [
            {
                "username": "student_artem_smirnov",
                "first_name": "Артём",
                "middle_name": "Александрович",
                "last_name": "Смирнов",
                "birth_date": date(2013, 6, 18),
            }
        ],
    },
    {
        "scenario": "Двое детей",
        "parents": [
            {
                "username": "parent_kuznetsova",
                "first_name": "Елена",
                "middle_name": "Викторовна",
                "last_name": "Кузнецова",
                "birth_date": date(1987, 2, 15),
            }
        ],
        "children": [
            {
                "username": "student_sofia_kuznetsova",
                "first_name": "София",
                "middle_name": "Дмитриевна",
                "last_name": "Кузнецова",
                "birth_date": date(2012, 9, 3),
            },
            {
                "username": "student_maxim_kuznetsov",
                "first_name": "Максим",
                "middle_name": "Дмитриевич",
                "last_name": "Кузнецов",
                "birth_date": date(2015, 3, 21),
            },
        ],
    },
    {
        "scenario": "Трое детей",
        "parents": [
            {
                "username": "parent_popov",
                "first_name": "Дмитрий",
                "middle_name": "Андреевич",
                "last_name": "Попов",
                "birth_date": date(1984, 8, 9),
            }
        ],
        "children": [
            {
                "username": "student_anna_popova",
                "first_name": "Анна",
                "middle_name": "Дмитриевна",
                "last_name": "Попова",
                "birth_date": date(2011, 5, 14),
            },
            {
                "username": "student_mikhail_popov",
                "first_name": "Михаил",
                "middle_name": "Дмитриевич",
                "last_name": "Попов",
                "birth_date": date(2014, 11, 7),
            },
            {
                "username": "student_polina_popova",
                "first_name": "Полина",
                "middle_name": "Дмитриевна",
                "last_name": "Попова",
                "birth_date": date(2017, 1, 25),
            },
        ],
    },
    {
        "scenario": "Два родителя, один ребенок",
        "parents": [
            {
                "username": "parent_vasilieva",
                "first_name": "Ольга",
                "middle_name": "Николаевна",
                "last_name": "Васильева",
                "birth_date": date(1986, 7, 20),
            },
            {
                "username": "parent_vasilyev",
                "first_name": "Сергей",
                "middle_name": "Павлович",
                "last_name": "Васильев",
                "birth_date": date(1983, 12, 4),
            },
        ],
        "children": [
            {
                "username": "student_kirill_vasilyev",
                "first_name": "Кирилл",
                "middle_name": "Сергеевич",
                "last_name": "Васильев",
                "birth_date": date(2013, 10, 16),
            }
        ],
    },
    {
        "scenario": "Два родителя, двое детей",
        "parents": [
            {
                "username": "parent_sokolov",
                "first_name": "Андрей",
                "middle_name": "Игоревич",
                "last_name": "Соколов",
                "birth_date": date(1982, 3, 11),
            },
            {
                "username": "parent_sokolova",
                "first_name": "Мария",
                "middle_name": "Олеговна",
                "last_name": "Соколова",
                "birth_date": date(1988, 6, 29),
            },
        ],
        "children": [
            {
                "username": "student_eva_sokolova",
                "first_name": "Ева",
                "middle_name": "Андреевна",
                "last_name": "Соколова",
                "birth_date": date(2012, 4, 8),
            },
            {
                "username": "student_daniil_sokolov",
                "first_name": "Даниил",
                "middle_name": "Андреевич",
                "last_name": "Соколов",
                "birth_date": date(2016, 8, 19),
            },
        ],
    },
]


def create_account(person, role_code, scenario):
    username = person["username"]
    user = User.objects.filter(username=username).first()

    if user:
        password = ""
        status = "already_exists_password_unchanged"
    else:
        password = secrets.token_urlsafe(12)
        user = User(
            username=username,
            first_name=person["first_name"],
            last_name=person["last_name"],
            middle_name=person["middle_name"],
            email=username + "@example.com",
            phone="",
            is_active=True,
            is_staff=False,
            is_superuser=False,
        )
        user.set_password(password)
        user.save()
        status = "created"

    UserRole.objects.get_or_create(
        user=user,
        role=roles[role_code],
    )

    if role_code == "parent":
        profile, _ = Parent.objects.get_or_create(
            user=user,
            defaults={"birth_date": person["birth_date"]},
        )
    else:
        profile, _ = Student.objects.get_or_create(
            user=user,
            defaults={"birth_date": person["birth_date"]},
        )

    rows.append({
        "scenario": scenario,
        "role": role_code,
        "full_name": (
            person["last_name"] + " "
            + person["first_name"] + " "
            + person["middle_name"]
        ),
        "username": username,
        "password": password,
        "status": status,
    })

    return profile


rows = []
roles = {
    role.code: role
    for role in Role.objects.filter(code__in=["parent", "student"])
}

if "parent" not in roles or "student" not in roles:
    raise RuntimeError(
        "В базе не найдены роли parent и student. "
        "Проверь таблицу Role."
    )


with transaction.atomic():
    for family in families:
        parent_profiles = []
        student_profiles = []

        for person in family["parents"]:
            profile = create_account(
                person, "parent", family["scenario"]
            )
            parent_profiles.append(profile)

        for person in family["children"]:
            profile = create_account(
                person, "student", family["scenario"]
            )
            student_profiles.append(profile)

        for parent_profile in parent_profiles:
            parent_profile.children.add(*student_profiles)


filename = (
    "test_users_credentials_"
    + datetime.now().strftime("%Y%m%d_%H%M%S")
    + ".csv"
)
csv_path = Path(__file__).resolve().parent / filename

with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "scenario",
            "role",
            "full_name",
            "username",
            "password",
            "status",
        ],
    )
    writer.writeheader()
    writer.writerows(rows)


print("\nСоздание тестовых семей завершено.")
print("Всего аккаунтов:", len(rows))
print("Новых аккаунтов:", sum(r["status"] == "created" for r in rows))
print("CSV с учетными данными:", csv_path)
print("\nСохрани CSV в безопасном месте. Не используй эти пароли в production.")
