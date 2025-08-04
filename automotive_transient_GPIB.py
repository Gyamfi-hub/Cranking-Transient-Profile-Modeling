import pyvisa
import time

def simulate_crank_transient(resource, volt_steps, step_ms, i_limit):
    rm = pyvisa.ResourceManager()
    psu = rm.open_resource(resource)

    # Configure VISA session parameters
    psu.timeout = 5000  # Timeout in milliseconds
    psu.write_termination = '\n'
    psu.read_termination = '\n'

    # Sanity check link
    idn = psu.query('*IDN?')
    print("Found PSU:", idn)

    # Reset and clear
    #psu.write('*RST')
    psu.write('*CLS')

    # Seting step size
    step_s = step_ms / 1000.0
    
    # Turn on the output
    psu.write('OUTP ON')

    # Set the current limit
    psu.write(f'CURR {i_limit}')

    # # Turn on the output
    # psu.write('OUTP ON')

    #stable 12V for 15 seconds
    start_time = time.time()
    while((time.time() - start_time) < 5):
        psu.write(f'VOLT 12')


    #sending oscope voltage points
    for idx, V in enumerate(volt_steps, start=1):
        psu.write(f'VOLT {V}')
        print(f'Step {idx}: Set VOLT {V} V, CURR {i_limit} A')
        # time.sleep(step_s)

    
    # Verify the last set voltage and current
    final_voltage = psu.query('VOLT?').strip()
    final_current = psu.query('CURR?').strip()
    print(f'Final Voltage: {final_voltage} V')
    print(f'Final Current: {final_current} A')

    #Wait for the sequence to complete
    # total_duration = len(volt_steps) * step_s
    # print(f'Waiting for {total_duration + 0.2} seconds...')
    # time.sleep(total_duration + 0.2)

    # Turn off the output
    #psu.write('OUTP OFF')
    psu.close()

if __name__ == '__main__':
    resource = 'GPIB0::4::INSTR'  # Replace with your actual GPIB address
    volt_steps = [12, 8, 6, 7, 9, 11, 13]
    step_ms = 200  # Step time in milliseconds
    current_lim = 5 # Current limit in Amps

    simulate_crank_transient(resource, volt_steps, step_ms, current_lim)
