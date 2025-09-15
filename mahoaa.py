class Ceasar: 
    def __init__(self, plaintext, key, ciphertext=""):
        self.plaintext=plaintext
        self.key=key
        self.ciphertext=ciphertext

    def MaHoa(self):
        self.ciphertext=""
        for c in self.plaintext:
            if c!='':
                so = ord(c) - 65;
                so = (so+self.key)%26
                self.ciphertext=self.ciphertext+chr(so+65)
            else: 
                self.ciphertext=self.ciphertext+c
        return self.ciphertext
def main(): 
    p = input("Nhap chuoi can ma hoa: ")
    p = p.upper()
    key = int(input("Nhap key: "))
    CCeasar = Ceasar(p, key)
    c = CCeasar.MaHoa()
    print("Ket qua ma hoa: ",c)    
if __name__=="__main__": 
    main()
    