import sqlite3

class DataBase:
    def __init__(self):
        self.con = sqlite3.connect("snakeGame.db")
        self.cur = self.con.cursor()
        self.create_table_score()

    def create_table_score(self):
        que_create_score = '''CREATE TABLE IF NOT EXISTS score (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score_points INTEGER
        )'''
        self.cur.execute(que_create_score)
        self.con.commit()

    def get_score(self):
        que_get_score = '''SELECT * FROM score ORDER BY score_points DESC LIMIT 5'''
        return self.cur.execute(que_get_score)
    
    def insert_score(self, name, score_points):
        que_insert_score = f'''
        INSERT INTO score (name, score_points)
        VALUES ('{name}', {score_points})
        '''
        self.cur.execute(que_insert_score)
        self.con.commit()

    def __del__(self):
        self.con.close()
