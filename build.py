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
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


def shot(img, alt, name, line, lazy=True):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    stem = img.rsplit(".", 1)[0]
    # The jpg stays for the README on GitHub; pages pick a small webp, about half the bytes.
    src = f'srcset="img/{stem}-300.webp 300w, img/{stem}-540.webp 540w" sizes="(min-width: 840px) 260px, 45vw"'
    return (f'<figure><img src="img/{img}" {src} alt="{alt}" width="540" height="1200" {load}>'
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
                    ("faq.html", "Questions"), ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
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
SETTINGS_ALT = "Settings in Dark: Look, then Sessions with Sound, voice and touch and Breath pace, Reminders with Daily reminder and Workday, Home screen with Add the widget, and App."
SOUND_ALT = "Sound, voice and touch in Dark: calm music, soft tones and the voice guide switched on, her or him for the voice, the touch switches, and With the music off with Tanpura drone chosen."
WORKDAY_ALT = "The Workday page in Dark: Calm check ins in work hours, work hours 9:00 AM to 5:00 PM, Deep focus call each work day at 1:00 PM, and the work days Mon to Sun as check boxes."
PRIVACY_ALT = "Privacy in Dark: red ban chips No ads, No tracking, No analytics, No crash reports, No error reports, No account, No AI and No internet, then Notifications, Run at startup and Vibration with why, and Internet, location, camera, microphone, contacts and health data denied by design."

page("index.html", "Home", "The user guide for Breath Switch, nostril breathing for calm, focus and sleep on Android phones, tablets and TVs.", f"""
    <p class="lbl">User guide</p>
    <h1>Breath Switch</h1>
    <p class="lede">Breath Switch has breathing exercises for one nostril, or for both in turn. Close one side. Breathe through the other side. Use the <span class="left">left</span> for calm. Use the <span class="right">right</span> for focus.</p>
    <p class="lede">Use both in turn to find the middle. Use a slow wind down for sleep. You pay once. There are no ads and no account. The app works fully offline. It runs on phones, tablets, Android TV and Google TV.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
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
        <p><strong>New in 1.25:</strong> More apps is one row in Settings. It opens the list of our apps on its own page. Hints, next step marks and live dots pulse a few times, then rest. Ambient looks draw at 30 frames a second. The app uses less battery and stays smooth.</p>
        <p><strong>New in 1.24:</strong> Chosen options show a blue border, not a tick. Choices in Settings open in a drawer, so pages are shorter. Results show on the page, with no pop up messages. More apps lists all our apps.</p>
        <p><strong>New in 1.21:</strong> Science charts keep their height. Language names fit and do not break.</p>
        <p><strong>New in 1.18:</strong> Text sizes are simpler and easy to read.</p>
        <p><strong>New in 1.17:</strong> Titles at the top of every page are smaller and easy to read.</p>
        <p><strong>New in 1.16:</strong> Settings is tidier. About and the widget have pages of their own. Privacy, Help and About are at the end.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Follow the phone (Light by day, Dark at night), Light, Dark, or Black. Black is true black for OLED. Also Just a bubble to follow, with no planet.</dd></div>
          <div><dt>Sound, voice and touch</dt><dd>This page has calm music under the session, soft tones as the breath turns, and the voice guide. The voice is her voice (warm and a little playful) or his voice (deep and steady). A light tap shows each change. A hum rises and falls with your breath. If the music is off, you can pick a Tanpura drone, Ocean waves, Night crickets or Silence.</dd></div>
          <div><dt>Breath pace</dt><dd>A little quicker, As written, Slower or Slowest.</dd></div>
          <div><dt>Daily reminder and Workday</dt><dd>Each is off until you turn it on. Each has its times and days.</dd></div>
          <div><dt>Language</dt><dd>Pick the language of the app from the list, or Follow the phone. New in 1.15.</dd></div>
          <div><dt>Widget</dt><dd>It opens its own page. Add the widget to your home screen there.</dd></div>
          <div><dt>Privacy</dt><dd>It shows the promises as red ban chips. It shows the three permissions and why. It shows where the app keeps your practice. It links to the full privacy policy.</dd></div>
          <div><dt>Help and feedback</dt><dd>It links to this guide, the report page and the privacy policy.</dd></div>
          <div><dt>About</dt><dd>It opens its own page, last in the list. The page shows the version and the credits for the sounds, the music, the voice and the type. Your minutes, streak and settings stay on this phone.</dd></div>
        </dl>
      </div>
      {shot("sound.jpg", SOUND_ALT, "Sound, voice and touch", "Music, a voice, a hum.")}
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
    <p>Calm music, the soft tones and the voice guide each have their own switch in Settings, Sound, voice and touch. The Music and Voice chips switch them during a session. If the music is off, the sound under the session can be Silence. The voice guide stays quiet when TalkBack runs.</p>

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
