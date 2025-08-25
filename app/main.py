from config.main import LOGIN, PASSWORD
import beget_openapi_auth
from beget_openapi_auth.apis.tags import auth_service_api
from beget_openapi_auth.model.auth_auth_request import AuthAuthRequest
import beget_openapi_vps as vps
from beget_openapi_vps.apis.tags import manage_service_api
from misc.helpers import to_plain, print_vps_table


token = None

configuration = beget_openapi_auth.Configuration(
    host = "https://api.beget.com"
)
configuration.access_token = token

def get_token():
    token = None
    # Enter a context with an instance of the API client
    with beget_openapi_auth.ApiClient(configuration) as api_client:
        # Create an instance of the API class
        api_instance = auth_service_api.AuthServiceApi(api_client)
        auth_auth_request = AuthAuthRequest(
            login=LOGIN,
            password=PASSWORD,
            code="",
            save_me=True,
        ) # AuthAuthRequest |

        try:
            api_response = api_instance.auth_service_auth(auth_auth_request)
            token = api_response.body['token']
        except beget_openapi_auth.ApiException as e:
            print("Exception when calling AuthServiceApi->auth_service_auth: %s\n" % e)

        return token

def get_vps_list(api_token: str):
    vps_cfg = vps.Configuration(host="https://api.beget.com")
    vps_cfg.access_token = api_token  # тот самый JWT
    vps_api = manage_service_api.ManageServiceApi(vps.ApiClient(vps_cfg))
    servers = vps_api.manage_service_get_list()
    return servers.body['vps']

token = get_token()
print_vps_table(to_plain(get_vps_list(token)), show_ssh_keys=False)