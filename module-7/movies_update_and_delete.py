# Francisco Villa                   11/28/2026
# Database Development and Use      Module 7.2

""" import statements """
import mysql.connector
from mysql.connector import errorcode
from dotenv import dotenv_values, find_dotenv

# Load credentials from .env file
secrets = dotenv_values(find_dotenv())

# Database config object
config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"],
    "raise_on_warnings": secrets["RAISE_ON_WARNINGS"] == "True"
}

def show_films(cursor, title):
    # method to execute an inner join on all tables,
    #   iterate over the dataset and output the results to the terminal window.

    # inner join query
    cursor.execute("select film_name as Name, film_director as Director, genre_name as Genre, studio_name as 'Studio Name' from film INNER JOIN genre ON film.genre_id=genre.genre_id INNER JOIN studio ON film.studio_id=studio.studio_id")

    # get the results from the cursor object
    films = cursor.fetchall()

    print("\n  -- {} --".format(title))

    # iterate over the film data set and display the results
    for film in films:
        print("Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n".format(film[0], film[1], film[2], film[3]))

db = None

try:
    # Connect to the movies database
    db = mysql.connector.connect(**config)
    print("\nDatabase user {} connected to MySQL on host {} with database {}".format(
        config["user"], config["host"], config["database"]
    ))

    # Create a cursor object to execute queries
    cursor = db.cursor()

    # Call the show_films function
    show_films(cursor, "-- DISPLAYING FILMS --")

    insert_query = """
        INSERT INTO film (film_name, film_releaseDate, film_runtime, film_director, studio_id, genre_id)
        VALUES ('Jurassic Park', '1993', 127, 'Steven Spielberg', 3, 2)
    """
    cursor.execute(insert_query)
    db.commit()  # Saves the insert to the database
    show_films(cursor, "-- DISPLAYING FILMS AFTER INSERT --")

    update_query = """
        UPDATE film 
        SET genre_id = 1 
        WHERE film_name = 'Alien'
    """
    cursor.execute(update_query)
    db.commit()  # Saves the update to the database
    show_films(cursor, "-- DISPLAYING FILMS AFTER UPDATE - Changed Alien to Horror --")

    delete_query = """
        DELETE FROM film 
        WHERE film_name = 'Gladiator'
    """
    cursor.execute(delete_query)
    db.commit()  # Saves the deletion to the database
    show_films(cursor, "-- DISPLAYING FILMS AFTER DELETE --")

    # Close the cursor
    cursor.close()

    input("\nPress any key to continue...")

except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("The supplied username or password are invalid")
    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print("The specified database does not exist")
    else:
        print(err)

finally:
    if db is not None and db.is_connected():
        db.close()
