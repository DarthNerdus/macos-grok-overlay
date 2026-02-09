# Python libraries
import os
from urllib.parse import urlparse

# Apple libraries
import objc
from AppKit import *
from WebKit import *

# Local libraries
from .constants import (
    APP_TITLE,
    FRAME_SAVE_NAME,
    WEBSITE,
)


# The main delegate for running the app.
class AppDelegate(NSObject):
    # The main application setup.
    def applicationDidFinishLaunching_(self, notification):
        NSApp.setActivationPolicy_(NSApplicationActivationPolicyRegular)
        self.setupMainMenu()
        # Create a standard titled, closable, miniaturizable, resizable window
        self.window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
            NSMakeRect(500, 200, 550, 580),
            NSTitledWindowMask | NSClosableWindowMask | NSMiniaturizableWindowMask | NSResizableWindowMask,
            NSBackingStoreBuffered,
            False
        )
        self.window.setTitle_(APP_TITLE)
        self.window.setFrameAutosaveName_(FRAME_SAVE_NAME)
        # Set up WebKit view filling the content area
        content_view = self.window.contentView()
        self.webview = WKWebView.alloc().initWithFrame_(content_view.bounds())
        self.webview.setAutoresizingMask_(NSViewWidthSizable | NSViewHeightSizable)
        content_view.addSubview_(self.webview)
        url = NSURL.URLWithString_(WEBSITE)
        request = NSURLRequest.requestWithURL_(url)
        self.webview.loadRequest_(request)
        self.webview.setNavigationDelegate_(self)
        self.window.setDelegate_(self)
        self.showWindow_(None)

    @objc.python_method
    def setupMainMenu(self):
        mainMenu = NSMenu.alloc().init()
        # App menu
        appMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(appMenuItem)
        appMenu = NSMenu.alloc().init()
        appMenuItem.setSubmenu_(appMenu)
        appMenu.addItemWithTitle_action_keyEquivalent_(f"About {APP_TITLE}", "orderFrontStandardAboutPanel:", "")
        appMenu.addItem_(NSMenuItem.separatorItem())
        appMenu.addItemWithTitle_action_keyEquivalent_(f"Hide {APP_TITLE}", "hide:", "h")
        hideOthersItem = appMenu.addItemWithTitle_action_keyEquivalent_("Hide Others", "hideOtherApplications:", "h")
        hideOthersItem.setKeyEquivalentModifierMask_(NSCommandKeyMask | NSAlternateKeyMask)
        appMenu.addItemWithTitle_action_keyEquivalent_("Show All", "unhideAllApplications:", "")
        appMenu.addItem_(NSMenuItem.separatorItem())
        appMenu.addItemWithTitle_action_keyEquivalent_(f"Quit {APP_TITLE}", "terminate:", "q")
        # Edit menu
        editMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(editMenuItem)
        editMenu = NSMenu.alloc().initWithTitle_("Edit")
        editMenuItem.setSubmenu_(editMenu)
        editMenu.addItemWithTitle_action_keyEquivalent_("Undo", "undo:", "z")
        editMenu.addItemWithTitle_action_keyEquivalent_("Redo", "redo:", "Z")
        editMenu.addItem_(NSMenuItem.separatorItem())
        editMenu.addItemWithTitle_action_keyEquivalent_("Cut", "cut:", "x")
        editMenu.addItemWithTitle_action_keyEquivalent_("Copy", "copy:", "c")
        editMenu.addItemWithTitle_action_keyEquivalent_("Paste", "paste:", "v")
        editMenu.addItemWithTitle_action_keyEquivalent_("Select All", "selectAll:", "a")
        # View menu
        viewMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(viewMenuItem)
        viewMenu = NSMenu.alloc().initWithTitle_("View")
        viewMenuItem.setSubmenu_(viewMenu)
        reloadItem = viewMenu.addItemWithTitle_action_keyEquivalent_("Reload", "reloadPage:", "r")
        reloadItem.setTarget_(self)
        # Window menu
        windowMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(windowMenuItem)
        windowMenu = NSMenu.alloc().initWithTitle_("Window")
        windowMenuItem.setSubmenu_(windowMenu)
        windowMenu.addItemWithTitle_action_keyEquivalent_("Minimize", "performMiniaturize:", "m")
        windowMenu.addItemWithTitle_action_keyEquivalent_("Zoom", "performZoom:", "")
        windowMenu.addItem_(NSMenuItem.separatorItem())
        windowMenu.addItemWithTitle_action_keyEquivalent_("Bring All to Front", "arrangeInFront:", "")
        NSApp.setWindowsMenu_(windowMenu)
        NSApp.setMainMenu_(mainMenu)

    # Intercept navigation actions (e.g., link clicks)
    def webView_decidePolicyForNavigationAction_decisionHandler_(self, webView, navigationAction, decisionHandler):
        request = navigationAction.request()
        url = request.URL().absoluteString()
        if self.shouldInterceptURL(url):
            self.passURLToAnotherApplication(url)
            decisionHandler(WKNavigationActionPolicyCancel)
        else:
            decisionHandler(WKNavigationActionPolicyAllow)

    @objc.python_method
    def shouldInterceptURL(self, url):
        # Allow URLs for grok.com and its subdomains
        if "grok.com" in url:
            return False  # Do not intercept, allow navigation

        # Allow any domain that contains "grok" in the hostname
        try:
            hostname = urlparse(url).netloc
            if hostname and "grok" in hostname.lower():
                return False  # Do not intercept, allow navigation
        except Exception:
            pass

        # Allow common login flows (e.g., Cloudflare, Google)
        login_domains = ["about:srcdoc", "accounts.google.com", "accounts.youtube.com", "cloudflareaccess.com", "challenges.cloudflare.com", "x.ai"]
        if any(domain in url for domain in login_domains):
            return False  # Do not intercept, allow navigation

        # Allow internal URLs like about:blank
        if url == "about:blank":
            return False  # Do not intercept, allow navigation

        # Intercept all other URLs
        print(f"Intercepted URL: {url}")
        return True

    @objc.python_method
    def passURLToAnotherApplication(self, url):
        NSWorkspace.sharedWorkspace().openURL_(NSURL.URLWithString_(url))

    # Show the window and focus on the typing area.
    def showWindow_(self, sender):
        self.window.makeKeyAndOrderFront_(None)
        NSApp.activateIgnoringOtherApps_(True)
        self.webview.evaluateJavaScript_completionHandler_(
            "document.querySelector('textarea').focus();", None
        )

    # Reload the page (triggered from View menu).
    def reloadPage_(self, sender):
        self.webview.reloadFromOrigin()

    # Quit when the window is closed.
    def applicationShouldTerminateAfterLastWindowClosed_(self, sender):
        return True
