import pyvisa
import time

def set_voltage_gpib(resource_name, voltage):
    rm = pyvisa.ResourceManager()
    psu = rm.open_resource(resource_name)

    # Optional: set timeout and terminations if needed
    psu.timeout = 5000  # in milliseconds
    psu.write_termination = '\n'
    psu.read_termination = '\n'

    # Reset the instrument
    psu.write('*RST')
    time.sleep(0.1)

    # Turn on output
    psu.write('OUTP ON')

    # Set voltage
    psu.write(f'VOLT {voltage}; CURR 2')
    time.sleep(0.01)
    

    

    # Query to verify voltage
    actual_voltage = psu.query('VOLT?').strip()
    print(f'Set voltage to: {actual_voltage} V')

    # Close the connection
    psu.close()

if __name__ == '__main__':
    resource = 'GPIB0::4::INSTR'  # Replace with your GPIB address
    voltage_to_set = 12
    

    set_voltage_gpib(resource, voltage_to_set)
