This is a python script that will build the BlackList.js file
for the BotSwatter application. This is provided as a convenience
for you so that you can maintain your own blacklist for bots.
All files included are licensed by the SitStayCreate copy-right license.
You are only allowed to edit the BlackList.json file. This script will
build the BlackList.js file from this json file. To build this file,
run the run.sh file from the console.

To do this, first navigate to the containing folder "cd your_folder_name".
Then run this command "chmod 755 ./run.sh". This will change the permissions
so that you can execute the file. You can then call the file from the shell
using this command "./run.sh". This should work on MacOS and Linux.

After this, copy the BlackList.js file to the src folder for the BotSwatter.
We will be reaching out to OWASP annually for an updated list of known email
domains that bots commonly use. Feel free to share your BlackList.json files
with us on Github.

- Joker & Ginz
