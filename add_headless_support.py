#!/usr/bin/env python3
"""Add headless mode support to human_loop_server.py"""

import re

with open('human_loop_server.py', 'r') as f:
    content = f.read()

# Pattern to find the GUI initialization check in get_user_input
pattern1 = r'(async def get_user_input\([^)]+\):.*?)(if not ensure_gui_initialized\(\):)'

replacement1 = r'''\1        # Headless mode fallback
        if HEADLESS_MODE or not GUI_AVAILABLE:
            result = simulate_user_input(title, prompt, default_value, input_type)
            if ctx:
                await ctx.info(f"User provided input (headless): {result}")
            return {
                "success": True,
                "user_input": result,
                "input_type": input_type,
                "cancelled": False,
                "platform": CURRENT_PLATFORM,
                "headless_mode": True
            }

        \2'''

content = re.sub(pattern1, replacement1, content, flags=re.DOTALL)

# Pattern for get_user_choice
pattern2 = r'(async def get_user_choice\([^)]+\):.*?)(if not ensure_gui_initialized\(\):)'

replacement2 = r'''\1        # Headless mode fallback
        if HEADLESS_MODE or not GUI_AVAILABLE:
            result = simulate_user_choice(title, prompt, choices, allow_multiple)
            if ctx:
                await ctx.info(f"User selected choice (headless): {result}")
            return {
                "success": True,
                "selected_choice": result if not allow_multiple else result[0] if result else None,
                "selected_choices": result if allow_multiple else ([result] if result else []),
                "allow_multiple": allow_multiple,
                "cancelled": False,
                "platform": CURRENT_PLATFORM,
                "headless_mode": True
            }

        \2'''

content = re.sub(pattern2, replacement2, content, flags=re.DOTALL)

# Pattern for get_multiline_input
pattern3 = r'(async def get_multiline_input\([^)]+\):.*?)(if not ensure_gui_initialized\(\):)'

replacement3 = r'''\1        # Headless mode fallback
        if HEADLESS_MODE or not GUI_AVAILABLE:
            result = simulate_multiline_input(title, prompt, default_value)
            if ctx:
                await ctx.info(f"User provided multiline input (headless): {result}")
            return {
                "success": True,
                "user_input": result,
                "character_count": len(result) if result else 0,
                "line_count": len(result.split('\n')) if result else 0,
                "cancelled": False,
                "platform": CURRENT_PLATFORM,
                "headless_mode": True
            }

        \2'''

content = re.sub(pattern3, replacement3, content, flags=re.DOTALL)

# Pattern for show_confirmation_dialog
pattern4 = r'(async def show_confirmation_dialog\([^)]+\):.*?)(if not ensure_gui_initialized\(\):)'

replacement4 = r'''\1        # Headless mode fallback
        if HEADLESS_MODE or not GUI_AVAILABLE:
            result = simulate_confirmation(title, message)
            if ctx:
                await ctx.info(f"User confirmed (headless): {result}")
            return {
                "success": True,
                "confirmed": result,
                "response": "Yes" if result else "No",
                "cancelled": False,
                "platform": CURRENT_PLATFORM,
                "headless_mode": True
            }

        \2'''

content = re.sub(pattern4, replacement4, content, flags=re.DOTALL)

# Pattern for show_info_message
pattern5 = r'(async def show_info_message\([^)]+\):.*?)(if not ensure_gui_initialized\(\):)'

replacement5 = r'''\1        # Headless mode fallback
        if HEADLESS_MODE or not GUI_AVAILABLE:
            result = simulate_info(title, message)
            if ctx:
                await ctx.info(f"Info message displayed (headless): {message}")
            return {
                "success": True,
                "acknowledged": result,
                "cancelled": False,
                "platform": CURRENT_PLATFORM,
                "headless_mode": True
            }

        \2'''

content = re.sub(pattern5, replacement5, content, flags=re.DOTALL)

with open('human_loop_server.py', 'w') as f:
    f.write(content)

print("Headless mode support added successfully!")