mydict = {"verwachting": "vermoeidheid",
          "woud": "steegje",
          "bladeren": "gebouwen",
          "frisse": "vieze",
          "natuurlucht": "rioollucht",
          "vogels": "wasberen",
          "lied": "beschimmelde boterham",
          "zingen": "schrokken",
          "picknick": "sigaret",
          "besmeerde broodjes": "sigaretten",
          "mand": "tas",
          "eten": "roken",
          "vogel": "wasbeer",
          "vloog": "liep",
          "broodje": "sigaar",
          "lachen": "huilen",
          "beste": "slechtste"}


txt = "Vol verwachting traden ze samen het woud binnen, met het zonlicht dat door de bladeren schijnt, " \
      "de frisse natuurlucht en vogels die een lied zingen, leek het ze de perfecte gelegenheid voor een picknick." \
      " Ze haalden de besmeerde broodjes uit hun mand en begonnen te eten, totdat er een vogel voorbij vloog en een broodje uit hun handen pikte." \
      " Gelukkig konden ze erom lachen en hadden ze uiteindelijk de beste dag ooit."

for woord in mydict:
    txt = txt.replace(woord, mydict[woord])


for beginwoord,vertaling in mydict.items():
    txt = txt.replace(beginwoord, vertaling)
print("")
print(txt)
print("")