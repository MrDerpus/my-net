'''
my-net v1.0.0
Now I don't have to leave my room to see if anyone is is home.


Author: MrDerpus

Python 3.12.2
Ubuntu 24.04.3 LTS

python3 main.py --console_output && timeout -k 5s 60s python3 -m http.server

'''
from rich.traceback import install; install(show_locals=True)
from rich.console   import Console; Print = Console().print
from rich.table     import Table;


import argparse
parser = argparse.ArgumentParser(description='Who is connected to the network?')
parser.add_argument('--loop',           action='store_true',  help='Calling this will loop every <wait_time> seconds, until CTRL+C.')
parser.add_argument('--wait_time',      metavar='wait_time',  help='Time in seconds it will wait to execute the loop.', type=int, default=35)
parser.add_argument('--head',           action='store_false', help='Display Playwright automated browser.')
parser.add_argument('--console_output', action='store_true',  help='Enable console output and show defined list items.')
parser.add_argument('--show_all',       action='store_true',  help='Enable console output and show all items on network.')
args = parser.parse_args()
loop:bool = args.loop
wait_time:int = args.wait_time
head_mode:bool = args.head
console_output:bool = args.console_output
show_all:bool = args.show_all

# if console output and show all flag are both TRUE, set console output to false.
if console_output and show_all: console_output = False

import re
from playwright.sync_api import Playwright, sync_playwright, expect


# read tome data (user input)
import json
from TOME import TOME # TOME v1.5.0
settings:dict  = TOME.read('devices.tome')
user_data:dict = settings['table']
gateway:str = settings['gateway'][0]
url:str   = gateway['url']
uname:str = gateway['username']
passw:str = gateway['password']
block:bool = gateway['block']

if block:
	import sys
	Print('Please set block to false inside of `devices.tome`')
	sys.exit()





def run(playwright: Playwright) -> None:
	browser = playwright.firefox.launch(headless=head_mode)
	context = browser.new_context()
	page = context.new_page()

	# Login
	page.goto(url)
	page.get_by_role('textbox', name='Username').fill(uname)
	page.get_by_role('textbox', name='Password').fill(passw)
	page.get_by_role('button',  name='Log in').click()

	# Login error skip
	login_error = page.locator("#confirm-yes")
	if login_error.is_visible(timeout=3000):
		login_error.click()

	# Skip default password change
	page.get_by_role('button',  name='Skip').click()
	page.locator('#alert-container').get_by_role('button', name='Skip').click()
	
	# Collect IPs & Mac addresses from first list 
	page.wait_for_load_state('networkidle')
	rows = page.locator('#bodyWlRe0Stat tr')



	# Setup for table
	if show_all:
		table = Table(title='Connected Network Devices')
		#table.add_column('List number',       style='#00FFFF')
		table.add_column('Device Name',       style='#FFFF00')
		table.add_column('IP Address',        style='#00FF00')
		table.add_column('MAC Address',       style='#FF0000')
		table.add_column('Connection Type',   style='#00FFFF')
		table.add_column('link rate',         style='#7A0F2F')
		#table.add_column('Modem Mac Address', style='#3A7A0F')
	elif console_output:
		table = Table(title='Filtered List ')
		table.add_column('MAC Address',       style='#FFFF00')
		table.add_column('Name',              style='#00FF00')
		table.add_column('Device Type',       style='#FF0000')
		table.add_column('Status',            style='#00FFFF')


	# Filter data
	connected_macs = set()
	for j in range(rows.count()):
		cols = rows.nth(j).locator('td')

		#device_id  :str = cols.nth(0).inner_text().strip()
		device_name:str = cols.nth(1).locator('input').input_value().strip()
		ip_address :str = cols.nth(2).inner_text().strip()
		mac_address:str = cols.nth(3).inner_text().upper().strip()
		conn_type  :str = cols.nth(4).inner_text().strip()
		link_rate  :str = cols.nth(5).inner_text().strip()
		#attached_to:str = cols.nth(6).inner_text().strip()

		connected_macs.add(mac_address)

		# Add all found items to a table, to be displayed
		if show_all:
			table.add_row(device_name, ip_address, mac_address, conn_type, link_rate)

	# Output data to Json file, to be displayed on webpage
	output_data:list = []
	for device in user_data:
		mac = device['mac_address']
		status = 1 if mac in connected_macs else 0

		output_data.append({
			'mac_address': mac,
			'name': device['name'],
			'device_type':device['device_type'],
			'status': status
		})

	# Prints all items found on network in a table
	if show_all: Print(table)

	# write displayable json
	with open('devices.json', 'w') as f:
		json.dump(output_data, f, indent=4)


	# Display only cared about items, defined in devices.tome
	if console_output:
		for entry in range(len(output_data)):
			data = output_data[entry]
			#Print(data['name'])
			table.add_row(data['mac_address'], data['name'], data['device_type'], str(data['status']))
		Print(table)

	# Logout
	page.get_by_role('link',   name='Log out').click()
	page.get_by_role('button', name='Yes').click()

	# ---------------------
	context.close()
	browser.close()





# ========================================================
if __name__ == '__main__':
	# Run.
	if loop == True:
		from time import sleep
		while True:
			with sync_playwright() as playwright:
				run(playwright)
			sleep(wait_time)

	else:
		with sync_playwright() as playwright:
			run(playwright)