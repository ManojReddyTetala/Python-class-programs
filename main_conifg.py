import configparser

#Create object
config = configparser.ConfigParser()

#Read file
config.read('configg.json')

#Access values
host = config['DATABASE']['host']
user = config['DATABASE']['user']
password = config['DATABASE']['password']


print(host,user,password)
