# WhatsApp Order Bot
Flas Webhook that validates Twilio WhatsApp messages and store orders in Postgres.

## Run locally
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.wa .env #add your Twilio auth & DB URL
flask --app app run --port 5000


Give Twilio your public URL + /whatsapp.

## Test
Use twilio sandbox to send a WhatsApp message; check 'oders' table.

## Deploy
One-click on Render; set same env vars.