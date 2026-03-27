import sqlite3
import pandas as pd
from typing import Any, Iterable

class DatabaseManager:
    """
        Class to execute queries and fetch one or all rows from query
    """
    def __init__(self, dbPath: str) -> None:
        self.__dbPath = dbPath
        self.__connection: sqlite3.Connection | None = None
        
    def Connect(self) -> None:
        if not self.__connection:
            self.__connection = sqlite3.connect(self.__dbPath)
    
    def Close(self) -> None:
        if self.__connection:
            self.__connection.close() #type: ignore
    
    def Exec(self, sql: str, params: Iterable[Any] = ()) -> None:
        if self.__connection is None:
            self.Connect()

        cursor = self.__connection.cursor() #type: ignore
        cursor.execute(sql, tuple(params))
        self.__connection.commit() #type: ignore

    def FetchOne(self, sqlQuery: str, params: Iterable[Any] = ()) -> tuple:
        if self.__connection is None:
            self.Connect()
        cursor = self.__connection.cursor() #type: ignore
        cursor.execute(sqlQuery, tuple(params))
        row: tuple = cursor.fetchone()
        self.Close()
        return row

    def FetchAll(self, sqlQuery: str, params: Iterable[Any] = ()) -> pd.DataFrame:
        if self.__connection is None:
            self.Connect()
        df: pd.DataFrame = pd.read_sql_query(sqlQuery, self.__connection)
        self.Close()
        return df

    def FetchScript(self, sqlQueries: list[str]) -> list[tuple]:
        if self.__connection is None:
            self.Connect()
        cursor = self.__connection.cursor() #type: ignore
        rows: list[tuple] = []
        for query in sqlQueries:
            cursor.execute(query)
            rows.append(cursor.fetchone())
        
        self.Close()
        return rows