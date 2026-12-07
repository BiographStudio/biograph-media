# biograph-media

Videos and posters for studiobiograph.com, served by jsDelivr.

jsDelivr serves a GitHub repo only when the files at one commit are under 50 MB.
So the history holds one commit per bundle, each with only some folders.
The site links each file through the commit of its bundle:
https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@<bundle commit>/<path>

Never rewrite or squash this history: the site depends on these exact commits.
The bundle table is in bundles.md (last commit).
