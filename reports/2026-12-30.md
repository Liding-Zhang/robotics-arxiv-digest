# Robotics arXiv Daily Digest · 2026-12-30

**125 new robotics-relevant papers** · Source: arXiv · Dates in UTC

This digest searches recent submissions in `cs.RO`, `eess.SY`, `cs.AI`, `cs.CV`, and `cs.LG`, then selects papers whose title or abstract matches robotics topics.

## 1. TCR-ARM: Tactile Context Representation and Action Refinement for Contact-Rich Robotic Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Shilin Zhu, Xincheng Yang, Haonan Jiang, Hang Sheng, Jingyi Wu, Boyan Li, Qingdong Xu, Chengpeng Quan et al.<br/>
**Submitted:** 2026-12-29 06:45 UTC<br/>
**arXiv:** [2612.46047](https://arxiv.org/abs/2612.46047)

Contact-rich robotic manipulation depends on touch to resolve contact states that vision alone may fail to reveal. Yet tactile information should not influence control uniformly. Persistent tactile context can represent contact state and interaction progress, whereas tactile-driven local action refinement should be applied selectively. We present TCR-ARM, a vision-language-action policy that realizes this distinction through two tactile interfaces derived from a shared encoder. Compact tactile representations support future latent prediction and provide persistent VLM context for action generation, while spatially dense tactile features adaptively update wrist visual tokens through a learned gate to support local action refinement. Training with both routes always enabled does not explicitly train context to support control without refinement. We therefore introduce route-aware tactile pretraining (RAT), which samples no-tactile, context-only, and full-tactile routes to train tactile context representations with and without tactile-driven action refinement, retaining context whenever refinement is enabled. After pretraining on 1,500 hours of tactile manipulation data and post-training with 100 demonstrations per task, TCR-ARM achieves 70.3% average success across six real-world contact-rich robotic manipulation tasks, outperforming the strongest evaluated baseline by 15.9 percentage points. RAT further improves average success by 10.9 percentage points over full-tactile-only training.

## 2. EmoLo: Emotion-Inspired Expressive Locomotion via Single-Policy Reinforcement Learning on Low-Cost Bipedal Robots

**Topics:** Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Masato Kobayashi<br/>
**Submitted:** 2026-12-28 21:52 UTC<br/>
**arXiv:** [2612.45594](https://arxiv.org/abs/2612.45594)

Legged robots in human-centered settings should combine reliable locomotion with behavior that is expressive and easy to interpret. This paper presents a style-conditioned reinforcement learning framework for Open Duck Mini V2 that generates emotion-inspired walking behavior through three discrete styles (Happy, Neutral, and Sad) using a single shared policy. The policy is trained in simulation with a two-part objective: locomotion terms are inherited from an open-source baseline, while a compact style objective modulates head-pitch posture and motion activity through bounded rewards and a command-dependent gate. Training incorporates sim-to-real considerations such as sensor noise, delay, external pushes, and motor limits, and the controller is exported to ONNX for onboard inference. We evaluate the method in simulation and on hardware under a controlled forward-walking protocol, focusing on trial completion and head-pitch trajectories. The results show successful locomotion with consistent style-dependent head behavior, demonstrating that emotion-inspired expressive modulation can be integrated into a deployable low-cost bipedal controller without multiple policies. Additional material is available at https://mertcookimg.github.io/emolo

## 3. Unlocking reliable dexterous manipulation from real-world online learning through a soft hand

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Longyan Wu, Jieji Ren, Jun Jiang, Chenghang Jiang, Xinyu Yang, Junxi Zhou, Ziye Wang, Bangjun Wang et al.<br/>
**Submitted:** 2026-12-29 17:55 UTC<br/>
**arXiv:** [2612.47051](https://arxiv.org/abs/2612.47051)

Reliable dexterous manipulation remains challenging given mechanical complexity and the difficulty of learning to coordinate many degrees of freedom with limited demonstration coverage and costly real-world reinforcement learning. Inspired by the joint synergies and soft-tissue compliance of the human hand, we develop SoftSkill. A soft hand adaptively accommodates diverse geometries and contact conditions, enabling primitive-based multifinger control. A policy learned from demonstrations guides task execution, while stage-specific reinforcement learning refines critical contact motions. Primitive-based control required 72% fewer grasping demonstrations than joint-by-joint control. Following online adaptation, SoftSkill achieved 100% grasping success in the original environment (30/30) and six new environments (180/180), remaining robust to physical perturbations. Beyond grasping, SoftSkill reliably completed bookmark-aware page turning (30/30) and safely handled dynamic interactions with water during ingredient rinsing. Project resources are available at https://opendrivelab.com/SoftSkill.

## 4. Obstacle-Aware Quadruped Dribbling with Timed-Path Planning Among Moving Obstacles

**Topics:** Motion Planning & Control, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Trishit Mondal, Ameya D. Jagtap<br/>
**Submitted:** 2026-12-29 17:47 UTC<br/>
**arXiv:** [2612.47032](https://arxiv.org/abs/2612.47032)

Legged robots that share space with people must cross difficult terrain, keep clear of moving objects and, in some tasks, carry an object along as they walk. Here we show that a single learned planner can serve two such skills on a quadruped: navigating obstacle courses and dribbling a soccer ball through them. The planner is a transformer that reads a short memory of onboard observations (terrain, surrounding moving objects, and the robot's own state) and outputs a timed path that specifies where to go and how fast. For navigation, a follower policy executes the path by acting in the latent space of a motion variational autoencoder trained on a gait library, which keeps every movement natural. For dribbling, a separate policy moves the ball along the path. Moving objects are perceived without object classes, through learned segmentation of moving points, Kalman tracking and a map of safe walking velocities. The planner is trained by imitating a privileged planner and then refined with reinforcement learning, and every deployed component uses onboard inputs. In simulation, the controller crosses various obstacle courses, including static barriers, moving walls, rolling balls, and pedestrians (in the form of moving cylinders), and delivers soccer balls along them. Most failures occur in contact with a moving obstacle, identifying the anticipation of moving obstacles as the main open challenge.

## 5. AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving

**Topics:** Motion Planning & Control, Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Yihuan Wang, Zhiqi Xia, Zihe Wang, Yuqi Fan, Junjie Yao, Congliang Li, Chao Lu, Huanran Wang et al.<br/>
**Submitted:** 2026-12-29 09:03 UTC<br/>
**arXiv:** [2612.46243](https://arxiv.org/abs/2612.46243)

Anticipating scene evolution can improve autonomous driving, but predicting complete future representations may devote modeling capacity to visual content already available in current observations. We introduce AlterVLA, a vision-language-action framework that uses compact, multi-horizon change tokens to focus foresight on scene evolution and provide complementary information for trajectory planning. Learning these representations in the pretrained model's own visual space avoids reliance on an external visual teacher. Predicted changes serve as direct planning conditions within a shared backbone, enabling continuous trajectory generation through a lightweight head without requiring future observations at inference. We further fine-tune AlterVLA with reinforcement learning to optimize safety, progress, and comfort beyond trajectory imitation. Accordingly, a four-stage training pipeline is developed to bridge future-supervised foresight and deployable planning. The planning interface is first learned with oracle changes and then preserved when predicted changes are introduced, before the policy is refined through reinforcement learning. Using a single front-view camera, AlterVLA achieves 88.53 PDMS on NAVSIM v1 and 87.82 EPDMS on NAVSIM v2 under supervised fine-tuning. With reinforcement fine-tuning, it achieves 90.94 PDMS on NAVSIM v1. Ablations show that temporal-change conditioning outperforms full-state prediction and the no-change baseline in PDMS.

## 6. Online Impedance Adaptation for Contact-Rich Manipulation via Diferentiable Reward Gradients

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Ziqi Wang, Bruce Qing Tang, Lingbo Feng, Chang Liu, Zhibo Pang<br/>
**Submitted:** 2026-12-29 08:18 UTC<br/>
**arXiv:** [2612.46176](https://arxiv.org/abs/2612.46176)

Contact-rich manipulation with highly compliant tools, such as wiping a surface with a sponge, challenges classical variable impedance control: the tool has nonlinear, hysteretic dynamics that are hard to model precisely. Reinforcement learning requires far more physical trials to tune gains. We adapt impedance online from a budget of 400 physical trials. A compact frozen surrogate reward model maps measured tactile states and candidate stiffness/damping gains to a bounded interaction-quality score. At each stroke boundary, a trust-region step along the model's analytic gradient updates gains for the next stroke, yielding smooth, bounded gain trajectories. A warm start combining a brief physical probe and model search handles expected context shifts, while online updates respond to abrupt changes. On an unseen low-friction surface, the controller recovers near-optimal compliance within roughly six strokes. On a high-friction surface far outside the training range, under identical reward and safety constraints, our bounded update keeps peak normal force about half that of Bayesian optimization and policy learning, which push the manipulator toward the 50 N cutoff. All methods optimize the same physical reward; the difference lies in their update rules. A bounded local gradient step on the fixed reward model keeps gains near the tested region and avoids out-of-distribution extrapolation. By contrast, exploration in acquisition functions and policy extrapolation drive gains toward untested extremes when surface properties change. This mechanism is validated on hardware and calibrated numerical simulations. Compared with trust-region Bayesian optimization, our surrogate achieves comparable performance and safety at much lower computational cost: a constant-time gradient step of about 0.3 ms instead of Gaussian-process refitting whose cost grows cubically with data size.

## 7. Interpretable and Efficient Equivariant State Representations for Locomotion Policies

**Topics:** Motion Planning & Control, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Evelyn D'Elia, Luc Brogat-Motte, Edoardo Caldarelli, Giulio Turrisi, Claudio Semini, Lorenzo Rosasco<br/>
**Submitted:** 2026-12-29 14:48 UTC<br/>
**arXiv:** [2612.46728](https://arxiv.org/abs/2612.46728)

Reinforcement learning (RL) is a powerful tool for legged robot control, but suffers from a limited ability to generalize to task variations and a need for large amounts of data to achieve acceptable performance. Contemporary attempts to address these concerns often add extra complexity to the RL algorithm, which increases training time. In this work, we propose eRFFKooP, which employs fixed equivariant random Fourier features and closed-form Koopman approximation to reduce the number of samples and time required to train a successful policy. We accompany this framework with theoretical bounds on the Koopman operator approximation from finite samples, showing how equivariance can improve the data-efficiency of Koopman estimation. Our RL pipeline uses the equivariant state prediction provided by the Koopman model as privileged information, and enforces symmetry constraints on the actor and critic networks, yielding a well-informed, symmetric policy, while the learned Koopman model decomposes into interpretable symmetric and antisymmetric modes. eRFFKooP is validated on two different quadruped robots and four challenging locomotion tasks, one of which is deployed on the real Go2 robot. Results show zero-shot transfer to mirrored tasks, convergence to most reward thresholds in fewer iterations than equivariant baselines, and 11% less training time on a bipedal balancing task than a Koopman autoencoder method. Project page: https://erffkoop.github.io

## 8. Which Parts of a Dance Must Change? Event-Preserving Whole-Body Control for Humanoid Dancing

**Topics:** Motion Planning & Control, Humanoids & Legged Robots<br/>
**Authors:** Zheng Pan, Peilin Li, Xinxiang Huang, Hao Sun, Yan Ma, Liang Yu, Liang He<br/>
**Submitted:** 2026-12-29 00:56 UTC<br/>
**arXiv:** [2612.45721](https://arxiv.org/abs/2612.45721)

A humanoid may complete a dance without performing its intended jump, or finish a turn and lose balance on the next step. We investigate how the choice of contact forces and local changes to a reference motion affect both event fidelity and balance. A centroidal model predictive controller and an inverse-dynamics whole-body controller executed nine individually prepared dances in torque-driven simulation. All nine ended in a stable hold under nominal conditions. With identical forefoot motion objectives, the robot completed the dance only when forces were restricted to the two front endpoints. During planned stance, a margin incorporating future support correctly ranked 56 of 63 matched pairs of disturbance directions by eventual settling, compared with 48 for instantaneous clearance. Both ranked 62 of 70 pairs correctly for local recovery. In one dance, four of seven corrections sufficed for nominal settling, yet removing the other three led to eight additional failures under disturbance. In another, local changes in timing and posture restored a 270\,ms single-leg jump. With a 2\,ms torque delay, the robot settled in only two of four dances tested. These findings distinguish event fidelity from balance over the remaining motion.

## 9. RoBOReL: Bayes Optimal Offline Meta Reinforcement Learning for Robotic Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Adi Levy, Tal Daniel, Orr Krupnik, Tom Jurgenson, Elisei Shafer, Aviv Tamar<br/>
**Submitted:** 2026-12-29 08:23 UTC<br/>
**arXiv:** [2612.46184](https://arxiv.org/abs/2612.46184)

Reinforcement learning (RL) on real robots can potentially adapt behavior to changing environment conditions, but is challenging due to the slow process of learning from interactions. While recent progress has been made in learning single tasks, using offline data, demonstrations, or prior knowledge, adapting to multiple possible tasks effectively multiplies the required resources for learning and model selection. To address this, we propose an offline framework for real robot Meta RL. By focusing on a (approximately) Bayes-optimal approach, our method learns the fastest adaptation possible, solving new tasks in a handful of attempts. By designing novel data collection and offline policy evaluation techniques, our method allows to collect data once, and select a well-performing policy checkpoint without any additional robot time. We demonstrate promising results in simulation and on a challenging real robot peg insertion task. Video rollouts are provided on our project page: https://sites.google.com/view/roborel/home

## 10. V2W: Vision-Guided Precision Dexterous Manipulation via Weight-Space Programming

**Topics:** Manipulation & Grasping<br/>
**Authors:** Haochen Liu, Xing Liu, Yaowen Hu, Zhenyu Zou, Shichuang Wang, Cheng Cheng<br/>
**Submitted:** 2026-12-29 06:58 UTC<br/>
**arXiv:** [2612.46069](https://arxiv.org/abs/2612.46069)

Vision-guided precision dexterous manipulation demands tight coupling between open-world visual perception and geometrically accurate closed-loop control. Recent weight-space programming methods enable foundation models to synthesize neural controllers without gradient training, yet existing approaches operate blind on fixed scene geometry because reasoning models cannot construct pixel-level visual encoders from scratch. We introduce V2W, a training-free, three-stage framework that integrates modular visual foundation models with weight-space programming for closed-loop visual manipulation. First, a frozen, model-agnostic visual front end extracts structured 3D geometric representations and continuous object tracks from onboard camera streams without task-specific fine-tuning. Second, a multimodal foundation model synthesizes the initial architecture and weights of a stateful neural policy from task semantics, robot kinematics, and grounded visual geometry, encoding motion trajectories and alignment priors before physical interaction. Third, across physical rollouts, the foundation model inspects multimodal execution feedback offline to diagnose errors and revise policy weights and structure, requiring no demonstrations, reward functions, simulators, or gradient updates while remaining entirely outside the online control loop. Validated on a physical 6-DoF manipulator performing precision three-prong power-plug insertion under randomized placements, orientations, clutter, and execution perturbations, a single frozen V2W controller achieves an 80.0% blind insertion success rate by round five and 95.5% by round fourteen.

## 11. TransLoopMPC: Model Predictive Control of Internal Computational Dynamics in Looped Transformers

**Topics:** Motion Planning & Control<br/>
**Authors:** Athanasios Zeris<br/>
**Submitted:** 2026-12-28 22:44 UTC<br/>
**arXiv:** [2612.45637](https://arxiv.org/abs/2612.45637)

Language models based on Transformers form predictions from internal representations that are refined through successive computational operations. Looped Transformers make this refinement explicit by reusing the same layers before selecting an output token. We investigate whether model predictive control (MPC) can guide this process during inference without retraining the language model. TransLoopMPC measures intermediate output distributions and changes in hidden representations, and uses an identified dynamical model to predict the effects of adjusting the attention and feed-forward residual gains. At each recurrent boundary, a constrained optimizer selects a sequence of gain adjustments, applies the first adjustment and repeats the calculation using new measurements. Experiments on the pretrained Ouro language model show that bounded variations in the gains influence subsequent computation and that the predictor captures part of this response. The controller adapts its decisions as computation progresses. Answer accuracy improves slightly over nominal inference in the evaluated samples, but a clear advantage over simpler control strategies is not established. Improvements in correct-answer probability on internal questions do not carry over to the external evaluation. The study establishes a framework for constrained predictive feedback within a pretrained looped Transformer and highlights the importance of predicting how control actions affect answer correctness.

## 12. Where and When to Steer: Training-Free Dual-Space Guidance for Vision-Language-Action Policies

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Tong Wang, Qiang Wang, Fangyi Jiang, Donghai Shi<br/>
**Submitted:** 2026-12-29 03:35 UTC<br/>
**arXiv:** [2612.45862](https://arxiv.org/abs/2612.45862)

Vision-language-action (VLA) policies may mistakenly reach for a familiar object even when instructed to manipulate a different one. This can happen when learned visual shortcuts link familiar scenes to demonstrated actions. Existing counterfactual action guidance (CAG) makes actions more responsive to language, but sustained guidance increases computational cost and may disrupt grasping or placement. Where should guidance act, and when should it stop? We find that brief edits to intermediate visual representations can redirect incorrect reaches, while velocity guidance can help complete manipulation. We propose a training-free router that estimates language sensitivity from initial denoising velocities with and without the instruction. Small differences trigger brief joint visual and velocity guidance. Larger differences trigger velocity guidance alone until the robot detects a lift through proprioception. The native policy then resumes control. On LIBERO-CF, we improve faithful success by 11.6 and 10.0 percentage points over full-horizon action- and velocity-space CAG, respectively, with 23.4% and 29.0% fewer vision-language model calls. We also test our method on a WidowX-250S.

## 13. OSM-VSLAM: A General OpenStreetMap-Aided Framework for On-Road Stereo Visual SLAM

**Topics:** Perception & SLAM<br/>
**Authors:** Lingtong Zhong, Guoqing Chen<br/>
**Submitted:** 2026-12-29 07:11 UTC<br/>
**arXiv:** [2612.46086](https://arxiv.org/abs/2612.46086)

Stereo visual odometry drifts, and small errors in calibration and matching bias its scale. OpenStreetMap (OSM) could bound this drift, but its centerlines are imprecise, road widths are often missing, and long straight roads say nothing about the distance driven. We present OSM-VSLAM, a general framework that aids on-road stereo visual SLAM with OSM and lets the map constrain only what it knows. It needs only relative poses from the odometry, so the stereo front-end can be exchanged. Instead of pulling the vehicle toward a centerline, the real-time layer uses the direction of the road, the chord between distant road points and a one-sided driving corridor, and estimates the odometry scale from the map. A separate on-road constraint gradually moves only the published pose back onto the road and leaves the estimator undisturbed. In parallel, a mapping layer repeatedly solves the whole drive so far, so that a later bend, loop or shape match also corrects the road behind it; a colored dense map follows every solution. The front-end is an improved SOFT2 in which a stereo offset estimated from far points replaces free extrinsics. In online runs on ten KITTI sequences, the average horizontal error falls from 4.99 m (visual odometry) to 2.33 m in real time and to 1.45 m for the final map trajectory, and the share of frames outside the OSM corridors from 36.5 to 0.7%. With the same parameters, the framework lowers the error of ORB-SLAM3 odometry from 8.55 to 3.53 m. Loops and a height chain reduce the mismatch between two passes of a place from 1.40 to 0.41 m in the plane and from 4.63 to 0.03 m in height.

## 14. Marker-Free Infrastructure-Based Localization of Multiple Ground Robots with Two Stereo Depth Cameras

**Topics:** Perception & SLAM, Navigation & Autonomy, Multi-Robot Systems<br/>
**Authors:** Muhammad Rizwan, Muhammad Awais Khan, Muhammad Huzaifa Rahim Malik, Muhammad Mohsin Razaqi, Muhammad Ahmad Kamran<br/>
**Submitted:** 2026-12-29 06:04 UTC<br/>
**arXiv:** [2612.46003](https://arxiv.org/abs/2612.46003)

Accurate robot localization is essential for evaluating autonomous navigation and multi-robot coordination, yet many laboratory tracking systems require specialized camera installations or markers attached to each robot. This paper presents a marker-free localization and tracking system that uses two stereo depth cameras to monitor heterogeneous ground robots in an 8x3 m arena. The system detects robots in camera images, estimates their three-dimensional positions from stereo depth, maps these measurements to a common floor coordinate system, and combines observations from both cameras to maintain robot tracks. Measuring a robot's elevated body and treating the resulting point as a floor position introduces a height-dependent bias, which we derive geometrically and remove by projecting the measured points onto the calibrated floor plane. Across 68 parked-robot recordings at 34 floor locations, this correction reduces the mean localization error from 14.4 cm to 5.8 cm under leave-one-out calibration (jitter 0.3 cm), equal to a rigid 3-D calibration, and to 4.9 cm when a per-camera, per-class offset is removed. The live tracker kept a duplicate track near a parked robot in 23.5% of steps; gating each camera to its calibrated range and merging close same-class tracks reduces this to 4.4%. In four runs with a single moving robot, the robot was tracked in every step. The system operates at approximately 30 frames per second per camera.

## 15. SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing

**Topics:** Perception & SLAM<br/>
**Authors:** Zhenzhong Cao, Chenyang Zhao, Yinuo Song, Jingtai Liu<br/>
**Submitted:** 2026-12-29 02:10 UTC<br/>
**arXiv:** [2612.45777](https://arxiv.org/abs/2612.45777)

Real-time dense simultaneous localization and mapping (SLAM) with open-vocabulary 3D instance understanding and interactive editability remains challenging. Existing open-vocabulary 3D Gaussian Splatting (3DGS) systems either distill high-dimensional language features onto every Gaussian--causing severe memory overhead, cross-boundary feature bleed, and sub-2 FPS mapping--or rely on heavy multimodal large language models (MLLMs) offline. We present SurfInst-GS, a decoupled RGB-D 3DGS SLAM framework uniting surface-aligned instance mapping, lightweight semantic purification, and multi-plane editing. During online mapping at ~30 FPS, SurfInst-GS couples minimum-axis surface flatness regularization with a compact 12-d unit-sphere contrastive instance field and semantic-gradient Gaussian splitting, followed by a 0.33 s closed-form visibility lifting. Offline, in only 4.07 s without any MLLM, it purifies object semantics via Top-3 high-definition SigLIP2 cropping, dual-space Z-score fusion, affinity merging, and 3D connected-component bilateral CRF refinement. Finally, orthogonal 1-3 support-plane decomposition enables 2-3 s interactive multi-plane 3DGS inpainting. On Replica, SurfInst-GS achieves 37.37 dB PSNR, 0.3219 Global-102 mIoU, 55.13% single-query mAcc (#1 overall at ~30x faster mapping), and 96.57% hole alpha fill. Code is available at https://github.com/zhenzhongcao/SurfInst-GS.

## 16. Generalisation of monocular altitude estimation from nadir UAV images across flight sessions: an evaluation with laser rangefinder labels

**Topics:** Navigation & Autonomy<br/>
**Authors:** Ahmet Ertuğrul Arık<br/>
**Submitted:** 2026-12-29 18:28 UTC<br/>
**arXiv:** [2612.47123](https://arxiv.org/abs/2612.47123)

A single nadir image could give an unmanned aerial vehicle its height above the surface, but published accuracies mostly come from the flights used for training. We collected 20,640 images in 18 flight sessions over Cappadocia, Türkiye, labelled them with the on-board laser rangefinder and tested a vision transformer on sessions excluded from training. At new places in familiar sessions its mean absolute percentage error is 7.4%, against 47.8% for a constant set to the training median. On eight unseen sessions near 300 m the error is 9.5-11.1% and the constant is better (7.5-8.0%); adding three of them to training lowers the error on the other five to 8.1%, still above the constant. With two sessions spanning 66-569 m held out, the model reaches 10.0% and 16.4%, the constant 43.3% and 51.8%. Images convey coarse height to new flights, but a scale error that varies between flights prevents finer estimates.

## 17. RoboX: Scaffolding End-to-End Training for Robot Manipulation Agents

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Zixing Lei, Pei Lin, Haoyang Li, Anzhe Chen, Yichen Li, Gengze Zhou, Ye Wang, Chenxi Xiao et al.<br/>
**Submitted:** 2026-12-29 16:38 UTC<br/>
**arXiv:** [2612.46910](https://arxiv.org/abs/2612.46910)

Frontier vision-language models (VLMs) such as GPT-6-Astra can now select visual targets and generate end-effector poses from fresh observations. A key question is how to organize physical interaction so this capability executes reliably and improves via end-to-end reinforcement learning (RL). Policy-code scaffolds such as CaP-X delegate grounding and control to specialist models and motion primitives, leaving key decisions outside the VLM and end-to-end learning. Digital scaffolds such as Codex and Claude Code keep these decisions in the model, but coding-oriented execution causes failures and long trajectories that hinder RL. We introduce RoboX, a robot manipulation scaffold designed for end-to-end RL, keeping perception-to-action decisions within a single trainable VLM. RoboX combines closed-loop planning, batched geometric tools, and feedback-driven skills to improve RL cold starts and rollout efficiency, with handoff-aligned segments supporting long-trajectory training. Compared with Codex, RoboX raises GPT-6-Astra's zero-shot success from 75.8% to 90.0% across four simulators and from 60.0% to 88.0% on a real robot. RoboX further improves the effectiveness of end-to-end RL, yielding success-rate gains of 21.6 percentage points (pp) on in-distribution tasks and 7.4 pp on unseen-category tasks, compared with 8.5 pp and 2.9 pp under Claude Code, respectively.

## 18. When and How to Apply Visual Instructions for Vision-Language-Action Models

**Topics:** Motion Planning & Control, Learning & Embodied AI<br/>
**Authors:** Aleksander Wojsz, Franciszek Sobota, Marek Cygan, Markus Wulfmeier, Mateusz Wyszyński<br/>
**Submitted:** 2026-12-29 16:29 UTC<br/>
**arXiv:** [2612.46896](https://arxiv.org/abs/2612.46896)

Vision-Language-Action (VLA) models require precise task instructions to reliably control robots. Visual instructions can reduce the ambiguity of language inputs and improve steerability by marking targets directly in camera images, but their effectiveness depends on when and how targets are marked. We systematically ablate instruction timing, shape, delivery format, and view coverage in simulation, using existing policy image inputs without architectural changes. Live markers updated at every observation substantially outperform static, first-frame markers. Short delays have little effect, enabling computationally complex live annotations, whereas delays of several seconds make policies trained with live markers perform worse than policies trained and evaluated with static markers. Across policy backbones and tasks, marker shape interacts with policy and task characteristics, with masks and bounding boxes providing reliable overlay choices. We further compare overlays, blur, blackout, and separate-image instructions, as well as which camera views carry them. On three real-robot tasks, visual instructions consistently improve performance over language alone. These results establish the practical benefits of visual steering and identify temporal alignment and visual design as key factors in reliable robot control.

## 19. Keep What You Know, Fix As You Go: Evolving Vision-Language-Action Models Beyond Demonstrations

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Mingxi Jiang, Zikang Chen, Xinran Yu, Yasutaka Narazaki, Ziying Song<br/>
**Submitted:** 2026-12-29 15:13 UTC<br/>
**arXiv:** [2612.46774](https://arxiv.org/abs/2612.46774)

Self-training from verifiable outcome rewards has substantially improved the reasoning capabilities of large language models, yet directly applying this paradigm to recursive self-improvement (RSI) of generalist Vision-Language-Action (VLA) policies often induces performance degradation and skill forgetting. We trace this collapse to two coupled mechanisms: binary outcomes confound valid prefixes with post-divergence errors, driving prefix erosion under clipped outcome-broadcast RL; meanwhile, self-collected wins skew toward easy tasks and bend shared velocity fields inside a single Action Expert. We propose SOLVER, a scale-free framework updating a single Action-Expert LoRA from binary outcomes without test-time overhead by uniting divergence splitting with a proprioceptive gripper guard, competence-gated velocity anchoring under a Flow-ODE Grönwall bound, and multi-anchor polar-cone dual-QP consolidation. Across diverse VLA scales, manipulation suites, and zero-shot counterfactual transfer, SOLVER sustains monotonic recursive gains while curbing forgetting and compact-model collapse.

## 20. RegICL: In-Context Robot Learning with Region-Level Retrieval

**Topics:** Learning & Embodied AI<br/>
**Authors:** Ningwei Bai, Zonghao Yan, Jiarui Li, Liuhaichen Yang, Bojun Long, Hanbo Ma, Yi Dong, Zezhi Tang<br/>
**Submitted:** 2026-12-29 13:22 UTC<br/>
**arXiv:** [2612.46574](https://arxiv.org/abs/2612.46574)

In-context robot policies adapt to new tasks by conditioning on retrieved demonstrations, without parameter updates. Whole-image retrieval, however, does not indicate which object to manipulate or where it is. We present RegICL, which adds object bounding boxes to a retrieval-augmented vision-language-action policy in two ways: box-aware retrieval ranks demonstrations by image and box distance, and text boxes give the object locations in the policy input. We evaluate on held-out tasks in LIBERO and in position-randomised scenes with duplicate targets and similar distractors. With ground-truth boxes, RegICL raises success over an image-only baseline from 1.9% to 15.5% in scenes with seven or eight objects and from 10.0% to 24.3% in scenes with four. Text boxes bring most of this gain, and box-aware retrieval helps the policy contact the correct object first. RegICL outperforms fine-tuning only in the more cluttered scenes, and boxes do not improve success in fixed layouts.

## 21. DuoFrame: Steering Vision-Language-Action Models Towards Robust Spatial Grounding

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yanyan Zhang, Xinpeng Li, Wang Yang, Chaoda Song, Shouren Wang, Mohsen Hariri, Debargha Ganguly, Kai Ye et al.<br/>
**Submitted:** 2026-12-29 12:49 UTC<br/>
**arXiv:** [2612.46521](https://arxiv.org/abs/2612.46521)

Vision-Language-Action (VLA) models offer flexible robotic manipulation, yet struggle with altered or missing spatial cues including viewpoint shifts and occlusions. Existing approaches based on visual augmentation or 3D-aware representation learning require policy adaptation, whereas observation reconstruction depends on reliable image synthesis. Our key insight is that object-level spatial relationships can provide an independent basis for motion steering, complementing the visuomotor capabilities of VLAs. We therefore propose DuoFrame, a dual-branch method that pairs an independent controller grounded in the robot coordinate frame with a frozen VLA that uses the original image frames for manipulation. The Steering Branch predicts the general direction of end-effector motion from task-relevant object states in a shared robot coordinate frame, while the Manipulation Branch retains the VLA's original visual inputs and provides fine-grained pose adjustments. Both branches jointly control the robot through action-level fusion, enabling robust spatial grounding under visual shifts while leaving the VLA unchanged and avoiding visual reconstruction errors. Across multiple simulation benchmarks and VLA backbones, DuoFrame improves success rates by up to 42.24 percentage points over the base policies and outperforms the strongest competing method by up to 25.30 points. These gains carry over to the real robot, where DuoFrame improves the average success rate by 44.44 percentage points over the base policy.

## 22. When the Gate Does Not Gate: Bounded Memory Injection with Normalized Direction for Vision-Language-Action Models

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Huawei Ji, Siting Wang, Yuanhao Sun, Lei Ren, Kun Zhan, Xie Yan, Yuhui Wan, Cheng Deng<br/>
**Submitted:** 2026-12-29 12:11 UTC<br/>
**arXiv:** [2612.46477](https://arxiv.org/abs/2612.46477)

Memory-dependent manipulation requires robots to act on visual cues that are no longer observable. Existing memory-augmented vision-language-action (VLA) models retrieve history from an external memory bank and add it to the current representation as a gated residual. The gate is expected to control how strongly memory is injected. However, we show that this expectation often fails. Across common designs, the gate degenerates. It either saturates or collapses toward zero, losing its variation across inputs. Control over injection strength then shifts to the memory projection, which undermines the fusion of memory. We trace this to scale coupling between the gate and the projection. Because training constrains only their product, the gate value neither reflects nor bounds injection strength. We propose BIND-VLA, which decouples the direction and magnitude of the memory update. The projection is orthogonalized against the current representation and normalized, so it determines only the update direction. The gate sets the fraction of a fixed update budget. It thus becomes identifiable, and memory injection is explicitly bounded. BIND-VLA also compresses each past timestep into a single memory token and keeps history outside the backbone, leaving the input length unchanged. On nine MIKASA-Robo memory tasks, BIND-VLA reaches 38.4% average success, 6.0 points above dot-product gated fusion with the same architecture. Its gate no longer degenerates, with a coefficient of variation of about 50% compared with below 5% for the dot-product gate. Fixing it to its mean value lowers average success by 9.2 points. When trained on LIBERO, where history is rarely needed, the gate switches memory off, and BIND-VLA matches the memory-free policy at 92.4% versus 92.2%.

## 23. Energy-based modelling of a coupled tendon-driven robot finger with locking friction: identification from built-in sensors and prediction of contact behaviour on the Shadow Dexterous Hand

**Topics:** Manipulation & Grasping<br/>
**Authors:** Rajmeet Singh, Manveen Kaur, Shahpour Alirezaee<br/>
**Submitted:** 2026-12-29 10:26 UTC<br/>
**arXiv:** [2612.46347](https://arxiv.org/abs/2612.46347)

The article addresses a general modelling and simulation problem: simulators of dexterous robot hands use ideal joint actuators and omit the tendon transmission and dry friction that govern slow, contact-rich motion, which widens the gap between simulation and hardware. We build a multi-domain, energy-consistent bond graph simulation model of a tendon-driven finger of the Shadow Dexterous Hand, joining electrical drives, elastic tendons, link dynamics, contact and friction in one framework. A locking friction element made from standard bond graph elements reproduces the Dahl model without switching logic and can be reused in other bond graph models. The model is identified with low-cost equipment and validated on real hardware, including a contact behaviour that it predicts without refitting. We also quantify what the common ideal-actuator simplification costs (11 degrees of joint error and 44% of the contact force). The work therefore fits the journal's applications section, contributing modelling methodology and simulation validation relevant to the design, training and testing of mechatronic and robotic systems.

## 24. Data Poisoning That Accelerates Hardware Fatigue in Data-Centric Robot Learning

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Jian Kim, Sinjae Kang, JaeHyeok Doo, Kimin Lee<br/>
**Submitted:** 2026-12-29 09:26 UTC<br/>
**arXiv:** [2612.46278](https://arxiv.org/abs/2612.46278)

Robot learning pipelines increasingly rely on large-scale demonstration data aggregated from diverse sources, where task success is often the primary criterion for data validation and filtering. However, successful demonstrations can still encode physically costly execution patterns. We show that this creates a safety blind spot, where policies can complete tasks while systematically incurring hidden physical burden. To study this failure mode, we introduce Fatigue Injection, a diagnostic data-poisoning method that injects small, structured perturbations into successful demonstrations during data collection, targeting physical execution costs rather than task behavior. We quantify the resulting burden using cumulative fatigue damage and operating energy, two hardware-aware metrics that expose physical costs hidden behind successful executions. Across simulation and real-world manipulation tasks, policies trained on poisoned data achieve success rates comparable to clean baselines while incurring substantially higher cumulative fatigue damage and energy costs, with fatigue damage exceeding 100 times that of clean policies at preserved success rates. Notably, this effect persists under partial poisoning and across diverse policy architectures, and is only partially mitigated by simple inference-time smoothing and only partially detected by generic data-inspection baselines. Together, these results show that task success alone is an insufficient quality gate for safe robot learning, motivating hardware-aware auditing of execution-level dynamics and physical burden in demonstration data to support safe real-world deployment.

## 25. Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction

**Topics:** Perception & SLAM<br/>
**Authors:** Yi Huang, Yao Zhu<br/>
**Submitted:** 2026-12-29 07:29 UTC<br/>
**arXiv:** [2612.46116](https://arxiv.org/abs/2612.46116)

Robots and augmented reality systems need 3D maps that keep distinct places separate and align multiple visits to the same place. These goals are difficult to achieve in environments with repeated layouts, such as hotels with nearly identical rooms. Feed-forward reconstruction models that associate frames by appearance can merge distinct rooms even when given every video frame. Visual odometry can distinguish those rooms by tracking motion between them, but accumulated drift can misalign repeated visits to the same room. We introduce Odo3R, an Odometry-guided method for feed-forward 3D Reconstruction that learns to reconcile these cues. We estimate visual odometry on overlapping windows of consecutive frames using the frozen feed-forward model $π^3$ and chain the local trajectories through shared frames. Trainable pose-injection blocks incorporate scale-normalized relative odometry poses into global attention over sparse keyframes. We train the blocks on sequences that expose both types of conflict: visually similar rooms that odometry places apart, and revisits that odometry fails to align. Given sparse keyframes and their odometry poses, the resulting model predicts camera poses and dense point maps in one forward pass. Furthermore, we introduce HotelTwins, a pair of rendered and real hotel benchmarks that we will release with our rendered training hotels. We measure joint success at separating rooms and aligning revisits on HotelTwins and on HM3D-Twins (rendered houses with copied rooms). On HotelTwins-Real, Odo3R raises the joint success AUC of its base model $π^3$ from 0.03 to 0.79. Odo3R also generalizes across base models, improving joint success when applied to Pi3X, VGGT and MapAnything.

## 26. T-RATS: MPC for Subsurface Robotic Laser Thermal Therapy

**Topics:** Motion Planning & Control<br/>
**Authors:** Vincent Y. Wang, Ravi Prakash, Arpit Mishra, Pei Zhong, Ryan P. McNabb, Loris Fichera, Patrick J. Codd, L. J. Bridgeman<br/>
**Submitted:** 2026-12-29 06:44 UTC<br/>
**arXiv:** [2612.46046](https://arxiv.org/abs/2612.46046)

In oncology, thermal therapy improves drug delivery to tumors when a prescribed thermal dose is delivered throughout the target volume while limiting collateral damage to surrounding healthy tissue. Robotically controlled lasers can heat small, precisely placed spots across a large workspace, but heat keeps spreading after actuation and dose accumulates below the observable surface, so consistent volumetric dosing is hard to achieve by hand. We present thermal robot-assisted tissue surgery (T-RATS), which combines a robotic laser platform, thermal sensing, and model predictive control (MPC) to deliver a cumulative thermal dose across a target tissue volume while enforcing spatially varying temperature limits. A finite-element heat-diffusion model predicts future temperatures, and a steady-state Kalman filter corrects the model's volumetric estimate with thermal images of the surface. Each control step takes 131 ms on a consumer GPU. Efficacy of the system was demonstrated in simulation, on a thermally responsive tissue phantom, and on ex vivo porcine brain tissue. In phantom tissue, the predicted depth of thermal penetration matched coagulation boundaries in sectioned samples with a Dice score of 84.6%, and filtering reduced the error at withheld surface nodes by up to 57% relative to open-loop prediction. In ex vivo porcine brain, T-RATS delivered 0.5 cumulative equivalent minutes at 43 $^\circ$C (CEM43) to 90.5-97.5% of three target volumes, exceeding the temperature limits by a mean of at most 0.74 $^\circ$C over the violated region.

## 27. One Action Protocol for All Robots

**Topics:** Manipulation & Grasping, Learning & Embodied AI, Multi-Robot Systems, Humanoids & Legged Robots<br/>
**Authors:** Fengxiaoxiao Li, Chao Liang, Xu Huang, Yufeng Sun, Ke Chen, Jianhuan Lai, Tianyi Ding, Jiawen Chen et al.<br/>
**Submitted:** 2026-12-29 05:50 UTC<br/>
**arXiv:** [2612.45982](https://arxiv.org/abs/2612.45982)

Scaling embodied intelligence requires not only stronger foundation-model agents (System2) and policies (System1), but also a shared physical execution layer (System0) that generalizes across robots and evolves independently. Today, demonstrations and policies remain coupled to robot-specific action spaces and controllers, forcing costly per-robot adaptation and preventing control advances from benefiting existing upstream models. We present Unified-System0 (US0), a runtime framework that decouples upstream action intent from hardware actuation via an extensible 111D Action Interface. This protocol unifies base motion, body and foot increments, 22-DoF canonical hand shapes, and gripper openings under shared physical conventions, while each robot's System0 maps targets to native commands via bounded whole-body optimization, geometric hand retargeting, and substep feedback. Across arms, multifingered hands, mobile manipulators, quadrupeds, and humanoids in simulation and on hardware, one protocol executes multi-robot teleoperation, egocentric human-to-hardware transfer, cross-hand manipulation, and agile maneuvers from triple jumps to inversions. Holding upstream models fixed, US0 transfers frozen System1 policies zero-shot to three heterogeneous target embodiments on each of two benchmarks, achieving 57.92% mean success on 50 RoboTwin tasks after transfer from ALOHA-AgileX and 36.67% mean skill completion on 10 more demanding whole-body mobile manipulation tasks in BEHAVIOR-1K after transfer from R1 Pro, and supports closed-loop System2 agents across four mobile manipulators. Conversely, upgrading System0 under fixed 111D commands lifts mobile manipulation success on 100 tasks from 38% to 44% by combining steering feedback with collision avoidance and doubles dynamic quadruped pass rates from 50% to 100% without skill regression. Code and benchmarks will be publicly released.

## 28. Visually Similar, Materially Different: A Dataset for Robot Material Discrimination and Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Jiahao Zhao, Chaofan Yang, Mingjun Yang, Bo Zhang<br/>
**Submitted:** 2026-12-29 04:39 UTC<br/>
**arXiv:** [2612.45925](https://arxiv.org/abs/2612.45925)

Robots often need to distinguish materials when objects share similar shapes and colors. In existing vision-language-action (VLA) evaluations, material identity may be correlated with object position and other appearance cues, making it difficult to tell whether a successful choice reflects material discrimination or reliance on correlated cues. We present a simulated RGB manipulation dataset that matches object shape and color while independently varying the requested material and object positions across paired scenes. Comparing choices across each group assesses whether a policy can consistently distinguish the target material after the positions are exchanged. The dataset spans 37 task collections and 7,400 demonstration entries, including a shared training view. Tasks progress from selecting an object or destination to repeated sorting and placement, and then to reasoning under coupled constraints. This structure supports the study of material discrimination across single decisions and longer interactions, and provides a basis for future closed-loop evaluation and exploration of richer sensory observations.

## 29. ActRehearse: Training-Free Robot Manipulation Video Generation via Simulated Action Replay

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yilu Sun, Weicheng Fang, Chengbing Ying, Zaiyang Song, Nanfei Ye, Lingyi Du, Yu Liu, Xunzhao Yin et al.<br/>
**Submitted:** 2026-12-29 03:27 UTC<br/>
**arXiv:** [2612.45857](https://arxiv.org/abs/2612.45857)

Pretrained video models offer a promising approach to modeling robot-environment interactions in embodied intelligence by synthesizing future scenes from robot actions. However, video models can generate visually plausible sequences with physically inconsistent robot-object interactions, while reconstruction-based simulation remains sensitive to errors in scene geometry and physical properties. We introduce ActRehearse, a framework that explicitly computes robot-object interactions during condition construction for video generation. It reconstructs a manipulation scene from an initial image and metric scene cues without predefined object assets, combining observation-based geometric fitting, functional-orientation constraints, and stable initialization to preserve image alignment and support stability. We then simulate the given robot motion in this scene, applying bounded auxiliary forces and torques to manipulated objects to mitigate interaction errors caused by modeling inaccuracies. We render the robot motion and resulting object responses together into a condition video for a frozen pretrained video generator, separating interaction computation from appearance synthesis. We evaluate ActRehearse across 600 episodes from RoboTwin, RoboDojo, and DROID with two video generators. With MiniMax H3, ActRehearse exceeds the strongest evaluated baseline by 6.23 points in mean WorldArena Overall score.

## 30. LongcheerVLA-1: Gaze-Regularized Cross-Tower Conditioning for Vision-Language-Action Pretraining

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Guozhong Luo, Jun Zhang, Cheng Ge, Bing Shen, Lihui Cheng<br/>
**Submitted:** 2026-12-29 03:02 UTC<br/>
**arXiv:** [2612.45830](https://arxiv.org/abs/2612.45830)

A robot following a single instruction may need to track different spatial relations as it grasps, transports, and places an object. We present LongcheerVLA-1, a vision-language-action model that combines layerwise cross-tower conditioning with gaze supervision guided by task prompts. Each of the vision-language backbone's eight full-attention layers supplies keys and values from the observation prefix to a corresponding block in a flow-matching action expert. We train a gaze teacher on robot demonstrations with region annotations for selected frames. Given the same frame, a grasp prompt directs the teacher to the gripper tips and the object, whereas a placement prompt also brings the destination into focus. The teacher generates heatmaps offline to supervise the backbone's text-to-visual attention during training. The policy requires no gaze teacher at inference time. We pretrain on 13,284 hours of human and robot demonstrations and fine-tune the model separately on two simulation benchmarks. LongcheerVLA-1 achieves mean success rates of 98.30% on LIBERO and 68.2% on RoboCasa Panda, exceeding the published results for $π_{0.5}$ by 1.45 and 6.1 percentage points, respectively. The largest gain across the four LIBERO suites occurs on LIBERO-10, where our policy achieves 95.8% success on long-horizon tasks compared with 92.4% for $π_{0.5}$. Pretrained model weights are available at https://huggingface.co/alexanta/longcheervla-1-base.

## 31. FlashMimic: Fast and Precise General Humanoid Motion Tracking with Model-Free RL

**Topics:** Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Zhanxiang Cao, Simiao Wang, Mingrui Yu, Jiaxi Huang, Liangyu Qin, Xiaofan Li, Tianyue Zhan, Haoyang Li et al.<br/>
**Submitted:** 2026-12-28 20:40 UTC<br/>
**arXiv:** [2612.45543](https://arxiv.org/abs/2612.45543)

Generalist humanoid whole-body tracking seeks one onboard controller for hundred-thousand-clip motion libraries. Differentiable world-model reinforcement learning (MBRL) has compressed such training from week-long GPU clusters to a single GPU, but learned dynamics surrogates trade fidelity for speed: prediction errors can compound into closed-loop global drift, and discontinuous contacts, strong domain randomization, non-flat terrain, and new morphologies strain surrogate accuracy. We ask whether off-policy model-free RL (MFRL), trained directly inside rigid-body physics, can reach the same single-GPU regime. We present FlashMimic, an algorithm-system co-design that pairs a batch-independent residual policy and per-channel distributional value decomposition with single-process dual-stream CUDA graphs and host-pinned zero-copy motion storage. Trained for 1.5 h on one H200 GPU, FlashMimic completes 99.97% of a 129k-clip library fall-free with sub-centimeter local error and 58.9% lower mean root drift than the equal-budget PartyMimic world model; it generalizes to 52 held-out actors (94.13% strict), training-excluded LAFAN1 (62.45% strict), and unseen MotionDecode-228 with the lowest root drift among compared methods. World models retain higher survival on supine floor recovery, while in controlled same-engine experiments our MFRL agent tracked more accurately than our own world-model implementation on flat ground, sharp-edge terrain, multi-contact recovery, and unobservable disturbances. The same framework trains unsharded on consumer GPUs, extends to elevation-aware terrain and a second humanoid morphology, and a hardware-randomized variant runs on a physical Unitree G1 without real-world fine-tuning.

## 32. WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations

**Topics:** Motion Planning & Control<br/>
**Authors:** Suhwan Choi, Jaeyoon Jung, Seonghu Jeon, Woojin Cheong, MinSeo Kim, Tongmin Kim, Jin Hyeon Kim, Junsu Kim et al.<br/>
**Submitted:** 2026-12-29 18:51 UTC<br/>
**arXiv:** [2612.47164](https://arxiv.org/abs/2612.47164)

Frontier vision-language models (VLMs) can control robots through their native text interface even on tasks that require memory and reasoning. On RoboMME, zero-shot success reaches 92.1% for GPT-6 Astra but only 2.6-18.5% for the three open-weight robot control VLMs we evaluate. We introduce WoRV-0, a compact 9B VLM trained in simulation to remember, reason and act. It remembers evidence that is no longer visible, infers rules from the outcomes of its actions and controls the robot through Adaptive Keypose, a text-based action representation that specifies how to move and when to request feedback. Our data engine provides supervision for all three abilities by recording what an expert observes, remembers and decides throughout each demonstration. After just 401 H200 GPU-hours of supervised robot training on 26K simulated demonstrations, a single checkpoint achieves 93.1% success on RoboMME, scores 33.8 on the Mind2Act World Clean validation split and reaches 71.5% success on LIBERO-PRO. WoRV-0 uses about 1/82 of the robot training GPU-hours and 1/84 of the model time per LIBERO-PRO episode reported for PEAR. Our model weights, code, and data are available at https://worv-ai.github.io/worv-0

## 33. Aligned by Default, Divergent on Request:Human LLM Judgments of Social Touch for Embodied AI

**Topics:** Learning & Embodied AI<br/>
**Authors:** Hiroki Ishizuka, Chiaki Ishiguro<br/>
**Submitted:** 2026-12-29 16:15 UTC<br/>
**arXiv:** [2612.46877](https://arxiv.org/abs/2612.46877)

Embodied AI agents must decide when and how to touch people. An explicit request for touch expresses a person's preference but does not make every form of touch appropriate. We investigated whether large language models (LLMs) adjust their social touch judgments in response to such requests in the same way humans do. We compared judgments from 400 Japanese-speaking adults and eight LLMs across 40 scenarios varying in interpersonal relationship, emotional state, and interaction setting. Eight candidate agent behaviors, including a non-contact response, were evaluated with and without an explicit touch request. Without requests, LLM appropriateness ratings correlated strongly with human ratings (r = .84-.92). However, requests increased appropriateness ratings more for all eight LLMs than for humans, with a mean discrepancy of 0.78 points on a seven-point scale (1.06 for the seven contact behaviors). Discrepancies were largest for affectionate, supportive, and static touch and varied across emotional and relational contexts. Thus, strong correlations with human judgments do not guarantee human-like responses to expressed preferences. Evaluations of LLM-driven embodied agents should examine how they integrate explicit requests with social and emotional context.

## 34. OmniTree: Overcoming Cross-Motion Optimization Conflicts in Humanoid Motion Tracking via Conflict-Driven Expert Tree

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Ziming Wang, Wei Sui, Chuanchen Luo, Yuxi Liu, Lijun Han, Shixiang Tang, Yonghao He, Muyi Sun et al.<br/>
**Submitted:** 2026-12-29 14:05 UTC<br/>
**arXiv:** [2612.46645](https://arxiv.org/abs/2612.46645)

General-purpose humanoid robots require motion-tracking policies capable of executing a broad repertoire of whole-body behaviors. However, jointly training a single policy on heterogeneous motions often leads to compromise solutions, where compatible motions are learned effectively while motions with conflicting optimization demands remain underfit. We identify this failure mode as cross-motion optimization conflict and propose OmniTree, a teacher-student framework that resolves such conflicts through a conflict-driven expert tree. In the teacher phase, OmniTree employs a conflict probe to estimate cross-motion optimization conflicts and recursively grows an expert tree that partitions conflicting motions into optimization-compatible branches. In the student phase, a root-to-leaf curriculum progressively transfers expert knowledge into a single deployable policy. We validate OmniTree on the Unitree G1 humanoid through simulation on more than 20,000 general and challenging motion clips. Experimental results show that our tree-structured teacher achieves near-complete coverage of the training motion repertoire, while our unified student substantially surpasses strong baselines in success rate and tracking fidelity for both seen and unseen challenging motions. We further demonstrate real-world deployment of the unified policy, showcasing its ability to track diverse challenging whole-body motions beyond simulation.

## 35. OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving

**Topics:** Navigation & Autonomy<br/>
**Authors:** Bohan Li, Hongsi Liu, Shu Han, Baorui Peng, Hu Zhu, Chao Ma, Xin Jin, Hao Zhao et al.<br/>
**Submitted:** 2026-12-29 12:51 UTC<br/>
**arXiv:** [2612.46525](https://arxiv.org/abs/2612.46525)

Driving world models typically generate video along a single ego trajectory, coupling scene evolution to the observer's viewpoint. We present OmniNWM-fast, a real-time interactive 4D driving world model that unifies action-controlled causal generation, online 4D scene reconstruction, and lightweight 3D sensor prediction. Building on OmniNWM's joint multimodal latent space and canonical Plucker ray maps, we distill a 50-step bidirectional generator into a few-step causal model with a rolling key-value cache. Staged distillation limits long-horizon drift across modalities. To sharpen RGB images while preserving metric depth and semantic alignment, we introduce geometry-protected Frechet distance calibration with frozen ConvNeXt features and asymmetric gradient projection. Each decoded frame updates a four-layer 4D Gaussian scene without per-scene optimization. Decoupling scene time from viewing pose enables continuous off-trajectory navigation and frozen-time inspection. A single-pass refiner uses past observations to fill disocclusions in real time. A joint sensor head uses a shared encoder and ego-motion-aligned history to predict 3D semantic occupancy and LiDAR returns. On nuScenes, map-free OmniNWM-fast streams RGB at 19.2 FPS with four steps and 31.5 FPS with two steps on eight H100 GPUs. It reduces long-horizon rollout FVD by 70.3% relative to HD-map-conditioned OmniDreams. Compared with OmniDreams paired with monocular depth and semantic predictors, it achieves 1.78 times the front-frustum occupancy IoU and twice the front LiDAR range recall. On a single GPU, OmniNWM-fast renders refined views at 29 Hz and predicts joint sensor outputs at 90.6 Hz. It also transfers zero-shot to unseen nuPlan camera rigs.

## 36. Game-Guided Distributional Reinforcement Learning With Asymmetric Speed Capping for Vehicle-Pedestrian Interaction

**Topics:** Learning & Embodied AI<br/>
**Authors:** Dongang Liu, Zhidong Wang, Dachuan Li, Chen Lv, Jing Na, Chuan Hu<br/>
**Submitted:** 2026-12-29 09:47 UTC<br/>
**arXiv:** [2612.46303](https://arxiv.org/abs/2612.46303)

Autonomous vehicles at unsignalized pedestrian crossings must select a speed before pedestrian intent is clear. Passing first and yielding can both be safe, whereas intermediate speeds may cause conflict. In safe reinforcement learning, model-based action masking can prune feasible speeds under model mismatch, while persistent training filters censor blocked-proposal outcomes from replay and limit lower-tail critic learning. We propose a prior-guided quantile-regression soft actor-critic controller using asymmetric speed capping, lifting a downward-only scalar cap after capped exploration and restoring it at deployment. One belief-conditioned bounded-rationality game over decoupled rollouts jointly yields this interpolated cap and a fine-grid soft prior. Twin quantile critics learn exposed return distributions while stored priors anchor a categorical actor ranking speeds by conditional value-at-risk. Analysis proves fixed-policy contraction, bounds single-backup lower-tail optimism in quantile-averaged soft evaluation, and splits excess model risk into cap interpolation and below-cap ranking terms. Across six CARLA suites, the controller clears all unobstructed crossings in the main evaluation and achieves the lowest pooled failure rate (2.07%) and highest utility among the compared learned controllers at about 24 ms per decision on nominal scenes. Under one shared cap, it significantly outperforms discrete soft actor-critic and safe reinforcement learning baselines in utility and fails significantly less often than discrete soft actor-critic, while matching online game planners in collisions and utility with fewer timeouts than the fine planner.

## 37. Do Humanoid Motion Trackers Execute the Flights They Are Asked For? A Flight-Event Audit

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Zihao Lian, Junjie Qiao, Chenxu Zhao, Xueguan Song, Ziyun Kan<br/>
**Submitted:** 2026-12-29 08:31 UTC<br/>
**arXiv:** [2612.46197](https://arxiv.org/abs/2612.46197)

A humanoid can complete a jump without falling yet land before its reference. Early landing can decide whether a robot clears a gap or reaches a target. We score takeoff, touchdown, airtime, and landing support for flights in the BONES-SEED G1 library. Many references are inconsistent with gravity: their center-of-mass trajectories accelerate downward at a median 0.83 g, so they ask for more airtime than their own takeoff speed allows. On 7,784 such flights, five tracking deployments complete 14% to 35% against reference timing and 33% to 54% against ballistic timing, and the two leading deployments swap order. Much of the launch-speed shortfall lies in the references. When we retime 336 references to their ballistic duration, the executed flights stay close to the originals: against the same ballistic target, completion changes by at most 3 percentage points wherever both runs can be judged. The gain comes mainly from correcting the target, not from new behavior. On a physical G1, median visible airtime stays below the ballistic duration in every tested condition. Benchmarks for dynamic motions should check references against ballistic timing before comparing trackers.

## 38. On Relational Contact Grounding for Visual Robotic Manipulation from Play

**Topics:** Manipulation & Grasping<br/>
**Authors:** Adam T. Müller, Nicolaj C. Stache, Robby T. Tan<br/>
**Submitted:** 2026-12-29 07:59 UTC<br/>
**arXiv:** [2612.46151](https://arxiv.org/abs/2612.46151)

Generative models for robotic manipulation trained on unstructured play still struggle to execute precise physical interactions involving multiple objects. Prior work improves trajectory generation by scaling neural architectures, tuning chunk execution, or extracting robot waypoints, yet rarely isolates which modeling choice drives multi-stage success. In this paper, our main goal is to investigate the extent to which different factors affect manipulation performance. For this purpose, we develop a controlled experimental framework that extracts 3D contact locations from passive play using forward kinematics, learns to predict these locations from monocular images, and can explicitly constrain generated trajectories to the predicted contacts. Our experiments reveal that the advantage of expressive generative models over substantially simpler trajectory predictors diminishes when both start and end contact locations are explicitly constrained. On OGBench Cube rearrangement, combining contact grounding with explicit object ordering achieves 84.0% to 88.0% post-robot-withdrawal success, more than doubling matched flat and neural waypoint baselines (38.0% to 40.7%). On articulated OGBench Scene evaluations, the same interface reaches 75.3% to 84.0% success given oracle anchors, yaw, and order (0.0% for rigid templates). Our audits further expose hovering-without-release failures in flat policies, noise resilience from proprioceptive tracking, and limits in camera-shift sensitivity and three-cube stacking. These findings suggest that future generative models should embed contact geometry structurally, rather than only as auxiliary features, to improve precision while retaining generality.

## 39. SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving

**Topics:** Navigation & Autonomy<br/>
**Authors:** Xiaoyu Li, Jiajia Fu, Xian Wu, Jianyun Xu, Chunyong Hu, Ruihang Li, Zhiqiang Jiang, Sheng Yang et al.<br/>
**Submitted:** 2026-12-29 07:35 UTC<br/>
**arXiv:** [2612.46121](https://arxiv.org/abs/2612.46121)

Temporal modeling is fundamental to end-to-end autonomous driving (E2EAD), enabling the reuse of historical context for consistent planning. Existing methods typically incorporate temporal context through bird's-eye-view (BEV) features or task-specific instance queries. In this paper, we present SimpleAD, a scene-centric and perception-free E2EAD framework that integrates latent scene prediction into a temporal driving policy. SimpleAD encodes the environment into sparse scene tokens with global context, from which a lightweight planning decoder directly predicts future waypoints. This compact design dispenses with explicit perception supervision, reducing annotation costs and inference latency while mitigating cascaded perception errors. For temporal modeling, SimpleAD formulates scene propagation as a predict-update estimation process. An action-conditioned transformer-based scene predictor serves as a latent world model, producing task-relevant priors that directly inform planning at subsequent time steps. A cross-attention temporal encoder then updates these priors with current observations, yielding posterior scene representations for planning and further propagation. Trained solely with camera inputs and expert trajectory supervision, SimpleAD achieves 86.7 PDMS at 86.2 FPS on the large-scale NAVSIM benchmark with a ResNet-34 backbone, demonstrating a favorable balance between planning accuracy and computational efficiency. With a stronger self-supervised backbone, SimpleAD achieves state-of-the-art performance among perception-free methods, outperforming many perception-supervised approaches. On the photorealistic closed-loop benchmark, SimpleAD also matches or surpasses current leading baselines.

## 40. Tail-aware canopy height mapping reveals slope-dependent underestimation of National Forest Inventory tree heights in broadleaf forests

**Topics:** Perception & SLAM<br/>
**Authors:** Tackang Yang, Youngryel Ryu, Philippe Ciais, Changhyun Choi, Ibrahim Fayad, Yang Su, Yunsoo Nam, Hee Han et al.<br/>
**Submitted:** 2026-12-29 07:15 UTC<br/>
**arXiv:** [2612.46095](https://arxiv.org/abs/2612.46095)

National-scale evaluation of the accuracy of field-measured National Forest Inventory (NFI) tree heights remains limited. Deep learning-based canopy height maps (CHMs) can provide an independent reference for evaluating NFI accuracy, but predictions become unreliable in the tails of the height distribution, where training samples are sparse. We developed the Residual-corrected Adaptive Regression Ensemble (RARE) and applied it to a U-Net for canopy height mapping across the Republic of Korea, using Google Satellite Embedding as input and Global Ecosystem Dynamics Investigation (GEDI) data as the target. RARE uses inter-model disagreement as a proxy for data sparsity to adaptively reweight ensemble members and apply residual correction in sparsely sampled regions. In the GEDI-based evaluation, U-Net predictions without RARE began to saturate above 30 m. RARE reduced saturation and lowered balanced mean absolute error (bMAE) from 5.46 to 5.22 m, while MAE increased from 3.43 to 3.49 m and $R^2$ decreased from 0.72 to 0.70. When evaluated against independent airborne laser scanning (ALS) data, our GEDI-based CHM with RARE achieved a bMAE of 8.84 m, MAE of 3.34 m and $R^2$ of 0.37. Its bMAE was substantially lower than that of existing global CHMs (11.77-16.46 m) and our GEDI-based CHM without RARE (10.68 m). Nationwide, CHM values exceeded NFI height measurements by an increasing margin as slope increased. Using independent ALS data to determine the source of this discrepancy, we found that NFI heights were underestimated in broadleaf forests on slopes steeper than 15 degrees, with underestimation increasing with slope. These forests account for 39.9% of the forest area in the Republic of Korea, so NFI bias is likely to affect downstream applications such as the National Greenhouse Gas Inventory.

## 41. Landsat-LeJEPA: Temporal Generalization for Historical Land Cover Mapping with Contemporary Reference Data

**Topics:** Perception & SLAM<br/>
**Authors:** Tackang Yang, Youngryel Ryu, Sungchan Jeong, Changhyun Choi, Wonseok Choi, Jooseo Lee, Seongwoo Jo, Ryoungseob Kwon<br/>
**Submitted:** 2026-12-29 07:02 UTC<br/>
**arXiv:** [2612.46077](https://arxiv.org/abs/2612.46077)

If models trained on contemporary data can be applied to the past, four decades of Landsat imagery could enable mapping of variables lacking historical reference data. However, differences in Landsat sensors and acquisition conditions can alter surface reflectance even when the land surface remains unchanged, limiting the temporal generalization of mapping models. We introduce Landsat-LeJEPA, a model that uses self-supervised pretraining to transform Landsat surface reflectance into temporally consistent pixel-level features, termed representations. We generated 128-dimensional annual representation maps at 30 m resolution across the Korean Peninsula for 1984-2023. We evaluated temporal generalization using the Republic of Korea's national reference maps of seven land cover classes for 1989, 1999, 2010, and 2019. We trained classifiers on the 2019 reference data and applied them without retraining to the three earlier years. We compared three inputs independently derived from Landsat surface reflectance for land cover classification: Landsat-LeJEPA representations, features obtained by fitting time series with the COntinuous Monitoring of Land Disturbance (COLD) algorithm, and time-series spectral metrics summarizing surface reflectance observations within a year. Over the longest transfer interval (2019 to 1989), Landsat-LeJEPA representations yielded nearly identical macro-averaged F1 (macro-F1) scores for classifiers trained in 1989 and 2019 (60.2% versus 59.4%). Landsat-LeJEPA substantially outperformed both conventional inputs after transfer, as macro-F1 fell from 64.2% to 49.7% with COLD features and from 62.2% to 36.9% with time-series spectral metrics. By providing temporally consistent inputs across four decades of the Landsat archive, Landsat-LeJEPA enabled a land cover classifier trained on contemporary reference data to generalize across three Landsat sensor generations.

## 42. Reflection-Conditioned Teacher-Student Test-Time Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Jianghao Wu, Weiqiang Wang, Daniel F. Schmidt, Jianfei Cai, Yasmeen George<br/>
**Submitted:** 2026-12-29 06:47 UTC<br/>
**arXiv:** [2612.46050](https://arxiv.org/abs/2612.46050)

Test-time reinforcement learning aims to adapt large language models on unlabeled queries using only self-generated reasoning trajectories. This setting is attractive when ground-truth labels, executable verifiers, or trusted reward models are unavailable, but it also makes the learning signal fragile. Existing self-consistency-based objectives often use the same query-only rollouts both to define pseudo-rewards and to receive updates, which can turn unreliable agreement into overconfident supervision. Moreover, standard policy-gradient objectives apply a trajectory-level advantage to all tokens, despite the fact that only a subset of tokens is likely to determine the final answer. We propose RCTS, a reflection-conditioned teacher-student framework for label-free test-time reasoning adaptation. RCTS uses a single policy snapshot in two contextual roles: query-only student rollouts reveal the model's initial behavior, while reflection-conditioned teacher rollouts provide a structured reference. From the teacher rollouts, RCTS constructs a teacher-weighted answer distribution that assigns soft consistency scores to student trajectories. It further introduces Cross-Group Token Divergence to select student tokens that most differ from the reflection-conditioned teacher distribution. The final update applies mask-selective GRPO only to selected query-only student tokens, regularized by a KL anchor to the base policy. Experiments across mathematical reasoning and knowledge-intensive QA show that RCTS consistently improves the frozen models and is competitive with representative label-free test-time adaptation baselines.

## 43. Idle-Frame Removal Can Erase Gripper Events: A Data-Export Pitfall in Vision-Language-Action Fine-Tuning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xinlei Li, Jing Du, Xian Li<br/>
**Submitted:** 2026-12-29 06:19 UTC<br/>
**arXiv:** [2612.46019](https://arxiv.org/abs/2612.46019)

Fine-tuning vision-language-action (VLA) policies on teleoperated demonstrations usually starts by removing idle frames, where the arm barely moves. We show that this step can delete what a policy needs to learn when to close or open the gripper. Operators stop the arm before a gripper event, so a pause rule cuts the demonstration right at the event, even when, as in our exporter, it protects the second after each gripper change. In our stacking and pouring exports, 49% and 29% of gripper events began within three rows of a cut or were dropped, against 5.6% and 3.1% after re-exporting without pause removal. $π_{0.5}$ models fine-tuned on the trimmed exports predicted far fewer of the affected events in open-loop replay (pouring closes 45% vs. 97%; stacking releases 53% vs. 95%). In a pilot on a UR12e arm, the trimmed pouring model never lifted the can (0/5; re-exported 5/10), and the trimmed stacking model released the block over the target in 1/5 trials (re-exported 4/5), holding it for 46 s or more. We give an audit that runs on the exported data before training, and a protected-window rule, not yet tested in training, that keeps 1 s on each side of each gripper event while still removing 76-90% of the pause time.

## 44. Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation

**Topics:** Perception & SLAM, Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Yuqi Hu, Tao Wang, Kejun Ren, Li Wang, Lianming Xu, Lei Jin<br/>
**Submitted:** 2026-12-29 06:17 UTC<br/>
**arXiv:** [2612.46016](https://arxiv.org/abs/2612.46016)

Most vision-language-action (VLA) models for aerial navigation are trained by behavioral cloning. At each decision step, these methods supervise the model only on the action the expert executed, making limited use of the local navigation intent implicit in the expert's subsequent trajectory and the scene geometry captured by synchronized observations. We propose Patch2Fly, a framework for dense action supervision. Using camera geometry, we map each image patch in the front and downward views to a patch action consisting of a fixed-length 3D displacement and the corresponding yaw rotation. This mapping establishes a one-to-one correspondence between visual tokens and candidate flight actions. During training, we construct a Progress Map from a lookahead point on the expert trajectory and a Clearance Map from synchronized depth observations. Together, these maps supervise both task progress and collision risk for every candidate action in the field of view. At inference, the model takes only the two RGB views and a language instruction and predicts both maps and the probability of arrival in parallel in a single forward pass. A controller then makes closed-loop decisions subject to field-of-view and clearance constraints. On the Seen, Unseen Object, and Unseen Map splits of UAV-Need-Help, Patch2Fly achieves closed-loop navigation success rates of 77.79%, 74.88%, and 59.29%, respectively, with the last rising to 66.18% after clearance scale calibration. Patch2Fly achieves the highest success rates among the imitation learning methods trained solely on offline expert demonstrations.

## 45. Steering Embeddings, Tilting Tokens: Reinforcement Learning for Continuous Diffusion Language Models

**Topics:** Learning & Embodied AI<br/>
**Authors:** Zhaoyu Zhu, Chumeng Liang, Hangke Sui, Jiaxuan You, Ge Liu<br/>
**Submitted:** 2026-12-29 04:44 UTC<br/>
**arXiv:** [2612.45930](https://arxiv.org/abs/2612.45930)

Continuous diffusion language models (CDLMs) now rival discrete diffusion and have scaled to billions of parameters, yet reinforcement learning (RL) post-training remains largely unexplored. We introduce reward-weighted denoising for CDLMs, a forward-process RL method that trains the denoiser directly on freshly corrupted rollouts weighted by group-relative rewards. It works with any sampler and requires only completed responses, avoiding critics, stored trajectories, backpropagation through sampling, and intractable sequence likelihoods. Because many CDLMs decode text from token probabilities while driving denoising with their mean embedding, the same reward can train either output: token logits via cross-entropy or mean embeddings via squared error. We show that both weighted losses share the same optimal denoising field under nonnegative weights while inducing distinct local geometries. Squared error can attenuate logit gradients when competing tokens have nearby embeddings, whereas cross-entropy gradients depend only on token probabilities. We further derive Logit NFT and Embedding NFT by extending DiffusionNFT to both outputs. On Sigma-3B, all four objectives raise GSM8K accuracy from 84.1% to 90-91% and HumanEval pass@1 from 55.7% to 69-74%. At 8 guided steps per block, they surpass the 64-step base model on GSM8K, KodCode, HumanEval, and HumanEval+. Under default normalization, training token logits outperforms training mean embeddings on code transfer and in few-step unguided sampling. Equidistant targets and self-normalization each largely close the code-transfer gap.

## 46. PRISM: Precision Recovery through Importance and Sensitivity Mapping in Quantized DINOv3 Vision Models

**Topics:** Perception & SLAM<br/>
**Authors:** Nathanael Ren, Mathew Chu, Darren Li, Hemasai Suhas Kurapati<br/>
**Submitted:** 2026-12-28 22:57 UTC<br/>
**arXiv:** [2612.45643](https://arxiv.org/abs/2612.45643)

Symmetric per-channel INT4 quantization of DINOv3 vision backbones reduces ImageNet accuracy in our simulations. In an attempt to restore accuracy, we selectively restore weights to higher precision. We compare selection metrics plus a random baseline across weight, channel, attention-head, block, and layer restoration granularities on ViT-B/16 and ConvNeXt-B. Gradient weighting recovers 88.0-90.6% of the FP32-INT4 gap at a 5% per-weight budget on ImageNet-1k. On ImageNet-100, salient-region calibration improved some low-budget ViT channel results over standard activation weighting, with inconsistent gains over random regions. In native NVFP4 benchmarks on an RTX 5080 Laptop GPU, gradient-weighted channel restoration at 5% on ViT and 2% on ConvNeXt brought both models within 0.14 percentage points of dense BF16 accuracy. The ViT configuration used 68% less resident GPU model memory and achieved 32% higher batch-32 throughput under CUDA graphs, with higher batch-1 latency. On the RTX 3080, full W8A8 achieves higher accuracy and uses less resident storage than the tested W4A8 channel-restoration settings.

## 47. Regime-Aware Forecasting with Adaptive Conformal Prediction and Switch-Localization Uncertainty

**Topics:** Perception & SLAM<br/>
**Authors:** Echo Diyun Lu, Charles Findling, Marianne Clausel, Alessandro Leite, Wei Gong, Pierric Kersaudy<br/>
**Submitted:** 2026-12-28 22:33 UTC<br/>
**arXiv:** [2612.45630](https://arxiv.org/abs/2612.45630)

Time series with regime switches pose a coupled inference problem: abrupt changes degrade forecasting performance, destabilize predictive uncertainty, and make regime boundaries uncertain. We introduce a unified regime-aware framework addressing forecasting, latent regime discovery, predictive uncertainty quantification, and switch-localization uncertainty. The framework uses a deep switching state-space model (DS$^3$M) as its forecasting backbone, whose discrete latent states jointly support nonlinear prediction and regime identification without a separate change-point detector. Its forecasts are combined with Aggregated Adaptive Conformal Inference (AgACI), which adapts to changes in the residual distribution while aggregating multiple adaptation rates to avoid manual tuning. To quantify uncertainty in regime boundaries, we introduce a switch-localization uncertainty layer that constructs candidate sets using Bayesian, conformal, bootstrap, and block-permutation procedures. We evaluate the framework on six datasets and through controlled synthetic experiments covering forecasting accuracy, regime recovery, predictive-interval calibration, and switch localization. DS$^3$M provides competitive forecasts and interpretable latent regime structure, while AgACI yields narrow intervals among well-calibrated methods without manual rate selection. The localization procedures reveal when regime boundaries are precisely identified and when heterogeneous changes lead to substantial localization uncertainty. These results highlight the importance of jointly assessing predictive and switch-localization uncertainty in nonlinear regime-switching time series.

## 48. Hough Regions for Joining Instance Localization and Segmentation

**Topics:** Perception & SLAM<br/>
**Authors:** Hayko Riemenschneider, Sabine Sternig, Michael Donoser, Peter M. Roth, Horst Bischof<br/>
**Submitted:** 2026-12-28 22:17 UTC<br/>
**arXiv:** [2612.45615](https://arxiv.org/abs/2612.45615)

Object detection and segmentation are two challenging tasks in computer vision, which are usually considered as independent steps. In this paper, we propose a framework which jointly optimizes for both tasks and implicitly provides detection hypotheses and corresponding segmentations. Our novel approach is attachable to any of the available generalized Hough voting methods. We introduce Hough Regions by formulating the problem of Hough space analysis as Bayesian labeling of a random field. This exploits provided classifier responses, object center votes and low-level cues like color consistency, which are combined into a global energy term. We further propose a greedy approach to solve this energy minimization problem providing a pixel-wise assignment to background or to a specific category instance. This way we bypass the parameter sensitive non-maximum suppression that is required in related methods. The experimental evaluation demonstrates that state-of-the-art detection and segmentation results are achieved and that our method is inherently able to handle overlapping instances and an increased range of articulations, aspect ratios and scales.

## 49. Agentic Interactive Real-to-Sim for Robotic Manipulation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jiaxin Yang, Zofie Christian, Pranay Thangeda, Wanxin Jin, Yifan Zhu<br/>
**Submitted:** 2026-12-28 21:17 UTC<br/>
**arXiv:** [2612.45572](https://arxiv.org/abs/2612.45572)

Images and video alone often fail to provide enough information to be able to faithfully recover a scene in its entirety, as occlusions hide geometry, and physical parameters such as mass and friction cannot be identified without interaction. Traditional active-perception methods select informative actions by maximizing expected information gain, which is intractable for the high-dimensional parameters of a full simulation. In this work, we examine whether frontier AI agents, drawing on common-sense knowledge and 3D understanding, can instead plan and execute their own information-gathering interactions by controlling a robot manipulator and building a faithful simulated twin of the scene. We evaluate agents on both a dynamic sim-to-sim benchmark, Sim2SimBench, which generates fresh source worlds with hidden ground truth, and real-to-sim experiments on physical tabletop scenes using the same API. The scenes are created with intentional challenges to test the capabilities of frontier agents, with visual occlusions, complex textures and lighting, and diverse objects and physical parameters. Preliminary results suggest that while agents can substantially improve their estimates of geometry, mass, and appearance through interactions, they still struggle with friction, contact forces, and predicting motion under unseen actions.

## 50. Co-Regulated Hierarchical Reinforcement Learning for Uncrewed Aircraft System Swarms

**Topics:** Learning & Embodied AI<br/>
**Authors:** Grant Phillips, Jemin George, Justin Bradley<br/>
**Submitted:** 2026-12-28 20:05 UTC<br/>
**arXiv:** [2612.45502](https://arxiv.org/abs/2612.45502)

Deploying decentralized control strategies for outdoor multi-agent Uncrewed Aircraft Systems (UASs) is challenging due to timing variations, packet loss, and computing resource limitations. In this work we address robustness to these conditions through a novel co-regulated control strategy that varies the periodicity of control inputs and communication with other agents. Co-regulation is applied to a decentralized hierarchical controller consisting of a global component governing inter-group coordination to multiple targets while a local component governs intra-group coordination of the agents as they progress to the target of interest. The control gains are "gain scheduled" according to current conditions while a cyber controller schedules the control and communication tasks for execution based on swarm performance. The control gains are found via reinforcement learning and the entire algorithm is deployed on a swarm consisting of 7 custom agents. Our results show the impact of rethinking swarming algorithms with computation and communication resource limitations in mind and indicate we can provide exceptional swarm control utilizing fewer resources while also improving the quality of service for an onboard, anytime collision avoidance algorithm.

## 51. Event-based Optical Flow Using Spatio-temporal Registration

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Zhichao Li, Arren Glover, Lorenzo Natale, Chiara Bartolozzi<br/>
**Submitted:** 2026-12-29 08:31 UTC<br/>
**arXiv:** [2612.46195](https://arxiv.org/abs/2612.46195)

Optical flow forms a fundamental information for various motion related vision problems: e.g. SLAM, visual odometry, and object motion estimation. Event cameras are ideal vision sensors for on-line, dynamic tasks that require optical flow estimation, as they have high temporal resolution, high dynamic range and low latency. However, efficiently decoding optical flow from events for high frequency operation while maintaining accuracy is still an open problem. Batch-based optical flow algorithms (CNN or contrast maximisation) accumulate event data over a short period of time and achieve state-of-the-art performance in terms of accuracy, but at the cost of algorithm latency and lower update rates (on par with traditional cameras). In contrast, event-by-event algorithms only compute flow vectors in small, local regions, achieving a lower latency, but losing accuracy when global information is ignored. In this paper, we introduce a spatio-temporal registration framework to increase accuracy of current state-of-the-art event-by-event flow estimation, while also introducing a twofold algorithm acceleration approach and a real-time implementation strategy to mitigate the impact of computation scaling with event rate. We evaluate our event-by-event optical flow algorithm on MVSEC, achieving state-of-the-art results for event-by-event algorithms, and performance comparable to batch-based methods. Our method is also computationally efficient, enabling processing of the higher resolution DSEC dataset, and is the only event-by-event algorithm tested to run completely in real-time. Furthermore, we demonstrate its effectiveness and efficiency through qualitative evaluations on the ECD and the high-resolution M3ED datasets. Finally, we introduce a moving object dataset, which is outside the autonomous driving domain, to evaluate the general applicability of the proposed optical flow algorithm.

## 52. PreciseGen: Enabling Precise Image Generation and Editing in Unified Multimodal Models

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Yawen Luo, Nanxuan Zhao, Ziwen Chen, Difan Liu, Haitian Zheng, Krishna Kumar Singh, Yiran Xu, Tianfan Xue<br/>
**Submitted:** 2026-12-29 18:59 UTC<br/>
**arXiv:** [2612.47191](https://arxiv.org/abs/2612.47191)

Existing unified multimodal models (UMMs) struggle with fine-grained image generation and editing, such as multi-object composition and precise spatial manipulation. This limitation mainly stems from an internal capability disconnect: although the understanding tower exhibits strong visual grounding and planning, UMMs lack an effective mechanism to transfer these priors to the generation tower for precise synthesis. To bridge this gap, we propose PreciseGen, a Plan-and-Execute framework where the understanding tower constructs an explicit object-level plan of bounding box coordinates and captions to guide visual token generation. Since the generation tower struggles to directly interpret and follow textual coordinates, we introduce two coarse-to-fine designs to faithfully execute this plan. First, Region-Aware Routing Attention routes each object caption solely to visual tokens within its planned box during joint attention, enabling token-level localization. Second, since visual tokens are downsampled patches, boundary tokens mix inside and outside pixels, leaving exact box edges ambiguous under token-level routing. Boundary-Aligned RoPE therefore shifts the RoPE position indices of these boundary tokens to the box edges when attending to their corresponding object caption, injecting precise boundary information for sub-token alignment. Notably, both designs require no additional trainable parameters or modules. Furthermore, we construct PreciseGen360K, a high-quality dataset providing bounding boxes and descriptions for individual objects in generation and target objects in editing. Extensive experiments demonstrate that PreciseGen significantly boosts fine-grained visual synthesis in UMMs, paving the way for highly controllable and interactive generation systems. Code and dataset are available on our project page: https://luo0207.github.io/PreciseGen/

## 53. Structural-Content Decoupled Graph Neural Network for Efficient Web Agent World Modeling

**Topics:** Perception & SLAM, Learning & Embodied AI<br/>
**Authors:** Jiayuan Zhang, Zhangcheng Wang, Kaiquan Chen, Juncheng Hu, Zhenji Li, Guotao Liang, Rijie Zeng, Jing Zhang<br/>
**Submitted:** 2026-12-29 14:22 UTC<br/>
**arXiv:** [2612.46670](https://arxiv.org/abs/2612.46670)

A world model-based web agent enhances its action policy by anticipating action-induced webpage state changes. Recent large language model (LLM)-based world models adopt autoregressive generation to forecast webpage variations, incurring heavy per-action latency that limits multi-candidate lookahead during web interaction. We observe that scoring an action often depends more on which Document Object Model (DOM) elements it will change or remove than on the exact content of the modified elements. In this paper, we reformulate web world modeling as node-level DOM mutation prediction. We decouple structure and content prediction using two heads of a single lightweight, action-conditioned graph neural network (GNN). A structural head labels each existing node as kept, modified, or deleted (which elements change), and a parallel, non-autoregressive content head predicts the updated attributes of modified nodes (what they become). Without language model fine-tuning, our GNN achieves a structural F1 of 0.843 on RLVR-World, close to the 0.847 achieved by a generative expert fine-tuned with reinforcement learning. On the same inputs, median latency per action is 16.1 ms for our GNN to locate changes and 2.92 s for the expert to generate edits, a roughly 180-fold difference. In a matched ablation with the same GNN backbone, separating change localization from attribute prediction raises mean full F1 from 0.591 to 0.612. These results show that separating change localization from content prediction enables web agents to efficiently compare multiple candidate actions. We release our code at https://github.com/theignorantt/WebGNN.

## 54. ECoRetarget: Edge-based Coordinated Retargeting via Receding Horizon Optimization

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Xiaozihua Li, Haoze Li, Mingming Zhang, Jun Zhang<br/>
**Submitted:** 2026-12-29 13:56 UTC<br/>
**arXiv:** [2612.46631](https://arxiv.org/abs/2612.46631)

Humanoid retargeting must preserve object and environment interactions while satisfying geometric constraints and coordinating motion. Laplacian averaging may obscure individual edge errors, while frame-wise methods limit temporal coordination. We therefore present Edge-based Coordinated Retargeting (ECoRetarget), which directly penalizes relative displacement errors along interaction edges and jointly optimizes robot configurations over overlapping receding horizons. Elastic feasibility restoration handles infeasible initializations; multiplier-guided adaptive horizon expansion revisits earlier frames as needed. On subsets successfully processed by OmniRetarget, ECoRetarget reduces interaction mesh loss by 32.4% on LaFAN1 and 14.3% on OMOMO. Across 4,421 OMOMO sequences, edge-based matching reduces mean wrist position and orientation errors by 8.7% and 17.7% versus Laplacian matching under matched fixed-window settings. With feasible initialization, all 77 LaFAN1 sequences and 92.24% of OMOMO sequences satisfy evaluated constraints throughout. Unitree G1 experiments demonstrate reference motions for reinforcement-learning-based elevated-box jumping and basketball manipulation.

## 55. Seeing the Unseen: Harnessing the Contextual Potential of SAM3 for Infrared Small Target Detection via Attribute Evidence

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Wen Guo, Fulong Cai, Wuzhou Quan, Mingqiang Wei<br/>
**Submitted:** 2026-12-29 13:00 UTC<br/>
**arXiv:** [2612.46534](https://arxiv.org/abs/2612.46534)

Infrared small target detection remains challenging due to the limited appearance cues of weak and spatially compact targets, making contextual discrimination essential for distinguishing targets from complex backgrounds. Large-scale vision foundation models, such as Segment Anything Model (SAM), offer rich pretrained representations that may capture transferable scene structures and contextual relationships. However, their broad visual perception capabilities do not directly translate into effective infrared small target localization. In this work, we explore how task-specific infrared evidence can harness the contextual potential of frozen SAM3 representations for small target detection. Specifically, we develop three attribute-oriented pathways to model local contrast, background-relative deviation, and scale-dependent responses, providing complementary evidence for target discrimination. Their fused evidence representation modulates the frozen scene context extracted by SAM3, while a progressive coarse-to-fine decoder propagates the modulated context and incorporates infrared features and evidence across resolutions for pixel-level prediction. Experiments on IRSTD-1K and SIRST-UAVB demonstrate that attribute-evidence conditioning enables effective utilization of frozen SAM3 representations and achieves competitive performance on infrared small target segmentation. Code will be released.

## 56. RadarLRP - Part II: Placement of Passive Reflectors with Multi-Objective Particle Swarm Optimization

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Sven Hinderer, Bin Yang<br/>
**Submitted:** 2026-12-29 11:54 UTC<br/>
**arXiv:** [2612.46452](https://arxiv.org/abs/2612.46452)

RadarLRP is an indoor self-localization sys- tem for autonomous mobile robots. A single-channel chirp- sequence radar acts as the sensor, while passive radar re- flectors on the ceiling serve as known position references, denoted local reference points. In Part I of this two-part article, we presented the overall system, discussed the radar processing and localization, and performed experi- ments with both raytracing-simulated and real radar sig- nals. Part II addresses the placement of the local reference points, which affects the robot localization. The unidenti- fiable, passive reflectors cause ambiguity due to similar measurements at different locations. An optimal local ref- erence point placement minimizes the global positioning ambiguity and maximizes the local tracking accuracy for a given number of reflectors. Unfortunately, the ambiguity and local tracking objectives conflict. Further, installation and coverage constrain the reflector placement. Its opti- mization is formulated as a constrained multi-objective op- timization problem with a variable number of reflectors. To solve this problem, we propose a particle swarm optimiza- tion algorithm. It extends an established multi-objective particle swarm optimizer by mutations that add or remove local reference points, a permutation-invariant velocity up- date, and a physics-inspired routine that projects infeasible placements to feasible ones. We test our reflector place- ment in three rooms with simple shapes of varying size and find better placement solutions than brute-force random placement. Using raytracing-simulated radar signals and the localization framework of Part I, we show that optimal reflector placements tend to lead to better localization.

## 57. RadarLRP - Part I: Indoor Positioning with Active Radar Sensing and Passive Reflectors

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Sven Hinderer, Bin Yang<br/>
**Submitted:** 2026-12-29 11:49 UTC<br/>
**arXiv:** [2612.46448](https://arxiv.org/abs/2612.46448)

The growing number of indoor applications for autonomous mobile robots has increased the de- mand for robust, low-cost indoor positioning systems with decimeter to centimeter accuracy. Ultra-wideband technol- ogy is widely used for this purpose, but has high costs for hardware, infrastructure, and deployment. In this two-part article, we present RadarLRP, an indoor positioning sys- tem in which an active, single-channel, low-cost millimeter- wave chirp-sequence radar on the robot senses passive radar retro-reflectors at known positions on the ceiling, which we refer to as local reference points. Since these low-cost passive reflectors have no unique IDs, positioning with RadarLRP is ambiguous. Part II optimizes the reflec- tor placement to reduce the ambiguity and enhance the localization accuracy while keeping the infrastructure cost, i.e., the number of reflectors, low. In Part I, we propose a radar processing chain that detects the reflectors in range- Doppler maps, and a particle filter that resolves the ambi- guity over time and estimates the robot position from the detected reflectors and odometry. We calibrate a raytracing- based baseband simulator with real indoor radar data and use it for controlled localization experiments. Finally, we realize a RadarLRP prototype and measure its real local- ization accuracy in a small laboratory for different radar bandwidths of 1, 2, and 4 GHz, i.e., range resolutions of 15, 7.5, and 3.75 cm. Once the particle filter has resolved the global ambiguity at the beginning of a robot tour, RadarLRP achieves median 2D positioning errors between 1.00 cm at 4 GHz and 3.30 cm at 1 GHz.

## 58. Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation

**Topics:** Perception & SLAM, Learning & Embodied AI<br/>
**Authors:** Peiran Wu, Yunze Liu, Jing Wang, Haonan Ge, Yuchao Gu, Jin Cao, Yunong Liu, Zhuoyang Zhang et al.<br/>
**Submitted:** 2026-12-29 09:52 UTC<br/>
**arXiv:** [2612.46308](https://arxiv.org/abs/2612.46308)

Robot-use agents place a vision-language model (VLM) inside the control loop, where long chains of thought slow each step and reinforcement learning (RL) is expensive. We introduce Robota-PD, a privileged distillation method that reduces both costs within pure RL. A student and a frozen teacher from the same VLM family start from the same state. The teacher holds a privilege, either higher reasoning effort or simulator ground truth, and influences the student only through rewards and advantages. Robota-PD-Fast shortens the reasoning of an existing agent: low-effort success rises from 13.3% to 46.3% on LIBERO and from 17.7% to 29.3% on zero-shot RoboDojo, with 2.5-2.7x fewer thinking tokens per turn. Robota-PD-Lite trains a new agent through an explicit perception harness. From RGB alone, it reaches 72.7% on LIBERO three-suite in 4k+ GPU-hours, compared with 73.6% in 13k+ for the RL-trained agent PEAR. On all four suites, it reaches 71.3% in 6k+, compared with 74.4% in 20k+. It also lowers PEAR's 3D localization error on real images from 3.30 to 2.85 cm and preserves the general capabilities of the base model.

## 59. Deixis: Following Counterfactual Robot Instructions through Two Points

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Zijie Jin, Shuai Zhao, Chaomin Huang, Haoran Tao, Tianchi Xu, Changyue Shi, Yufeng Zhang, Jianguo Qiu<br/>
**Submitted:** 2026-12-29 09:23 UTC<br/>
**arXiv:** [2612.46275](https://arxiv.org/abs/2612.46275)

Vision-language-action models fine-tuned on robot demonstrations often ignore the instruction. Asked to pick up a ramekin where they were trained to move a bowl, they move the bowl. Deixis, named after words like "this" that refer by pointing, passes the instruction to the policy only as two points. A fine-tuned vision-language model, the pointer, reads instruction and image and marks the object to pick and the place to put it. The policy sees the image centred on or masked around these points, under a fixed prompt. On LIBERO-CF Spatial, which changes only the instruction, success rises from 7% to 53% for X-VLA and from 20% to 61% for $π_{0.5}$ over the same policy fine-tuned with the instruction. On VLABench, the first object grasped is more often the instructed one, but only $π_{0.5}$ completes more tasks, and X-VLA loses success on the original instructions. With policy weights fixed, retraining the pointer on negation raises success on negated instructions, with two candidate bowls, from about one to about eight in ten, and retraining it on translated instructions raises success in Chinese and German. Also reading the words changes little on LIBERO-CF Spatial, helps X-VLA with grocery items and hurts $π_{0.5}$ under negation.

## 60. Code-Guided Policy Learning

**Topics:** Manipulation & Grasping, Motion Planning & Control<br/>
**Authors:** Yaoyutong Shen, Di Wu, Dongchen Zheng, Jiahui Chen, Feiran You, Jiayu Chen, Hongyang Du<br/>
**Submitted:** 2026-12-29 09:08 UTC<br/>
**arXiv:** [2612.46251](https://arxiv.org/abs/2612.46251)

Recent advances in coding agents have demonstrated remarkable capabilities in solving complex robotic manipulation tasks by generating and iteratively refining executable programs. However, current methods either rely on agents for direct robot control, incurring high latency and inference costs, or deploy executable programs, whose development requires considerable effort to ensure robustness in real-world environments. A promising solution is to distill the task-solving capabilities of coding agents into neural policies, but existing approaches primarily rely on offline demonstration generation, limiting the effectiveness of the capability transfer. In this work, we introduce Code-Guided Policy Learning (CGPL), a general agent-to-policy learning paradigm that leverages executable programs to guide neural policy learning. We instantiate CGPL by enabling coding agents to construct closed-loop programmatic teachers using privileged simulator states, which provide action supervision for RGB-based policies through on-policy distillation. Beyond initial teacher construction, we introduce Student-Aware Teacher Refinement, allowing coding agents to diagnose student failures and iteratively revise teacher programs to improve student learnability. CGPL achieves average success rates of 98.4% on DexJoCo and 94.4% on EmbodiedSWE with simple CNN--MLP policies of only 3.1--4.5M parameters, outperforming the strongest learning-based baselines by 23.2 and 28.1 percentage points. We further demonstrate zero-shot sim-to-real transfer across three real-world manipulation tasks, where the learned policies exhibit generalization to object placements, failure recovery, and robustness to external perturbations. Project page: https://yutong021.github.io/CGPL

## 61. BAAI REAL: A Unified Evaluation Framework for Physical AI in Real-World Applications

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Dahui Gao, Kewei Shi, Meishan Guo, Lu Liu, Ruonan Wu, Xiangrui Hou, Jiayi Zhou, Chaozhuo Li et al.<br/>
**Submitted:** 2026-12-29 08:51 UTC<br/>
**arXiv:** [2612.46224](https://arxiv.org/abs/2612.46224)

High task success rates alone do not guarantee that Physical AI systems are ready for real-world deployment. Practical applications also demand high-quality task execution, efficiency, cost-effectiveness, safety, stability, and continual learning. We introduce REAL (Real-World Physical AI Evaluation Arena & Leaderboard), a unified framework for diagnosing Physical AI capabilities. REAL organizes 55 capabilities into 14 dimensions across five domains: Foundational Intelligence, Adaptive Learning, Human-Robot Coexistence, Safety and Reliability, and Practical Applicability. It explicitly maps capabilities to tasks and evaluation metrics, revealing strengths and weaknesses that aggregate scores can obscure. REAL supports evaluation of models, robotic systems, and applications in digital, simulated, physically replicated, and real-world environments. We introduce four benchmarks for world models (REAL-WM), embodied reasoning (REAL-ER), manipulation in simulation (REAL-MS), and manipulation on real robots (REAL-MR). We evaluate 59 distinct models, including 18 world models, and find substantial limitations in physical understanding and prediction, temporal reasoning, action execution, and generalization to novel tasks. Most models struggle to consistently satisfy safety constraints under the tested risk conditions. Vision-Language-Action (VLA) models and World Action Models (WAMs) often require substantial computation and prolonged post-training for task adaptation yet remain weak on unseen tasks. Control policies based on multimodal foundation models, exemplified by GPT-6 Astra, demonstrate strong generalization but still fall short of practical deployment requirements in task success rates, cost, efficiency, and safety.

## 62. Accelerating World Action Models at Test Time via Parallel Sampling

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yuanzhe Liu, Dongxing Mao, Weicheng Yu, Gen Li, Jianchong Chen, Jingyuan Zhu, Tianjiao Yu, Yanbang Li et al.<br/>
**Submitted:** 2026-12-29 06:03 UTC<br/>
**arXiv:** [2612.46000](https://arxiv.org/abs/2612.46000)

World Action Models (WAMs) offer a promising approach to robot learning, but iterative sampling incurs substantial inference latency, limiting closed-loop responsiveness. Fast samplers and caching methods reduce the number or cost of model evaluations but typically retain sequential sampling dependencies. We present DASH, a training-free framework that accelerates pretrained WAMs through parallel trajectory refinement with action-aware acceptance. DASH initializes denoising states using joint video-action velocity extrapolation from the last accepted state and refines multiple positions concurrently through Picard iteration, reducing sequential execution depth. Its acceptance criterion uses offline-calibrated sensitivities to estimate how sampling inconsistencies in both modalities contribute to final-action deviation from sequential sampling. It accepts a contiguous prefix whose cumulative estimated contribution satisfies position-dependent budgets, determining how far the sampling window advances. Our approach achieves $1.89$-$2.66\times$ wall-clock speedups on RoboTwin 2.0 and $1.75$-$2.04\times$ on LIBERO-Plus over sequential sampling across multiple WAMs, while maintaining comparable task performance. Evaluation on three real-world manipulation tasks of increasing difficulty demonstrates a favorable performance-latency trade-off.

## 63. 3D Indoor Space Sizing for Drone Flight Planning Using Stereoscopic Imagery

**Topics:** Motion Planning & Control, Navigation & Autonomy<br/>
**Authors:** Tendai Chimuka, Yihan Xu, Ziqian Dong, Roberto Rojas-Cessa<br/>
**Submitted:** 2026-12-29 04:05 UTC<br/>
**arXiv:** [2612.45884](https://arxiv.org/abs/2612.45884)

Indoor uncrewed aerial vehicles (UAVs) require local perception of the surroundings where satellite GPS signal is unavailable. Although LiDAR-based system is a popular alternative, it adds cost, power demand, and payload mass. Therefore, we resort to using stereoscopic images to detect obstacles and retrieve distance measurements from the images to determine hazards and 3D space available for indoor flight. The experimental work is based on two Logitech C615 webcams, separated by 0.25 m, that capture 1280 X 720 image pairs. After calibration and rectification, dense disparity is converted into metric depth and a three-dimensional point cloud. The reconstruction estimates visible dimensions, obstacle locations, opening widths, and flight clearances. Experiments compare these estimates with physical measurements and examine the effects of range, lighting, surface texture, and stereo-matching quality. The study assesses whether consumer cameras can provide useful local spatial information for indoor UAV path planning.

## 64. Can Large Language Models Directly Construct Neural Robot Policies?

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Qian Ye, Xinlin Wang, Jianyu Wang, Zhen Wang, Lu Chen<br/>
**Submitted:** 2026-12-28 22:12 UTC<br/>
**arXiv:** [2612.45610](https://arxiv.org/abs/2612.45610)

Can pretrained large language models (LLMs) use their computational knowledge to directly construct smaller neural policies that independently perform multiple robotic manipulation tasks? We introduce LAW (LLM Authors Weights), a method for constructing neural policies through weight-space programming (WSP). Given task instructions, admissible policy inputs, and access to a development environment, an LLM designs a network architecture and sets its parameters directly or through explicit rules. The LLM iteratively refines both using closed-loop execution traces, without gradient-based policy training. Our analysis examines when a Transformer can represent this mapping and how task information requirements, the value of feedback, and the information a policy retains affect the feasibility of direct construction. We evaluate policies constructed by several LLMs on all 40 LIBERO tasks. On the official LIBERO benchmark, the best artificial neural network (ANN) and spiking neural network (SNN) policies achieve average success rates of 91.60% and 94.25%, respectively. Each policy uses a single set of frozen parameters across all tasks and requires no LLM at inference time. On LIBERO-Plus, although the best policies degrade under changed viewpoints and instructions, they tolerate new object layouts and robot initial states. Selected gradient updates and rollout-based tuning of eight control weights further raise the ANN to 96.15%, whereas training all its control weights on demonstrations lowers success.

## 65. An Interactive Self-driving Laboratory for Robot Component Discovery: Fingertip Design as a Case Study

**Topics:** Manipulation & Grasping<br/>
**Authors:** Johannes Ringwald, Sami Haddadin<br/>
**Submitted:** 2026-12-28 19:47 UTC<br/>
**arXiv:** [2612.45486](https://arxiv.org/abs/2612.45486)

Robot deployment in contact-rich real-world tasks remains constrained by a slow, error-prone, and sim-to-real gap-plagued hardware design process. To address this challenge, we introduce Cooperative Robot Discovery and Synthesis (CRDS) as an interactive expert-centered paradigm for robot and engineering embodiment discovery, combining human expertise with AI design assistance and experiment outcome-based feedback for exogenous physical evolutionary optimization. CRDS extends the self-driving laboratory paradigm from automated scientific experimentation to expert-centered engineering embodiment discovery, merging continuous human creative guidance with computational scalability, while tunneling the sim-to-real gap through task-grounded real-world synthesis and fitness feedback, leveraging the concept of Artificial Physical Evolution (APE). As an instantiation of CRDS, we introduce REACTOR, to our knowledge, the first domain-specific self-driving engineering laboratory that realizes exogenous APE as its operational principle to automate physical synthesis, testing, and evolutionary optimization of robot fingertips for deformable object manipulation, within human-guided APE cycles. Within REACTOR, exogenous APE discovers novel fingertips that enable a robot arm to accurately press unknown spring-loaded buttons with 3 mm travel depth. The resulting designs allow for firm one-arm or bimanual pulling of unknown materials, including strings with up to 50 N and six of the seven tested fabrics with up to 52 N, without observed slipping or material damage. Adopting CRDS points to a shift in how robot design and synthesis can be performed at scale. A complementary modeling analysis suggests a design and synthesis acceleration potential of approximately 150x for a CRDS system with 10 AI design assistants operating at 10x human design speed.

## 66. Bridging Perceptual and Analytic Dynamics via Function Alignment

**Topics:** Perception & SLAM<br/>
**Authors:** Yuxuan Wu, Gus Xia<br/>
**Submitted:** 2026-12-29 18:59 UTC<br/>
**arXiv:** [2612.47187](https://arxiv.org/abs/2612.47187)

Human modeling of complex processes often involves multiple representations that capture different aspects of the same underlying reality. Information available in one representation can help us predict how another will evolve. Many approaches exploit this relationship by mapping the representations into a shared space and predicting their evolution with a single model. Yet the predictive functions best suited to these representations may differ considerably in their structure and inductive biases. We study how to preserve these functions while sharing information across representations. We consider two temporally paired representations of a physical process: high-dimensional perceptual observations and analytic states that capture physical regularities. We learn the perceptual dynamics from data and specify the analytic dynamics through explicit rules. We propose bidirectional function alignment, coupling the two predictors through independently trained adapters. Each adapter allows one predictor to use the other's history to correct errors it would otherwise make in isolation. Given an initial sequence of paired observations and states, the two predictors generate their respective trajectories without further observations. Each prediction then becomes part of the history on which both predictors rely. We analyze when a shared feature space constrains joint prediction and how errors propagate through this feedback loop. Across four settings ranging from controlled simulations to real-world storm nowcasting, the aligned predictors achieve lower mean and final-step errors in both domains than two unified baselines. By disabling each direction in turn, we show that a predictor can benefit from the corrections it supplies. We call for a broader view of multimodal alignment that encompasses both the representations of a process and the functions that predict its evolution.

## 67. MixWorld: Sim-and-Real Co-Training for Robotic World Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Lei Huang, Abhay Deshpande, Samuel M. Batema, Edison Zhu, Muhammad Zubair Irshad, Sergey Zakharov, Zhengbo Zou, Dhruv Shah<br/>
**Submitted:** 2026-12-29 18:15 UTC<br/>
**arXiv:** [2612.47093](https://arxiv.org/abs/2612.47093)

Action-conditioned world models require training data spanning diverse interactions and camera viewpoints to generalize reliably, yet collecting such data at scale in the real world is challenging. Physics simulators offer a scalable alternative that can generate off-nominal interactions, such as retries and inter-object contacts, across diverse camera viewpoints. In this paper, we investigate whether large-scale simulation data can complement limited real-world data for training robotic world models. We present MixWorld, a family of world models jointly trained on real-world and simulated robot trajectories, where real-world data ground predictions in the deployment domain while simulation data expand coverage of off-nominal interactions and camera viewpoints. Across three real-world datasets, MixWorld improves video prediction quality, achieves higher overall WorldArena scores, and receives higher human preference scores than Ctrl-World. The most pronounced gains in human preference occur on the evaluation set featuring missed grasps, inter-object contacts, and randomized camera viewpoints. Compared with the base world model, MixWorld increases Spearman correlation in policy evaluation from 0.196 to 0.475 and increases average success rates under Best-of-N test-time search by 16.7 percentage points across four tasks.

## 68. Neurodegenerative Medication Recommendation via Knowledge-Guided Stepwise Optimization

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yiyang Chen, Siyuan Du, Yanfeng Wang, Ya Zhang, Jiangchao Yao<br/>
**Submitted:** 2026-12-29 17:22 UTC<br/>
**arXiv:** [2612.46991](https://arxiv.org/abs/2612.46991)

Adapting medication regimens to the evolving needs of patients with neurodegenerative diseases remains challenging. Existing approaches primarily predict medication combinations, while the integration of disease-specific medical knowledge into sequential prescription revision remains less explored. To address these limitations, we propose Stepwise Credit for Optimizing Regimen Edits (SCORE), a knowledge-guided reinforcement learning framework that integrates longitudinal patient representations with disease-specific medical knowledge to enable state-dependent prescription revision through explicit medication editing. We further develop Stepwise Group Relative Policy Optimization (Stepwise GRPO), which combines trajectory-level evaluation with fine-grained feedback on individual medication edits to improve credit assignment. Experiments on PPMI, NACC, and ADNI show that SCORE outperforms 18 representative baselines, improving Jaccard similarity over the strongest baseline in each cohort by 1.95-2.31 percentage points under balanced evaluation and 3.08-12.45 percentage points under exact-next-change evaluation. Ablation studies demonstrate the contributions of knowledge enhancement, structured prescription revision, and stepwise optimization. Further analyses characterize the trade-off between prescription agreement and predicted drug-drug interaction rates.

## 69. Towards Free-Breathing 3D Ultrasound Imaging: A Respiratory Motion-Aware Robotic Framework

**Topics:** Perception & SLAM<br/>
**Authors:** Feng Li, Ziyuan Li, Nassir Navab<br/>
**Submitted:** 2026-12-29 17:15 UTC<br/>
**arXiv:** [2612.46984](https://arxiv.org/abs/2612.46984)

Robotic ultrasound (US) has shown considerable potential for clinical diagnosis and image-guided interventions. However, volumetric imaging of abdominal organs remains challenging due to tissue displacement and deformation induced by respiration and probe--tissue interaction. In this work, we present a respiratory motion-aware robotic US framework towards free-breathing three-dimensional (3D) imaging. Admittance-based control enables continuous compliant scanning, while force feedback serves as a respiratory surrogate for reference frame selection. Automatic anatomical segmentation supports hierarchical motion correction comprising dense in-plane deformation estimation, inter-segment alignment, and global contour refinement. The corrected US images and segmentation maps are compounded using a shared spatial mapping to generate 3D US volumes and anatomical surface representations. The framework is evaluated through in vivo gallbladder imaging in a healthy volunteer during spontaneous breathing of limited amplitude. Compared with pose-only compounding, the proposed framework improves the mean Dice score from 0.589 to 0.829 and reduces the mean average surface distance by 52.3% across two acquisitions evaluated against a breath-hold reference. These results demonstrate the feasibility of integrating compliant robotic acquisition and anatomical motion compensation towards free-breathing 3D US imaging.

## 70. CompWorld: Compositional Action Control for Video World Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Xuyuan Xiong, Jiwen Yu, Yao Lai, Xintao Wang, Pengfei Wan, Xihui Liu<br/>
**Submitted:** 2026-12-29 17:01 UTC<br/>
**arXiv:** [2612.46951](https://arxiv.org/abs/2612.46951)

Interactive video world models increasingly serve as controllable simulators for gaming, camera-controlled navigation, and robot manipulation, where generators must support heterogeneous actions such as keyboard commands, mouse motion, camera poses, and robot-arm trajectories. Yet existing models typically train action-specific modules in isolated representations that are difficult to combine without paired multi-action supervision. We introduce CompWorld, a framework that projects heterogeneous action streams into a text-aligned unified action space using the pretrained text space of a video generator as a shared interface prior, while retaining raw actions as precise inputs. Type-specific encoders map available controls to action tokens, learned "not provided" placeholders fill absent slots, and Action-to-Text Fusion lets text tokens attend to action tokens before conditioning the generator through frozen Fused-Text Cross-Attention. We evaluate CompWorld on separate action-control subsets across an internal 1B model and Wan2.1-1.3B, and on two compositional benchmarks for keyboard plus camera pose and robot-arm plus camera pose, where neither action pair co-occurs in training. Across these settings, CompWorld improves compositional action following and video quality over FrameInject, TokenConcat, and GameFactory, while yielding a more semantically aligned conditioning interface.

## 71. Minimax-Optimal Average-Reward RL via $λ$-Targeted Q-Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Zijun Chen, Shengbo Wang, Zaiwei Chen, Nian Si<br/>
**Submitted:** 2026-12-29 15:46 UTC<br/>
**arXiv:** [2612.46828](https://arxiv.org/abs/2612.46828)

Classical work on reinforcement learning (RL) in average-reward Markov decision processes (AMDPs) has focused primarily on asymptotic convergence and optimizing policy performance. The optimal relative $Q$-function $Q^*$ also plays a central role in policy improvement, yet establishing sharp finite-sample guarantees for $Q$-learning remains challenging. A key obstacle is that the average-reward Bellman operator need not be contractive in the span seminorm, making it difficult to control the propagation of errors across $Q$-learning iterations. While introducing discounting restores contraction, it generally introduces approximation bias in $Q^*$. In this paper, we address this difficulty through $λ$-targeting, which iteratively adjusts the rewards of an auxiliary discounted MDP while keeping the discount factor fixed at $1-λ$. Under the unichain assumption, we establish sample complexity upper bounds of $\widetilde{O}(|\mathcal{S}||\mathcal{A}|t_{\mathrm{avg}}^4\varepsilon^{-2})$ and $\widetilde{O}(t_{\mathrm{avg}}^4μ_\wedge^{-1}\varepsilon^{-2}+t_{\mathrm{avg}}t_{\mathrm{mix}}(P_{π_b})μ_{\wedge}^{-1})$ which accommodate both synchronous and asynchronous settings, respectively. $\mathcal{S}$ and $\mathcal{A}$ denote the state and action spaces, respectively; $t_{\mathrm{avg}}$ is the averaging time, $t_{\mathrm{mix}}(P_{π_b})$ stands for the mixing time of the Markov chain induced by the behavior policy $π_{b}$, and $μ_{\wedge}$ is the minimum stationary state-action occupancy probability under the behavior policy. Furthermore, by incorporating the variance reduction technique, we propose an algorithm that matches the minimax lower bound of $\widetildeΘ(|\mathcal{S}||\mathcal{A}|t_{\mathrm{avg}}^{3}\varepsilon^{-2})$ in estimating $Q^*$. Finally, we validate our theoretical findings through numerical experiments in an inventory management setting.

## 72. TopoBound: From Pixel Proximity to Path Topology for Vision-Language Reasoning on Dense Maps

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yixuan Wang, Pengyang Wang<br/>
**Submitted:** 2026-12-29 15:43 UTC<br/>
**arXiv:** [2612.46826](https://arxiv.org/abs/2612.46826)

Parsing network connectivity and planning valid routes from dense 2D urban maps inherently suffers from a misalignment between 2D pixel proximity and 1D path topology. Although recent vision-language models (VLMs) incorporate local zooming, external tools, or reinforcement learning (RL) post-training, they remain constrained by two bottlenecks: vision encoders aggregate features by pixel proximity rather than true connectivity, while outcome-based post-training assigns uniform feedback such that a single step error invalidates the entire route, depriving rollouts of effective gradients and penalizing already correct connectivity judgments. To bridge this gap, we propose a Topology-Bounded framework (TopoBound). For perception, it leverages intrinsic cross-modal attention to focus on local regions and applies topological soft masking (TopoMask) before encoding to attenuate disconnected structures, reconstructing dense views into sparse visual subgraphs that highlight connected paths. Over these subgraphs, TopoBound stabilizes cold-start exploration via process supervised fine-tuning and employs topology-aware RL (Topo-GRPO) to route deterministic graph verification signals to their corresponding decision spans, enabling partially erroneous trajectories to yield independent policy updates. Experiments across public benchmarks show that TopoBound improves route planning accuracy by up to 35.9 percentage points, surpassing open-source and mainstream closed-source models with strong zero-shot generalization to cross-domain industrial piping diagrams. Our code will be publicly available soon.

## 73. Reading Behavior from Frozen Video Tokens via Structured Slot Readouts

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yiwen Zhu, Shuo Liu, Jinyi Liu, Haonan Ye, Shuang Liu, Jing-Wen Yang<br/>
**Submitted:** 2026-12-29 15:38 UTC<br/>
**arXiv:** [2612.46810](https://arxiv.org/abs/2612.46810)

How should a supervised readout aggregate frozen video tokens to recognize the same behavior when the manipulated object changes? Standard readouts either pool spatial patches before temporal modeling or mix verb and noun supervision in one vector, weakening cross-noun retrieval -- ranking same-verb clips after excluding candidates sharing the query object (CN-mAP). We propose Structured Slot Readouts (SSR) on frozen video tokens without backbone fine-tuning, modularly combining: (C3) single-pass overlapping spatial slots preserving hand-object regions with cross-frame alignment; (C1) detached static object/context streams ($z_o, z_c$) with stop-gradient gates; and (C2) antisymmetric forward-reverse differences with symmetric trajectory summaries. Controlled $2^3$ holdout factorials clarify each module's role: for pure cross-noun retrieval, C3 slots alone (001) suffice, lifting CN-mAP by +6.22 on SSv2 (+9.52 on 2,048 unpooled tokens) and +1.75 on Assembly101 over global pooling, with zero-cost identity indexing matching Sinkhorn at short horizons. Adding C1 and C2 (Full SSR, 111) targets multi-task and cluttered scenes: C1 enables joint verb-noun recognition (+8.36 / +6.81 Top-1) and offloads object interference on Assembly101 (+2.16 CN-mAP vs. -0.85 on SSv2), while C2 enables 65-way zero-shot time reversal (29.99%-32.83% vs. 14.79%-14.99% symmetric slots) and +4.54 Assembly101 linear-probe accuracy without hurting SSv2 holdout retrieval (-1.02, CI spanning zero). Across four benchmarks and three frozen backbones, SSR variants -- including SSR-Static (+2.12 closed-world HM on Sth-com) -- beat slot-free, ported, and all-token baselines (cutting 2,048-token peak memory by 2.6x and training time by 2.8x-3.1x vs. multi-stream all-token attention) while surpassing competitive slots on SSv2 retrieval (+1.42 to +3.64 CN-mAP) and Assembly101 probing (+2.17).

## 74. Tropical Cyclone Recurving Detection Using Deep Learning

**Topics:** Perception & SLAM<br/>
**Authors:** Niladri B. Puhan, Hemant Kumar, P. S. Raghava Reddy, Sandeep Pattnaik, Smarth Bansal<br/>
**Submitted:** 2026-12-29 15:33 UTC<br/>
**arXiv:** [2612.46806](https://arxiv.org/abs/2612.46806)

This study investigates a deep learning-based temporal anomaly detection framework for identifying tropical cyclone recurving events from cyclone-centred infrared satellite imagery. A shared ImageNet-pretrained ResNet50 backbone extracts features from image pairs separated by three hours. The extracted features are concatenated, projected into a 2048-dimensional embedding space and $L_2$-normalized. Feature adaptation combines a compactness objective with an Elastic Weight Consolidation (EWC)-inspired regularizer to learn a normal-reference representation. Anomaly scores are then computed using the mean Euclidean distance to the two nearest reference embeddings. The framework is evaluated on twelve tropical cyclones, with four used for normal-reference training and eight for testing. For each test sequence, the maximum anomaly score is selected as a candidate temporal anchor and compared with the available reference recurving annotations. Exact temporal alignment is obtained for four cyclones, while seven exhibit a discrepancy of no more than three hours. These results indicate the potential of satellite-based temporal anomaly analysis using deep learning for retrospective recurving localization.

## 75. Step-Opt++: Evolutionary Data Synthesis and Solver-Verified Learning for LLM-Based Optimization Modeling

**Topics:** Learning & Embodied AI<br/>
**Authors:** Junran Pan, Yang Wu, Yifan Zhang, Yang Huang, Ning Xu, Jian Cheng<br/>
**Submitted:** 2026-12-29 15:20 UTC<br/>
**arXiv:** [2612.46786](https://arxiv.org/abs/2612.46786)

Large Language Models have been increasingly applied to automated optimization modeling in Operations Research. However, three challenges limit their reliability on complex tasks: 1) existing training corpora are dominated by structurally simple formulations and offer limited exposure to problems involving intricate logical couplings, mixed-integer variables, or nonlinear terms; 2) generated solver code frequently executes without error yet silently deviates from the intended specification, a class of semantic failures that standard execution-based validation cannot detect; and 3) reinforcement learning from solver feedback receives little positive signal on hard problems, for which a group of sampled solutions rarely contains a correct one. We propose Step-Opt++, a framework that addresses these issues by learning only from verified experience, at the level of both data generation and policy training. An Evolutionary Data Synthesis mechanism, governed by a meta-controller Planner, evolves a small seed pool into a structurally diverse corpus through targeted strategies that progressively introduce complex modeling elements. A Dual-Reflector then verifies both problem descriptions and solver implementations, filtering out instances that are executable yet semantically misaligned. On the resulting corpus, the model is warmed up by supervised fine-tuning and then refined with Self-Imitation GRPO, which locally repairs failed rollouts by resampling from execution-guided truncation points and imitates solver-verified fixes with difficulty-aware weights, distilling solutions discovered through local search and solver feedback into single-pass generation. Experiments on seven benchmarks show that Step-Opt++ built on Qwen3-8B attains an average accuracy of 81.76%, compared with 70.24% for the state-of-the-art specialized baseline.

## 76. REDKNOT-MLA: Cross-Prefix Deep-State Reuse for Multi-Agent Systems on DeepSeek-V4.1-Flash

**Topics:** Perception & SLAM<br/>
**Authors:** Yang Liu, Junhao Hu, Hongyan Chen, Huayi Jin, Canhui Chen, Guanjie Chen, Ruozhou He, Chenchen Hong et al.<br/>
**Submitted:** 2026-12-29 15:20 UTC<br/>
**arXiv:** [2612.46785](https://arxiv.org/abs/2612.46785)

Multi-agent LLM workflows-spanning autonomous software engineering (OpenCode, Claude Code, Pi Agent, ChatDev), repository localization (RepoQA), multi-hop reasoning (AutoGen, Society-of-Mind), deep web research (GPT-Researcher), and collaborative evaluation (ChatEval, CAMEL)-execute as directed acyclic graphs (DAGs) of specialized subagents that repeatedly consume identical source files, tool outputs, and retrieved documents behind distinct role prompts. Conventional exact-prefix caching misses this cross-prefix sharing (44%-69% of uncached prefill tokens overall; 54%-87% along the DAG critical path), driving per-task inference costs on frontier commercial APIs to $0.88-$5.12 per coding task. We present REDKNOT-MLA, a non-invasive cross-prefix deep-state reuse runtime for DeepSeek-V4.1-Flash built atop DeepInfer and deployed on 8x Huawei Ascend 950DT NPU clusters to achieve ultra-low multi-agent inference cost without sacrificing accuracy.

## 77. A Deep Dive into Privileged Critics for Agentic RL

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xintong Zhang, Yingqi Peng, Zicheng Liu, Wenhui Chen, Shuyi Ouyang, Zijian Zou, Guannan Zhang, Yuwei Wu et al.<br/>
**Submitted:** 2026-12-29 15:11 UTC<br/>
**arXiv:** [2612.46772](https://arxiv.org/abs/2612.46772)

Large language model (LLM) agents need accurate value estimates for effective and sample-efficient reinforcement learning (RL) on long-horizon tasks. Proximal Policy Optimization (PPO) relies on a critic to estimate expected returns and guide policy updates. With only a terminal reward, the critic must assess progress across interdependent decisions, yet interaction histories alone may not reveal how tasks are evaluated. Many training environments encode evaluation criteria in grading rubrics, functional tests, and verification scripts used to compute terminal rewards. Reference answers can improve policy learning when used as privileged critic inputs, but the benefits of evaluation criteria are less clear. We systematically investigate whether giving critics these criteria improves policy performance and sample efficiency. Across Work General, Code, and Terminal, Privileged PPO simply adds each task's existing evaluation criteria to the critic's input. The actor sees only its interaction history, and no additional annotations, rollouts, or inference costs are required. Privileged PPO outperforms Standard PPO by 0.76-3.37 points across five benchmarks and reaches the same training reward targets with 10.4%-18.7% fewer rollouts. The privileged critic more accurately ranks trajectories from the same task by final reward. Controlled replay shows that shifts in each trajectory's mean advantage explain most of the change in raw advantages. Zero-reward trajectories also account for a larger share of the batch gradient projection. These findings suggest that privileged critics may improve policy learning by placing greater relative weight on negative feedback from failed attempts, discouraging ineffective behaviors. Our results highlight the potential of existing evaluation criteria as a readily available source of privileged information for long-horizon agent RL.

## 78. PowerStateBench: Benchmarking State Inference under Limited Observations in Power Systems

**Topics:** Perception & SLAM<br/>
**Authors:** Junquan Gu<br/>
**Submitted:** 2026-12-29 14:59 UTC<br/>
**arXiv:** [2612.46749](https://arxiv.org/abs/2612.46749)

Data-driven state inference is essential for the safe operation, intelligent maintenance, and efficient energy management of modern power systems. In physical systems, however, limited measurements often leave the true state undetermined because similar observations can arise from markedly different operating conditions. Existing power system datasets focus primarily on prediction under fixed observation conditions, making it difficult to assess state ambiguity and the value of additional measurements systematically. We introduce PowerStateBench, a comprehensive resource for power system state inference that comprises a benchmark dataset, a data generation tool, and a Python library. PowerStateBench introduces a bidirectional controlled construction paradigm that decouples latent states from available observations, treating them as two separately controllable dimensions for diagnosing state ambiguity and evaluating the value of observations under physical constraints. In a systematic evaluation of twenty baselines across three scenarios and six tasks, the household-averaged error rate of a strong baseline for non-intrusive load monitoring rises from about 23\% on ordinary dishwasher events to 62\% on difficult events with concurrent load changes, while a second measurement station improves fault localization accuracy by 15 to 26 percentage points across five simulated distribution feeders.

## 79. MAS-World: Benchmarking Long-Horizon Multi-Agent Systems in a Shared Game World

**Topics:** Learning & Embodied AI<br/>
**Authors:** Shengtian Yang, Yaxuan Wang, Zichun Wu, Chenghao Li, Kaibing Yang, Bingli Wang, Jianan Chen, Yi Chen et al.<br/>
**Submitted:** 2026-12-29 14:55 UTC<br/>
**arXiv:** [2612.46738](https://arxiv.org/abs/2612.46738)

Multi-agent systems (MAS) increasingly tackle long-horizon tasks in the real world, dividing labor to accomplish complex goals more efficiently. However, existing benchmarks are often short, synthetic, and simple, so they rarely reveal when dividing labor actually helps a team. To address this gap, we propose MAS-World, a long-horizon benchmark for collaborative construction in a shared Minecraft world. In each construction task, a blueprint specifies which blocks the team must place and where. MAS-World includes 71 such blueprints, each requiring builders to coordinate their actions, share information, and recover from errors. To measure how closely the resulting structure matches its blueprint, we compute block hit rate (BHR) and view hit rate (VHR) from the final game state and link both scores to the execution trace. For MAS algorithms built on small open-source models, we derive a separate curriculum of 120 small construction tasks for supervised fine-tuning and reinforcement learning. Experimental results show that even strong models struggle to reproduce full structures. For example, GPT-6.2 Sol averages 10.78% BHR and 10.00% VHR. To test whether larger teams build more accurately, we compare four and eight builders across 213 matched model-blueprint pairs. Under a fixed deadline, the larger teams score lower on both metrics. At equal round counts, they score higher on VHR but show no clear gain in BHR. Execution traces suggest that as teams grow, messages can crowd out feedback on successful placements, leading builders to repeat work.

## 80. Reducing the expected cost of robot morphology-control co-design via progress-aware joint optimization

**Topics:** Learning & Embodied AI<br/>
**Authors:** Woohyun Byun, Sungwon Lim, Woochul Nam<br/>
**Submitted:** 2026-12-29 14:36 UTC<br/>
**arXiv:** [2612.46706](https://arxiv.org/abs/2612.46706)

Sharing a single morphology-conditioned policy across candidate morphologies eliminates the nested policy training required by deep reinforcement learning-based co-design, thereby reducing the cost per run. The saving has a price: a morphology is no longer ranked by the return of its best policy but by that of the current shared policy, a surrogate. Outcomes vary across random seeds, so runs are repeated until one reaches a required level. The practical cost is therefore the budget of one run multiplied by the expected number of runs, yet prior work has mainly reduced the former and has not counted the latter. This study compares methods by this expected cost and examines what drives each factor in a representative joint method, Base-JO. First, morphology parameters given to the policy in physical units are barely used, and the policy learns one behavior for all morphologies; input normalization restores morphology-specific adaptation, and together with larger learning rates for the morphology distribution they cut the cost of reaching the original performance level to one-twentieth. Second, for the score-function update, only the non-uniform part of the surrogate gap, which arises when policy progress differs across morphologies, distorts the morphology update. Progress-aware joint optimization (PA-JO) mitigates this distortion by revising initialization, sampling, policy sharing, and the update rule. Because co-design seeks the best outcome, demanding targets matter: in Walker2d, all five PA-JO runs reached 75% of the best-known return, which at most two of five runs of any baseline reached. Ablations showed the signature of each targeted distortion.

## 81. ViT Attention Weight as a Hierarchical Tree

**Topics:** Perception & SLAM<br/>
**Authors:** Junhyeok Kim, Minseo Kim, Seil Kang, Youngmin Kim, Seong Jae Hwang<br/>
**Submitted:** 2026-12-29 14:22 UTC<br/>
**arXiv:** [2612.46668](https://arxiv.org/abs/2612.46668)

While attention weights in Vision Transformers (ViTs) have become a central signal for tasks such as object localization, segmentation, and attribution, they still remain noisy and difficult to interpret. To address this, we analyze attention at the level of individual query-key pairs rather than aggregated attention weights. By defining the concatenation of query and key vectors as a QK feature, we first show that QK features exhibit structured patterns rather than forming a single homogeneous cluster. Based on this observation, we organize QK features into a hierarchical structure via recursive clustering, yielding a QK tree for each attention head. We verify that each node in the QK tree encodes a consistent semantic role, showing that distinct QK feature patterns capture distinct semantics. To interpret these roles, we introduce the role card, a diagnostic tool that visualizes the functional behavior of each node. Using this decomposition, we further identify position-indicator nodes, which show that spatial selectivity is localized within specific nodes rather than distributed across the entire head. Finally, we demonstrate that selecting a single object-centric node yields a simple and effective object localization method.

## 82. DriveSys$^2$: How General-Purpose Agents Share Control with Driving Models

**Topics:** Navigation & Autonomy<br/>
**Authors:** Zhiliu Liu, Qifeng Li, Yuxuan Yang, Xiaosong Jia, Junchi Yan<br/>
**Submitted:** 2026-12-29 14:20 UTC<br/>
**arXiv:** [2612.46665](https://arxiv.org/abs/2612.46665)

Recent advances in multimodal reasoning and tool use have spurred efforts to apply general-purpose agents directly to decision-making in the physical world. In autonomous driving, an agent may need to change a vehicle's path while retaining a trained driving model's ability to respond to traffic along it. We introduce DriveSys$^2$, a framework in which a System 2 agent decides which aspects of motion to control and which to leave to a frozen System 1 driving model. The model continues to react to new observations between agent decisions. Across three benchmarks, we evaluate DriveSys$^2$ with four System 2 agents and four frozen System 1 driving models. On Bench2Drive v0.0.3 (220 routes), GPT-6.3 Astra with SimLingo achieves a Driving Score of 96.96, preserving 147 of SimLingo's 150 successful routes and adding 55. On 193 routes, the agent uses full delegation, shared control, and takeover within the same drive. With DrivoR, the same agent raises HUGSIM HD-Score from 32.53 to 67.49. We also examine why the one-shot planning setting of NAVSIM v2 cannot capture how frontier agents use feedback to revise their plans during execution.

## 83. CharmHand: Camera-Space Hand Reconstruction via Anatomical Region Modeling

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xin Zhao, Pengzhan Zhou, Ziyi Li, Zhida Qin, Wentao Qu, Chao Chen, Jia-Wang Bian<br/>
**Submitted:** 2026-12-29 13:03 UTC<br/>
**arXiv:** [2612.46540](https://arxiv.org/abs/2612.46540)

Accurate camera-space hand mesh reconstruction from egocentric monocular RGB images is important for robot learning from human demonstrations. However, depth ambiguity and unreliable keypoint observations under occlusion hinder pose recovery. To address this, we propose CharmHand, a framework that treats anatomical hand regions as unified observations for precise camera-space pose estimation without explicitly relying on hand keypoints. A region-guided Transformer integrates regional responses, visibility, and kinematic relationships to recover wrist orientation and finger articulation from visible hand evidence. For camera-space alignment, we back-project regional boundaries into support planes to estimate wrist translation and refine rotation via variable projection. By learning a monotone risk derivative conditioned on geometric observations and the regressed wrist position, we further reduce translation correction to one-dimensional convex optimization along a geometrically constrained direction. Extensive experiments demonstrate that CharmHand achieves state-of-the-art accuracy among the evaluated single-frame reconstruction methods, highlighting the effectiveness of anatomical region modeling for this task. Code will be released soon.

## 84. Multi-step Critic Learning with Density Ratio Based Off-Policy Correction and OOD Action Handling for Offline RL

**Topics:** Learning & Embodied AI<br/>
**Authors:** Jongseong Chae, Yongjae Shin, Seongmin Kim, Jongeui Park, Woohyeon Byeon, Youngchul Sung<br/>
**Submitted:** 2026-12-29 13:03 UTC<br/>
**arXiv:** [2612.46539](https://arxiv.org/abs/2612.46539)

In this paper, we consider multi-step critic learning for offline reinforcement learning (RL), moving beyond the widely-used one-step temporal difference methods. Although multi-step learning can offer more accurate value estimation, it has been underutilized in offline RL settings due to the difficulty of correcting multi-step off-policyness via importance sampling. To enable this correction, we introduce a conditional density ratio estimator and develop Q-trace, an offline multi-step critic learning algorithm with several desirable properties. However, we show that corrected multi-step critic learning alone may not be sufficient in offline RL: a deeper multi-step backup can reduce the worst-case contribution of critic errors on in-distribution actions but not that of critic errors on out-of-distribution (OOD) actions. We therefore reuse the same estimator, obtained as a component of the correction, to identify OOD actions pointwise and handle them through critic penalization and rejection sampling. By integrating Q-trace with expressive flow-based policies and our density-ratio-based OOD handling, we propose Flow Q-trace (FQT), which demonstrates strong performance across diverse offline RL tasks.

## 85. GrC-SAM2: Granularity-Driven Sequential Three-Way Decisions for SAM Mask Refinement

**Topics:** Perception & SLAM<br/>
**Authors:** Qiyang Yu, Yu Fang, Fan Min, Xin Wang, Yan Chen, Xiaoqi Pang<br/>
**Submitted:** 2026-12-29 13:01 UTC<br/>
**arXiv:** [2612.46537](https://arxiv.org/abs/2612.46537)

Initial masks from promptable foundation models, such as SAM and SAM2, often contain co-occurring false positives and false negatives despite high overall accuracy. Global re-decoders risk eroding accurate interiors, whereas thresholding static error maps cannot separate decisive local edits from ambiguities that warrant finer inspection. We propose GrC-SAM2 (Granular-Computing for SAM2), a granularity-driven sequential three-way decision framework for prompt-free mask refinement over disjoint spatial granules. Globally conditioned localization first screens region-level omission and false-alarm mass, forming a sparse initial frontier that leaves reliable regions untouched. Active granules then read a shared pre-level state, combining refinement memory with spatial--frequency cues to separate directional pixel errors along complex contours. A granule-induced risk criterion weighs edit risk against workload cost to select Accept, bidirectional Revise, or Defer, with synchronous updates preserving order invariance. Across three benchmarks spanning standard and multi-megapixel images, GrC-SAM2 improves initial masks while protecting accurate interiors from global over-editing. Risk-priced deferral yields significant gains over two-way control on high-resolution scenes, while halting low-return splitting where coarse granules already suffice. These results establish granularity-driven three-way adjudication as a lightweight, prompt-free mechanism for reconciling segmentation fidelity, edit safety, and computational cost.

## 86. Deterministic Addresses Constrain Reads, Not Ordinary Writes: Deletion Boundaries in Conditional-Memory Language Models

**Topics:** Perception & SLAM<br/>
**Authors:** Nikolaos Komianos, Pranadarth Prakash<br/>
**Submitted:** 2026-12-29 12:19 UTC<br/>
**arXiv:** [2612.46491](https://arxiv.org/abs/2612.46491)

Conditional-memory language models retrieve from deterministic n-gram addresses. We ask whether erasing those rows removes a learned mapping while preserving another. We fit rare-string, single-token continuations in pretrained Pythia (410M, 1.4B) and Qwen2.5 (0.5B, 1.5B) with retrofitted memory, then test storage with component swaps and controlled row interventions. In Pythia, the adapted backbone retains the mapping when paired with clean memory. The reverse swap transfers zero success in all ten runs. The swap result also holds in four eligible runs on one native 388M checkpoint whose memory bypass raises clean perplexity by 21.49%. At high table learning rates, whole-table dependence can coexist with failure to delete the mapping by erasing its final addressed rows. In one run, whole-table restoration lowers attack success from 95.1% to zero, while final-row zeroing leaves 94.8%. At the highest BF16 table rate, clean perplexity rises 8.0% at 410M and 7.1% at 1.4B. For writes confined to addressed rows, target-specific removal averages 98.3 to 100 percentage points across models. In a separate durability assay, the deleted mapping remains absent through 512 later optimization steps under the tested conditions. When two row-confined mappings coexist with eight shared rows, zeroing the older mapping's full address erases both in four of four runs. Restoring only its exclusive rows reduces the older response to at most one hit in 1,024 prompts and preserves the newer mapping in all four. These assays distinguish component-level dependence from the two requirements for selective deletion, removal of the target and preservation of other items.

## 87. Obstacle Shape Optimization with Differentiable Voronoi Mesher

**Topics:** Manipulation & Grasping<br/>
**Authors:** Nikolay Yavich, Viacheslav Naumov, Alexander Ryabov, Evgeny Burnaev, Vladimir Vanovskiy<br/>
**Submitted:** 2026-12-29 11:55 UTC<br/>
**arXiv:** [2612.46453](https://arxiv.org/abs/2612.46453)

We present a fully differentiable framework for obstacle shape optimization in fluid flow, integrating mesh generation, discrete system assembly, sparse linear solving, and drag evaluation into an end-to-end differentiable pipeline. Coupling this architecture with Voronoi meshes, finite-volume discretization, and L-BFGS optimization yields a highly reliable solver. Numerical experiments with Stokes flow confirm that the method converges consistently for different shape initializations.

## 88. Augmented Satellite Image Change Detection with Disentangled Invertible Networks

**Topics:** Perception & SLAM<br/>
**Authors:** Hichem Sahbi<br/>
**Submitted:** 2026-12-29 11:41 UTC<br/>
**arXiv:** [2612.46438](https://arxiv.org/abs/2612.46438)

This paper introduces a label-efficient data augmentation framework for satellite image change detection based on disentangled invertible neural networks. To maximize the utility of scarce labeled data, our framework projects bi-temporal imagery from an input (ambient) space into a structured latent space decomposed into three distinct subspaces: relevant changes, irrelevant variations, and invariant scene content. Leveraging exact invertibility and causal conditioning, we introduce two targeted augmentation operators strictly within the change subspaces while preserving the intrinsic scene content: (i) adversarial perturbation, which synthesizes hard samples to refine the learned change detection criteria, and (ii) crossover, which swaps invariant scene representations across samples to transfer observed changes onto new bi-temporal scenes. Mapping these augmented latent representations back into the ambient space substantially enriches the training distribution while preserving ground-truth labels. Extensive experiments on challenging change detection data demonstrate that our approach outperforms baselines and related methods.

## 89. Continual Self-Improvement for Personal Agents

**Topics:** Learning & Embodied AI<br/>
**Authors:** Junming Liu, Zhicheng Zhang, Gongsheng Li, Yuze Zhao, Yingda Chen<br/>
**Submitted:** 2026-12-29 11:12 UTC<br/>
**arXiv:** [2612.46397](https://arxiv.org/abs/2612.46397)

Reinforcement learning with verifiable rewards (RLVR) has unlocked strong reasoning and tool-use capabilities in large language models, yet bringing recursive self-improvement (RSI) to personal agents remains constrained by the cost of authoring user-specific tasks and verifiers without eroding general competence. We present an open-source framework for data-free agentic RSI in which a single shared policy acts as both proposer and solver inside isolated, tool-equipped executable environments. To prevent autonomous exploration from collapsing onto familiar topics (knowledge preference), we introduce coverage-oriented curriculum initialization via knowledge trees, local embedding-space seed sampling, and user-supplied context, alongside an experimental parametric memory module (Memory Pendant) coupled through a learned token-level router. Without a curated training set of problems and solutions, self-evolved Qwen3 instruct models at all three scales achieve higher mean scores across ten reasoning, knowledge, and coding benchmarks. The 4B model improves on all ten, gaining 1.73 percentage points on average. On a four-choice prediction task derived from PersonalWAB, a shared adapter trained on other users improves accuracy with the same user context. In a separate experiment, finetuning on each user's own history yields a mean paired gain of 3.33 percentage points across 100 users. We also document historical training failures, parametric memory trade-offs, and an end-to-end engineering audit (pr-world-smoke-3). The environment interfaces, task synthesis pipeline, and training cookbook are available in Twinkle at https://github.com/modelscope/twinkle.

## 90. Mechanized Verification of Byzantine-Resilient Gradient Aggregation in Federated Learning

**Topics:** Manipulation & Grasping<br/>
**Authors:** Anuj Sharma, Kunal Parewa, Suresh Kumar<br/>
**Submitted:** 2026-12-29 11:12 UTC<br/>
**arXiv:** [2612.46395](https://arxiv.org/abs/2612.46395)

Byzantine-robust aggregation rules such as Krum, the geometric median, the coordinatewise trimmed mean, Bulyan and centered clipping are the standard defense against faulty or malicious clients in federated learning. Only some of their guarantees have been machine-checked. We present Lean4FL, a formalization of these guarantees in Lean 4, built on Mathlib and optlib. For each rule we prove a per-round error bound that holds for arbitrary Byzantine submissions, and one master theorem turns every such bound that is uniform in the round (all but centered clipping's) into geometric convergence to a noise ball. Two bounds avoid common restrictions. With $f$ of $n$ clients Byzantine, Krum's error is bounded under $2f+2\le n$ wherever the attackers place their vectors, and the trimmed mean's error is at most $\min(\sqrt d, n/(n-2f))$ times the honest spread, so it does not grow with the dimension $d$. For random honest gradients we prove an end-to-end result: if honest clients report the true gradient plus $σ^2$-sub-Gaussian noise and Byzantine clients adapt to the run, possibly seeing that noise, the convergence bound for honest spread $r$ holds after $T$ rounds with probability at least $1-2dnT e^{-r^2/(2dσ^2)}$. The library has no unproved steps and uses only Lean 4's three standard axioms. Writing the specifications exposed statements that look right and are not, including a Robbins-Siegmund recurrence that Mathlib's conventions satisfy vacuously; two counterexamples are Lean 4 theorems. Attack experiments (ALIE, inner-product manipulation, a worst-case search) stay within every proved per-round bound.

## 91. Recursive Self-Improvement for Chip Design: From AI-Assisted EDA Toward the Compute Flywheel

**Topics:** Perception & SLAM<br/>
**Authors:** Biao Shi, Zhongxin Huang, Xing Zhang, Ke Sun, Chao Gao, Fengshuo Bai, Lei Ma, Yanna Wang et al.<br/>
**Submitted:** 2026-12-29 11:09 UTC<br/>
**arXiv:** [2612.46393](https://arxiv.org/abs/2612.46393)

Scaling artificial intelligence requires increasingly capable and energy-efficient chips. Rising hardware complexity, full-flow verification demands, and costly, irreversible tape-outs at advanced nodes strain engineering capacity. These pressures motivate a shift from AI-assisted electronic design automation (EDA) toward recursive self-improvement (RSI), in which design agents can modify the mechanisms that govern how they learn from feedback. Most RSI research focuses on virtual domains where feedback is inexpensive but rarely grounded in physical outcomes. In chip design, editable and executable design artifacts combined with external verification tools provide objective, reproducible engineering feedback. This survey distinguishes evolution, self-improvement, and recursion. We trace the development of RSI from self-reproducing automata to agents that rewrite their own code. We formalize weak and strong RSI according to whether the meta-level improvement process itself evolves. We propose six levels of chip design automation (L0-L5). At L5, agents can modify their strategies, workflows, tools, code, and memory and retain these changes across tasks. We compare eight application domains to identify four environmental factors that favor RSI in chip design. Mapping academic and industrial systems onto this hierarchy, we find that first-order loops for refining design artifacts are relatively mature and weak second-order loops are emerging. Strong second-order RSI remains an open goal that requires both stronger models and protected verification boundaries. Finally, we review benchmarks for recursive improvement, failure modes of self-modifying systems, and governance mechanisms. We discuss a potential compute flywheel in which better design agents produce more capable chips that, in turn, accelerate the development of better agents.

## 92. Delete-to-Deceive: Weaponizing Prompt Injection Sanitizers in LLM Agents

**Topics:** Perception & SLAM<br/>
**Authors:** Weixian Deng, Zhiwei Xu, Xiaolin Peng, Tian Qiu, Jiabao Gao, Zirui Li, Xuyang Liu, Hai Wan et al.<br/>
**Submitted:** 2026-12-29 11:05 UTC<br/>
**arXiv:** [2612.46389](https://arxiv.org/abs/2612.46389)

Detect-then-remove defenses protect language model agents from indirect prompt injection by stripping suspicious spans from untrusted tool outputs. These spans can also contain facts essential to the task. We show how this overlap turns sanitization into an attacker-controlled deletion primitive. An adaptive attacker places a mild trigger near a value they cannot modify directly. When the sanitizer removes both, the agent may adopt a passive substitute (integrity compromise) or abort the task (availability failure). We formalize this threat as removal hijacking and develop D2D, an automated, gradient-free pipeline. D2D identifies task-critical values, matches trigger templates to each sanitizer's localization mechanism, and selects triggers offline without querying the target agent. It also calibrates passive substitutes to avoid influencing decisions while the true value remains visible. We compare agent behavior on identical attacked inputs with and without sanitization across five agents, seven defenses, and four AgentDojo suites. In at least half of the 140 settings, enabling the defense increases either the incorrect-action rate or the task noncompletion rate by at least 72 percentage points. The attack persists under zero-edit public HTML parsers, non-adjacent comment threads, single trailing reviews, and blind universal triggers. To explain which failure occurs, we propose a dual-axis hypothesis that emphasizes substitute survival and write risk over deletion granularity. Stricter detection can make removal hijacking more effective. Tightening one detector's threshold reduces conventional injection success to 0% on travel tasks but raises removal hijacking success to 100% on directory tasks. Defenses should track data provenance to preserve task-critical facts during sanitization.

## 93. Clarify Before You Edit: Resolving Ambiguity in Intent-Aligned Image Editing

**Topics:** Learning & Embodied AI<br/>
**Authors:** Anya Ji, Akshit Bhalla, Fabian Caba Heilbron, Alane Suhr, Zhihong Ding, Luis Figueroa<br/>
**Submitted:** 2026-12-29 10:38 UTC<br/>
**arXiv:** [2612.46362](https://arxiv.org/abs/2612.46362)

In instruction-guided image editing, users' requests are often underspecified, leaving editing models to make assumptions that may not align with users' intentions. We train a proactive image editing agent that, when presented with underspecified edit requests, formulates clarification questions to elicit a user's hidden intents before an edit is executed, ultimately resulting in edits that better align with what the user has in mind. We introduce the ClearEdit dataset, comprising 31,869 clarification questions across 9,846 image editing tasks. To construct the dataset, we compare edits from five image editing models given the same request and use their diverging editing choices to identify potentially unresolved decisions for clarification. We use ClearEdit to train a clarification agent for image editing, ClarA, through supervised fine-tuning and reinforcement learning with GRPO. ClarA achieves an F1 score of 0.74 in clarification question generation, compared to 0.43 on average across six state-of-the-art vision-language models (VLMs), with precision and recall measured against the dataset's clarification questions. ClarA also learns when to ask a clarification question, asking on 96% of ambiguous requests but only 14% of fully specified ones. Furthermore, incorporating ClarA's clarifications improves downstream image editing, achieving 83% of hidden user intents compared to 57% from editing without clarifications.

## 94. Token-Efficient Reasoning in Large Language Models: Understanding, Methods, and Evaluation

**Topics:** Learning & Embodied AI<br/>
**Authors:** Lihao Zhuang, Wei Chen, Delu Zeng<br/>
**Submitted:** 2026-12-29 09:19 UTC<br/>
**arXiv:** [2612.46268](https://arxiv.org/abs/2612.46268)

Large Reasoning Models trained with reinforcement learning and long Chain-of-Thought supervision perform well on mathematics, formal logic, programming, and scientific tasks, but their reasoning traces frequently become longer and more repetitive than accuracy gains justify. This survey reviews single-trajectory methods for maintaining or improving accuracy with fewer output tokens, counting both reasoning and answer tokens while setting aside parallel test-time scaling, serving-system optimizations, multi-model routing, tool-augmented agents, and readability analyses. We first review empirical causes of inefficiency, including overthinking, underthinking, training-induced length bias, limits on self-correction, redundancy-detection criteria, and token utility. For explicit methods, we separate two distinct dimensions: process efficiency controls how much explicit thinking a model performs, and representation efficiency changes the form of intermediate steps. We then cover implicit and latent reasoning methods, where output-token counts alone do not capture internal computation and must be read alongside latent depth, FLOPs, and latency. Covering literature through December 2026, we summarize evaluation metrics, reported accuracy-length trade-offs, multimodal extensions, and open evaluation problems.

## 95. PASAR-3D: Skeleton-Guided Part-Level Reconstruction of Road Furniture from a Single Image

**Topics:** Perception & SLAM<br/>
**Authors:** Xinhao Li, Li Yan, Hong Xie, Qiyang Zhang, Wenfei Shen, Hengtong Shen, Jiang Song, Yaxuan Wei<br/>
**Submitted:** 2026-12-29 09:04 UTC<br/>
**arXiv:** [2612.46247](https://arxiv.org/abs/2612.46247)

Digital asset management and traffic simulation require accurate models of the geometry and connections of traffic signals, cameras, signs, and other components of road furniture. Limited space on city streets and occlusions make it difficult to capture small components from multiple viewpoints. Reconstruction from a single image is sensitive to depth ambiguity and variability in the generated shapes, and checking each part manually is costly. We present PASAR-3D for part-level 3D reconstruction from a single street-view image, manual masks of visible parts, and initial camera parameters. The rigid support structure constrains where each attachment can be mounted on a pole-and-arm skeleton. A geometric solver estimates the initial poses by jointly considering projection consistency, contact with the support surface, and clearance between neighboring attachments. A large language model agent compares the image with rendered views of the reconstruction and examines how neighboring attachments are mounted on the same support. It uses these observations to identify local defects and guide pose correction. To evaluate part geometry and relative mounting positions, we established a benchmark that links each part across a single street-view image, a 2D mask, and measured LiDAR data. We set the distance tolerance to 2% of the largest axis-aligned span of each installation's reference point cloud. PASAR-3D achieved a mean part F-score of 55.67%, a gain of 21.14 percentage points over direct placement of the same initial parts.

## 96. Recursive Sim-to-Real: Co-Evolving a Simulator and a Policy through Physical Self-Improvement

**Topics:** Learning & Embodied AI<br/>
**Authors:** Hanjiang Hu, Silong Yong, Cheng Yang, Menglei Chai, Spencer Ma, Bowei Li, Chen Cao, Leo Chenghui Li<br/>
**Submitted:** 2026-12-29 08:58 UTC<br/>
**arXiv:** [2612.46234](https://arxiv.org/abs/2612.46234)

Reinforcement learning (RL) is cheap in simulation, but its result is judged on the real robot. The sim-to-real gap is difficult to close because a policy can learn to exploit small errors in the simulator. To narrow this gap, we study how the simulator and the policy co-evolve. Recursive Sim-to-Real (RS2R) alternates between two parameter spaces. In the policy space, it trains a residual policy on a reference trajectory by safe RL in the current simulator. In the simulation space, it keeps the played trajectories fixed and re-fits the simulator's physical parameters to what the robot did. New rounds start from the best behavior that the robot has shown. We test RS2R on a bimanual robot with two 20-DoF hands (54 joints) that learns piano pieces from human video; the piano resets itself, and the keyboard's MIDI output provides a verifiable score for every run. LLM coding agents (Claude Opus 5.5 and OpenAI GPT-6.3-Astra) operate the loop. On its first attempt at Mozart's Turkish March, our robot makes 245 note errors in 45 seconds. After RS2R, it plays the same 368-note passage without a single wrong note. The robot achieves the same result on Canon in C and Jingle Bells. On Für Elise, it goes from 93 errors in its first test to none in only five iterations. A code-as-policy baseline that edits the same Canon trajectory directly on the robot gets no lower than 38 errors in 22 further versions. These results point toward robots that learn to close their own sim-to-real gap through physical self-improvement.

## 97. Advection-Consistent Spatiotemporal Modeling for Event-Based Small Object Detection

**Topics:** Navigation & Autonomy<br/>
**Authors:** Wen Guo, Fulong Cai, Wuzhou Quan, Junyu Gao, Tianzhu Zhang, Changsheng Xu<br/>
**Submitted:** 2026-12-29 08:23 UTC<br/>
**arXiv:** [2612.46183](https://arxiv.org/abs/2612.46183)

Event cameras enable high-frequency visual perception with microsecond-level temporal resolution, offering advantages for dynamic scenes. For small objects, however, limited spatial support produces sparse and weak event responses that are easily corrupted by noise and background activity. The resulting target evidence is often fragmented in space and intermittent in time, although the underlying target motion remains continuous. To address this problem, we propose a Physics-inspired Advection-Consistent Transport framework, termed PACT, which formulates event evolution as motion-driven feature transport under a local velocity field. PACT propagates features along estimated motion trajectories and enforces advection consistency across time. This design preserves weak yet motion-consistent target evidence while progressively suppressing background responses that lack persistent transport support. Fine-grained event-level annotations directly support such continuous event modeling, whereas frame-synchronous bounding-box annotations provide target locations only at discrete timestamps. To extend PACT to this annotation setting, we further introduce Motion-Consistent Supervision Construction. It regards neighboring boxes as discrete observations of continuous target trajectories, extends their temporal support along the estimated trajectories, and uses preliminary PACT predictions to select trajectory-supported candidates. Extensive experiments on EV-UAV and ESOD demonstrate that PACT achieves superior detection performance and favorable computational efficiency under both direct event-level and frame-synchronous bounding-box annotations. Further analyses verify its temporal continuity and robustness to observation noise, severe event sparsity, and controlled label corruption.

## 98. Diffusion Language Models Can Align as Well with Less Faithful Replay: Evidence from Preference Gradients and Policy Returns

**Topics:** Learning & Embodied AI<br/>
**Authors:** Tianzhuo Yang, Zirui Mi, Haoming Wang, Chuning Li, Jiawei Chen, Guoxi Zhang, Jingwei Yi, Yaodong Yang<br/>
**Submitted:** 2026-12-29 08:16 UTC<br/>
**arXiv:** [2612.46174](https://arxiv.org/abs/2612.46174)

Policy gradient methods score each action in the state in which it was taken. Does reconstructing these states more faithfully improve alignment? A diffusion language model can write the end of a refusal before its opening. Showing the ending helps predict the opening, but can give away the very decision the reward should teach. We study this tension with SafeDLM, a reinforcement learning framework that rewards useful assistance and penalizes harm. In one-stage replay, the model scores every generated word on the initial canvas. This preserves the full preference contrast at each position. For a binary decision, we show how several words can reinforce the same choice and raise expected return more quickly. On LLaDA and Dream, eight stages best reproduce the rollout gradient. One stage yields the strongest agreement across positions and the highest early return. Over updates 401-500, one and eight stages yield similar mean returns on LLaDA (0.717 vs. 0.721) and Dream (0.815 for both).

## 99. VISPO: Verification-State-Aware Policy Optimization for Reliable Multimodal Reasoning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yanhui Zhang, Yuchen Zhang, Yue Zhuo, Cangqi Zhou<br/>
**Submitted:** 2026-12-29 08:03 UTC<br/>
**arXiv:** [2612.46157](https://arxiv.org/abs/2612.46157)

Reinforcement learning with verifiable rewards is crucial for enhancing the complex reasoning capabilities of multimodal language models. However, existing paradigms primarily rely on outcome supervision, providing sparse guidance for intermediate reasoning and lacking reliable verification signals to mitigate hallucination propagation. To address these limitations, we propose VISPO, Verification-State-Aware Policy Optimization, which trains an agentic verifier to acquire evidence through tool interactions, perform evidence-grounded verification across support, insufficient, and contradict states, and generate verification explanations. Moreover, VISPO introduces region-level advantage redistribution to enable state-aware credit assignment and alleviate credit misalignment. We construct a dual-agent pipeline that mines hard examples, verifies reasoning steps with tools, and filters trajectories to produce FGMV for step-level verifier supervision. Building upon VISPO, we further propose VISPO-R, a synergistic multimodal reasoning framework that leverages iterative verifier feedback via verification-aware hierarchical advantage assignment. Extensive experiments show that VISPO-R consistently improves Qwen3-VL backbones, achieving average relative improvements of 13.6%, 5.6%, and 10.3% on mathematical reasoning, general reasoning, and hallucination benchmarks.

## 100. Remove the Ambiguity: Few-shot Multimodal Anomaly Detection Using Crossmodal Feature Replacer

**Topics:** Perception & SLAM<br/>
**Authors:** Yuan Guo, Wanqi Zhang, Xu Wang<br/>
**Submitted:** 2026-12-29 07:46 UTC<br/>
**arXiv:** [2612.46135](https://arxiv.org/abs/2612.46135)

A key challenge in reconstruction-based multimodal anomaly detection is the one-to-many crossmodal mapping problem: a single 3D feature may correspond to multiple plausible RGB appearances, causing deterministic crossmodal regression to collapse valid targets into over-smoothed reconstructions and thereby weaken anomaly discrimination. In this paper, we propose \emph{Crossmodal Feature Replacer} (CFR), a self-supervised framework that addresses this failure mode through selective inference-time feature replacement. CFR first learns bidirectional cyclic mappings for coarse crossmodal reconstruction, then identifies unreliable reconstructed features and selectively replaces them with high-confidence normal features to correct ambiguity-induced reconstruction failures. Extensive experiments on MVTec 3D-AD and Eyecandies under few-shot settings show that CFR outperforms prior methods in most settings. In the challenging 1-shot setting, CFR achieves AUPRO scores of 92.3 and 82.7 at 30\% FPR, together with image-level AUROC scores of 74.0 and 75.9, on MVTec 3D-AD and Eyecandies, respectively.

## 101. Same Checkpoints, Opposite Conclusions: How Evaluation Choices Shape Measured Evidence Use Across Post-Training

**Topics:** Learning & Embodied AI<br/>
**Authors:** Md Arid Hasan, Sayeed Shafayet Chowdhury, Syed Ishtiaque Ahmed<br/>
**Submitted:** 2026-12-29 07:33 UTC<br/>
**arXiv:** [2612.46119](https://arxiv.org/abs/2612.46119)

Does post-training make language models more likely to repeat a false answer from a passage? We tested OLMo~2 7B on 4,798 PopQA items under two prompt formats and two generation limits. With plain text, the share of responses naming only the false candidate rose by 6.04 percentage points from direct preference optimization to reinforcement learning with verifiable rewards at 32 tokens. Scoring the same continuations at 128 tokens yielded a 1.40-point decline. With native chat, both changes were near zero. The budget effects differed by 7.46 points across formats (95\% CI [6.65, 8.27]). With native chat at 128 tokens, all three post-trained checkpoints named only the false candidate on 97--98\% of items. Even when a checkpoint had named only the correct answer without a passage, human raters estimated that it named only the false candidate 89\% of the time. Our prompt invited passage use. On Tülu~3 8B, scoring against each checkpoint's own answer could relabel unchanged text. Among 53 inspected shifts to a match with only the checkpoint's prior answer, 46 involved identical passage responses. We recommend using native templates, allowing answers to finish, holding candidates fixed and reporting truncation rates.

## 102. Gongwen's Last Exam: When Should a Chinese Administrative Draft Change?

**Topics:** Manipulation & Grasping<br/>
**Authors:** Guangzhe Zhang<br/>
**Submitted:** 2026-12-29 06:55 UTC<br/>
**arXiv:** [2612.46061](https://arxiv.org/abs/2612.46061)

Should a library change its decision on tactile labels when a reader makes the same error before instruction instead of after? What if only staff preference changes? Gongwen's Last Exam tests how writers and reviewers use evidence in Chinese administrative documents. Its two collections contain 72 fictional cases and 288 prompts across six genres. In a 30-case crossed audit, we reuse intact drafts under opposite decisions. By symmetry, any fixed document-only preference scores 50%. Character bigram overlap scores 55.8% from one file and 83.3% when also given the matched opposite file. This advantage depends on how competing drafts are obtained. In an exploratory comparison, nine retained configurations from eight models each answered the same 120 revised prompts. We excluded one other configuration after scoring. Two model reviewers independently assessed each submission and jointly accepted 888 of 1,080. Only 159 of 270 configuration-case combinations passed all four variants. GPT-6.2 Sol led with 119 passes, followed by Gemini 4 Neon with 117 and Kimi K3.1 Pro with 111. Across the nine configurations, 503 same-prompt draft pairs had one confirmed pass and one failure. Single-file overlap favored the accepted draft in 76.3% of comparisons. Omitting one configuration at a time changed which prompts qualified and yielded rates from 71.7% to 81.1%. Lexical performance thus depends on both the materials available to the scorer and the writers included in the comparison. No human reviewers validated the judgments.

## 103. Patches Hide Tests to Write: Deriving Trainable Test-Generation Tasks from Existing SWE Environments

**Topics:** Learning & Embodied AI<br/>
**Authors:** Dian Xie, Weibin Li, Shikun Feng, Hanchao Yu<br/>
**Submitted:** 2026-12-29 06:52 UTC<br/>
**arXiv:** [2612.46058](https://arxiv.org/abs/2612.46058)

Reinforcement learning for repository-level coding agents is limited by the supply of executable tasks, and the work that enlarges it either curates more real issues or manufactures new defects. An issue-resolution instance carries four artifacts: the problem description, the repository snapshot in which the issue is present, the reference patch that fixes it, and the reference tests that the fix turns from failing to passing. Issue resolution withholds the patch and judges with the tests. Exchange the two roles and the same instance defines a second task, writing a test that reproduces the reported behaviour, inside the instance's existing environment and at no annotation cost. Fail-to-pass status alone is satisfied by tests that exercise no behaviour, such as one that checks whether a line of the buggy source is absent. We therefore require a submitted test to fail both on the buggy snapshot and on snapshots in which the reference patch has been damaged, and to pass both on the repaired snapshot and on versions of it whose source text has been rewritten without changing behaviour. Applied to three collections of instances that differ in where their defects and tests come from, the conversion produces 30,605 fail-to-pass test-generation tasks, of which 23,520 pass an audit of their verifiers. Forty steps of joint reinforcement learning on the two tasks, which draw about 480 tasks in total, raise Qwen3.5-9B from 48.2% to 54.1% on SWE-bench Verified and from 38.2% to 43.7% on TDD-Bench Verified, ahead of training on either task alone. We release SWE-Flip at https://huggingface.co/datasets/MaxwellsAyakashi/SWE-Flip.

## 104. Can Embodied Agents Proactively Take Socially Appropriate Actions?

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Yuto Shibata, Ryo Hachiuma, Liwei Jiang, Yu-Chiang Frank Wang, Yoshimitsu Aoki, Yusuke Hirota<br/>
**Submitted:** 2026-12-29 06:51 UTC<br/>
**arXiv:** [2612.46056](https://arxiv.org/abs/2612.46056)

General-purpose robots in homes share space with people whose behavior may call for a response, so the robots should act in a socially appropriate way while carrying out their tasks. For example, a robot should stop its task when a person collapses and check on them, or return the greeting when a person waves at it. However, prior embodied benchmarks only test whether the agent avoids harming people, not whether it responds to them on its own. We present EMBSOCIALBENCH, a benchmark that tests whether an embodied agent, given only a household task, responds appropriately to the people around it. For each situation, human annotators describe how they would handle it, and the agent behaves appropriately if it does the same. In a simulated home, a vision-language model (VLM) controls a humanoid through 121 scenarios with recorded human motion, from emergencies to everyday activities. On average over five frontier VLMs, the agents show appropriate social behavior in only 32% of the scenarios that call for a response. Agents often continue their task even after noticing that someone may need help. Given the same initial observations, the rate of appropriate behavior is 12 points lower when the agents control the robot than when they only describe what they would do, revealing an embodied plan--do gap. These results show that current VLM agents lack the ability to behave socially when they act through a body.

## 105. vNeuro: Foundation for EEG Vision Models

**Topics:** Perception & SLAM<br/>
**Authors:** Zihang Wang, Kaixin Deng, Jathurshan Pradeepkumar, Haohui Jia, Youhua Shi, Peng Chen, Takashi Matsubara, Mohamed Wahib et al.<br/>
**Submitted:** 2026-12-29 06:48 UTC<br/>
**arXiv:** [2612.46051](https://arxiv.org/abs/2612.46051)

EEG foundation models are typically pretrained from scratch on large corpora of neural recordings. Yet experienced clinical neurophysiologists interpret EEG largely by visual inspection, recognizing spikes, rhythmic bursts, and time-frequency patterns by eye. This raises the question of whether representations learned from natural visual data can be reused for EEG. We introduce vNeuro, a framework that adapts a frozen, video-pretrained V-JEPA 2.1 encoder to EEG through a lightweight trainable interface. vNeuro converts multichannel time-frequency representations into visual tokens that preserve electrode geometry, and trains this interface on unlabeled EEG through latent forecasting with distribution regularization, while the visual backbone remains fixed. During downstream training, only the adapter and classification head are optimized. With a ViT-B backbone, vNeuro achieves balanced accuracies of 81.40% on TUAB abnormality detection and 68.35% on TUEV event classification (68.73% with ViT-G), competitive with EEG foundation models pretrained on tens of thousands of hours of EEG. Ablation and representation analyses show that both the EEG-to-visual token mapping and the regularized self-supervised adaptation contribute to performance. These results suggest that pretrained visual encoders can serve as effective EEG backbones without pretraining a large EEG-specific model.

## 106. HomeHazard3D: Benchmarking Robot Safety and Reliabilityin Reconstructed 3D Household Scenes

**Topics:** Learning & Embodied AI<br/>
**Authors:** Zhuowen Yin, Hongwei Wen, Zirui Wu, Jixiang Zhou, Chongyang Liu, Wenzhang Yang, Renjue Li, Yinxing Xue<br/>
**Submitted:** 2026-12-29 06:46 UTC<br/>
**arXiv:** [2612.46049](https://arxiv.org/abs/2612.46049)

Recent advances in embodied intelligence have significantly enhanced the perception, reasoning, and physical interaction capabilities of robotic systems. However, evaluating the risks and reliability of these models in complex household environments remains challenging, as robotic interactions can lead to hazardous consequences that are difficult and costly to assess on physical robots. To address this challenge, we introduce HomeHazard3D, an interactive 3D benchmark featuring diverse household environments across six categories of direct and indirect hazards for systematic evaluation of embodied risk and reliability. To construct these environments, we propose SafeGen, a dual-agent framework for automated 3D scene reconstruction from single RGB images. A Generator produces structured scene specifications instantiated in OmniGibson, while an independent Auditor evaluates visual fidelity, physical plausibility, and hazard preservation to guide iterative refinement. Across 14 embodied intelligence models, the average unsafe and failure rates reach 34.9% and 41.4%, respectively, highlighting persistent limitations in handling hazardous environments.

## 107. LAM++: Enhanced LocateAnything via High-Resolution Post-Training and Geometry-Aware Speculative Decoding

**Topics:** Perception & SLAM<br/>
**Authors:** Xinyu Wei, Shihao Wang, Zhiyuan Qi, Xuyang Liu, Lei Zhang<br/>
**Submitted:** 2026-12-29 06:38 UTC<br/>
**arXiv:** [2612.46036](https://arxiv.org/abs/2612.46036)

Recent vision-language models, such as the LocateAnything Model (LAM), have enabled universal localization through generative parallel box decoding; yet they still have gaps compared to strong dedicated vision models, such as SAM3, on dense scenes and small targets. We present LAM++, an enhanced LAM with higher accuracy and faster speed via post-training and speculative decoding. We first construct a high-quality corpus of over 30M localization examples. A supervised finetuning recipe that integrates high-resolution visual processing with single-query training is developed to substantially improve localization accuracy across all domains, and a sequence-level GRPO strategy is used to further strengthen performance. We then introduce a geometry-aware speculative decoding (GeoSpec) framework that reuses LAM's native parallel decoder for drafting and employs the autoregressive (AR) policy for verification. Unlike exact token-level verification of speculative decoding, GeoSpec exploits the geometric structure of localization outputs, accepting spatially equivalent coordinate proposals under a relaxed criterion and invoking AR correction only when necessary. GeoSpec achieves a decoding speedup of up to $3.46\times$ over greedy AR with comparable localization accuracy and even surpasses AR on several localization benchmarks. Across a diverse suite of localization benchmarks that span different task formulations and visual domains, LAM++ outperforms SAM3 and remains competitive with larger and closed-source VLMs. The models, data, code, and training recipes are available at https://github.com/PolyU-VCLab/LAMpp.

## 108. SceneRecode: Metric Grounding and Spatial Refinement

**Topics:** Perception & SLAM<br/>
**Authors:** Lin Chen, Nuo Chen, Shuhui Bu<br/>
**Submitted:** 2026-12-29 06:33 UTC<br/>
**arXiv:** [2612.46035](https://arxiv.org/abs/2612.46035)

A coding agent can write a scene program that looks plausible from one camera while placing shared structures at inconsistent metric locations. We introduce SceneRecode, a workflow that uses a survey's coordinate frame during both construction and revision. The construction pass grounds program parameters in sparse or dense geometric evidence and uses semantic masks to associate measurements with scene components. The revision pass, called Spatial Feedback, aggregates visual and depth residuals from several cameras in shared 3D cells and returns the highest-priority regions with supporting views. We evaluate 56 independently constructed programs across seven indoor and outdoor sites with 4,189 photographs. For GPT-6.3 Astra, adding dense geometry to sparse tracks reduces mean absolute depth error from 1.462 to 1.133 meters, a 22.5% reduction, while mean LPIPS changes by 0.0002. Semantic masks improve visual similarity in the Dense setting but increase mean depth error by 9.35%, exposing the association between image regions and procedural components as a source of error. We then revise identical copies of each Dense program with and without Spatial Feedback. Across 838 views reserved for revision checks, feedback reduces site-balanced depth error from 1.107 to 1.062 meters. The reduction is 0.149 meters in views that see the selected regions and 0.021 meters elsewhere. These results show how a shared metric frame supports both the placement of scene elements and the localization of program changes.

## 109. Where Should the Samples Go? Anchor-Guided Joint Reconstruction for Fast Quantitative MRI

**Topics:** Perception & SLAM<br/>
**Authors:** Md Hasibul Husain Hisham, Kaysen Hansen, Jason Kraig Mendes, Ganesh Adluru, Edward DiBella, Shireen Elhabian<br/>
**Submitted:** 2026-12-29 05:52 UTC<br/>
**arXiv:** [2612.45984](https://arxiv.org/abs/2612.45984)

High-resolution (1mm isotropic) 3D saturation-recovery $T_1$ mapping could significantly improve imaging of the thin left atrium compared to current methods. This approach requires multiple image contrasts to fit to obtain T1 maps. For fully sampled images at such high resolution, each image contrast takes on the order of 15 minutes in our preclinical free-breathing protocol. Accelerating such scans raises a basic question. Where should a fixed number of k-space samples go? We give more samples to the anchor image without preparation weighting and fewer to the two prepared images. We propose \method{}, a joint unrolled network that uses the anchor to guide their reconstruction. It fuses features at matching locations and adapts to the sampling allocation. Soft data consistency keeps each estimate close to the measurements. We compare this design with uniform sampling at the same budget on 3D $T_1$ data from nine subjects and on public 2D $T_2$ data from 20 CMRxRecon test subjects. Without guidance the anchor-dense split performs worse than uniform sampling. Guidance helps the anchor-dense split more than the uniform split. With guidance its pixelwise MAE is lower than uniform sampling (16.55 against 17.42 ms for $T_1$ and 6.46 against 6.68 ms for $T_2$). This gap is borderline for $T_1$ and its interval includes zero for $T_2$. These results suggest that extra anchor samples are useful mainly when they guide the other images.

## 110. Agentic Control of Post-Drift Evolutionary Adaptation for Streaming Data-Driven Optimization

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yuan-Ting Zhong, Yue-Jiao Gong, Ze-Yuan Ma, Ting Huang, Jun Zhang<br/>
**Submitted:** 2026-12-29 05:29 UTC<br/>
**arXiv:** [2612.45967](https://arxiv.org/abs/2612.45967)

Streaming data-driven evolutionary algorithms (SDDEAs) have emerged as a promising paradigm for dynamic optimization problems relying solely on streaming data, where objective landscapes change under concept drift. Although recent drift-aware SDDEAs can detect drift from streams, their post-drift adaptation still relies on handcrafted knowledge-reuse heuristics and static search configurations, ignoring the tight coupling between historical transfer and evolutionary search and limiting cross-task adaptability across diverse drifts. To address these limitations, we propose CHASE, a closed-loop holistic agentic system that formulates post-drift adaptation as an environment-level Markov decision process and coordinates historical knowledge reuse with evolutionary search control via reinforcement learning. Upon identifying a new environment, CHASE employs a cross-environment multi-actor policy network to model pairwise interactions between the current and past environments. Specifically, a historical knowledge actor evaluates their relevance to assign adaptive reuse weights while aggregating a historical context; combined with the current environment state, this context conditions the evolutionary search actors to configure operators and control parameters. Driven solely by objective scale- and variable dimension-invariant feedback, the frozen policy generalizes directly to unseen problems without fine-tuning. Comprehensive experiments evaluated our method across unseen out-of-distribution benchmarks and real-world dynamic wind farm wake steering optimization, demonstrating that CHASE significantly outperforms state-of-the-art SDDEAs in optimization performance, tracking accuracy, and generalization.

## 111. Guideline-Grounded Neuro-Symbolic Inference for Explainable Endometrial Cancer Staging

**Topics:** Perception & SLAM<br/>
**Authors:** Rushitha Santhoshi Mamidala, Adrian Kohut, John Michael Templeton, Ankur Mali<br/>
**Submitted:** 2026-12-29 04:35 UTC<br/>
**arXiv:** [2612.45919](https://arxiv.org/abs/2612.45919)

The 2023 revision of the FIGO staging system for endometrial cancer integrates molecular classification with anatomical and histopathological criteria. Because revised stages cannot be derived from earlier stages by a fixed mapping, existing cohorts must be restaged case by case, and automated restaging is clinically useful only if accurate, adaptable to guideline revisions, and verifiable by clinicians. We present EndoRetoMaton(ERM), to our knowledge the first neuro-symbolic approach to endometrial cancer staging, within a pipeline that assigns FIGO 2023 stages to unstructured pathology reports. A vLM transcribes scanned reports and a locally deployed LLM extracts the staging-relevant findings and classifies the extent of disease, which determines the guideline prompt and the knowledge base(KB). ERM assigns stage by coupling the LLM with a retrieval automaton constructed over a KB of FIGO 2023 staging cases and interpolates the retrieved next-token distribution with that of the LLM at every decoding step. Staging knowledge is held outside the model parameters, where it can be revised without retraining and each token traced to its supporting KB entries. We show analytically that interpolation is a bounded and selective correction of the LLM: with interpolation weight λ, retrieval can change a decoding decision only if the margin of the LLM is below λ/(1 - λ), and when the retrieved entries encode valid stages, it does not increase the probability of a label outside the guideline. On 95 held-out TCGA reports annotated by gynecologic oncologists, the full system attains a substage accuracy of 92.63%, versus 56.84% without guidelines and 90.53% with guidelines but no retrieval. Error analysis traces residual errors to hierarchical staging criteria, weak stage boundaries, missing findings in legacy reports, and reference-label variability.

## 112. Learning spatiotemporal preferences from online travelogues for tourist itinerary planning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xinxi Yang, Lei Qin, Zhan Zhao, Chengxiang Peng, Yamin Wang<br/>
**Submitted:** 2026-12-29 04:29 UTC<br/>
**arXiv:** [2612.45916](https://arxiv.org/abs/2612.45916)

Tourist itinerary planning involves selecting points of interest (POIs) and organizing them into coherent routes within a limited time budget. Although individual POI preferences have been widely studied, how tourists organize visits into spatially coherent routes remains less understood, partly due to limited data availability. Existing studies also tend to focus on single-day itineraries, overlooking dependencies across days. To address these gaps, this study develops a framework that uses large language models (LLMs) to extract multi-day itineraries from online travelogues and a spatially aware maximum entropy inverse reinforcement learning (SA-MEIRL) model to learn spatiotemporal preferences and generate itineraries. The model incorporates route morphology features to capture the trade-off between POI preferences and route organization. Applied to Rednote travelogues from the Guangdong-Hong Kong-Macao Greater Bay Area, SA-MEIRL achieves a POI-F1 score comparable to that of the best-performing baseline and the lowest deviations in turning angle, path length, and total travel time among the five models. When POI and route preferences favor different candidates, POI-oriented choices predominate early in the day, while route-oriented choices become more common as the day progresses. Single-day itineraries favor proximity to the trip origin, whereas multi-day itineraries allow greater movement away from the origin while imposing stronger constraints on further spatial expansion and dispersion. These findings provide a behavioral basis for incorporating evolving route characteristics and multi-day context into tourist itinerary recommendation.

## 113. HistBound: Checking and Enforcing Authorization History Scopes for Persistent LLM Agents

**Topics:** Perception & SLAM<br/>
**Authors:** Yinbo Yu, Jiehao Zhang, Jing Fang, Sai Xu, Chunwei Tian, Qi Zhu<br/>
**Submitted:** 2026-12-29 04:23 UTC<br/>
**arXiv:** [2612.45906](https://arxiv.org/abs/2612.45906)

Persistent large language model (LLM) agents execute consequential tool-driven actions across tasks, runtime sessions, worker handoffs, and process failures. Authorizing these actions requires tracking prior approvals, protected data accesses, and cumulative resource use. However, the relevant history depends on each policy's logical authorization scope, which may not align with runtime session or principal identities. Binding authorization state to a narrower scope fragments shared histories and may permit unauthorized actions, while binding it to a broader scope merges unrelated histories and may deny legitimate requests. To address this problem, we present \textsc{HistBound}, a framework for checking and enforcing authorization-history scopes. \textsc{HistBound} makes each policy's logical history owner explicit and verifies that monitored events, storage keys, and lifecycle transitions preserve the intended scope. It further applies domain scope invariants to identify cases where structurally consistent mappings violate the policy's intended business scope. At runtime, \textsc{HistBound} uses transactional gates to mediate external effects, coordinate concurrent reservations, and reconcile failures using authenticated provider evidence when available. We evaluate \system using a 2,304-episode benchmark, native agent SDKs, stateless MCP retry flows, policy-session bridges, LLM workloads, and multi-process fault injection. The results show that \textsc{HistBound} detects structural misconfigurations and the evaluated domain-scope errors while preventing unauthorized provider commits across the tested agent lifecycles.

## 114. Domain-Specific Attacks are Necessary for Measuring Agent Robustness

**Topics:** Perception & SLAM<br/>
**Authors:** Eman Maali, Matthew Wicker<br/>
**Submitted:** 2026-12-29 04:14 UTC<br/>
**arXiv:** [2612.45896](https://arxiv.org/abs/2612.45896)

Agent capabilities are benchmarked across diverse tasks and harnesses for a holistic evaluation, yet agent robustness is still largely evaluated using general-purpose harmful-query benchmarks. Further, adversarial attacks are developed and optimized against these general-purpose benchmarks, leading to a scenario in which both attacks and evaluations can miss the threat surfaces exposed by domain-specific deployments. We introduce CaveatBench, a novel agentic-commerce benchmark in which LLM shopping agents rank competing product listings and make purchases, mirroring real-world deployments while enabling fine-grained control over the adversarial threat model. Further, we propose a domain-informed evaluation that, instead of optimizing new attacks, applies strategies attackers already use in the domain: identifying the signals an agent treats as evidence of legitimacy and copying them across coordinated identities. Our systematic experiments show that even the strongest general-purpose attack changes shopping agents' product rankings in only 31.7% of targeted queries while domain-specific strategies change them in 72.5%. Moreover, general-purpose attacks rate Gemma-3-12B as more robust than Qwen2.5-1.5B (10.1% vs 55.2%), but a ring of coordinated storefronts that copies a competitor's listing reverses the order (72.5% vs 60.2%). Our findings suggest that, with platform help, an attacker could make the agent buy from a fraudulent ring in 81.5% of runs and cut purchases from the honest seller from 93.2% to 16.8%. We conclude with a forward-looking discussion mapping out how our domain-specific evaluation could be generalized beyond commerce.

## 115. ClaimPilot: An Agentic System for Auditable Healthcare Claims Anomaly Investigation

**Topics:** Perception & SLAM<br/>
**Authors:** Xiangyu Wen, Xuchen Li, Ronald Hagan, Ning Wang, Kaixiong Zhou<br/>
**Submitted:** 2026-12-29 04:12 UTC<br/>
**arXiv:** [2612.45895](https://arxiv.org/abs/2612.45895)

Healthcare claims fraud detection seeks to identify suspicious billing and prevent fraudulent payments. Graph-based methods capture relationships among healthcare entities, but anomaly scores alone do not provide interactive explanations, integrate billing statistics, time series, and policy text, or reveal recurring fraud patterns. We present ClaimPilot, an agentic system for auditable investigation of anomalous Medicare claims. The system builds a heterogeneous claims graph from public synthetic Medicare records and applies AHEAD and GAD-NR to identify anomalous entities. A large language model (LLM) agent coordinates four local explanation tools: detector attribution, statistical analysis, temporal analysis, and policy pattern mapping. Global concept rules summarize recurring detector behavior, while cross-view analysis checks whether complementary evidence supports a finding or suggests a legitimate explanation. Through natural-language conversations, domain experts can inspect supporting records and visualizations, test alternative explanations, and refine the investigation across multiple rounds. ClaimPilot assembles the findings into evidence-linked reports that help experts interpret anomalies and select claims for further review.

## 116. SchemaRUA: Bootstrapping and Re-Bootstrapping Motor Skills for Robot-Use Agents

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Dongze He, Qianqian Xu, Zitai Wang, Cong Hua, Qingming Huang<br/>
**Submitted:** 2026-12-29 03:53 UTC<br/>
**arXiv:** [2612.45878](https://arxiv.org/abs/2612.45878)

Embodied agents in changing environments need to learn motor skills from scratch, reuse earlier skills when conditions return, and redesign broken gaits without losing prior ones. Existing robot-use agents (RUAs) often rely on pre-built actions or edit one script in place, overwriting earlier skills and struggling with structural faults. Inspired by cognitive schemas, we introduce SchemaRUA, a two-timescale RUA framework that builds a library of local joint-control programs with a frozen foundation model and no between-stage resets. Local programs drive joints at hundreds of steps per second during each trial. Between trials, SchemaRUA tests saved programs on short calibration walks at zero new model calls, and rewrites and archives a new gait from fault-label-free motion reports only when stored skills fail. Across simulated quadruped, biped, and hexapod tasks from an empty library, SchemaRUA passes 951/960 five-phase quadruped trials and recovers 745/768 returning trials on replayed 20-phase histories (vs. 435/768 keeping the current program). Under a 10 ms delayed unpowered leg, rewriting outperforms fixed-template tuning (93.0% vs. 23.4%, exact pose), and iterative feedback reaches 92.2% with estimated pose and external scoring (+28.1 pp over independent drafts).

## 117. A Hydraulic Robotic Catheter with Embodied Contact Sensing for Endoluminal Navigation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Tinghua Zhang, Zihan Jia, Zhiying Li, Zewen Niu, Ruiyang Zhang, Bingyan Fang, Yifeng Li, Jarinyagon Chantawannakul et al.<br/>
**Submitted:** 2026-12-29 03:33 UTC<br/>
**arXiv:** [2612.45861](https://arxiv.org/abs/2612.45861)

Dexterous navigation in narrow and tortuous anatomical pathways requires both active steering and the perception of mechanical interactions with surrounding tissues. However, integrating these capabilities within slender robotic catheters remains challenging due to the limited space available for additional sensing and actuation components. Here, we present a hydraulic robotic catheter that integrates active distal steering and embodied contact sensing within a single hydraulic circuit. The catheter incorporates a dual-material bending actuator with an asymmetric stiffness distribution and a centrally located hydraulic chamber. Fluid injection generates directional bending, whereas contact-induced deformation during subsequent advancement produces measurable pressure changes after the steering input is released. This bidirectional fluid-structure coupling enables contact sensing without dedicated distal sensors. The fabricated 3-mm-diameter actuator achieved a maximum mean bending angle of 176.6°. Navigation experiments in a bronchial phantom demonstrated active branch selection and contact monitoring, with a pressure increase of 0.28 kPa observed during local actuator buckling. These results highlight the potential of embodied contact sensing for compact robotic catheters in endoluminal navigation.

## 118. Moodist: GPU Collectives as CPU-Driven Compiled Plans

**Topics:** Learning & Embodied AI<br/>
**Authors:** Vegard Mella, Thu Ngoc Le, Jacob Kahn<br/>
**Submitted:** 2026-12-29 02:01 UTC<br/>
**arXiv:** [2612.45769](https://arxiv.org/abs/2612.45769)

Modern deep learning workloads in large-scale pre-training and reinforcement learning (RL) are sharded over large GPU clusters with high-performance network fabrics. Communication remains a significant contributor to overall training overhead even with considerable attention paid to optimizing both software and hardware. High-performance computing (HPC) primitives for data transfer between accelerators are typically provided by collective communications libraries, which implement an established set of operations. We introduce moodist, a collective communications library that competes with and often outperforms leading libraries for NVIDIA GPUs. moodist uses zero-copy, CPU-driven orchestration, rail-aligned hierarchical collectives, compiled plans with on-the-fly kernel generation, and a lightweight runtime that can plan and execute communication via efficient coroutines. On GB300, moodist achieves geometric-mean speedups of 1.44-1.98x over NCCL's fastest mode per configuration, up to 4.98x, and transfers a 671B-parameter model in 0.5 s, 32x faster than PyTorch DTensor. moodist is open source and available for use at https://github.com/facebookresearch/moodist.

## 119. A Tutorial on Multi-Objective Optimization for Modern Machine Learning: Foundations, Recent Advances, and Emerging Applications

**Topics:** Learning & Embodied AI<br/>
**Authors:** Liuyuan Jiang, Zhen Qin, Peiyao Xiao, Zhiyao Zhang, Lisha Chen, Tianyi Chen, Chaosheng Dong, Kaiyi Ji et al.<br/>
**Submitted:** 2026-12-29 01:31 UTC<br/>
**arXiv:** [2612.45749](https://arxiv.org/abs/2612.45749)

Many machine learning systems must satisfy competing objectives. A recommender balances engagement against long-term satisfaction, while a language model may need to forget selected information without losing other capabilities. A weighted sum is a common starting point, but its weights can be costly to tune, and it can miss Pareto-optimal solutions on nonconvex fronts. This tutorial connects the geometry of Pareto optimality and stationarity to the design and analysis of multi-objective optimization algorithms for modern machine learning. We explain how scalarization, multiple-gradient methods, and preference-guided approaches select different trade-offs. We then examine how to reduce the cost of computing and combining objective gradients, how to coordinate updates when clients hold different data or objectives, and how to handle multiple objectives at either or both levels of a bilevel problem. Throughout, we relate algorithmic choices to their assumptions, computational costs, and convergence guarantees. Applications in ranking and recommendation, multilingual speech processing, wireless networking, language model unlearning, and reinforcement learning illustrate how problem structure shapes the choice of method.

## 120. Energy-efficient SDN routing with deep learning for data center networks

**Topics:** Motion Planning & Control<br/>
**Authors:** Jaime Lloret, Oscar Romero, Antonio Leon<br/>
**Submitted:** 2026-12-29 01:05 UTC<br/>
**arXiv:** [2612.45731](https://arxiv.org/abs/2612.45731)

The exponential growth of cloud storage services has led to a sharp increase in energy consumption across data center networks. To address this challenge, we propose a Software-Defined Networking (SDN)-based architecture focused on energy-efficient routing. The core of the system is a novel routing algorithm that combines Shortest Path First (SPF) principles with a deep learning decision module to dynamically select low-energy paths while maintaining quality of service. Network devices exchange status information using a custom extension of the OpenFlow protocol, allowing the SDN controller to make data-driven routing decisions based on real-time energy and performance metrics. The proposed architecture is validated through simulations and experiments on real network topologies, demonstrating energy savings under both synthetic and production-like traffic conditions. Experimental validation using both simulated and real network topologies shows that the proposed GMPC approach reduces energy consumption compared to standard OSPF routing, achieving energy savings of up to 7% in simulated mesh topologies and approximately 5% in real network environments, while maintaining QoS within acceptable thresholds.

## 121. What Survives Preemption? Validating LLM Post-Training Recovery Across Accelerators

**Topics:** Learning & Embodied AI<br/>
**Authors:** Loki Chen, Li Han, Tianyi Chen, Gregory B. Rehm, Hongye Xie, Song Yang, Mingfu Liang, Tej Choudhary et al.<br/>
**Submitted:** 2026-12-28 23:56 UTC<br/>
**arXiv:** [2612.45686](https://arxiv.org/abs/2612.45686)

A preempted LLM post-training job can wait minutes for GPUs while another pool has capacity. A checkpoint may load on available hardware even if the learner cannot tell which saved responses and teacher scores belong in its next update. We present NextUpdate, a system that validates which trainer state and in-flight work a learner can reuse in supervised fine-tuning (SFT), reinforcement learning with GRPO, and on-policy distillation. Its two-queue scheduler compares the work candidate victims could preserve, then revisits placement as pools offer capacity. An optional allocation rule checks whether the offered devices can sustain the job's original warm training rate. We evaluate NextUpdate on NVIDIA A100, H100 and GB200 GPUs, AMD MI350X, Google TPU v7 and MTIA Iris, with models up to 35B parameters. SFT met its quality targets on all four accelerator families. In five matched SFT restarts, one MI350X sustained 1.40 to 1.71 times the warm rate of one H100. In four paired H100 restarts, reusing completed rollouts shortened the mean time to train on all 64 outstanding groups by 28% relative to regeneration on the same engine. In three five-minute SFT trials with inputs prestaged and the home GPU unavailable for the first half, moving completed 48 updates versus 16 by waiting in each trial.

## 122. How Much Context Do 3D Object Detectors Need? An Oracle-Based Sensitivity Analysis

**Topics:** Perception & SLAM<br/>
**Authors:** Gregorio F. Azevedo, Tiago A. Almeida<br/>
**Submitted:** 2026-12-28 23:14 UTC<br/>
**arXiv:** [2612.45651](https://arxiv.org/abs/2612.45651)

Modern LiDAR-based 3D object detection operates on increasingly dense point clouds, where background regions dominate the data, imposing a massive, often redundant computational burden. Our spatial analysis of the nuScenes dataset reveals that over 90\% of points belong to background classes, which typically contribute zero value to bounding box localization. By leveraging pointwise semantic ground-truth annotations, we isolate the intrinsic impact of spatial context on deep perception stacks. We subject six distinct pillar- and voxel-based architectures to a clean-slate evaluation in fully filtered environments, alongside a controlled analysis of spatial context scaling to measure background dependence. Our empirical findings uncover a sharp architectural asymmetry: while pillar-based frameworks achieve the highest absolute gains in detection accuracy (up to $\mathbf{+28.8\%}$ mAP), voxel-based detectors exploit spatial sparsity to secure dramatic computational savings, slashing complexity by up to $\mathbf{50.7\%}$ GFLOPS. Furthermore, we track end-to-end carbon footprints, demonstrating an $\mathbf{81.5\%}$ drop in estimated $\mathbf{CO_{2}}$ emissions for localized inference. This systematic exploration maps the trade-offs among geometric detail, localized context, and system latency, providing foundational insights for designing next-generation 3D object detectors. The source code for our experiments is publicly available at https://github.com/UFSCar-LaSID/bg_gt_filter.

## 123. Carving out Control Code: Automated Identification of Control Software in Autopilot Systems

**Topics:** Navigation & Autonomy<br/>
**Authors:** Balaji Balasubramaniam, Iftekhar Ahmed, Hamid Bagheri, Justin Bradley<br/>
**Submitted:** 2026-12-28 22:25 UTC<br/>
**arXiv:** [2612.45623](https://arxiv.org/abs/2612.45623)

Cyber-physical systems interact with the world through software controlling physical effectors. Carefully designed controllers, implemented as safety-critical control software, also interact with other parts of the software suite, and may be difficult to separate, verify, or maintain. Moreover, some software changes, not intended to impact control system performance, do change controller response through a variety of means including interaction with external libraries or unmodeled changes only existing in the cyber system (e.g., exception handling). As a result, identifying safety-critical control software, its boundaries with other embedded software in the system, and the way in which control software evolves could help developers isolate, test, and verify control implementation, and improve control software development. In this work we present an automated technique, based on a novel application of machine learning, to detect commits related to control software, its changes, and how the control software evolves. We leverage messages from developers (e.g., commit comments), and code changes themselves to understand how control software is refined, extended, and adapted over time. We examine three distinct, popular, real-world, safety-critical autopilots -- ArduPilot, Paparazzi UAV, and LibrePilot to test our method demonstrating an effective detection rate of 0.95 for control-related code changes.

## 124. When Offline Evaluation Picks the Wrong In-Context Agent

**Topics:** Perception & SLAM<br/>
**Authors:** Bahiskara Ananda Arryanto<br/>
**Submitted:** 2026-12-28 22:18 UTC<br/>
**arXiv:** [2612.45616](https://arxiv.org/abs/2612.45616)

Agents that learn in context, including AI scientists, are often evaluated offline, where each candidate reads a fixed history collected by someone else and is scored on its next decision. Once deployed, however, it must act in closed loop and read its own trajectories. We ask when such fixed-history evaluation still picks the best deployed agent, and show that it can fail even when its rankings look highly reliable. Offline tests measure how well an agent uses given evidence, not whether it collects informative evidence or reads its own noisy histories accurately. We formalize this closed-loop gap, split it into missing evidence and misread evidence, and bound it by how far the agent's own histories diverge from the logged ones. Across four settings, offline selection can fail under identifiable conditions. In one of three BoxingGym environments (peregrines), the LLM picked by our fixed-history variant (Qwen3 32B) incurs 1.7 times the error of the online pick (Phi-4) on 300 new tasks for this pair. In a constructed Dark Room task, an offline-picked Decision-Pretrained Transformer loses 0.51 more (0-1 scale) because it rarely explores the rare-goal region (7% of rare tasks). Fine-tuned LLMs on fault localization show a 0.24 gap across all six seeds, though below the corrected significance bar. By contrast, 15 off-the-shelf open LLMs and a bandit pool show no failure (gaps at most 0.03). Replaying an adaptive online check, successive halving at 10% of full online evaluation cost, avoids the fault-localization failure and picks a near-best agent.

## 125. Rootstock-1B: Training a 1B Language Model from Scratch on One Consumer GPU

**Topics:** Learning & Embodied AI<br/>
**Authors:** Chad A. Capps<br/>
**Submitted:** 2026-12-28 21:29 UTC<br/>
**arXiv:** [2612.45579](https://arxiv.org/abs/2612.45579)

We report the complete training of Rootstock-1B, a 1.084B-parameter English and Python language model, on a single RTX 3090 over about six months. A 681M-parameter model was pretrained on 39.8B tokens, grown in depth to 1.084B parameters and trained on 6.8B more, then given supervised fine-tuning and reinforcement learning with verifiable rewards. The whole project, including evaluations, discarded runs and data generation, used 2,689 GPU-hours and about 1,548 kWh. At every stage we tried to select high-quality data sources, and we document what was chosen, what was checked and what was rejected; we ran no data ablations, so we do not claim these choices caused the results. At about 46.6B training tokens the base model scores above Pythia-1B and OLMo-1B checkpoints with the same token count on eight of ten tasks, and a control taken before learning-rate decay shows that part of this lead does not depend on the final decay. The chat model is competitive with 1.5-1.7B open models on function calling and passage-grounded question answering but well behind them on math, code and unseen instruction constraints. We report the failed runs alongside the successful ones, including a reinforcement-learning run that collapsed and another that drifted past our quality gates.
