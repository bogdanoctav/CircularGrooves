# Groove submissions to Google Drive

The app's **Share a groove…** form sends `.cgroove` files to a small Google Apps Script. The script saves each file in a Drive folder called **Circular Grooves submissions**, together with a small PNG picture of the wheel(s) that the app draws from the groove. It also emails you a note with the picture attached. It runs under your Google account, so contributors need no account. It is free, within Google's daily limits, which are far beyond what a groove library needs.

## Set it up (about 10 minutes, once)

1. Go to <https://script.google.com>, signed in with the Google account whose Drive should receive the grooves, and click **New project**.
2. Name the project, for example *Circular Grooves submissions*.
3. Replace everything in `Code.gs` with the contents of [`Code.gs`](Code.gs) from this folder, then save.
4. In the function menu at the top, choose **setup** and click **Run**. Google asks for permission to use Drive and send email as you. Choose your account, then **Advanced → Go to … (unsafe)** (this only means the script is your own, not reviewed by Google), then **Allow**. The log shows the new folder's address.
5. Click **Deploy → New deployment**. Under the gear icon pick **Web app**, then set:
   - **Execute as:** Me
   - **Who has access:** Anyone

   Then click **Deploy**.
6. Copy the **Web app URL**. It looks like `https://script.google.com/macros/s/…/exec`.
7. Put that address in the app: in `app.html`, set `const SUBMIT_URL='…';` to it and rebuild. Alternatively, send the address to Claude to do this.

Opening the address in a browser should show `{"ok":true,"service":"Circular Grooves submissions"}`.

## Updating the script later

Edit `Code.gs`, then use **Deploy → Manage deployments → ✎ → Version: New version → Deploy**. This keeps the same address. A *new* deployment would get a new address, which the app would then need.

## Reviewing a groove

1. Download the `.cgroove` file from the Drive folder, or from the email link.
2. Open the app with `#review` at the end of its address: <https://bogdanoctav.github.io/CircularGrooves/#review>.
3. Drop the file onto **Review grooves**. It loads onto the wheel, so press play to hear it. You can correct the pattern on the wheel and the text in the form.
4. Then decide:
   - **Approve** downloads the updated `library.json`. Upload it to the [`grooves`](https://github.com/bogdanoctav/CircularGrooves/upload/main/grooves) folder on GitHub and commit; the groove appears under *From the community* about a minute later.
   - **Reject** adds nothing. Delete the file from Drive. If the contributor left an email address, it is shown so that you can write to them.
5. The **Library** list in the review panel can also remove grooves. Download and upload `library.json` the same way.

## Limits and safety

- Only files in the `.cgroove` format, under 300 KB, are accepted, and at most 30 per hour.
- A hidden form field catches simple bots.
- Nothing reaches the app without your approval.
- Contributors' email addresses stay in the Drive file and are never copied into `library.json`.
