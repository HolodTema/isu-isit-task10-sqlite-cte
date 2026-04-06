import sqlite3


def request_case1(cursor):
    print("Case1: print students with average-score types:")
    cursor.execute("""
        SELECT 
            surname,
            first_name, 
            CASE
                WHEN average_score < 2.5 THEN 'Двоечник'
                WHEN average_score BETWEEN 2.5 AND 3.5 THEN 'Троечник'
                WHEN average_score BETWEEN 3.5 AND 4.5 THEN 'Четверочник'
                WHEN average_score BETWEEN 4.5 AND 5.0 THEN 'Отличник'
                ELSE 'Неверный_средний_балл'
            END as average_score_type
        FROM students;
    """)
    print(cursor.fetchall())
    print()


def request_case2(cursor):
    print("Case2: count students of очная форма обучения:")
    cursor.execute("""
        WITH students_with_studying_types as (
            SELECT students.*, studying_types.name AS type_name
            FROM students
            JOIN studying_types ON studying_types.id = students.studying_type_id
        )

        SELECT SUM(
                CASE WHEN type_name = 'очная' THEN 1 ELSE 0 END
               )
        FROM students_with_studying_types;
    """)
    print(cursor.fetchall())
    print()



def request_subrequest1(cursor):
    print("Subrequest1: print students which average-score is > than average average-score of all the students")
    cursor.execute("""
        SELECT * FROM students
        WHERE average_score > (SELECT AVG(average_score) FROM students);
    """)
    print(cursor.fetchall())
    print()



def request_subrequest2(cursor):
    print("Subrequest2: print studying levels where amount of students is more than 5")
    cursor.execute("""
        SELECT * FROM (
            SELECT lvls.name, COUNT(students.id) AS amount FROM students
            INNER JOIN studying_levels lvls ON students.studying_level_id = lvls.id
            GROUP BY lvls.name
        )
        WHERE amount > 5;
    """)
    print(cursor.fetchall())
    print()
   


def request_cte1(cursor):
    print("CTE request1: print amount students with average score >= 4.0 for every direction:")
    cursor.execute("""
        WITH 
            high_score_students as (
                SELECT * FROM students WHERE average_score >= 4.0
            ),
            students_with_direction as (
                SELECT high_score_students.*, dirs.name AS direction_name
                FROM studying_directions dirs
                JOIN high_score_students ON dirs.id = high_score_students.studying_direction_id
            )

        SELECT direction_name, COUNT(*)  FROM students_with_direction
            GROUP BY direction_name;
    """)
    print(cursor.fetchall())
    print()



def request_cte2(cursor):
    print("CTE request2: print directions where amount of students > 5:")
    cursor.execute("""
        WITH
            students_with_dirnames as (
                SELECT students.id, dirs.name AS dirname FROM students
                JOIN studying_directions dirs ON students.studying_direction_id = dirs.id
            ),
            dirs_with_amount_of_students as (
                SELECT dirname, COUNT(*) AS amount_students FROM students_with_dirnames 
                GROUP BY dirname
            )

        SELECT * FROM dirs_with_amount_of_students
            WHERE amount_students > 5;
    """)
    print(cursor.fetchall())
    print()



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
        CREATE TABLE IF NOT EXISTS studying_directions (
           id INTEGER PRIMARY KEY NOT NULL UNIQUE,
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
    # Case-requests
    request_case1(cursor)
    request_case2(cursor)
    
    # subrequests
    request_subrequest1(cursor)
    request_subrequest2(cursor)

    # CTE
    request_cte1(cursor)
    request_cte2(cursor)

    connection.close()




if __name__ == "__main__":
    main()


