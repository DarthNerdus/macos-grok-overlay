<p align="center">
  <h1 align="center"><code>macos-grok-overlay</code></h1>
</p>

<p align="center">
A simple macOS application for pinning <code>grok.com</code> to a dedicated window.
</p>

![Launcher Sample](images/macos-grok-overlay.jpeg)


## Installation:

  The easiest approach is to download and execute the DMG installer (by clicking the image below) to place the program into your Applications folder.

[![DMG Installer](images/dmg-installer-preview.png)](https://github.com/tchlux/macos-grok-overlay/releases/download/0.0.15/macos-grok-overlay.dmg)

  Otherwise, you can install the latest stable release from a Terminal with:

```bash
python3 -m pip install macos-grok-overlay
```

  Once you've installed the package, you can enable it to be automatically launched at startup with:

```bash
macos-grok-overlay --install-startup
```

  And you're done! If you ever decide you do not want it, see the uninstall instructions below.


## Usage

  Once the application is launched, it opens a window dedicated to `grok.com`. You'll need to log in there, but you should only need to do that once. The window can be moved, resized, and closed from the title bar. It appears in the Dock like a normal Mac app.

  If you decide you want to uninstall the application (and stop it from running at login), run from the command line:

```bash
macos-grok-overlay --uninstall-startup
```


## How it works

  This is a thin `pyobjc` application that contains a web view of the current production Grok website. The window is styled with rounded corners, a drag area, and is resizeable and draggable like a normal macOS window.


## Final thoughts

  This was a small fun weekend project, and is not a product of the xAI team nor is it formally affiliated with them. Please file issues and I'll be happy to adjust, but I also highly recommend you look at the source code yourself if you want to change something. It's a small and simple project that fits in less [than 10K tokens](http://gitingest.com/tchlux/macos-grok-overlay), Grok (or similar) could easily help you modify it for your own purposes.
