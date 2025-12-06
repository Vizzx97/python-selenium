import os
import configparser

class ReadConfig:
    config = configparser.RawConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), "..", "Configurations", "config.ini")
    config.read(os.path.abspath(config_path))

    @staticmethod
    def getApplicationURL():
        return ReadConfig.config.get('common info', 'baseURL')

    @staticmethod
    def getUserEmail():
        return ReadConfig.config.get('common info', 'email')

    @staticmethod
    def getUserPassword():
        return ReadConfig.config.get('common info', 'password')
