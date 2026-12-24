from abc import ABC, abstractmethod


class BaseService(ABC):

    @abstractmethod
    def create(self, data):
        pass

    @abstractmethod
    def get_by_id(self, record_id):
        pass