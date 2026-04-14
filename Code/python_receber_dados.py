import serial

ser = serial.Serial('Com4',9600)

# Abra o arquivo .dat para escrita
f = open('dados.dat', 'w')

while True:
    data = ser.readline()
    print(data)
    with open("dados.dat", "a") as f:
        # Decode the bytes to a string using the UTF-8 encoding
        data_str = data.decode("utf-8")
        # Write the string to the file
        f.write(data_str)
    
ser.close()
# Feche o arquivo quando terminar
f.close()