from pymongo import MongoClient
from pymongo.errors import PyMongoError

# Підключення до MongoDB
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["cats_db"]
    cats = db["cats"]
except PyMongoError as e:
    print(f"Помилка підключення: {e}")


def create_cat(name, age, features):
    try:
        result = cats.insert_one({
            "name": name,
            "age": age,
            "features": features
        })
        print(f"Додано кота з id: {result.inserted_id}")
    except PyMongoError as e:
        print(f"Помилка додавання: {e}")


def get_all_cats():
    try:
        for cat in cats.find():
            print(cat)
    except PyMongoError as e:
        print(f"Помилка читання: {e}")


def get_cat_by_name(name):
    try:
        cat = cats.find_one({"name": name})

        if cat:
            print(cat)
        else:
            print("Кота не знайдено")

    except PyMongoError as e:
        print(f"Помилка пошуку: {e}")


def update_cat_age(name, age):
    try:
        result = cats.update_one(
            {"name": name},
            {"$set": {"age": age}}
        )

        if result.modified_count:
            print("Вік оновлено")
        else:
            print("Кота не знайдено")

    except PyMongoError as e:
        print(f"Помилка оновлення: {e}")


def add_feature(name, feature):
    try:
        result = cats.update_one(
            {"name": name},
            {"$push": {"features": feature}}
        )

        if result.modified_count:
            print("Характеристику додано")
        else:
            print("Кота не знайдено")

    except PyMongoError as e:
        print(f"Помилка оновлення: {e}")


def delete_cat(name):
    try:
        result = cats.delete_one({"name": name})

        if result.deleted_count:
            print("Кота видалено")
        else:
            print("Кота не знайдено")

    except PyMongoError as e:
        print(f"Помилка видалення: {e}")


def delete_all_cats():
    try:
        result = cats.delete_many({})
        print(f"Видалено записів: {result.deleted_count}")
    except PyMongoError as e:
        print(f"Помилка видалення: {e}")


if __name__ == "__main__":

    create_cat(
        "barsik",
        3,
        ["ходить в капці", "дає себе гладити", "рудий"]
    )

    print("\nВсі коти:")
    get_all_cats()

    print("\nПошук barsik:")
    get_cat_by_name("barsik")

    print("\nОновлення віку:")
    update_cat_age("barsik", 4)

    print("\nДодавання характеристики:")
    add_feature("barsik", "любить молоко")

    print("\nОновлений запис:")
    get_cat_by_name("barsik")

    print("\nВидалення кота:")
    delete_cat("barsik")

    # delete_all_cats()