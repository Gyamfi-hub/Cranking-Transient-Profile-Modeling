import serial
import time

def initialize_serial(port, baud_rate=9600, timeout=1):
    """Initialize the serial connection."""
    ser = serial.Serial(
        port=port,
        baudrate=baud_rate,
        bytesize=serial.EIGHTBITS,
        parity=serial.PARITY_NONE,
        stopbits=serial.STOPBITS_ONE,
        timeout=timeout
    )
    return ser

def send_command(ser, command):
    """Send a command to the PSU."""
    ser.write((command + '\r').encode())  # Append \r (carriage return) as command termination
    time.sleep(0.1)  # Short delay to ensure command is processed

def read_response(ser):
    """Read the response from the PSU."""
    response = ser.readline().decode().strip()
    return response

def simulate_crank_transient(ser, volt_steps, step_ms, i_limit):
    """Simulate a crank transient on the PSU."""
    # Reset and clear any existing settings
    send_command(ser, '*RST')
    send_command(ser, '*CLS')

    # Switch to LIST mode and clear previous steps
    send_command(ser, 'LIST:MODE SEQUENCE')
    send_command(ser, 'LIST:STEP:RESET')

    # Define each step
    step_s = step_ms / 1000.0
    for idx, V in enumerate(volt_steps, start=1):
        send_command(ser, f'LIST:VOLT {idx},{V}')
        send_command(ser, f'LIST:CURR {idx},{i_limit}')
        send_command(ser, f'LIST:STEP:TIME {idx},{step_s}')

    # Run the sequence once and start
    send_command(ser, 'LIST:TRIGger:COUNt 1')
    send_command(ser, 'OUTPut ON')
    send_command(ser, 'LIST:STAR T')

    # Wait for the sequence to complete
    time.sleep(len(volt_steps) * step_s + 0.5)

    # Turn off the output
    send_command(ser, 'OUTP OFF')

if __name__ == '__main__':
    port = 'COM5'  # Update to your actual COM port
    volt_steps = [12, 8, 6, 7, 9, 11, 13]
    step_ms = 200
    current_lim = 50

    # Initialize the serial connection
    ser = initialize_serial(port)

    try:
        # Sanity check to ensure communication
        send_command(ser, '*IDN?')
        response = read_response(ser)
        print("Found PSU:", response)

        # Simulate crank transient
        simulate_crank_transient(ser, volt_steps, step_ms, current_lim)

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # Close the serial connection
        ser.close()
import serial
import time

def initialize_serial(port, baud_rate=9600, timeout=1):
    """Initialize the serial connection."""
    ser = serial.Serial(
        port=port,
        baudrate=baud_rate,
        bytesize=serial.EIGHTBITS,
        parity=serial.PARITY_NONE,
        stopbits=serial.STOPBITS_ONE,
        timeout=timeout
    )
    return ser

def send_command(ser, command):
    """Send a command to the PSU."""
    ser.write((command + '\r').encode())  # Append \r (carriage return) as command termination
    time.sleep(0.1)  # Short delay to ensure command is processed

def read_response(ser):
    """Read the response from the PSU."""
    response = ser.readline().decode().strip()
    return response

def set_voltage_for_duration(ser, voltage, duration):
    """Set the voltage to a specified value for a certain duration."""
    # Reset and clear any existing settings
    send_command(ser, '*RST')
    time.sleep(0.5)
    send_command(ser, '*CLS')
    time.sleep(0.5)

    # Set the voltage
    send_command(ser, f'VOLTage {voltage}')
    response = read_response(ser)
    print(f"Set voltage response: {response}")
    
    # Turn on the output
    send_command(ser, 'OUTPut ON')
    response = read_response(ser)
    print(f"Output on response: {response}")

    # Read back the set voltage to verify
    send_command(ser, 'VOLT?')
    response = read_response(ser)
    print(f"Verification voltage: {response}V")

    # Wait for the specified duration
    time.sleep(duration)

    # Turn off the output
    send_command(ser, 'OUTPut OFF')
    response = read_response(ser)
    print(f"Output off response: {response}")

if __name__ == '__main__':
    port = 'COM5'  # Update to your actual COM port
    voltage = 6.0  # Desired voltage
    duration = 20  # Duration in seconds

    # Initialize the serial connection
    ser = initialize_serial(port, timeout=10)  # Increase timeout to 10 seconds

    try:
        # Sanity check to ensure communication
        send_command(ser, '*IDN?')
        response = read_response(ser)
        print("Found PSU:", response)

        # Set the voltage to 6V for 20 seconds
        set_voltage_for_duration(ser, voltage, duration)

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # Close the serial connection
        ser.close()
