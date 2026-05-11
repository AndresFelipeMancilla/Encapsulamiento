class CarteraCripto:
    def __init__(self, Usuario):
        self.__Usuario = Usuario
        self.__Saldo_Btc = 0.0
    def Consultar_Saldo(self):  # Metodo para consultar saldo
        return self.__Saldo_Btc
    def Comprar_Btc(self, Monto_Usd, Precio_Actual_Btc):  # Metodo para comprar BTC
        Btc_Comprado = Monto_Usd / Precio_Actual_Btc
        self.__Saldo_Btc += Btc_Comprado
        print("Compra realizada.")
        print("BTC comprado:", Btc_Comprado)
        print("Saldo actual:", self.__Saldo_Btc)
    def Vender_Btc(self, Monto_Btc, Precio_Actual_Btc):  # Metodo para vender BTC
        if Monto_Btc <= self.__Saldo_Btc:
            self.__Saldo_Btc -= Monto_Btc
            Dinero_Recibido = Monto_Btc * Precio_Actual_Btc
            print("Venta realizada.")
            print("USD recibido:", Dinero_Recibido)
            print("Saldo restante:", self.__Saldo_Btc)
        else:
            print("Error: No tienes suficiente BTC disponible.")



# Testing
Usuario1 = CarteraCripto("Carlos")
Usuario1.Comprar_Btc(1000, 50000)
print("Saldo BTC:", Usuario1.Consultar_Saldo())
Usuario1.Vender_Btc(0.01, 50000)
print("Saldo final:", Usuario1.Consultar_Saldo())