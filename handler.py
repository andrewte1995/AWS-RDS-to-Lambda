import pymysql

# 1. Install pymysql to local directory
# pip3 install -t $PMD pymysql (Mac Terminal)

# 2. (If using Lambda) Write your code, then zip it all up.
# a) Mac/Linux --> zip -r9 ${PWD}/function.zip
# b) Windows --> Via Windows Exploreer

# Lambda Permissions
# AWSLambdaVPCAccessExecutionRole

# Configuration Values
endpoint = 'aws-simplified.ch62ww66ird4.us-west-2.rds.amazonaws.com'
username = 'admin'
password = 'MaitoGai1995!'
database_name = 'Transactions_Prod'

# Connection
connection = pymysql.connect(host=endpoint, user=username,
                             passwd=password, db=database_name)


def lambda_handler(event, context):
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM Transactions')

    rows = cursor.fetchall()

    for row in rows:
        print("{0} {1} {2}".format(row[0], row[1], row[2]))
