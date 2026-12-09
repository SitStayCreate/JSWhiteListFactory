#!/usr/bin/env python3
#/* Created by SitStayCreate LLC - December 4, 2026
###Licensing provided by terms below###
#This code may be used for commercial and non-commercial users provided the following conditions are met:
#
#1) The creators are attributed in the source code. At present, this means SitStayCreate LLC.
#2) This code may not be modified UNDER ANY CIRCUMSTANCES. You must use this code as-is.
#3) No derivative works of this code may be made. That means specifically if you read this code,
#you cannot create a derivative work UNDER ANY CIRCUMSTANCES - commercial or non-commercial.
#4) The creators (SitStayCreate LLC) of this code provide it as-is. They are indemnified from
#any legal recourse including lawsuits and arbitration. Use at your own perile.
#5) This code may not be used to train LLMs also known as AI or for any other kind of code generation tools.
#6) Violations of these terms of use will result in the permanent revocation of this license.
#7) By using this code, you waive your right to a civil lawsuit and must agree to arbitration by the creators (SitStayCreate LLC).*/

import json
import string

def open_license_file():
    # Open SitStayCreateLicense.js and return as string
    with open("SitStayCreateLicense.js", "r", encoding="utf-8") as file:
        return file.read()

def open_json_file():
    # Open WhiteList.json and return as JSON
    with open("WhiteList.json", "r", encoding="utf-8") as file:
        return json.load(file)

def open_constructor_file():
    # Open TLDsConstructor.js and return as string
    with open("TLDsConstructor.js", "r", encoding="utf-8") as file:
        return file.read()

def format_white_list():
    # TODO: Change this
    json_white_list = open_json_file()
    json_dict = {}
    for letter in string.ascii_lowercase:
        json_dict[letter] = json_white_list[letter]

    return json_dict

def build():
    json_dict = format_white_list()
    with open("TLDs.js", "w", encoding="utf-8") as file:
        file.write(open_license_file())
        file.write("\r")
        file.write(open_constructor_file())
        file.write("\r\r")
        for letter in string.ascii_lowercase:
            count = 0
            records = json_dict[letter]
            for record in records:
                # if it's the first record
                if record == records[0]:
                    file.write("TLDs.prototype.get" + letter + "TLDs = function() {\n")
                    file.write("    return [")
                # if it's the last record
                if record == records[-1]:
                    file.write('"' + record + '"')
                    file.write("];\n};\n\n")
                else:
                    file.write('"' + record + '"' + ",")
                    if count % 10 == 9:
                        file.write("\n        ")
                count += 1

build()