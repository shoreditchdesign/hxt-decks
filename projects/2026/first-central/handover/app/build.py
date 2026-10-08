import sys, html
import os
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
E = lambda t: html.escape(t, quote=False)

slides = []

def notes(ns):
    if not ns: return ''
    return '\n  <aside class="notes"><ul>' + ''.join(f'<li>{E(n)}</li>' for n in ns) + '</ul></aside>'

def slide(layout, section, inner, theme='light', title=None, ns=None, cls=''):
    t = f' data-title="{E(title)}"' if title else ''
    ft = ' data-footer="off"' if layout == 'cover' else ''
    slides.append(f'<section data-layout="{layout}" class="slide slide--{theme}{(" " + cls) if cls else ""}" data-section="{E(section)}"{t}{ft}>\n  <div class="logo" data-logo></div>\n{inner}{notes(ns)}\n</section>')

def head(idx, text, lede=None):
    h = f'  <h2><span class="idx">{idx}</span>{E(text)}</h2>\n  <div class="rule"></div>\n'
    if lede: h += f'  <p class="lede">{lede}</p>\n'
    return h

def split_item(s):
    a, b = s.split(' — ', 1)
    return E(a), E(b)

def rows(items, five=False):
    out = f'    <div class="rows{" rows--5" if five else ""}">\n'
    for i, it in enumerate(items, 1):
        a, b = split_item(it)
        out += f'      <div class="row"><div class="num">{i:02d}</div><div class="body-title">{a}</div><div class="body-text">{b}</div></div>\n'
    return out + '    </div>\n'

def stack(items, start=1):
    out = '    <div class="stack">\n'
    for i, it in enumerate(items, start):
        a, b = split_item(it)
        out += f'      <div class="item"><div class="num">{i:02d}</div><div><div class="body-title">{a}</div><div class="body-text">{b}</div></div></div>\n'
    return out + '    </div>\n'

def steps(items, cls='steps', start=1):
    out = f'    <div class="{cls}">\n'
    for i, it in enumerate(items, start):
        a, b = split_item(it)
        out += f'      <div class="step"><div class="num">{i:02d}</div><div class="step-body"><div class="body-title">{a}</div><div class="body-text">{b}</div></div></div>\n'
    return out + '    </div>\n'

def LINK(text, url):
    return f'<a class="link" href="{html.escape(url)}" target="_blank" rel="noopener">{E(text)}</a>'

def table(headers, body, yes=False):
    out = '    <table class="grid">\n      <thead><tr>' + ''.join(f'<th>{E(h)}</th>' for h in headers) + '</tr></thead>\n      <tbody>\n'
    for r in body:
        cells = []
        for c in r:
            if yes and c == '✓': cells.append('<td class="yes">&#10003;</td>')
            elif c.startswith('<span') or c.startswith('<a '): cells.append(f'<td>{c}</td>')
            else: cells.append(f'<td>{E(c)}</td>')
        out += '        <tr>' + ''.join(cells) + '</tr>\n'
    return out + '      </tbody>\n    </table>\n'

def content(inner, mt=None):
    st = f' style="margin-top:{mt}"' if mt else ''
    return f'  <div class="content"{st}>\n{inner}  </div>\n'

def divider(idx, name, sub, ns=None):
    slide('divider', name, f'  <div class="divider">\n    <div class="divider-num">{idx}</div>\n    <h1>{E(name)}</h1>\n    <p class="deck-sub">{E(sub)}</p>\n  </div>', theme='dark', title=f'{idx} {name}', ns=ns)

def statement(section, eyebrow, text, ns=None, theme='light', raw=False, cls=''):
    body = text if raw else E(text)
    slide('statement', section, f'  <div class="statement">\n    <span class="eyebrow">{E(eyebrow)}</span>\n    <p>{body}</p>\n  </div>', theme=theme, title=eyebrow, ns=ns, cls=cls)

def compare(colA, itemsA, colB, itemsB, neg_b=True):
    def col(h, items, neg):
        m = '&mdash;' if neg else '+'
        lis = ''.join(f'<li><span class="m">{m}</span><span>{E(x)}</span></li>' for x in items)
        return f'      <div class="col">\n        <div class="col-head">{E(h)}</div>\n        <div class="group"><ul class="marks{" neg" if neg else ""}">{lis}</ul></div>\n      </div>\n'
    return '    <div class="compare">\n' + col(colA, itemsA, False) + col(colB, itemsB, neg_b) + '    </div>\n'

def footnote(t):
    return f'    <p class="footnote">{E(t)}</p>\n'

def split(idx, heading, img, items, start, lede=None, ns=None, section=''):
    l = f'    <p class="lede">{E(lede)}</p>\n' if lede else ''
    inner = (f'  <div class="split-media"><img src="assets/{img}" alt="" style="object-fit:contain;padding:48px;background:#EDEDED"></div>\n'
             f'  <div class="logo" data-logo></div>\n'
             f'  <div class="split-body">\n    <h2><span class="idx">{idx}</span>{E(heading)}</h2>\n{l}{stack(items, start)}  </div>')
    slides.append(f'<section data-layout="split" class="slide slide--light" data-section="{E(section)}">\n{inner}{notes(ns)}\n</section>')

def roadmap(heading, eyebrow, lede, panel_eyebrow, items, start, flip=False, ns=None, section=''):
    n = len(items)
    tl = 'timeline' + {3: ' timeline--3', 5: ' timeline--5'}.get(n, '')
    phases = ''
    for i, it in enumerate(items, start):
        a, b = split_item(it)
        phases += f'      <div class="phase"><div class="phase-num">{i:02d}</div><div class="body-title">{a}</div><div class="body-text">{b}</div></div>\n'
    inner = (f'  <div class="roadmap-intro">\n    <span class="eyebrow">{E(eyebrow)}</span>\n    <h2 style="margin-top:var(--space-2)">{heading}</h2>\n    <p class="lede">{E(lede)}</p>\n  </div>\n'
             f'  <div class="roadmap-panel">\n    <span class="eyebrow">{E(panel_eyebrow)}</span>\n    <div class="{tl}">\n{phases}    </div>\n  </div>')
    slide('roadmap', section, inner, cls='roadmap' + (' roadmap--flip' if flip else ''), title=None, ns=ns)

def case(section, idx, heading, cols, ns=None, labels=('What happened', 'Why', 'What to do')):
    inner = ''
    for lab, txt in zip(labels, cols):
        inner += f'      <div class="case-col"><span class="eyebrow">{lab}</span><div class="body-text">{E(txt)}</div></div>\n'
    slide('case', section, head(idx, heading) + content(f'    <div class="case">\n{inner}    </div>\n', '48px'), ns=ns)

# ---------------- COVER + AGENDA ----------------
slide('cover', 'Cover', '''  <div class="cover">
    <h1>Picnic &amp; Motivo<br>App handover</h1>
    <p class="deck-sub">How the apps work, and how you run them from here.</p>
    <p class="deck-sub" style="margin-top:40px;font-size:14px">8 October 2026</p>
  </div>''', theme='dark', ns=[
    "This is the first of three handover sessions. Today covers how the apps work day to day: changes, push, releases and upkeep.",
    "The build and repository detail, and the credentials, each get their own session."])

AG = [('01.', 'The apps', "Scope, versions and architecture of the apps"),
      ('02.', 'Change management', 'Changes that require a new store submission'),
      ('03.', 'Push notifications', 'Sending broadcast notifications through Firebase'),
      ('04.', 'Release management', 'Submitting and releasing on the App Store and Google Play'),
      ('05.', 'Maintenance', 'Ongoing checks, upgrades and renewals'),
      ('06.', 'Known issues', 'Issues identified during delivery and how to diagnose them'),
      ('07.', 'Closure', "Outstanding actions before final handover")]
ag = ''.join(f'      <div class="agenda-item"><div class="num">{a}</div><div class="col-title">{E(b)}</div><div class="body-text">{E(c)}</div></div>\n' for a, b, c in AG)
slide('agenda', 'Agenda', '  <h2>Contents</h2>\n  <div class="rule"></div>\n' + content(f'    <div class="agenda agenda--compact">\n{ag}    </div>\n', '32px'))

# ---------------- 01 THE APPS ----------------
S = 'The apps'
divider('01.', 'The apps', "Scope, versions and architecture of the apps")
slide('table', S, head('01.', 'Apps delivered', 'We built both apps from one shared codebase. Each app has its own settings and its own store builds.') + content(table(
    ['App', 'Platform', 'Version', 'Build'],
    [['Picnic', 'iOS', '1.0', 'Build 6'], ['Picnic', 'Android', '1.0', 'Version code 3'],
     ['Motivo', 'iOS', '1.0', 'Build 15'], ['Motivo', 'Android', '1.0', 'Version code 3']]), '48px'),
    ns=["These are the versions at handover.", "Motivo is live on both stores. Picnic is in progress: Google has approved the Android app, and we expect Apple to approve the iOS app this week. It's on the open items list at the end."])
slide('compare', S, head('01.', "What's in scope") + content(compare(
    "What we're handing over", ['The Picnic and Motivo apps, on iOS and Android', 'The app shell and the phone features it adds', 'How to release, send push and keep the apps up to date'],
    "What we're not", ['The Picnic and Motivo websites the apps load', 'The APIs and backend behind them', "The repository and CI/CD setup after handover (that's yours)"])),
    ns=["The apps are a shell around the existing web apps. Whoever runs the web apps today keeps running them.", "Once we hand over, you set up and own the repository and CI/CD."])
slide('rows', S, head('01.', 'Handover documents') + content(rows([
    "Handover & Operations — The document we're going through today, covering how the apps work and how you change, release and look after them.",
    "Build & Repository — The codebase, builds, signing and release, for your engineers.",
    "Credentials & Assets — Every login and key we hold, who has it and when it expires."])),
    ns=['When I say "Document 2" or "Document 3" today, it means one of these. We go through each in its own session.'])
statement(S, '01. The big picture', 'Both apps run on the same codebase, and most of what customers see comes straight from the <span class="coral">Picnic and Motivo websites</span>.',
    raw=True, theme='dark', ns=["If there's one thing to take away from today, it's that most changes happen on the website, so most of them don't need an app release."])
slide('rows', S, head('01.', "How it's built") + content(rows([
    "An app shell — We built Picnic and Motivo with Capacitor. Each app is a native shell that loads its website.",
    "One codebase — Both apps share the same code and the same native features.",
    "Separate settings per app — Each app has its own settings, branding, Firebase project and store listing."])),
    ns=["'Capacitor' is the framework that wraps a website in a native app. It's what lets one team ship the same product on iOS and Android.",
        "The website handles the customer journeys. The shell handles the phone features on the next slide."])
slide('rows', S, head('01.', 'Phone features') + content(rows([
    "Face ID sign-in — Customers sign in with Face ID or their phone's own lock.",
    "Push notifications — Sent through Firebase, and Apple's push service on iPhone.",
    "Tracking consent — The Apple prompt that asks before we track anyone.",
    "Documents — Customer documents open natively on the phone.",
    "App lifecycle — The native side of opening, closing and loading the app."], five=True)),
    ns=["Picnic and Motivo share nearly all of this. Small differences live in each app's settings.",
        "This list matters for chapter 02: if you touch anything here, you need a new store build."])
mets = [('iOS 15+', 'Oldest iPhone software we support'), ('Android 7+', 'Oldest Android we support (API 24)'), ('API 36', 'The Android version we build against')]
mi = ''.join(f'      <div class="metric"><div class="value">{E(v)}</div><div class="label">{E(l)}</div></div>\n' for v, l in mets)
slide('metrics', S, head('01.', 'Supported phones') + content(f'    <div class="metrics metrics--3">\n{mi}    </div>\n'),
    ns=["iOS ships as an iPhone app only. There's no iPad version.",
        "Google raises the minimum build version every year. Check API 36 still meets it before the next Android release."], cls='metrics--ink')
slide('table', S, head('01.', 'Where the apps point', "Both apps load the live websites. There's no separate test version of the app.") + content(table(
    ['App', 'Loads'], [['Picnic', LINK('my-app.picnicinsurance.com', 'https://my-app.picnicinsurance.com')], ['Motivo', LINK('my-app.motivoinsurance.ai', 'https://my-app.motivoinsurance.ai')]]), '48px'),
    ns=["This catches people out. Whatever you test in the app is the live site. See the build separation issue in chapter 06."])
slide('table', S, head('01.', 'Links') + content(table(
    ['', 'Picnic', 'Motivo'],
    [['App Store', 'Not published yet', LINK('Live', 'https://apps.apple.com/gb/app/motivo-insurance/id6793910380')],
     ['Google Play', 'Approved', LINK('Live', 'https://play.google.com/store/apps/details?id=com.firstcentralinsurance.motivo')],
     ['App Store Connect', LINK('App 6801177744', 'https://appstoreconnect.apple.com/apps/6801177744/distribution/ios/version/inflight'),
                           LINK('App 6793910380', 'https://appstoreconnect.apple.com/apps/6793910380/distribution/ios/version/deliverable')],
     ['Firebase', LINK('picnic-insurance', 'https://console.firebase.google.com/project/picnic-insurance/overview'),
                  LINK('motivo-insurance', 'https://console.firebase.google.com/project/motivo-insurance/overview')],
     ['Privacy policy', LINK('picnicinsurance.com', 'https://www.picnicinsurance.com/legal-information/privacy-information'),
                        LINK('motivoinsurance.ai', 'https://www.motivoinsurance.ai/privacy-notice')]]), '48px'),
    ns=["The full links are in section 2.5 of the booklet. I'll share it after the session.", "The account owners and IDs are in Document 3."])

# ---------------- 02 CHANGE MANAGEMENT ----------------
S = 'Change management'
divider('02.', S, 'Changes that require a new store submission')
slide('compare', S, head('02.', 'Does it need a new build?') + content(compare(
    'No, ship it on the website', ['Content and copy', 'Styling', 'Customer journeys', 'Anything else that only touches the website'],
    'Yes, it needs a store release', ['Native iOS or Android code', 'Capacitor or plugin updates', 'New phone permissions or features',
                                      'Push changes that need native setup', 'App IDs, signing or Firebase settings', 'New Apple or Google requirements']), '40px'),
    ns=["Because the apps load the website, a web release reaches app users straight away, with no store review.",
        "Still test web changes inside both apps before they go live, as things can look different in the app (more on that in chapter 06).",
        "Store listing changes, like the copy and screenshots, go through App Store Connect or Play Console, and most of them don't need a new build."])
statement(S, "02. Apple's rule", "You can <span class=\"coral\">change the website</span> freely, as long as the app still does the same job. If a change adds or alters phone features, or changes what the app is for, it needs a <span class=\"coral\">new build</span> and App Review.",
    raw=True, ns=["This is Apple's guideline 2.5.2, for apps that load web content.",
        "Updating content and journeys on the website is fine. Turning the app into a different product through the website isn't.",
        "Adding or removing plugins is covered in Document 2."])

# ---------------- 03 PUSH ----------------
S = 'Push notifications'
divider('03.', S, 'Sending broadcast notifications through Firebase')
slide('table', S, head('03.', 'Firebase setup', 'Each app has its own Firebase project and its own broadcast list.') + content(table(
    ['App', 'Firebase project', 'Broadcast topic'],
    [['Picnic', 'picnic-insurance', 'picnic-broadcast-all'], ['Motivo', 'motivo-insurance', 'motivo-broadcast-all']]), '48px'),
    ns=["A 'topic' is Firebase's word for a mailing list of devices.",
        "Both projects already belong to your team. Our account keeps access until we come off at closure."])
split('03.', 'How phones join the list', 'firebase-messaging.png', [
    "The app creates it — You don't create the topic in Firebase. The app does that for you.",
    "Sign-in adds the phone — When a customer signs in, the app adds their phone to that app's broadcast topic.",
    "Then you can target it — Once phones have joined, the topic shows up as a target when you create a message."], 1,
    ns=["So if a topic looks empty in Firebase, it usually means nobody has signed in on that build yet."], section=S)
slide('steps', S, head('03.', 'Sending a broadcast, steps 1 to 4') + content(steps([
    "Open Firebase — Open the project for the app and go to Messaging.",
    "New campaign — Pick New campaign, then Notifications.",
    "Write it — Add a title and the message.",
    "Pick a target — Under Target, choose Topic."], 'steps steps--4')))
split('03.', 'Sending a broadcast, steps 5 to 7', 'firebase-compose.png', [
    "Choose the topic — picnic-broadcast-all or motivo-broadcast-all.",
    "Set timing — Check the schedule and any extra options.",
    "Check, then send — Read it through once more before you publish."], 5,
    ns=["The easy mistake is the wrong project. Picnic and Motivo look the same in Firebase, so check the project name at the top first.",
        "Always do the test send on the next slide before a real one."], section=S)
slide('rows', S, head('03.', 'Test before you send', 'Send it to a test phone first, then check:') + content(rows([
    "Delivery — The message arrives on every platform you meant to send to.",
    "Content — The title and message display properly.",
    "App state — It behaves properly with the app open and with it in the background.",
    "Firebase project — You've picked the right app's project.",
    "Topic — You've picked the live broadcast topic before you publish."], five=True), '24px'))
slide('rows', S, head('03.', 'Apple push key') + content(rows([
    "One key for both — Picnic and Motivo use the same Apple push key, for testing and for live.",
    "Expiry — The key doesn't expire, so you only need to replace it if it's revoked, leaked or you decide to rotate it.",
    "Replacing the key — Upload the new .p8 file, Key ID and Team ID to both Firebase projects, then test on a real iPhone."])),
    ns=["Apple's push service is called APNs. This key is what lets Firebase talk to it.", "The key details are in Document 3."])
slide('rows', S, head('03.', "What push can't do yet") + content(rows([
    "Broadcast only — Every message goes to everyone on that app, so you can't target an individual customer.",
    "Sign-in first — A phone only joins the list once the customer signs in.",
    "No opt-out on logout — The phone stays on the list after the customer logs out.",
    "No deep links — A notification opens the app, not a specific page."])),
    ns=["We scoped push as broadcast only. Any of these is new development, and most of it needs a new store release.",
        "The native side of push is in Document 2."])

# ---------------- 04 RELEASE ----------------
S = 'Release management'
divider('04.', S, 'Submitting and releasing on the App Store and Google Play')
slide('rows', S, head('04.', 'Store access') + content(rows([
    "App Store Connect — Our account has Admin access. It can create versions, submit them and release them.",
    "Google Play Console — Our account has Admin access. It can create releases and publish them."])),
    ns=["We come off both consoles 4 weeks after Apple approves Picnic on iOS. Before then, make sure someone on your side has Admin (or a role that can submit and release) on both."])
roadmap('<span class="idx">04.</span>Apple release', 'Steps 01–05', 'Once your build has uploaded and finished processing in App Store Connect.', 'Before you submit', [
    "Open the version — Open the app in App Store Connect and create or open the iOS version.",
    "Pick the build — Select the build you uploaded.",
    "Check the listing — Description, screenshots, privacy answers and review info are all up to date.",
    "Check the reviewer login — The test login Apple uses works on the live app.",
    "Turn on Manual release — So Apple's approval doesn't push the update live on its own."], 1, section=S)
roadmap('<span class="idx">04.</span>Apple release', 'Steps 06–09', 'Submitting, signing it off and checking it went live.', 'Review and release', [
    "Submit — Send it for App Review.",
    "Keep an eye on it — Watch the status and answer any questions or rejections.",
    "Sign it off — Once Apple approves, get the go-ahead internally, then release it yourself.",
    "Check it's live — Look at the App Store listing and run a quick check on the live app."], 6, flip=True, section=S,
    ns=["Manual release means Apple approving the update and the update going live are two separate decisions, which gives you a bit of breathing room."])
split('04.', 'App Store Connect', 'app-store-connect.png', [
    "Select Manual release — Apple's approval then doesn't push the update live by itself.",
    "Release it yourself — Once your team signs the update off internally, release the approved version from App Store Connect."], 1,
    lede='This is where you set Manual release, on the version page, before you submit.',
    ns=["Do this on every version. It only takes a second, and it means you choose when the update goes live."], section=S)
roadmap('<span class="idx">04.</span>Google release', 'Steps 01–05', 'Once you have the signed Android build (the .aab file).', 'Before you submit', [
    "Open Production — In Play Console, go to Production.",
    "Upload — Create a new release and upload the signed .aab.",
    "Version details — Check the version name and number, then add release notes.",
    "Clear the warnings — Go through any warnings, listing changes and app content questions.",
    "Check the build — Make sure it's the live build and not a test one."], 1, section=S)
roadmap('<span class="idx">04.</span>Google release', 'Steps 06–09', 'Submitting, publishing and checking it went live.', 'Review and publish', [
    "Submit — Send the release for Google's review.",
    "Keep an eye on it — Track it in Publishing overview.",
    "Publish — With Managed publishing on, approval doesn't go live by itself. Check the list, then hit Publish changes.",
    "Check it's live — Confirm the rollout and run a quick check on the live app."], 6, flip=True, section=S)
statement(S, '04. Publish changes', "Publish changes sends out everything that's approved, not just <span class=\"coral\">your latest release</span>.", raw=True, theme='dark',
    ns=["This is the one I'd underline. If a listing change or an older release is sitting approved in the queue, it goes out too.",
        "Read the whole list in Publishing overview before you press the button."])
slide('compare', S, head('04.', 'Holding a release') + content(compare(
    'iOS', ["Manual release holds an approved version until you're ready.", "Spot a problem before release? Just don't release it."],
    'Android', ['A staged rollout sends the update to a share of users first.', 'Spot a problem? Halt the rollout in Play Console.',
                'Managed publishing holds approved changes until you publish them.'], neg_b=False)),
    ns=["If the update is already fully live, fix web problems on the website. Native problems need a fixed build and a new release."])
slide('rows', S, head('04.', 'Review times') + content(rows([
    "Timing — Apple and Google review times vary, so build some slack into the release plan. For Motivo it took 15 days from first submission on iOS and 7 days on Android, and this can vary by time of year.",
    "Questions and rejections — Allow time for back and forth, especially for changes to privacy, permissions or sign-in, which get a closer look.",
    "Fixed dates — If the date matters, submit early and hold the release with Manual release or Managed publishing."])),
    ns=["You can't schedule an approval, but you can get it approved early and then choose when it goes live."])
slide('steps', S, head('04.', 'If you get rejected') + content(steps([
    "Read it — The reason, plus any screenshots or test details.",
    "Reproduce it — On the same live build.",
    "Work out where — App code, website, store listing or a reviewer misunderstanding.",
    "Fix it — Make the change and test it.",
    "Check access — The reviewer login and live journeys work.",
    "Explain it — Add a note for the reviewer.",
    "Resubmit — Send it back and keep an eye on it."], 'steps steps--4 steps--rows')),
    ns=["Don't rebuild the app unless the fix is in the app. Listing info, reviewer access and website problems can all be fixed without a new build."])
slide('table', S, head('04.', 'Rejections so far') + content(table(
    ['Rejection', 'App', 'What happened', 'How we fixed it'],
    [['Apple 5.1.1(iv), tracking consent', 'Motivo iOS', 'Some analytics and marketing tracking still ran after the customer chose Reject All',
      'We now wait for the tracking choice before the website loads, and we reviewed the cookies'],
     ['Google Play, reviewer access', 'Motivo Android', 'The reviewer login details differed between the UAT and live environments', 'We updated the submission with the correct login details for the live environment']]), '48px'),
    ns=["Both of these are now on the checklist on the next slide, so they shouldn't come back."], cls='table--airy')
slide('table', S, head('04.', 'Before you submit') + content(table(
    ['Check', 'iOS', 'Android'],
    [['No tracking before consent, or after Reject All', '✓', ''], ['Cookie list checked, removed trackers gone from live', '✓', '✓'],
     ['Certificate chain works on older Android versions', '', '✓'], ['Review notes list the cookies and say which are essential', '✓', ''],
     ['Reviewer login works on live', '✓', '✓'], ['Store screenshots up to date and approved', '✓', '✓'],
     ['Live build, not a test build', '✓', '✓'], ['Manual release / Managed publishing on', '✓', '✓']], yes=True), '32px'),
    ns=["How to upload a build is in Document 2."], cls='table--dense')

# ---------------- 05 MAINTENANCE ----------------
S = 'Maintenance'
divider('05.', S, 'Ongoing checks, upgrades and renewals')
slide('table', S, head('05.', 'What to check, and when', 'All of these sit with 1st Central, or whoever you name as engineering owner.') + content(table(
    ['Check', 'When'],
    [['Apple and Google requirements', "Annually, ahead of Apple's April SDK deadline and Google's 31 August target API deadline"],
     ['Capacitor and plugin updates', 'Annually, following each Capacitor major release, and before any native development'],
     ['Signing and push keys', 'Annually, as Apple distribution certificates expire after one year, and on any change of key holder'],
     ['Dependencies and security alerts', 'Monthly, and before any dependency upgrade'],
     ['Live domains and in-app loading', 'At each TLS certificate renewal, and after any domain or major website change']]), '40px'),
    ns=["Apple: from 28 April 2026, uploads must be built with Xcode 26 and the iOS 26 SDK. Apple moves this up every April.",
        "Google: from 31 August 2026, new apps and updates must target API 36 (Android 16). Extensions run to 1 November. Google raises this every August.",
        "Certificates: since 15 March 2026, public TLS certificates last 200 days at most, dropping to 100 days in March 2027 and 47 days in March 2029, so renewals will come round more often.",
        "Capacitor and dependency timings are our recommendation rather than a platform rule."])
slide('rows', S, head('05.', 'Upgrades and renewals') + content(rows([
    "Apple and Google rules — Both raise their minimums regularly. Check before each submission and update the app if needed.",
    "Capacitor and plugins — Plan upgrades like any other piece of work. Read the release notes first, then test both apps on both platforms.",
    "Signing — iOS signs automatically, but it's worth checking the certificates before each release. Keep the Android upload key somewhere safe, as you'll need it for every future release. Both are part of the credentials pack we'll share shortly."])),
    ns=["After an upgrade, the things most likely to break are sign-in, push, tracking consent and how the website loads in the app.",
        "Nothing is upgraded automatically today.",
        "Lose the Android key and you can't publish until Google resets it, which takes time. Expiry dates are in Document 3, upgrade steps in Document 2."])
slide('rows', S, head('05.', 'Dependencies and domains') + content(rows([
    "Dependencies — Check Capacitor, plugins and other packages for security alerts monthly, and test both apps after any update, as nothing scans for this automatically yet.",
    "Changing a domain — A new web address needs a new app build and store release, updated privacy and marketing links in both stores, and a certificate check on older Android phones."])),
    ns=["The domain one is easy to miss. The website address is built into the app, so a domain change isn't web-only.",
        "Automated dependency scanning would be a cheap win once the repository is on your side."])

# ---------------- 06 KNOWN ISSUES ----------------
S = 'Known issues'
divider('06.', S, 'Issues identified during delivery and how to diagnose them')
case(S, '06.', 'Android certificate error', [
    "On older Android phones the app doesn't load and shows a security error, while newer phones load it fine. The server's certificate setup doesn't work with older Android versions, so the fix sits on the server and not in the app.",
    "This issue is still open. DCL handles the server certificate, and the fix is with them on the server side.",
    "When DCL's fix is live, check the live certificate chain on every supported Android version before the next Android release. Never bypass the SSL check in the app."],
    labels=('What happened', 'Status', 'What to do next'),
    ns=["This one isn't fixed yet. It's with DCL, because the certificate sits on their server.",
        "The app doesn't do anything clever with certificates, and it shouldn't. A bypass would hide the error and open a real security hole."])
case(S, '06.', 'Tracking consent order', [
    "Apple rejected Motivo because tracking ran before consent, and after Reject All.",
    "On iPhone, the tracking question has to be answered before the website loads.",
    "Both apps now handle this natively. Retest on iPhone after any website change to cookies, analytics or tracking."],
    ns=["The risk now sits on the web side. A new marketing tag added to the website could bring this rejection back."])
case(S, '06.', 'In-app rendering', [
    "Some pages look or behave differently in the app than in a browser.",
    "The app shows the website through its own built-in browser, which isn't quite the same.",
    "Test layout changes on real iPhones and Android phones. Watch navigation, scrolling, pop-ups, documents and touch."],
    ns=["Something that works fine in Chrome or Safari can still behave differently in the app, so it needs its own check."])
case(S, '06.', 'Building the right app', [
    "It's possible to build the wrong app, or point it at the wrong site.",
    "One codebase builds both apps and a build setting picks which one, with no separate test or live switch.",
    "Before every store build, check the app setting, app ID, Firebase file and web address."],
    ns=["The full technical detail is in Document 2."])
slide('table', S, head('06.', 'Troubleshooting, part 1') + content(table(
    ['What you see', 'Likely cause', 'What to do'],
    [['Android security or certificate error', "Server certificate chain doesn't work on older Android versions (open issue, with DCL)", "Check DCL's server fix is live, then test the chain on older versions"],
     ["Push doesn't arrive", 'Permission, topic, Firebase or Apple key setup', 'Check permission, project and topic. On iPhone, check the Apple key in Firebase'],
     ['Push works on one app only', 'Wrong Firebase file or topic', 'Check the Picnic or Motivo Firebase setup and topic'],
     ['App loads the wrong brand', 'Wrong build setting', 'Check the app setting, IDs, Firebase and web address, then rebuild']]), '48px'))
slide('table', S, head('06.', 'Troubleshooting, part 2') + content(table(
    ['What you see', 'Likely cause', 'What to do'],
    [["Reviewer can't sign in", 'Old login, or the live sign-in is broken', 'Test the login on live and update the review info'],
     ['Page looks different in the app', "The app's built-in browser", 'Reproduce on a real phone and compare with the browser'],
     ['Tracking before consent on iPhone', 'Cookie or tracking setup changed', 'Recheck the consent order and cookie setup before resubmitting']]), '48px'))
slide('rows', S, head('06.', 'Tools we use') + content(rows([
    "Xcode and device logs — iPhone app and build problems.",
    "Safari Web Inspector — Looking inside the website as it runs in the iPhone app.",
    "Android Studio and Logcat — Android app, in-app browser and certificate errors.",
    "Firebase Console — Push setup and test messages.",
    "App Store Connect and Play Console — Where a submission or release is up to."], five=True)),
    ns=["If it looks like a website or backend problem, bring the web team in alongside these checks."])
slide('table', S, head('06.', 'Rolling back') + content(table(
    ['', 'iOS', 'Android'],
    [["Before it's live", "Don't release it (Manual release)", 'Halt the staged rollout, or hold it with Managed publishing'],
     ['Live, app problem', 'Ship a fixed build as a new version', 'Ship a fixed build with a new version number'],
     ['Live, website problem', 'Fix it on the website. No store release.', 'Fix it on the website. No store release.']])
    + footnote("Work out whether it's the app or the website before you start a store release."), '48px'),
    ns=["Once an update is fully live, neither store lets you roll back, so the way out is a new release with the fix."])
PEOPLE = [('Andrew Burton', 'Founder and CEO', 'andrew@shoreditchdesignstudio.com', 'andrew-burton.png'),
          ('Sean Ayeltigah', 'Design Director', 'sean@shoreditchdesignstudio.com', 'sean-ayeltigah.png'),
          ('Austin Joseph', 'Technical Project Manager', 'austin@shoreditchdesignstudio.com', 'austin-joseph.png')]
pp = ''.join(f'      <div class="contact-person"><div class="capsule"><img src="assets/{img}" alt="{E(n)}"></div>'
             f'<div class="contact-name">{E(n)}</div><div class="body-text">{E(r)}</div><div class="body-text contact-email">{E(e)}</div></div>\n'
             for n, r, e, img in PEOPLE)
slide('team', S, head('06.', 'Who to contact') + content(f'    <div class="contacts">\n{pp}    </div>\n', '40px'),
    ns=["These are the three of us at Shoreditch you can contact about the apps.",
        "I'm the first contact for day-to-day and technical questions, and Andrew and Sean are there if something needs escalating."])

# ---------------- 07 CLOSURE ----------------
S = 'Closure'
divider('07.', S, "Outstanding actions before final handover")
slide('table', S, head('07.', 'Still to do') + content(table(
    ['What', 'Who', 'By when'],
    [['Publish Picnic on both stores (in progress, Android approved)', 'Shoreditch, 1st Central', 'Before final handover'],
     ['Check the Android certificate on older versions (with DCL)', 'DCL, then 1st Central', 'Before the next Android release'],
     ['Hand over credentials and signing files', 'Shoreditch, 1st Central', 'Before final handover']]), '48px'),
    ns=["Google has approved Picnic on Android, and we expect Apple to approve it on iOS this week.",
        "The certificate fix is with DCL on the server side. Once it's live, your team checks it on older Android versions."])
slide('table', S, head('07.', 'Access and sign-off', "We expect Apple to approve Picnic on iOS this week, and we come off each account 4 weeks after that.") + content(table(
    ['We come off', 'When'],
    [['App Store Connect', '4 weeks after Picnic iOS approval'], ['Google Play Console', '4 weeks after Picnic iOS approval'],
     ['Firebase', '4 weeks after Picnic iOS approval'], ['Apple Developer', '4 weeks after Picnic iOS approval']]), '40px'),
    ns=["The 4 weeks start when Apple approves Picnic on iOS. Before then, make sure someone on your side has Admin on each of these accounts.",
        "The date support ends is still to be confirmed. Sign-off goes in the booklet once we've come off all four."])
slide('close', S, "  <h2>What's yours from here</h2>\n  <div class=\"rule\"></div>\n" + content(stack([
    "The apps — Picnic and Motivo, on iOS and Android, from one codebase.",
    "Releases — Submitting, releasing and rolling back on both stores.",
    "Push — Both Firebase projects and the Apple push key.",
    "Upkeep — The checks, upgrades and keys in chapter 05."])), theme='dark',
    ns=["The repository and CI/CD setup are yours from handover, and both Firebase projects already belong to your team.",
        "We keep access to the accounts on the last slide for 4 weeks after Apple approves Picnic on iOS, and then we come off them."])
slide('contact', 'Contact', '''  <div class="contact">
    <h1>Questions<span class="coral">??</span></h1>
    <div class="contact-grid">
      <div><span class="eyebrow">Contact</span><div class="body-text">Austin Joseph</div></div>
      <div><span class="eyebrow">Email</span><div class="body-text">austin@shoreditchdesignstudio.com</div></div>
      <div><span class="eyebrow">Web</span><div class="body-text">shoreditchdesign.com</div></div>
    </div>
  </div>''', theme='dark')

page = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>Picnic &amp; Motivo — App handover</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
<link href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@500,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="deck.css">
<style>
  /* Deck-level tweaks only. Shared styles live in deck.css (copied unchanged). */
  .agenda--compact .agenda-item{{padding-block:var(--space-2)}}
  .case .body-text{{margin-top:var(--space-2)}}
  .table--dense table.grid td,.table--dense table.grid th{{padding-block:10px}}
  .table--airy table.grid td{{padding-block:var(--space-3)}}
  .agenda-item .col-title{{font-size:19px}}
  .coral{{color:var(--coral)}}
  a.link{{color:inherit;text-decoration:underline;text-underline-offset:3px;transition:color .15s ease}}
  a.link:hover{{color:var(--coral)}}
  .metrics--ink .metric .value{{color:var(--ink)}}
  .slide[data-layout="team"] .content{{display:flex;align-items:center;padding-bottom:var(--space-6)}}
  .contacts{{width:100%;display:grid;grid-template-columns:repeat(3,1fr);gap:var(--space-5)}}
  .contact-person .capsule{{width:120px;height:169px;border-radius:169px;overflow:hidden;margin-bottom:var(--space-3)}}
  .contact-person .capsule img{{width:100%;height:100%;object-fit:cover;display:block}}
  .contact-name{{font-family:var(--display);font-weight:500;font-size:19px;letter-spacing:-.005em;line-height:1.2;margin-bottom:var(--space-1)}}
  .contact-email{{color:var(--ink)}}
</style>
</head>
<body>

<!-- Picnic & Motivo app handover for 1st Central. Built on theshoreditchway/skills/hoxton-slides.
     Edit this file only. deck.css, logo.js and deck.js are copied from the library unchanged.
     Copy source and status: OUTLINE.md. Presenter notes sit in <aside class="notes"> per slide (press N). -->

{chr(10).join(chr(10) + s for s in slides)}

<script src="logo.js"></script>
<script src="deck.js"></script>

</body>
</html>
'''
open(OUT, 'w').write(page)
print(len(slides), 'slides')
