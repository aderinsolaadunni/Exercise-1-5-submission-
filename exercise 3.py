# Challenge Description 
# You are to design a system for a financial institution that manages multiple account types 
# and a public transport card. 
# Part A: Banking System - Accounts include Savings, Current, and Interest Accounts. - Some accounts allow overdraft, some do not. - Interest is calculated differently depending on account type. 
# Part B: Transport Card System - A single card works on buses, trains, and ferries. - Each transport type has different fare rules. - Discounts apply differently depending on transport.
#deposit, withdrawal, #limit

#Part a
class Bankingsystem:
    def __init__ (self, balance, account_number, account_name):
        self._balance = balance
        self.account_number = account_number
        self.account_name = account_name
    def deposit(self,amount):
        if amount >= 0:
            self._balance += amount
        else:
            print('Invalid')
    def withdrawal(self,amount):
        if amount <= self._balance:
            self._balance -= amount
        else:
            print('Insufficient Balance')
    def get_balance(self):
        return self._balance
Savings_Account =  [Bankingsystem(60000,'0198876544','Heran shumi'),
                                 Bankingsystem(30000,'0123467897','Maman Patience'),
                                 Bankingsystem(10000,'0176443776', 'Rebecca Adesina'),
                                 Bankingsystem(0,'0123467787','Ibukun Ogunbona')]
Current_Account =  [Bankingsystem(200000,'0198876544','Manuel shumi'),
                                 Bankingsystem(500000,'0123467897','omowumi Akinlosotu'),
                                 Bankingsystem(5000000,'0176443776', 'Tomilola  Promise'),
                                 Bankingsystem(900000,'0123467787','Sophie Meru')] 



class savings_account(Bankingsystem):
   
    def __init__(self, balance, account_number, account_name): # constructor
        super().__init__(balance, account_number, account_name)  #definition of d constructor
        self._account_locked = False   #all account are unlocked 


    #limit deposit
    def deposit(self, amount):
        super().deposit(amount) #former deposit
        if amount > 500000:  # Large deposit threshold
            self._account_locked = True # account locked

        #limit withdrawal
    def withdrawal(self, amount):
        if self._account_locked == False:
            if 0 < amount <= 20000:
             self._balance -= amount
             print(f"Savings: Withdrew ${amount} (limit: $20)")
            else:
             print('Savings withdrawal limit exceeded ($20k max)')
        else: 
            print(' account locked  deposit exceeded')

# Savings_Account[1].deposit(60000)  
# Savings_Account[1].withdrawal(30000)  
# print(Savings_Account[1].get_balance())

class current_account(Bankingsystem):
 
    def __init__(self, balance, account_number, account_name):
        super().__init__(balance, account_number, account_name)

    Overdraft = -300000
    def withdrawal(self, amount):
        if self._balance >= 500000:
             if (self._balance - amount) >= self.Overdraft:
                  self._balance -= amount
             else:
                 print('Invalid Transactions Overdraft exceeded')
        else:
            print('Invalid Transactions')

Current_Account =  [current_account(200000,'0198876544','Manuel shumi'),
                                 current_account(500000,'0123467897','omowumi Akinlosotu'),
                                 current_account(5000000,'0176443776', 'Tomilola  Promise'),
                                 current_account(900000,'0123467787','Sophie Meru')] 
# Current_Account[0].deposit(60000)
# Current_Account[2].withdrawal (5500000)
# print(Current_Account[2].get_balance())

       

class InterestAccount(Bankingsystem):
    SAVINGS_RATE = 0.08 #class attribute
    CURRENT_RATE = 0.02
    def __init__(self, balance, account_number, account_name):
        super().__init__(balance, account_number, account_name)


   
    def apply_interest(Self):
        match Self:
            case _ if isinstance(Self, savings_account):
                rate = InterestAccount.SAVINGS_RATE
                
            case _ if isinstance(Self, current_account):
                rate = InterestAccount.CURRENT_RATE
                
            case _:
                print("❌ Interest is not available for this type account")
                return

        interest = (Self._balance * rate) 
        Self._balance += interest
        print(f'Interest is +${interest} → Total Balance is ${Self._balance}')


Savings_Account = [savings_account(60000,'01976876544','Tomi shade'),
                                 savings_account(60000,'0123467897','Ajibose Shukurat'),
                                 savings_account(10000,'0176443776', 'leah Kiohra'),
                                 savings_account(0,'0123467787','Evangeline mithamo')]
Current_Account =  [current_account(200000,'0198876544','Manuel shumi'),
                                 current_account(500000,'0123467897','omowumi Akinlosotu'),
                                 current_account(5000000,'0176443776', 'Tomilola  Promise'),
                                 current_account(900000,'0123467787','Sophie Meru')] 

# InterestAccount.apply_interest(Savings_Account[0])
# InterestAccount.apply_interest(Current_Account[2])

# Part A: Banking System - Accounts include Savings, Current, and Interest Accounts. - Some accounts allow overdraft, some do not. - Interest is calculated differently depending on account type. 
# Part B: Transport Card System - A single card works on buses, trains, and ferries. - Each transport type has different fare rules. - Discounts apply differently depending on transport.
#top up

class Transport_system:
    
    def __init__(self, balance, Card_id, distance ):
        self._balance = balance
        self.Card_id = Card_id
        self.distance = distance

    def Top_up(self,amount):
             self._balance += amount
        


    def pay_fare(self,distance):
            if self._balance > 0:
             self._balance -= distance
            else:
                print('Card Declined')
    def get_balance(self):
        return self._balance

bus = [Transport_system(30,'012333','56'),Transport_system(70,'012333','56')]
train =Transport_system (80,'98566','98')
ferry = Transport_system(90,'98765','99')

bus[0].Top_up(60)
ferry.pay_fare(67)
print(bus[0].get_balance())
print(ferry.get_balance())



class Bus(Transport_system):
    min_fare_amount = 2
    # km
    Distance1_Berger = 4.5
    Distance2_Iyana_ipaja = 3.5
    Distance3_Island = 6
    
    def pay_fare(self, distance):
        rate = 0
        if self._balance >= Bus.min_fare_amount:
            if distance == Bus.Distance1_Berger:
                rate = Bus.Distance1_Berger
            elif distance == Bus.Distance2_Iyana_ipaja:
                rate = Bus.Distance2_Iyana_ipaja
            elif distance == Bus.Distance3_Island:
                rate = Bus.Distance3_Island
            else:
                print('Invalid Distance')
        else:
            print('Card declined due to Insufficient Balance')
        
        Total_fare = (Bus.min_fare_amount * rate) 
        if Total_fare <= self._balance:
            self._balance -= Total_fare
            print(f' fee is {Total_fare} and Balance {self._balance}')
        else:
             print('Balance cannot cover fare')
bus = [Bus(6,'23456','Berger'),
        Bus(2,'78654','Island'),
       Bus(8,'67549','Iyana_Paja')]

   
#bus[2].pay_fare(3.5)


class Train(Transport_system):
    
    #distance
    Nairobi = 25
    Voi = 35
    Mombasa = 65
    fare = 0

    def Booking_app(self, distance):
        fare = 0
      
        if distance ==  Train.Nairobi:
                fare = 5
        elif distance == Train.Voi:
                fare = 15
        elif distance == Train.Mombasa:
                fare = 20
        else:
                print('Invalid Distance')
       
        Total_fare = (fare * distance) 
        return Total_fare
    
    def pay_fare(self, distance):
        Total_fare =self.Booking_app(distance)
        if Total_fare <= self._balance:
            self._balance -= Total_fare
            print(f' fee is ${Total_fare} and Balance ${self._balance}')
        else:
             print('Balance cannot cover fare')

      
Train1 = [Train(78,'23456','Berger'),
        Train(800,'78654','Island'),
       Train(1800,'67549','Iyana_Paja')]
Train1[1].pay_fare(25)

class Ferry(Transport_system):
    #distance in km
    Ogun = 15
    Oyo = 10
    Lagos = 20
   
 
    def Booking_app(self, distance):
        fare = 0
        
        if distance == Ferry.Ogun:
            fare = 6.5
        elif distance == Ferry.Oyo:
                fare = 9.
        elif distance == Ferry.Lagos:
                fare = 4.8
        else:
                print('Invalid Distance')
        Total_fare = (fare * distance) 
        return Total_fare
        
 
    def pay_fare(self, distance):
        Total_fare = self.Booking_app(distance)
 
        if Total_fare <= self._balance:
            self._balance -= Total_fare
            print(f'Fee is ${Total_fare} and Balance is ${self._balance}')
        else:
            print(f'Balance is ${self._balance} Balance cannot cover fare ')
 
Ferry1 = [Ferry(8, '1234', 'Ogun'),
            Ferry(29, '2611', 'Oyo'),
                Ferry(18, '2216', 'Lagos')]
 
#Ferry1[1].pay_fare(Ferry.Oyo)
 
 
class Discount(Transport_system):
    """Instance-based discount helper for a transport object.

    Create with a transport instance: `d = Discount(ferry_instance)`.
    Use `d.top_up(amount)` to top up, and `d.apply_discount()` to apply
    the transport-specific discount based on the current balance.
    """
    BUS_RATE = 0.05  #5% class bus
    TRAIN_RATE = 0.15 #15% class train
    FERRY_RATE = 0.20 #20% class ferry

    def __init__(self, transport: Transport_system):
        self.transport = transport

    def top_up(self, amount: float):
        return self.transport.Top_up(amount)

    def apply_discount(self, top_up_amount: float = 0):
        """Apply discount using the transport's current balance.

        If `top_up_amount` is provided, top up the transport first so
        the discount uses the new balance.
        """
        if top_up_amount:
            self.top_up(top_up_amount)

        balance = self.transport._balance

        if isinstance(self.transport, Bus):
            rate = Discount.BUS_RATE
            threshold_balance = 10
        elif isinstance(self.transport, Train):
            rate = Discount.TRAIN_RATE
            threshold_balance = 30
        elif isinstance(self.transport, Ferry):
            rate = Discount.FERRY_RATE
            threshold_balance  = 100
        else:
            print("❌ Discount is not available for this transport type")
            return

        if balance >= threshold_balance:
            discount = balance * rate
            self.transport._balance += discount
            print(f"Applied discount {discount}. New balance: {self.transport._balance}")
        else:
            print(f"Balance {balance} below threshold ({threshold_balance}) —  Top up to qualify for discount.")


# Ferry1[0].Top_up(20) # top up
# Discount(Ferry1[0]).apply_discount()
#class(Top_up).apply_discount()
 