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
from datetime import date

def format_license():
    today = date.today()
    license_string = "/* Created by SitStayCreate LLC - " + today.strftime("%B %d, %Y") + """
###Licensing provided by terms below###
This code may be used for commercial and non-commercial users provided the following conditions are met:

1) The creators are attributed in the source code. At present, this means SitStayCreate LLC.
2) This code may not be modified UNDER ANY CIRCUMSTANCES. You must use this code as-is.
3) No derivative works of this code may be made. That means specifically if you read this code,
you cannot create a derivative work UNDER ANY CIRCUMSTANCES - commercial or non-commercial.
4) The creators (SitStayCreate LLC) of this code provide it as-is. They are indemnified from
any legal recourse including lawsuits and arbitration. Use at your own perile.
5) This code may not be used to train LLMs also known as AI or for any other kind of code generation tools.
6) Violations of these terms of use will result in the permanent revocation of this license.
7) By using this code, you waive your right to a civil lawsuit and must agree to arbitration by the creators (SitStayCreate LLC).*/"""
    return license_string

def format_domain_constructor():
    return "export function Domains(){\n}"

def format_pairs_constructor():
    return "export function Pairs(){\n}"

def format_TLD_constructor():
    return "export function TLDs(){\n}"

def open_json_file():
    # Open WhiteList.json and return as JSON
    with open("WhiteList.json", "r", encoding="utf-8") as file:
        return json.load(file)

def format_domain_white_list():
    json_white_list = open_json_file()
    domain_white_list = json_white_list["Domains"]
    json_dict = {}
    for letter in string.ascii_lowercase:
        json_dict[letter] = domain_white_list[letter]
    
    return json_dict

def format_pairs_white_list():
    json_white_list = open_json_file()
    pairs_white_list = json_white_list["Pairs"]
    json_dict = {}
    for letter in string.ascii_lowercase:
        json_dict[letter] = pairs_white_list[letter]
    
    return json_dict

def format_TLD_white_list():
    json_white_list = open_json_file()
    TLD_white_list = json_white_list["TLDs"]
    json_dict = {}
    for letter in string.ascii_lowercase:
        json_dict[letter] = TLD_white_list[letter]

    return json_dict

def write_domain_file():
    json_dict = format_domain_white_list()
    with open("Domains.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write(format_domain_constructor())
        file.write("\r\r")
        for letter in string.ascii_lowercase:
            count = 0
            records = json_dict[letter]
            for record in records:
                # if it's the first record
                if record == records[0]:
                    file.write("Domains.prototype.get" + letter + "Domains = function() {\n")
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

def write_pairs_file():
    json_dict = format_pairs_white_list()
    with open("Pairs.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write(format_pairs_constructor())
        file.write("\r\r")
        for letter in string.ascii_lowercase:
            count = 0
            records = json_dict[letter]
            for record in records:
                # if it's the first record
                if record == records[0]:
                    file.write("Pairs.prototype.get" + letter + "Pairs = function() {\n")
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

def write_TLDs_file():
    json_dict = format_TLD_white_list()
    with open("TLDs.js", "w", encoding="utf-8") as file:
        file.write(format_license())
        file.write("\r")
        file.write(format_TLD_constructor())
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

def build():
    write_pairs_file()
    write_domain_file()
    write_TLDs_file()
    

build()