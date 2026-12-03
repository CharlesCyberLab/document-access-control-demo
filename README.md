# Document Access Control Demo

This app is a practical exercise for access control assessment. It shows how a document is made available only to its correct owner.

## How it works

The app decides who gets in using the can_read check. If someone tries to open a document they don't own, the app denies access.

## Finding

When access is denied, the server log records 403, which means the request was refused, and the web page denied it. Meanwhile, an allowed request would be logged as 200, which indicates that the request was successful, and the web page allowed it.

## Screenshots

The two screenshots in this folder show an allowed document and a denied document.
