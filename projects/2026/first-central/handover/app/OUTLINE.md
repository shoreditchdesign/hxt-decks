# Picnic & Motivo app handover — slide copy

Source: `1st Central - Handover 1 - App Handover Booklet` (v1.0, 27 September 2026).
Deck system: `theshoreditchway/skills/hoxton-slides`. Light slides by default, dark for the cover, dividers and the close.
Screenshots from the booklet are in `assets/`: image1 (Firebase topic target), image2 (Firebase campaign), image3 (App Store Connect release).

How to read this:
- **Slide** is the copy that goes on the slide.
- **Notes** go in the presenter notes drawer (`<aside class="notes">`). They're written the way I'd say them, so I can talk from them.
- Voice: first person, plain words, about 50% Simplified Technical English. "We" means Shoreditch and "you" means 1st Central.

## Build rules

- Every `Title — text` item (rows, steps, roadmap, stack, case, cards) splits into three parts: a coral index (`01.`, `02.` …), a title in the text colour (`.body-title`), and the text under it in grey (`.body-text`). Sizes stay as the template sets them. The em dash in this outline only separates title from text, and it never appears on the slide.

Status: all copy is `draft` until we agree it.

---

## Cover

**Layout:** `cover` (dark)

**Slide**
- Picnic & Motivo
- App handover
- How the apps work, and how you run them from here.
- 27 September 2026 (swap for the session date)

**Notes**
- This is the first of three handover sessions. Today covers how the apps work day to day: changes, push, releases and upkeep.
- The build and repository detail, and the credentials, each get their own session.

---

## Agenda

**Layout:** `agenda` (chapter names set at 19px, the lede size)

| # | Chapter | Slide line |
|---|---|---|
| 01. | The apps | Scope, versions and architecture of the apps |
| 02. | Change management | Changes that require a new store submission |
| 03. | Push notifications | Sending broadcast notifications through Firebase |
| 04. | Release management | Submitting and releasing on the App Store and Google Play |
| 05. | Maintenance | Ongoing checks, upgrades and renewals |
| 06. | Known issues | Issues identified during delivery and how to diagnose them |
| 07. | Closure | Outstanding actions before final handover |

**Notes**
- If 7 rows are too tight on the slide, I'll merge 05 and 06.

---

## 01. The apps

### Divider

**Layout:** `divider` (dark)

**Slide:** 01. The apps

### 01. Apps delivered

**Layout:** `table`

**Slide**

Lede: We built both apps from one shared codebase. Each app has its own settings and its own store builds.

| App | Platform | Version | Build |
|---|---|---|---|
| Picnic | iOS | 1.0 | Build 6 |
| Picnic | Android | 1.0 | Version code 3 |
| Motivo | iOS | 1.0 | Build 15 |
| Motivo | Android | 1.0 | Version code 3 |

**Notes**
- These are the versions at handover.
- Motivo is live on both stores. Picnic is in progress: Google has approved the Android app, and we expect Apple to approve the iOS app this week. It's on the open items list at the end.

### 01. What's in scope

**Layout:** `compare`

**Slide**
- What we're handing over
  - The Picnic and Motivo apps, on iOS and Android
  - The app shell and the phone features it adds
  - How to release, send push and keep the apps up to date
- What we're not
  - The Picnic and Motivo websites the apps load
  - The APIs and backend behind them
  - The repository and CI/CD setup after handover (that's yours)

**Notes**
- The apps are a shell around the existing web apps. Whoever runs the web apps today keeps running them.
- Once we hand over, you set up and own the repository and CI/CD.

### 01. Handover documents

**Layout:** `rows` (3)

**Slide**
1. Handover & Operations — The document we're going through today, covering how the apps work and how you change, release and look after them.
2. Build & Repository — The codebase, builds, signing and release, for your engineers.
3. Credentials & Assets — Every login and key we hold, who has it and when it expires.

**Notes**
- When I say "Document 2" or "Document 3" today, it means one of these. We go through each in its own session.

### Statement

**Layout:** `statement` (dark, "Picnic and Motivo websites" in coral)

**Slide:** Both apps run on the same codebase, and most of what customers see comes straight from the Picnic and Motivo websites.

**Notes**
- If there's one thing to take away from today, it's that most changes happen on the website, so most of them don't need an app release.

### 01. How it's built

**Layout:** `rows` (3)

**Slide**
1. An app shell — We built Picnic and Motivo with Capacitor. Each app is a native shell that loads its website.
2. One codebase — Both apps share the same code and the same native features.
3. Separate settings per app — Each app has its own settings, branding, Firebase project and store listing.

**Notes**
- 'Capacitor' is the framework that wraps a website in a native app. It's what lets one team ship the same product on iOS and Android.
- The website handles the customer journeys. The shell handles the phone features on the next slide.

### 01. Phone features

**Layout:** `rows--5`

**Slide**
1. Face ID sign-in — Customers sign in with Face ID or their phone's own lock.
2. Push notifications — Sent through Firebase, and Apple's push service on iPhone.
3. Tracking consent — The Apple prompt that asks before we track anyone.
4. Documents — Customer documents open natively on the phone.
5. App lifecycle — The native side of opening, closing and loading the app.

**Notes**
- Picnic and Motivo share nearly all of this. Small differences live in each app's settings.
- This list matters for chapter 02: if you touch anything here, you need a new store build.

### 01. Supported phones

**Layout:** `metrics` (3, values in the text colour, not coral)

**Slide**
- iOS 15+ — Oldest iPhone software we support
- Android 7+ — Oldest Android we support (API 24)
- API 36 — The Android version we build against

**Notes**
- iOS ships as an iPhone app only. There's no iPad version.
- Google raises the minimum build version every year. Check API 36 still meets it before the next Android release.

### 01. Where the apps point

**Layout:** `table`

**Slide**

Lede: Both apps load the live websites. There's no separate test version of the app.

| App | Loads |
|---|---|
| Picnic | my-app.picnicinsurance.com |
| Motivo | my-app.motivoinsurance.ai |

**Notes**
- This catches people out. Whatever you test in the app is the live site. See the build separation issue in chapter 06.

### 01. Links

**Layout:** `table`

**Slide**

| | Picnic | Motivo |
|---|---|---|
| App Store | Not published yet | Live |
| Google Play | Approved | Live |
| App Store Connect | App 6801177744 | App 6793910380 |
| Firebase | picnic-insurance | motivo-insurance |
| Privacy policy | picnicinsurance.com | motivoinsurance.ai |

**Notes**
- The full links are in section 2.5 of the booklet. I'll share it after the session.
- The account owners and IDs are in Document 3.

---

## 02. Change management

### Divider

**Layout:** `divider` (dark)

**Slide:** 02. Change management

### 02. Does it need a new build?

**Layout:** `compare`

**Slide**
- No, ship it on the website
  - Content and copy
  - Styling
  - Customer journeys
  - Anything else that only touches the website
- Yes, it needs a store release
  - Native iOS or Android code
  - Capacitor or plugin updates
  - New phone permissions or features
  - Push changes that need native setup
  - App IDs, signing or Firebase settings
  - New Apple or Google requirements

**Notes**
- Because the apps load the website, a web release reaches app users straight away, with no store review.
- Still test web changes inside both apps before they go live, as things can look different in the app (more on that in chapter 06).
- Store listing changes, like the copy and screenshots, go through App Store Connect or Play Console, and most of them don't need a new build.

### Statement — Apple's rule

**Layout:** `statement`

**Slide:** You can change the website freely, as long as the app still does the same job. If a change adds or alters phone features, or changes what the app is for, it needs a new build and App Review.

**Notes**
- This is Apple's guideline 2.5.2, for apps that load web content.
- Updating content and journeys on the website is fine. Turning the app into a different product through the website isn't.
- Adding or removing plugins is covered in Document 2.

---

## 03. Push notifications

### Divider

**Layout:** `divider` (dark)

**Slide:** 03. Push notifications

### 03. Firebase setup

**Layout:** `table`

**Slide**

Lede: Each app has its own Firebase project and its own broadcast list.

| App | Firebase project | Broadcast topic |
|---|---|---|
| Picnic | picnic-insurance | picnic-broadcast-all |
| Motivo | motivo-insurance | motivo-broadcast-all |

**Notes**
- A 'topic' is Firebase's word for a mailing list of devices.
- Both projects already belong to your team. Our account keeps access until we come off at closure.

### 03. How phones join the list

**Layout:** `split` (image1)

**Slide**
- You don't create the topic. The app does.
- When a customer signs in, the app adds their phone to that app's broadcast topic.
- Once phones have joined, the topic shows up as a target when you create a message in Firebase.

**Notes**
- So if a topic looks empty in Firebase, it usually means nobody has signed in on that build yet.

### 03. Sending a broadcast, steps 1 to 4

**Layout:** `steps--4`

**Slide**
1. Open Firebase — Open the project for the app and go to Messaging.
2. New campaign — Pick New campaign, then Notifications.
3. Write it — Add a title and the message.
4. Pick a target — Under Target, choose Topic.

### 03. Sending a broadcast, steps 5 to 7

**Layout:** `split` (image2)

**Slide**
5. Choose the topic — picnic-broadcast-all or motivo-broadcast-all.
6. Set timing — Check the schedule and any extra options.
7. Check, then send — Read it through once more before you publish.

**Notes**
- The easy mistake is the wrong project. Picnic and Motivo look the same in Firebase, so check the project name at the top first.
- Always do the test send on the next slide before a real one.

### 03. Test before you send

**Layout:** `rows--5`

**Slide**

Lede: Send it to a test phone first, then check:

1. Delivery — The message arrives on every platform you meant to send to.
2. Content — The title and message display properly.
3. App state — It behaves properly with the app open and with it in the background.
4. Firebase project — You've picked the right app's project.
5. Topic — You've picked the live broadcast topic before you publish.

### 03. Apple push key

**Layout:** `rows` (3)

**Slide**
1. One key for both — Picnic and Motivo use the same Apple push key, for testing and for live.
2. Expiry — The key doesn't expire, so you only need to replace it if it's revoked, leaked or you decide to rotate it.
3. Replacing the key — Upload the new .p8 file, Key ID and Team ID to both Firebase projects, then test on a real iPhone.

**Notes**
- Apple's push service is called APNs. This key is what lets Firebase talk to it.
- The key details are in Document 3.

### 03. What push can't do yet

**Layout:** `rows` (4)

**Slide**
1. Broadcast only — Every message goes to everyone on that app, so you can't target an individual customer.
2. Sign-in first — A phone only joins the list once the customer signs in.
3. No opt-out on logout — The phone stays on the list after the customer logs out.
4. No deep links — A notification opens the app, not a specific page.

**Notes**
- We scoped push as broadcast only. Any of these is new development, and most of it needs a new store release.
- The native side of push is in Document 2.

---

## 04. Release management

### Divider

**Layout:** `divider` (dark)

**Slide:** 04. Release management

### 04. Store access

**Layout:** `rows` (2)

**Slide**
1. App Store Connect — Our account has Admin access. It can create versions, submit them and release them.
2. Google Play Console — Our account has Admin access. It can create releases and publish them.

**Notes**
- We come off both consoles 4 weeks after Apple approves Picnic on iOS. Before then, make sure someone on your side has Admin (or a role that can submit and release) on both.

### 04. Apple release, steps 1 to 5

**Layout:** `roadmap`

**Slide**

Heading side: Apple release. Once your build has uploaded and finished processing in App Store Connect.

1. Open the version — Open the app in App Store Connect and create or open the iOS version.
2. Pick the build — Select the build you uploaded.
3. Check the listing — Description, screenshots, privacy answers and review info are all up to date.
4. Check the reviewer login — The test login Apple uses works on the live app.
5. Turn on Manual release — So Apple's approval doesn't push the update live on its own.

### 04. Apple release, steps 6 to 9

**Layout:** `roadmap--flip`

**Slide**
6. Submit — Send it for App Review.
7. Keep an eye on it — Watch the status and answer any questions or rejections.
8. Sign it off — Once Apple approves, get the go-ahead internally, then release it yourself.
9. Check it's live — Look at the App Store listing and run a quick check on the live app.

**Notes**
- Manual release means Apple approving the update and the update going live are two separate decisions, which gives you a bit of breathing room.

### 04. App Store Connect

**Layout:** `split` (image3 on the left)

**Slide**

Lede: This is where you set Manual release, on the version page, before you submit.

1. Select Manual release — Apple's approval then doesn't push the update live by itself.
2. Release it yourself — Once your team signs the update off internally, release the approved version from App Store Connect.

**Notes**
- Do this on every version. It only takes a second, and it means you choose when the update goes live.

### 04. Google release, steps 1 to 5

**Layout:** `roadmap`

**Slide**

Heading side: Google release. Once you have the signed Android build (the .aab file).

1. Open Production — In Play Console, go to Production.
2. Upload — Create a new release and upload the signed .aab.
3. Version details — Check the version name and number, then add release notes.
4. Clear the warnings — Go through any warnings, listing changes and app content questions.
5. Check the build — Make sure it's the live build and not a test one.

### 04. Google release, steps 6 to 9

**Layout:** `roadmap--flip`

**Slide**
6. Submit — Send the release for Google's review.
7. Keep an eye on it — Track it in Publishing overview.
8. Publish — With Managed publishing on, approval doesn't go live by itself. Check the list, then hit Publish changes.
9. Check it's live — Confirm the rollout and run a quick check on the live app.

### Statement — Publish changes

**Layout:** `statement` (dark, the one high-impact slide)

**Slide:** Publish changes sends out everything that's approved, not just your latest release.

**Notes**
- This is the one I'd underline. If a listing change or an older release is sitting approved in the queue, it goes out too.
- Read the whole list in Publishing overview before you press the button.

### 04. Holding a release

**Layout:** `compare` (no marks)

**Slide**
- iOS
  - Manual release holds an approved version until you're ready.
  - Spot a problem before release? Just don't release it.
- Android
  - A staged rollout sends the update to a share of users first.
  - Spot a problem? Halt the rollout in Play Console.
  - Managed publishing holds approved changes until you publish them.

**Notes**
- If the update is already fully live, fix web problems on the website. Native problems need a fixed build and a new release.

### 04. Review times

**Layout:** `rows` (3)

**Slide**
1. Timing — Apple and Google review times vary, so build some slack into the release plan. For Motivo it took 15 days from first submission on iOS and 7 days on Android, and this can vary by time of year.
2. Questions and rejections — Allow time for back and forth, especially for changes to privacy, permissions or sign-in, which get a closer look.
3. Fixed dates — If the date matters, submit early and hold the release with Manual release or Managed publishing.

**Notes**
- You can't schedule an approval, but you can get it approved early and then choose when it goes live.

### 04. If you get rejected

**Layout:** `steps--4` + `steps--rows` (4 then 3)

**Slide**
1. Read it — The reason, plus any screenshots or test details.
2. Reproduce it — On the same live build.
3. Work out where — App code, website, store listing or a reviewer misunderstanding.
4. Fix it — Make the change and test it.
5. Check access — The reviewer login and live journeys work.
6. Explain it — Add a note for the reviewer.
7. Resubmit — Send it back and keep an eye on it.

**Notes**
- Don't rebuild the app unless the fix is in the app. Listing info, reviewer access and website problems can all be fixed without a new build.

### 04. Rejections so far

**Layout:** `table`

**Slide**

| Rejection | App | What happened | How we fixed it |
|---|---|---|---|
| Apple 5.1.1(iv), tracking consent | Motivo iOS | Some analytics and marketing tracking still ran after the customer chose Reject All | We now wait for the tracking choice before the website loads, and we reviewed the cookies |
| Google Play, reviewer access | Motivo Android | The reviewer login details differed between the UAT and live environments | We updated the submission with the correct login details for the live environment |

**Notes**
- Both of these are now on the checklist on the next slide, so they shouldn't come back.

### 04. Before you submit

**Layout:** `table` with `.yes` marks

**Slide**

| Check | iOS | Android |
|---|---|---|
| No tracking before consent, or after Reject All | ✓ | |
| Cookie list checked, removed trackers gone from live | ✓ | ✓ |
| Certificate chain works on older Android versions | | ✓ |
| Review notes list the cookies and say which are essential | ✓ | |
| Reviewer login works on live | ✓ | ✓ |
| Store screenshots up to date and approved | ✓ | ✓ |
| Live build, not a test build | ✓ | ✓ |
| Manual release / Managed publishing on | ✓ | ✓ |

**Notes**
- How to upload a build is in Document 2.

---

## 05. Maintenance

### Divider

**Layout:** `divider` (dark)

**Slide:** 05. Maintenance

### 05. What to check, and when

**Layout:** `table`

**Slide**

Lede: All of these sit with 1st Central, or whoever you name as engineering owner.

| Check | When |
|---|---|
| Apple and Google requirements | Annually, ahead of Apple's April SDK deadline and Google's 31 August target API deadline |
| Capacitor and plugin updates | Annually, following each Capacitor major release, and before any native development |
| Signing and push keys | Annually, as Apple distribution certificates expire after one year, and on any change of key holder |
| Dependencies and security alerts | Monthly, and before any dependency upgrade |
| Live domains and in-app loading | At each TLS certificate renewal, and after any domain or major website change |

### 05. Upgrades and renewals

**Layout:** `rows` (3)

**Slide**
1. Apple and Google rules — Both raise their minimums regularly. Check before each submission and update the app if needed.
2. Capacitor and plugins — Plan upgrades like any other piece of work. Read the release notes first, then test both apps on both platforms.
3. Signing — iOS signs automatically, but it's worth checking the certificates before each release. Keep the Android upload key somewhere safe, as you'll need it for every future release. Both are part of the credentials pack we'll share shortly.

**Notes**
- After an upgrade, the things most likely to break are sign-in, push, tracking consent and how the website loads in the app.
- Nothing is upgraded automatically today.
- Lose the Android key and you can't publish until Google resets it, which takes time. Expiry dates are in Document 3, upgrade steps in Document 2.

### 05. Dependencies and domains

**Layout:** `rows` (2)

**Slide**
1. Dependencies — Check Capacitor, plugins and other packages for security alerts monthly, and test both apps after any update, as nothing scans for this automatically yet.
2. Changing a domain — A new web address needs a new app build and store release, updated privacy and marketing links in both stores, and a certificate check on older Android phones.

**Notes**
- The domain one is easy to miss. The website address is built into the app, so a domain change isn't web-only.
- Automated dependency scanning would be a cheap win once the repository is on your side.

---

## 06. Known issues

### Divider

**Layout:** `divider` (dark)

**Slide:** 06. Known issues

### 06. Android certificate error

**Layout:** `case` (What happened / Status / What to do next)

**Slide**
- What happened — On older Android phones the app doesn't load and shows a security error, while newer phones load it fine. The server's certificate setup doesn't work with older Android versions, so the fix sits on the server and not in the app.
- Status — This issue is still open. DCL handles the server certificate, and the fix is with them on the server side.
- What to do next — When DCL's fix is live, check the live certificate chain on every supported Android version before the next Android release. Never bypass the SSL check in the app.

**Notes**
- This one isn't fixed yet. It's with DCL, because the certificate sits on their server.
- The app doesn't do anything clever with certificates, and it shouldn't. A bypass would hide the error and open a real security hole.

### 06. Tracking consent order

**Layout:** `case`

**Slide**
- What happened — Apple rejected Motivo because tracking ran before consent, and after Reject All.
- Why — On iPhone, the tracking question has to be answered before the website loads.
- What to do — Both apps now handle this natively. Retest on iPhone after any website change to cookies, analytics or tracking.

**Notes**
- The risk now sits on the web side. A new marketing tag added to the website could bring this rejection back.

### 06. In-app rendering

**Layout:** `case`

**Slide**
- What happened — Some pages look or behave differently in the app than in a browser.
- Why — The app shows the website through its own built-in browser, which isn't quite the same.
- What to do — Test layout changes on real iPhones and Android phones. Watch navigation, scrolling, pop-ups, documents and touch.

**Notes**
- Something that works fine in Chrome or Safari can still behave differently in the app, so it needs its own check.

### 06. Building the right app

**Layout:** `case`

**Slide**
- What happened — It's possible to build the wrong app, or point it at the wrong site.
- Why — One codebase builds both apps and a build setting picks which one, with no separate test or live switch.
- What to do — Before every store build, check the app setting, app ID, Firebase file and web address.

**Notes**
- The full technical detail is in Document 2.

### 06. Troubleshooting, part 1

**Layout:** `table`

**Slide**

| What you see | Likely cause | What to do |
|---|---|---|
| Android security or certificate error | Server certificate chain doesn't work on older Android versions (open issue, with DCL) | Check DCL's server fix is live, then test the chain on older versions |
| Push doesn't arrive | Permission, topic, Firebase or Apple key setup | Check permission, project and topic. On iPhone, check the Apple key in Firebase |
| Push works on one app only | Wrong Firebase file or topic | Check the Picnic or Motivo Firebase setup and topic |
| App loads the wrong brand | Wrong build setting | Check the app setting, IDs, Firebase and web address, then rebuild |

### 06. Troubleshooting, part 2

**Layout:** `table`

**Slide**

| What you see | Likely cause | What to do |
|---|---|---|
| Reviewer can't sign in | Old login, or the live sign-in is broken | Test the login on live and update the review info |
| Page looks different in the app | The app's built-in browser | Reproduce on a real phone and compare with the browser |
| Tracking before consent on iPhone | Cookie or tracking setup changed | Recheck the consent order and cookie setup before resubmitting |

### 06. Tools we use

**Layout:** `rows--5`

**Slide**
1. Xcode and device logs — iPhone app and build problems.
2. Safari Web Inspector — Looking inside the website as it runs in the iPhone app.
3. Android Studio and Logcat — Android app, in-app browser and certificate errors.
4. Firebase Console — Push setup and test messages.
5. App Store Connect and Play Console — Where a submission or release is up to.

**Notes**
- If it looks like a website or backend problem, bring the web team in alongside these checks.

### 06. Rolling back

**Layout:** `table`

**Slide**

| | iOS | Android |
|---|---|---|
| Before it's live | Don't release it (Manual release) | Halt the staged rollout, or hold it with Managed publishing |
| Live, app problem | Ship a fixed build as a new version | Ship a fixed build with a new version number |
| Live, website problem | Fix it on the website. No store release. | Fix it on the website. No store release. |

Footnote: Work out whether it's the app or the website before you start a store release.

**Notes**
- Once an update is fully live, neither store lets you roll back, so the way out is a new release with the fix.

### 06. Who to contact

**Layout:** `team` variant: three people across, each photo in a tall stadium capsule (as in the kudos slides), then name, role and email. Headshots in `assets/` (from the kudos repo).

**Slide**

| Name | Role | Email |
|---|---|---|
| Andrew Burton | Founder and CEO | andrew@shoreditchdesignstudio.com |
| Sean Ayeltigah | Design Director | sean@shoreditchdesignstudio.com |
| Austin Joseph | Technical Project Manager | austin@shoreditchdesignstudio.com |

**Notes**
- These are the three of us at Shoreditch you can contact about the apps.
- I'm the first contact for day-to-day and technical questions, and Andrew and Sean are there if something needs escalating.

---

## 07. Closure

### Divider

**Layout:** `divider` (dark)

**Slide:** 07. Closure

### 07. Still to do

**Layout:** `table`

**Slide**

| What | Who | By when |
|---|---|---|
| Publish Picnic on both stores (in progress, Android approved) | Shoreditch, 1st Central | Before final handover |
| Check the Android certificate on older versions (with DCL) | DCL, then 1st Central | Before the next Android release |
| Hand over credentials and signing files | Shoreditch, 1st Central | Before final handover |

**Notes**
- Google has approved Picnic on Android, and we expect Apple to approve it on iOS this week.
- The certificate fix is with DCL on the server side. Once it's live, your team checks it on older Android versions.

### 07. Access and sign-off

**Layout:** `table`

**Slide**

Lede: We expect Apple to approve Picnic on iOS this week, and we come off each account 4 weeks after that.

| We come off | When |
|---|---|
| App Store Connect | 4 weeks after Picnic iOS approval |
| Google Play Console | 4 weeks after Picnic iOS approval |
| Firebase | 4 weeks after Picnic iOS approval |
| Apple Developer | 4 weeks after Picnic iOS approval |

**Notes**
- The 4 weeks start when Apple approves Picnic on iOS. Before then, make sure someone on your side has Admin on each of these accounts.
- The date support ends is still to be confirmed. Sign-off goes in the booklet once we've come off all four.

### Close

**Layout:** `close` (dark, `stack`)

**Slide**

Heading: What's yours from here

1. The apps — Picnic and Motivo, on iOS and Android, from one codebase.
2. Releases — Submitting, releasing and rolling back on both stores.
3. Push — Both Firebase projects and the Apple push key.
4. Upkeep — The checks, upgrades and keys in chapter 05.

**Notes**
- The repository and CI/CD setup are yours from handover, and both Firebase projects already belong to your team.
- We keep access to the accounts on the last slide for 4 weeks after Apple approves Picnic on iOS, and then we come off them.

### Contact

**Layout:** `contact` (dark)

**Slide:** Questions. Contact: Austin Joseph. Email: austin@shoreditchdesignstudio.com. Web: shoreditchdesign.com

---

## Open questions

- Session date for the cover. The booklet says 27 September 2026.
- Logo: the Shoreditch mark, or 1st Central's?
- Sharper screenshots of Firebase and App Store Connect would help. The ones in the booklet are 602px wide.
