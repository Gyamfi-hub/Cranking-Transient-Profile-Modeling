import pyvisa
import time

def simulate_crank_transient(resource, volt_steps, step_ms, i_limit):
    rm  = pyvisa.ResourceManager()
    psu = rm.open_resource(resource)

    # Make sure VISA is talking USB-TMC, set terminations & timeout
    psu.timeout           = 5000
    psu.write_termination = '\n'
    psu.read_termination  = '\n'

    # Sanity check link
    idn = psu.query('*IDN?')
    print("Found PSU:", idn)

    # Reset & clear
    psu.write('*RST')
    psu.write('*CLS')

    # Switch to LIST sequencing & wipe old steps
    psu.write('LIST:MODE SEQUENCE')
    psu.write('LIST:STEP:RESET')

    # Define each step
    step_s = step_ms / 1000.0
    for idx, V in enumerate(volt_steps, start=1):
        psu.write(f'LIST:VOLT {idx},{V}')
        psu.write(f'LIST:CURR {idx},{i_limit}')
        psu.write(f'LIST:STEP:TIME {idx},{step_s}')

    # run once, then fire
    psu.write('LIST:TRIGger:COUNt 1')
    psu.write('OUTPut ON')
    psu.write('LIST:STAR T')

    # Wait & shut down
    time.sleep(len(volt_steps)*step_s + 0.2)
    psu.write('OUTP OFF')
    psu.close()

if __name__ == '__main__':
    resource    = 'GPIB0::4::INSTR'
    volt_steps  = [12, 8, 6, 7, 9, 11, 13]
    step_ms     = 20
    current_lim = 9

    simulate_crank_transient(resource, volt_steps, step_ms, current_lim)