#python -m site --user-site ausführen und die Datei in den Ordner kopieren
"""Local image buttons for Streamlit custom components v2."""
from pathlib import Path
from base64 import b64encode
import hashlib
import streamlit as st

_TYPES = {'.png':'image/png', '.jpg':'image/jpeg', '.jpeg':'image/jpeg', '.gif':'image/gif', '.webp':'image/webp', '.svg':'image/svg+xml', '.bmp':'image/bmp', '.ico':'image/x-icon', '.avif':'image/avif'}


def _image_data(path):
    path = Path(path).expanduser().resolve()
    mime = _TYPES.get(path.suffix.lower())
    if mime is None:
        raise ValueError(f'Unsupported image format: {path.suffix}')
    return f'data:{mime};base64,' + b64encode(path.read_bytes()).decode('ascii')


_component = st.components.v2.component(
    'local_image_button',
    html='<button type="button"><img alt=""><span></span></button>',
    css='''
    button { display:inline-flex; flex-direction:column; align-items:center;
      max-width:100%; padding:0; border:0; border-radius:8px; background:transparent;
      color:var(--st-text-color); cursor:pointer; transition:opacity .15s, transform .15s; }
    button:hover:not(:disabled) { opacity:.78; }
    button:active:not(:disabled) { transform:scale(.97); }
    button:focus-visible { outline:2px solid var(--st-primary-color); outline-offset:3px; }
    button:disabled { opacity:.4; cursor:not-allowed; }
    img { display:block; max-width:100%; height:auto; object-fit:contain; border-radius:8px; }
    span:empty { display:none; }
    ''',
    js='''export default function({parentElement, data, setTriggerValue}) {
      const button = parentElement.querySelector('button');
      const img = button.querySelector('img');
      img.src = data.src;
      img.style.width = data.width + 'px';
      button.querySelector('span').textContent = data.label || '';
      button.setAttribute('aria-label', data.label || data.alt);
      button.title = data.help || '';
      button.disabled = data.disabled;
      button.onclick = () => setTriggerValue('clicked', true);
    }''',
)


def image_button(path, *, width=150, key=None, label=None, help=None,
                 disabled=False, on_click=None, args=None, kwargs=None):
    """Return True on the click rerun, otherwise False. Use unique keys for duplicates.

    Relative image paths are resolved against the working directory.
    Optional on_click callback behaves like a Streamlit widget callback.
    """
    if not isinstance(width, int) or isinstance(width, bool) or width <= 0:
        raise ValueError('width must be a positive integer in pixels')
    path = Path(path).expanduser().resolve()
    if key is None:
        key = 'image_button_' + hashlib.sha256(str(path).encode()).hexdigest()[:20]
    def callback():
        if on_click is not None:
            on_click(*(args or ()), **(kwargs or {}))
    result = _component(key=key, data={'src': _image_data(path), 'width': width,
        'label': label, 'alt': path.stem, 'help': help, 'disabled': bool(disabled)},
        on_clicked_change=callback)
    return bool(result.clicked)
