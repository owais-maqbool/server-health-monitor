import subprocess

def collect_server_health():
    # Linux commands used to collect server information
    commands = [
        ["Hostname", ["hostname"]],
        ["Date and Time", ["date"]],
        ["Uptime", ["uptime"]],
        ["CPU Load", ["cat", "/proc/loadavg"]],
        ["Disk Usage", ["df", "-h", "/"]],
        ["Memory Usage", ["free", "-h"]],
        ["IP Address", ["hostname", "-I"]]
    ]

    # Store collected information as key-value pairs
    server_info = {}

    for item in commands:
        name = item[0]
        command = item[1]
        print("Collecting", name)

        # Execute commands and capture their output
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )
            server_info[name] = result.stdout.strip()

        # Handle command execution errors
        except FileNotFoundError:
            server_info[name] = "Command not found"

        except subprocess.CalledProcessError:
            server_info[name] = "Command failed"

    print("\nSERVER INFORMATION COLLECTED")
    print(server_info)

    # Generate and save the server health report
    with open("health_report.txt", "w") as file:
        file.write("SERVER HEALTH REPORT\n")
        file.write("====================\n\n")

        for name, value in server_info.items():
            file.write(name + ":\n")
            file.write(value + "\n\n")

    print("\nHealth report saved successfully!")

collect_server_health()

