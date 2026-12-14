def convert_c_to_f(temp_celsuis):
    temp_in_farenheit= temp_celsuis * 1.8 + 32
    return temp_in_farenheit
     
temperature_in_f = convert_c_to_f(25)
print(temperature_in_f)
