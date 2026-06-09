import phonenumbers                                             #phonenumbers imported
from track_number import number1                                #number1 variable imported from the other file

from phonenumbers import geocoder                               #geocoder is a built in function of phonenumbers which we've imported 
ch_nmber = phonenumbers.parse(number1, "CH")                    #c in ch stands for country and h stands for history
print(geocoder.description_for_number(ch_nmber, "en"))          #geocoder is called and description of number

from phonenumbers import carrier                                #carrier is imported so that we can know the service provider name 
service_nmber = phonenumbers.parse(number1 , 'RO')              #made new variable and phonenumbers is called and two parameters are given
print(carrier.name_for_number(service_nmber, "en"))             #carrier is called and print







#we pip install phonenumbers