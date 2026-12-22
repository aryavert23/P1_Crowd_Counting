# Project 1: Crowd Counting

**Course:** 11761 — Image and Video Analysis

## Overview

During the summer, lifeguards monitor beaches and record information such as
occupancy, sea conditions, and wind. This project explores how image processing
and computer vision can help automate one part of that work: estimating the
number of people present in beach photographs.

The project covers the end-to-end process of an image analysis task:

1. Annotating people in images to create ground-truth data.
2. Designing and implementing a method to detect people and count them.
3. Evaluating the results against the manual annotations.

The choice of algorithm is intentionally open-ended. The goal is to explain why
the selected approach is appropriate and critically assess its performance.

## Data annotation

Use [makesense.ai](https://www.makesense.ai/) to annotate each image:

1. Open **Actions → Edit labels → Add label** and create the label `Person`.
2. Select **Point** and click on the head of every person.
3. If uncertain whether a figure is a person, annotate it when you are at least
   90% sure.
4. Choose **Actions → Export annotations → Single CSV file** to export the
   annotations.

The exported points provide the reference locations and counts used to validate
the algorithm.

## Algorithm design

The implementation should address both identifying people in an image and
counting them. Possible techniques to investigate include:

- Image averaging.
- Histogram equalization or CLAHE.
- Pixel-wise comparison with an image of an empty beach.
- Spatial filters, including derivatives and the Laplacian.
- Kernels designed for crowd counting.
- Morphological thinning.
- Edge detection.

These are starting points rather than requirements. A solution may combine
methods or use a different approach; document the design choices and their
trade-offs.

## Validation

Compare algorithm predictions with the manually annotated ground truth at two
levels:

- **Image level:** Use mean squared error (MSE) between the annotated person
  counts and the predicted counts.
- **Person level:** Measure average accuracy to assess whether individual
  people were correctly identified.

Describe the evaluation data and metrics, report the results, and discuss
limitations or cases where the approach performs poorly.

## Deliverables

- Functional source code in a public GitHub repository.
- A four-page summary focused on the technical work: algorithms, implementation,
  and performance.
- Oral presentation slides focused on the process: decisions and their
  rationale, strengths and shortcomings, and a critical discussion of the
  results.

## Project evaluation

| Component | Weight |
|---|---:|
| Oral presentation | 25% |
| Content | 50% |
| Document | 25% |

### Oral presentation — 25%

| Criterion | What is evaluated | Points |
|---|---|---:|
| Data | Images are correctly annotated. | 2 |
| Algorithm design | The design rationale is explained, and the implementation follows the intended design. | 2 |
| Counting performance | Outputs capture many people and correlate well with the actual number of people. | 3 |
| Image-level validation | Results are validated using an image-level metric. | 1.5 |
| Person-level validation | Results are validated at the individual-person level. | 1.5 |
| **Total** |  | **10** |

#### Presentation skills rubric

| Area | Evaluation criteria | Score |
|---|---|---:|
| **Verbal communication** | Appropriate voice tone and modulation; natural, correct delivery; suitable vocabulary; keeps the audience's attention. | /10 |
| **Non-verbal communication** | Body language and gestures support the presentation; maintains and distributes eye contact; stands upright, moves naturally, and does not turn away from the audience. | /10 |
| **Visual and technological resources** | Slides are visual and engaging; information is relevant and clearly ordered; visual or technological resources enrich the presentation. | /10 |
| **Content and delivery** | Demonstrates mastery and understanding of the subject; communicates ideas to classmates; uses a motivated introduction, organized body, and strong conclusion; stays within the allotted time. | /10 |

**Feedback**

- What specific aspects did you particularly like? What stood out?
- What could be improved, and how would you improve it?

### Document — 25%

| Criterion | What is evaluated | Points |
|---|---|---:|
| Design rationale | The rationale behind the design choices is explained. | 2 |
| Algorithm explanation | The algorithm is clearly introduced using pseudocode, a flow diagram, or a clear written explanation. | 2 |
| Sample images | Sample images are included in the document and/or presentation slides. | 2 |
| Quantitative results | Graphics or tables communicate quantitative results. | 2 |
| Critical discussion | Strengths and weaknesses are discussed and explained. | 2 |
| **Total** |  | **10** |

## Further reading

1. Gao, Guangshuai, et al. “CNN-Based Density Estimation and Crowd Counting: A
   Survey.” *arXiv preprint arXiv:2003.12783* (2020).
2. Idrees, Haroon, et al. “Multi-Source Multi-Scale Counting in Extremely Dense
   Crowd Images.” *Proceedings of the IEEE Conference on Computer Vision and
   Pattern Recognition* (2013).
3. Chan, Antoni B., Zhang-Sheng John Liang, and Nuno Vasconcelos. “Privacy
   Preserving Crowd Monitoring: Counting People without People Models or
   Tracking.” *2008 IEEE Conference on Computer Vision and Pattern Recognition*
   (2008).
