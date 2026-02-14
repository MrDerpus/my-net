document.addEventListener('DOMContentLoaded', async () =>
{
	try
	{
		// Read json file
		const response = await fetch(`devices.json?t=${Date.now()}`);
		if(!response.ok){ throw new Error('Failed to load JSON'); }
		const data = await response.json();


		// Loop through json data and update the webpage
		let list = document.getElementById('list');
		for(var i = 0; i < data.length; i++)
		{
			let status = null;
			if(data[i].status == 1){ status = 'home'; }
			else{ status = 'away'; }

			const row = document.createElement('tr');
			row.innerHTML = (
				`<td>${data[i].mac_address}</td>
				<td>${data[i].ip_address}</td>
				<td>${data[i].name}</td>
				<td>${data[i].device_type}</td>
				<td class="${status}">${status.toUpperCase()}</td>`
			);
			list.appendChild(row);
		}
	}catch(error){ console.error(error); }
});