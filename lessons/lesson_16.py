# Lesson 16 - ANSi Escape Codes


# ANSI escape codes are interpreted by the terminal.
# Python only sends the corresponding characters.
#
# Structure:
# \033[CODEm
#
# \033 = Escape character (ESC)
# [    = Part of the Control Sequence Introducer
# CODE = Formatting parameter
# m    = Select Graphic Rendition (SGR)


# ==========================================
# 1. FOREGROUND COLORS
# ==========================================

print("\033[31mNormal red\033[0m")
print("\033[91mBright red\033[0m")

print("\033[32mNormal green\033[0m")
print("\033[92mBright green\033[0m")

print("\033[34mNormal blue\033[0m")
print("\033[94mBright blue\033[0m")

print()


# ==========================================
# 2. BACKGROUND COLORS
# ==========================================

print("\033[41mRed background\033[0m")
print("\033[42mGreen background\033[0m")
print("\033[43mYellow background\033[0m")

print("\033[101mBright red background\033[0m")
print("\033[102mBright green background\033[0m")
print("\033[103mBright yellow background\033[0m")

print()


# ==========================================
# 3. TEXT FORMATTING
# ==========================================

print("\033[1mBold text\033[0m")
print("\033[2mDim text\033[0m")
print("\033[3mItalic text\033[0m")
print("\033[4mUnderlined text\033[0m")
print("\033[7mInverted text\033[0m")
print("\033[9mStrikethrough text\033[0m")

print()


# ==========================================
# 4. COMBINING ANSI CODES
# ==========================================

# Multiple formatting parameters are separated
# by semicolons.

print("\033[1;91mCRITICAL ERROR\033[0m")
print("\033[4;92mServer online\033[0m")
print("\033[1;97;41mSECURITY ALERT\033[0m")

print("\033[1;94mNetwork Scanner\033[0m")
print("\033[4;93mMaintenance Mode\033[0m")
print("\033[1;30;102mACCESS GRANTED\033[0m")

print()


# ==========================================
# 5. ANSI CODES AS CONSTANTS
# ==========================================

# UPPER_CASE is the naming convention for constants.
# Python does not prevent constants from being changed.

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"

BOLD = "\033[1m"
UNDERLINE = "\033[4m"
RESET = "\033[0m"

# Central definitions make formatting reusable
# and easier to maintain.

print(GREEN + "Server online" + RESET)
print(RED + "Server offline" + RESET)
print(YELLOW + "Maintenance mode" + RESET)
print(BOLD + BLUE + "Network Scanner" + RESET)
print(UNDERLINE + BLUE + "Network devices" + RESET)

print()


# ==========================================
# 6. PREDEFINED STATUS STYLES
# ==========================================

SUCCESS = "\033[1;92m"
WARNING = "\033[1;93m"
ERROR = "\033[1;91m"
CRITICAL = "\033[1;97;41m"
INFO = "\033[96m"

print(SUCCESS + "[SUCCESS] Connection established" + RESET)
print(WARNING + "[WARNING] High CPU usage" + RESET)
print(ERROR + "[ERROR] Connection failed" + RESET)
print(CRITICAL + "[CRITICAL] Security breach" + RESET)
print(INFO + "[INFO] Scan completed" + RESET)

print()


# ==========================================
# 7. IMPORTANCE OF RESET
# ==========================================

# Without RESET, the terminal retains its formatting.

print(GREEN + "Server online")
print("This text is also green")

# Restore the default terminal formatting.
print(RESET + "Default terminal color")

print()


# ==========================================
# ANSI REFERENCE TABLE
# ==========================================
#
# COLOR     FG    BRIGHT FG    BG    BRIGHT BG
# ------------------------------------------
# Black     30       90       40       100
# Red       31       91       41       101
# Green     32       92       42       102
# Yellow    33       93       43       103
# Blue      34       94       44       104
# Magenta   35       95       45       105
# Cyan      36       96       46       106
# White     37       97       47       107
#
# FG = Foreground
# BG = Background
#
# TEXT FORMATTING
# ------------------------------------------
# 0 = Reset all formatting
# 1 = Bold / increased intensity
# 2 = Dim
# 3 = Italic
# 4 = Underline
# 7 = Invert foreground and background
# 9 = Strikethrough
#
# RULES FOR COLOR CODES
# ------------------------------------------
# Normal foreground + 10 = Normal background
# Normal foreground + 60 = Bright foreground
# Normal background + 60 = Bright background
#
# Example:
# 31 = Normal red foreground
# 41 = Normal red background
# 91 = Bright red foreground
# 101 = Bright red background
#
# SUMMARY
# ------------------------------------------
# - ANSI codes are interpreted by the terminal.
# - Multiple parameters can be combined using ";".
# - Constants make formatting reusable.
# - RESET restores default terminal formatting.
# - Exact colors depend on the terminal palette.
# - Some terminals do not support all formatting.