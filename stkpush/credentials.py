import requests
import json
from requests.auth import HTTPBasicAuth
from datetime import datetime
import base64


class MpesaC2bCredential:
    consumer_key = '2FYOSed6i90yWR4o9IlfjJtdt6bba1SE6pLJwbMeQ0MrfjK6'
    consumer_secret = 'Hm7JFHn48nfRxdfT9VoYA5XRvPrXUIayngVSdKjqwoVGPAGnboqZnCZrmgMKd3jf'
    api_URL = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest'


class MpesaAccessToken:
    r = requests.get(MpesaC2bCredential.api_URL,
                     auth=HTTPBasicAuth(MpesaC2bCredential.consumer_key, MpesaC2bCredential.consumer_secret))
    mpesa_access_token = json.loads(r.text)
    validated_mpesa_access_token = mpesa_access_token["access_token"]


class LipanaMpesaPassword:
    lipa_time = datetime.now().strftime('%Y%m%d%H%M%S')
    Business_short_code = "174379"
    OffSetValue = '0'
    passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'

    data_to_encode = Business_short_code + passkey + lipa_time

    online_password = base64.b64encode(data_to_encode.encode())
    decode_password = online_password.decode('utf-8')
# import requests
# from requests.auth import HTTPBasicAuth
# from django.conf import settings
#
# def get_access_token():
#         url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
#         consumer_key = settings.CONSUMER_KEY
#         consumer_secret = settings.CONSUMER_SECRET
#
#         response = requests.get(url, auth=HTTPBasicAuth(consumer_key, consumer_secret))
#         data = response.json()
#
#         if "access_token" in data:
#             return data["access_token"]
#         else:
#             print("Error fetching token:", data)
#             return None