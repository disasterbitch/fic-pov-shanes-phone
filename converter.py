from bs4 import BeautifulSoup
import re

source = 'Secret_Santa.html'
    
with open(source, 'r') as file:
    html = file.read()
    parsed_html = BeautifulSoup(html, "html.parser")
    content = parsed_html.body.find('div', id="chapters", class_="userstuff")
    chapters = content.find_all('div', class_="userstuff")
    ch = 0
    for chapter in chapters:
        message = '<!-- REPLACE TOP -->'
        convo = []
        ch += 1
        pars = chapter.find_all('p')
        index = 0
        if ch > 7:
          if ch < 10:
              filename = 'chapter-0{}.html'.format(ch)
          else:
              filename = 'chapter-{}.html'.format(ch)
          print(filename)
          name_indexes = []
          for p in pars:
              index += 1
              child = p.contents[0].name
              if child == 'strong' or child == 'b':
                name = re.sub(r'[\n\s]+', ' ', p.text)
                name_indexes.append(index)
          ni = 0
          for n in name_indexes[:-1]:
              nn = name_indexes[ni +1]
              ni += 1
              i = 0
              for p in pars:
                  i += 1
                  if i-1 == n-1:
                      name = re.sub(r'[\n\s]+', ' ', pars[i-1].text)
                      type = 'name'
                      dict = {'index': i, 'name_index': n, 'type': type, 'value': name}
                      convo.append(dict)
                  if i > n and i < nn:
                      text = re.sub(r'[\n\s]+', ' ', p.text)
                      type = 'text'
                      dict = {'index': i, 'name_index': n, 'type': type, 'value': text}
                      convo.append(dict)

          for c in convo:
                i = c['index']
                t = c['type']
                v = c['value']
                ni = c['name_index']

                if t == 'name':
                    if v.startswith('Ilya') or ((v.startswith('Santa') or v.startswith('Unknown')) and ch == 23):
                        sender = 'Ilya'
                        message_class = 'received'
                        c['class'] = message_class
                    elif v.startswith('Unknown') or v.startswith('Shane') or (v.startswith('Santa') and ch != 23):
                        sender = 'Shane'
                        message_class = 'sent'
                        c['class'] = message_class
                    elif (v.startswith('Scott')):
                        sender = 'Scott'
                        message_class = 'received'
                        c['class'] = message_class
                    else:
                        sender = '?'

                if t == 'text':
                    for cc in convo:
                        if cc['index'] == ni:
                            sender_name = cc['value']
                            sender_class = cc['class']
                            sender_message = v

                            message = message + '<div class="message {0}"><div class="text"><p>{1}</p></div><div class="timestamp"><p></p></div></div>'.format(sender_class, sender_message)

          message = message + '<!-- REPLACE BOTTOM -->'

          chapter_file = open(filename, "w", encoding='utf-8')

          chapter_file.write(message)

          chapter_file.close()

            
                
                
            
                    