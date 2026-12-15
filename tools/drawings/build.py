# Rebuilds all drawings and writes them into ../../index.html.
# Run from anywhere:  python3 tools/drawings/build.py
import os,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__))
steps=["poses.py","batch1.py","batch2.py","batch3.py","batch4.py","batch5.py","batch6.py","batch7.py","front_b1.py","inject.py"]
for f in steps:
    print("->",f); subprocess.run([sys.executable,f],cwd=HERE,check=True,stdout=subprocess.DEVNULL)
print("done: drawings written into index.html")
