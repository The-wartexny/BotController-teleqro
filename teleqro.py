from colorama import *
from rich import print
from rich.console import Console
from rich.table import Table
import requests
import os
import json
import time

console = Console()
init()

banner = f'''
[cyan]  _______   ______   _        ______    ____    _____     ____        [/]
[cyan] |__   __| |  ____| | |      |  ____|  / __ \  |  __ \   / __ \    [/]
[cyan]    | |    | |__    | |      | |__    | |  | | | |__) | | |  | |   [/]
[cyan]    | |    |  __|   | |      |  __|   | |  | | |  _  /  | |  | |   [/]
[cyan]    | |    | |____  | |____  | |____  | |__| | | | \ \  | |__| |   [/]
[cyan]    |_|    |______| |______| |______|  \___\_\ |_|  \_\  \____/    [/]

     coded by: [cyan]wartexny[/]                       [888][white]: information[/]
    [white]╭───────────────────────────────────────────────────────────╮[/]
    [white]│            [/] [cyan][1][/][white]: [white]Send a message(token, id)                │[/]
    [white]│            [/] [cyan][2][/][white]: [white]Change a name(token)                     │[/]
    [white]│            [/] [cyan][3][/][white]: [white]Change a description(token)              │[/]
    [white]│            [/] [cyan][4][/][white]: [white]Spam to chat(token, id)                  │[/]
    [white]│            [/] [cyan][5][/][white]: [white]Mass spam(all users)                     │[/]
    [white]│            [/] [cyan][6][/][white]: [white]Information the token(bot)               │[/]
    [white]│            [/] [cyan][7][/][white]: [white]Delete webhook(token)                    │[/]
    [white]╰───────────────────────────────────────────────────────────╯[/]
'''

def cls():
  os.system('cls')

def send_message(message, token, id):
  url = f'https://api.telegram.org/bot{token}/sendMessage'
  payload = {
      'chat_id': id,
      'text': message
  }
  response = requests.post(url, data=payload)
  if response.status_code == 200:
      print(f'{Fore.CYAN}[+]{Fore.WHITE}: Message sent!')
  else:
      print(f'{Fore.RED}[-]{Fore.WHITE}: Fail!')

def change_name(token, name):
  url = f'https://api.telegram.org/bot{token}/setMyName'
  payload = {
      'name': name
  }
  response = requests.post(url, data=payload)
  if response.status_code == 200:
      result = response.json()
      if result.get('ok'):
          print(f'{Fore.CYAN}[+]{Fore.WHITE}: Name updated!')
      else:
          print(f'{Fore.RED}[-]{Fore.WHITE}: Fail!')
  else:
      print(f'{Fore.RED}[-]{Fore.WHITE}: Fail!')

def change_description(token, description):
  url = f'https://api.telegram.org/bot{token}/setMyDescription'
  response = requests.post(url, data={'description': description})
  if response.status_code == 200:
    print(f'{Fore.CYAN}[+]{Fore.WHITE}: Description updated!')
  else:
      print(f'{Fore.RED}[-]{Fore.WHITE}: Fail!')

def spam_chat(token, chat_id, message, count):
    url = f'https://api.telegram.org/bot{token}/sendMessage'
    payload = {
        'chat_id': chat_id,
        'text': message
    }
    for i in range(count):
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            print(f'{Fore.CYAN}[+]{Fore.WHITE}: Message sent!')
            continue
        else:
            print(f'{Fore.RED}[-]{Fore.WHITE}: Fail!')
            break
        time.sleep(0.1) 

def mass_spam(token, message):
    url = f'https://api.telegram.org/bot{token}/getUpdates'
    response = requests.get(url)
    
    if response.status_code != 200:
        print('Fail!')
        return
    
    users = set()
    data = response.json()
    
    for update in data.get('result', []):
        if 'message' in update:
            users.add(update['message']['from']['id'])
        elif 'callback_query' in update:
            users.add(update['callback_query']['from']['id'])
    
    send_url = f'https://api.telegram.org/bot{token}/sendMessage'
    
    for user_id in users:
        payload = {
            'chat_id': user_id,
            'text': message
        }
        response = requests.post(send_url, data=payload)
        if response.status_code == 200:
            print(f'{Fore.CYAN}[+]{Fore.WHITE}: Message sent!')
        else:
            print(f'{Fore.CYAN}[-]{Fore.WHITE}: Fail!')
        time.sleep(0.1)

def information_token(token):
  url = f'https://api.telegram.org/bot{token}/getMe'
  response = requests.get(url)
  if response.status_code == 200:
    info = response.json()
    results = json.dumps(info, indent=1)
    print(info)
  else:
    print(f'[-]: Token is invalid!')

def delete_bot(token):
  url = f"https://api.telegram.org/bot{token}/deleteWebhook"
  response = requests.get(url)
  if response.status_code == 200:
    info = response.json()
    results = json.dumps(info, indent=1)
    print(info)
  else:
    print(f'[-]: Token is invalid!')

def information():
  table = Table(title='Information')
  table.add_column('function', style='cyan')
  table.add_column('action', style='green')
  table.add_column('parameters', style='magenta')
  table.add_row('Send a message', 'Sends a message to the user', 'Token, id')
  table.add_row('Change a name', 'Changes the bot"s name', 'Token, name')
  table.add_row('Change a description', 'Changes the bot"s description', 'Token, description')
  table.add_row('Spam to chat', 'Sends 1 message to the user, you need to specify the number', 'Token, id, message, count')
  table.add_row('Mass spam', 'Sends 1 message to all users', 'Token, message')
  table.add_row('Information the token', 'Provides information about the bot by token', 'Token')
  table.add_row('Delete webhook', 'deletes the bot"s webhook', 'Token')
  print(table)

if __name__ == '__main__':
  while True:
    cls()
    print(banner)
    choice = input(f'{Fore.CYAN}[?]{Fore.WHITE}: choice {Fore.CYAN}> ')
    if choice == '1':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      message = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter message {Fore.CYAN}> ')
      id = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter id {Fore.CYAN}> ')
      send_message(message, token, id)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '2':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      name = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter name {Fore.CYAN}> ')
      change_name(token, name)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '3':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      description = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter description {Fore.CYAN}> ')
      change_description(token, description)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '4':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      message = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter message {Fore.CYAN}> ')
      id = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter id {Fore.CYAN}> ')
      count_messages = int(input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter count-messages {Fore.CYAN}> '))
      spam_chat(token, id, message, count_messages)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '5':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      message = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter message {Fore.CYAN}> ')
      mass_spam(token, message)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '6':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      information_token(token)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '7':
      token = input(f'{Fore.CYAN}[+]{Fore.WHITE}: Enter token {Fore.CYAN}> ')
      delete_bot(token)
      input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    elif choice == '888':
        information()
        input(f'{Fore.CYAN}[@]{Fore.WHITE}: Enter any key to continue...')
    else:
      pass