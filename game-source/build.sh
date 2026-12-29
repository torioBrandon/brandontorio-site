#!/bin/bash
# Puts the game together: many small files in, one index.html out, then checks the script for typing mistakes.
# Prints the finished size. "bash build.sh" from this folder.
set -e
cd "$(dirname "$0")"
python3 -c "s=open('lvnim2.js').read();open('lvnim3.js','w').write(s.replace(' /*@REST@*/\n return X};\n',open('nm3.js').read()))"
python3 -c "s=open('lvnon2.js').read();open('lvnon3.js','w').write(s.replace(' /*@PART3@*/\n',open('nb3.js').read()))"
python3 mkhaw.py; cat lflife[1-7].js > lvlife.js; cat lvev1.js lvev2b.js lvev2c.js lvevpmt.js lvevapt.js lvevsub.js lvevrock.js lvevbath.js lvevbus.js lvevtrk.js lvev2.js lvev3.js lvev4.js lvev5.js lvev5b.js lvev5c.js lvev5d.js lvev7.js lvev8.js lvevcam.js lvev9.js lvevask.js lvevfare.js lvev6.js lvmar1.js lvmar2.js lvhaw1.js lvhaw2.js lvhaw3.js lvhaw4.js lvnon1.js lvnon3.js lvnim1.js lvnim3.js lvbc1.js lvbc2.js >> lvlife.js && python3 mkfree.py && python3 build.py && node -e "const s=require(\"fs\").readFileSync(\"index.html\",\"utf8\").split(\"<script>\")[1].split(\"</script>\")[0];require(\"fs\").writeFileSync(\"/tmp/x.js\",s)" && node --check /tmp/x.js 2>&1 | cut -c1-300 | head -8
cp index.html pub/index.html
