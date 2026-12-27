import os

ENTRY = 'Company: it sells tap-to-pay readers to market stalls. The buyer is a stallholder with a queue, not a bank.\nJob: rewrite three payment errors so everyone in that queue hears what happened to the money.\nFirst work:\n1. "Error 51. Try again."\n2. "Declined. Use another card."\n3. "Timeout. Check connection."\nScore: 58. Lead, before I redo it: on a timeout, has the money left the customer\'s account or not — and what exactly should the stallholder say out loud to the queue?\nSecond work:\n1. "Not charged. Tap the same card again."\n2. "Not charged. That card said no; try another."\n3. "Charged once. Do not tap again — show this screen."\nScore: 88. Lead\'s last word: "Now the queue knows."'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
