#!/usr/bin/env python3
"""Builds the guide pages in docs/ from the bodies below. Run after any edit and commit docs/. Fails on any dash.

The look is the Zanoshky Standard, the same as breathswitch.zanoski.com: docs/tokens.css is a copy of the house
tokens (never edit it here), docs/style.css the guide's own parts. Both are inlined into every page so no
stylesheet holds up the first paint. Every screenshot in docs/img is a real capture of the app."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/breath-switch-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.breathswitch&amp;referrer=utm_source%3Dgithub-guide%26utm_medium%3Dreferral%26utm_campaign%3Dbreath-switch-2026-11"
SITE = "https://breathswitch.zanoski.com"
MAIL = "support@zanoski.com"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


def shot(img, alt, name, line, lazy=True, h=1200):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    stem = img.rsplit(".", 1)[0]
    # The jpg stays for the README on GitHub; pages pick a small webp, about half the bytes.
    src = f'srcset="img/{stem}-300.webp 300w, img/{stem}-540.webp 540w" sizes="(min-width: 840px) 260px, 45vw"'
    return (f'<figure><img src="img/{img}" {src} alt="{alt}" width="540" height="{h}" {load}>'
            f'<figcaption>{name}<span>{line}</span></figcaption></figure>')


def tv(img, alt, name, line):
    stem = img.rsplit(".", 1)[0]
    src = f'srcset="img/{stem}-480.webp 480w, img/{stem}-960.webp 960w" sizes="(min-width: 1140px) 540px, (min-width: 640px) 48vw, 100vw"'
    return (f'<li><figure class="tv"><img src="img/{img}" {src} alt="{alt}" width="960" height="540" loading="lazy" decoding="async">'
            f'<figcaption>{name}<span>{line}</span></figcaption></figure></li>')


def page(name, title, desc, body):
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "User guide"), ("research.html", "Research"), ("changelog.html", "What's new"),
                    ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Breath Switch user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{title} · Breath Switch user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/jetbrains-mono-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>Breath Switch</span></a>
    <nav aria-label="Guide pages">{nav}<a class="key" href="{PLAY}">Get the app</a></nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>Breath Switch by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <p class="lic">We share the guide text and images under CC BY 4.0. The Breath Switch app is proprietary.</p>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    print(name)


HOME_ALT = "Breath Switch Home in Dark: Good evening, How do you want to feel?, the planet of light with its teal left half lit, LEFT BREATHE and RIGHT CLOSED, the 2, 5 and 10 min lengths, and the Calm, Focus, Balance and Sleep tiles, with Home, Sessions, Science and Settings in the bar."
SESSION_ALT = "A Moon Breath session in Dark: the planet with its amber right half lit, LEFT CLOSED and RIGHT BREATHE, the Music, Voice, Vibrate and Bubble chips, the count ring at 1 beside Breathe out, Switch. Close the left. Breathe out through the right., and the back a breath, pause and finish keys."
SESSIONS_ALT = "Sessions in Dark, grouped by Calm, Focus and Balance: Left Side Calm, Moon Breath, Right Side Wake Up, Sun Breath, Focus Reset, Alternate Nostril and Alternate With Pause, each with its length and counts, and On the home tile under the tile sessions."
TECH_ALT = "The Left Side Calm page in Dark: Slow, even breaths in and out through the left side only, In 5 and Out 5, the planet, the Length picker with 2, 5, 10 and 15 min, and a Start key."
DONE_ALT = "The done screen in Dark: Session complete, Well done., Every slow breath counts. Notice how you feel right now., 1 minute today, then the card A little ritual, Shall I remind you tomorrow? with Morning, Midday and Evening."
SCIENCE_ALT = "The science in Light, page 1 of 7: The nasal cycle, Your nose takes turns, with crossing teal and amber waves over a day."
ONB_ALT = "Step 2 of 3 in Light: the planet with LEFT OPEN and RIGHT CLOSED, Press one side shut with your thumb, and the note Like a mirror. The picture faces you, so its left is your left."
SETTINGS_ALT = "Settings in Light: Look with Follow the phone, Language with English, then Sessions with How it works (A moving picture), Sound (Music), Voice (Her voice), Touch (Taps) and Breath pace (As written). Each row has a name and one short line."
WORKDAY_ALT = "The Workday page in Dark: Calm check ins in work hours, work hours 9:00 AM to 5:00 PM, Deep focus call each work day at 1:00 PM, and the work days Mon to Sun as check boxes."
PRIVACY_ALT = "Privacy in Dark: red ban chips No ads, No tracking, No analytics, No crash reports, No error reports, No account, No AI and No internet, then Notifications, Run at startup and Vibration with why, and Internet, location, camera, microphone, contacts and health data denied by design."

page("index.html", "Home", "The user guide for Breath Switch, nostril breathing for calm, focus and sleep on Android phones, tablets and TVs.", f"""
    <p class="lbl">User guide</p>
    <h1>Breath Switch</h1>
    <p class="lede">Breath Switch has breathing exercises for one nostril, or for both in turn. Close one side. Breathe through the other side. Use the <span class="left">left</span> for calm. Use the <span class="right">right</span> for focus.</p>
    <p class="lede">Use both in turn to find the middle. Use a slow wind down for sleep. You pay once. There are no ads and no account. The app works fully offline. It runs on phones, tablets, Android TV and Google TV.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="cookbook.html">Cookbook</a>
      <a class="key tonal" href="runbook.html">Runbook</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <ul class="shots">
      <li>{shot("home.jpg", HOME_ALT, "Home", "How do you want to feel?", lazy=False)}</li>
      <li>{shot("session.jpg", SESSION_ALT, "A session", "Which side to close, every breath.")}</li>
      <li>{shot("sessions.jpg", SESSIONS_ALT, "Sessions", "Eight, from 2 to 15 minutes.")}</li>
      <li>{shot("settings.jpg", SETTINGS_ALT, "Settings", "The last item in the bar.")}</li>
    </ul>
    <ul class="tvshots">
      {tv("tv-home.jpg", "Breath Switch Home on a TV with the side rail on the left: A quiet night, minutes today and days in a row, the planet, the Length row with 5 min chosen and the Calm tile in focus.", "On a TV", "Calm is in focus: press OK.")}
      {tv("tv-session.jpg", "A Left Side Calm session on a TV: the planet on the left with its teal half lit, Breathe in with the count ring at 4, the pause key in focus and the hint OK pauses, Back ends the session.", "A session on a TV", "OK pauses, Back ends.")}
    </ul>
""")

page("guide.html", "Guide", "How to use Breath Switch: the moods, the sessions, the planet of light, Science, Settings, the widget, reminders and Android TV.", f"""
    <p class="lbl">Guide</p>
    <h1>How Breath Switch works</h1>
    <p class="lede">This guide is for Breath Switch 1.32. The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> helps when something goes wrong.</p>

    <div class="with-shot">
      <div class="doc">
        <h2>Close one side</h2>
        <p>The first time, three short steps show you how.</p>
        <ol>
          <li>Sit up and lift your right hand. If that hand is busy, use the other hand.</li>
          <li>Press one side of your nose shut with your thumb. Press softly. Press only enough to close it.</li>
          <li>Breathe slowly through the open side. Do not force the air.</li>
        </ol>
        <p>The picture is like a mirror. It faces you, so its left is your left and its right is your right. <span class="left">Teal is always left</span> and <span class="right">amber is always right</span>, in every look. To see the steps again, open More (the three dots at the top). Then pick How to close one side.</p>
      </div>
      {shot("onboarding.jpg", ONB_ALT, "How to close one side", "Three short steps, the first time.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Home</h2>
        <p>Home asks how you want to feel. Pick a length: 2, 5 or 10 minutes. Then tap a tile. The session starts.</p>
        <dl class="rows plate">
          <div><dt>Calm</dt><dd>Close right, breathe left.</dd></div>
          <div><dt>Focus</dt><dd>Close left, breathe right.</dd></div>
          <div><dt>Balance</dt><dd>Switch sides each breath.</dd></div>
          <div><dt>Sleep</dt><dd>Close right, breathe left as it dims.</dd></div>
        </dl>
        <p style="margin-top:16px">Above the tiles, Home shows your minutes today and the days in a row.</p>

        <h2>Four sections in the bar</h2>
        <p>The bar at the foot of the screen has Home, Sessions, Science and Settings. Tap one to go there. To go back to the top of a section, tap the section that you are on. The three dots at the top right open More. More has How to close one side and Add the widget.</p>
      </div>
      {shot("home.jpg", HOME_ALT, "Home", "A length, then a mood.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>A session</h2>
        <p>The planet of light shows what to do. The open half lights up. Air spirals into it as you breathe in. Air spirals out of it as you breathe out. The closed half goes dark.</p>
        <p>Next to the planet, LEFT and RIGHT each have a chip: BREATHE, HOLD, OPEN or CLOSED. The words always say the action, for example Close the right. Breathe in through the left. The count ring shows the seconds.</p>
        <dl class="rows plate">
          <div><dt>Pause and play</dt><dd>This is the big round key in the middle. When you pause the session, the planet keeps turning softly. The count waits where you stopped.</dd></div>
          <div><dt>Back a breath</dt><dd>This key is on the left.</dd></div>
          <div><dt>Finish now</dt><dd>This tick is on the right.</dd></div>
          <div><dt>The chips</dt><dd>The chips are under the name of the session: Music, Voice, Vibrate and Bubble. Each is one tap away, also during a session. Bubble replaces the planet with a simple bubble. The bubble grows and shrinks with your breath.</dd></div>
        </dl>
        <p style="margin-top:16px">The screen stays on while a session runs. At the end, rest your hand. Then breathe through both sides.</p>
      </div>
      {shot("session.jpg", SESSION_ALT, "A session", "The open side glows.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Sessions</h2>
        <p>There are eight guided sessions, grouped by mood, from 2 to 15 minutes. At the written pace, each session runs at 5 to 6 breaths a minute. Research on breathing uses this slow rate. The pauses are short. Only one session uses them. You do not hold the breath after the breath out.</p>
        <dl class="rows plate">
          <div><dt>Calm</dt><dd>Left Side Calm and Moon Breath.</dd></div>
          <div><dt>Focus</dt><dd>Right Side Wake Up, Sun Breath and Focus Reset.</dd></div>
          <div><dt>Balance</dt><dd>Alternate Nostril and Alternate With Pause.</dd></div>
          <div><dt>Sleep</dt><dd>Sleep Wind Down, with a long breath out.</dd></div>
        </dl>
        <p style="margin-top:16px">Tap a session to open its page. The page has these parts: the pattern, the counts, a length from 2 to 15 minutes and Start. It also has the steps, a Go gently note, what studies found and the references. Use on the Calm tile (or Focus, Balance, Sleep) puts the session on its Home tile.</p>
      </div>
      {shot("technique.jpg", TECH_ALT, "A session page", "Pattern, length and Start.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Well done</h2>
        <p>At the end, you see your minutes today and the days in a row. Tap Back home or Breathe again. On a phone, Breath Switch can ask once: Shall I remind you tomorrow? Pick a time. Then tap Yes, remind me, or Not now. After two times of Not now, it does not ask again.</p>

        <h2>Science</h2>
        <p>Science has seven short pages. Each page has a chart and the paper behind it. The pages cover the nasal cycle, six breaths a minute, blood pressure, one session, left and right, and the honest limits. To turn the pages, use Previous and Next, or swipe. Most studies of nostril breathing are small. Results vary from person to person.</p>
      </div>
      {shot("done.jpg", DONE_ALT, "Well done", "And a gentle reminder, if you like.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>The widget</h2>
        <p>Start Calm or Focus from your home screen with one tap. Make the widget wider for Balance and Sleep. The widget starts the session of the Home tile at the Home length. Add it from Settings, Widget, or from More.</p>

        <h2>Updates</h2>
        <p>When Google Play has finished the download of a new version, a banner says <strong>Update ready</strong>. Tap <strong>Restart</strong> to use the new version.</p>

        <h2>Reminders</h2>
        <p>Every reminder is off until you turn it on. The daily reminder is one gentle note a day at your time. It sends no note on days when you already breathed with Breath Switch. </p>
        <p>Workday adds two calm check ins at easy moments in your work hours. It sends none right after a session. Workday also adds a call to deep focus at your time, only on the days you pick. On Android 13 and newer, Android asks for notifications when you turn on a reminder.</p>
      </div>
      {shot("workday.jpg", WORKDAY_ALT, "Workday", "Check ins and a focus call.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar. It has cards of rows. Each row shows what you set now. A row opens its own small page. Choices open in a drawer, so pages are short. Back takes you to the hub. Privacy, Help and feedback and About are at the end.</p>
        <p><strong>New in 1.32:</strong> A new light look: clear blue and white, easier to read, and Done is blue everywhere. Pages in Settings ask a short question. Tap it to read the answer. Simple switches stand below. Choices open in a drawer, and you pick your look from pictures. How it works is a page with a moving picture of the breath and the pulse. Help has Self check and Share debug bundle. Sound, Voice and Touch are three pages. Each row has a name and one short line. The sessions follow the app language at once. Workday check ins come only in your work hours, and a short work day gets its one check in. When a session makes a sound, it asks other apps to step back, and it gives the sound back at the end.</p>
        <p><strong>New in 1.26:</strong> Icons and marks stay readable in dark mode on every phone, also when the phone forces dark mode on apps.</p>
        <p><strong>New in 1.25:</strong> More apps is one row in Settings. It opens the list of our apps on its own page. Hints, next step marks and live dots pulse a few times, then rest. Ambient looks draw at 30 frames a second. The app uses less battery and stays smooth.</p>
        <p><strong>New in 1.24:</strong> Chosen options show a blue border, not a tick. Choices in Settings open in a drawer, so pages are shorter. Results show on the page, with no pop up messages. More apps lists all our apps.</p>
        <p><strong>New in 1.21:</strong> Science charts keep their height. Language names fit and do not break.</p>
        <p><strong>New in 1.18:</strong> Text sizes are simpler and easy to read.</p>
        <p><strong>New in 1.17:</strong> Titles at the top of every page are smaller and easy to read.</p>
        <p><strong>New in 1.16:</strong> Settings is tidier. About and the widget have pages of their own. Privacy, Help and About are at the end.</p>
        <p>The hub has these groups. <strong>Look</strong> has Look and Language. <strong>Sessions</strong> has How it works, Sound, Voice, Touch, Breath pace and Picture to follow. <strong>Reminders</strong> has Daily reminder and Workday. <strong>Home screen</strong> has Widget. Then come <strong>Privacy</strong>, <strong>Help</strong> (Help and More apps) and <strong>About</strong>. A TV does not show Reminders, Home screen or More apps.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Follow the phone (Light by day, Dark at night), Light, Dark, or Black. Black is true black for OLED. Also Just a bubble to follow, with no planet.</dd></div>
          <div><dt>How it works</dt><dd>A moving picture shows the breath and the pulse. Tap a question to read how the app works.</dd></div>
          <div><dt>Sound</dt><dd>Calm music and soft tones. If the music is off, you can pick a Tanpura drone, Ocean waves, Night crickets or Silence.</dd></div>
          <div><dt>Voice</dt><dd>Voice guide switch, and whose voice: her voice (warm and a little playful) or his voice (deep and steady).</dd></div>
          <div><dt>Touch</dt><dd>Light tap shows each change. Breath hum rises and falls with your breath. A TV does not show it.</dd></div>
          <div><dt>Picture to follow</dt><dd>The planet, or just a bubble that grows and shrinks with the breath.</dd></div>
          <div><dt>Breath pace</dt><dd>A little quicker, As written, Slower or Slowest.</dd></div>
          <div><dt>Daily reminder and Workday</dt><dd>Each is off until you turn it on. Each has its times and days.</dd></div>
          <div><dt>Language</dt><dd>It opens its own page. Pick the language of the app from the list, or tap Follow the phone. The app has 23 language entries. If the phone uses a language that the app does not have, the page says so and shows another language. On Android 13 and newer, the same choice is in the phone's Settings, Apps, Breath Switch, Language. New in 1.15.</dd></div>
          <div><dt>Widget</dt><dd>It opens its own page. Add the widget to your home screen there.</dd></div>
          <div><dt>Privacy</dt><dd>It shows the promises as red ban chips. It shows the three permissions and why. It shows where the app keeps your practice. It links to the full privacy policy.</dd></div>
          <div><dt>More apps</dt><dd>It lists the other apps by Zanoshky. It opens on its own page, in the Help group. It is not on a TV.</dd></div>
          <div><dt>Help</dt><dd>Self check looks at what the app needs, such as notifications for the reminder. It links to this guide, the report page and the privacy policy. Share debug bundle makes one text file with the app version, the phone model, which settings are on or off and the last events. It holds no names, titles or typed text. The app sends nothing by itself: the share sheet opens and the file goes where you share it.</dd></div>
          <div><dt>About</dt><dd>It opens its own page, last in the list. The page shows the version and the credits for the sounds, the music, the voice and the type. Your minutes, streak and settings stay on this phone.</dd></div>
        </dl>
      </div>
      {shot("settings.jpg", SETTINGS_ALT, "Settings", "A name and one short line.", h=1170)}
    </div>

    <div class="doc">
      <h2>On Android TV and Google TV</h2>
      <p>Breath Switch also runs on Android TV and Google TV. Pick a session with the remote. Pause with OK. End with Back. Scan links with your phone.</p>
      <dl class="rows plate">
        <div><dt>The side rail</dt><dd>Home, Sessions, Science and Settings are in a rail on the left, not in the bar.</dd></div>
        <div><dt>Calm in focus</dt><dd>Home opens on the tile of your last mood. At first this is Calm, so OK starts it. A blue ring shows where you are.</dd></div>
        <div><dt>A session on the remote</dt><dd>OK pauses and plays. Back ends the session. The play and pause keys of the remote also work.</dd></div>
        <div><dt>Open on your phone</dt><dd>A TV has no browser. Because of this, links (this guide, the report page, the privacy policy) open a QR code in a sheet from the right. Point the camera of your phone at the code to open the page there.</dd></div>
        <div><dt>Not on a TV</dt><dd>These are not on a TV: Vibration, reminders, Workday, the widget and More. A TV starts on Dark. On a TV, Follow the phone reads Follow the TV.</dd></div>
      </dl>
    </div>
    <ul class="tvshots">
      {tv("tv-home.jpg", "Breath Switch Home on a TV with the side rail on the left: A quiet night, minutes today and days in a row, the planet, the Length row with 5 min chosen and the Calm tile in focus.", "Home on a TV", "Calm is in focus.")}
      {tv("tv-session.jpg", "A Left Side Calm session on a TV: the planet on the left with its teal half lit, Breathe in with the count ring at 4, the pause key in focus and the hint OK pauses, Back ends the session.", "A session", "OK pauses, Back ends.")}
      {tv("tv-sessions.jpg", "Sessions on a TV in two columns of Calm, Focus, Balance and Sleep plates, with Left Side Calm in focus and the home tile sessions marked.", "Sessions", "Pick one with the remote.")}
      {tv("tv-settings.jpg", "Settings on a TV: Look in focus, Sound and voice, Breath pace, About, Privacy, and Help and feedback.", "Settings", "No reminders or touch on a TV.")}
    </ul>

    <div class="with-shot">
      <div class="doc">
        <h2>Privacy</h2>
        <p>There are no ads, no tracking, no analytics, no crash reports, no account, no AI and no internet. Breath Switch does not ask for internet access, so Android does not let it reach the network.</p>
        <p>It asks for three permissions:</p>
        <ul>
          <li>Notifications: the app uses them only for the reminders that you turn on.</li>
          <li>Run at startup: the app uses it to set your reminders again after a restart.</li>
          <li>Vibration: the app uses it for the tap and the hum.</li>
        </ul>
        <p>The app keeps your choices, today's minutes and your streak in its own storage on your phone. See the <a href="{SITE}/privacy">privacy policy</a>.</p>

        <h2>Accessibility</h2>
        <p>TalkBack says every part of the breath with its action, for example Close the right. Breathe in through the left. The voice guide stays quiet when TalkBack runs. Every choice is a real switch, check box or radio button.</p>
        <p>Touch targets are at least 48 dp. Words keep a 7 to 1 contrast. Text grows with your phone's font size. If Android's animations are off, the moving parts stay still.</p>

        <h2>Breathe safely</h2>
        <p>Breathe gently. Do not force air through a blocked nose. If you feel dizzy or light headed, stop and breathe normally. If you have high blood pressure or a heart condition, skip the right side sessions and the pauses. Do the same if you are pregnant.</p>
        <p>Do not practise while you drive or in water. Breath Switch is a relaxation and wellbeing app. It is not a medical device. It does not diagnose, treat, cure, or prevent any medical condition.</p>
      </div>
      {shot("privacy.jpg", PRIVACY_ALT, "Privacy", "Every promise and permission.")}
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about Breath Switch, and what to try when something does not work.", f"""
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>My nose is blocked</h2>
    <p>Do not force air through a blocked side. Breathe slowly through both sides. The slow pace is the main purpose.</p>

    <h2>Which side do I close?</h2>
    <p>The picture is a mirror. Its left is your left. <span class="left">Teal is always left</span> and <span class="right">amber is always right</span>. The words always say it, for example Close the right. Breathe in through the left.</p>

    <h2>I hear no sound</h2>
    <p>Calm music, the soft tones and the voice guide each have their own switch in Settings, Sound and Voice. The Music and Voice chips switch them during a session. If the music is off, the sound under the session can be Silence. The voice guide stays quiet when TalkBack runs.</p>

    <h2>It feels too fast</h2>
    <p>Pick Slower or Slowest in Settings, Breath pace. If you feel dizzy or short of breath, stop and breathe normally.</p>

    <h2>The screen turns off</h2>
    <p>Breath Switch keeps the screen on while a session runs. When you pause or finish, the phone can turn the screen off as usual.</p>

    <h2>My reminder does not come</h2>
    <p>Reminders are off until you turn them on. If the notifications of Android for Breath Switch are off, the switch stays off and Settings says so. In that case, turn on the notifications in the settings of your phone. There is no reminder on days when you already breathed with Breath Switch. A reminder can come a few minutes after your time. Breath Switch sets the reminder again after a restart or an update.</p>

    <h2>What is the bubble?</h2>
    <p>This is a simpler picture to follow. One bubble grows and shrinks with your breath, in place of the planet. Tap Bubble in a session, or turn on Just a bubble to follow in Settings, Look. It needs no permission.</p>

    <h2>Can I change the app's language?</h2>
    <p>Yes. Open Settings, Language. Pick the language, or choose Follow the phone. The same choice is in Settings, Apps, Breath Switch, Language on the phone.</p>
    <h2>How do I add the widget?</h2>
    <p>Open Settings, Widget, Add the widget, or More, Add the widget. You can also touch and hold your home screen. Then pick Widgets, then Breath Switch.</p>

    <h2>Does it need the internet?</h2>
    <p>No. It works anywhere, fully offline. It cannot connect at all.</p>

    <h2>Will my streak move to a new phone?</h2>
    <p>Only through the backup of Android, if you use it. Then Android can copy your settings to your own Google account. We do not see that copy.</p>

    <h2>Where are reminders on my TV?</h2>
    <p>They are not there, on purpose. Vibration, Workday and the widget are also not there. On a TV, OK pauses a session and Back ends it.</p>

    <h2>On a TV, how do I open a link?</h2>
    <p>A TV has no browser. Because of this, a link opens a QR code. Point the camera of your phone at the code to open the page on your phone.</p>

    <h2>Is it a medical app?</h2>
    <p>No. Breath Switch is a relaxation and wellbeing app. It is not a medical device. It does not diagnose, treat, cure, or prevent any medical condition. It is not a treatment for anxiety disorders, sleep problems or high blood pressure. If you have a health condition, talk to your doctor before you start a breathing practice.</p>
    </div>
""")

page("cookbook.html", "Cookbook", "Short recipes for Breath Switch 1.32: start a session, pick a voice, set a reminder, add the widget, change the look and the language. A few taps each.", f"""
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Cookbook</h1>
    <p class="lede">Each recipe takes a few taps. The names of the keys are the names in the English app. This page is for Breath Switch 1.32.</p>
    <h2>Start a session</h2>
    <ol>
      <li>Open <b>Home</b>.</li>
      <li>Pick a length: <b>2 min</b>, <b>5 min</b> or <b>10 min</b>.</li>
      <li>Tap a tile: <b>Calm</b>, <b>Focus</b>, <b>Balance</b> or <b>Sleep</b>.</li>
      <li>Follow the words on the screen. They say which side to close.</li>
    </ol>
    <h2>See the three steps of how to close one side again</h2>
    <ol>
      <li>Tap the three dots at the top right. They open <b>More</b>.</li>
      <li>Tap <b>How to close one side</b>.</li>
    </ol>
    <h2>Pick one of the eight sessions</h2>
    <ol>
      <li>Open <b>Sessions</b> in the bar.</li>
      <li>Tap a session, such as <b>Moon Breath</b>.</li>
      <li>Pick a length: 2, 5, 10 or 15 min. Tap <b>Start</b>.</li>
    </ol>
    <h2>Put a session on a Home tile</h2>
    <ol>
      <li>Open <b>Sessions</b>. Tap a session.</li>
      <li>Tap the key that starts with <b>Use on the</b>, for example <b>Use on the Calm tile</b>.</li>
      <li>The session now shows <b>On the home tile</b>. The widget starts it too.</li>
    </ol>
    <h2>Pause, go back a breath or finish</h2>
    <ol>
      <li>In a session, tap the big round key in the middle to pause or play.</li>
      <li>Tap <b>Back a breath</b> on the left to go back one breath.</li>
      <li>Tap <b>Finish now</b> on the right to end the session.</li>
    </ol>
    <h2>Use a simple bubble</h2>
    <ol>
      <li>In a session, tap the <b>Bubble</b> chip. A bubble grows and shrinks with your breath.</li>
      <li>To use the bubble always, open <b>Settings</b>, then <b>Look</b>. Turn on <b>Just a bubble to follow, no planet</b>.</li>
    </ol>
    <h2>Turn the voice, the music or the tones on or off</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Sessions</b>, tap <b>Sound</b>.</li>
      <li>Use the switches <b>Calm music</b> and <b>Soft tones</b>. For the voice, tap <b>Voice</b>, then the switch <b>Voice guide</b>.</li>
      <li>In a session, the chips <b>Music</b> and <b>Voice</b> do the same.</li>
    </ol>
    <h2>Pick her voice or his voice</h2>
    <ol>
      <li>Open <b>Settings</b>, then <b>Voice</b>.</li>
      <li>Tap <b>Whose voice</b>.</li>
      <li>Pick <b>Her, warm and a little playful</b> or <b>Him, deep and steady</b>.</li>
    </ol>
    <h2>Pick a sound for when the music is off</h2>
    <ol>
      <li>Open <b>Settings</b>, then <b>Sound</b>.</li>
      <li>Tap <b>With the music off</b>.</li>
      <li>Pick <b>Tanpura drone</b>, <b>Ocean waves</b>, <b>Night crickets</b> or <b>Silence</b>.</li>
    </ol>
    <h2>Slow the breath down</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Sessions</b>, tap <b>Breath pace</b>.</li>
      <li>Pick <b>A little quicker</b>, <b>As written</b>, <b>Slower</b> or <b>Slowest</b>.</li>
    </ol>
    <h2>Set a daily reminder</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Reminders</b>, tap <b>Daily reminder</b>.</li>
      <li>Turn on <b>Remind me each day</b>. Android may ask to allow notifications.</li>
      <li>Tap the time key, the one that starts with <b>At</b>, to change the time.</li>
    </ol>
    <h2>Set the Workday check ins</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Reminders</b>, tap <b>Workday</b>.</li>
      <li>Turn on <b>Calm check ins</b>. Turn on <b>Deep focus call</b> if you want it.</li>
      <li>Tap the work hours key to set your day. Tick your work days, <b>Mon</b> to <b>Sun</b>.</li>
    </ol>
    <h2>Add the widget</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Home screen</b>, tap <b>Widget</b>. Tap <b>Add the widget</b>.</li>
      <li>Or tap the three dots at the top right, then <b>Add the widget</b>.</li>
      <li>If your launcher does not add it, touch and hold your home screen. Pick <b>Widgets</b>, then <b>Breath Switch</b>.</li>
    </ol>
    <h2>Make the app darker</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Look</b>, tap <b>Look</b>.</li>
      <li>Tap <b>Dark</b> or <b>Black</b>. Tap <b>Follow the phone</b> to follow your phone.</li>
    </ol>
    <h2>Change the language</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Look</b>, tap <b>Language</b>.</li>
      <li>Tap a language. Or tap <b>Follow the phone</b>.</li>
    </ol>
    <h2>Read the research</h2>
    <ol>
      <li>Open <b>Science</b> in the bar.</li>
      <li>Use <b>Next</b> and <b>Previous</b>, or swipe, to go through the seven pages.</li>
      <li>For one session, open it under <b>Sessions</b>. Its page has <b>What studies found</b> and <b>References</b>.</li>
    </ol>
    <h2>Report a bug or ask for a feature</h2>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Help</b>, tap <b>Help</b>.</li>
      <li>Tap <b>Report a bug or ask for a feature</b>. The page opens in your browser.</li>
    </ol>
    <h2>Use it on an Android TV</h2>
    <ol>
      <li>Pick a session with the remote. Press OK to start.</li>
      <li>Press OK to pause. Press Back to end the session.</li>
      <li>For a link, such as <b>User guide</b>, scan the QR code with your phone.</li>
    </ol>
    </div>
""")

page("runbook.html", "Runbook", "Breath Switch problems and fixes: no sound, a reminder that does not come, a widget that is missing, language, dark mode and Android TV. Symptom, why and the taps.", f"""
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>Runbook</h1>
    <p class="lede">Something does not work? Find the symptom. Read why it happens. Follow the taps. This page is for Breath Switch 1.32.</p>

    <h2 id="nosound">I hear no sound</h2>
    <p><b>Why:</b> Calm music, soft tones and the voice guide each have their own switch. Or the phone volume is low.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Sessions</b>, tap <b>Sound</b>.</li>
      <li>Turn on <b>Calm music</b> or <b>Soft tones</b>. For the voice, open <b>Voice</b> and turn on <b>Voice guide</b>.</li>
      <li>If the music is off, check <b>With the music off</b>. <b>Silence</b> plays nothing.</li>
      <li>Raise the volume of the phone.</li>
    </ol>

    <h2 id="novoice">The voice does not speak</h2>
    <p><b>Why:</b> The voice guide stays quiet while TalkBack runs, so two voices never talk over each other. Or the voice switch is off.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>In a session, check that the <b>Voice</b> chip is on.</li>
      <li>Or open <b>Settings</b>, then <b>Voice</b>. Turn on <b>Voice guide</b>.</li>
      <li>If TalkBack is on, TalkBack reads each part of the breath instead.</li>
    </ol>

    <h2 id="remind">My reminder does not come</h2>
    <p><b>Why:</b> A reminder is off until you turn it on. Android may have notifications off for Breath Switch. Then the switch stays off and Settings says <b>Notifications are off for Breath Switch</b>. There is no reminder on days when you already breathed with Breath Switch. A reminder can come a few minutes after its time.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Reminders</b>, tap <b>Daily reminder</b>. Turn on <b>Remind me each day</b>.</li>
      <li>If Android notifications for Breath Switch are off, turn them on in the settings of your phone. Then turn the switch on again.</li>
      <li>For the Workday check ins, open <b>Workday</b>. Check the work hours and the work days.</li>
    </ol>
    <p>Breath Switch sets the reminder again after a restart or an update.</p>

    <h2 id="side">I do not know which side to close</h2>
    <p><b>Why:</b> The picture is like a mirror. Its left is your left.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Read the words on the screen. They say it, for example <b>Close the right. Breathe in through the left.</b></li>
      <li>Teal is always left. Amber is always right.</li>
      <li>To see the steps again, tap the three dots at the top right. Tap <b>How to close one side</b>.</li>
    </ol>

    <h2 id="fast">It feels too fast, or I feel dizzy</h2>
    <p><b>Why:</b> Each session is written at a slow, easy pace. It can still feel quick.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Stop and breathe normally. Do not force the breath. If your nose is blocked, breathe through both sides.</li>
      <li>Open <b>Settings</b>. Under <b>Sessions</b>, tap <b>Breath pace</b>. Pick <b>Slower</b> or <b>Slowest</b>.</li>
    </ol>

    <h2 id="widget">The widget does not add</h2>
    <p><b>Why:</b> Some launchers do not let an app add a widget by itself.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Open <b>Settings</b>, then <b>Widget</b>. Tap <b>Add the widget</b>.</li>
      <li>If nothing happens, touch and hold your home screen. Pick <b>Widgets</b>, then <b>Breath Switch</b>.</li>
      <li>Make the widget wider to get Balance and Sleep. The widget starts the session of the Home tile at the Home length.</li>
    </ol>

    <h2 id="lang">The app shows the wrong language</h2>
    <p><b>Why:</b> The app follows the phone until you pick a language. If the phone uses a language that the app does not have, the app shows another language.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Open <b>Settings</b>. Under <b>Look</b>, tap <b>Language</b>.</li>
      <li>Tap the language that you want. Tap <b>Follow the phone</b> to follow the phone again.</li>
    </ol>

    <h2 id="dark">Icons are hard to see in dark mode</h2>
    <p><b>Why:</b> Versions before 1.26 could lose icons and marks when the phone forced dark mode on apps.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Update Breath Switch in Google Play to 1.26 or newer.</li>
      <li>You can also pick the look yourself: <b>Settings</b>, <b>Look</b>, then <b>Light</b>, <b>Dark</b> or <b>Black</b>.</li>
    </ol>

    <h2 id="a16">The app closed at the start on Android 16</h2>
    <p><b>Why:</b> Versions before 1.20 crashed at the start on some Android 16 phones. The crash was rare.</p>
    <p><b>Fix:</b> Update Breath Switch in Google Play to 1.20 or newer.</p>

    <h2 id="update">The app says Update ready</h2>
    <p><b>Why:</b> Google Play finished the download of a new version.</p>
    <p><b>Fix:</b> Tap <b>Restart</b>. The new version opens.</p>

    <h2 id="newphone">My minutes and streak are gone on a new phone</h2>
    <p><b>Why:</b> Breath Switch keeps your minutes, your streak and your settings on the phone. It has no account. If Android backup is on, Android may copy them to your own Google account. We never see that copy.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>If you use Android backup, set up the new phone from that backup with the same Google account.</li>
      <li>Install Breath Switch from Google Play with the account that paid. You pay once. There is nothing to restore in the app.</li>
    </ol>

    <h2 id="refund">I want a refund</h2>
    <p>Google Play took the payment, so Google Play handles the refund. Open your Google Play order history. Find Breath Switch. Ask for the refund there. If Google Play cannot help, write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>

    <h2 id="tv">On a TV I miss reminders, the widget or a link</h2>
    <p><b>Why:</b> A TV has no reminders, no Workday, no vibration, no widget and no browser. This is on purpose.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Use the remote: OK pauses a session. Back ends it.</li>
      <li>For a link, such as the user guide, scan the QR code with your phone.</li>
      <li>Use reminders and the widget on your phone.</li>
    </ol>

    <h2 id="wrong">A session or a science page looks wrong</h2>
    <p><b>Why:</b> A bug, or an old version. Versions before 1.21 could squeeze the charts on the Science pages and break a language name.</p>
    <p><b>Fix:</b></p>
    <ol>
      <li>Update Breath Switch in Google Play.</li>
      <li>If it still looks wrong, open <b>Settings</b>, then <b>Help</b>. Tap <b>Report a bug or idea</b>. Tell us the screen and your phone.</li>
    </ol>
    </div>
""")

page("report.html", "Report a bug", "How to report a Breath Switch bug or ask for a feature on GitHub.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Did you find something broken, or do you have an idea? Tell us on GitHub. You only need a free GitHub account.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Something does not work, sounds wrong, or crashes.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Ask for a session, a sound or any other thing that you want Breath Switch to do.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    </div>
    <div class="doc">
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Read the <a href="faq.html">questions and fixes</a> page.</li>
      <li>Write one problem in each report. Then we fix it faster.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Settings, About, or Android settings, Apps, Breath Switch.</dd></div>
      <div><dt>Device and Android version</dt><dd>Android settings, About phone (on a TV, Settings, System, About).</dd></div>
      <div><dt>Which screen</dt><dd>Home, a session by name, Sessions, Science, the done screen, Settings, the widget, a reminder, or the TV rail and remote.</dd></div>
      <div><dt>Steps</dt><dd>Write what you did, one step on each line. Then we can do the same.</dd></div>
      <div><dt>Expected and actual</dt><dd>Write what you expected, and what happened.</dd></div>
      <div><dt>A picture or a recording</dt><dd>Add a screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover anything private.</p>

    <h2>Other ways</h2>
    <p>If you do not want to use GitHub, write to <span class="mail">{MAIL}</span> (<a href="mailto:{MAIL}">write an email</a>).</p>
    </div>
""")
