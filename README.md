# my-net

A tool to scan who is connected to my network.<br>
This only works on this type of router. Seriously:<br>
**VX220-G2v**
```
Version: v1.0.0

Python 3.12.3
Ubuntu Linux 24.04.3

TOME: v1.5.0
-------------------------

This works by using a headless playwright browser, to scrape the gateway
page and outputting the results to `devices.json` which is displayed
using a http server.
```

------

# Setup:
```sh
# may take up to 5 minutes .to install everything.

chmod +x ./setup.sh
./setup.sh
```

------
# Usage:
```sh
# Display help menu.
python3 main.py --help

# Loop indefinitely every 60 seconds
python3 main.py --loop --wait_time 60

# Enable devices.json to be displayed to a webpage 
python3 main.py --loop --wait_time 30 & python3 -m http.server

# Display playwright automated browser, and output all scarped items to the console.
python3 main.py --head --show_all

# Output the status of the desired items in devices.tome
python3 main.py --console_output


# If both console_output AND show_all are both enabled, show_all is prioritized.
```

------