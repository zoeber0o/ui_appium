import requests
import time
import hashlib
import urllib

def api_sign_request(params_dict: dict, app_secret: str):
    sorted_params = sorted(params_dict.items(), key=lambda x: x[0])
    param_list = [f"{k}={v}" for k, v in sorted_params]
    param_list.append(f"app_secret={app_secret}")
    sign_str = "&".join(param_list).encode("utf-8")
    return hashlib.md5(sign_str).hexdigest()

def build_query_string(extra_params=None):
    if not extra_params:
        extra_params = {}
    app_id = extra_params.get("app_id", 'Qp755pyE')
    app_secret = extra_params.get("app_secret", "moCVR94RNNeAnCRU7iWTwZ")
    if 'app_secret' in extra_params:
        del extra_params["app_secret"]
    nonce = int(time.time() * 1000)
    param_dict = {
        "locale": "zh-Hans-CN",
        "nonce": nonce,
        "app_id": app_id,
        "token": "test_user_token",
        "pkg": "com.miaohui.smartkeyboard",
        "version": "v1.0",
        "os_version": "17.1",
        "device": "iPhone 12",
    }
    param_dict.update(extra_params)
    sign = api_sign_request(param_dict, app_secret)
    param_dict['sign'] = sign
    return urllib.parse.urlencode(param_dict)

if __name__ == '__main__':
    admin_token = "CE25F5CD-C793-4C51-82B3-5DD483F11385"
    query_string = build_query_string({
        "pkg": "com.miaohui.smartkeyboard"
    })
    url = f"http://api.helix.apitonx.com/v1/apple/_admin/{admin_token}/invalidate?{query_string}"
    resp = requests.post(url)