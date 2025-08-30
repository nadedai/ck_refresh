import sqlite3
from datetime import datetime

from domain.ck_entity import CK

db_name = 'ck.db'


def create_table():
    with sqlite3.connect(db_name) as conn:
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS ck (
                id INTEGER NOT NULL PRIMARY KEY,
                name TEXT,
                ck TEXT,
                status INTEGER DEFAULT 0,
                create_time TEXT,
                update_time TEXT
               )''')

def findById(id):
    with sqlite3.connect(db_name) as conn:
        select_query = '''
        SELECT * from ck where id = ?
        '''
        cur = conn.cursor()
        cur.execute(select_query, (id,))
        row = cur.fetchone()
        if row is not None:
            return CK.row2po(row)

def findByName(name):
    with sqlite3.connect(db_name) as conn:
        select_query = '''
        SELECT * from ck where name = ?
        '''
        cur = conn.cursor()
        cur.execute(select_query, (name,))
        row = cur.fetchone()
        if row is not None:
            return CK.row2po(row)

def list():
    with sqlite3.connect(db_name) as conn:
        select_query = '''
        SELECT * from ck
        '''
        cur = conn.cursor()
        cur.execute(select_query, ())
        rows = cur.fetchall()
        list = []
        for row in rows:
            list.append(CK.row2po(row))
        return list


def insert(ck: CK):
    with sqlite3.connect(db_name) as conn:
        cur = conn.cursor()
        cur.execute('''
        INSERT INTO ck 
        (id, name, ck, status, create_time, update_time) VALUES 
        (?, ?, ?, ?, ?, ?)''',
                    (ck.id,
                     ck.name,
                     ck.ck,
                     ck.status,
                     datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                     datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
                    )
        return cur.rowcount


def update(ck: CK):
    with sqlite3.connect(db_name) as conn:
        update_query = '''
        UPDATE ck
        SET name = ?, ck = ?, status = ?, create_time = ?, update_time = ?
        WHERE id = ?
        '''
        cur = conn.cursor()
        cur.execute(update_query,
                    (ck.name, ck.ck, ck.status, ck.create_time, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), ck.id))
        return cur.rowcount


def delete(id):
    with sqlite3.connect(db_name) as conn:
        delete_query = '''
        delete from ck
        WHERE id = ?
        '''
        cur = conn.cursor()
        cur.execute(delete_query,
                    (id,))
        return cur.rowcount
