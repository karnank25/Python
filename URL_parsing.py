URL=input("Enter The Url")
Protocol=URL[:URL.find(':')]
Domain=URL[URL.find('.')+1:URL.find('.com')]
Page=URL[URL.find('.com')+4:]
print('Protocol:',Protocol)
print('Domain:',Domain)
print('Page:',Page)

        

