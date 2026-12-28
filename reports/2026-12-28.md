# Robotics arXiv Daily Digest · 2026-12-28

**68 new robotics-relevant papers** · Source: arXiv · Dates in UTC

This digest searches recent submissions in `cs.RO`, `eess.SY`, `cs.AI`, `cs.CV`, and `cs.LG`, then selects papers whose title or abstract matches robotics topics.

## 1. COLD: Correcting Open-Loop Dexterous Trajectories from Reinforcement Learning with LLMs and Human Feedback

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Xing Liu, Jun Wan, Haochen Liu, Zhenyu Zou, Yunlong Dong<br/>
**Submitted:** 2026-12-24 15:33 UTC<br/>
**arXiv:** [2612.41132](https://arxiv.org/abs/2612.41132)

Dexterous trajectories learned by reinforcement learning in simulation often fail on the real robot because of small contact and alignment errors. They are easy to see but hard to turn into corrections of a high-dimensional joint trajectory. We present COLD, which corrects such trajectories with a large language model and human feedback, without retraining the policy. In each iteration, the robot replays the current trajectory open loop, and the operator says in one or two sentences what went wrong. The model analyzes the recorded video, point clouds, and joint data, finds the cause, and outputs a checked change of the trajectory. We demonstrate COLD on a long-horizon, contact-rich assembly task with a 7-DoF arm and a 16-DoF hand: the robot grasps a table leg, aligns and inserts it, releases and repositions the hand, and screws the leg in. Success is difficult because a small error in one stage can make all later stages fail. Seven edits, with a total of 40 real runs, extended the trajectory from grasping and carrying to the full 52 s task. Within two of these edits, insertion improved from 0/5 to 3/3 runs. The robot first completed the whole task 2 h 24 min after the first trial, turning the leg by about 460 degrees and leaving it 3.6 degrees from vertical. These results demonstrate the broad potential of large language models for solving the sim-to-real problem of reinforcement learning in long-horizon dexterous manipulation.

## 2. ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies

**Topics:** Manipulation & Grasping, Motion Planning & Control<br/>
**Authors:** Sooyoung Kim, Nicolas Dickenmann, Sai Haneesh Allu, Daniel Wu, Jack Xu, Ankit Goyal<br/>
**Submitted:** 2026-12-24 18:57 UTC<br/>
**arXiv:** [2612.41434](https://arxiv.org/abs/2612.41434)

Recent work shows that agents based on large language models can act as robot policies that plan movements and adapt them through visual feedback. These results use robots with parallel grippers, and it remains unclear whether the approach extends to dexterous manipulation, where an agent must coordinate multiple joints across the arms, hands and torso. We present ProDigi, an agentic policy for bimanual dexterous manipulation. In a one-time preparation phase, before it sees any task, ProDigi uses a robot model, camera calibration and basic motion-checking tools to write and test its own code for perception, motion planning and grasping. During a task, it plans each second of motion for all 57 joints of the Proception 1 robot from camera images and joint measurements, and then observes the result. To study such agents under controlled conditions, we introduce RoboLab-Dex, which places a simulated Proception 1 in the 120 tasks of the RoboLab-120 benchmark. ProDigi solves 110 of these tasks (91.7%), and 113 (94.2%) with scoring corrections, compared with 89.2% for the best published result on RoboLab-120, which uses the original single-arm robot with a parallel-jaw gripper. Ablation studies show that preparation and a movable waist contribute most to this result, and that a newer model helps more than additional reasoning. On the physical robot, ProDigi succeeds zero-shot in 12 of 15 trials across five tasks, including sorting waste and stacking bowls.

## 3. DexTrust: Learning Dexterous Manipulation from Noisy Hand-Object Estimates in Monocular Videos

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Haoxuan Xu, Yinghao Liu, Chengfeng Zhao, Haoran Xu, Yao Sun, Liang Pan, Yuan Liu<br/>
**Submitted:** 2026-12-24 11:12 UTC<br/>
**arXiv:** [2612.40788](https://arxiv.org/abs/2612.40788)

Learning dexterous manipulation from human videos is important for scaling robot skills. A common approach estimates the hand and object poses from a monocular video and learns the task with reinforcement learning (RL) in simulation. However, the estimated poses are inevitably noisy, and residual errors can remain even after reference refinement. We observe that the reference errors that affect task success change at contact: an error of the whole hand slows down learning before contact, and an error of the fingers can break the grasp after contact. Based on this observation, we present DexTrust, a residual RL framework that decides which part of the reference to trust, and when. A tactile contact gate detects contact from fingertip forces. Before contact, the reward follows the hand-object distance in simulation, and after contact, it follows the motion of the reference object. DexTrust further corrects the bias of the reference online and restarts episodes from pre-contact states that the policy has reached. On DexYCB and TACO, DexTrust outperforms existing methods on three dexterous hands, and on ACE-Data-0 it remains robust as the reference quality decreases. It trains each policy in about half an hour on a single GPU. Project page: https://haoxuanxu1024.github.io/DexTrust/

## 4. AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Haoyin Fan, Yifan Zhang, Xu Yang, Zilong Huang, Xianyu Shu, Longtao Zeng, Hao Chen, Mengjun Chao et al.<br/>
**Submitted:** 2026-12-24 16:24 UTC<br/>
**arXiv:** [2612.41209](https://arxiv.org/abs/2612.41209)

Humanoids must coordinate locomotion, balance, and object manipulation throughout long-horizon tasks. To guide policy improvement and selection, simulation benchmarks must reveal differences in performance that whole-task success rates obscure and reflect how policies compare on real robots. We introduce AWKN-Mark, the first diagnostic simulation benchmark for whole-body loco-manipulation on the EngineAI T800 Pro. It comprises 18 tasks, 62 scored stages, and 1,800 teleoperated demonstrations. The evaluator automatically advances to the next instruction when the robot meets the physical criteria for stage completion, enabling fine-grained evaluation without interrupting task execution. We evaluated six methods in 4,320 simulation trials. In 48 of 61 pairwise comparisons with identical whole-task success rates, mean stage scores revealed differences in how far the methods progressed. Under shifted initial conditions, all six methods showed larger drops in completion rates for grasp adjustment and object placement than for approach and alignment. We calibrated the simulator against real-world measurements and conducted a zero-shot real-to-sim evaluation of Awaken-HI and GR00T N1.7. Simulation preserved their real-world ranking on all four tasks. For Awaken-HI, simulated scores were within 10 percentage points of real-world scores on every task. AWKN-Mark enables researchers to evaluate humanoid loco-manipulation at scale, identify which skills need improvement, and screen policies for real-world deployment.

## 5. AdaFF-SLAM: Dense Monocular SLAM with Adaptive Feed-forward Mapping

**Topics:** Perception & SLAM<br/>
**Authors:** Lipu Zhou, Yaoyun Kang, Shengkai Sun, Junxiang Pang<br/>
**Submitted:** 2026-12-24 14:46 UTC<br/>
**arXiv:** [2612.41073](https://arxiv.org/abs/2612.41073)

Dense monocular simultaneous localization and mapping (SLAM) is a fundamental problem in robotics. Recent advances in feed-forward models (FFMs) have demonstrated remarkable capabilities in dense geometric reconstruction, opening up new possibilities for dense monocular SLAM. Typically, existing methods sequentially apply pre-trained FFMs to arriving images. The domain gap between training data and target scenes may degrade geometric prediction accuracy, while discrepancies across successive predictions may undermine the global consistency of the reconstructed map. To address these challenges, we propose AdaFF-SLAM, a dense monocular SLAM framework that performs online adaptation of an FFM to improve the accuracy and global consistency of dense reconstruction. Specifically, we leverage known camera intrinsics, together with camera poses and sparse 3D landmarks estimated by a sparse visual SLAM system, to provide geometric supervision for FFM adaptation. We further employ low-rank adaptation (LoRA) to enable parameter-efficient online fine-tuning. Our framework consists of three modules: (1) a sparse SLAM module, which provides real-time camera pose estimation and sparse 3D reconstruction; (2) a local dense mapping module, which employs the adapted FFM to efficiently generate dense local maps for downstream robotic tasks; and (3) an FFM adaptation module, which progressively refines the FFM to improve the global consistency and geometric accuracy of the reconstructed map. To the best of our knowledge, AdaFF-SLAM is the first framework to exploit sparse visual SLAM estimates for online adaptation of FFMs in dense monocular SLAM. Extensive experiments demonstrate that AdaFF-SLAM outperforms state-of-the-art methods in terms of geometric reconstruction quality. Our code will be available.

## 6. SteerWBC: Precise and Steerable Whole-Body Control for Humanoids

**Topics:** Manipulation & Grasping, Motion Planning & Control, Humanoids & Legged Robots<br/>
**Authors:** Jingze Zhang, Ziyu Meng, Dianyi Yang, Min Yang, Haoyu Shao, Xianhao Wang, Zimeng Yuan, Song-Chun Zhu et al.<br/>
**Submitted:** 2026-12-24 09:28 UTC<br/>
**arXiv:** [2612.40660](https://arxiv.org/abs/2612.40660)

Humanoid manipulation data remains scarce, while demonstrations from human hands, hand-held grippers, and other robots are far more abundant. Reusing these sources for humanoids requires a whole-body controller that executes sparse 6D keypoint trajectories with millimeter-level precision and coordinated body support. Existing imitation-based whole-body trackers, often lacking global position feedback, drift by several centimeters, whereas decoupled controllers recover end-effector precision at the cost of whole-body coordination. We present SteerWBC, a whole-body controller built to execute sparse keypoint trajectories steerably and precisely. We train a single masked Transformer directly with RL on a curated, physics-verified loco-manipulation corpus to track any of eight subsets of six keypoints spanning the pelvis, head, wrists, and ankles. Rather than imitating full-body reference motions, SteerWBC uses command-dependent supervision to focus precision on commanded keypoints while letting the supporting body coordinate and uncommanded arms balance, and feeds explicit heading-frame pose errors to suppress global drift. Across 1,383 unseen loco-manipulation test motions (9.8 h), SteerWBC achieves 7.0-7.2 mm wrist error (nearly $3\times$ lower than Anchor 1 and $7\times$ lower than ScaleBFM) and holds millimeter-level error on gripper and humanoid trajectories. Experiments in simulation and on a real Unitree G1 show that SteerWBC can directly replay demonstrations from other embodiments and serve as the execution layer for closed-loop visuomotor policies.

## 7. A two-finger harvesting end-effector with belt-driven active surfaces for in-hand reorientation and continuous transfer of fruit: design analysis and laboratory proof of concept

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Ashan M. Kariyapperuma, Hussein Gharakhani, Sree Kalyan Patiballa, Dong Chen<br/>
**Submitted:** 2026-12-24 17:36 UTC<br/>
**arXiv:** [2612.41306](https://arxiv.org/abs/2612.41306)

Most fruit harvesting end-effectors hold the fruit on static contact surfaces, so the arm must return to a release point after each detachment. This study presents a belt-type two-finger end-effector whose actively driven finger surfaces grip the fruit, reorient it in the hand and carry it out of the end-effector after detachment. A design analysis sized the finger opening for 51 to 95 mm fruit, bounded the contact distance between a published apple tissue force limit and the friction needed to twist off the smallest fruit, and related belt motion to fruit transfer and rotation. The end-effector, mounted on a three-axis linear arm, was evaluated in three laboratory tests. In grip tests on 42 apples and tomatoes of six types, every fruit was held through detachment and transfer at its stable gripping angle, which decreased linearly with diameter and remained at or above the predicted first-contact angle. Opposite belt motion corrected initial orientation deviations of 10° to 30° in the held fruit with an effective slip factor of 0.91, leaving a mean absolute final deviation of 1.9°, whereas wrist rotation aligned the end-effector with the fruit before gripping to within 0.8° on average. In a canopy test with camera-based localization, continuous pick-and-transfer reduced the time for five fruits by 35.0 $\pm$ 1.7% compared with pick-and-place, and 47 of 50 picking attempts succeeded. These results demonstrate, as a laboratory proof of concept, that a single belt-driven mechanism can combine grasping, in-hand reorientation and continuous fruit transfer, with dimensions set by design relations.

## 8. One-shot contact-rich manipulation via keypoint-anchored retargeting

**Topics:** Manipulation & Grasping<br/>
**Authors:** Xinjian Deng, Jianhua Liu, Haozhe Wang, Huishi Huang, Hao Gong, Marcelo H. Ang<br/>
**Submitted:** 2026-12-24 16:08 UTC<br/>
**arXiv:** [2612.41192](https://arxiv.org/abs/2612.41192)

Retargeting a demonstrated manipulation skill to a new scene requires millimeter-level precision even though the object's appearance, scale and pose have all changed - the situation of one-shot robot programming on short-batch lines, where a fixture is rebuilt every few days and no data budget exists to retrain a policy. We present a retargeting method that consumes one demonstration and trains nothing. It separates what is visually ambiguous from what is computable: a vision-language model answers a few multiple-choice questions - chiefly, which two of the points marked on the image are the object's axial endpoints - and once those answers are fixed, the object's six-degree-of-freedom pose follows in closed form from four keypoints built from the segmentation mask and depth image. A bounded registration refines the pose and admittance control absorbs the residual contact error. On a five-task simulation benchmark the pipeline succeeds in 81% of 300 trials given correct discrete answers, and in 68% with the open model Qwen3-VL-32B answering them, against 45% for a mark-based and 23% for a constraint-writing baseline on the same scenes; on a second model family the lead over the mark-based baseline disappears, so it is a property of the model as much as of the interface. On a physical UR3 arm the pipeline completes 34 of 50 rollouts across five contact-rich tasks. Because success rests on a handful of countable answers, a deployment can be checked in advance: about 60 offline queries per task separated the two models tested before any rollout.

## 9. A 28nm Tactile-to-Control Processor Enabling 4.6-ms, 1.4-mJ/Loop Agile Reaction for Scalable Dexterous-Hand Sensing

**Topics:** Manipulation & Grasping<br/>
**Authors:** Shuyuan Zhang, Zizhu Chen, Tengxun Ye, Yuan Yin, Yixuan Li, Hanqing Lu, Keyu Guo, Huazhong Yang et al.<br/>
**Submitted:** 2026-12-24 10:55 UTC<br/>
**arXiv:** [2612.40755](https://arxiv.org/abs/2612.40755)

This work presents a 28nm tactile-to-control processor for low-latency reaction with scalable dexterous-hand sensing, supporting vision-based and taxel-array inputs. It features morphology-aware pruning for 1kHz contact monitoring, reconfigurable streaming-to-sparse dataflow reducing on-chip buffering by 3.3$\times$, and QP-based force control with linear-scale latency. The prototype achieves a 4.6ms, 1.4mJ tactile-to-control reaction at 0.9V/520MHz, delivering 62$\times$ higher energy efficiency than a flagship AI MCU.

## 10. PPATO: Whole-Body Trajectory Optimization with a Tracking-Policy Prior for Humanoid-Object Interaction

**Topics:** Manipulation & Grasping, Motion Planning & Control, Humanoids & Legged Robots<br/>
**Authors:** Wenxuan Ma, Jens Beißwenger, Anna Manasyan, Georg Martius, Wieland Brendel<br/>
**Submitted:** 2026-12-24 16:51 UTC<br/>
**arXiv:** [2612.41247](https://arxiv.org/abs/2612.41247)

Physics-based retargeting of human motions provides dynamically feasible trajectories as high quality training data for general robot control, but retargeting whole-body motions that involve human-object interaction is difficult. Trajectory optimization, the main approach to this problem, has so far worked mostly on hand-only manipulation clips or full-body motions without objects. We present Policy-Prior-Anchored Trajectory Optimization (PPATO), which extends this success to whole-body manipulation by introducing a general locomotion-tracking policy into the optimization loop. This surprisingly simple addition provides a strong prior for whole-body optimization that shrinks the effective search space. It allows the solver to concentrate more on handling the objects rather than keeping balance and refining body posture. With PPATO, the retargeted motions achieve an 87.2% success rate on OMOMO and halves the object tracking error of the strongest baseline. It is also 1.4x faster because it needs only half as many samples per iteration. Using these higher-quality retargeted motions, we train a multi-clip box-carrying policy that achieves an 89.1% success rate in simulation. Together, these results establish PPATO as a scalable source of physically consistent whole-body interaction data, a key step towards general-purpose humanoid loco-manipulation policies.

## 11. YanLing: Contact-Centric Humanoid Skill Learning from Language and Human Demonstrations

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Minghua Liu, Bingqing Zhao, Han Yu, Yuchen Huang, Yifan Wang, LingTak Chung, Jintao Xu, Xinzhou Wang<br/>
**Submitted:** 2026-12-24 16:47 UTC<br/>
**arXiv:** [2612.41243](https://arxiv.org/abs/2612.41243)

YanLing turns language requests and human demonstrations into whole-body humanoid skills. It represents each interaction through contacts between the robot and moving surfaces. These contacts guide dexterous retargeting, let a single demonstration support multiple approaches and layouts, and provide targets for object-conditioned control. Across 47 object types in GRAB, YanLing completes 84.5% of guided tabletop replays (153 of 181). On 400 layout requests, contact-aware search and trajectory refinement produce 325 motor demonstrations that pass independent free-base replay, 6.5 times the yield of direct command transfer. In 204 paired trials with a pedal bin displaced by 4 cm, the controller opens the lid beyond one radian in 98.0% of trials with object feedback and 21.6% without it. On a physical Unitree G1, we demonstrate coordinated reaching, grasping and stepping in refrigerator opening, can retrieval and paper disposal.

## 12. From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf

**Topics:** Manipulation & Grasping, Motion Planning & Control, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Yichong Zhang, Jiayi Qian, Yanxiang Zhu, Zizhuo Wang, Jason Jabbour, Zishen Wan<br/>
**Submitted:** 2026-12-24 13:13 UTC<br/>
**arXiv:** [2612.40954](https://arxiv.org/abs/2612.40954)

Embodied AI policies are increasingly capable, but their growing computational demands strain robots' limited onboard compute and energy budgets. Improving efficiency requires a systematic understanding of execution costs and bottlenecks. Yet existing evaluations (1) lack comparable measurement, (2) overlook co-execution interference between high-level policies and low-level control, and (3) often use inference metrics as a proxy for task-level efficiency. As a result, published efficiency numbers are hard to compare and hide control delays and task costs. We present EmbodiedPerf, a benchmark suite and methodology for comparable, interference-aware, and task-grounded efficiency evaluation. It covers manipulation, whole-body control, and co-execution across diverse task suites, runtimes, and server and edge platforms. Its unified contract standardizes inference- and task-level latency and energy measurements alongside task outcomes. Characterizing these workloads reveals insights that guide two applications: a performance model linking operator- and inference-level costs to task efficiency, and Policy Backbone, a runtime that coordinates policies on a shared GPU. Given measured call and action counts, the model captures the effects of four optimizations with task-latency and energy errors within 11.2% and 3.1%. Relative to uncoordinated co-execution on the same backends, Policy Backbone reduces control P99 response time by up to $5.8\times$ on Jetson Thor, $3.0\times$ on H100, and $2.8\times$ on Jetson Orin, and raises a humanoid controller's landing success in closed-loop simulation from 28 to 47 of 50 trials. Together, EmbodiedPerf and its applications provide a common basis for measuring, understanding, and improving the efficiency of embodied AI systems. Project page: https://wan-research-group.github.io/EmbodiedPerf/.

## 13. HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model

**Topics:** Perception & SLAM<br/>
**Authors:** Junxiang Pang, Lipu Zhou<br/>
**Submitted:** 2026-12-24 15:27 UTC<br/>
**arXiv:** [2612.41122](https://arxiv.org/abs/2612.41122)

Gaussian Splatting (GS) enables SLAM systems to construct dense maps with high-quality rendering, but balancing localization accuracy, rendering quality, and computational efficiency remains challenging. Classical sparse SLAM provides efficient localization but limited geometric priors for Gaussian mapping, while learning-based dense visual estimation introduces substantial computational costs. Geometric foundation models (GFMs) offer an alternative by providing dense geometric priors through feed-forward inference. Therefore, we propose HyViGS-SLAM, an efficient hybrid GS-SLAM system that combines classical visual-inertial estimation with GFM in an asynchronous architecture. A classical visual-inertial estimator provides real-time pose estimates, while a GFM predicts dense geometric priors. The Gaussian mapper incrementally constructs and optimizes the map using these geometric priors. To further improve mapping efficiency, we organize Gaussian map expansion and optimization at the batch level and decouple density control from the number of optimization iterations. Experiments on multiple real-world datasets demonstrate that HyViGS-SLAM achieves competitive localization accuracy and high-quality rendering while reducing computational and memory requirements. Across ORI sequences R03-R05, HyViGS-SLAM achieves 2.36 to 3.02 times the reported frame rates of VINGS-Mono and VIGS-SLAM, with 57.9% to 71.8% lower reported peak GPU memory usage. We will release our source code at https://geneta2580.github.io/HyViGS-SLAM.io/.

## 14. Motion World Models for Robot Control

**Topics:** Motion Planning & Control, Learning & Embodied AI<br/>
**Authors:** Xiang Li, Yichi Zhang, Kanchana Ranasinghe, Ryan Burgert, Michael S. Ryoo<br/>
**Submitted:** 2026-12-24 18:59 UTC<br/>
**arXiv:** [2612.41448](https://arxiv.org/abs/2612.41448)

We introduce Motion World Models (MWMs), a framework for language-conditioned robot control that jointly predicts future RGB frames, dense pixel motion, and relative depth with RGB-only visual conditioning. MWMs adapt a pretrained image-text-to-video diffusion model into a Motion Dreamer. Given the current RGB observation and a language instruction, the Motion Dreamer predicts a video using view tiling to combine camera views and all three modalities in each frame. The predicted motion and geometry make future scene changes explicit, providing richer cues for robot control than RGB alone. Then a transformer Action Expert maps the Motion Dreamer's internal features to robot action chunks in one forward pass. Our joint training design makes effective use of the pretrained diffusion model, enabling adaptation with limited data and modest fine-tuning. Joint motion and depth prediction also improves the quality of predicted RGB frames. Across multiple robot learning benchmarks, MWMs achieve higher task success rates than strong baselines, including RGB-only world models. We release the code and models at https://lostxine.github.io/MWMs/.

## 15. RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Zhexuan Xu, Yuchen Yan, Zuojun Li, Ke Cheng, Changwei Peng, Hao Lin, Chunyang Zhu, Zhen Guo et al.<br/>
**Submitted:** 2026-12-24 18:58 UTC<br/>
**arXiv:** [2612.41437](https://arxiv.org/abs/2612.41437)

Recent advances in robot-use agents (RUAs) show that vision-language models can learn manipulation via online reinforcement learning (RL) without costly teacher demonstrations. Yet scaling tasks within a single simulator still shares one physical model; training across simulators introduces variations in appearance, dynamics, and embodiment that complicate exploration and training, but can improve generalization. We introduce RUA-R1, a generalist RUA trained from Qwen3.8-27B via online RL alone across 13,890 scenarios spanning seven simulators, five physics engines, and ten robot embodiments. To support learning at this scale, RUA-Harness enables cross-embodiment exploration through 3D geometric perception, action chunking, and a shared coordinate frame; RUA-Infra balances asynchronous rollouts despite a 20x episode-duration skew; and DAGPO (Decoupled Asynchronous Group Policy Optimization) pairs asynchronous optimization with a progressive frontier curriculum. Our central finding is that simulator diversity changes how physical generalization scales with experience. At a fixed update budget, training on more simulators improves sample efficiency and transfer. As interaction scales, uniform training in fixed domains plateaus, whereas pairing broader simulator and task coverage with frontier sampling sustains gains across unseen perturbations, simulators, and embodiments. Across LIBERO, LIBERO-PRO, RoboLab-120, and RoboTwin 2.0, RUA-R1 reaches 80.0% average success (+60.1 percentage points over Qwen3.8-27B), achieving 89.0% on LIBERO and 88.3% on zero-shot LIBERO-PRO while preserving general multimodal, math, and coding capabilities. RUA-R1 transfers zero-shot to four single- and dual-arm physical robot platforms, matching GPT-6 Astra in paired trials with up to a 3.1x end-to-end speedup.

## 16. Strategic UAV Traffic Management For Inter-Operator Systems

**Topics:** Navigation & Autonomy<br/>
**Authors:** Yan-Wei Chen, Li-Hsing Yen, K. I. Wong<br/>
**Submitted:** 2026-12-24 16:00 UTC<br/>
**arXiv:** [2612.41175](https://arxiv.org/abs/2612.41175)

The growing low-altitude economy makes unmanned aerial vehicle (UAV) operations pivotal to urban mobility, yet sharing airspace among competing operators poses a challenge to commercial privacy. While centralized strategic management ensures flight safety, a single cost model cannot satisfy operators' distinct commercial preferences. This study proposes a two-tier decentralized strategic management aligned with the FAA's concept of operations. Operators plan locally via a cooperative heuristic shaped by their own commercial preferences, while a service provider arbitrates cross-operator conflicts through a rule-based protocol without observing those preferences. In a city-scale simulation with three heterogeneous operators, no uniformly imposed weight profile under centralized management can satisfy all operators, whereas the decentralized one satisfies each. To our knowledge, this is among the first frameworks in which operators generate trajectories under their undisclosed commercial objectives while cross-operator conflicts are blindly arbitrated, thereby bridging engineering feasibility and commercial viability for future UAV traffic management.

## 17. WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models

**Topics:** Learning & Embodied AI<br/>
**Authors:** Hankyeol Kim, Jinwoo Park, Woojun Lee, Jaeik Park, Pilsung Kang<br/>
**Submitted:** 2026-12-24 14:15 UTC<br/>
**arXiv:** [2612.41035](https://arxiv.org/abs/2612.41035)

In Weight Space Programming, a large language model writes a program that computes a weight update. To assess the potential of this approach for efficient and stable robot learning, we test how well edits transfer across tasks and which skills the robot retains. We study a program that edits one visual projection in a vision-language-action policy. It uses the projection's original output on a clean image as the target for a perturbed image of the same state. Our experiments with SmolVLA and X-VLA on LIBERO and Meta-World distinguish reuse of the editing rule from reuse of the update itself. Under camera rotation, SmolVLA succeeds in 59.6% of trials before editing and 58.0% with an update from other tasks. Running the same program on each task's images raises success to 77.7%. With one joint edit per visual change, success rises in seven of eight settings on tasks that supply no calibration images. In three of those seven, success falls on clean images. Under blur, however, one X-VLA edit restores 21 of 32 lost successes and retains all 32 successes on clean images. A shared update can thus reduce the need for task-specific observations, but its value depends on which skills the robot retains.

## 18. SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Wenzhi He, Yang Li<br/>
**Submitted:** 2026-12-24 13:06 UTC<br/>
**arXiv:** [2612.40948](https://arxiv.org/abs/2612.40948)

Vision-language-action (VLA) models and visuomotor policies have advanced robot manipulation, yet their generalization to unseen environments remains limited by the lack of environment diversity in training data. Real-world data collection is costly, while existing synthetic data generation approaches often struggle to simultaneously achieve environment diversity, visual realism, scalability, and efficiency. We introduce SplatWorlds, a generative robot data engine built on 3D Gaussian Splatting (3DGS) world model that efficiently scales visual environment diversity. Our key insight is to decouple static visual environments from dynamic robot-object interactions. SplatWorlds automatically generates diverse and visually realistic 3DGS scenes, converts them into robot manipulation environments, collects physics-grounded interaction seeds once, and reuses them across multiple environments through low-cost offline environment recomposition. On a single H20 GPU, offline recomposition takes 3.2 seconds per sample, providing a $2{,}076.8\times$ marginal speedup over the 2D world model Cosmos 3. Moreover, we construct SplatWorlds-1K with 1,116 3DGS manipulation environments for diverse robot data synthesis, and SplatWorlds-Benchmark for policy evaluation across four unseen environment sources. Across these environments, $π_{0.5}$ trained on SplatWorlds data achieves an average success rate of 82.7%, compared with 72.4% for the best RoboSplat setting. When combined with limited real-world data, SplatWorlds further improves the real-world success rate of $π_{0.5}$ from 72.2% to 91.1%. These results demonstrate efficient scaling of environment diversity and improved cross-environment generalization.

## 19. Semantic-ATDOM: Open-Vocabulary Semantic Active TDOM Generation from UAV Imagery

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Wanyun Li, Zipeng Xu, Shiquan Liu, Yifei Yu, Tengfei Wang, Zongqian Zhan, Xin Wang<br/>
**Submitted:** 2026-12-24 12:05 UTC<br/>
**arXiv:** [2612.40864](https://arxiv.org/abs/2612.40864)

Near real-time semantic TDOM (True Digital Orthophoto Map) generation from UAV imagery is crucial for disaster response, demanding active, low-latency processing during image acquisition. We present Semantic-ATDOM, a novel framework that actively generates semantic 2D panoramic maps via integrating online SfM, incremental 3D Gaussian Splatting (3DGS) optimization, and 2D open-vocabulary segmentation. Specifically, we enhance incremental 3D Gaussian optimization with a hierarchical structure, propagating pixel-wise semantic labels from foundation models to 3D Gaussians via reliability-weighted mapping. To address inconsistent cross-view semantic labels, we introduce a multi-view fusion mechanism that incrementally updates semantic states of Gaussians using historical and incoming image contexts. For robust orthographic output, a heuristic strategy eliminates Gaussians with excessive scale and insufficient viewing-direction support. Experiments show that our framework achieves competitive performance compared to state-of-the-art methods on indoor scenes, and consistently outperforms existing approaches in semantic accuracy and per-image latency on large-scale UAV scenes. Project page: https://semantic-atdom.pages.dev/

## 20. Hi-H2H: Human Motion Mid-Training for Data-Efficient Humanoid Learning

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Ming Yang, Lulu Tang, Zhaowei Lu, Xin Deng, Hao Ji, Jingming Wu, Siyu Chen, Xinrun Xu et al.<br/>
**Submitted:** 2026-12-24 10:56 UTC<br/>
**arXiv:** [2612.40758](https://arxiv.org/abs/2612.40758)

Learning long-horizon whole-body loco-manipulation requires diverse, temporally coherent demonstrations that are costly to collect through humanoid teleoperation. While internet data offer a scalable alternative, effective transfer requires both visual and motion alignment with target tasks. We propose Hi-H2H, a framework that introduces task-oriented human data as an intermediate training stage between policy pretraining and real-robot post-training. We build a wearable system to synchronously capture egocentric video, whole-body motion, and hand motion during task execution, without requiring a physical robot. We further investigate three motion-supervision interfaces: human-space poses, robot-space joint targets, and simulation-based controller tracking. Our results show that robot-space joint supervision improves motion prediction over human-space poses. Across two policy backbones and five long-horizon tasks, Hi-H2H achieves success rates of \textbf{84\%} with GR00T and 76\% with FasterWAM, matching robot-only training while reducing real-robot demonstration time by up to 66.7\%.

## 21. R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yiqi Deng, Jiafeng Xu, Haoming Xu, Xiaowen Chang, Xiurui Guo, Yaqing Xu, Hao Dong<br/>
**Submitted:** 2026-12-24 10:44 UTC<br/>
**arXiv:** [2612.40741](https://arxiv.org/abs/2612.40741)

Robotic manipulation is inherently partially observable: similar observations may require different actions depending on interaction history. Many existing vision-language-action (VLA) and world-action model (WAM) policies learn action generation primarily through action-denoising objectives (e.g., diffusion or flow matching), and memory-augmented extensions often inherit these objectives when fine-tuned end-to-end. However, policies trained with these objectives may fit the aggregate action distribution associated with similar observations without adequately resolving history-dependent action choices. This suggests a potential supervision mismatch: action denoising alone may provide an insufficient training signal for learning to extract, retain, and utilize decision relevant memory. We present R3M-WAM (Rethinking Recurrent and Real-Time Memory), a lightweight memory-adaptation framework that strengthens memory learning in pretrained VLA and WAM policies through non-denoising auxiliary supervision, instantiated in this work as latent-action prediction and future-feature prediction. Its fixed-size recurrent state aggregates interaction history through online updates at action-chunk boundaries. The auxiliary branches predict these targets from cur- rent observations and accumulated memory. Designed for plug-and-play integration with large-scale pretrained VLA and WAM policies, R3 M-WAM integrates memory learning into a single stage of downstream post-training or task-specific fine-tuning. Experiments in simulation and on real robots demonstrate strong performance in memory-dependent decision-making and robotic manipulation.

## 22. Leveraging Generative Uncertainty Modeling for Distributionally Robust Offline Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Jiaqi Wen, Xi Chen, Laixi Shi, Jianyi Yang<br/>
**Submitted:** 2026-12-24 17:31 UTC<br/>
**arXiv:** [2612.41298](https://arxiv.org/abs/2612.41298)

Distributionally robust offline RL addresses the challenge of distribution shift of deployment environment by optimizing policies against an uncertainty set of environment dynamics. The uncertainty-set design is critical: it should capture diverse distribution shifts for robustness while excluding unrealistic shifts that lead to overly pessimistic policies. Existing methods often assume rectangular uncertainty, which can combine locally worst-case transitions that cannot coexist in a single environment. Many also rely on standard distribution discrepancy measures:Φ-divergences ignore support-space geometry, while Wasserstein sets can be computationally challenging in high-dimensional continuous settings. To capture non-rectangular, diverse yet plausible shifts, we construct a generative uncertainty set using flow models which can generate diverse and plausible trajectories. The proposed set captures temporally coupled dynamics shifts through shared model parameters while maintaining consistency with offline data via a tractable flow-matching constraint that implies a Wasserstein bound. Building on this uncertainty model, we develop Generative Uncertainty-Augmented Robust Offline RL (GURO-RL), which addresses value evaluation and adversarial optimization under flow-based uncertainty and finite offline data. Experiments across multiple applications demonstrate that GURO-RL improves policy robustness under diverse distribution shifts.

## 23. RL4BEM: a Reinforcement Learning Framework for Building Energy Management

**Topics:** Learning & Embodied AI<br/>
**Authors:** Tiziano Tezze, Alessandro Farinelli, Alberto Castellini<br/>
**Submitted:** 2026-12-24 17:14 UTC<br/>
**arXiv:** [2612.41278](https://arxiv.org/abs/2612.41278)

Hybrid energy systems, such as multi-source heat pumps, can improve HVAC and Building Energy Management (BEM) efficiency by exploiting renewable energy sources. However, their availability may depend on several variable conditions, such as weather, which introduce substantial uncertainty. Reinforcement Learning (RL) can address this challenge by learning adaptive control policies that respond to changing operating conditions while improving occupant comfort and reducing energy and maintenance costs. Yet, dedicated environments for developing and benchmarking RL methods in HVAC and BEM remain limited. We address this gap with Reinforcement Learning for Building Energy Management (RL4BEM), a modular framework for designing, implementing, and evaluating RL-based BEM strategies. RL4BEM is compatible with standard RL algorithms, environments, and libraries, and provides an extensible interface for integrating custom Python-implemented systems with EnergyPlus, enabling physically grounded evaluation across residential buildings and operating conditions. As a proof of concept, we introduce Living Lab, an environment based on the real-world case study. Living Lab is equipped with a multi-source heat pump and thermal battery. The RL agent generates the required thermal load, selects the most suitable heat source, and regulates battery operation to maintain a user-defined comfort level. Experimental results demonstrate the potential of RL4BEM for developing and evaluating RL-based BEM controllers against rule-based strategies to exploit multiple available resources across complex device configurations and weather conditions.

## 24. Improving Plasticity in Continual Reinforcement Learning via Orthogonal Equivalence Transformation

**Topics:** Learning & Embodied AI<br/>
**Authors:** Guodong Zheng, Qiyang Zhou, Enneng Yang, Sijie Yang, Yihan Chen, Yan Sun, Peng Wang, Xiaochun Cao et al.<br/>
**Submitted:** 2026-12-24 16:08 UTC<br/>
**arXiv:** [2612.41191](https://arxiv.org/abs/2612.41191)

In continual reinforcement learning (CRL), an agent's ability to learn new tasks can gradually decline as training progresses, a phenomenon known as loss of plasticity. Recent studies have explored orthogonal regularization to mitigate this decline. However, our analysis of several such methods reveals a trade-off between enforcing orthogonality in the weight matrices and adapting to new tasks. We also find that (1) regularization can preserve plasticity even when the target singular values come from a randomly initialized matrix and (2) keeping update magnitudes consistent across hidden layers can improve performance. Motivated by these observations, we propose COET, a framework for CRL based on orthogonal equivalence transformations. Concretely, COET applies orthogonal transformations to both sides of each hidden weight matrix, preserving its initial singular values without adding a spectral penalty to the task loss. We construct these transformations using the exponential map, the Cayley transform, or the polar retraction. To reduce computational cost, we present efficient approximations to all three maps and derive their local error bounds under a common budget of matrix multiplications. We also incorporate a consistent update rule that to keep weight updates comparable in magnitude. Finally, we conduct experiments on MetaWorld, the DeepMind Control Suite, and Procgen to evaluate COET's ability to preserve plasticity.

## 25. MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yifan Chang, Jiangnan Shao, Xiaofeng Wang, Guosheng Zhao, Xinyu Zhou, Hengtao Li, Boyuan Wang, Guan Huang et al.<br/>
**Submitted:** 2026-12-24 15:30 UTC<br/>
**arXiv:** [2612.41128](https://arxiv.org/abs/2612.41128)

Vision-language-action (VLA) models have recently achieved remarkable progress through large-scale pretraining followed by supervised fine-tuning and reinforcement learning, particularly with the emergence of flow-based policies. However, existing post-training methods primarily optimize individual manipulation tasks and struggle to extend to multi-task settings. A promising direction is On-Policy Distillation (OPD), which enables continual policy improvement from student-generated trajectories, but adapting OPD to flow-based VLA models remains an open challenge. In this paper, we propose MF-OPD, the first On-Policy Distillation framework for flow-based VLA models, enabling effective multi-task post-training while remaining practical for real-world robotic deployment. Building on the ReinFlow formulation, we recast the deterministic flow sampling process as a stochastic one and derive a per-step on-policy distillation objective over continuous action chunks. To eliminate the need for expensive online teacher interaction, we introduce an Offline Observation Buffer, which preserves on-policy supervision by accumulating observations from student rollouts. Furthermore, we propose Teacher Confidence Weighting to mitigate unreliable supervision under out-of-distribution observations, leading to more stable and effective optimization. Extensive experiments in both simulation and real-world environments demonstrate that MF-OPD consistently outperforms existing post-training baselines on diverse multi-task manipulation benchmarks, achieving an average improvement of 19.3% in simulation and 36.7% on real-world tasks while remaining practical for deployment on physical robots.

## 26. Manicraft: Agentic Manipulation of Articulated Objects

**Topics:** Manipulation & Grasping<br/>
**Authors:** Fernando Julio Cendra, Shangzhe Wu, Gül Varol<br/>
**Submitted:** 2026-12-24 14:20 UTC<br/>
**arXiv:** [2612.41040](https://arxiv.org/abs/2612.41040)

Learning to manipulate articulated objects requires diverse data that couple hand motion, contact, and part articulation. Capturing such data requires physical objects, human demonstrations, and 3D annotation or reconstruction, and the captured motion must be retargeted and tracked before it can be executed in physics simulation. Agentic coding is emerging as an approach to synthetic data generation, with recent methods constructing articulated 3D assets as executable programs that an agent iteratively runs and revises. We present Manicraft, an agentic framework that extends this approach from asset construction to hand-object interaction, synthesizing manipulation episodes from simulation-ready articulated assets and task instructions. A large language model (LLM) agent selects contact candidates derived from asset geometry, adapts reusable hand templates, assigns hand roles, and writes executable motion programs. It tests these programs in physics simulation and revises them using feedback on contact, articulation progress, and object base motion, without per-object demonstrations or manually annotated affordance keypoints. Using Manicraft, we construct Manicraft-20K, a dataset of 23,316 simulation-ready manipulation episodes over 7,914 object instances from 240 categories. Experiments show that Manicraft outperforms baseline methods on articulated manipulation tasks, and that pretraining on Manicraft-20K data improves performance on hand-object motion generation tasks.

## 27. GCL-MAD: Graph-Guided Conflict Localization for LLM Multi-Agent Debate

**Topics:** Perception & SLAM<br/>
**Authors:** Qiqi Wan, Jingyun Zhang, Hao Peng, Li Sun, Zhenhao Huang, Na Han, Cunli Mao, Min He et al.<br/>
**Submitted:** 2026-12-24 14:06 UTC<br/>
**arXiv:** [2612.41017](https://arxiv.org/abs/2612.41017)

Multi-agent debate (MAD) has emerged as a promising paradigm for improving the reasoning capabilities of large language models. However, final decisions in existing MAD may be influenced by arguments presented with greater fluency or confidence rather than the actual correctness of reasoning. Moreover, intermediate reasoning errors are often embedded within plausible complete reasoning trajectories, making it difficult to identify which specific steps are responsible for an incorrect conclusion. To address these limitations, we propose \method{}, a structured multi-agent debate framework that shifts debate from exchanging complete reasoning trajectories to reasoning about verifiable epistemic components. Specifically, outputs from agents with complementary roles are organized into structured fields, such as an answer, assumptions, or skeptical points or boundary conditions, with each populated field represented as one epistemic component node. Based on these components, a graph-construction agent organizes potential relationships among these components into an Epistemic Conflict Graph, where conflict edges are associated with explicit rationales describing their underlying causes. Guided by this graph, \method{} identifies conflict-related edges and their associated components, enabling targeted verification only within these regions rather than re-verifying complete reasoning trajectories. Experiments across six reasoning benchmarks and two backbone models show that \method{} consistently improves reasoning performance and supports more reliable answer correction through localized verification.

## 28. Reinforcement Learning from Outcomes Underpays Checking Evidence and Withholding Rare Forbidden Actions in Tool-Using Agents

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yannick Limmer<br/>
**Submitted:** 2026-12-24 12:45 UTC<br/>
**arXiv:** [2612.40924](https://arxiv.org/abs/2612.40924)

Motivated by reports of tool-using agents acting without permission, we study why such failures can persist even when training rewards only compliant outcomes. In paired simulations where one record determines whether to act or seek approval, we prove that the violation rate on denied requests is at least the fraction of authorized requests completed successfully without checking. Yet a correct guess earns as much as a decision based on evidence, and rare denials give the agent few opportunities to learn when to stop. Replaying the same tool calls under both conditions identifies informative checks that we can reward or insert into other training episodes. On DojoGrant, 8/32 runs of tuned Group Relative Policy Optimization (GRPO) failed to check consistently, compared with none when we inserted checks from peer episodes. Reducing the share of denied training requests from half to 0.05 raised violation risk in all 5 settings across 4 model families, mainly because agents acted despite evidence of denial. Giving denied requests more weight in GRPO partially reversed this increase.

## 29. Coordinated Denoising Stabilizes Cooperation in Diffusion Multi-Agent Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Antao Xiang, Hohei Chan, Jiexin Wang, Ningning Ding, Huiping Zhuang, Deheng Ye, Mengchen Zhao<br/>
**Submitted:** 2026-12-24 12:40 UTC<br/>
**arXiv:** [2612.40912](https://arxiv.org/abs/2612.40912)

Diffusion policies are promising for cooperative multi-agent reinforcement learning (MARL) because they can represent multimodal joint action distributions. However, existing methods supervise only the final executed action, leaving intermediate denoising steps unguided. This causes poor coordination when agents execute their denoising processes independently. We propose DiMAC, a novel diffusion-based offline MARL framework that injects centralized coordination supervision directly into the denoising process. The core component is a Denoising Process Critic (DPC) that evaluates intermediate denoising states according to their expected contribution to the eventual coordinated joint action. DiMAC further employs coalition value decomposition to translate centralized process values into decentralized agent-wise and pairwise guidance signals, along with reliability weighting to emphasize more stable denoising steps. This design preserves the Centralized Training with Decentralized Execution (CTDE) paradigm while optimizing coordination throughout the entire action generation process. Experiments on MPE and SMAC benchmarks show that DiMAC substantially outperforms prior offline MARL and diffusion-based methods.

## 30. Applications of world models in autonomous driving

**Topics:** Navigation & Autonomy<br/>
**Authors:** Zhengxian Chen, Pengyi Xiao, Boqi Li, Jiwei Yang, Lechen Hu, Wenfeng Guo, Jiapeng Li, Qizhang Wu et al.<br/>
**Submitted:** 2026-12-24 12:18 UTC<br/>
**arXiv:** [2612.40879](https://arxiv.org/abs/2612.40879)

World models for autonomous driving predict how traffic scenes evolve and are increasingly used for data generation, representation learning, simulation and planning. The requirements for these applications vary considerably. A simulated driving sequence may provide useful training data yet offer little insight into how surrounding traffic would respond to an alternative manoeuvre. In this Review, we examine driving world models in terms of their future-state representations, rollout mechanisms and roles in the driving system. The choice between sensor observations, structured scene states and latent states affects which prediction errors are observable and how readily they can be assessed. How these errors accumulate depends in part on the rollout mechanism, whereas their consequences depend on the intended application. We examine the evidence for action-conditioned prediction and recursive rollout, two capabilities that require separate evaluation. Existing benchmarks reveal discrepancies between visual fidelity, trajectory adherence and closed-loop performance. To assess how long predictions remain useful for a particular task, we propose reporting the credible rollout horizon. We also consider how computational constraints and prediction reliability affect the use of world models in real-time driving systems.

## 31. Adapting Strong Receding-Horizon Quadruped Stair Policies: Action Selection, Dynamics Identification, Tracking Compensation, and Capability Retention

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Yumu Wang<br/>
**Submitted:** 2026-12-24 11:33 UTC<br/>
**arXiv:** [2612.40820](https://arxiv.org/abs/2612.40820)

Adapting a strong receding-horizon quadruped stair-climbing policy to out-of-distribution physical perturbations without eroding prior capability remains unresolved under strict survival contracts. Across more than 1.8 million simulated rollouts on a twelve-degree-of-freedom quadruped over two disjoint cohorts (an eight-source unconditioned fixed-source cohort and a sixteen-source dynamics-conditioned cohort), we isolate four adaptation mechanisms on one 50 Hz execution-constrained control stack: pre-contact action selection, recursive online dynamics identification via a learned local affine response model, actuation-level joint tracking-error lead compensation, and low-rank weight plasticity with nominal anchoring. On prior source stairs, structured short-horizon replanning lifts unseen completion from 59.38% to 89.94% (+30.57 pp), whereas 36,792 counterfactual branches show causal pre-contact selection fails across unseen geometries (-0.98 pp), and a twenty-four-episode nominal-anchored sidecar confines mean retention changes to -1.39 to -0.51 pp without establishing target gains. In the sixteen-source cohort, confirmatory stationary endpoints remain modest or near zero (P1 = +3.59 pp, 97.5% CI [-3.54, +10.45]; P2 = +0.05 pp, 97.5% CI [-1.65, +1.75]), while recursive random-walk filtering lowers abrupt switching error by 19.7% to 70.2% vs. cumulative filtering beneath a bounded frozen response surface. Under 0.70x proportional-gain degradation, all six online RL arms stall at 0.00% through 200 episodes, whereas known-gain tracking-error lead reaches 90.33% (pre-guard residual hook) and 95.41% (post-guard actuation). Finally, strengthening the joint nominal anchor restores 200-episode nominal retention from 88.31% to 98.00% (+9.69 pp) while reducing target completion from 13.40% to 6.93% (-6.47 pp).

## 32. Acceptance of Autonomous Mobile and Humanoid Service Robots in Application Contexts: The Role of Trust, Perceived Safety, and Intention to Use

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Michael Danner, Jan Weber, Bakir Hadžić, Wenjing Cao, Matthias Rätsch<br/>
**Submitted:** 2026-12-24 11:01 UTC<br/>
**arXiv:** [2612.40767](https://arxiv.org/abs/2612.40767)

Service robots are increasingly deployed in human-shared environments to provide orientation, information, and guidance. Their successful integration depends not only on technical performance, but also on human acceptance, particularly trust, perceived safety and security, and intention to use. This paper examines students' acceptance of autonomous mobile and humanoid service robots using a scenario-based online survey. A $2 \times 3$ within-subject design combined two robot types with three application contexts: a university campus, a railway station, and a hospital. Across all scenarios, the robots performed comparable orientation and guidance tasks while navigating autonomously in shared environments. The analysis included 58 complete student responses. Mobile service robots received significantly higher ratings than humanoid robots for trust and perceived safety and security. Application context also affected both constructs, with campus scenarios rated more positively than railway-station scenarios. No significant effects of robot type or context were found for intention to use. Trust showed the strongest positive association with intention to use, indicating that perceived reliability and predictability are central to students' willingness to interact with service robots. The findings highlight the importance of robot embodiment, contextual appropriateness, and trust-oriented design for service robots in public and semi-public environments.

## 33. LitchiCore: A Task-Oriented Physics Engine for Real-to-Sim-to-Real Robot Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Jiankun Zhong, Kexu Li, Tianyu Xin, Wanqi Zhong, Jiakang Jin, Fanghao Li, Chuyang Ye, Zhuoran Li et al.<br/>
**Submitted:** 2026-12-24 09:59 UTC<br/>
**arXiv:** [2612.40699](https://arxiv.org/abs/2612.40699)

Simulation is to physical AI what a coding environment is to software agents: the place where ideas are run, tested, and improved. Its value depends on whether what a robot learns in simulation still works on real hardware, and that depends on whether the simulator captures the physics and sensing each task relies on. We present LitchiCore, the engine and development harness behind the Litchi simulators, built on two ideas. First, physics is task-oriented: for each task, we identify the physical mechanisms it requires, reuse the solvers that already model them, and add only what is missing. Second, every model is grounded in a real-to-sim-to-real loop: human demonstrations and sensor recordings calibrate the scene, contact, and sensor models; policies trained in simulation are tested on hardware; and the gaps they expose guide the next round of modeling. LitchiHarness records each step, so every result can be traced and reproduced. As the solver library grew across 75 tasks, the share of tasks that needed a new solver fell from 68% to 24%, and policies trained in LitchiCore succeeded in 99 of 120 held-out hardware trials across six tasks. LitchiCore is an early foundation we are opening to the community, so the physics library can grow with every new task.

## 34. PanoDPG: Decoupled Pose and Geometry Estimation for High-Resolution Panoramic 3D Reconstruction

**Topics:** Perception & SLAM<br/>
**Authors:** Jing Ou, Zidong Cao, Liaoyuan Fan, Shuai Zhang, Mengrui Yin, Dongli Wu, Zhuoxiao Li, Tongyan Hua et al.<br/>
**Submitted:** 2026-12-24 09:18 UTC<br/>
**arXiv:** [2612.40650](https://arxiv.org/abs/2612.40650)

Panoramic imagery captures 360-degree scene context for applications such as robotics and virtual reality. However, its wide field of view limits local detail at low resolution, making high-resolution inputs important for accurate, high-fidelity 3D reconstruction. Feed-forward panoramic 3D reconstruction becomes computationally expensive at high resolution, especially when pose estimation and dense geometry reconstruction share global interactions. Our key observation is that geometry benefits from higher resolution, while pose accuracy peaks at moderate resolutions. This motivates task-specific processing for pose and geometry. We propose PanoDPG, a dual-branch framework that performs global camera reasoning on low-resolution equirectangular images and detailed geometry reconstruction on high-resolution cubemap views. This design preserves the broad panoramic context needed for pose estimation while reducing spherical distortion and retaining fine-grained details for geometry prediction. The two branches communicate through register tokens, which also exchange context across cubemap groups without all-to-all interaction among high-resolution tokens. Experiments on multiple datasets show that PanoDPG achieves competitive or state-of-the-art reconstruction accuracy with substantially reduced computational cost for high-resolution panoramic reconstruction.

## 35. DeCoRF-Net: Depth Consistency Enhancement and Cross-Modal Residual Fusion for Small Object Detection in UAV Imagery

**Topics:** Navigation & Autonomy<br/>
**Authors:** Jinqi Bai, Chang Liu, Haimiao Zhang, Ligen Shi, Mohan Xu, Jun Qiu<br/>
**Submitted:** 2026-12-24 08:56 UTC<br/>
**arXiv:** [2612.40617](https://arxiv.org/abs/2612.40617)

Distant small objects occupy few pixels in UAV imagery and are difficult to distinguish from cluttered backgrounds. Monocular depth estimation on the full image can also blur their depth boundaries. To address these problems, we propose DeCoRF-Net, a small object detector that enhances depth consistency and uses residual fusion across modalities. A monocular depth estimator with fixed weights predicts depth for both the full image and overlapping patches. The coarse depth trend of the full image and the agreement between adjacent predictions in overlapping regions are used to calibrate the scale and offset of each patch. The calibrated predictions are then blended to produce an enhanced depth map. Two backbones with separate parameters encode the RGB image and the enhanced depth map. Both combine spatial and wavelet frequency information to capture appearance textures and relative geometry. Before multiscale feature fusion, the network pairs RGB and depth features at each level from P2 to P5. It computes a residual correction from each pair and adds it to the corresponding RGB features. On VisDrone2019-DET, DeCoRF-Net achieves 55.30% \(\text{mAP}_{50}\) and 35.44% \(\text{mAP}_{50-95}\), exceeding the RGB baseline HSD-DETR by 1.88 and 1.72 percentage points, respectively. In the evaluation by object size, small object \(\text{AP}_s\) increases by 1.71 percentage points. These results show that DeCoRF-Net improves small object detection in UAV imagery.

## 36. ORIGIN-0: Embracing Action-Centric Physical AI Pretraining

**Topics:** Manipulation & Grasping, Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Zikang Zhou, Chantong Wang, Hongxin Chen, Liang Zhong, Yangxin Wu, Yiming Wan, Bin Zhang, Ruixiang Sun et al.<br/>
**Submitted:** 2026-12-24 11:18 UTC<br/>
**arXiv:** [2612.40796](https://arxiv.org/abs/2612.40796)

While multimodal large language models (MLLMs) have unlocked scaling in the digital world, the path toward physical intelligence remains fragmented across vision-language-action models, world-action models, and action-conditioned world models. Beneath this fragmentation lies a foundational question: what learning objective and architecture make Physical AI scalable? Just as language-centric next-token prediction underpins MLLMs, this research explores the same rationale for physical intelligence, i.e., action-centric learning. Through self-supervised next-latent prediction over physical interaction sequences while decoding actions alone without pixel generation, a self-contained objective unifies representation learning, world modeling, and policy pretraining in latent space---a paradigm we term Representation-Action-World (RAW) learning. Realizing this principle demands a physics-native architecture beyond the abstractions of Digital AI. We introduce World Transformer (WoT), a space-time-action backbone featuring native 4D modeling across arbitrary sensors, ViT-free multimodal latent fusion towards scalable encoding, and arbitrary-dimensional, variable-length action chunk generation for heterogeneous embodiments. Together, they give rise to ORIGIN-0, the first physics-native foundation model pretrained in a truly end-to-end regime---entirely from scratch, without knowledge distillation, and in a single stage---powered by a universal data engine unifying 28,000 hours of driving, manipulation, navigation, and egocentric data. At a compact 1B-parameter scale, ORIGIN-0 transfers seamlessly across autonomous driving and embodied applications. To our knowledge, it is the first end-to-end Joint-Embedding Predictive Architecture (JEPA) to achieve frontier performance on non-toy, multi-domain Physical AI benchmarks, establishing a shared foundation across diverse tasks and embodiments.

## 37. Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback

**Topics:** Manipulation & Grasping<br/>
**Authors:** Weiyao Zhang, Guojin Zhong, Yue Han, Qirong Wen, Yunbo Tao, Shikun Yang, Conghan Yue, Xingsong Ye et al.<br/>
**Submitted:** 2026-12-24 11:10 UTC<br/>
**arXiv:** [2612.40783](https://arxiv.org/abs/2612.40783)

Reusing execution experience is valuable in embodied manipulation because it lets agents improve across episodes without exploring from scratch. However, existing agentic methods mostly summarize past trajectories as text while keeping sensing and control primitives fixed, leaving agents unable to compute 3D geometry or contact criteria across vision, tactile, and force feedback. In long-horizon manipulation, raw multi-turn visual logs also inflate context and obscure whether failures stem from upstream planning errors or local perceptual defects. Here we present Obs2Act, a co-evolution framework that separates execution experience by function into a text memory for task strategies and validated, self-checking executable tools for perception. During execution, a shared Blackboard records the goal, key observations, decision, actions, and verification outcome of each subtask, forwarding compact state cues instead of multi-image histories. After each episode, a retrospective review traces across these records to distill planning shortfalls into text lessons and guide a tool maker to consolidate or repair perception tools. Across three real-robot tasks, three co-evolution rounds improve overall success by 40 percentage points and reduce amortized tokens per successful trial by 44.3% over a text-memory baseline. Once frozen, the evolved stores maintain robustness under camera and object shifts, transfer zero-shot to unseen visuotactile tasks, and raise Qwen3.8 Flash Next success by 60 percentage points on contact-rich insertion. Furthermore, structured Blackboard handoff reduces context input tokens by over 80% without losing failure-attribution or occluded-state accuracy. These findings indicate that coupling symbolic strategic memory with programmatic perception allows embodied agents to accumulate and generalize manipulation skills without parameter updates.

## 38. GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yuanshuai Li, Yuping Yan, Yunqi Zhao, Jiaqi Cheng, Bingxun Guo, Yaochu Jin<br/>
**Submitted:** 2026-12-24 17:53 UTC<br/>
**arXiv:** [2612.41331](https://arxiv.org/abs/2612.41331)

Long-horizon mobile manipulation requires sustaining physical progress across coupled actions. Existing robot-use agents close the loop over vision and controller status, but these signals alone fail to expose coupled feasibility, realized physical effects, or how local repairs disturb prior progress. Rather than perfecting every motion, reliable long-horizon robot use requires grounding this closed loop in physical execution so recovery targets the missing physical effect. We introduce GroundedRUA, which equips a frozen foundation model with lightweight, deterministic physical computation derived solely from onboard observations and local robot state, without policy training, privileged state, persistent world modeling, or scripted recovery. It integrates three composable capabilities: feasibility grounding verifies coupled reachability before acting, deviation diagnosis explains stalled motions and flags uncertain grasps after acting, and progress continuity safeguards stability and prior outcomes across steps. Driven by a single frozen GPT-6.2-Sol model across 300 BEHAVIOR-1K episodes spanning all 100 tasks, GroundedRUA achieves a 70.7% success rate and a 0.809 mean progress score, reaching 78.0% Pass@2 and 0.872 mean progress with a second independent rollout, while outperforming prior generalist robot-use agents by 21.0 percentage points at matched reasoning effort. Controlled ablations at matched inference cost show that removing action-level grounding and progress continuity drops 20-task completion from 75.0% to 30.0% while tripling stalled arm motions and triggering sustained navigation stalls, and the same local framework transfers directly to physical wheeled dual-arm robots.

## 39. PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Lngel Kyo<br/>
**Submitted:** 2026-12-24 14:28 UTC<br/>
**arXiv:** [2612.41052](https://arxiv.org/abs/2612.41052)

GPU-parallel controllers for contact-rich manipulation face three coupled failure modes. Planners exploit deterministic 4-bit quantization staircases to hallucinate reward. QP filters stall under divisions and warp divergence. Meanwhile, fixed-model barrier shields lock up when contact wrenches shift. We present PhysBarrier-WM, a three-layer control and safety-shield architecture. Stateless subtractive antithetic dithering removes 4-bit bias without mutable RNG state. A division-free Primal-KKT polytope discrete control barrier filter (DCBF) runs in one Triton kernel with zero divisions and zero FP64 false negatives across 400,000 HiGHS-audited polytopes. It runs 15.03x-15.19x faster than torch.compile PGD-64, 11.3x faster than GPU IPM QP, 47.7x-171.0x faster than 8-core C OSQP, and 835.4x-3,329.8x faster than 8-core HiGHS. Across ROCm and CUDA, 1 kHz graphs hold 0.075-0.115 ms p99 (B=1); R=1 FP32 controls confirm 0.0 MiB Layer 2+3 VRAM. A causal compliant world model adapts contact residuals while keeping the one-step object-control Jacobian identically zero (B_obj = 0). On 3D ManiSkill3 holdouts, PhysBarrier-WM hits 82.3% OOD safe success (0.39% penetration). A 10-seed audit confirms 76.6% bore entry and 67.3% safe success on OOD peg insertion (10/10 wins vs. 10.3% without adaptation). Disturbance-consistent ISSf and 4-DoF SE(3) coupling resolve 3D epilogue lockup, cutting 6.5-12.0 N penetration up to 78.3% and rescuing 1.5 mm clearance 20.6x (0.94% to 19.27%). Across 150 GPUDrive_mini scenes, it cuts reactive failures 3.0x (32.00% to 10.67%, 0.4781 ms p99). It shields frozen Diffusion and Flow-Matching policies without retraining (matching 30.47%/30.63% nominal expert rates), winning 3/3 Diffusion OOD loads via geometric DCBF while exposing bilateral rigid-wall DOB chatter. 1 kHz MuJoCo and pydrake loops hold 0.000 mm overshoot (+1.952 mm margin) via velocity lookahead.

## 40. MoRA-World: A World Robots Can Practice In

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Ye Fang, Shuai Yang, Xin Ma, Yixuan Li, Dongzhou Cheng, Gengxiong Zhuang, Weizhi Xue, Taoran Yi et al.<br/>
**Submitted:** 2026-12-24 13:25 UTC<br/>
**arXiv:** [2612.40964](https://arxiv.org/abs/2612.40964)

Robot learning depends on environments in which to collect data, train policies, and evaluate their performance. On real robots, hardware costs and repeated scene resets make it difficult to run many trials in parallel. We present MoRA-World, a hybrid neural simulator that combines video generation with explicit 3D guidance ranging from projected gripper trajectories to full simulated scenes. Given this guidance and initial images, a video model built on MiniMax H3 predicts how objects in the scene respond to the robot's actions and renders synchronized head and wrist views. A shared action space for cross-embodiment control lets us pretrain MoRA-World on over 5,000 hours of manipulation video spanning seven robot platforms and human hands. A 3D viewpoint memory helps preserve scene details across revisits. We adapt the pretrained model for causal autoregressive generation and distill it to four denoising steps per video chunk, enabling live VR teleoperation at 24 fps. In closed-loop evaluation, a policy acts on the rendered views, and a physics engine updates the scene in response. For policy learning, we introduce One $\rightarrow$ Many $\rightarrow$ Photorealistic (OMP). A coding agent translates a single demonstration into a task program that plans motions for new layouts and replans after failures. OMP pairs each trajectory verified in simulation with observations rendered by MoRA-World. Across three tabletop and two mobile tasks, mean real-robot success rose from 18% for the baseline policies to 66% for policies trained or fine-tuned with OMP data. We hope this hybrid approach paves the way for robot learning at scale, turning limited real-world experience into a rich diversity of simulated interactions for policy learning and evaluation.

## 41. SIFT-4D: Learning Selective Transfer for Feed-forward 4D Reconstruction and Tracking in Real-world Videos

**Topics:** Perception & SLAM, Learning & Embodied AI<br/>
**Authors:** Xunzhi Zheng, Dan Xu<br/>
**Submitted:** 2026-12-24 13:08 UTC<br/>
**arXiv:** [2612.40950](https://arxiv.org/abs/2612.40950)

Robust 4D reconstruction and tracking are crucial for understanding the dynamic world. While recent feed-forward 4D models scale effectively on synthetic data, adapting them to real-world videos remains largely underexplored. Visual foundation models can provide rich and diverse pseudo-labels from real-world videos to complement training data; however, these labels are inherently noisy, redundant, and unevenly distributed across geometry and motion supervision. Thus, effectively transferring this real-world knowledge without causing imbalanced learning or capability degradation remains a critical challenge. We introduce SIFT-4D, a reinforcement learning framework for selective knowledge transfer from real-world videos. SIFT-4D combines motion-aware filtering and supervision with a lightweight policy that dynamically adjusts the contribution of real-world data during training. Guided by a validation-based reward, this policy closes the loop between model performance and data utilization, enabling the transfer process to adapt to the model's evolving learning needs. Compared to state-of-the-art methods, our approach reduces the end-point error (EPE) in world-coordinate tracking by 47.6% on real-world Stereo4D videos and 12.1% on WorldTrack, while also achieving competitive performance in camera pose estimation for dynamic scenes and 3D reconstruction of static scenes. The project page is available at https://zhengxunzhi.github.io/sift4d/.

## 42. WorldPACE: Physically Aligned Post-Training for Reliable World Modeling

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yuquan Xue, Chuanrui Zhang, Zhiliang Zhu, Zhirui Fang, Jinwei Liu, Baorui Ma, Ziwei Wang<br/>
**Submitted:** 2026-12-24 11:44 UTC<br/>
**arXiv:** [2612.40834](https://arxiv.org/abs/2612.40834)

World models are rapidly emerging as a foundation for embodied intelligence, enabling candidate robot behaviors to be simulated and evaluated. However, perceptually realistic prediction do not guarantee physically fidelity: current models frequently hallucinate contact dynamics, object state transitions, and task execution boundaries. Existing methods provide limited supervision of how real dynamics evolve and insufficiently constrain physical consistency. Therefore, we present WorldPACE, a post-training framework for reliable world models to align future prediction with consistent and physically feasible dynamics. Specifically, to ensure effective enhancement on physical consistency, WorldPACE perform value-guided calibration, which steers a frozen policy toward different interactions to calibrate corresponding physical outcomes. Furthermore, we train the world model via aligned self-forcing to eliminate prediction bias, while grounded feature alignment anchors spatial structure and movement to real observations. By coupling guided physical experiences with grounded self-forcing training, WorldPACE preserves physical fidelity across long-horizon predictions effectively. Evaluations on WorldArena 2.0 and real-world manipulation scenarios demonstrate superior physical and perceptual prediction quality, achieving a 38% higher score overall and 50% in out-of-distribution settings.

## 43. Rethinking Scene Graphs in the Foundation Model Era: From Visual Relations to World-State Abstractions

**Topics:** Manipulation & Grasping<br/>
**Authors:** Shengqiong Wu, Michael Ying Yang, Long Chen, Angela Dai, Ranjay Krishna, Hao Fei<br/>
**Submitted:** 2026-12-24 18:59 UTC<br/>
**arXiv:** [2612.41457](https://arxiv.org/abs/2612.41457)

Scene graphs were introduced to describe the objects in an image and the relations between them. Researchers have since extended them to environments observed from many viewpoints, to scenes that change over time, and to states over which embodied agents plan and act. Multimodal foundation models are trained to answer questions about objects, their attributes, and their relations without explicit scene graphs, so it is not evident when an explicit scene graph is worth building. This survey examines that question for scene graphs extracted at test time to reason or act, and for those used in training. We study scene graphs of images, text, videos, 3D scenes, and 4D sequences, how they represent space and time, and how they support downstream tasks. For each task, we ask whether a scene graph keeps all the information that the task needs, which we call state sufficiency, and how far published experiments show it. For construction, foundation models supply the vocabulary and the commonsense knowledge, whereas associating entities across observations and updating their states remain open. For use, controlled comparisons show that scene graphs contribute to retrieval, question answering, generation, and simulated navigation, and in the few studies that test it, a model that reads the scene graph alone scores lower than one that reads the raw input. The object states that manipulation needs come mostly from annotation or simulators, and no system yet learns to predict how a scene graph that it estimates itself changes under its own actions. For evaluation, existing metrics measure agreement with sparse annotation, and no standard protocol tests consistency across views or the correctness of updates. We conclude that explicit scene graphs remain worth maintaining for content that has to be checked independently of a foundation model, queried over time, edited, or reused across tasks.

## 44. One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction

**Topics:** Perception & SLAM<br/>
**Authors:** Yiran Guan, Cheng Wang, Yuhan Liu, Pei Fu, Zhenbo Luo, Jian Luan, Dingkang Liang, Xiang Bai<br/>
**Submitted:** 2026-12-24 18:59 UTC<br/>
**arXiv:** [2612.41456](https://arxiv.org/abs/2612.41456)

Answering spatial questions about a video stream requires understanding its geometry, and recovering depth and camera pose makes this understanding explicit. Yet 3D reconstruction models only recover geometry without reasoning, whereas multimodal large language models (MLLMs) output no or only partial geometry, or rely on a separate 3D module. We present Uspace, a native MLLM that unifies streaming spatial reasoning and 3D reconstruction. In a single causal pass over the incoming video, prediction heads decode per-frame dense depth and camera pose directly from the MLLM's hidden states, while the model draws on the same states to answer questions and decide when to respond as frames arrive. Uspace thus requires no external geometry module, as the MLLM itself serves as the online 3D reconstructor. Since online geometry relies on correspondence across frames while standard ViTs process frames independently, we introduce StreamLink, which adds early temporal modeling to the vision encoder and links each frame to past frames before its tokens enter the LLM. We train Uspace on a mixture of geometric and spatial instruction data, and find that geometric supervision in turn improves spatial reasoning. Uspace-4B matches the streaming reconstruction model CUT3R in Co3Dv2 pose and surpasses it in KITTI video depth, while the same weights reach 74.2 on VSI-Bench, the best among the compared spatial MLLMs. It further attains an answer-timing accuracy of 96.1% on Stream3D-Bench and processes each streamed frame in about 33 ms on a single GPU. These results suggest that 3D reconstruction and spatial reasoning, long handled by separate models, can be served by one simple MLLM.

## 45. WAM Beats VLA on Most Tasks in a Controlled Comparison

**Topics:** Learning & Embodied AI<br/>
**Authors:** Ying Wu, Boxuan Dong, Heshuai Li, Xuanchen Liu, Yuanhao Guo, Junyi Hu, Weijia Wu, Zhenxiong Tan et al.<br/>
**Submitted:** 2026-12-24 18:59 UTC<br/>
**arXiv:** [2612.41454](https://arxiv.org/abs/2612.41454)

Comparisons between vision-language-action models (VLAs) and world action models (WAMs) usually conflate differences in pretrained backbones, action experts, and training data. We present a controlled comparison built on two pretrained backbones of comparable scale: Qwen3-VL-8B, and Wan2.2-TI2V-5B with its frozen 5.7B UMT5-XXL text encoder. We pair each backbone with an independently trained 638M-parameter flow-matching action expert of identical design, and train the resulting policies, Q-VLA and W-WAM, on the same robot demonstrations and training schedules. Following Fast-WAM, W-WAM predicts future frames only during training, so both policies generate actions directly from the current observation at inference. W-WAM beats Q-VLA on most tasks: it wins 62 of 114 tasks across LIBERO, RoboTwin, and RoboCasa, with 20 ties, and achieves higher overall success on all three benchmarks. Under perturbations, it wins 29 of 40 tasks on LIBERO-Plus and 32 of 40 on LIBERO-Pro, and its lead in overall success grows from 1.05 percentage points on LIBERO to 6.43 and 9.08, respectively. Across four real-world tasks, W-WAM completes 78% of standard trials versus 72% for Q-VLA, and 40% versus 26.67% with distractors. The gap also widens with more data: on RoboCasa, doubling the demonstrations while halving the epochs raises W-WAM success from 60.25% to 64.92%, while Q-VLA declines from 57.25% to 51.50%. The advantage comes from video supervision: it raises success by 10.65-16.00 points across six benchmark and data-scale settings, and without it W-WAM trails Q-VLA in all six. Letting W-WAM's action expert also attend to future video tokens during both training and inference adds a further 0.50-4.67 points over standard W-WAM. Code repository: https://github.com/iPPLab/WAM-vs-VLA

## 46. Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots

**Topics:** Perception & SLAM<br/>
**Authors:** Jonguk Cheon, Jeonghwa Heo, Seokjin Park, Yeonsoo Park, Gyeongrak Choe, H. Jin Kim, Youngseok Jang<br/>
**Submitted:** 2026-12-24 18:58 UTC<br/>
**arXiv:** [2612.41439](https://arxiv.org/abs/2612.41439)

Robots that repeatedly operate in one place should become seasoned, learning how users' activities change object arrangements. Studying this ability requires long histories linking object states to the activities behind their changes. We introduce Seasoned Place, a real-world benchmark spanning two rooms, 180 chronologically ordered sessions, and 362 object instances. It provides RGB-D, LiDAR, and IMU observations, persistent instance identities, per-session 6DoF poses and complete meshes, and event annotations explaining object changes. Five tasks evaluate both the construction of place histories and their use for mapping, prediction, and event inference. Experiments show that time supports prediction within familiar routines, while events become important when timestamp-event correspondence is disrupted. Under this condition, adding events to an LLM baseline using history and time raises receptacle accuracy on changed objects from 39.5% to 79.9%. These findings establish the importance of evaluating temporal regularities and activity context separately when developing seasoned robots.

## 47. Disease Foundation

**Topics:** Perception & SLAM<br/>
**Authors:** Pedro R. A. S. Bassi, Szymon Płotka, Wenxuan Li, Fabian Ozga, Ignacy Kolton, Timing Yang, Feng Wang, Arkadiusz Sitek et al.<br/>
**Submitted:** 2026-12-24 18:23 UTC<br/>
**arXiv:** [2612.41372](https://arxiv.org/abs/2612.41372)

Vision-language models (VLMs) for medical imaging are predominantly trained to match images with radiology reports using contrastive learning. However, this objective encourages coarse image-text alignment, while diseases may occupy only a few voxels in a 3D CT scan and a few words in a report. As a result, VLMs often miss diseases. We argue that medical foundation models should instead learn fine-grained disease detection and localization, two core tasks of clinical imaging. We introduce Disease Foundation, a foundation model trained with a new pretraining method that learns disease detection and segmentation directly from radiology reports, without requiring scarce disease segmentation masks. Our new loss functions turn disease descriptions in reports into constraints on disease presence, location, and extent, providing scalable supervision for learning voxel-level alignment between 3D image features and disease language embeddings. Trained on up to 186k 3D CT scans and reports, Disease Foundation surpassed alternative foundation models in disease detection (direct inference) and downstream disease segmentation, classification, and report generation. Disease Foundation surpassed the best alternative foundation model, RADAR (trained on a dataset an order of magnitude bigger than ours), by +6% average AUC in detecting 113 diseases. These results establish Disease Foundation as a state-of-the-art foundation model for abdominal CT and support report-supervised disease segmentation as an effective alternative to standard contrastive pretraining. Open code and model weights: https://github.com/MrGiovanni/DiseaseFoundation

## 48. NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xinyuan Xie, Zheng Yu, Ruijie Zhang, Yibo Feng, Peizheng Yuan, Yexing Zhang, Xinfei Deng, Shuncai Wang et al.<br/>
**Submitted:** 2026-12-24 17:56 UTC<br/>
**arXiv:** [2612.41334](https://arxiv.org/abs/2612.41334)

Moving large language models between existing GPU and NPU stacks can change their predictions and parameter updates. For AI infrastructure engineers, reproducing, diagnosing, and fixing these discrepancies across software versions can be time-consuming. Users with limited NPU experience may be unsure what to change when their results differ from a GPU baseline. We introduce NumericBridge, an open-source framework for diagnosing and mitigating numerical discrepancies across inference, supervised fine-tuning, and reinforcement learning. Given a single natural-language request, an agent can autonomously adapt both environments, run experiments, identify the cause, implement and verify a fix, and draft an upstream pull request. We also establish an open community where developers extend shared cases with new measurements, tests, and fixes that agents can reuse in later investigations. By December 2026, the NumericBridge community had documented 1,109 cases, 677 issues, and 279 validated repairs. Contributors had also submitted 45 pull and merge requests to 21 upstream projects, with three already merged.

## 49. CADFlow: Evaluating Multimodal Agents on Productivity Tasks via Professional CAD Workflows

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yuchi Wang, Xinyu Fang, Rongyao Fang, Tiancheng Gu, Weihao Yu, Xilin Wei, Yizhou Wang, Dayiheng Liu et al.<br/>
**Submitted:** 2026-12-24 17:55 UTC<br/>
**arXiv:** [2612.41332](https://arxiv.org/abs/2612.41332)

Multimodal large language models are increasingly deployed as agents for professional work, making it essential to evaluate whether advances in their capabilities translate into reliable completion of workflows traditionally carried out by human experts. We study this question through computer-aided design (CAD), a representative productivity domain that demands visual-spatial reasoning and long-horizon tool use while providing explicit constraints for reliable evaluation. However, existing CAD benchmarks largely focus on simple parts and isolated operations, leaving complete professional workflows underexplored. We therefore introduce CADFlow, a benchmark of 130 professional CAD assignments spanning five domains, from mechanical design and architecture to circuit and PCB design. Each assignment pairs a detailed engineering brief with heterogeneous materials, such as drawings, specifications, and existing native CAD projects, requiring agents to coordinate interdependent operations in native CAD environments to deliver a coherent design. To evaluate these open-ended deliverables, we combine programmatic checks of explicit constraints with independent agent inspection, scoring functional correctness, engineering quality, and visual quality separately. Experiments across twelve frontier (M)LLMs show that even the strongest agent reaches only 71.93 out of 100, and most score below 50. While current models can often construct plausible basic geometry, they struggle to maintain coherence across long-horizon workflows and satisfy professional assembly and manufacturing requirements.

## 50. Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections

**Topics:** Learning & Embodied AI<br/>
**Authors:** Jiho Choi, Vijay Kumar BG, Sparsh Garg, Hyunjung Shim, Manmohan Chandraker, Abhishek Aich<br/>
**Submitted:** 2026-12-24 17:11 UTC<br/>
**arXiv:** [2612.41273](https://arxiv.org/abs/2612.41273)

Evaluating driving vision-language-action (VLA) policies across diverse traffic conditions requires costly closed-loop simulation. We study budgeted agentic verification, where an agent adaptively selects experiments to answer behavioral questions and accumulates experience across sessions. Although failure rates vary across conditions, discrepancies between prior estimates and observations may recur across related maneuvers. Building on this insight, we introduce TestDrive, a self-evolving verification agent that utilizes observed driving outcomes to learn action-level corrections to priors elicited by a language model. Rather than transferring failure rates directly, TestDrive applies these corrections to each condition's own prior. Within each session, the agent selects informative experiments and integrates their outcomes with prior estimates to answer behavioral questions. Across sessions, it updates and reuses learned corrections to improve predictions for previously untested conditions. We further introduce two verification QA benchmarks, B2D-VerQA-192 and CVC-VerQA-50, covering driving failures and traffic-rule-related outcomes, with policy-specific reference answers derived from independent closed-loop simulations. In single-session verification with 144 simulation requests, TestDrive outperforms the strongest baseline by 2.6 to 6.2 percentage points across both benchmarks and two driving VLA policies, SimLingo and ORION. In continual verification, learned corrections improve initial accuracy on new conditions by 9.2 percentage points for SimLingo and 16.8 for ORION compared with a variant without correction memory.

## 51. When Should Robot-Use Agents Forget?

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yi Zhang, Linseng Zhang, Xiqiao Xiong, Xiang Fan, Hongwei Du<br/>
**Submitted:** 2026-12-24 16:02 UTC<br/>
**arXiv:** [2612.41181](https://arxiv.org/abs/2612.41181)

Robot-use agents rely on dialogue history to track task progress, yet when the physical state changes mid-task, outdated dialogue contradicts reality and can hurt execution. Using grasp validity as a clean testbed to isolate when dialogue helps or hurts, we introduce counterfactual post-grasp branching, comparing retained versus cleared dialogue from identical states and fresh cameras when a grasp holds or slips. On a balanced mix of physics-driven slips and intact holds for our primary robot-use policy, clearing dialogue changes overall success by just 1.15 percentage points, masking a 44.3-point gain after slips and a 42.0-point loss on intact grasps. Across model scales and agent families, clearing stale dialogue improves pooled slip recovery for each evaluated policy, while its cost on intact grasps varies widely. Diagnostics reveal three mechanisms: retained dialogue keeps agents following stale plans instead of restarting from fresh views, biases visual checks toward holding despite informative frozen vision, and drains step budgets when clearing is delayed. Guided by these findings, Anchor Preemption uses frozen vision to halt motion and clear stale dialogue mid-move, raising closed-loop task success on scheduled slip episodes from 12.1% to 64.3%. Its Pure-Visual variant transfers zero-shot across larger model scales and distinct agent families without policy retraining. Auditing toolkit: https://github.com/yikise/RUA-Forget.

## 52. $S^2$-POEM: Spiking Sparse Networks with Polarity-Encoded Motion Learning for Event-Based Small Object Detection

**Topics:** Navigation & Autonomy<br/>
**Authors:** Rongsheng Xie, Shiman He, Shun Zhao, Changan Li, Miao Li, Nuo Chen<br/>
**Submitted:** 2026-12-24 15:57 UTC<br/>
**arXiv:** [2612.41171](https://arxiv.org/abs/2612.41171)

Event-based small object detection (EVSOD) is crucial for scenarios involving high-speed motion and complex backgrounds, such as anti-UAV applications. Since small objects lack appearance cues, existing methods formulate detection as spatiotemporal segmentation. However, they treat polarity merely as a binary input, overlooking the motion cues it encodes. To address this limitation, we propose $S^2$-POEM, a novel spiking sparse convolutional framework for EVSOD. At its core is a POlarity-Encoded Motion learning module (POEM), which decouples positive and negative polarities and leverages spiking neural dynamics to model their asynchronous interactions, thereby enhancing motion-consistent target responses. Moreover, we introduce an Adaptive Integer Leaky Integrate-and-Fire (AI-LIF) neuron, which adapts its leakage dynamics based on event features to accommodate heterogeneous motion patterns. By integrating polarity-encoded motion learning with sparse spike-driven computation, our framework significantly improves feature discrimination while preserving event sparsity, temporal acuity, and inference efficiency. Experiments on the EV-UAV dataset demonstrate that $S^2$-POEM consistently outperforms state-of-the-art methods, achieving improvements of 15.03% in IoU and 9.45% in accuracy while delivering superior computational efficiency. These results further validate the effectiveness of spiking neural dynamics as a native and parameter-efficient mechanism for polarity-encoded motion learning.

## 53. GeoMo: Geometry Is Enough for Camera-Motion Recognition

**Topics:** Perception & SLAM<br/>
**Authors:** Zeteng Lin, Xihui Wu, Mengyuan Ding<br/>
**Submitted:** 2026-12-24 15:47 UTC<br/>
**arXiv:** [2612.41154](https://arxiv.org/abs/2612.41154)

Camera motion was first recognised by measuring it, with structure from motion and SLAM. On CameraBench the best of these, MegaSaM, reaches only 58.2 mAP. The field then moved to vision-language models (VLMs) fine-tuned on camera-motion questions. Since then, feed-forward 3D models have learned to recover depth and camera pose from ordinary video. Recent benchmarks also provide fine-grained labelled clips to train on. The VLMs use these tools only indirectly. They can still confuse motions distinguished by parallax. On rendered pairs that differ only in parallax, such as a pan and a truck, they answer with the look-alike twin on 34 to 41% of questions. We therefore drop the language model. GeoMo measures optical flow, point tracks and the camera trajectory of the frozen 3D model DA3, and reads them with one temporal convolution. Against eleven VLMs it is best on four benchmarks. It scores 87.8 on ShotBench camera movement, 15.6 points over the best VLM. It scores 88.9 on the held-out CineTechBench and 82.7 mAP on CameraBench, gains of 13.6 and 29.0. It confuses the twins on 12.1% of questions. It also has 9 to 22 times fewer parameters than the VLMs.

## 54. Shared Sparse Semantic IDs for Autoregressive and Parallel Generative Recommendation

**Topics:** Perception & SLAM<br/>
**Authors:** Fengshi Zhang, Cong Xu, Xiyan Ding, Wei Zhang<br/>
**Submitted:** 2026-12-24 15:37 UTC<br/>
**arXiv:** [2612.41137](https://arxiv.org/abs/2612.41137)

Semantic IDs (SIDs) allow generative recommenders to share information across items. With only a few tokens per item, each token should capture information that the others miss. Residual quantization can assign multiple tokens to similar attributes, while separate codebooks at successive levels limit token reuse across positions. We propose LARS-NTB, a framework that separates token selection from token ordering. Our tokenizer, LARS, represents each item embedding as a sparse linear combination of vectors from a shared codebook. It jointly estimates their coefficients using the Lasso, which tends to select one of several highly correlated vectors. This can leave room for complementary attributes. Because all positions share one codebook, each token denotes the same vector wherever it appears. Reordering the selected vectors together with their coefficients preserves the reconstruction but changes which items share a prefix. We exploit this flexibility in Near-Tie Branch Balancing (NTB), which reorders tokens to reduce the concentration of frequent items under a few prefixes. Across three datasets, LARS-NTB improves NDCG@10 by 5.08% to 7.91% over the strongest external baselines in autoregressive recommendation and achieves the highest mean NDCG@10 on each dataset in parallel recommendation. On Beauty, later tokens capture additional attributes, and a category mapping learned at the first position transfers to later positions.

## 55. ForeGuard: Task-Grounded Predictive Multimodal Safety for Embodied Agents

**Topics:** Navigation & Autonomy<br/>
**Authors:** Bohao Liao, Boyu Deng, Qipeng Song, Jin Cao, Jieling Wang, Jingchao Wang<br/>
**Submitted:** 2026-12-24 14:47 UTC<br/>
**arXiv:** [2612.41074](https://arxiv.org/abs/2612.41074)

Embodied agents follow natural language instructions by repeatedly observing and acting on their surroundings. External messages can distort an agent's interpretation of its task, and each action changes what the agent sees and does next. Existing safeguards often overlook the distinct relationships among modalities that determine each risk. Predictions based on fixed action sequences also miss how agents respond to future observations. We introduce ForeGuard, a task-grounded framework for predictive multimodal safety. ForeGuard combines two complementary views of text, action-conditioned spatial queries, and goal-guided visual matching to assess prompt injection, task conflict, collision, and incorrect stopping. To anticipate the consequences of a proposed action, ForeGuard alternates between a world model that predicts observations and a copy of the agent's own policy that chooses subsequent actions. Current observations determine which actions may proceed. Predictive warnings let the agent reconsider its plan. Across four agents on UAV-ON, ForeGuard detects some hazards in advance, reduces mean collision and incorrect stopping rates under attack, and improves mean task success both with and without attacks.

## 56. Nesterov Policy Optimization

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yuzhong Zhao, Lingjie Jiang, Yilin Jia, Xun Wu, Daixuan Cheng, Tengchao Lv, Zhiliang Peng, Shaohan Huang et al.<br/>
**Submitted:** 2026-12-24 14:32 UTC<br/>
**arXiv:** [2612.41057](https://arxiv.org/abs/2612.41057)

Reinforcement learning (RL) with verifiable rewards substantially improves the reasoning ability of large language models (LLMs), yet realistic off-policy training, characterized by asynchronous rollouts, policy staleness, and training-inference mismatch, exposes a sharp trade-off between advancing task-specific capability and preserving general capability (measured by perplexity on general pre-training text). In this regime, widely used algorithms such as GRPO and Score Centering variants suffer severe instability: task accuracy collapses while general-text perplexity drifts substantially. To maximize task-specific gains while keeping general capability intact, we propose Nesterov Policy Optimization (NPO), an off-policy RL algorithm derived from Policy Mirror Descent with a Nesterov-updated anchor policy. This anchor uses slow parameter averaging to damp short-term drift and lookahead to track the current policy. By regularizing updates toward this moving anchor, our ratio-free mirror-descent objective stabilizes learning from stale, mismatched rollouts. Across reasoning and multi-environment agentic RL benchmarks under FP4 asynchronous training, NPO prevents collapse, substantially improves task accuracy over strong off-policy baselines, and keeps general-text perplexity close to the base model, offering a simple, principled path to high-reward, low-forgetting LLM RL in realistic off-policy settings. Code is available at https://github.com/callsys/NPO.

## 57. $η_0$: On the Emergence of Robot Use Capabilities in Agentic Models

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yifei Zhang, Zezheng Huai, Jinhao Wu, Yitong Chen, Yubang Wang, Yang Wang, Changyi Li, Yuhao Xu et al.<br/>
**Submitted:** 2026-12-24 13:37 UTC<br/>
**arXiv:** [2612.40976](https://arxiv.org/abs/2612.40976)

We introduce $η_0$ (ETA0), a 27B agentic model for robot use. In the ETA System, $η_0$ controls simulated and physical robots through a shared interface called OpenETA. Given a goal, the model decides what to measure and how to move the robot, then uses the result of each motion to revise its plan. To study which capabilities emerge from simulated experience alone, we fine-tune the base model directly on 2,083 successful trajectories from 38 LIBERO tasks. This raises success on 24 RoboCasa kitchen tasks from 25.0% to 50.4%. On a physical Franka arm, the simulation-only variant finds a block moved mid-reach and places it in the tray in all five trials. After two passes over the recorded trajectories, this variant reaches 85.5% on LIBERO, close to the full model's 88.5%. Trained on both real and simulated data, $η_0$ completes 29 of 30 Franka trials and coordinates two arms on a Piper platform unseen during training. On LIBERO-Pro, $η_0$ succeeds in 81.0% of trials where the task changes, compared with published rates of 0.0-0.8% for three vision-language-action (VLA) models. We also observe one-shot skill transfer. After seeing the arm write the digit 2 once, $η_0$ writes ETA on a whiteboard without further training.

## 58. ComplexLU: An Evidence-Assisted Multi-Modal Dataset for Complex Land-Use Segmentation

**Topics:** Perception & SLAM<br/>
**Authors:** Guanjun Zhou, Jienan Lyu, Keyang Zhang, Yihao Gu, Junfei Gou, Yiwen Hu, Miao Yang, Jiyao Zhao et al.<br/>
**Submitted:** 2026-12-24 13:17 UTC<br/>
**arXiv:** [2612.40959](https://arxiv.org/abs/2612.40959)

Thematic mapping of complex land-use categories is essential for regional planning and sustainable development. However, complex functional regions exhibit diverse spatial configurations and are often characterized by multiple constituent elements, making their identification and delineation challenging using global visual features alone. We introduce ComplexLU, a high-resolution, evidence-assisted multimodal dataset covering 12 foreground functional land-use categories. Each in-domain positive sample is annotated with a region-level semantic mask, localized key-element annotations, and a reasoning description. Based on these annotations, we establish six evaluation protocols covering visual-only segmentation, multi-task segmentation, category-conditioned semantic segmentation, referring-style segmentation, reasoning segmentation, and evidence-assisted referring segmentation. Extensive experiments reveal three key findings. First, under the limited-annotation setting, LLM-based segmentation models generally outperform the evaluated conventional visual segmentation baselines. Second, for functional-region segmentation with explicitly defined target categories, generating explicit reasoning descriptions or intermediate element-mask predictions does not consistently improve final segmentation performance under the evaluated protocols. Third, explicitly supervising local key elements further enhances LLM-based segmentation. Based on this finding, we introduce an element-assisted LLM-based segmentation approach that jointly predicts local element masks and holistic functional-region masks without requiring explicit reasoning-text supervision. This approach improves both segmentation accuracy and cross-region generalization. ComplexLU provides a unified benchmark for developing more accurate and generalizable vision-language models for remote-sensing thematic mapping.

## 59. DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yuxiao Cheng, Xinxin Song, Zhao Yang, Kaidi Yang, Shiyu Zhang, Jingduo Pan, Yinan Shi, Yawei Jueluo<br/>
**Submitted:** 2026-12-24 12:08 UTC<br/>
**arXiv:** [2612.40869](https://arxiv.org/abs/2612.40869)

Full-duplex speech models enable natural voice interaction by listening, speaking, and handling interruptions simultaneously, yet they cannot call external tools or control a live desktop GUI. Conversely, tool and GUI agents expect turn-based prompts, while cascade and foreground--background pipelines struggle with pause timing and cannot reliably halt or redirect actions mid-execution. We introduce DuplexOne, a 9.5B full-duplex multimodal model that unifies continuous speech, live screen observations, tool invocation, and GUI control on a shared real-time timeline... We train the model in three phases: reasoning-augmented agentic SFT for core tool-calling and computer-use capabilities, full-duplex SFT for direct real-time turn-taking and interruption handling, and closed-loop online reinforcement learning on live Ubuntu desktops to directly optimize multi-step execution and real-time decision making from environment feedback. On Full-Duplex-Bench v3 for spoken tool calling, DuplexOne RL surpasses all released open-weight baselines with 55% Pass@1 and 94.8% Tool F1 (within 1pt of DuplexOne SFT at 56% Pass@1 and 96.0% Tool F1), while ranking first among released open-weight models on Full-Duplex-Bench v1.5 overlap discrimination (82.00% overall, exceeding GPT-Live-1 and Gemini 4 Live) and preserving strong turn-taking on Full-Duplex-Bench v1. To evaluate real-time full-duplex computer use, we further construct DuplexCUA-Ubuntu, a bilingual live-Ubuntu desktop benchmark of 834 episodes assessing collaborative agency across hesitations, mid-task interruptions, and background speech. On DuplexCUA-Ubuntu, DuplexOne achieves 56.1% overall success and 55.7% across full-duplex interactions (96.7% retention), surpassing 12B--19B cascade and foreground--background baselines at 2.3--3.9x lower completion latency.

## 60. CISE: Time Series Anomaly Detection as Constrained Initial State Estimation

**Topics:** Perception & SLAM<br/>
**Authors:** Demao Zhao<br/>
**Submitted:** 2026-12-24 12:05 UTC<br/>
**arXiv:** [2612.40863](https://arxiv.org/abs/2612.40863)

A central problem in time series anomaly detection is how to define an anomaly. Existing methods typically define anomalies as deviations from normal behavioral patterns via trajectory distances, prediction errors, or reconstruction errors; however, normal trajectories often differ substantially across runs, whereas anomalous trajectories may still incur small reconstruction errors. We observe that trajectories of the same system under varying initial states and operating regimes differ in waveform yet obey shared dynamical laws. Based on this observation, we propose CISE (Constrained Initial State Estimation), an unsupervised anomaly detection method that tests whether a single initial state satisfying normal state constraints can simultaneously explain an entire observation window under shared dynamics. Geometrically, we orthogonally decompose the trajectory fitting residual into exterior and interior subspace components measuring departures from shared dynamics and violations of normal state constraints. Local affine approximation of the normal state manifold from finite historical observations reduces estimation to closed-form ridge regression on a CPU without model pretraining or gradient iterations. Under a unified trajectory representation, CISE supports both offline anomaly localization and online detection, achieving strong accuracy and cross-entity generalization across 350 univariate and 180 multivariate time series in TSB-AD.

## 61. A Tropical Linear Approximation Framework and the Tropical Inversion Problem

**Topics:** Perception & SLAM<br/>
**Authors:** Ioannis Kordonis, Petros Maragos<br/>
**Submitted:** 2026-12-24 11:02 UTC<br/>
**arXiv:** [2612.40768](https://arxiv.org/abs/2612.40768)

This paper presents a unified framework for several approximation problems involving data described by tropical mappings, viewed as vectors of tropical polynomials. At the center of the framework is the Tropical Inversion Problem (TIP). We first derive necessary conditions for exact solvability and identify several classes for which sufficient conditions can be established. We then show that a number of important problems can be reduced to TIP, including Bellman equations arising in dynamic programming, Tropical Matrix Factorization (TMF), and convex piecewise-linear fitting. After establishing that TIP is NP-hard, we develop several algorithms for approximate inversion. Numerical examples illustrate the theoretical results and the behavior of the proposed methods. Finally, we present some applications in latent road-network state estimation from noisy shortest-path measurements and recommendation systems.

## 62. LS-JEPA: Learning Long Short-Term Dynamics for Fast Latent Planning

**Topics:** Perception & SLAM<br/>
**Authors:** Sihai Liu, Jiangliu Wang<br/>
**Submitted:** 2026-12-24 10:29 UTC<br/>
**arXiv:** [2612.40732](https://arxiv.org/abs/2612.40732)

Joint-Embedding Predictive Architecture (JEPA) offers a promising route to model-based control by predicting future latent dynamics. Current approaches mainly adopt one-step prediction objectives, which fail to capture the long-term latent transitions for action recovery. In this work, we introduce LS-JEPA, an end-to-end latent world model that jointly learns forward and inverse dynamics across Long Short-term temporal scales. Specifically, LS-JEPA combines one-step prediction with fixed-horizon autoregressive rollout, while an endpoint-conditioned action decoder reconstructs both individual actions and multi-step action sequences from latent displacements. These complementary objectives encourage predictive, action-relevant representations and directly connect latent transitions to control. Furthermore, the learned one-step and multi-step inverse mappings can be naturally used for fast latent planning during the inference time. We propose a Test-Time Replanning (TTR) strategy in which a goal-directed action sequence is decoded and then a one-step correction from a fresh observation is applied to refine the action. Extensive experiments are conducted to validate our proposed approach. The results show that LS-JEPA achieves the state-of-the-art results with 96.00%, 100.00%, 99.67%, and 100.00% on Push-T, OGBench-Cube, Reacher, and Two-Room, respectively, yielding a macro-average of 98.92% with only 11ms of planning time per decision. These results suggest that jointly learning Long Short-Term forward and inverse dynamics with our proposed TTR strategy enjoys both the accuracy and efficiency for latent planning.

## 63. Group Advantage-Invariance Policy Optimization

**Topics:** Learning & Embodied AI<br/>
**Authors:** Hao Li, Tianliang Lv, Xinran He, Zhengkun Zhang, Gangqiang Hu, Dai Dai, Ju Huo<br/>
**Submitted:** 2026-12-24 10:23 UTC<br/>
**arXiv:** [2612.40728](https://arxiv.org/abs/2612.40728)

Reinforcement learning with verifiable rewards (RLVR) has driven strong gains on tasks with deterministic verifiers or rule-based rubrics, yet optimizing verifiable rewards alone often degrades overall user experience (UX) and conversational naturalness. Since qualities like UX cannot be measured by discrete rubrics, they are typically modeled with continuous scores from a preference reward model (PRM). Combining discrete and continuous rewards is therefore essential in post-training, but symmetric reward aggregation often allows preference signals to interfere with verifier learning. We show that beyond variance imbalance under direct reward summation, even independently normalized rewards suffer from rollout-level sign inversions---an effect that intensifies as rising pass rates shrink positive verifier advantages during training. We propose \textbf{Group Advantage-Invariance Policy Optimization} (\textbf{GAIPO}), a hierarchical credit-assignment algorithm where the primary discrete verifier determines the update sign while the continuous preference reward scales advantage magnitude without reversing that sign. Instantiated across coupled additive, decoupled, and soft bounded settings on GLM-4.5-Air and Qwen3-32B, GAIPO eliminates verifier suppression and consistently improves both verifiable accuracy and pairwise UX win rates across five controlled instruction-following benchmarks.

## 64. Beyond Ranking: How Score Spacing Shapes Visual Token Pruning

**Topics:** Perception & SLAM<br/>
**Authors:** Wujie Sun, Can Wang, Defang Chen<br/>
**Submitted:** 2026-12-24 10:10 UTC<br/>
**arXiv:** [2612.40712](https://arxiv.org/abs/2612.40712)

Visual token pruning increasingly balances query relevance against visual diversity. We show that changing only the spacing between relevance scores can alter which tokens are retained and even reverse which selection rule performs better, despite leaving the ranking unchanged. We analyze two representative selection rules, determinantal point processes (DPP) and maximal marginal relevance (MMR). DPP relies on score ratios while MMR relies on score differences, so a rank-preserving transformation can shift them in opposite directions and swap their choices on the same candidates. Across five models, three benchmarks, and two pruning budgets, switching from Min-Max to rank-based spacing replaces an average of 15-29% of DPP's retained tokens and 50-54% of MMR's. The performance gap between DPP and MMR changes significantly in seven of ten model-budget settings after correction for multiple comparisons, with reversals observed in both directions. At both budgets, changing score spacing produces a larger mean absolute change in downstream performance than switching between the two rules. Comparing rules under a single or mismatched score mapping therefore conflates rule design with score scaling, so score spacing should be evaluated explicitly alongside the selection rule. Code is available at https://github.com/zju-SWJ/ScoreSpacing.

## 65. RiceNet: An Ensemble-Based Deep Learning Framework with Grad-CAM for Explainable Rice Variant Identification

**Topics:** Perception & SLAM<br/>
**Authors:** Md. Nawab Yousuf Ali, Golam Sorwar, Fahad Ahammed, Omor Faruk Shikdar<br/>
**Submitted:** 2026-12-24 09:23 UTC<br/>
**arXiv:** [2612.40656](https://arxiv.org/abs/2612.40656)

Rice is one of the major crops harvested around the world. It is the staple food in many countries of the world. There is a plethora of rice variants. Identifying the variant of rice grain is an important task for harvesting rice and creating new climate-resilient variants. The goal of this study is to leverage deep learning techniques to create a system that can detect a variety of rice on its own. A dataset of 19 thousand images comprising of 38 distinct rice variants was utilized for model training and evaluation. Three pre-trained convolutional neural networks (CNNs): DenseNet201, InceptionV3, and EfficientNetB4 were employed, with EfficientNetB4 exclusively integrated into an ensemble model. The images were pre-processed prior training. To fine tune the models, some of the layers of the model were frozen and hyperparameter tuning was performed. The ensemble model achieved the highest accuracy of 99.59%, which is the best result among all the models. To enhance model interpretability, Gradient-weighted Class Activation Mapping (Grad-CAM) was integrated, providing visual explanations of classification decisions.

## 66. Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model

**Topics:** Navigation & Autonomy<br/>
**Authors:** Jipu Li, Shan Tian, Marco Diana, Ye Li, Helai Huang, Zhongbin Luo<br/>
**Submitted:** 2026-12-24 09:20 UTC<br/>
**arXiv:** [2612.40652](https://arxiv.org/abs/2612.40652)

World models enable closed-loop safety testing for autonomous driving, yet many video-oriented approaches do not explicitly model endogenous multi-agent interactions and persistent driving style heterogeneity, limiting authentic interaction diversity. We propose the Diverse Interactive World Model (DIWM), which uses a Paired Recursive Architecture to concurrently evolve factual and counterfactual traffic worlds from a shared prior state. Integrating a dual-pathway spatiotemporal interaction network and a compositional style modulation and control decomposition module, DIWM maps distinct style labels into heterogeneous control adjustments while preserving factual consistency. On the Waymo Open Motion Dataset, DIWM outperforms state-of-the-art baselines in factual accuracy, interaction propagation, and false-response suppression, while more than tripling physically valid style diversity. Across held-out real maneuvers, it achieves the lowest behavioral distribution discrepancy and follower trajectory error and uniquely satisfies physical jerk bounds, eliminating false-safe avoidance illusions. In closed-loop testing, style-diverse traffic uncovers 1.7 to 2.9 times more braking planner defects than homogeneous simulation, and coupled 4D rendering and video diffusion synthesize geometry-aligned counterfactual videos without trajectory drift. Thus, DIWM provides a physically compliant foundation for safety testing and controllable driving video generation.

## 67. Towards Image-Oriented Supervision via Gene Expression Deconvolution

**Topics:** Perception & SLAM<br/>
**Authors:** Emanuele Carelli, Kazuya Nishimura, Hajime Nagahara<br/>
**Submitted:** 2026-12-24 09:07 UTC<br/>
**arXiv:** [2612.40632](https://arxiv.org/abs/2612.40632)

Analyzing cellular composition in H&E-stained whole-slide images typically requires laborious cell-level annotations. To achieve annotation-free estimation, we use spatial transcriptomics with single cell RNA sequencing deconvolution as weak supervision to predict cell-type proportions directly from H\&E patches. However, the discrepancy between molecular identity and visual appearance introduces substantial label noise. We address this with two key components: 1) a gene-to-image category mapping that aggregates morphologically indistinguishable types into visually coherent categories, and 2) a robust training scheme featuring a consistency regularizer and a proportion-aware ensemble. Experiments on three public datasets show that our method outperforms adapted state-of-the-art baselines, and ablations measure the contribution of both components under weak, continuous, and imbalanced supervision.

## 68. Geometry Conditioning in Neural Operators through Representation Alignment

**Topics:** Perception & SLAM<br/>
**Authors:** Weihan Zhang, Peijia Lin, Xuan Zhao, Yuqi Chen, Jun Tao<br/>
**Submitted:** 2026-12-24 09:00 UTC<br/>
**arXiv:** [2612.40622](https://arxiv.org/abs/2612.40622)

Neural operators provide efficient surrogates for physical simulation by learning mappings from problem specifications to solution fields. However, effectively incorporating geometric information into these models often relies on specialized architectural mechanisms, tightly coupling geometry handling with the underlying operator design. In this work, we explore a different perspective: geometry can guide operator learning independently of the operator architecture. We introduce GEometry-aware Alignment of Representations (GEAR), a lightweight regularization framework that treats geometry as a relational training prior. Rather than matching representations to predefined geometric embeddings, GEAR aligns their local relations with those defined by geometry, enabling lightweight geometric guidance directly during training. To balance geometric guidance with the physical prediction objective, GEAR suppresses alignment updates that conflict with the physical prediction objective, allowing geometric structure to guide learning without over-constraining task-specific features. This decouples geometry-aware learning from architectural design and enables the same training strategy to be applied across neural operator backbones. Experiments across multiple operator architectures and simulation datasets involving varying geometries demonstrate consistent improvements in predictive performance.
