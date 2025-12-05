# SeedScripts
Repo created to store data seeding scripts for use with projects. Especially AI projects that require a lot of data.

## temperature-sensors
This is a seed script to create data according to the following rules:

### Data Model:
Timestamp, SensorID, InternalTemperature, ExternalTemperature, FanSpeed, Fault, 

Timestamp               The time the reading is taken, 
SensorID                The ID of the temperatire sensor (1-5)
InternalTemperature     The reading from the sensor
ExternalTemperature     The outside temperature
FanSpeed                A reading of rather the fan is engaged or not. (Off, Low, High)
Fault                   A flag to indicate a fault state

### Description:
Internal Temperature should be in the range of 3 degrees Celsius to 5 degrees Celsius measured in 0.1 increments.
External temperature can rage from -10c to 45c. 

If the internal temperature is more then 1 degree away from the normal range, the fans should be set to low. If the temperature is more then 2 degrees outside the normal range the fan should be set to high. If the internal temperature is more than 5 degrees outside of the normal range, or if the fan is less than 5 degrees but the fan is not engaged appropriately, then the Fault flag should be set. A high temperature fault is more likely if the external temperature is above 30c and a low temperature fault is more likely if the external temperature is below 0. Each sensor reports it's temperature every 10 minutes.
