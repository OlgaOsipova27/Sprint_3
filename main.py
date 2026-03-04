import datetime

class NameError(Exception):
        def __init__(self, message):
              self.message = message

        def __str__(self):
             return f'NameError: {self.message}'
            
             
              
class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    

    def add_item_to_cheque(self, name):
    
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price: 
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__item_price: 
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.remove(name)
        self.__number_items -= 1
    
    def check_amount(self):
        total = 0

        for item in self.__name_items:
            if item in self.__item_price:
                total += self.__item_price[item]
        
        if self.__number_items > 10:
            total = total - (total / 100 * 10)
        return total
    
    def twenty_percent_tax_calculation(self):

        twenty_percent_tax = []
        total = []

        for name in self.__name_items:
            if name in self.__tax_rate and self.__tax_rate[name] == 20:
                twenty_percent_tax.append(name)

        for tax in twenty_percent_tax:
            if tax in self.__item_price:
                total.append(self.__item_price[tax])

        sum_total_20 = 0
        for price in total:
            sum_total_20 += price * 0.2

        if len(self.__name_items) > 10:
            sum_total_20 = sum_total_20 * 0.9

        return sum_total_20

    def ten_percent_tax_calculation(self):

        ten_percent_tax = []
        total = []

        for name in self.__name_items:
            if name in self.__tax_rate and self.__tax_rate[name] == 10:
                ten_percent_tax.append(name)

        for tax in ten_percent_tax:
            if tax in self.__item_price:
                total.append(self.__item_price[tax])

        sum_total_10 = 0
        for price in total:
            sum_total_10 += price * 0.1

        if len(self.__name_items) > 10:
            sum_total_10 = sum_total_10 * 0.9

        return sum_total_10


    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    

    @staticmethod
    def get_telephone_number(telephone_number):
        if not telephone_number.isdigit():
            raise ValueError('Необходимо ввести цифры')
        if len(telephone_number) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        
        return f'+7 {telephone_number}'



    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [ ['часы', lambda x: x.hour],
                ['минуты', lambda x: x.minute],
                ['день', lambda x: x.day],
                ['месяц', lambda x: x.month],
                ['год', lambda x: x.year]
        ]

        for key, value in date:
            date_and_time.append(f"{key}: {value(now)}")

        return date_and_time
                 