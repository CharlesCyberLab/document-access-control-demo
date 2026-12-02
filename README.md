# Document Access Control Demo

This app is a practical exercise for access control assessment. It shows how a document is made available only to its correct owner.

## How it works

The app decides who gets in using the can_read check. If someone tries to open a document they don't own, the app denies access.

## Finding

When access is denied, the server log still records 200, which means the request succeeded. Someone reviewing only the logs would think access was allowed, while the web page denied it. A denied request should be logged as 403.

## Screenshots

The two screenshots in this folder show an allowed document and a denied document.
