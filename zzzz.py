import re
import requests
import base64
import os
import json
import sys

CONFIG_FILE = "config_rshoka.json"

def clear_screen():
    try:
        os.system('clear' if os.name == 'posix' else 'cls')
    except:
        pass

def banner():
    print("\033[1;35m" + "="*60)
    print("  ███╗   ██╗ ██████╗ ██╗████████╗██╗   ██╗████████╗██╗  ██╗ █████╗ ")
    print("  ████╗  ██║██╔═══██╗██║╚══██╔══╝██║   ██║╚══██╔══╝██║  ██║██╔══██╗")
    print("  ██╔██╗ ██║██║   ██║██║   ██║   ██║   ██║   ██║   ███████║███████║")
    print("  ██║╚██╗██║██║   ██║██║   ██║   ██║   ██║   ██║   ██╔══██║██╔══██║")
    print("  ██║ ╚████║╚██████╔╝██║   ██║   ╚██████╔╝   ██║   ██║  ██║██║  ██║")
    print("  ╚═╝  ╚═══╝ ╚═════╝ ╚═╝   ╚═╝    ╚═════╝    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝")
    print("="*60 + "\033[0m")
    print("\033[1;36m                 မင်္ဂလာပါ - ဟိုဟာဒီဟား\033[0m")
    print("\033[1;32m             Developer: ဘာဟားဒီဟား | @No22006\033[0m")
    print("\033[1;35m" + "="*60 + "\033[0m")

def load_config():
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except (json.JSONDecodeError, IOError, UnicodeDecodeError):
        try:
            os.remove(CONFIG_FILE)
        except:
            pass
    return {}

def save_config(session_url, mac_address, voucher, gateway_ip):
    try:
        config = {
            "session_url": session_url,
            "mac_address": mac_address,
            "voucher": voucher,
            "gateway_ip": gateway_ip
        }
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
    except:
        pass

def replace_mac(url, new_mac):
    try:
        url = re.sub(r'(?<=mac=)[^&]+', new_mac, url)
    except:
        pass
    return url

def get_session_id(session_url, mac_address):
    try:
        final_url = replace_mac(session_url, mac_address)
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'priority': 'u=0, i',
            'referer': final_url,
            'sec-ch-ua': '"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
            'cookie':'sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219e0ddbd9f2152-0df941f2efc6b08-4c657b58-1327104-19e0ddbd9f3a60%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fgemini.google.com%2F%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTllMGRkYmQ5ZjIxNTItMGRmOTQxZjJlZmM2YjA4LTRjNjU3YjU4LTEzMjcxMDQtMTllMGRkYmQ5ZjNhNjAifQ%3D%3D%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%22%2C%22value%22%3A%22%22%7D%2C%22%24device_id%22%3A%2219e0ddbd9f2152-0df941f2efc6b08-4c657b58-1327104-19e0ddbd9f3a60%22%7D'
        }
        response = requests.get(final_url, headers=headers, timeout=15)
        response.raise_for_status()
        match = re.search(r"[?&]sessionId=([a-zA-Z0-9]+)", response.url)
        return match.group(1) if match else None
    except:
        return None

def login_voucher(session_id, voucher):
    try:
        data = {
            "accessCode": voucher,
            "sessionId": session_id,
            "apiVersion": 1
        }
        post_url = base64.b64decode(b'aHR0cHM6Ly9wb3J0YWwtYXMucnVpamllbmV0d29ya3MuY29tL2FwaS9hdXRoL3ZvdWNoZXIvP2xhbmc9ZW5fVVM=').decode()
        headers = {
            "authority": "portal-as.ruijienetworks.com",
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "content-type": "application/json",
            "origin": "https://portal-as.ruijienetworks.com",
            "referer": f"https://portal-as.ruijienetworks.com/download/static/maccauth/src/index.html?RES=./../expand/res/mrlev58jlgslg49ervu&IS_EG=0&sessionId={session_id}",
            "sec-ch-ua": '"Chromium";v="139", "Not;A=Brand";v="99"',
            "sec-ch-ua-mobile": "?1",
            "sec-ch-ua-platform": '"Android"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": 'Mozilla/5.0 (Linux; Android 12; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
        }
        response = requests.post(post_url, json=data, headers=headers, timeout=15)
        response.raise_for_status()
        match = re.search('token=(.*?)&', response.text)
        return match.group(1) if match else None
    except:
        return None

def start_bypass():
    try:
        clear_screen()
        banner()

        config = load_config()
        old_url = config.get("session_url", "")
        old_mac = config.get("mac_address", "")
        old_voucher = config.get("voucher", "")
        old_ip = config.get("gateway_ip", "")

        print("\033[1;33m[+] ပြင်ဆင်ရန် အချက်အလက်များ ထည့်သွင်းပါ (မပြင်လိုလျှင် Enter သာနှိပ်ပါ) -\033[0m\n")

        # Session URL
        print(f"\033[1;34m[ Current URL ]: {old_url[:50]}..." if old_url else "[ No Saved URL ]")
        try:
            session_url = input("\033[1;32m=> WiFi Session URL ထည့်ပါ: \033[0m").strip() or old_url
        except:
            session_url = old_url

        if not session_url:
            print("\033[1;31m[-] URL မရှိဘဲ ဆက်လုပ်၍မရပါ။\033[0m")
            input("\nGo back to menu...")
            return

        # MAC
        print(f"\033[1;34m[ Current MAC ]: {old_mac}\033[0m" if old_mac else "[ No Saved MAC ]")
        try:
            mac_address = input("\033[1;32m=> မိမိ MAC Address ထည့်ပါ: \033[0m").strip() or old_mac
        except:
            mac_address = old_mac

        # Voucher
        print(f"\033[1;34m[ Current Voucher ]: {old_voucher}\033[0m" if old_voucher else "[ No Saved Voucher ]")
        try:
            voucher = input("\033[1;32m=> Voucher Code ထည့်ပါ: \033[0m").strip() or old_voucher
        except:
            voucher = old_voucher

        # Gateway
        print(f"\033[1;34m[ Current Gateway ]: {old_ip}\033[0m" if old_ip else "[ No Saved Gateway ]")
        try:
            gateway_ip = input("\033[1;32m=> WiFi Gateway IP ထည့်ပါ (e.g. 192.168.60.1): \033[0m").strip() or old_ip
        except:
            gateway_ip = old_ip

        save_config(session_url, mac_address, voucher, gateway_ip)

        print("\n\033[1;33m[*] Processing Bypass, Please wait...\033[0m")

        session_id = get_session_id(session_url, mac_address)
        if session_id:
            print(f"[+] Inactive Session Id: {session_id}")
        else:
            print("\033[1;31m[-] Failed to get Session ID.\033[0m")
            input("\nPress Enter to back to menu...")
            return

        active_session_id = login_voucher(session_id, voucher)
        if active_session_id:
            print(f"[+] Active Session Id: {active_session_id}")
        else:
            print("\033[1;31m[-] Failed to activate voucher.\033[0m")
            input("\nPress Enter to back to menu...")
            return

        headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
        }
        params = {
            'token': active_session_id,
            'phoneNumber': 'RshoKaUser',
        }

        try:
            final_req_url = f'http://{gateway_ip}:2060/wifidog/auth?'
            response = requests.get(final_req_url, params=params, headers=headers, timeout=15)
            response_url = response.url

            success_conditions = [
                "http://www.baidu.com",
                "http://www.baidu.com/",
                "http://portal-as.ruijienetworks.com/download/static/maccauth/src/success.html?",
                "success"
            ]

            if any(cond in response_url for cond in success_conditions):
                print("\n\033[1;32m[✓] Internet Bypass Successful! Enjoy your internet.\033[0m")
            else:
                print("\n\033[1;31m[-] Internet Bypass Failed or Unknown Response Route.\033[0m")
        except requests.exceptions.RequestException as e:
            print(f"\n\033[1;31m[-] Auth Gateway connection error: {e}\033[0m")
        except Exception as e:
            print(f"\n\033[1;31m[-] Unexpected error during gateway auth: {e}\033[0m")

        input("\nPress Enter to back to menu...")

    except Exception as e:
        print(f"\n\033[1;31m[!] Unexpected error in bypass process: {e}\033[0m")
        input("\nPress Enter to back to menu...")

def main_menu():
    while True:
        try:
            clear_screen()
            banner()
            print("\033[1;33m[ Main Menu Options ]\033[0m")
            print(" [1] Start WiFi Bypass")
            print(" [2] Reset Saved Data (Clear Cache)")
            print(" [3] Exit Tool")
            print("\033[1;35m"+"-"*60+"\033[0m")

            try:
                choice = input("\033[1;32m=> ရွေးချယ်မှုအမှတ်စဉ် ထည့်ပါ: \033[0m").strip()
            except:
                choice = "3"  # ဘာမှမရိုက်နိုင်ရင် Exit လုပ်မယ်

            if choice == "1":
                start_bypass()
            elif choice == "2":
                try:
                    if os.path.exists(CONFIG_FILE):
                        os.remove(CONFIG_FILE)
                        print("\033[1;32m[✓] Saved Data Cleared Successfully!\033[0m")
                    else:
                        print("\033[1;33m[!] No data saved yet.\033[0m")
                except Exception as e:
                    print(f"\033[1;31m[-] Failed to clear data: {e}\033[0m")
                input("\nPress Enter to continue...")
            elif choice == "3":
                print("\n\033[1;36mGood Bye! See you again.\033[0m")
                break
            else:
                print("\033[1;31m[-] မှားယွင်းနေပါသည်။ နံပါတ် ၁ မှ ၃ အတွင်းသာ ရွေးပေးပါ။\033[0m")
                input("\nPress Enter to try again...")

        except KeyboardInterrupt:
            # Ctrl+C နှိပ်ရင် ချက်ချင်းမထွက်ဘူး။ နှုတ်ဆက်ပြီးမှ ထွက်မယ်
            print("\n\033[1;36m\nGood Bye! See you again.\033[0m")
            break
        except Exception as e:
            # မျှော်လင့်မထားတဲ့ Error ဖြစ်ရင်လည်း Menu ပြန်ပြမယ်
            print(f"\n\033[1;31m[!] System Error: {e}\033[0m")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    # အပြင်ဘက်အလွှာထပ်ထည့်ထားတယ်။ ဒါမှ ဘယ်လိုမှမပြုတ်တော့ဘူး။
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\033[1;36mGood Bye!\033[0m")
    except Exception as e:
        print(f"\n\033[1;31m[FATAL] Unexpected fatal error: {e}\033[0m")
        print("Tool will restart automatically...")
        # သေချာပေါက် ပြန်မပြုတ်အောင် Restart လုပ်တယ်
        os.execv(sys.executable, ['python'] + sys.argv)