
<div align="center">

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-banner-night.svg" width="100%"/>

</div>

<div align="center">
<a href="#about"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-menu-about.svg" height="34" alt="About"/></a>
<a href="#tech-stack"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-menu-tech.svg" height="34" alt="Tech stack"/></a>
<a href="#projects"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-menu-projects.svg" height="34" alt="Projects"/></a>
<a href="#achievements"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-menu-achievements.svg" height="34" alt="Achievements"/></a>
<a href="#contact"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-menu-contact.svg" height="34" alt="Contact"/></a>
</div>

<a id="about"></a>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-about-night.svg" width="100%" alt="About"/>

B.Tech student at **IIT Kanpur**, working across embedded systems, vehicle dynamics, computer vision, and ML/signal processing — from custom PCBs and ESP32 firmware to the models and dashboards that make sense of the data they produce.

- Embedded systems & sensor fusion (ESP32, I2C, IMUs)
- Vehicle dynamics & ISO 4138 handling analysis
- Computer vision & complex-valued neural networks
- ML / signal processing for tabular and time-series data

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-divider-night.svg" width="100%"/>

<a id="tech-stack"></a>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-tech-stack-night.svg" width="100%" alt="Tech stack"/>

<div align="center">
<br/>
<img src="https://skillicons.dev/icons?i=py,cpp,arduino,pytorch,opencv,sklearn,git,github,vscode&theme=dark" />
<br/><br/>
</div>

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-divider-night.svg" width="100%"/>

<a id="projects"></a>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-projects-night.svg" width="100%" alt="Featured projects"/>

<table>
<tr>
<td width="50%">
<a href="https://github.com/kanak1506/Vision-Based-Chip-Detection">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-chip.svg" width="100%" alt="Vision-Based Chip Detection"/>
</a>
</td>
<td width="50%">
<a href="https://github.com/kanak1506/IMU-Based-Vehicle-Dynamics-Measurement-System">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-imu.svg" width="100%" alt="IMU Vehicle Dynamics System"/>
</a>
</td>
</tr>
<tr>
<td width="50%">
<a href="https://github.com/kanak1506/EE6555-IrisDetection">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-iris.svg" width="100%" alt="EE6555 Iris Recognition"/>
</a>
</td>
<td width="50%">
<a href="https://github.com/kanak1506/ML-Based-Vehicle-Behaviour-Estimator">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-behaviour.svg" width="100%" alt="ML Vehicle Behaviour Estimator"/>
</a>
</td>
</tr>
<tr>
<td width="50%">
<a href="https://github.com/kanak1506/Predictive-Modeling-for-Digital-Offer-Click-Through">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-amex.svg" width="100%" alt="Offer Click-Through Ranking"/>
</a>
</td>
<td width="50%">
<a href="https://github.com/kanak1506?tab=repositories">
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-item-more.svg" width="100%" alt="All repositories"/>
</a>
</td>
</tr>
</table>

<details>
<summary><b>Inspect: Vision-Based Chip Detection</b></summary>

- **Problem:** Metal chips show how well a cut is going, but glare, a spinning workpiece and old chips make them hard to see on video.
- **Approach:** Tracks the tool tip, cleans up glare, finds thin moving ridges, then labels each chip's shape with fixed rules.
- **Result:** Overlap with hand-drawn masks (IoU) rose from 0.061 to 0.168 on 12 test frames. False-positive pixels on 3 chip-free frames fell from 1,168 to 0.

[Open the repository](https://github.com/kanak1506/Vision-Based-Chip-Detection)

</details>

<details>
<summary><b>Inspect: IMU Vehicle Dynamics System</b></summary>

- **Problem:** Measuring how a vehicle rolls and turns usually needs expensive track equipment.
- **Approach:** A custom 2-layer PCB with an ESP32 and a BNO085 motion sensor, reset-safe firmware, and a dashboard that runs the ISO 4138 analysis.
- **Result:** Recovered a known roll gradient to within 0.01% on simulated data. A valid real-world track run is the next step.

[Open the repository](https://github.com/kanak1506/IMU-Based-Vehicle-Dynamics-Measurement-System)

</details>

<details>
<summary><b>Inspect: EE6555 Iris Recognition</b></summary>

- **Problem:** Classic iris matching relies on hand-tuned filters that struggle when lighting changes.
- **Approach:** Finds the iris, unwraps it into a flat strip, then classifies it with a complex-valued network that starts from Gabor filters.
- **Result:** A working pipeline from raw eye image to identity, trained on 200 identities with 717,496 parameters.

[Open the repository](https://github.com/kanak1506/EE6555-IrisDetection)

</details>

<details>
<summary><b>Inspect: ML Vehicle Behaviour Estimator</b></summary>

- **Problem:** Finding out how a vehicle handles normally means building it and testing it on a track.
- **Approach:** Compares Ridge, Random Forest and neural network models, always testing on vehicles the model hasn't seen.
- **Result:** Predicts roll gradient with an R² of 0.76. Understeer is much harder to predict, at 0.21.

[Open the repository](https://github.com/kanak1506/ML-Based-Vehicle-Behaviour-Estimator)

</details>

<details>
<summary><b>Inspect: Offer Click-Through Ranking</b></summary>

- **Problem:** Only 4.81% of the offers shown to card customers get clicked, so picking the right ones is hard.
- **Approach:** Adds 20 engineered features to 770K+ rows, then trains LightGBM and ranks up to 7 offers per customer.
- **Result:** Scored 0.0483 MAP@7 in cross-validation for the American Express Campus Challenge.

[Open the repository](https://github.com/kanak1506/Predictive-Modeling-for-Digital-Offer-Click-Through)

</details>

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-divider-night.svg" width="100%"/>

<a id="achievements"></a>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-achievements-night.svg" width="100%" alt="Achievements"/>

<div align="center">
<br/>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-ach-chips.svg" width="49%" alt="Chip Hunter: mapped metal chips in 4,881 video frames"/>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-ach-circuit.svg" width="49%" alt="Circuit Crafter: designed a 2-layer ESP32 sensor board"/>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-ach-data.svg" width="49%" alt="Data Miner: ranked offers across 770K+ rows for AMEX"/>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-ach-iris.svg" width="49%" alt="Second Sight: trained a complex-valued iris network"/>
<br/><br/>
</div>

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-divider-night.svg" width="100%"/>

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-snake-night.svg" width="100%"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kanak1506/kanak1506/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kanak1506/kanak1506/output/github-contribution-grid-snake.svg" />
  <img alt="github contribution grid snake animation" src="https://raw.githubusercontent.com/kanak1506/kanak1506/output/github-contribution-grid-snake.svg" width="100%"/>
</picture>

<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-divider-night.svg" width="100%"/>

<a id="contact"></a>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-header-contact-night.svg" width="100%" alt="Contact"/>

<div align="center">
<br/>
<a href="https://github.com/kanak1506"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-btn-github-night.svg" height="44"/></a>
<a href="mailto:kanakpotdar15@gmail.com"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-btn-email-night.svg" height="44"/></a>
<a href="https://www.linkedin.com/in/kanak-potdar-217909295/"><img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-btn-linkedin-night.svg" height="44"/></a>
<br/><br/>
</div>

<div align="center">
<img src="https://komarev.com/ghpvc/?username=kanak1506&label=Profile+Views&color=63A83C&style=flat" />
</div>
<img src="https://raw.githubusercontent.com/kanak1506/kanak1506/main/assets/mc-footer-night.svg" width="100%"/>



