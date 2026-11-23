# Dr. Simi: A Smart Pill Dispenser

## Team and roles

| Member | Role | Responsibilities |
|---|---|---|
| Jacey Hu | Physical fabrication | Designs and 3D prints the casing, the pill compartments and the cutouts for the sensors, servos and LEDs. |
| Gabriela Yaulli | Software | Builds the computer vision pipeline (recognizing the user and confirming they're at the device when a dose is due). Programs the sensors and servos and writes the scheduling logic that decides when to dispense. |
| Edmond Kong | Hardware assembly | Wires and puts together the physical device: mounts the servos, sensors, LEDs and Raspberry Pi(s) in the casing, and makes sure the mechanism dispenses one dose reliably. |

We'll all work on integration, testing and documentation together. Each person writes up their own part, and we'll review the final write-up and demo video as a team so it reads as one project, not three separate ones.

## The big idea

Dr. Simi is a smart pill dispenser that helps people take the right medication at the right time. When a dose is due, the device lights up and plays a sound. Using a camera and computer vision, it checks that the right person is there, then turns a servo to release the correct pills.

It's built for people who take several medications a day, like older adults, people with chronic conditions or anyone who tends to forget doses. The goal is fewer missed or doubled doses without needing a caregiver there every time.

## Interaction flow

```mermaid
flowchart TD
    A[Idle: waiting for next scheduled dose] -->|dose time reached| B[Alert: LEDs light up + sound plays]
    B --> C{Person in front of camera?}
    C -->|no, keep alerting| B
    C -->|yes| D{Recognized as the scheduled user?}
    D -->|no / wrong person| E[Show red light, keep compartment locked]
    E --> C
    D -->|yes| F{Already dispensed this dose?}
    F -->|yes| G[Refuse: prevents doubled dose]
    F -->|no| H[Servo turns: release that dose's compartment]
    H --> I[Log dose as TAKEN, LEDs green]
    I --> A
    B -->|no response within timeout window| J[Log dose as MISSED, optional caregiver alert]
    J --> A
```

### Storyboard (to fill in)

1. *Morning:* Dr. Simi glows and chimes at 8:00 AM.
2. *User walks over:* the camera sees a face and recognizes the user.
3. *Dispense:* a servo turns and the morning pills drop into the tray.
4. *Done:* the light turns green; the dose is logged.
5. *Edge case:* someone else (or no one) shows up, and the pills stay locked.

> TODO: add hand-drawn storyboard images here.

## System design

### Hardware

| Component | Purpose | Notes |
|---|---|---|
| Raspberry Pi (class kit) | Runs scheduling, CV and control | |
| Camera (class kit) | Face detection / recognition | Mounted at face height on the front of the casing |
| Servo motors (one per compartment) | Release pills | Driven by the SparkFun Pi Servo pHAT (`pi_servo_hat`), as in earlier labs |
| LEDs | Visual reminder and status (alert / success / denied) | |
| Buzzer or speaker | Sound alert | |
| Qwiic button (optional) | Manual "I'm here" / snooze / caregiver override | Already in the class kit |
| 3D-printed casing and compartments | Housing and pill storage | PLA; prototype in cardboard/acrylic first |

### Software

| Module | What it does |
|---|---|
| `schedule.json` | Doses: user, time, compartment, dose window |
| Scheduler | Checks the clock and starts an alert when a dose is due |
| Alerts | Drives LEDs and sound until the user responds or the window closes |
| Vision | Detects a face and matches it to enrolled users (OpenCV) |
| Dispenser | Moves the servo for the right compartment and returns it to closed |
| Log | Records each dose as taken or missed with a timestamp; blocks a second dispense inside the same window |
| Caregiver alert (stretch) | Publishes missed doses over MQTT (reusing the Lab 6 setup) |

Example schedule entry:

```json
{
  "user": "alice",
  "time": "08:00",
  "compartment": 1,
  "window_minutes": 30,
  "label": "Morning: metformin + vitamin D"
}
```

## Project timeline

| Days | Phase | Work |
|---|---|---|
| 1–3 | Design and parts | Finish the casing and compartment layout, test the camera, servos and LEDs on their own, and get any missing parts. |
| 4–7 | Build in parallel | Jacey prints the casing and compartments. Gabriela gets face recognition and the scheduling logic working. Edmond builds and tests the servo dispensing mechanism. |
| 8–10 | Integration | Mount the electronics in the casing and connect the software to the hardware, so the whole flow works from start to finish: reminder → recognition → dispense. |
| 11–12 | Testing and fixes | Have a few classmates try it, fix reliability problems and reprint parts if needed. |
| 13–14 | Polish and document | Record the demo video and finish the write-up as a team. |

## Parts to acquire

- Materials for the casing (PLA filament, possibly acrylic or cardboard for prototypes)
- More servo motors (one per pill compartment)
- LED lights for visual reminders
- Possibly a buzzer or speaker for sound alerts
- We'll use the camera and Raspberry Pi from the class kit

## Risks and fallbacks

| Risk | Fallback |
|---|---|
| Face recognition is unreliable in poor lighting or slow on the Pi | Add an LED ring for lighting; lower the resolution; fall back to face *detection* + a button press, or a QR/ArUco card per user |
| Servo releases zero or two pills | One compartment per dose (pre-loaded) instead of counting single pills; test trapdoor vs. rotating-carousel designs early |
| Too many servos for power/pins | The Servo pHAT drives multiple channels; use an external 5V supply for the servos |
| Pi clock drifts when offline | Sync time via NTP while on Wi-Fi |

## Testing plan

- **Unit tests per part:** servo dispenses one compartment correctly 20 times in a row; recognizer accuracy across lighting conditions; alert timing.
- **Wizard-of-Oz:** before CV is ready, a teammate triggers the dispense manually to test how users react to the alert and the dispense.
- **User testing (days 11–12):** classmates act as patients with a fake schedule (candy as pills). Record missed or wrong dispenses and confusion points.

## Build documentation

> TODO: each member documents their part here (photos, wiring diagram, CAD files, code).

### Fabrication (Jacey)

### Software (Gabriela)

### Hardware assembly (Edmond)

## Demo video

> TODO: link

## Reflections

> TODO: what worked, what didn't, what we'd change.
