class Payment_Method:
    
    def __init__(self, card_number, bank, user_id, payment_type):
        
        self.card_number = card_number
        self.bank = bank
        self.user_id = user_id
        self.payment_type = payment_type