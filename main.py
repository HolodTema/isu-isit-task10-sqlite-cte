import sqlite3


def main():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    # create DB tables
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY NOT NULL UNIQUE,
            studying_level_id INTEGER NOT NULL,
            studying_direction_id INTEGER NOT NULL,
            studying_type_id INTEGER NOT NULL,
            surname TEXT NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            average_score INTEGER NOT NULL,
            FOREIGN KEY (studying_level_id) REFERENCES studying_levels(id),
            FOREIGN KEY (studying_direction_id) REFERENCES studying_directions(id),
            FOREIGN KEY (studying_type_id) REFERENCES studying_types(id)
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS studying_levels (
            id INTEGER PRIMARY KEY NOT NULL UNIQUE,
            name TEXT NOT NULL UNIQUE
        );
    """)

    cursor.execute("""
           name TEXT NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS studying_types (
            id INTEGER PRIMARY KEY NOT NULL UNIQUE,
            name TEXT NOT NULL
        );
    """)
    
    studying_levels = []
    studying_directions = []
    studying_types = []
    students = []

    with open("./data/studying_levels.txt") as f:
        for level in f:
            id, name = level.split(" ")
            name = name.strip()
            studying_levels += [(id, name)]

    studying_directions = []
    with open("./data/studying_directions.txt") as f:
        for direction in f:
            id, name = direction.split(" ")
            name = name.strip()
            studying_directions += [(id, name)]

    with open("./data/studying_types.txt") as f:
        for studying_type in f:
            id, name = studying_type.split(" ")
            name = name.strip()
            studying_types += [(id, name)]

    with open("./data/students.txt") as f:
        for student in f:
            # id, level_id, dir_id, type_id, surname, first_name, last_name, average_score = student.split(" ")
            list_student = student.split(" ")
            # surname = surname.strip()
            # first_name = first_name.strip()
            # last_name = last_name.strip()
            list_student[7] = list_student[7].strip()
            students += [tuple(list_student)]


    cursor.executemany(
        "INSERT OR IGNORE INTO studying_levels (id, name) VALUES (?, ?)",
        studying_levels
    )
    cursor.executemany(
        "INSERT OR IGNORE INTO studying_directions (id, name) VALUES (?, ?)",
        studying_directions
    )

    cursor.executemany(
        "INSERT OR IGNORE INTO studying_types (id, name) VALUES (?, ?)",
        studying_types
    )
    cursor.executemany("""
        INSERT OR IGNORE INTO students (id,
                                        studying_level_id,
                                        studying_direction_id,
                                        studying_type_id,
                                        surname,
                                        first_name,
                                        last_name,
                                        average_score
                                        ) VALUES (
                                        ?, ?, ?, ?, ?, ?, ?, ?
                                        )
        """,
        students
    )
    

    

if __name__ == "__main__":
    main()


