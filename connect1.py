import mysql.connector
from pip._vendor.distlib import database

mydb=mysql.connector.connect(host="localhost",user="root",password="manish",database="EEmployee")
mycursor=mydb.cursor()
sl="insert into eemployee " "values(%s,%s)"
val=('asdf','qwert')
mycursor.execute(sl,val)
mydb.commit()
