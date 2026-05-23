class Car:
    def __init__(self, model: str, year: int, producer: str, 
        engineVolume: float, color: str, price: float):
        self.__model = model
        self.__year = year
        self.__producer = producer
        self.__engineVolume = engineVolume
        self.__color = color
        self.__price = price

    @property
    def model(self) -> str:
        return self.__model

    @model.setter
    def model(self, value: str) -> None:
        self.__model = value

    @property
    def year(self) -> int:
        return self.__year

    @year.setter
    def year(self, value: int) -> None:
        self.__year = value

    @property
    def producer(self) -> str:
        return self.__producer

    @producer.setter
    def producer(self, value: str) -> None:
        self.__producer = value

    @property
    def engineVolume(self) -> float:
        return self.__engineVolume

    @engineVolume.setter
    def engineVolume(self, value: float) -> None:
        self.__engineVolume = value

    @property
    def color(self) -> str:
        return self.__color

    @color.setter
    def color(self, value: str) -> None:
        self.__color = value

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        self.__price = value

    # Метод для виводу інформації
    def show_info(self) -> None:
        print(f"Модель: {self.__model}")
        print(f"Рік випуску: {self.__year}")
        print(f"Виробник: {self.__producer}")
        print(f"Об'єм двигуна: {self.engineVolume}")
        print(f"Колір: {self.__color}")
        print(f"Ціна: {self.__price}$")