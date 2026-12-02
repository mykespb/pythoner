#!python

# ~ convert .note files fromGNote to markdowns .md
# ~ Mikhail (myke) Kolodin, 2026
# 2026-12-02 1.0

# ~ source files must be in subdir ./old
# ~ result files will be in subdir ./new


import glob, os, re, xml.etree.ElementTree as ET

maxlen = 50      # how many chars to show from each file

print("\n* Starting work...")
os.makedirs("new", exist_ok=True)

fcnt = fok = 0

for f in glob.glob("old/*.note"):

    fcnt += 1
    print(f"\n* processing file {f}")

    root = ET.parse(f).getroot()    
    title = root.find("{http://beatniksoftware.com/tomboy}title")

    print(f"{root.tag=}")
    print(f"{title.tag=}")

    if title is None: break

    fok += 1
        
    title = title.text or "untitled"
    safe_title = re.sub(r"[\\/*?:\"<>|]", "_", title)
    ns = {'tb': 'http://beatniksoftware.com/tomboy'}

    note_content = root.find('tb:text/tb:note-content', ns)
    text = "".join(note_content.itertext())

    print(f"new name is {safe_title}")
    if text is not None:
        print(f"text: {text[:maxlen]}")
        with open(f"new/{safe_title}.md", "w", encoding="utf-8") as out:
            out.write(text)
    else:
        print("-- no text --")

print(f"\n* End of work.\n* Files: {fcnt}, good: {fok}\n")
