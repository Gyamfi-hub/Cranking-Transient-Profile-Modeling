import pyvisa

# UPDATE THIS TO YOUR ACTUAL COM PORT IDENTIFIER
RESOURCE_STRING = 'ASRL5::INSTR'

print(f"Attempting to connect to: {RESOURCE_STRING}")
rm = pyvisa.ResourceManager()
print(f"Available VISA resources: {rm.list_resources()}")

psu = None  # Initialize psu to None
try:
    psu = rm.open_resource(RESOURCE_STRING)

    # === Configure Serial Parameters (MUST MATCH PSU SETTINGS) ===
    psu.baud_rate = 9600
    psu.data_bits = 8
    psu.parity = pyvisa.constants.Parity.none
    psu.stop_bits = pyvisa.constants.StopBits.one
    
    # === Flow Control (Check PSU Manual!) ===
    # psu.flow_control = pyvisa.constants.FlowControl.none # Or specific flow control
    
    # === Termination Characters (Check PSU Manual!) ===
    # Common settings, but verify with your PSU's manual
    psu.write_termination = '\r\n'
    psu.read_termination = '\n' # TRY CHANGING THIS to '\r\n' or '\r' if issues persist

    # === Timeout ===
    # 5-10 seconds is usually enough for an *IDN? query once communication is established.
    # Your 20s timeout is fine for initial debugging.
    psu.timeout = 10000  # 10 seconds

    print("Serial parameters configured. Attempting to query *IDN?...")
    idn_response = psu.query('*IDN?')
    print(f"Successfully connected to: {idn_response.strip()}")

except pyvisa.errors.VisaIOError as e:
    print(f"VISA I/O Error: {e}")
    print("Suggestions:")
    print("- Double-check COM port, all serial parameters (baud, data bits, parity, stop bits, flow control) match PSU settings.")
    print("- Verify correct RS232 cable type (null modem vs. straight-through).")
    print("- Ensure PSU is in remote/RS232 mode.")
    print("- Experiment with different read_termination characters (e.g., '\\r\\n', '\\r').")
    print("- Test with a separate serial terminal program (PuTTY, Tera Term).")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    if psu:
        try:
            psu.close()
            print("PSU resource closed.")
        except pyvisa.errors.VisaIOError as e:
            print(f"Error closing PSU resource: {e}")
    rm.close()
    print("Resource manager closed.")