# Forward-audible SFX prompt

Rebuild the SFX bus from the exact user-selected sources. Decode to 48kHz stereo, trim every MP3's leading silence, level-match each source clip, and apply event gain only after matching. Manually duck narration 3–6dB around each cue. Keep all normal meme and transition SFX; strongly attenuate only the explicitly harsh cue. Do not apply a one-pass loudnorm step that re-gains or buries short effects. Decode the final AAC and report timestamped cue RMS/peak/onset checks. Measure practical audibility against the ducked narration, not just integrated LUFS.
