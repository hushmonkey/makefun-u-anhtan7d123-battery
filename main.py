import sys

def main():
    excuse = "Battery at 12%: I'm not dying, I'm just low on juice and need a 12% power nap."
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(excuse)

if __name__ == '__main__':
    main()
