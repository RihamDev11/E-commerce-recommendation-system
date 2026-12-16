
from neo4j import GraphDatabase
from getpass import getpass


class Neo4jConnection:

    def __init__(self, uri, username, password):
        self.driver = GraphDatabase.driver(
            uri,
            auth=(username, password)
        )

    def verify_connection(self):
        self.driver.verify_connectivity()
        print("Neo4j connection successful!")

    def close(self):
        self.driver.close()


if __name__ == "__main__":

    uri = "bolt://localhost:7687"
    username = "neo4j"
    password = getpass("Enter your Neo4j password: ")

    connection = Neo4jConnection(
        uri,
        username,
        password
    )

    try:
        connection.verify_connection()
    except Exception as error:
        print("Connection failed:", error)
    finally:
        connection.close()
