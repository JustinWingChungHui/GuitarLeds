from gpiozero import Button
from signal import pause
import requests
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)

BUTTON_PIN = 17
WLED_IP="10.42.0.142" # Guitar amplifier
LOUD_PLAYLIST_ID = 26
QUIET_PLAYLIST_ID = 25

button = Button(BUTTON_PIN, bounce_time=0.1)  # 100ms debounce

def set_playlist(playlist_id: int):
    """Tell WLED to start the given playlist id."""
    log.info("Setting playlist %s", playlist_id)
    try:
        # Switch playlistrasspberry pi
        response = requests.post(
            f"http://{WLED_IP}/json/state",
            json={"ps": playlist_id},
            timeout=(2,3), # connect, read (seconds)
        )
        response.raise_for_status()
        log.info("Playlist successfully set %s", playlist_id)

    except requests.RequestException as exc:
        log.exception("Failed to set WLED playlist %s", exc)


# Locally tracked toggle state
state = {"next": LOUD_PLAYLIST_ID}

def on_press():
    log.info("on_press")
    playlist_to_set = state["next"]
 
    set_playlist(playlist_to_set)
    
    # flip which one we'll set next time, regardless of success/failure
    state["next"] = LOUD_PLAYLIST_ID if playlist_to_set == QUIET_PLAYLIST_ID else QUIET_PLAYLIST_ID


button.when_pressed = on_press

pause()
