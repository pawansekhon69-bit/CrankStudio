# Day-to-Day 3D • From a question to a finished Short

Start with NozzleFlow for a continuous cutaway. To see what changes between shots, open the project's Review.jpg, then its numbered Frames folder. The five archives in Sources are unchanged. They include different render pipelines. The Python and Blender tools here are separate from the Crank Studio Colab notebook.

| Folder | Source archive | Length | Hindi narration |
|---|---|---|---|
| ZipTie | ZipTieHindiSource.zip | 33 s | Original, eight cues |
| Lighter | LighterHindi-Project.zip | 38 s | Original, ten cues |
| NozzleFlow | NozzleFlowSource.zip | 30 s | New adaptation of gasdata.py |
| AirHammer | AirHammer-Source.zip | 15 s | New, based on edit.py |
| AirHorn | AirHornKit.zip | 20 s | New, based on film.py |

The four finished projects have newly extracted review frames from their original movies. The lighter has ten new low-resolution Blender drafts without captions. The original archive does not contain a final lighter video. The horn kit includes an MP4. Other movies must be rendered or supplied separately. No recorded Muse speech is included. Keep bundled fonts with their license files.

## 1. Check the mechanism

Choose one question a viewer can answer after watching. Check the exact design against a manufacturer drawing or service manual. Record the model, source link, motion sequence and any simplifications. Check which part moves first, what pushes it, and what returns it. A working source file does not verify engineering accuracy. Keep teaching diagrams separate from repair instructions.

## 2. Write the story and voice plan

Make a cue list with start, end, spoken line, visible action, label and sound. Open with the object working. Move close, keep the shell visible for orientation, reveal the internal part, follow the force or flow, then pull back. Use a short final question. NozzleFlow is the reference for this style. Preserve the historical scripts when making copies. For example, the original lighter ends on an explanation, so a new edit could ask why the wick does not burn away immediately.

## 3. Build and block the shot

Work in a new directory. Set portrait 1080 × 1920 and 30 fps. Place pivots on moving joints, animate the mechanism before the camera, and check that contacts meet. Use the same timeline for sound and movement. Keep identifying labels yellow, subtitles white and the right and bottom edges clear of social controls. Preview on a phone with sound off.

## 4. Review ten frames before rendering a new movie

Pick ten distinct moments. Use these review questions as a starting point, then shift the frames to the actual events.

| Frame | What to check |
|---|---|
| 01 | Can you recognize the working object immediately? |
| 02 | Is the input motion visible? |
| 03 | Does the cutaway preserve orientation? |
| 04 | Can you identify the first moving part? |
| 05 | Can you follow the force or flow to the next part? |
| 06 | Does the close-up show the contact clearly? |
| 07 | Is the change of state visible? |
| 08 | Is the output or return motion clear? |
| 09 | Does the wider view connect that output to the object? |
| 10 | Is the final question readable without audio? |

Each Frames.csv maps image names to seconds, zero-based movie frames and one-based equivalents. For a Blender timeline starting at 1 use 1 + round(seconds × 30), capped at the last frame. For other starts use the actual scene start. On a copy of an animated Blender file run this from the kit root after extracting LighterHindi-Project.zip there.

    blender -b --disable-autoexec LighterHindi/LighterHindi.blend --python-exit-code 1 -P preview10.py -- 60 180 300 420 540 660 772 876 990 1125

Omit the numbers for ten evenly spaced frames. Drafts go to review/. Move old drafts first. The helper uses 33% resolution and disables denoising for portability. It leaves the saved scene unchanged. For projects where Python draws the motion after Blender exports geometry, sample the Python renderer at the Frames.csv indices instead. A static Blender model alone cannot recreate those camera moves. ZipTie has its own film.py check mode and AirHorn has bash build.sh test for one still.

**Stop here for review.** Mark each frame keep or revise. Fix framing, labels, occlusion and motion, then rerender affected frames. Scrub around impacts and transitions before approving the full sequence.

## 5. Record Hindi narration with Muse

1. Open Muse-Hindi.txt for clean spoken text. Timing.txt contains matching times. Hindi.srt is for the editor. Do not read numbers or timestamps aloud.
2. In your chosen Muse voice tool, select a Hindi voice you have permission to use. Use a quick conversational delivery, clear technical terms, short breaths and a curious final question. Keep music and sound effects off.
3. Export each line as a separate audio clip. Listen to the first and last syllables. Trim leading silence. Shorten or rerecord long lines instead of cutting off words. Save clips as 01.wav, 02.wav and so on in a fresh folder. Lowercase mp3 and m4a also work.
4. With Python 3 and FFmpeg including ffprobe installed, assemble the voice track. For NozzleFlow, put ten clips in voice-clips/ and run the following from the kit root.

    python3 sync_voice.py NozzleFlow voice-clips voice.wav

The helper rejects missing, duplicate or overlong clips and preserves gaps. For a single continuous Muse export, manually align each sentence to Timing.txt in an editor instead. Check pronunciation and timing by ear. Keep voice.wav separate.

## 6. Render the approved project

Use Linux and Blender 4.3 as the starting environment. Read the README inside the selected ZIP for the exact packages, paths, fonts and toolchain. Extract only that project into a writable working copy. Build scripts may overwrite outputs. For archive integrity run (cd Sources && sha256sum -c SHA256SUMS).

| Project | Command in the extracted project directory |
|---|---|
| ZipTie | sh build.sh |
| Lighter | cd LighterHindi then bash build.sh |
| NozzleFlow | sh build.sh |
| AirHorn | bash build.sh test then bash build.sh |
| AirHammer | mkdir -p frames then blender -b -t 8 -P hammer.py then python3 edit.py |

Check available disk space for PNG sequences. Lighter's full-quality setup requires a Blender build supporting its configured denoiser. The draft helper is separate. AirHammer upscales 540 × 960 frames before overlaying text. Rebuilds can vary across systems.

## 7. Mix, check and export

Use an effects-only movie as input. If the original has English captions, replace them in its caption code before rendering a Hindi edition. Do not place a second subtitle over existing lettering. For a starting mix, rename a working copy to effects-video.mp4 and run this command beside voice.wav.

    ffmpeg -n -i effects-video.mp4 -i voice.wav -filter_complex "[0:a]volume=0.35[fx];[fx][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.93[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart Hindi-final.mp4

Listen on a phone. Adjust effects so clicks, airflow and impact land on the action without masking speech. Confirm the last line finishes and check the muted version. Check 1080 × 1920, 30 fps and duration with ffprobe. Save the approved frames, scripts, source, fonts and licenses, effects, voice, final movie and environment notes separately.

## Reusable brief

Research [object] using [references]. Explain [one question] in conversational Hindi. Follow the physical motion in one vertical cutaway. Produce the cue table and exactly ten numbered preview frames. Pause for review. After approval, render at 1080 × 1920, 30 fps with synchronized effects. Supply the source, clean Muse text, timestamped narration, SRT, separate voice and effects tracks when available, and a closing question about [next topic].
