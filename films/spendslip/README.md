# SpendSlip promo film (remake)

Colourful 1920x1080 / 30 fps promo with English voice-over, built from code.

Pipeline (run inside this folder):

1. `./prep_assets.sh <original.mp4>` - pulls clean app screens and the wordmark from the earlier promo.
2. `python3 tts.py <kokoro_model_dir>` - English voice-over with Kokoro TTS (voice `af_heart`), one WAV per line.
3. `python3 audio.py` - synthesized music bed, ducking under the voice, transition whooshes and pops -> `build/mix.wav`.
4. `python3 render.py <first> <last> build/partN.mp4` - picture (split into chunks to run in parallel), then concat + mux with the mix.

`plan.py` holds the script, headlines, bullet chips and colour theme for each scene; `timeline.py` derives every timing from the voice-over lengths.
