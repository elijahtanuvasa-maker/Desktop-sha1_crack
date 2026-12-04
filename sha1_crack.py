"""   Hello Profesor Bus! This is my attempt to crach the SHAL hash file.
This is where I will list the resources I used to help me with this. 

1. Claude
2. "Rainbow Table Attack Explained with example: How Hackers Crack Hashes Fast
    - https://www.youtube.com/watch?v=gKGncammwzI
3. What is a rainbow table attack?
    - https://delinea.com/what-is/rainbow-table-attack 


###IMPORTANT### 
all of this code is my own. No code was copied but I did have AI 
help walk me through sections and explain what was going on, aswel as why it works.

     """



#1. So hashlib is a built in library that allows us to use hashing algorithms. hashtag helpful
import hashlib

#2. Next ill be creating a function that takes a password and hands back its SHA-1 hash
# a SHA-1 hash is a 160 bit hash value that can be a hexadecimal number.
# its used to verify data integrity and commonly used in security apps/protocals.

def sha1_hash(text):
    """This function takes a string input and returns its SHA-1 hash."""

    return hashlib.sha1(text.encode()).hexdigest() 

#LETS BREAK THIS SHIT DOWN: 
#.encode() turns keys to bytes. .hexdigest() returns the hash as a hexadecimal string.
#hashlib.shal() runs SHAL- 1 on the input text
#hexigest() returns the hash as a hexadecimal str
# return..... come on its in the name
#encode = bytes for hashlib.shal =, hexigest = format for output.


def build_rainbow_table(password_file):
    """Read every candidate password and map its hash back to the password."""
    table = {}
    with open(password_file, "r") as f:
        for line in f:
            password = line.strip()
            if password == "":
                continue
            table[sha1_hash(password)] = password
    return table

# balright lets talk about this beast: obviously its a function with (password_file) passed in. 
# table = {} creats a dict,
# with open is used to open files in the same folder. I learned this in my CS1400 class. cool stuff
# for line in f is just a loop
# password = line.strip just takes of trailing characters
# if password == :"" continue, # this skips blank lines and the loop contunes to the next one.
# table[sha1_hash(password)] = password
    # this line of code hashes the password, then stores it in the ditionary as table[hash] = password
#return table gives back the dicitonary


def load_leaked_hashes(data_file): 
    """ reads lead username, hash pairs into a list."""
    pairs = []
    with open (data_file, "r") as f: 
        for line in f: 
            line = line.strip()
            if line == "":
                continue
            username, hashed = line.split(",", 1)
            pairs.append((username,hashed))
        return pairs

# pairs is a list because the list above asks for a list
# with open just opens the file and reads each line
# line = lne.strip() cuts unwanted characters
# if line =="": continue just checks if the line is blank 
# username, hashed = line.split(",", 1) cuts the line at the comma into two parts before and after the hash
# pairs.append ((username, hashweed)) adds tot eh end of the list 
# return pairs - gives the list back

def main(): 
    rainbow_table = build_rainbow_table("password_list.txt")
    leaked = load_leaked_hashes("customer_data.txt")

    print("attempting to crack {} leaked hases..\n".format(len(leaked)))

    cracked = 0
    for username, hashed in leaked:
        if hashed in rainbow_table:
            print("[CRACKED] {} -> {}".format(username, rainbow_table[hashed]))
            cracked += 1
        else:
            print(" [ safe ] {} -> (not in wordlist)".format(username))

    print("nDone. Cracked {} of {} passwords.".format(cracked, len(leaked)))

#JESUS theres a lot in here
    """ 
    Alright
    rainbow_table = build_rainbow_table("password_list.txt) calls the " 2nd function we built. we throw in the filename it gives back the dictionaryof hash to password
    Leaked = dload_leaked_hashes("customer_data.txt") just calls the functoin after that and hands back the pairs of usernames and hashs
    Print.format(len(leaked))) is just a status line
    cracked is out counter that starts at zero and increments with evey broken password
    for username hashed.... is a loop through the list
    if hashed in rainbow_table checks if the leaked hash is a key in the dictionary we made of hashed passwords
    rainbowtalbe[hashed] looks up the password and prints it
    then we print

    
    """