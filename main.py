import csv

data = []

with open('data.txt', 'r', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter=',')
    for row in reader:
        if row:
            data.append(row)


def chunk_gen(email_code, batch_size):
    for i in range(0, len(email_code), batch_size):
        yield email_code[i:i + batch_size]


for batch in chunk_gen(data, 30):
    print(len(batch))
    for mail, code in batch:
        print(mail)
        print(code)
