echo "; The default gateway to access modem.
gateway[url:str, username:str, password:str, block:bool]:
	http://192.168.1.1/, <username-here>, <password-here>, TRUE

; This list of MAC Address you wish output the status to devices.json
table[mac_address:str, name:str, device_type:str]:
	A1:B2:C3:D4:E5:F6, John Doe, iPhone
	6F:5E:4D:3C:2B:1A, Jane Doe, Android
	3C:2B:1A:6F:5E:4D, Toaster,  Smart Toaster
!" > devices.tome


python3 -m venv venv
source venv/bin/activate
pip install -r reqs.txt

playwright install