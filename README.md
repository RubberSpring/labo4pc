# labo4pc
Use your Nintendo Labo Toy-Con as controllers for your PC!

Currently Toy-Con 03 (Vehicle Kit) is supported.
Only Windows is supported for now (Linux is in the works)

No this is not AI slop, both the Python app and the Toy-Con Garage code are all good old human slop.

# Install
Just download the correct zip for your OS from the latest [release](https://github.com/RubberSpring/labo4pc/releases/latest), unpack it, and run the executable!

If you prefer running from source though:
```bash
git clone --depth 1 https://github.com/RubberSpring/labo4pc.git
cd labo4pc
uv run labo4pc
```
# Usage
This one is a long one, so buckle up!

## Prerequisites

* Nintendo Switch (running CFW), this **might** work with an emulator (like Ryujinx), but it's untested.
* A copy of the Nintendo Labo Toy-Con 03 software (cartridge, also works with SD install).
* vJoy [drivers](https://sourceforge.net/projects/vjoystick/) installed (be sure to pick vJoy Configuration Application on the installer).
* SysDVR and JKSV installed on your Switch (comes with most HATS packs).
* The labo4pc program zip from the latest [release](https://github.com/RubberSpring/labo4pc/releases/latest) and [labo4pc-JKSV.zip](https://github.com/RubberSpring/labo4pc/releases/download/latest/labo4pc-JKSV.zip) downloaded to your PC.

## Toy-Con Garage setup
1. Start JKSV, select your user, and open the backup menu for Labo Toy-Con 03 (no need to actually backup, just open the menu to generate the folder).
2. Open the JKSV/Nintendo Labo Toy-Con 03 Vehicle Kit folder on your Switch SD card.
3. Copy the labo4pc-JKSV.zip to the Labo save folder (the one from step 2).
4. Restore the labo4pc-JKSV.zip save with JKSV.  
Done! Now you should have the Toy-Con Garage code.

## SysDVR
Follow the install instructions on SysDVR's Github wiki [here](https://github.com/exelix11/SysDVR/wiki).
Be sure to select either TCP Bridge or USB mode. DO **NOT** use simple network mode or else it won't work!

## vJoy
1. Open the Configure vJoy app.
2. Enter the device 1 tab (the tab with the number one on it, you can also check the vJoy Device text on the corner).
3. Disable Enable Effects under Force Feedback.
4. Click Apply and wait (the app can appear to freeze, this is normal.).
5. Enter the device 2 tab (the tab with the number two on it, you can also check the vJoy Device text on the corner).
6. Click Add Device (the app can also appear to freeze, this is normal.)
After all operations are finished (Do **NOT** exit the app before the configs apply! Even if it's frozen!), you can close Configure vJoy.

## Using labo4pc (finally)
1. Open the SysDVR app on your Switch and start the sysmodule if it's not running
2. Open the Labo game, click on Discover (the blue panel with a lamp icon) to open the menu.
3. Click on Toy-Con Garage (the sewer lid).
4. Insert the left Joy-Con on the pedal.
5. Insert the right Joy-Con on the Key (cardboard holder) and insert the Key onto the Car Toy-Con.
6. (_opitional_) If you have a second right Joy-Con, connect it to the console, insert into the P2 Key (green one) and put it in the Plane Toy-Con.
7. Click the small white button with a arrow on the top of the screen to enter Play mode.
8. Open the SysDVR client and connect to your console.
9. Open the folder containing the labo4pc executable (labo4pc.exe on Windows).
10. Click the SysDVR client window to open the menu, select Fullscreen, and click again outside the menu to close it.
11. Switch to the File Explorer window with the executable and run it! (Don't minimize the SysDVR client when doing this!!!).

If all goes well, you should see a terminal window pop-up and say "tracker connected". This means labo4pc is running! Hooray!
Now you can open your game and play! (obs: labo4pc emulates a steering wheel, so your game needs to support one, or you can map the virtual wheel to a virutal controller, but this tutorial is long enough already.)

# FAQ

How can i check if its working?  
If you downloaded the Monitor vJoy application, you can open it and see it working in real time!

It closed immediately!  
That usually means an exeption occured, run the executable on a terminal to see the issue.

My game doesn't recognize the inputs!  
This usually is caused by a second controller being registered, which the game reads for inputs. To fix this, download [HidHide](https://github.com/nefarius/HidHide/releases/latest), open the HidHide Configuration Client app, go to the Devices tab, and click the checkboxes on all devices except "vJoy - Virtual Joystick" (there should be 2 of them). Now close and reopen your game and it should work.
If this still dosen't work, it may be because some games (like BeamNG.drive) need the inputs to be mapped in order to work.

The tracking is off!  
Be sure that the SysDVR client is in fullscreen. Your monitor also needs to be 1920x1080 for this to work. Technally, you CAN resize the window to exactlly 1080p, but that's pretty hard (unless you have some magic method).

It dosen't work!  
This could be caused by multiple reasons, here are some of the common ones:
* The SysDVR window must not be minimized or else it breaks, you can just maximize the client and it should come back.
* Remember that your monitor needs to be 1920x1080 for this to work.
* labo4pc might have crashed for some reason, check if the terminal window is there.
* Check if your Switch is in Sleep Mode, it does that if you don't send any inputs for a long time.
* Try doing something (like moving the steering wheel) and see if a white bar moves onscreen. If it doesn't, the Toy-Con Garage code might be broken, try restoring the labo4pc-JKSV.zip save.
* Check if the Labo Key is plugged in the Toy-Con (no one is perfect).

# How?

This thing works by reading the onscreen pixels on the Switch's screen via SysDVR.
The white bars on the screen are custom code running on the Toy-Con Garage mode of the Nintendo Labo software.
You might think the Labo code is some form of ACE exploit if you aren't used to the Labo software, but it actually is a collection of program nodes running on the Labo's Toy-Con Garage mode, which is made for users to be able to construct basic games using Labo functionality.

# Credits

* [wgcapture](https://github.com/spartan3661/WGCapture) for Windows Graphic Capture bindings and single-handedly saving this entire project.
* [SysDVR](https://github.com/exelix11/SysDVR) for the screen capture software.
* [vJoy](https://sourceforge.net/projects/vjoystick/) for providing the virtual steering wheel functionality and [pyvjoystick](https://github.com/fsadannn/pyvjoystick) for bindings.
* [numpy](https://github.com/numpy/numpy) for making my code not run like crap.
* [JKSV](https://github.com/J-D-K/JKSV) for making distributing saves easier.
* [pyinstaller](https://github.com/pyinstaller/pyinstaller) for the builds.
* Nindendo, of course, for making Labo.
* And every person who contributed to this repo.