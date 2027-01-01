# Robotics arXiv Daily Digest · 2027-01-01

**129 new robotics-relevant papers** · Source: arXiv · Dates in UTC

This digest searches recent submissions in `cs.RO`, `eess.SY`, `cs.AI`, `cs.CV`, and `cs.LG`, then selects papers whose title or abstract matches robotics topics.

## 1. CarryMPC: CBF-Based Nonlinear MPC for Cooperative Humanoid Loco-Manipulation

**Topics:** Manipulation & Grasping, Motion Planning & Control, Navigation & Autonomy, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Ruturaj S. Sambhus, Dohyeon Kim, Kaveh Akbari Hamed<br/>
**Submitted:** 2026-12-31 18:18 UTC<br/>
**arXiv:** [2612.51062](https://arxiv.org/abs/2612.51062)

This paper presents CarryMPC, a nonlinear model predictive control (NMPC) framework based on control barrier functions (CBFs) for cooperative loco-manipulation by two humanoid robots carrying a shared payload with both hands. The robots and payload are modeled as a networked kinematic system with rigid grasp constraints, which the proposed discrete-time model preserves exactly. Using only a payload reference, a centralized NMPC coordinates the pelvis and hand motions of both robots, while CBFs promote obstacle avoidance for the payload, hands, and bases, as well as feasible arm postures. Local reinforcement learning-based whole-body controllers track the resulting commands. Experiments on two Unitree G1 humanoids demonstrate undisturbed payload tracking with mean horizontal errors below 2.5 cm, recovery from strong pushes, and transportation over, under, and around obstacles without a path planner. The NMPC achieves a success rate of 75% over 20 random obstacle layouts in simulation, compared with 10% for a one-step CBF-based quadratic program, with an 89% reduction in average RMS payload position error. Simulation ablation studies show the role of the main CBF types and demonstrate robustness to unmodeled payloads of up to 8 kg and command delays of up to 200 ms. The formulation also extends to three humanoids in simulation.

## 2. DexTactile-Harness: Visuotactile In-Context Learning for Dexterous Manipulation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Shuaijie Li, Zezhi Liu, Jiaxing Yin, Hanqian Luo, Deyun Qin, Yupeng Zhou, Yongchun Fang<br/>
**Submitted:** 2026-12-31 09:08 UTC<br/>
**arXiv:** [2612.50100](https://arxiv.org/abs/2612.50100)

Visual demonstrations show how a robot hand moves, but the fingers often obscure where they touch an object. Tactile feedback reveals changes in contact, yet their meaning depends on the task stage. A drop in fingertip force may signal a failing grasp during a lift or a deliberate release after placement. Can a multimodal agent use visuotactile demonstrations to decide when and how to respond to live tactile feedback? We introduce DexTactile-Harness, a framework for visuotactile in-context learning with closed-source multimodal agents. An offline agent analyzes synchronized images, tactile readings, and actions from demonstrations to link contact patterns to task stages. It encodes these patterns in a task package of instructions, references, and tools. During execution, the online agent can consult the package to interpret live tactile feedback and plan its next actions. Under the same standard control-step limit per task, our method achieves 88.5% success on 78 Bench2Dex episodes, compared with the 25.6% reported by RoboRSI. On 220 matched episodes across 11 selected contact-rich DexJoCo2 tasks, we achieve 90.5% success versus 87.3% for visual in-context learning.

## 3. DexFacet: Capability-Factored Learning for Long-Horizon Bimanual Dexterous Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Zhaoyan Qian, Yanan Zhou, Jinhe Tang, Ruixiao Dai, Weiming Zhi<br/>
**Submitted:** 2026-12-31 02:20 UTC<br/>
**arXiv:** [2612.49599](https://arxiv.org/abs/2612.49599)

Long-horizon bimanual dexterous manipulation requires bimanual coordination of the arms, dexterous control of the fingertips, and task reasoning about task progress. However, a policy learns only what its supervision contains, and each kind of supervision covers only part of these capabilities. Imitation learning reproduces demonstrated coordination but not the in-hand motion that teleoperation fails to show. Reinforcement learning (RL) discovers such motion yet explores a long task poorly. A language-model agent reasons about goals but cannot control the fingers. We hypothesize that assigning each capability to the supervision able to supply it completes tasks that no single kind completes alone. We introduce DexFacet, a capability-factored learning (CFL) paradigm. The agent gives each hand a goal in every stage, imitation learns the demonstrated coordination, and local RL learns the in-hand motion that one hand is missing. On a real robot, DexFacet performs cube brushing, barcode scanning and screwing by alternating imitation and local RL policies.Project website: https://aus.bot/research/dexfacet/

## 4. EchoLoco: Adapting Kinematic Motion Planners to Pre-Trained Humanoid Whole-Body Controllers

**Topics:** Motion Planning & Control, Perception & SLAM, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Siyuan Fan, Weijie Dong, Lijuan Ma, Xuefeng Lu, Fei Shi, Ling Liu, He Wang<br/>
**Submitted:** 2026-12-31 10:22 UTC<br/>
**arXiv:** [2612.50194](https://arxiv.org/abs/2612.50194)

Pairing a kinematic motion planner trained on human motion data with a pre-trained whole-body tracking controller, or tracker, gives humanoids natural gaits, but the tracker does not execute the plan exactly. Their tracking errors accumulate into drift and differ between trackers. Existing remedies fine-tune the planner or the tracker with reinforcement learning (RL) in simulation for every new tracker, or rely on external localization. We present EchoLoco, which adapts a single planner to a given tracker without modifying either network. The planner is conditioned on the remaining heading and a bounded pose error and is trained on kinematic data alone, enabling natural pivot turns to a target angle and drift recovery at the commanded speed. For each tracker, an execution model learned from short simulation rollouts predicts the realized planar displacement from the queued reference and joint-state feedback. It serves as proprioceptive odometry at deployment and supplies gradients to train a command correction policy that rescales the planner's input command. Across three trackers in simulation, EchoLoco reduces translational drift by 54% to 76% relative to odometry from the planned kinematic reference and attains the lowest translational drift among all compared methods, including RL fine-tuning of the planner or the tracker, without new simulation rollouts. On the tracker with the strongest yaw under-tracking, it reduces turn heading error by 42% relative to ground-truth pose feedback. Onboard a Unitree G1, it runs in real time and reduces drift relative to open-loop and inertial odometry baselines.

## 5. Heterogeneous Multi-Robot Air-Ground Collaborative SLAM

**Topics:** Perception & SLAM, Navigation & Autonomy, Multi-Robot Systems<br/>
**Authors:** Haichuan Li<br/>
**Submitted:** 2026-12-31 08:56 UTC<br/>
**arXiv:** [2612.50084](https://arxiv.org/abs/2612.50084)

Aerial and ground robots explore scenes from complementary sides: UAVs cover large areas quickly and look over buildings and canopy, while UGVs move under the trees and along the facades. A team that combines them maps large sites faster and more completely than either kind of robot alone, provided that all robots build one global map. Collaborative SLAM merges the robots' maps through inter-robot loop closures, places that different robots recognize as the same. Between UAVs and UGVs this recognition is the hard part, because the same object looks entirely different from the two viewpoints: a tree is a crown from 25\,m above and a trunk from the street, a building a roof for one robot and a facade for the other. The robots fail to agree that they have seen the same place, or agree on the wrong one, and a single wrong loop corrupts the shared map. We observe that, although the two views differ almost everywhere, they share the top layer of a scene: wherever a structure rises above the ground, the ground robot sees it from below and the UAV from above. \name{} is a heterogeneous multi-robot collaborative LiDAR SLAM system built on this observation. Each robot runs its own local SLAM; every robot communicates with every other robot and searches its submaps for loops with a training-free detector that describes and verifies places by their top layer, on submaps of both robots, confirmed by the querying robot's neighboring keyframes; and one pose graph merges all robots, without any initial guess of their relative poses. In simulation and in real-world experiments, \name{} finds inter-robot loops between UAVs and ground robots where existing place recognition finds almost none, and merges a team of two UAVs and two ground robots into one consistent map without a single wrong loop.

## 6. QR-DOV: A DeepONet-Aided Unscented Kalman Filter for Quadrupedal Robot Navigation

**Topics:** Navigation & Autonomy, Humanoids & Legged Robots<br/>
**Authors:** Gal Versano, Itzik Klein<br/>
**Submitted:** 2026-12-31 08:14 UTC<br/>
**arXiv:** [2612.50035](https://arxiv.org/abs/2612.50035)

Legged robots often operate in environments where GNSS is unavailable (such as indoors or underground) and where other sensors, such as cameras and LiDAR, suffer from degraded performance due to challenging operational conditions (e.g., darkness, dust, or high dynamics). Under these conditions, navigation relies solely on inertial sensors and leg odometry. In the latter, velocity measurements are corrupted by contact detection errors, foot deformation, and kinematic model inaccuracies, causing position error to accumulate with traveled distance. To enhance leg odometry performance, we propose QR-DOV, a DeepONet-aided framework that provides velocity updates to the navigation unscented Kalman filter without using external sensors. The branch network encodes a window of joint states, foot contacts, and inertial measurements, and the trunk network encodes the time within the window, so the network represents the body velocity as a continuous function of time. The network is trained with a window-end Sobolev loss, which matches both the velocity and its acceleration at the end of the window, and a velocity constraint sets the lateral and vertical velocities to zero when they are small. To further improve the performance, we employ velocity constraints. We evaluate our approach on two different datasets, with over 244 minutes and 5.6km of real-world recordings, using cross-validation in which the test data are never seen during training. Our approach reduces the position error by 43.9% compared with leg odometry and by 26.5% compared with a learning-based neural measurement network. These results show that by removing the dependency on external perception, our approach preserves navigational reliability under severe environmental degradation, where standard sensing pipelines become unreliable.

## 7. DexGenTransfer: Cross-Embodiment Dexterous Grasp Generation with Training-Free Interaction Adaptation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Junhao Wang, Jianshu Hu, Shuguang Li, Xiao Li, Yutong Ban<br/>
**Submitted:** 2026-12-31 04:20 UTC<br/>
**arXiv:** [2612.49752](https://arxiv.org/abs/2612.49752)

Cross-embodiment dexterous grasping requires accommodating morphological differences among different robotic hands. Existing methods are often tied to a specific hand or require hand-specific training, limiting their applications on new hands. We present a cross-embodiment grasp generation framework named DexGenTransfer that uses hand Model with Articulated and Non-rigid defOrmations (MANO) as a canonical hand representation. Given a partial object point cloud, a conditional variational autoencoder (CVAE) with a diffusion decoder generates a MANO grasp. A training-free adaptation pipeline transfers it to a target hand through semantic-landmark fitting and finger-level contact refinement. Across four object datasets and five robotic hands, DexGenTransfer achieves competitive static grasp quality and consistently higher grasp-and-lift success rate than hand-specific baselines, with the best hand reaching an average success rate of 72.10%. We further show that DexGenTransfer enables zero-shot transfer of a gripper policy trained on a single cracker box to 24 unseen objects. Real-robot experiments further demonstrate training-free deployment, achieving a grasp success rate of 76%.

## 8. TANDEM: An MLLM-Guided Policy for Tactile-Informed Manipulation Beyond Demonstrations

**Topics:** Manipulation & Grasping<br/>
**Authors:** Chang Su, Shuhe Huang, Zeyu Xia, Xiaolong Liu, Ranyi Yu, Dangdang Li, Chenyang Guo, Yifei Zhan et al.<br/>
**Submitted:** 2026-12-31 18:22 UTC<br/>
**arXiv:** [2612.51071](https://arxiv.org/abs/2612.51071)

General-purpose multimodal large language models (MLLMs) offer spatial reasoning for manipulation beyond task demonstrations, unlocking new opportunities to generalize the fine-grained control capabilities of learned tactile policies. However, combining these capabilities requires resolving two challenges: direct MLLM corrections can introduce configurations unfamiliar to the execution policy, and high-level spatial guidance leaves contact-dependent actions unspecified. We introduce TANDEM, an MLLM-guided policy that aligns high-level guidance with learned manipulation skills and refines its execution through tactile feedback. Our goal-conditioned coordination mechanism enables the execution model to adapt MLLM-generated end-effector goals according to their confidence and its learned manipulation skills. To ground this guidance in physical contact, we jointly predict actions and future contact changes, using tactile feedback to refine actions as contact evolves. Across five tactile-dependent real-world tasks involving fragile objects, liquids, and tools, TANDEM achieves 58% average success under out-of-distribution conditions, compared with 32% for direct MLLM control and 2% for the strongest non-MLLM baseline. It also achieves the highest average in-distribution success of 80%, ranking first or jointly first on four of five tasks. Ablation studies on fine-grained tool manipulation show that TANDEM achieves 60% task success compared with 30% for a propose-and-select strategy and 20% for either model alone. In fragile-object manipulation, online tactile feedback doubles task success from 40% to 80%.

## 9. Beyond Task Routing: Conditional Feasible Motion Families for Humanoid Locomotion

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Xiaoyu Xu<br/>
**Submitted:** 2026-12-31 10:44 UTC<br/>
**arXiv:** [2612.50214](https://arxiv.org/abs/2612.50214)

Humanoid locomotion on mountain trails remains challenging because a swing that clears one step can leave the robot unable to reach the next foothold. We present a learning-based framework for all-terrain humanoid locomotion that selects motions according to their predicted effects on successive supports. A conditional feasible motion family captures which closed-loop trajectories complete a route for a given body state, terrain geometry, and command. Coordinate-conditioned supervision preserves distinct swings during policy transfer. Trained on paired executions, our selectors use depth and proprioceptive histories to predict which swing or expert will sustain walking beyond the obstacle. In simulation, changing the approach velocity can reverse which swing succeeds on the same terrain. Lateral foot placement also recovers routes missed by varying swing amplitude alone. In outdoor trials with online swing selection and scheduled expert handoff, a Unitree G1 climbed and descended stairways on Mount Tai, negotiated uneven stone steps, and traversed paved slopes. These results highlight the importance of anticipating stability after touchdown when selecting a motion for uneven terrain.

## 10. Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving

**Topics:** Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Parthib Roy, Wesley Maia, Ross Greer<br/>
**Submitted:** 2026-12-31 06:45 UTC<br/>
**arXiv:** [2612.49912](https://arxiv.org/abs/2612.49912)

Real-world driving data in wildfire smoke are scarce, and testing in these conditions puts drivers at risk. We introduce a closed-loop benchmark in NVIDIA Isaac Sim that pairs clear air with simulated smoke across 18 driving scenarios. These include sharp curves, stalled vehicles, oncoming traffic, and pedestrians. We also generate paired videos with Cosmos-Transfer 2.5. We evaluate seven open driving models and openpilot. Six of the eight systems have a lower Driving Score under smoke, but several failures occur even in clear air. For example, ReCogDrive comes to a near stop without a collision in all 54 clear runs, illustrating how collision counts can conceal premature stalling. To test whether lane information in frozen model representations can improve predicted trajectories, we introduce Lane-Probe Pull (LPP). LPP estimates lateral offset and heading error from hidden states and uses them to correct trajectory curvature. Across 17 scenarios, LPP reduces mean lateral drift for Alpamayo 1.5 by 85.7% in clear air and 83.5% under smoke. For Alpamayo 2 Edge under smoke, drift falls by 62.5%, yet runs with collisions increase from 8 to 24 out of 51. Better lane centering can therefore coincide with more collisions. Code, simulation environments, and a four-camera dataset of 80 driving scenes in clear air and simulated smoke are available at https://github.com/Mi3-Lab/driving-through-weather.

## 11. OccluAfford: Structure-Aware Affordance Learning for Deformable Object Manipulation under Self-Occlusion

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Wanjun Jia, Kang Li, Chunting Wang, Fan Yang, Zijie Mai, Wenrui Chen, Hui Zhang, Kailun Yang et al.<br/>
**Submitted:** 2026-12-31 08:07 UTC<br/>
**arXiv:** [2612.50029](https://arxiv.org/abs/2612.50029)

Deformable objects exhibit high degrees of freedom, complex deformations, and frequent self-occlusion during multi-stage manipulation. For relatively large cloth objects, self-occlusion obscures potential grasp regions and their spatial relationships, challenging single-view affordance perception and evaluation. To address these challenges, we propose OccluAfford, a structure-aware affordance learning framework for two-stage grasp point localization and optimization under self-occlusion. First, we integrate randomized deformation generation, programmatic demonstrations, and task outcome feedback to automatically construct a multiview manipulation dataset without manual pointwise annotations. Second, we construct a global structural response field using sparse task-relevant 3D keypoints and their spatial relationships, and distill complementary cross-view structural information into single-view representations to enhance grasp affordance perception under self-occlusion. Furthermore, an action-conditioned candidate grasp optimization strategy leverages task outcomes and demonstration-guided geometric preferences to improve grasp point selection under complex deformations. Experiments on tablecloths and garments demonstrate that, under more severe self-occlusion during second grasping, OccluAfford reduces localization error by an average of 11.5% and improves localization success rates by 8.71 percentage points on average compared with the baseline. Real-world experiments on a Unitree G1-D robot further demonstrate the feasibility of our method. The project page is available at https://occluafford.github.io.

## 12. SnakeVLA: A Vision-Language-Action Model for Snake Robots

**Topics:** Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Yongdong Wang, Yuya Shimizu, Yusheng Wang, Jiaxu Wu, Tetsushi Kamegawa, Yuichiro Toda, Wei Wu, Shengbo Eben Li et al.<br/>
**Submitted:** 2026-12-31 14:28 UTC<br/>
**arXiv:** [2612.50583](https://arxiv.org/abs/2612.50583)

Vision-Language-Action (VLA) models for wheeled, legged and aerial robots generally assume a base that carries the camera and follows a velocity command. Snake robots, which can enter narrow spaces in collapsed buildings, have no such base, and their joints swing the camera during locomotion. In this paper, we present SnakeVLA, the first VLA model for snake robots. A vision-language model trained from the low viewpoint of the snake robot finds the target of a natural language instruction in the image of the head camera. The target is expressed with respect to the axis of the whole body, which compensates for the swing of the camera, and a single whole-body policy moves all joints toward it. We also present RubbleRoom, a dataset of 7,198 intact and collapsed indoor scenes with people. In held-out houses of RubbleRoom, SnakeVLA reaches the target person in 64.8% of the trials, compared with 35.1% when the vision-language model is not fine-tuned and 2.9% for the best of four existing vision-language navigation models. SnakeVLA is trained entirely in simulation and is successfully transferred zero-shot to a real snake robot.

## 13. ARMS: Alarm-triggered Routing with Matched Supervision for Frozen Vision-Language-Action Policies

**Topics:** Manipulation & Grasping, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Jianyu Chen, Chenyang Jiang, Junyu Long, Guoying Sun, Yandong Guo, Yiren Zhao, Ziyang Rao, Yiling Wu et al.<br/>
**Submitted:** 2026-12-31 11:19 UTC<br/>
**arXiv:** [2612.50263](https://arxiv.org/abs/2612.50263)

Frozen vision-language-action (VLA) policies exhibit complementary strengths across stages of a manipulation rollout. However, a failure configuration can challenge both policies, leaving a simple handoff ineffective. Our key insight is to compare candidate policies at the post-recovery state that corrective intervention actually produces, where the next VLA must resume control. We present ARMS (Alarm-triggered Routing with Matched Supervision), which couples bounded VLM-based recovery with matched counterfactual supervision to route frozen VLA policies. SAFER-accel combines SAFE and accel into a joint failure alarm. During execution, SAFER-accel detects impending failures and triggers Specific-Memory-Augmented-GPT (SMAG) recovery, which grounds numerical end-effector corrections in hierarchically retrieved demonstrations under a fixed GPT chunk budget. To select the next VLA, we train a dual-head gain router on repeated retain and switch continuations forked from identical post-recovery states, comparing candidates under the same recovery realization. Across 2,500 rollouts on RoboCasa365 and 2,000 on LIBERO-Pro, ARMS achieves 52.44% and 58.70% pooled success, respectively. It outperforms the strongest standalone VLA by 6.84 and 4.95 percentage points, and the initial-owner baselines by 12.40 and 12.55 points, respectively. A dual-arm humanoid deployment using progress-based post-recovery routing achieves 71.67% success across three real-world tasks, surpassing standalone $π_{0.5}$ and $π_0$ by 5.00 and 10.00 percentage points, respectively.

## 14. KalmanAgent: Prediction and Update for Autonomous Dynamic Robotic Manipulation

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Qijin Song, Weibang Bai<br/>
**Submitted:** 2026-12-31 10:53 UTC<br/>
**arXiv:** [2612.50234](https://arxiv.org/abs/2612.50234)

General-purpose robotic agents face significant end-to-end latency when performing dynamic manipulation, spanning from target observation capture to gripper closure. Targets move continuously throughout perception, reasoning, and execution, so grasps planned from stale observations frequently fail. This creates a core decision challenge for the agent, which needs to judge both when to acquire additional observations and when to commit to interception. We introduce KalmanAgent, a training-free framework that adapts the prediction and update principle of Kalman filtering to a frozen general-purpose agent. The framework builds on two complementary mechanisms. An independent check validates saved forecasts against fresh observations before model update. Adaptive sampling adjusts observation density based on prediction uncertainty. Experiments in a continuous physics simulation show substantial performance improvements over a strong agent baseline across 16 motion-speed conditions. Ablation studies confirm that both independent checking and adaptive sampling drive performance gains, with the largest margins at higher target speeds. Real-world validation on a quadruped manipulator further demonstrates the approach on physical hardware.

## 15. PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies

**Topics:** Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Yuhao Wei, Ze Xu, Delin Ouyang, Chen Yang, Rende Cheng, Yingchen Wang, Jie Li, Gang He et al.<br/>
**Submitted:** 2026-12-31 15:44 UTC<br/>
**arXiv:** [2612.50734](https://arxiv.org/abs/2612.50734)

World-action models (WAMs) leverage scenario prediction to provide flow-matching action experts with rich spatiotemporal priors for end-to-end autonomous driving. However, existing WAMs entangle scene conditioning and policy exploration with action-level noise and stochastic transitions, yielding redundant, noise-sensitive world features and limited, inefficient exploration for one-step planners. We train PolarFlow, a one-step planner, with world-guided RL that combines attraction and repulsion in control space. It aggregates multi-view dynamics into compact scene registers and injects these world representations into action generation via asymmetric joint attention and adaptive layer normalization. During training, ExploreNet queries the same registers to guide joint sampling of longitudinal acceleration and yaw rate sequences, generating a group of candidate trajectories per scene for RL. One-step reinforcement flow distillation maps signed advantages derived from intra-group reward differences to a single velocity target. This target jointly updates the world model and planner, steering the policy toward higher-reward maneuvers and away from lower-reward ones. Trained solely on NAVSIM, PolarFlow generates a single trajectory in one step, scoring 93.76 PDMS and 93.00 EPDMS on navtest. It also sets the state of the art in zero-shot planning on nuScenes and in closed-loop driving on HUGSIM and WorldEngine. Code is available at https://github.com/wyh-autonomy/PolarFlow.

## 16. PoseAdapt: Pose-Conditioned Action Policy Learning with Test-Time Adaptation for Robotic Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Jian Liu, Shujuan Chen, Jian Xiao, Junyao Song, Yuchang Zhu, Na Zhao<br/>
**Submitted:** 2026-12-31 15:21 UTC<br/>
**arXiv:** [2612.50682](https://arxiv.org/abs/2612.50682)

Imitation learning has shown strong potential for robotic manipulation, yet its deployment remains limited by insufficient geometric guidance and poor robustness to distribution shifts. Existing 3D visuomotor policies typically generate action chunks directly from the current scene point cloud, without an explicit manipulation-relevant condition that captures the global geometric relationship between the robot and target objects. Consequently, locally plausible predictions may lead to globally unstable action trajectories. Moreover, collecting real-world demonstrations is costly, and the resulting training data often cover only a narrow range of robot-object configurations, causing substantial performance degradation under out-of-distribution evaluation. To address these limitations, we propose a pose-conditioned visuomotor policy with test-time adaptation. Our framework first estimates object-centric 6DoF poses as a sparse yet critical geometric representation, which are then injected into the visuomotor policy as explicit conditions, providing task-relevant guidance on where to manipulate and promoting geometry-aware action generation. During deployment, we further adapt the policy online through test-time optimization, enabling it to accommodate unseen robot-object configurations and environmental variations. Extensive benchmark tests and real-world robotic manipulation demonstrate improved accuracy and robustness during action generation. Project Page: https://cnjianliu.github.io/PoseAdapt/.

## 17. StateKV: Visibility-Aware KV Cache Management for Vision-Language-Action Policies

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Xuji Zhang<br/>
**Submitted:** 2026-12-31 15:09 UTC<br/>
**arXiv:** [2612.50662](https://arxiv.org/abs/2612.50662)

We study bounded visual memory for history-dependent Vision-Language-Action (VLA) manipulation in simulation on RoboMME. On RoboMME, the released uniform frame-sampling baseline (FrameSamp+Modul) retained a relevant evidence frame in 356 of 388 test failures outside InsertPeg, yet still chose the wrong object in 277 of 278 validation failures across eight selection tasks and dropped from 65.7% to 20.6% under a 300-step static wait. We propose StateKV, a visibility-aware key-value (KV) cache manager that bounds the active memory payload exposed to the policy reader. StateKV stores pre-occlusion visual keys and values by image grid cell in a spatial state table, updates entries online under occlusion, cover motion, and reappearance, and records arm motion in a separate change-triggered event log read through the standard modulator. Base-camera patches attend to their spatially indexed table entries through zero-initialized rank-16 adapters trained end-to-end on action loss alone. At 512 active slots on RoboMME, StateKV solved 455 of 800 test episodes (56.9%) versus 364 (45.5%) for the locally evaluated FrameSamp+Modul checkpoint (+11.4 points, 95% CI [7.9, 14.9]), and reached 55.4% with 128 slots compared with 44.5% published for 512-slot FrameSamp+Modul. Improvements are largest on object permanence (+59.0 points, 83.5% vs. 24.5%) and visual reference (+9.0 points), while across seven test tasks with a 300-step static wait, StateKV maintained 65.7% accuracy versus 22.6% for FrameSamp+Modul.

## 18. Real-Time Stereo Visual Odometry with Learned Stereo Edges on Sparse Patches

**Topics:** Perception & SLAM, Humanoids & Legged Robots<br/>
**Authors:** Tolga Demirdal, Bora Güneş, Arda Alnıak, Afşar Saranlı, M. Mert Ankaralı, Sinan Kalkan, A. Aydın Alatan<br/>
**Submitted:** 2026-12-31 14:27 UTC<br/>
**arXiv:** [2612.50580](https://arxiv.org/abs/2612.50580)

Deep Patch Visual Odometry (DPVO) has shown that tracking a sparse set of image patches with a recurrent network yields accurate camera motion at a fraction of the cost of dense optical flow. As a monocular method, however, it cannot recover metric scale. In this paper, we present OGAM-VO, a learned stereo visual odometry system that extends sparse patch tracking to a calibrated stereo pair. For each patch, we introduce a single additional correspondence in the right image of the same stereo pair, which makes metric scale and patch depth observable without camera motion. Previous systems obtain this correspondence either with a network trained on monocular video or with a matching step outside the network. In contrast, we design and train the recurrent update operator for this stereo correspondence. The operator encodes the correlation along the epipolar line with a dedicated encoder, aggregates stereo and temporal information for each patch, and is trained on synthetic stereo sequences through a differentiable bundle adjustment. With a single network trained only on synthetic images, OGAM-VO achieves a mean scale error below 0.6% on sequences recorded with a car, a legged robot, an aerial vehicle, and a handheld rig. It obtains a mean absolute trajectory error of 0.166 m on 16 legged-robot sequences of M3ED and 1.09 m on KITTI 00-10. On an NVIDIA Jetson AGX Orin, it runs in real time on all four evaluated datasets.

## 19. FlowTether: Online Policy Distillation for Flow-Matching Vision-Language-Action Models under Nested Drift

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Jingliang Gu<br/>
**Submitted:** 2026-12-31 14:04 UTC<br/>
**arXiv:** [2612.50536](https://arxiv.org/abs/2612.50536)

Online policy distillation transfers manipulation skills from large vision-language-action (VLA) teachers into compact students during interaction, yet flow-matching VLAs suffer from nested drift across two coupled clocks: local errors in the inner continuous-time denoising loop compound across multi-step integration and cascade through the outer physical control loop into state drift and stalled rollouts. We propose FlowTether, an online policy distillation framework that pairs dual-scale continuous supervision with regulated rollout collection without modifying the student architecture or native multi-step sampler. Within each recorded decision, FlowTether matches student and teacher velocities at continuous times sampled uniformly across every Euler interval and complements this with shared-noise full-chain action alignment. Across rounds, cosine-decayed teacher intervention stabilizes early long-horizon rollouts, while causal timeout-tail truncation removes repetitive failed segments. Evaluated autonomously without teacher intervention, FlowTether raises SmolVLA-0.45B from 81.15% to 97.30% on LIBERO, matching the 3.35B $π_{0.5}$ teacher, from 2.534 to 4.514 on unseen CALVIN-D, recovering 95.6% of teacher performance, and from 61.7% to 80.0% across three real-world AgileX Piper tasks. It also scales to SmolVLA-0.24B and reduces peak inference memory by $7.7\times$ to $19.2\times$ with zero deployment overhead.

## 20. Real-Time Minimal Risk Maneuver Planning for Autonomous Driving on Embedded Hardware

**Topics:** Motion Planning & Control, Navigation & Autonomy<br/>
**Authors:** Korbinian Moller, Lucas Jürgens, Marvin Seegert, Johannes Betz<br/>
**Submitted:** 2026-12-31 13:57 UTC<br/>
**arXiv:** [2612.50522](https://arxiv.org/abs/2612.50522)

Runtime failures in motion planning pipelines remain a critical challenge for the safe operation of the Autonomous Driving (AD) system. While runtime safeguarding and Online Verification (OV) approaches can detect invalid or missing planning outputs, they typically remain passive and do not provide an active response once a fault is detected. This paper presents an embedded backup planning system that combines runtime supervision with active Minimal Risk Maneuver (MRM) planning. The proposed system executes independently of the nominal AD stack on dedicated embedded hardware running a Real-Time Operating System (RTOS). A Supervisor continuously monitors incoming trajectories and detects invalid outputs or timing violations. Upon fault detection, a sampling-based fallback planner generates a safe maneuver. Our system is integrated into a state-of-the-art open-source AD framework based on ROS 2. Experimental results demonstrate reliable execution of safety-oriented MRMs, including controlled evasive maneuvers, with minimal execution-time jitter and a bounded worst-case planning runtime on embedded real-time hardware.

## 21. Where to Touch to Grasp a Partially Occluded Part: Touching Where the Grasp Success Probability Rises Most

**Topics:** Manipulation & Grasping, Humanoids & Legged Robots<br/>
**Authors:** Naoshi Nishihashi<br/>
**Submitted:** 2026-12-31 13:32 UTC<br/>
**arXiv:** [2612.50477](https://arxiv.org/abs/2612.50477)

Small parts on a shelf are often only partly visible, because the shelf board above hides their back from the robot's head camera. Yet the section that the robot can grasp may be in the hidden part. We ask whether a robot can locate this graspable section just by lightly touching the part from above with one finger. Each touch tells only whether there is a tall section of the part around that point. In simulation with two part types, this simple touch was enough to grasp the part with a high success rate, without knowing its whole shape. But where to touch matters. Touching where the result is already known tells nothing new. Even an unpredictable result does not help if it says nothing about where the graspable section is. Our rule chooses points where the result is unpredictable and narrows down where that section is. To do so, it keeps many candidate shapes that fit the camera image and touches where the expected grasp success after the touch is highest, as predicted by a small neural network trained on 8,000 simulated grasps. We tested it in MuJoCo with a Unitree G1 humanoid and a three-finger hand, on 240 layouts for each of two part types. For a part with a low flange in front of a graspable body, success after one touch was 91.7%. Touching where the shape is most uncertain gave only 75.8%, because the finger hit the body almost every time. Touching where the result is hardest to predict gave 90.8%, because on this part such points lie only near the edges of the body, so the result narrows down where the body is. We then added a box behind the body that is too wide to grasp. Our rule kept 92.5%, but touching where the result is hardest to predict fell to 76.7%, as it often touched around the box instead of the body. The code, trained model, and raw results are public.

## 22. L$^2$WAM: Looped Latent World Action Models with Warm-Start Replanning for Manipulation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jeong-Jung Kim, Dooyeol Koh, Changki Sung, Chang-Hyun Kim<br/>
**Submitted:** 2026-12-31 13:30 UTC<br/>
**arXiv:** [2612.50474](https://arxiv.org/abs/2612.50474)

Action-chunking visuomotor policies achieve high manipulation accuracy by predicting multi-step trajectories; however, executing full chunks open-loop delays visual feedback when contacts slip, objects shift, or external disturbances occur. Frequent closed-loop replanning restores responsiveness, yet existing VLA and world action models (WAMs) rely on heavy multi-billion or video-diffusion backbones, omit future prediction at test time, or denoise every chunk from scratch. We present L$^2$WAM (Looped Latent World Action Models), a compact 0.2B architecture (53-54M policy parameters; 0.46 GB peak GPU memory) for real-time closed-loop control. At each replanning step, L$^2$WAM predicts future spatial visual features in frozen latent space in one pass, then iterates a weight-shared action Transformer over cached multimodal KV projections to refine action velocities with flexible inference depth and no post-hoc distillation. Across cycles, it carries over the unexecuted prefix, aligns it to the updated robot state, and warm-starts flow integration under fresh visual predictions, halving ODE steps while keeping trajectories smooth. On the four single-arm LIBERO suites (2,000 rollouts/setting), one 0.2B checkpoint achieves 97.7% average success (98.0% Long) in 14.3 ms (69.9 Hz on a desktop GPU)--surpassing 3B $π_{0.5}$ (96.9%), 7B OpenVLA-OFT (97.1%), and 0.58B LoopedWAM (96.1%)--and lifts short-interval ($k=4$) accuracy by +7.7 pp to 96.0% in 22.3 ms. Under 20 Hz mid-grasp perturbations, warm-started looping raises recovery by +11.0 pp to 87.0% ($p=0.019$) with 3x shorter reaction delay (100 ms). On 12 bimanual RoboTwin 2.0 tasks trained from scratch (600 demos), it reaches 76.7% at 27.0 ms (37 Hz)--gaining +14.2 pp over open-loop chunking ($p=0.0076$) and +6.7 pp from looping ($L=1\to 2$)--while a single-block variant recovers 97.5% of a 3x-larger unrolled baseline.

## 23. Classification-Guided Hierarchical Visual Place Recognition for Large-Scale Aerial Localization

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Xingyu Shao, Chao Chen, Liangzheng Sun, Mengfan He, Minglei Li, Chunyu Li, Ziyang Meng<br/>
**Submitted:** 2026-12-31 12:20 UTC<br/>
**arXiv:** [2612.50360](https://arxiv.org/abs/2612.50360)

Visual place recognition supports aerial robot localization in GNSS-denied environments by associating current observations with a georeferenced map. Over extensive operating areas, this requires recognizing places across appearance changes while managing onboard descriptor storage. Geographic classification seeks consistent regional predictions, while individual reference matches reveal correspondences specific to the current observation. Retaining these correspondences through dense map-wide indexing, however, imposes substantial storage demands. We propose a classifier-guided hierarchical index with varying reference density for large-scale aerial visual place recognition. Geographic classification and matching against a sparse map-wide index jointly select regions for denser image retrieval, where classification also guides image ranking. This hierarchy retains adaptability to the current appearance while concentrating detailed search in a fixed number of cells, supplying reference candidates for subsequent geometric matching and pose estimation. Across five UAV query sequences, the method improves $R@20$ by 3.03-8.27 percentage points over classifier gating under the same cell-access budget, with mean recall slightly above full-gallery retrieval. On a multi-million-image gallery, a compact configuration achieves comparable recall to full-gallery retrieval with 95.8% less descriptor storage.

## 24. LLM Reasoning within Hierarchical Task Planning for UAV Teams under Unreliable Communication

**Topics:** Navigation & Autonomy<br/>
**Authors:** Jonah McFadden, Lianqi Yuan, Stanislav Ponomarev, Bishal Thapa, Christopher Brinton<br/>
**Submitted:** 2026-12-31 12:13 UTC<br/>
**arXiv:** [2612.50345](https://arxiv.org/abs/2612.50345)

Teams of unmanned aerial vehicles (UAVs) often operate in conditions with unreliable communication and semantic information that is difficult to automatically incorporate into a conventional task planner. Existing task planners typically assume complete knowledge of the mission or reliable communication, whereas agents based on large language models (LLMs) plan unreliably and coordinate through verbose natural-language messages. We propose Shared Planning and Reasoning for Teams Across Networks (SPARTAN), a decentralized framework that places LLM reasoning within the hierarchical task planning of each UAV. In SPARTAN, all UAVs use an identical task tree that decomposes the mission into tasks, and each UAV plans its actions from this tree. The LLM fills in the missing information in the tree by estimating the requirements of each task from the operator's brief before launch, and during the mission execution, its fine-tuned version estimates what tasks silent teammates are currently working on (which tasks are "covered"). UAVs exchange messages encoded with a codebook derived from the same tree instead of natural language. We evaluate SPARTAN in simulated missions with ten UAVs, long communication outages, and tasks that need one, two, or three UAVs. When each UAV is in contact 20-40% of the time, SPARTAN reduces the mean mission duration by 8.6% compared to a hierarchical task planner (HTP) and by 36.1% compared to an LLM agent. The codebook also reduces the mean message size by 92.9% compared to the LLM agent, from 594 to 42 bits.

## 25. Robometrics: Benchmarking Human Capabilities for Generalist Humanoid Robots

**Topics:** Motion Planning & Control, Humanoids & Legged Robots<br/>
**Authors:** Yuzhe Gu, Reva Agarwal, Andrew Tao, Benjamin Irving, Xiaoliang "David'' Wei, Yi Zhang<br/>
**Submitted:** 2026-12-31 11:50 UTC<br/>
**arXiv:** [2612.50307](https://arxiv.org/abs/2612.50307)

Recent agentic systems operate a humanoid robot through a vision-language model and a whole-body controller, and they are emerging as a promising path toward generalist humanoid robots that handle open-ended tasks beyond a fixed set of skills. However, existing humanoid benchmarks focus mostly on motor skills, and their tasks are hand-crafted without a principled account of the abilities that a generalist should have. We introduce \textbf{Robometrics}, a benchmark that is grounded in a well-established assessment of early human development. Our benchmark comprises 150 tasks for a simulated humanoid robot, which cover 50 capabilities in five domains: cognition, receptive and expressive communication, and fine and gross motor skill. Each task is scored with a partial-credit rubric, which yields a diagnostic profile over capabilities alongside an overall score. Beyond instruction following, the tasks include situated tests in which an embodied administrator demonstrates an action in the robot's own scene or a partner interacts with the robot. We evaluate different agentic systems on our benchmark in real time. Experimental results show that even a frontier model achieves a score of only 54.0\%, indicating that a substantial gap remains for existing robots to acquire the diverse physical and cognitive capabilities of humans.

## 26. ConCap: Constraint- and Capability-Aware Brain-Cerebellum Collaboration for Robotic Manipulation

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Wanyou Wang, Qichen Tan, Ziyi Liu, Sen Wang, Jiajie Xu, He Huang, Min Zhang, Zhijun Li<br/>
**Submitted:** 2026-12-31 08:25 UTC<br/>
**arXiv:** [2612.50045](https://arxiv.org/abs/2612.50045)

Reliable hierarchical manipulation requires a high-level brain to plan around skill capabilities and a low-level cerebellum to satisfy task requirements. Subtask instructions alone provide an incomplete interface for this collaboration. We present ConCap, a framework for constraint- and capability-aware brain-cerebellum collaboration. The brain expresses subtask goals, execution requirements, and successor needs as constraints on measurable spatial relations and motion states. A conditional capability model learned from execution trajectories estimates which requirements each skill can reliably satisfy under different start states and calling conditions. The intersection of task-admissible and conditional capability sets guides skill selection and handover planning, while the same constraints guide finite exploration and feedback control. Trajectories from exploration and regular execution update the model to inform subsequent planning, with policy weights kept frozen. With frozen vision-language-action policies and kinematic tools, ConCap achieves average task success rates of 95.8%, 94.9%, and 93.8% on LIBERO, LIBERO-PRO, and RoboCasa365, respectively. Across initial states 20-29, experience accumulation reduces mean exploration trials by 81.3% on LIBERO and LIBERO-PRO and 26.1% on RoboCasa365, while reducing cumulative environment steps by 17.6% and 30.3%, respectively.

## 27. MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Hsuan-I Ho, Can Zhang, Yu-Chiang Frank Wang, GimHee Lee<br/>
**Submitted:** 2026-12-31 07:42 UTC<br/>
**arXiv:** [2612.49995](https://arxiv.org/abs/2612.49995)

Most vision-language-action (VLA) policies rely on external cameras for broad scene coverage, which assumes a fixed setup and limits deployment in unfamiliar and unstructured environments. While a single wrist camera removes this infrastructure requirement, its narrow field of view and frequent occlusions leave the policy without sufficient context to plan beyond the current view. We introduce MemoWrist, a fine-tuning and deployment framework based on the insight that scene context can persist in spatial memory even when it disappears from view. From a short wrist-camera scan before execution, MemoWrist constructs a 3D spatial memory that complements live wrist observations and supports action planning beyond the visible region. The memory serves as a plug-and-play input across VLA backbones, with only a single wrist camera required during fine-tuning and inference. We evaluate the robustness of MemoWrist to environment changes and its longer-horizon manipulation capability on two newly created benchmarks with randomized layouts. MemoWrist matches policies equipped with external cameras in unchanged environments, is more robust when the environment changes, and surpasses them on longer-horizon tasks, while consistently outperforming wrist-only and frame-memory VLA baselines. In real-robot experiments, MemoWrist runs in real time and achieves a higher success rate than the wrist-only baseline (93.3% vs. 56.7%) on 30 unseen test layouts. We further demonstrate zero-shot integration with an off-the-shelf LLM agent, which plans from the same spatial memory for execution by our policy in an unseen environment at a low API cost. Project page: https://memowrist.github.io

## 28. DOTS: Demonstration-Guided Humanoid Obstacle Course Traversal from Single-Obstacle Motions

**Topics:** Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Haecheol Park, Hyunho Noh, Jaehong Kim, Kamin Lee, Hyoeun Kim, Beomjoon Kim<br/>
**Submitted:** 2026-12-31 07:26 UTC<br/>
**arXiv:** [2612.49972](https://arxiv.org/abs/2612.49972)

Humanoid robots need to adapt and connect whole-body movements to traverse a sequence of obstacles in environments designed for humans. To learn these movements, existing methods use reinforcement learning to track human reference motions. However, the demonstrated movements may no longer be appropriate when obstacle geometries or arrangements change. In such cases, tracking-based methods often require additional motion data that are difficult to generate or labor-intensive to collect. We present DOTS, which learns to adapt and connect whole-body movements from a small set of human motion clips without additional data collection or augmentation. The clips demonstrate each maneuver at a single obstacle geometry and contain no examples of transitions between obstacles. To learn these transitions and adapt each maneuver to new geometries, DOTS trains a single policy via off-policy reinforcement learning, using the clips to guide exploration and encourage humanlike motion without requiring the policy to track a fixed trajectory. We compare DOTS with three state-of-the-art baselines, all using the same five human motion clips retargeted to the Unitree G1 as source data. On simulated ten-obstacle courses with geometries and arrangements not covered by these clips, DOTS achieves a success rate of 91.57%, compared with near-zero success rates for the baselines. This result shows that DOTS can reliably adapt maneuvers to new geometries and connect them in sequence even when each maneuver is demonstrated separately.

## 29. InsertHarness: Active Contact Sensing and Seating Verification for Peg-in-Hole Assembly with a Frozen Robot-Use Agent

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yubo Wang, Yunkai Ma, Fengshui Jing<br/>
**Submitted:** 2026-12-31 07:00 UTC<br/>
**arXiv:** [2612.49932](https://arxiv.org/abs/2612.49932)

A peg that stops advancing may be wedged against a wall or fully seated. We present InsertHarness, a tool interface that lets a frozen vision--language agent test which way to move and whether to stop. For recovery, the robot probes opposite directions about an estimated tip, preserving the load change during each excursion and the drift after return. For verification, it can unload and retouch the apparent stop, then test lateral resistance while maintaining its grasp. We evaluate recovery from partial insertion in three simulated connector tasks. Across nine common starts with identical motion options, the agent recovered 0/9 with either instantaneous wrench interface, 3/9 with motion history, 8/9 with phase-indexed raw probe samples, and 9/9 with structured probe responses. On 18 new paired starts with randomized grasp and fixture offsets, InsertHarness met the terminal insertion criteria in 14 cases, compared with one for tuned fixed admittance. In a follow-up on the same starts with active verification, the agent correctly confirmed 13 of 14 physical successes (92.9\%), up from 3 of 14 in the original evaluation. The results highlight the value of observing a probe before it returns and checking a stop before declaring completion.

## 30. DriveOPD: Multi-Teacher On-Policy Distillation for Closed-Loop Autonomous Driving

**Topics:** Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Yubing Gao, Rui Cai, Qifeng Li, Zhiliu Liu, Xinyan Chen, Sizhuo Zhou, Neng Zhang, Hang Xu et al.<br/>
**Submitted:** 2026-12-31 05:51 UTC<br/>
**arXiv:** [2612.49845](https://arxiv.org/abs/2612.49845)

Combining the complementary strengths of multiple driving experts trained via reinforcement learning (RL) offers an appealing route to a unified planner with strong closed-loop performance. However, inefficient exploration complicates expert training, while distribution shifts hinder closed-loop capability transfer. We propose DriveOPD, an efficient framework that enables specialized policy improvement and closed-loop capability consolidation for flow-matching planners. DriveOPD introduces structured exploration in second-order-difference space, inducing temporally correlated trajectory perturbations for efficient RL. Using this strategy, we first train specialized experts on scenario subsets identified by distinct failure modes. Their complementary capabilities are then distilled into a unified student planner through closed-loop multi-teacher on-policy distillation (OPD). Experts supervise the student at both the environment states induced by its driving decisions and the intermediate flow states visited during trajectory generation. Efficient optimization is achieved through single-point flow approximation for RL and local velocity-field matching for OPD, without backpropagating through full flow integration. Experiments on nuPlan and interPlan demonstrate state-of-the-art planning performance, with DriveOPD outperforming the strongest prior methods by 4.84/2.28 points (NR/R) on Test14-hard and 3.41/7.09 points on interPlan10/Full.

## 31. A Budget-Adaptive Deployment Framework for On-Device Vision-Language-Action Models with Mixed Precision

**Topics:** Navigation & Autonomy, Learning & Embodied AI<br/>
**Authors:** Seongjin Yun, Seungtae Hong, Jeong-Si Kim<br/>
**Submitted:** 2026-12-31 02:56 UTC<br/>
**arXiv:** [2612.49644](https://arxiv.org/abs/2612.49644)

As a software-defined mobile robot changes its mission, the memory budget for its vision-language-action policy changes. The policy should lose little success rate at any budget while its inference time should not change. However, the precision of the action module often follows a fixed rule although the suitable rule depends on the budget and the location of the sensitive layers in each policy. To address this problem, we propose a framework that co-designs bit allocation and on-device runtime for both requirements. The allocation needs no such rule and reserves memory for the layers with the largest first-order contribution to the error of the executed actions. The framework loses success rate later and less on average than prior allocations as the budget tightens. Its mean loss over three models at 3 bits is 4 percentage points on LIBERO-Plus and less than half the loss of the best prior allocation. Module-level rules can be harmless in one policy but cost another up to 56 points at a tight budget. The runtime executes every configuration on Jetson AGX Orin with a consistent latency. The policy can thus adapt to the budget of a new mission with nearly the same inference time.

## 32. Online-Instant2DGS: Persistent, Oriented, and Transactional 2D Gaussian Splatting for High-Speed Online Surface Mapping

**Topics:** Perception & SLAM<br/>
**Authors:** Junlin Dai<br/>
**Submitted:** 2026-12-31 02:28 UTC<br/>
**arXiv:** [2612.49609](https://arxiv.org/abs/2612.49609)

A surface mapper can learn a new room and damage the one it just left in the same update. We present Online-Instant2DGS, a GPU engine for online surface reconstruction from posed RGB-D streams. On eight Replica scenes, Standard matches the 15 incremental steps of the 2DGS-SLAM mapper and runs 23.59$\times$ faster (18.14 ms/frame). Fast adapts the budget to 3-9 steps and reaches 41.83$\times$ (10.23 ms/frame). Both improve final depth accuracy, although immediate depth error rises by about 2 mm. We orient each disk toward its first observer and enforce one-sided visibility throughout mapping. Across six ScanNet and two Replica scenes, this reduces mean early-view drift by 55% under Standard and 74% under Fast. At readout, a second depth moment flags rays with widely separated contributions, improving mesh F1 by 0.63-2.18 percentage points on three ScanNet scenes. For lasting scene changes, applications can preview edits before committing them and invalidate stale observations so replay does not undo the edit.

## 33. Stochastic Model Predictive Control with Bilinear Gaussian Process-Koopman Models

**Topics:** Motion Planning & Control<br/>
**Authors:** Abhigyan Majumdar, Navid Mojahed, Shima Nazari<br/>
**Submitted:** 2026-12-30 22:51 UTC<br/>
**arXiv:** [2612.49444](https://arxiv.org/abs/2612.49444)

Gaussian Process (GP) models provide principled uncertainty quantification for learning-based control, but multi-step prediction is computationally expensive and generally results in non-Gaussian distributions. GP-Koopman models avoid this by placing GPs on the Koopman observables, so that the lifted distributions evolve linearly with exact Gaussian recursions. In this work, we extend GP-Koopman models to bilinear realizations of control-affine systems, characterize when they yield exact Gaussian propagation, and learn them from data by extending inverted GP optimization. Using a linearized surrogate, we formulate a GP-Koopman stochastic model predictive control (GPK-SMPC) problem whose chance constraints reduce to analytical tightenings, resulting in a convex problem. We establish recursive feasibility of the problem under exact state feedback, bounded prediction errors and a common contractive feedback gain, and validate the same on a scalar bistable system and the controlled predator-prey dynamics. In the case of a differential drive robot, where the learnt model does not meet the conditions for recursive feasibility, we show via Monte-Carlo simulation, that GPK-SMPC results in uncertainty-aware safe trajectories without the need for heuristic safety margins even in the presence of non-Gaussian measurement noise.

## 34. Generalization Across Reference Sequences in Transformer-Based Quadrotor Motor Control

**Topics:** Motion Planning & Control, Learning & Embodied AI<br/>
**Authors:** Zakaria Lemhaouri<br/>
**Submitted:** 2026-12-30 22:28 UTC<br/>
**arXiv:** [2612.49425](https://arxiv.org/abs/2612.49425)

Vision-language-action (VLA) models are gaining increasing attention in aerial robotics. In existing approaches, these models can interpret visual observations and natural language instructions to generate reference waypoints, while a separate autopilot handles stabilization and trajectory tracking. In this letter, we investigate the capability of a lightweight Transformer, a fundamental building block of VLA models, to perform low-level quadrotor control as a first step toward a unified navigation and flight control architecture. Through imitation learning, the Transformer learns from a Koopman-based model predictive controller (KQ-LMPC) to directly generate individual motor thrust commands. Closed-loop simulations demonstrate that the proposed controller achieves centimeter-level tracking accuracy on previously unseen trajectories while producing smoother motor commands than the expert. Furthermore, the Transformer exhibits superior generalization capabilities compared with a similarly sized multilayer perceptron when the number and temporal distribution of reference waypoints differ from those encountered during training. Finally, a controlled ablation study highlights the contribution of learned cross-attention to trajectory tracking accuracy.

## 35. Monotone Camera Response Calibration for HDR 3D Reconstruction

**Topics:** Perception & SLAM<br/>
**Authors:** Kaixuan Zhang, Minxian Li, Mingwu Ren, Xiatian Zhu<br/>
**Submitted:** 2026-12-30 22:03 UTC<br/>
**arXiv:** [2612.49401](https://arxiv.org/abs/2612.49401)

In high dynamic range (HDR) 3D reconstruction, the camera response function (CRF) plays a central role in mapping exposure-scaled scene radiance to low dynamic range (LDR) pixel intensities. However, an inaccurate CRF can compensate for errors in the estimated HDR radiance, yielding high-quality LDR novel views despite physically inaccurate radiance recovery. Despite this ambiguity, little attention has been paid to how CRF modeling affects HDR radiance recovery. Existing methods typically parameterize CRFs using neural networks (\textit{e.g.}, MLPs) without explicitly enforcing monotonicity. Some even apply the CRF before radiance compositing, violating the physical image formation process. We therefore propose \textbf{CalCRF}, which guarantees monotonicity by modeling each channel's log-slope with a spline and jointly calibrates white balance and exposure and apply it to each pixel after compositing. To our knowledge, this paper is the first systematic study of how CRF parameterization and placement affect HDR radiance recovery across various scene representations. Our controlled $3\times4$ study evaluates three CRFs (including CalCRF) on four backbones, both before and after compositing where CalCRF achieves the best HDR recovery on every backbone. Source code will be publicly released.

## 36. LEGO SAM: Segment Any LEGO Model through Chain of Disassembly

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jiahao Ge, Hanyou Zheng, Runsong Zhu, Hao Xu, Chi-Wing Fu<br/>
**Submitted:** 2026-12-31 18:49 UTC<br/>
**arXiv:** [2612.51139](https://arxiv.org/abs/2612.51139)

This paper introduces LEGO SAM, the first 3D segmentation framework for partitioning LEGO models into semantic parts. To start, we formulate LEGO segmentation at atom level with our generalized LEGO-Atomizer to bypass ambiguities in brick-level semantics. We then design a training-free Chain-of-Disassembly (CoD) method to segment the atomized LEGO assemblies. Our method jointly leverages visual evidence from a 2D MLLM and structural priors from foundational 3D segmentation models, and takes out well-segmented parts iteratively based on multi-view consistency to reduce occlusion and simplify part relations. Also, we take CoD as a data engine to generate LEGO annotations (1.86M atoms and 67K semantic parts) and take them as supervision to train LEGO SAM Flash, a fast native end-to-end LEGO segmentor, with residual adapters and an atom-level segmentation head. Further, we build LEGO SAM Bench, the first LEGO segmentation benchmark for quantitative evaluation, providing 347K atoms and 6.4K parts for a wide variety of LEGO models, e.g., indoor rooms, animals, buildings, etc. Experiments show that LEGO SAM achieves leading performance, outperforming the strongest baseline by 31.18%, and also facilitates various assembly-aware downstream applications such as semantic-aware instruction generation, text-guided grounding, and object/part retrieval. Our code and dataset will be publicly available.

## 37. ARISA: Adaptive Residual Image Sampling Architecture for UAV LiDAR Point Cloud Semantic Segmentation Using Multimodality

**Topics:** Navigation & Autonomy<br/>
**Authors:** Saqib Alam Ansari, Jaya Sreevalsan-Nair, Atef Abdrabou<br/>
**Submitted:** 2026-12-31 18:06 UTC<br/>
**arXiv:** [2612.51029](https://arxiv.org/abs/2612.51029)

UAV LiDAR and its co-registered RGB imagery provide geometric structure and complementary appearance cues, respectively. Point-level fusion usually samples the image at one calibrated projection in metric space, but the fusion can misregister a point with an adjacent surface near inter-class boundaries and occlusions. We propose an Adaptive Residual Image-Sampling Architecture, ARISA, for LiDAR point cloud segmentation in which the initial fused RGB image--LiDAR point multimodal feature predicts a bounded offset for a second bilinear read from a shared image feature map. A scalar-weighted residual update integrates the new feature without another image-encoder pass. ARISA is a lightweight model that attains foreground mIoUs of 0.784 on UAVScenes and 0.705 on simulated SynDrone. Test-time interventions and boundary-distance analysis show that ARISA uses its point-specific offsets most discriminatively near semantic boundaries.

## 38. OmniPlex-RL: Context Compaction for Native Omni-Modal Agentic Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Haoran Luo, Shangyang Wu, Ziyue Zhu, Qika Lin, Jiapu Wang, Siqiang Luo, Luu Anh Tuan<br/>
**Submitted:** 2026-12-31 17:49 UTC<br/>
**arXiv:** [2612.50992](https://arxiv.org/abs/2612.50992)

Omni-modal agents answer questions from text corpora, knowledge bases, long documents and audio-video streams, reading their evidence natively as pixels, pages, frames and sound. Existing methods improve what such agents look at with active perception and reinforcement learning (RL) and what they keep with context compaction, but still face challenges in window saturation before the call budget, evidence lost to compaction, and credit assignment across folds. To address these challenges, we propose OmniPlex-RL, a native omni-modal agent trained by single-rollout RL. It introduces segments that compact the context before the context window fills, stores each observation in an omni-modal hypergraph memory with the call that re-opens its raw media, and trains each segment as its own sample under a per-modality moving batch baseline. On twelve text, multimodal and omni-modal benchmarks, five of them held out of training, OmniPlex-RL leads on all twelve with 27.0 average F1, outperforming the strongest of eight baselines by 4.5 F1 points. Our software and data are publicly available at https://github.com/LHRLAB/OmniPlex-RL.

## 39. Tracking Between Frames: High-Rate On-Chip Motion Priors for Visual Odometry

**Topics:** Perception & SLAM<br/>
**Authors:** Bharghav Kota, Paul Fox, Mateo de Mayo, Nouri Alexander Hilscher, Daniel Cremers, Yulia Sandamirskaya<br/>
**Submitted:** 2026-12-31 16:02 UTC<br/>
**arXiv:** [2612.50785](https://arxiv.org/abs/2612.50785)

Robust camera tracking is a fundamental capability of any perception stack. KLT (Kanade-Lucas-Tomasi) feature tracking has become the standard in commercial computer vision systems due to its low computational overhead and ease of parallelization. However, it remains brittle to large inter-frame displacements since it requires good initialization. Increasing the frame rate can mitigate this issue but increases power consumption and bandwidth. The SynSense Aeveon is an image sensor that reduces the costs of high-frame-rate capture by compressing its VGA stream using on-chip wavelet encoding with configurable intra-frame period at up to 1000 fps, and produces one motion vector per 8x8 block for every frame. We propose Aeveon-VOCA, a codec-aware visual odometry system that extends VOCA, originally designed for H.264 motion vectors, for high-speed tracking with these chip vectors. We show that these high-rate motion vectors let a KLT feature tracker follow motion at the sensor's full frame rate while decoding 50x fewer frames. To evaluate the tracking performance of the system, we record the first handheld high-frame-rate stereo visual odometry dataset with Aeveon, with challenging fast motion and motion-capture ground truth. At 20 fps, Aeveon-VOCA completes 76% of the sequences, 1.6x more than the codec-aware VOCA and 2.7x more than KLT tracking without a prior, and it matches KLT tracking's performance at 100 fps while decoding 5x fewer frames with 3.3x less compute in real time on a single laptop CPU core.

## 40. LFO-BTG: A Symbolic Connection Approach for Decoupling Probabilistic VLM Planning and Execution via First-Principles Skills and Typed Behavior Trees

**Topics:** Manipulation & Grasping, Learning & Embodied AI<br/>
**Authors:** Yoshihiro Sato, Sunhwi Kang, Katsushi Ikeuchi<br/>
**Submitted:** 2026-12-31 15:43 UTC<br/>
**arXiv:** [2612.50728](https://arxiv.org/abs/2612.50728)

End-to-end Vision-Language-Action (VLA) models face high data costs, non-determinism, and fine-tuning requirements for real-world deployment. Previously, we developed Operation Builder with the TSS framework, decoupling LLM planning from execution via a human-readable behavior tree. Because earlier LLMs could not reliably compose long-horizon trees from fine-grained skills, Operation Builder required macro-skills (task-cohesions) whose operand parameters were learned from human demonstrations via Learning from Observation (LfO). Leveraging recent Vision-Language Models (VLMs), we propose LFO-Behavior Tree Generator (LFO-BTG) as the next-generation evolution of this paradigm. Rather than maintaining TSS, we adopt the open execution engine of Graph-as-Policies (GaP) solely as a deterministic runtime for typed Directed Acyclic Graphs (workflow.json), replacing GaP's multi-stage inference engine with a single model-agnostic VLM agent. The executed skills come from our first-principles LfO skill library (SKILL.md), grounded in LfO 2.0: grasping skills from Yoshikawa's closure theory (3 categories) and manipulation skills from Kuhn-Tucker contact-state transitions (12 skills). Experiments show modern VLMs can directly compose these principled skills for tasks such as bottle transfer and pick-handover-insert without human demonstrations. Through video-based closed-loop self-debugging, a single VLM agent combines skill refinement and graph operand updates, completing a three-subgraph workflow in 2-3 turns (1-2 minutes) versus 27 API calls for GaP's native generator. A T-shirt folding study highlights where human-in-the-loop intervention remains useful for deformable objects. Code and skills: https://github.com/katsushi-ikeuchi/LFO-BTG

## 41. Old Ideas, New Authors: Agent-Tuned Grasp Programs Rival Learned Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Srinivas Kantha Reddy, Avinash Siravuru, Karthik Desingh<br/>
**Submitted:** 2026-12-31 15:24 UTC<br/>
**arXiv:** [2612.50692](https://arxiv.org/abs/2612.50692)

Grasp candidate generation by geometry-based methods, which decompose an object into primitive shapes and sample grasps on them, has been replaced by learning-based methods that take a raw point cloud and output grasp candidates. We ask whether this replacement reflects a lack of merit in geometry-based methods or a lack of engineering effort, an effort whose cost coding agents now change. We treat heuristic code as the search space and a coding agent as the optimizer. The agent wrote a grasp program, GraspProg, that fits superquadric parts to an object point cloud and ranks antipodal grasps on them. GraspProg has no neural network, has about 140 tuned parameters, and can be read and edited by a person. GraspProg matches or exceeds GraspGen, the learned state of the art. On GraspGen's own validation objects, it is ahead on complete object point clouds and level on single-view point clouds. On ACRONYM, which neither method was trained or tuned on, GraspProg is ahead on both. In simulated fetching from clutter (FetchBench), it succeeds in 58.0% of tasks against 53.4%. On a real robot (25 placements), GraspProg and GraspGen-X are level. Probing GraspGen shows two behaviours that its average score hides: its feasible grasps stop about 0.35 m from the object's centre, and its best grasps on symmetric objects lean to a side set by the input's orientation. We test the same question on a second task, superquadric decomposition of objects, against SuperFlex, the learned state of the art: the agent-written program, SuperQProg, decomposes more accurately (IoU 0.843 against 0.718). Our results show that agent-written programs are now a strong baseline that learned methods must beat.

## 42. LoopSPICE: Modified Loop Analysis for Transistor-Level Circuit Simulation, Stability Localization, and Stabilization

**Topics:** Perception & SLAM<br/>
**Authors:** Tianshi Wang<br/>
**Submitted:** 2026-12-31 15:05 UTC<br/>
**arXiv:** [2612.50653](https://arxiv.org/abs/2612.50653)

Verifying stability in analog, mixed-signal, and RF circuits still relies heavily on manual judgement. Standard methods such as loop-breaking probes (stb) and external two-port criteria ($K$, $μ$) act as post-hoc checks on nodal simulators; they require designers to guess where an oscillation might form and can miss instabilities in common-mode loops, multi-crossing feedback paths, or symmetric multi-branch stages. We present LoopSPICE, a circuit simulator that formulates network equations directly in modified loop coordinates, pairing independent fundamental loop currents with spanning-tree branch voltages and internal device states. This variable choice lets voltage-controlled transistor models evaluate forward without branchwise inversion, while reusing the compact models, time integration, and convergence controls of an existing SPICE engine. Because closed-circuit loop currents are explicit unknowns, generalized eigenanalysis automatically combines arbitrary spanning-tree cycles into physical unstable loops without breaking the circuit, avoiding the pole-zero cancellations that limit single-node impedance checks. A multi-forest sparse cycle pursuit algorithm reduces dense modal eigenvectors into a few readable schematic loops, and adjoint residue sensitivities guide the placement and sizing of DC-blocking series $R$-$C$ or symmetry-selective dampers. We also show how the formulation extends to periodic steady-state Floquet analysis, harmonic balance, Verilog-A models, and rational Touchstone (.sNp) macromodels. Simulation studies across CMOS device libraries, oscillators, analog feedback blocks, public benchmark designs, and multistage RF amplifiers confirm accuracy and speed comparable to nodal simulation, while catching, localizing, and stabilizing hidden oscillations.

## 43. Towards Regional Solar Power Modelling with High-Resolution Cloud Mapping from Satellite and All-Sky Imagery

**Topics:** Perception & SLAM<br/>
**Authors:** Quentin Paletta, Max Aragon, Peter Naylor, Michael Eisinger<br/>
**Submitted:** 2026-12-31 13:14 UTC<br/>
**arXiv:** [2612.50450](https://arxiv.org/abs/2612.50450)

All-sky cameras and geostationary (GEO) satellites are essential measurement means for monitoring changing cloud conditions, on which solar power nowcasting heavily relies. However, georeferencing clouds from distorted sky images is difficult, and the spatiotemporal resolution of weather satellites (5-15 min, 1-5 km) limits practical applications such as hyperlocal solar nowcasting. While low Earth orbit (LEO) satellites offer superior imaging capabilities, their low revisit times (hours to days) restrict their use in short-term regional cloud models. To address these challenges, we introduce BlueMirror, a neural network trained to predict LEO satellite-like cloud field views from ground-based sky camera images. Supervised using Sentinel-2 reflectance images, which characterise cloud optical properties, and cloud masks, which locate clouds and cloud shadows, BlueMirror effectively handles complex cloud patterns and lens distortion, enabling local atmospheric monitoring with resolutions of seconds and, at native input resolution, decametres, far exceeding the properties of GEO satellites. On an independent, year-long test set, BlueMirror reconstructs reflectance with a correlation of 0.85 and cloud masks with an F1 score of 0.90, with an error that increases approximately linearly with distance from the camera system up to 8-9 km. By integrating data from sky camera networks into a single, coherent view, this approach may enable real-time, high-resolution cloud monitoring across large areas. The predicted cloud fields could serve as inputs to surface solar irradiance retrieval algorithms, or the model could be adapted to predict resulting irradiance maps directly from sky camera images, opening two complementary pathways towards regional solar nowcasting and improved monitoring of distributed solar energy production.

## 44. The Materials Scientist Agent: Reinforcement Learning for Crystal Discovery

**Topics:** Learning & Embodied AI<br/>
**Authors:** Alfonso Amayuelas, Andy Xu, Shuyi Jia, Stephen D. Wilson, William Yang Wang<br/>
**Submitted:** 2026-12-31 13:05 UTC<br/>
**arXiv:** [2612.50434](https://arxiv.org/abs/2612.50434)

Discovering new inorganic crystals can be seen as a search problem, where the evaluation reveals if a candidate is stable, but not how to improve it. For this purpose, we develop an LLM-based agent and train a 4B model to do targeted materials search. We give the model computational tools, have it propose candidates in a Wyckoff representation, check their novelty, and evaluate their stability and properties over multiple turns. To stop the agent from resubmitting one good material, we score a group of attempts together and split credit between repeated structures. We evaluate on in-domain compositions from MP-20, out-of-domain from WBM, and band-gap targets, judging every structure with held-out MLIPs. Reinforcement learning nearly doubles the rate of stable, unique, and novel (S.U.N.) structures over supervised fine-tuning, on known and unknown compositions, and the resulting 4B agent outperforms GLM-5.3 Flash and nearly matches Gemini 3.1 Pro, the teacher model. For band-gap targets, it finds up to $7\times$ more S.U.N. wide-gap materials than a state-of-the-art language model for crystal generation. With Gemini 4 Argon as the teacher, the same model surpasses Gemini 3.1 Pro on composition-conditioned tasks. We also show how the agent can be used to search for lead-free perovskites for solar cells.

## 45. DUO: Doubling Dexterity with Double the DoFs

**Topics:** Manipulation & Grasping<br/>
**Authors:** Hunter Tsai, Rishabh Garg, Henry Tsai, Zizhuo Wang, Raj Saravanan, Zi Wang, Evan Grover, Neha Dinesh et al.<br/>
**Submitted:** 2026-12-31 11:47 UTC<br/>
**arXiv:** [2612.50302](https://arxiv.org/abs/2612.50302)

The Universal Manipulation Interface (UMI) enabled scalable data collection using the same end effector for humans and robots. However, most UMI-style grippers only have one degree of freedom (DoF) to control grip width. This makes some dexterous tasks awkward or infeasible due to the lack of in-hand reorientation. Multi-fingered hands improve dexterity at the cost of requiring motion retargeting and increasing mechanical complexity. Scalable dexterity requires balancing these two design paradigms for end effectors. We present DUO, which combines grip width and shearing: a second DoF that allows a person to rub their thumb and index fingertips in parallel. This enables in-hand reorientation using only two actuators per end effector. DUO records trigger-synced video, finger angles, and contact forces for training force-aware manipulation policies. Grip force is encoded as virtual target positions to squeeze an object tighter. We will test two hypotheses: adding a second DoF increases task efficiency over a 1-DoF gripper, and predicting a single virtual target improves grasp stability compared to predicting grip force and position separately.

## 46. Residual Actuator-Target Reinforcement Learning for Flapping-wing Vehicle

**Topics:** Learning & Embodied AI<br/>
**Authors:** Haichuan Li<br/>
**Submitted:** 2026-12-31 08:41 UTC<br/>
**arXiv:** [2612.50065](https://arxiv.org/abs/2612.50065)

Flexible forward flight of a finless bird-scale flapping-wing vehicle is a hard control problem: the open-loop gait trims at a single nose-down attitude, pitch and yaw are statically unstable, yaw can only be produced by asymmetric wing motion, and every actuator is a periodic servo whose effect depends on when within the stroke it acts. We propose \emph{residual actuator-target reinforcement learning}, a joint-level controller: a policy running at \SI{50}{Hz} adds bounded corrections directly to the servo targets (flap and twist of each wing, elevator) of a \SI{5}{Hz} open-loop gait.

## 47. Mask Fields in Video Diffusion Transformers: Diagnosing and Calibrating Internal Localization for Training-Free Editing

**Topics:** Perception & SLAM<br/>
**Authors:** Tong Zhang, Yuxuan Cheng, Bangjie Yin, Bo Li, Yun Peng<br/>
**Submitted:** 2026-12-31 08:34 UTC<br/>
**arXiv:** [2612.50053](https://arxiv.org/abs/2612.50053)

Training-free video editors often turn subject-token cross-attention from a hand-picked block into a spatio-temporal mask restricting where generation may change. Probing video diffusion transformers across blocks, backbones, and model scales reveals this signal does not behave like a coherent mask; instead, it forms an unstable latent field that shatters into scattered spatial islands and shifts sharply between consecutive frames. Intuitive layer heuristics fail in opposite directions: FlowDirector's hand-picked extraction block is the most fragmented in the network, whereas the most coherent block is an unselective trap diffusing across much of the scene. This exposes a structural split. Spatial fragmentation and temporal jitter are repairable after extraction, whereas missing figure-ground separation cannot be recovered by any smoother and requires layer selection. Natural transplants from image editing also fail on video backbones because video self-attention graphs are nearly fully connected across blocks and the frame axis is homogeneous rather than directional. We propose MAFIC, a training-free mask-field calibration framework reading all signals from the editor's existing forward pass. MAFIC scores blocks by figure-ground separation under an area prior, merges spatial fragments via local attention-conductance diffusion guided by adjacent-token self-attention affinities, and aligns consecutive frames with zero-phase bidirectional exponential filtering. Across FiVE and TGVE-2023, MAFIC stabilizes edit masks on nearly every video, jointly improves spatial overlap and temporal stability over FlowDirector, reduces background leakage without degrading target synthesis, remains effective when external segmenters fail on source-absent inserted objects, and lets FlowDirector remove velocity averaging for substantial latency reduction while exceeding default mask quality on both axes.

## 48. StickRUA: From Mind to Humanoid Motion with Stick Figures

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Liang Qin, Haolin Song, Sen Xu, Delong Li, Min Wang, Wengang Zhou, Zhihui Peng, Houqiang Li<br/>
**Submitted:** 2026-12-31 07:58 UTC<br/>
**arXiv:** [2612.50021](https://arxiv.org/abs/2612.50021)

Robot-use agents bring pretrained reasoning to embodied tasks, yet directing the whole body of a humanoid remains challenging. Task-level commands leave the coordination of body parts underspecified, while joint control requires responses to balance and contact disturbances at rates beyond current reasoning models. We present StickRUA, a framework that lets a reasoning agent (System~2) program whole-body motion directly from language and onboard observations. The agent queries scene geometry, writes synchronized trajectories for the head, pelvis, wrists, and ankles of a stick figure, and uses the observed outcome of each stage to generate the next motion. A unified policy, StickMimic (System~0), learns to execute these programs by preserving all six trajectories while adapting tracking feedback to the physical demands of precise interaction, highly dynamic motion, and terrain traversal. Across six task categories, StickRUA achieves 91.9\% success in simulation compared with 56.8\% for the strongest baseline, and 83.1\% on a physical humanoid. Project~page: stickrua.github.io.

## 49. FuExoMLP: Lightweight state-conditioned mapping of future covariates for time series forecasting

**Topics:** Perception & SLAM<br/>
**Authors:** Chenhao Shi, Chun Zhang, Wenhao Zhang, Guozhen Zhang, Shaoxiong Pang, Yuhan Wu, Changxia Gao, Qingsong Wen et al.<br/>
**Submitted:** 2026-12-31 07:45 UTC<br/>
**arXiv:** [2612.49998](https://arxiv.org/abs/2612.49998)

In Time Series Forecasting with Exogenous Variables (TSF-X), future covariates may be known or supplied as forecasts; many models process the full future sequence jointly, leaving open when step-wise covariates suffice and how recent target states shape responses. We propose FuExoMLP, a lightweight Multilayer Perceptron (MLP) forecaster separating historical trajectory projection from horizon-local future mapping: a shared mapper acts step-wise on aligned covariates, optionally conditioned on a compact recent-state summary. This design models non-additive state--exogenous interactions at linear horizon complexity without cross-horizon coupling, supports a selectable time-aware candidate with fixed-weight branch fusion, and transfers as FuExoAdapter to other backbones. Theoretically, we establish conditional sufficiency for horizon-local inputs to preserve Bayes risk, quantify the squared-loss cost of locality, and characterize state-conditioned expressivity. Across 12 TSF-X datasets, FuExoMLP attains the best average ranks against nine baselines; horizon-local mapping outperforms a matched full-window mapper on 22/24 tasks (14/16 non-wind), and FuExoAdapter improves over MLP fusion on four backbones. In provincial day-ahead load forecasting, FuExoMLP cuts mean squared error by 21.7% over the dual-correlation baseline DAG and reduces training step time nearly sevenfold. Code will be open-sourced upon acceptance.

## 50. Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yaoting Huang, Yifu Yuan, Yue Wang, Yutong Li, Shuoheng Zhang, Hongyao Tang, Pengyi Li, Yi Ma et al.<br/>
**Submitted:** 2026-12-31 07:38 UTC<br/>
**arXiv:** [2612.49986](https://arxiv.org/abs/2612.49986)

Memory is essential for long-horizon robotic manipulation: robots must remember task progress and retrieve historical visual details. The key lies in accurately associating the current task with relevant memory. We propose OnCue, a hierarchical memory framework that supports task-guided recall. Language descriptions record task progress, while subtask indices address the corresponding historical visual memories; scene-level and object-level memory preserve scene layout, object appearance, and location. The high-level planner generates the current subtask, selects relevant completed stages for visual-memory retrieval, and predicts bounding boxes around task-relevant objects in the current observation for future memory storage; the low-level executor combines the current image, subtask, and retrieved visual memory to execute manipulation. We evaluate OnCue on RMBench and RoboTwin-MeM, achieving average success rates of 84.0% and 95.8%, respectively, outperforming the strongest baseline by 16.2 and 19.8 percentage points. We also evaluate on three tasks across two real robot platforms, achieving an average success rate of 88.3%. We further conduct ablation studies and demonstrate the importance of memory design for long-horizon robotic manipulation.

## 51. Which Score Centering Errors Matter? Tail Approximation and Optimizer Dynamics in LLM Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xiaokai Wei<br/>
**Submitted:** 2026-12-31 07:37 UTC<br/>
**arXiv:** [2612.49984](https://arxiv.org/abs/2612.49984)

Score centering for off-policy reinforcement learning requires an expectation over the rollout policy's vocabulary. To reduce communication, implementations transmit the top-$K$ probabilities and approximate the rest. How much does training benefit from recovering the missing information? Under clipped importance sampling, one scalar suffices to recover the exact correction for every head token. The remaining error concerns how the effective mass is distributed within the tail. Although this residual accounts for most of the logit-space centering error, correcting it alone reduces average accuracy by 8.1 percentage points in a three-seed experiment on a 4B LLM. Once the total mass is correct, the drop shrinks to 0.3 points. At a lower learning rate, correcting the residual alone improves accuracy on average. We also find that the scalar estimate that best preserves the batch gradient differs from the one that minimizes token-level error. Our estimator, log-normal score centering (LN-SC), uses the dispersion of the transmitted probability ratios to estimate the effective tail mass. With eight entries per token, it is competitive with top-32 centering on several reasoning and coding tasks at one quarter of the communication cost.

## 52. ConsCa: Context-Aware Scale Estimation for Long-Horizon Monocular 3D Reconstruction

**Topics:** Perception & SLAM<br/>
**Authors:** Xiaohan Lu, Haocheng Tang, Jiaqi Zhang, Chuanmin Jia, Siwei Ma<br/>
**Submitted:** 2026-12-31 07:07 UTC<br/>
**arXiv:** [2612.49943](https://arxiv.org/abs/2612.49943)

Scale drift remains a central challenge in long-horizon monocular 3D reconstruction, progressively distorting camera trajectories and scene geometry. Repeated global bundle adjustment (BA) can be costly for optimization-based systems, while streaming feed-forward methods may struggle to maintain a consistent scale reference from compressed or selectively retained historical information. To address these limitations, we introduce ConsCa, which uses context-aware scale estimation to provide a persistent scale reference for local motion optimization. Specifically, a recursive estimator reconciles predictions from a multi-view 3D foundation model (3DFM) across overlapping windows. It fuses same-view depth ratios from overlapping windows with sparse metric-depth observations tied to a common scale reference. In this recursive fusion, the estimator adapts its temporal scale prior to window overlap. It estimates each window's scale while accounting for uncertainty in both historical estimates and current observations, balancing local agreement with persistent scale anchoring. ConsCa then uses these window scale estimates to derive translation-magnitude constraints from camera centers predicted by the 3DFM. Together with relative rotations refined using RGB correspondences, these constraints guide joint optimization of poses and depths in local BA without global trajectory optimization. The optimized poses and consolidated, scale-aligned depths then support dense point-cloud reconstruction. Experiments demonstrate that ConsCa achieves the lowest average ATE RMSE on KITTI, VBR, and Kimera-Multi, which include trajectories longer than 1 km, with a 30.9\% reduction relative to the second-best method on VBR. It also achieves the highest F1 scores across the four dense-reconstruction benchmarks in the main comparison.

## 53. Across Prompts or Within Groups? Selective Continuation for Group-Relative Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xiang Chen, Kong Wang<br/>
**Submitted:** 2026-12-31 06:50 UTC<br/>
**arXiv:** [2612.49920](https://arxiv.org/abs/2612.49920)

A math model can give the right answer long before it stops writing. With a fixed token budget, should we finish all responses to some prompts or select responses within each group? We decompose the group-centered policy gradient by how many completions each term requires. This yields an unbiased estimator and a criterion for when finer selection helps. In a frozen audit of 768 groups of eight math responses, reallocating tokens across prompts reduces gradient mean squared error by 29.50% relative to PAIR at similar cost. A learned prior and one draw per prompt reduce it by 39.04%. Finer selection reduces the remaining error by 2.54% (97.5% CI $[-1.24,6.30]$). At a 384-token cap, a stratified prior for unboxed responses reduces group-centered residual variance by 13.22% in replay. Online, we combine one draw per prompt with a binary first-box prior at a 719-token cap. At half budget, our mean accuracy across three seeds exceeds that of full generation by 4.952 percentage points. At full budget we lead both baselines on one seed and trail both on another. A gradient safeguard stops the third run at 73.568% of budget.

## 54. Who Gets to Interrupt? A Measured-Latency Diagnostic Study of Simulated Audio-Visual Manipulation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Shengzhe Fan<br/>
**Submitted:** 2026-12-31 06:22 UTC<br/>
**arXiv:** [2612.49881](https://arxiv.org/abs/2612.49881)

When a moving robot arm hears a nearby person speak or clap, inference latency consumes physical execution time under the prior command. Under this deadline pressure, native audio-visual policies and modular speech-separation cascades fail in opposite regimes rather than producing a clean winner. We introduce MidMotion, a simulated 50 Hz ManiSkill3 diagnostic harness and technical report that charges measured synchronous GPU latency directly to command availability. On a one-shot blind suite of 108 paired episodes across four held-out synthetic voices, a pretrained-specialist modular separation-with-fallback cascade (MOD-SEP-FB, train-split calibration only) reaches 92/108 (85.19%) strict success vs. 76/108 (70.37%) for a frozen native policy trained on non-overlapping audio (GRPO-V4), a confirmatory +14.81 pp gain (95% paired t-CI [+5.12, +24.51] pp, Holm p=0.0092). Yet closer diagnostics bound both paradigms: over unseparated MOD-CAS (88/108), separation-with-fallback adds a non-significant +3.70 pp (p=0.3482), and native policies lead single-speaker episodes (51-53/54 vs. 48/54). Offline counterfactual anchor-swap probes under small-scale fine-tuning stall at 19.4-33.3% exact pair accuracy despite 79.2-87.5% clean controls (registered INTERMEDIATE). On zero-retuning recorded human audio (Suite 3A, carrying a GPU-1 canary-halt deviation), modular separation leads hybrid cocktail switches (14/18 vs. 5/18) and avoids cough false pauses (0/3 vs. 2/3), whereas on composed real claps the modular heuristic detector fires on 0/9 episodes while native policies pause early and reach 8/9-9/9 (left ambiguous against generic impulsive braking by the cough false pauses). All closed-loop trials are simulated with single-seed frozen checkpoints and four held-out synthetic speakers in Suites 1-2 and hybrid Suite 3A operator speech.

## 55. What Expert Tasks Teach Inkling: Reinforcement Learning for Professional Work

**Topics:** Learning & Embodied AI<br/>
**Authors:** Sushant Mehta, Edwin Chen<br/>
**Submitted:** 2026-12-31 05:05 UTC<br/>
**arXiv:** [2612.49801](https://arxiv.org/abs/2612.49801)

Professional work often turns on a detail that the request does not mention, such as a line in a patient's chart that makes a routine discharge unsafe. We ask how far reinforcement learning (RL) on expert-written tasks improves a model at such work. We post-train Inkling 2 Small, an open-weight model, on 3,874 such tasks, one model each for healthcare, finance, and law and one for tax and accounting, with the reward computed from each task's expert rubric. On Dayjob, Surge's benchmark of long workplace assignments, an attempt passes if it meets at least 95% of its task's criteria and, in law, also survives a check for false statements. The pass rate rises from 10.1% to 37.2% in healthcare, from 14.0% to 24.8% in finance, from 2.0% to 11.0% in law, and from 1.2% to 6.4% in tax, with a smaller and less certain gain in accounting (3.6% to 6.0%). Tools, time limit, and criterion judge all differ from training. In healthcare, training closes about two thirds of the gap to the best of the 56 models on the public leaderboard. Healthcare improves most on urgency, follow-up, and diagnosis, finance more evenly, and documents in both leave out less of what is required. In both domains, the trained model also more often acts on the detail that should decide a case instead of mentioning it and moving on.

## 56. Identifying Optimal Decisions from Local Information in Reinforcement Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Zuyuan Zhang, Sizhe Tang<br/>
**Submitted:** 2026-12-30 23:35 UTC<br/>
**arXiv:** [2612.49488](https://arxiv.org/abs/2612.49488)

An action can change future state visitation without changing expected return under the reference continuation, yet become decisive after downstream policy improvement. We formalize decision observability in fully observed Markov decision processes (MDPs) with horizon $H$, showing how local reward derivatives factorize into visitation, reward-independent influence, and task-dependent contrasts that can mask such influence. Second-order task information identifies the objective at almost every reference policy, but recovery is not uniformly stable; under a fixed-reference oracle, worst-case decision identification requires order $H$. Adaptive local scalar-return queries can require exponentially many episodes, whereas complete reference trajectories suffice with polynomially many on the same family. A single centered reward probe reduces the worst-case sufficient order to two, enabling stable \emph{Decision Reconstruction} without altering the task objective. Estimating influence from offline trajectories improves return in 58 of 60 matched-critic runs and ties in two across 17 task configurations.

## 57. I-Init: IMU-Only Initialization for Learning Inertial Odometry

**Topics:** Perception & SLAM<br/>
**Authors:** Weison Huang, Xiang Fei, Junyi Geng, Wenshan Wang, Sebastian Scherer, Yuheng Qiu<br/>
**Submitted:** 2026-12-31 18:42 UTC<br/>
**arXiv:** [2612.51123](https://arxiv.org/abs/2612.51123)

State initialization in simultaneous localization and mapping (SLAM) typically relies on exteroceptive sensors or ground-truth states. However, exteroceptive sensors might fail under challenging conditions, such as aggressive motion, geometry degradation, and poor illumination. Inertial Measurement Units (IMU) are robust to environmental changes. This motivates a fundamental question: Can the state be initialized using only IMU? We present I-Init, an IMU-only method that initializes the gravity direction, velocity, and gyroscope bias during motion. I-Init leverages a unified Transformer-based Motion Network that predicts body-frame velocity and roll and pitch from IMU measurements. The same predictions serve both initialization and odometry. I-Init achieves comparable accuracy with visual-inertial methods. On EuRoC, I-Init achieves a higher initialization success rate, 95% versus VINS-Mono's 51%. It also attains a lower average gravity-direction error than VINS-Mono (1.45 degree versus 1.61 degree). On EuRoC, Blackbird, and TLIO, odometry initialized by I-Init stays within 0.07~m absolute trajectory error of ground-truth-initialized odometry.

## 58. Generalization Under Imperfect Geometry: An Empirical Study of LLM-Based Robot Coding Agents

**Topics:** Manipulation & Grasping<br/>
**Authors:** Qingxiang Zhu, Junjie Lu, Chuheng Zhang, Yaowei Zheng, Chonghan Liu, Ge Zhang<br/>
**Submitted:** 2026-12-31 18:32 UTC<br/>
**arXiv:** [2612.51095](https://arxiv.org/abs/2612.51095)

Code-based robot-use agents (RUAs) have achieved high success rates on manipulation benchmarks ranging from tabletop grasping to complex kitchen tasks. Humans continuously adjust their reach by observing their hands as they approach an object. In contrast, many RUAs rely on grasp points computed from depth measurements and camera calibration, making them vulnerable to sensor errors and degraded visual inputs in real-world settings. In this work, we investigate the robustness of GPT-based RUAs to unreliable spatial information in simulated manipulation tasks. We find that these agents can successfully complete tasks even when target coordinates are missing or systematically biased. Across all four levels of camera translation bias, models with higher clean success rates also achieved higher success rates under bias. Both Astra models outperformed SOL, especially at the largest offset. At reduced image resolutions, GPT 6.2 Astra retains much of its performance. Our analysis suggests that this robustness may stem from a strategy of approaching targets through shorter, incremental movements, allowing the agent to observe the gripper more frequently and correct its trajectory through visual feedback.

## 59. Evolving Physics Simulators via Next-Frame Prediction with Agent Swarms

**Topics:** Motion Planning & Control, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Lunjun Zhang, Jimmy Ba<br/>
**Submitted:** 2026-12-31 18:17 UTC<br/>
**arXiv:** [2612.51061](https://arxiv.org/abs/2612.51061)

Humans develop a mechanistic model of the physical world through interpretable theories, and improve them with data using the scientific method. Video world models also improve with data, but store their knowledge in weights rather than verifiable symbolic laws. How can a physics simulator, which expresses such laws in code, learn from data as well? We show that a physics simulator can be evolved by minimizing next-frame prediction error on real-world robot videos, with agent swarms in place of gradient descent. The agents reconstruct a 3D world from past frames, unroll the robot's next actions, and rewrite the simulator's source code, physics included. After nearly 10,000 agent hours, the evolved simulator and its real-to-sim codebase significantly outperform Cosmos 3 Super (64B) on a held-out validation set, in pixel metrics and AI judge preference. The agents built new solvers for physics beyond MuJoCo and Newton, and the simulator outperforms both on the validation set and 16 of 20 published lab experiments. Finally, across 40 robot tasks in our evolved simulator, including humanoid whole-body control, frontier LLMs can already outperform vision-language-action (VLA) and world-action models (WAM) in model-free control, and by even more in model-based control. From pixels to physics to control, next-frame prediction can evolve a mechanistic world model that science can verify and robots can use. Website: https://www.cs.toronto.edu/~lunjun/evolving-physics-simulators/

## 60. Adaptive Scene Change-Based Loop Closure Detection via a Pyramid- and Heap-Based Dual-Codebook

**Topics:** Perception & SLAM<br/>
**Authors:** Kuo-Liang Chung, Li-Hsun Huang<br/>
**Submitted:** 2026-12-31 07:39 UTC<br/>
**arXiv:** [2612.49991](https://arxiv.org/abs/2612.49991)

Loop closure detection (LCD) is a key component in simultaneous localization and mapping (SLAM) systems, as it mitigates drift accumulation and ensures global map consistency. In this paper, we propose an adaptive scene change-based LCD algorithm via a pyramid- and heap-based (PH-based) dual codebook. First, different from the existing table-based codebook design, we propose a PH-based dual-codebook that provides fast codeword search and update. In addition, a proposition is offered to guarantee the time cost reduction, but without changing the codeword search and update results. Second, we propose an adaptive scene change- and codeword histogram-based method, which is different from using the static thresholding mechanism in the existing methods, to search the candidate LCD images for each query image, improving LCD accuracy. Based on nine public datasets, comprehensive experimental data demonstrate that on average, our LCD algorithm achieves the best LCD accuracy and the lowest runtime relative to the eleven state-of-the-art methods. Particularly, by employing the patch-based DINOv2 feature vectors into our algorithm, the accuracy advantage in detecting loop closure under large viewpoint changes is also illustrated.

## 61. Intermediate-Goal-Informed Scorer for Long-Horizon Goal-Conditioned RL

**Topics:** Manipulation & Grasping, Learning & Embodied AI, Humanoids & Legged Robots<br/>
**Authors:** Jinwoo Choi, Jung-Taak Kim, Sang-Hyun Lee, Seung-Woo Seo<br/>
**Submitted:** 2026-12-31 04:05 UTC<br/>
**arXiv:** [2612.49737](https://arxiv.org/abs/2612.49737)

Long-horizon goal-conditioned reinforcement learning faces a central challenge in reliably distinguishing which primitive actions are useful for distant goals. As the goal becomes more distant, action-dependent differences can become weak relative to estimation noise, making primitive-action discrimination increasingly difficult. Prior work has addressed this challenge through hierarchical methods using intermediate goals and flat methods learning long-horizon values or goal-reaching relations. However, hierarchical methods introduce additional complexity, while accurate long-horizon estimation in flat methods does not necessarily ensure effective primitive-action discrimination. To address this challenge, we propose the Intermediate-Goal-Informed Scorer (IGIS), which learns a more discriminative representation for primitive-action scoring. IGIS constructs a goal-conditioned action scorer from state-action and state-goal representations and strengthens the distant-goal representation by distilling shorter-horizon information from intermediate-goal representations along offline trajectories. This enables more effective discrimination among candidate actions while requiring neither subgoal generation nor hierarchical execution at test time. Across challenging long-horizon locomotion and manipulation benchmarks, IGIS shows consistent gains over strong baselines.

## 62. Optimal Task Assignment and Robust Tube-Based Formation Control for Multi-Agent Spacecraft Proximity Operations & Docking

**Topics:** Motion Planning & Control<br/>
**Authors:** Michael Wozniak, Smriti Nandan Paul<br/>
**Submitted:** 2026-12-31 18:42 UTC<br/>
**arXiv:** [2612.51120](https://arxiv.org/abs/2612.51120)

Formations of cooperating chaser spacecraft can support debris removal and on-orbit servicing, but using them requires deciding which chasers dock while the others hold formation. This paper compares three rules for selecting two docking chasers from a formation of eight. The first selects the two closest chasers. The second ranks chasers by a single-agent calculus of variations (COV) cost. The third scores pairs with a joint COV cost that includes docking ports and a collision penalty. A linearized Kalman filter estimates the relative states before assignment, and the closed-loop simulations start from the estimated state. One tube-based robust model predictive controller (TRMPC) guides the docking pair, and a second returns each remaining chaser to its station. Over 100 simulated formations, the closest-agent, single-agent, and joint rules dock in 81, 87, and 83 cases. The first two rules select different pairs in 30 formations. In the 14 of these where both pairs dock, single-agent COV lowers control effort by 11% and tracking cost by 17% at the median. When a minimum separation of 2 m between all chasers is also required, the three rules succeed in 42, 42, and 36 cases, and the fleet separation fell below 2 m in 131 of the 251 docked runs. The COV cost is therefore a useful criterion for assigning docking roles, and fleet-wide separation requires better prediction of neighboring spacecraft.

## 63. AutoStriking: Agile and Autonomous Robot Tennis with Onboard Perception

**Topics:** Manipulation & Grasping, Motion Planning & Control<br/>
**Authors:** Pengfei Guo, He Kong<br/>
**Submitted:** 2026-12-31 16:52 UTC<br/>
**arXiv:** [2612.50881](https://arxiv.org/abs/2612.50881)

A robot playing tennis must judge incoming shots while moving, even as its motion changes what it can observe and which strokes remain feasible on the next shot. We present AutoStriking, a legged manipulation system that learns to sustain rallies without a prescribed stroke for each shot. Two task rewards evaluate the swing and the outgoing ball. A generalized impact time lets us score alignment and normal closing speed for both hits and near misses. On contact, we compute a generalized return trajectory to score clearance and landing position even when the net stops the ball. We train a detection encoder jointly for trajectory prediction and whole-body control. At execution time we remove the prediction head. The policy generates whole-body actions directly from shared features of the detection history and the robot's own state. In closed-loop simulation with modeled onboard sensing, a virtual opponent selects baseline shots predicted to be reachable from the robot's position. In the main experiment, two independently trained policies returned 80.0% and 86.8% of incoming shots in bounds. With the same budget of 10,000 iterations, removing trajectory supervision reduced these rates to 19.3% and 33.1%. The full policies achieved 89 pairs of consecutive in-bounds returns with at least 2 m of net horizontal base displacement on each stroke.

## 64. Multi-Turn Hierarchical Policies with Consensus Distillation for Dense Video Captioning

**Topics:** Perception & SLAM, Learning & Embodied AI<br/>
**Authors:** Vivienne Huiling Wang, Tinghuai Wang, Joni Pajarinen<br/>
**Submitted:** 2026-12-31 16:41 UTC<br/>
**arXiv:** [2612.50856](https://arxiv.org/abs/2612.50856)

Dense video captioning requires deciding which events to describe, when they occur, and how to describe them. A sequence-level reward gives little guidance on which decisions to reinforce. We present HiCoD, a hierarchy in which a planner specifies each step as a language subgoal and an executor locates and describes it. To train both policies, we develop a multi-turn hierarchical reinforcement learning algorithm that estimates how each subgoal, interval, and caption changes the expected final score. Even a high-scoring rollout can miss steps that others capture. We propose cross-level consensus distillation, in which agreement among the executor's predictions across rollouts guides which steps enter the plan. The resulting sequence of subgoals and timestamped captions trains both policies. On YouCook2 and ViTT, HiCoD surpasses existing methods in captioning and localization with two backbones.

## 65. DualRepNet: Exploiting Complementary Evidence for Event-Based Tiny Object Detection

**Topics:** Navigation & Autonomy<br/>
**Authors:** Jaekyeong Choi, Sunghwan Yoo, Yong Ju Jung<br/>
**Submitted:** 2026-12-31 16:10 UTC<br/>
**arXiv:** [2612.50796](https://arxiv.org/abs/2612.50796)

Event cameras suit tiny unmanned aerial vehicle detection owing to their high temporal resolution, yet identifying the events of targets only a few pixels in size remains difficult. Such targets leave few appearance cues, and their events appear fragmented and intermittent amid background clutter and sensor noise. Most existing methods encode prior knowledge of target motion through losses or learned modules, so the basis for deciding which events belong to a target remains implicit in the learned features. We observe that a passing target tends to produce more events than the usual activity at each location for a short time, and that its events tend to occur together with neighboring events. Based on these tendencies, we propose DualRepNet, which computes two forms of evidence, temporal distinctiveness and local spatiotemporal coherence, from raw events without learning or motion estimation. The evidence is kept separate from the features and provided again at every encoder and decoder stage as a condition for feature refinement, and its support relations connect related voxels beyond the convolution kernel. On EV-UAV, the proposed method improves the intersection over union by 11.3 percentage points and reduces the false alarm rate by 65.8% compared with PACT, with fewer parameters.

## 66. Where to Focus Matters: Cubic Unfolding Interaction for Efficient Semi-Dense Feature Matching

**Topics:** Perception & SLAM<br/>
**Authors:** Leyang Wang, Kezhi Wang, Hao Zhao, Zonghai Chen, Qinglei Wang, Xingxing Zuo, Jikai Wang<br/>
**Submitted:** 2026-12-31 14:11 UTC<br/>
**arXiv:** [2612.50547](https://arxiv.org/abs/2612.50547)

Image feature matching establishes reliable correspondences across views and underpins camera pose estimation, 3D reconstruction, and visual localization. Recent detector-free methods improve accuracy through attention-based interaction, but such designs suffer from substantial computational redundancy. Mamba offers a linear-complexity alternative, yet existing scanning strategies are mainly designed for single-image representation learning and lack explicit modeling of cross-image dependencies required for feature matching. To overcome these limitations, we propose CUPID, a novel detector-free Mamba matching framework that enhances cross-image interaction under a linear-complexity feature interaction paradigm. Specifically, Cubic Unfolding Scan constructs reference-centered cross-image scan paths to capture diverse pairwise dependencies, while the Prior-guided Interaction Mamba Module steers state propagation toward informative matching regions. We further introduce a training-only privileged context adaptation module that leverages frozen VGGT-$Ω$ to enhance pairwise interaction learning without additional inference cost. Extensive experiments on multiple benchmarks demonstrate that CUPID achieves superior performance among semi-dense methods, improving the pose estimation AUC@$5^\circ/10^\circ/20^\circ$ on MegaDepth to 65.2/78.2/87.1, while maintaining a favorable accuracy-efficiency trade-off.

## 67. How Close-Up Framing and Hold Time Constrain Anticipatory Motion in Robotic Endoscopy

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yanchong Xue, Wanting Zhang, Lingtao Yu, Guochao Zhang<br/>
**Submitted:** 2026-12-31 08:50 UTC<br/>
**arXiv:** [2612.50073](https://arxiv.org/abs/2612.50073)

A robotic endoscope may need to move before an external cue identifies which grasper jaw to inspect. Two crops of the same image can require different initial rotations. Because digital panning is rate-limited, extending a close-up can exclude paths that otherwise meet the alignment deadline. Working backward from both inspections, we identify feasible initial crop centers and construct a shared framing sequence until the cue. Matching motion bounds with feasible trajectories yields the minimum initial rotation for a required hold or the latest release within an angular budget. We screened 64 assemblies across four closed-loop CoppeliaSim tasks with 13 calibrated viewpoints, selecting at most one crop pair per assembly. In 17 assemblies, all with added occlusion and a late cue, shifting the crop center alone increased the required rotation. Allowing a shorter hold reduced initial rotation by 1.94° on average. The median hold reduction was 60 ms, and the minimum margin against image drift narrowed in 16 cases. Holding the shifted crop one frame beyond the predicted limit ruled out every path within the original angular budget. Releasing it at the limit restored the original camera trajectory and correction command for either jaw in all 17 assemblies.

## 68. Metamorphic Tensegrity Robot with Large Deformation and Variable Stiffness Capabilities

**Topics:** Navigation & Autonomy, Humanoids & Legged Robots<br/>
**Authors:** Ryota Kobayashi, Koichi Suzumori<br/>
**Submitted:** 2026-12-31 08:25 UTC<br/>
**arXiv:** [2612.50044](https://arxiv.org/abs/2612.50044)

Tensegrity structures offer exceptional volume to weight efficiency; however, achieving large scale structural deformation while maintaining structural stability and controllable stiffness remains a significant challenge. This research proposes a metamorphic tensegrity structure capable of autonomous deployment, substantial shape morphing, and active stiffness modulation. The system integrates pneumatically extensible cylinders with newly developed stretchable McKibben muscles. By utilizing a composite thread configuration, these muscles maintain their ability to contract and vary structural stiffness even when pre stretched to significant elongation. We implement a computational framework based on evolutionary algorithms to optimize actuator combinations for diverse tasks. Experimental results demonstrate that the structure can effectively transition between a compliant mobile robot, capable of rolling and inchworm like locomotion, and a stable configuration for applications such as temporary bridge support.

## 69. STGSD: Street Gaussians with DIFIX for High-Quality Novel View Synthesis

**Topics:** Perception & SLAM, Navigation & Autonomy<br/>
**Authors:** Wenhao Chen, Shenxin Wu, Feipeng Zhang, Zequan Bao, Yongxin Ge<br/>
**Submitted:** 2026-12-31 07:59 UTC<br/>
**arXiv:** [2612.50024](https://arxiv.org/abs/2612.50024)

Photorealistic reconstruction of dynamic urban scenes is important for autonomous driving simulation and novel-view synthesis. Although Street Gaussians provides an efficient compositional representation of static backgrounds and moving vehicles, its performance is still limited by the narrow camera trajectories and insufficient viewpoint coverage of driving datasets. Consequently, renderings from novel viewpoints often contain blurry textures, floating artifacts, and incomplete structures. To address this problem, we propose Street Gaussians with DIFIX (STGSD), a DIFIX-enhanced Street Gaussian framework for high-quality dynamic street-scene reconstruction. During training, STGSD leverages DIFIX in two complementary ways: enhancing renderings from observed views to improve overall image quality, and generating high-quality pseudo novel-view targets around the captured trajectory to improve the reconstruction fidelity of static scene regions. The former improves the clarity of captured-view supervision, while the latter provides high-quality auxiliary supervision for under-constrained viewpoints. Together, these two forms of supervision enable STGSD to produce fewer artifacts, sharper renderings, and higher-quality 3D reconstruction. The resulting Gaussian representation directly supports novel-view rendering without additional diffusion-based post-processing at inference time. Experiments on the Waymo Open Dataset and KITTI demonstrate that STGSD improves novel-view rendering quality and reduces reconstruction artifacts while retaining an efficient compositional representation for autonomous-driving scene reconstruction.

## 70. SurgTree: Instrument-Part Trees for Stereo-Temporal Surgical Instrument Segmentation

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Yahui Zhou, Xinning Yao, Tianhang Liu, Yanfei An, Jingjing Wang, Haozhe Cui, Fugen Zhou, Xiangzhi Bai et al.<br/>
**Submitted:** 2026-12-31 05:22 UTC<br/>
**arXiv:** [2612.49816](https://arxiv.org/abs/2612.49816)

Surgical instruments often differ only in small parts, such as the wrist and clasper, that may be degraded in the current view yet visible in the other stereo view or an earlier frame. Exploiting such cues requires knowing which part belongs to which instrument across observations, which neither single-frame part-aware methods nor instrument-level stereo-temporal methods provide. We propose SurgTree, a causal stereo framework that represents each instrument as an instrument--part tree, whose root and parts refine each other, and uses these trees as the unit of evidence across views and time. The trees of each instrument form an evidence forest, whose part evidence, together with the matched historical roots, is read jointly with reliability-weighted attention and routed separately to recognition and localization, while masks are still decoded from current-frame features. SurgTree achieves the highest ChIoU and mcIoU among the compared methods on EndoVis 2018, EndoVis 2017, and GraSP, with the largest per-class gains on instruments that prior methods often misrecognize.

## 71. SAIS-Net: Structure-Aware Instance Segmentation Network for Robotic Embryo Biopsy

**Topics:** Manipulation & Grasping, Perception & SLAM<br/>
**Authors:** Lin Wang, Jiehua Li, Huixi Li, Sheng Zhang, Jiaxi Wang, Yu Chen, Feng Yang, Sheng Yao<br/>
**Submitted:** 2026-12-31 05:18 UTC<br/>
**arXiv:** [2612.49814](https://arxiv.org/abs/2612.49814)

Accurate identification and localization of individual blastomeres and robotic micromanipulation end-effectors are essential for robotic cleavage-stage embryo biopsy in preimplantation genetic testing (PGT). However, dense blastomere overlap, indistinct boundaries, and redundant instance predictions challenge reliable visual perception. In this study, we propose a Structure-Aware Instance Segmentation Network (SAIS-Net) for integrated instance and semantic segmentation of embryo biopsy scenes. First, a structure-aware encoder combines local morphological features with image-level spatial context to predict the existence probability and identity embedding of each blastomere candidate. Second, a quality estimator evaluates the suitability of each candidate region for mask prediction. A determinantal point process (DPP)-based instance selector integrates existence probabilities, identity similarities, and quality scores to select representative candidates for distinct blastomeres. Third, a coarse-to-fine mask generator is designed and progressively refines the instance masks of the selected candidates. In parallel, a semantic segmentation branch delineates the overall blastomere region, the zona pellucida, the holding pipette, and the biopsy pipette. We built an EmbryoBiopsy dataset comprising 493 microscopic images with 2,016 annotated blastomeres and further evaluate the proposed SAIS-Net on the public CleavageEmbryo dataset. SAIS-Net achieves an average precision (AP) of 76.03% and an average recall (AR) of 83.95% on the self-built EmbryoBiopsy dataset, and an AP of 82.53% and an AR of 87.70% on the public CleavageEmbryo dataset. These results demonstrate the effectiveness of SAIS-Net in distinguishing overlapping substructures of cleavage-stage embryos and providing visual information for robotic embryo biopsy.

## 72. Data-Driven Approach to Detecting Operator Distractions in VR-Based Teleoperation

**Topics:** Manipulation & Grasping<br/>
**Authors:** Simon Johansson, Martin Längkvist, Andrey Kiselev<br/>
**Submitted:** 2026-12-31 01:34 UTC<br/>
**arXiv:** [2612.49546](https://arxiv.org/abs/2612.49546)

Adaptive autonomy could let a robot take over when its remote operator's attention lapses, but a timely estimate of when that happens is needed. This paper investigates whether operator distractions can be detected from the behavioural signals during a robot teleoperation task. In the experiment, operators controlled a simulated UR10 arm in a pick-and-place task with a VR-based teleoperation interface. A spatial distractor (a colored sphere appearing around the head with a bell sound) or a cognitive distractor (an arithmetic problem shown in front of them) appeared randomly, typically every 12-18s (median 15.1s). We recorded 65.6min of head, eye, pupil, controller and robot-proxy data at 90Hz from four participants (135 spatial and 123 cognitive events). Spatial distractors produced a large orienting response in every participant, whereas cognitive distractors left the head pose still and only shifted gaze and slowed the hand. Under leave-one-participant-out evaluation, gradient-boosted trees and an LSTM detected spatial distraction with an AUROC of 0.79 - 0.80, and the boosted trees found 92% of spatial events with a median latency of 1.5s, against a permutation baseline of 40%. Cognitive distraction was harder (AUROC 0.70; 46% of events against 22%), and the head-to-target angle used in earlier model-based work performed at chance on it (AUROC 0.47). Overt distractions are thus detectable from headset signals alone, whereas covert cognitive distractions need gaze and manipulation cues.

## 73. Design, Modeling, and Experimental Characterization of a Robotic Transcatheter Delivery System for Aortic Valve Replacement

**Topics:** Manipulation & Grasping<br/>
**Authors:** Harith S. Gallage, Nazia H. Dana, Ismail A. Auta, Ronghuai Qi<br/>
**Submitted:** 2026-12-30 22:59 UTC<br/>
**arXiv:** [2612.49455](https://arxiv.org/abs/2612.49455)

Accurate positioning of the delivery catheter is a prerequisite for commissural and coronary alignment in transcatheter aortic valve replacement (TAVR), whereas final positioning on commercial platforms is still done manually. This work presents a prototype robotic transcatheter delivery system featuring an omnidirectional bending joint, an adaptive grasping prismatic joint, and a compact actuation system. Geometric and compliance-corrected kinematic models that incorporate backlash and a modified Prandtl-Ishlinskii (MPI) hysteresis model are developed for robot pose prediction and feedforward control. The MPI model interpolates loops identified at calibrated bending directions, capturing the direction-dependent hysteresis of the omnidirectional joint, whose compliance is calibrated per direction by the octant lookup. The proposed models are evaluated in open-loop bench experiments, including forward, inverse, and task-space experiments, both with and without a commercial balloon catheter. With the catheter, the hysteresis-compensated inverse model followed the measured bending loop with a root mean square error (RMSE) below 3.6 degrees and a mean absolute error (MAE) below 2.8 degrees, and settled within 1.9 degrees of the commanded bending plane once the strokes were established. In leave-one-out tests, the MPI model outperformed a classical Prandtl-Ishlinskii model in every calibrated bending direction.

## 74. DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Junyu Zhang, Mingtong Zhang, Runpei Dong, Xialin He, Edison Zhu, Yuchen Zhou, Saurabh Gupta, C. Karen Liu et al.<br/>
**Submitted:** 2026-12-31 18:58 UTC<br/>
**arXiv:** [2612.51192](https://arxiv.org/abs/2612.51192)

We aim to unlock the full potential of world-action models (WAMs) in transferring their rich video knowledge of physical interactions and language grounding to robotic actions, particularly for generalization to unseen tasks. Our approach builds on two insights: (1) adapting WAMs to imagine successful video futures can also improve their action predictions, and (2) the correctness of imagined videos is easier to assess than that of actions, as it can be directly evaluated through multimodal understanding without physical execution. Building on these insights, we present DreamOne, a test-time self-improvement framework that leverages the video generation and understanding capabilities of unified WAMs for self-rewarded video dreaming. Specifically, DreamOne generates imagined future trajectories for unseen tasks and uses video understanding to evaluate and select successful rollouts. These selected videos are then incorporated into test-time finetuning, without requiring additional action demonstrations or physical interactions. Extensive experiments in simulation and real-world Franka manipulation demonstrate that DreamOne substantially improves generalization to unseen tasks while preserving existing capabilities, with further gains from iterative self-improvement. We further show that video-only training exhibits favorable scaling behavior and enables efficient adaptation without action labels, suggesting a promising direction for training general multimodal models beyond WAMs.

## 75. Silent Influence: How Minimal Inter-Agent Context Shapes LLM Behavior

**Topics:** Manipulation & Grasping<br/>
**Authors:** Samarth Raina, Vidhi Bhutani, Raj Milind Taware, Kartik Garg, Amit Dhanda, Vinija Jain, Aman Chadha, Amitava Das<br/>
**Submitted:** 2026-12-31 18:57 UTC<br/>
**arXiv:** [2612.51184](https://arxiv.org/abs/2612.51184)

Language models are increasingly deployed as agents that interact with other agents, raising the possibility that information from prior interactions may shape subsequent behavior. We investigate whether a minimal amount of inter-agent context is sufficient to produce such effects. We use evaluation as a controlled behavioral probe: responses generated by a 7B instruction-tuned model are held fixed and evaluated by four open-weight scorer models ranging from 8B to 32B parameters. Across conditions, we vary only a single sentence stating that, in an earlier exchange, the model now being evaluated had given the scorer either a low or high rating. We find that this minimal manipulation produces substantial behavioral shifts. When told it had previously received a low rating, the scorer assigns lower scores on 94% of matched tasks on average; high prior ratings produce shifts in the opposite direction. Despite evaluating identical content, scorers can criticize or praise the same aspects of a response depending on this earlier rating, while 98.4% of rationales do not acknowledge that the earlier rating was provided. We call this pattern, in which inter-agent context changes subsequent behavior without being reflected in the explanation, silent influence. Mechanistic interventions, including layerwise analysis, activation patching, and Jacobian Lens, identify a partial causal contribution from representations around layer 24 in Llama-3.1-8B. These findings highlight the need to mechanistically monitor model evaluators in scalable oversight, where explanations alone may fail to reveal interaction-driven influences on behavior.

## 76. Cross-solver multibody modelling and verification with language-model agents

**Topics:** Manipulation & Grasping<br/>
**Authors:** Zhilu Qi, Zhiwen Xiao, Gexue Ren<br/>
**Submitted:** 2026-12-31 18:55 UTC<br/>
**arXiv:** [2612.51172](https://arxiv.org/abs/2612.51172)

Multibody dynamics models are routinely exchanged across maximal-coordinate differential-algebraic engines, minimal-coordinate recursive formulations, and symbolic network tools whose reference frames, inertia conventions, and constraint representations differ substantially. When language-model agents write or convert solver inputs directly from memory, they often introduce syntax errors, convention mismatches, and unverified dynamics. Existing neutral formats provide neither machine-checkable approximation assumptions nor agent lookup guidance, whereas recent multibody language-model studies focus on single-solver code generation. This article presents a cross-solver multibody domain skill organizing modelling, translation, and verification into a closed four-stage workflow. Rather than emitting solver-specific files directly, the agent queries a read-only semantic catalogue, authors a solver-neutral rigid-body model checked for initial kinematic closure, projects it forward under explicit realization contracts and refusal boundaries, and verifies centre-of-mass positions and spatial orientations. The conversion layer achieves sub-micrometre median agreement on exact-contract elementary laws and meets position, orientation, and archival energy criteria across multibody assemblies and IFToMM benchmarks spanning five solvers. Agent evaluations combining component removals, an open-weight sweep, and failure analyses confirm the value of catalogue and workflow guidance while identifying multi-step tool execution and spatial assembly as the main open-weight bottlenecks.

## 77. It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers

**Topics:** Learning & Embodied AI<br/>
**Authors:** Zengyi Wo, Yukang Cao, Shiyu Zhang, Zeyu Lou, Chengjing Yuan, Wende Tan, ZY Cui, Jingkang Yang et al.<br/>
**Submitted:** 2026-12-31 18:41 UTC<br/>
**arXiv:** [2612.51119](https://arxiv.org/abs/2612.51119)

A failed trial reveals where a vision-language-action (VLA) policy struggles but offers no example of a better action. We introduce RoboITT, a post-training method that replays a failed trial at two points. A proactive takeover teaches prevention before the first visible error. A reactive takeover teaches recovery at error onset. We reset and replay to the selected state. In simulation, the frozen policy or a program supplies new actions. On hardware, the policy or a human takes over. We mask replayed actions and local defects, train on the remaining segments alongside demonstrations and earlier corrections, and repeat with the updated policy. Across 50 RoboTwin 2.0 tasks, two rounds raise $π_{0.5}$ success from 70.68% to 83.28% on Clean and from 43.74% to 57.14% on Random. On five physical tasks, average success rises from 14% to 67% in Round 1 and 84% in Round 2.

## 78. Sign-Symmetric Perturbation Credit for RLVR: Reward-Free Neutrality and Conflict Reasoning Without CoT Grading

**Topics:** Learning & Embodied AI<br/>
**Authors:** Ziyang Xu, Haitian Zhong, Hao Zhou, Hao Qin, Chenhan Jin, Shengze Xu, Tieyong Zeng<br/>
**Submitted:** 2026-12-31 18:39 UTC<br/>
**arXiv:** [2612.51113](https://arxiv.org/abs/2612.51113)

Outcome-supervised reinforcement learning with verifiable rewards (RLVR) improves reasoning without critics, yet uniform credit fails under perturbed premises by conflating prompt-coupled steps with boilerplate and triggering negative-sample entropy explosion, while chain-of-thought (CoT) grading risks obfuscation. We make two intertwined contributions. First, we prove the Zero-Reward-Free-Bias Theorem: under outcome-independent rewards, sign symmetry is necessary and sufficient for conditional advantage neutrality and gives zero expected pre-optimizer on-policy gradient (off-policy PPO clipping breaks it), exposing 150x/158x asymmetric noise KL blowups across two families. Second, we introduce sign-symmetric frozen-reference perturbation credit (instantiated with premise edits as Premise-Lift RLVR) via one frozen-reference pass on an unlabelled edit (zero CoT grading, rollouts, or extra weights). Across 44 runs on four 4B-8B models, Premise-Lift yields replicated Qwen3-8B gains (+6.4 pp vs. Dr.GRPO; beating GRPO and all controls) and strong Qwen3-4B gains vs. Dr.GRPO (+13.4 pp; directional vs. GRPO), with modest gains on Llama-3.1-8B/Qwen2.5-7B. Even meaning-preserving edits capture the bulk gain (+7.4 pp); semantic flips and frozen anchoring add directional gains.

## 79. Scaffolding Compression, Not Latent Composition: Controlled GRPO Token Squeezing on a Variable-Loop Transformer

**Topics:** Learning & Embodied AI<br/>
**Authors:** Shivesh Rane<br/>
**Submitted:** 2026-12-31 18:32 UTC<br/>
**arXiv:** [2612.51096](https://arxiv.org/abs/2612.51096)

Variable-loop transformers spend test-time compute vertically by repeating a recurrent layer block L times per token, rather than horizontally via longer Chain-of-Thought (CoT) traces. One might expect length-penalized reinforcement learning (RL) to push multi-loop models (L>1) to shift sequential reasoning from text into hidden loops. I test this via controlled GRPO on TML-d24-varloop-research (Thinking Machines Lab's 26.4B MoE model with 12 looped core layers), fixing base weights, prompts, LoRA layout, and seed on procedurally generated d-hop directed pointer chasing (d in {2,4,6,8,12,16}). Comparing unconstrained L=3 (R0), budget-squeezed L=1 (R1), and identically squeezed L=3 (R2), R2 uses 30-37% fewer tokens than R1 across depths (93.9 vs. 148.5 at d=12; 129.8 vs. 185.5 at unseen d=16) while holding 95.8-100% accuracy under a 320-token cap where R0 truncates (12.5% at d=12, 0% at d=16). Reducing R2 from L=3 to L=1 at test time re-expands CoT by +63.0% (93.9 to 153.1 tokens at d=12), while extrapolating to L in {5,7} holds d=12 steady and lifts unseen d=16 from 95.8% to 100.0%. Yet transcripts and dual-layer per-loop factored linear probes (400 unseen d=6 prompts; Layers 11 and 17) rule out latent multi-hop composition: squeezing boosts prompt-end decodability of start node s0 by +21 pp letter and +16 pp digit in Loop 2 vs. R0, while future hops s1...s6 stay at chance in every loop. R2 still prints every hop verbally, using extra loops for scaffolding compression (~5 vs. ~9 tokens/hop). Because R2 cuts a constant share of scaffolding while paying ~2.45x per-token decode cost (71.7 vs. 29.3 ms/tok on an A100-40GB), it runs 3.14x faster than R0 (21.12 s to 6.73 s at d=12) and leads on KV-cache footprint, yet still trails squeezed R1 in wall-clock latency (4.35 s vs. 6.73 s).

## 80. CFG-DAgger: Learning from Corrections, Steering Away from Mistakes

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xi Zhang, Caicheng Wang, Ziyuan Qin, Shuo Li, Zipeng Ye, Jie Hu<br/>
**Submitted:** 2026-12-31 18:02 UTC<br/>
**arXiv:** [2612.51021](https://arxiv.org/abs/2612.51021)

Vision-language-action (VLA) flow policies fine-tuned by imitation drift into uncovered states. Interactive methods like HG-DAgger imitate expert corrections while discarding failed autonomous rollouts, whereas critic-based methods like RECAP retain failures at the cost of critic overhead and noisy advantage labels under high failure rates. We show that teleoperation-free failed rollouts yield nearly free gains when expert corrections are scarce. Our \collection{} protocol marks a pre-failure branch point on every failure to extract a local negative deviation, reserving teleoperated corrections for a chosen fraction. \method{} conditions one critic-free flow policy on a binary positive/negative label with dropout, using classifier-free guidance at test time to steer actions away from failures. Theoretically, we prove that unconditional guidance points in the same flow-velocity direction as negative guidance (damped where positive data dominates), and that test-time gain depends on how much failure probability the positive policy still retains. Across seven RoboTwin tasks at fixed guidance scale 2.0, failed rollouts alone (0\% teleoperation) lift \method{} by +7.50pp over SFT, mainly on early-error tasks. At 25\% teleoperation, expanding failures beyond 1:1 pairing raises mean success from 75.29\% to 78.14\%, beating HG-DAgger (71.79\%) and RECAP (70.14\%). At the 100\% teleoperation ceiling, this residual failure probability nearly vanishes and \method{} matches HG-DAgger (87.86\% vs.\ 87.29\%), where single-branch imitation suffices. On three physical dual-arm tasks (12.5\% teleoperation), \method{} mirrors this trend, reaching 66.7\% mean success vs.\ 53.3\% for HG-DAgger and 46.7\% for RECAP.

## 81. From Pixels to Features: Rethinking Visual Compression for Multimodal Embeddings

**Topics:** Perception & SLAM<br/>
**Authors:** Hongli Wen, Zhinan Xie, Xing Lan, Qinghao Hu, Jian Cheng, Peisong Wang<br/>
**Submitted:** 2026-12-31 17:46 UTC<br/>
**arXiv:** [2612.50987](https://arxiv.org/abs/2612.50987)

Multimodal embedding models encode images, text, and documents into a shared space, but long visual sequences impose substantial encoding costs. Pruning methods that require attention maps, class tokens, or a paired retrieval query restrict compression to particular architectures or input configurations. We analyze visual redundancy across pixel and feature spaces and show that local token structure and cross-layer information transfer shape embedding stability. These findings motivate DuaCE, a training-free method that combines adaptive image resolution with local feature summaries and complementary token selection under one final visual-token budget. The pixel stage adjusts resolution to image detail before contextual encoding, so redundancy is reduced before visual information mixes across regions. The feature stage weights regional features along their leading local direction and retains complementary original tokens to preserve details that aggregation can obscure. Both stages operate on the current input and frozen features, without attention maps, class-token scores, or access to the opposite retrieval input. Experiments on MMEBv2 subsets demonstrate a better balance between token reduction and embedding accuracy across visual retrieval, localization, question answering, and document tasks.

## 82. Neural Space Programming: Compiling Natural Language into Biological Neural System

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yuxiang Wei, Zundong Wu, Weiyu Sun, Qizhen Lan, Yanteng Zhang, Vince D. Calhoun<br/>
**Submitted:** 2026-12-31 17:44 UTC<br/>
**arXiv:** [2612.50985](https://arxiv.org/abs/2612.50985)

We introduce Neural Space Programming (NSP), in which frontier large language models (LLMs) translate written behavioral descriptions into standalone simulated biological neural systems. The LLM writes compact wiring code for neurons and synapses, compiled once into a static network that acts independently in simulation. Without gradient training, frontier GPT and Gemini models synthesize complete neural systems across odor learning, 2D navigation, and six-legged walking, averaging 87.2% and 75.7% task accuracy. Under the same biological constraints, gradient and reinforcement learning average only 17.8% despite orders of magnitude more simulation. NSP produces sparse circuits that can be audited before simulation: from raw compiled weights alone, an independent LLM pinpoints which neurons and synapses drive specific memories and behaviors in 92.0% of passing networks, identifying causal targets without running the system. Because each behavior maps to an identifiable subcircuit, these compiled networks work like modular hardware: direct edits in weight space alter a single behavior, add a new one without rebuilding, or transplant modules across independent systems without retraining. NSP extends weight-space programming to continuous-time, closed-loop systems, turning plain-language specifications into inspectable, reusable neural circuits.

## 83. CAPRE: Counterfactual-Augmented Path-Based Reasoning for Extrapolative Link Prediction on Temporal Knowledge Graphs

**Topics:** Learning & Embodied AI<br/>
**Authors:** Dang Huynh, Minh Khau, Thanh Le, Bac Le<br/>
**Submitted:** 2026-12-31 16:55 UTC<br/>
**arXiv:** [2612.50890](https://arxiv.org/abs/2612.50890)

Temporal knowledge graphs have tremendous potential for applications, yet the approaches taken to perform link prediction on them continue to suffer from either degrading performance at distant timesteps for history-based interaction forecasting methods or ineffectiveness against over-squashed neighbors for reinforcement learning-based path reasoning algorithms, let alone the temporal embeddings, which are incapable of extrapolation beyond training timestamps. As an effort to tackle the extrapolative link prediction with generalization capability and efficient neighborhood handling, we present CAPRE, or Counterfactual-Augmented Path-based Reasoning for Extrapolation, a methodological framework built upon path-based reasoning to ensure extrapolative prediction while also sampling negative counterfactuals to help the scoring network distinguish paths of true positives against highly similar negatives. The proposed method also demonstrates generalizability with increasing performance at future timestamps, beyond the training's temporal cutoff, in stark contrast with most of the advanced extrapolation models. Extensive benchmarks on GDELT and ICEWS reveal CAPRE surpasses state-of-the-art methods by over 10% in MRR and Hits@1 and 8% in Hits@3. Temporal evaluations further confirm high extrapolation capability, aligning with design goals and enabling future improvements.

## 84. Long-Tailed Land-Cover Segmentation in Single-Polarization SAR Imagery

**Topics:** Perception & SLAM<br/>
**Authors:** Ali Caglayan, Nevrez Imamoglu, Hirokatsu Kataoka, Toru Kouyama, Begum Demir<br/>
**Submitted:** 2026-12-31 16:53 UTC<br/>
**arXiv:** [2612.50882](https://arxiv.org/abs/2612.50882)

Synthetic aperture radar (SAR) imagery supports land-cover mapping where clouds limit optical observations, but rare categories may still occupy only a small number of labeled pixels even in training patches that contain them. We propose a framework for nine-class segmentation of ALOS-2/PALSAR-2 HH imagery over Japan to examine how patch selection and the training objective affect rare-category recognition. We systematically evaluate a SAR foundation model for the downstream task of long-tailed land-cover segmentation across head, medium, and tail categories. Our framework incorporates high-resolution features from an encoder pretrained with SAR-W-MixMAE into a multiscale decoder that alternates convolutional refinement with stepwise upsampling. During fine-tuning, we use class frequencies among labeled training pixels to adjust the logits in the cross-entropy term while retaining Dice loss. With training-set size and loss weights held fixed, our proposed category-aware sampling improves the mean test intersection over union (IoU) of the three tail classes by 5.81 percentage points over uniform sampling. Under the same category-aware sampling protocol, the final model consistently improves on the baseline, achieving an overall mean test IoU of 50.74\% on the Japan-wide ALOS-2 LULC benchmark. Diagnostic analyses reveal persistent class-specific confusion, poor coverage of small annotated regions, and only modest gains from threshold adjustment. Our findings highlight the importance of training-sample selection and class-prior-aware optimization for rare-category recognition while identifying the recovery of small regions, particularly those associated with man-made structures, as a continuing challenge.

## 85. GRC-DM: Geometry-Robust Conflict-Aware Decision-Making for Unsignalized Intersections

**Topics:** Learning & Embodied AI<br/>
**Authors:** Ashraful Alam Khan, Ibrahima Mamoudou, Shahriar Hasan, Md Azam Hossain, Abu Raihan Mostofa Kamal<br/>
**Submitted:** 2026-12-31 16:51 UTC<br/>
**arXiv:** [2612.50878](https://arxiv.org/abs/2612.50878)

Deep reinforcement learning policies for connected and automated vehicles navigating unsignalized intersections often transfer poorly to unseen geometries. One reason is that they learn to map a state to an action, and states based on Cartesian vehicle positions can change with the intersection layout. Moreover, when the states of the surrounding vehicles are concatenated, listing the same vehicles in a different order can change the decision. To address both problems, this pa- per proposes Geometry-Robust Conflict-Aware Decision-Making (GRC-DM), a single-agent framework with a three-stage state representation. First, each potential conflict is described by the Frenet (path-based) distances of the ego vehicle and a neighbor to their shared conflict point, their velocities, and their move- ment intentions. The most relevant neighbors are then selected and aggregated through ego-conditioned cross-attention into a permutation-invariant state. To test the generalization, the policy is trained in simulation on one orthogonal, single-lane four-way intersection and evaluated zero-shot on five unseen geometries under six traffic-demand scenarios. GRC-DM achieves the lowest collision rate of all compared policies on every unseen geometry, with a mean (0.28%) close to that on the training geometry (0.33%). In contrast, with Cartesian positions instead of Frenet distances, the collision rate rises from 0.17% on the training geometry to 5.42% on the unseen ones. However, the safety of GRC-DM comes at the cost of efficiency, with 12.9% timeouts on the unseen geometries. These results indicate that, for this intersection class, generalization can be achieved through the state representation, without training on multiple geometries.

## 86. Revisiting spherical SIFT

**Topics:** Perception & SLAM<br/>
**Authors:** Kei Ishikawa<br/>
**Submitted:** 2026-12-31 16:46 UTC<br/>
**arXiv:** [2612.50864](https://arxiv.org/abs/2612.50864)

Matching points between $360^\circ$ panoramas is the first step of 3D reconstruction from them. The convenient way is to run ordinary SIFT on the panorama, but near its top and bottom, where the image is stretched, almost all matches are lost once the camera tilts. Conventional spherical adaptations of SIFT are designed to avoid this, though we find experimentally that an established one still loses most of these matches. To address this gap, we conduct an ablation study and pinpoint the three steps that cause the loss: where the image is sampled, against which directions gradients are measured, and how the orientation of a keypoint is chosen. We then modify these steps following one geometric principle: describe each keypoint in its local tangent frame instead of global panorama coordinates. Our experiments demonstrate that spherical SIFT with the three modifications matches keypoints near the top and bottom of panoramic images almost as reliably as in the rest of the image, even when the camera is tilted. Thus, our work identifies three modifications that make the idea of spherical SIFT work across the whole panorama.

## 87. PHAME: Polar Hierarchical Adaptive Multi-task Encoder for Joint 3D Detection and Occupancy Prediction

**Topics:** Navigation & Autonomy<br/>
**Authors:** Yong Du, Jiacheng Gu, Ying Wang, Ming Lin<br/>
**Submitted:** 2026-12-31 16:23 UTC<br/>
**arXiv:** [2612.50817](https://arxiv.org/abs/2612.50817)

Bird's-eye view (BEV) representation has become the dominant paradigm for multimodal autonomous driving perception, enabling cross-sensor alignment and dense shared feature learning. However, depth estimation errors, calibration biases, and ego-motion distortions cause cross-modal BEV misalignment and degrade fusion performance. To address this geometric misalignment, we propose PHAME, a three-stage pipeline. At the pre-fusion stage, estimated visual depth is adaptively fused with sparse LiDAR priors, and vision-LiDAR temporal receptive windows are aligned to alleviate geometric inconsistency. At the fusion stage, a multi-scale hierarchical multimodal fusion module with polar adaptive Gaussian-weighted sampling mitigates cross-modal misalignment. At the task stage, PHAME supports joint 3D detection and occupancy (OCC) prediction: inter-task feature disentanglement stabilizes joint optimization, and a multi-scale cross-attention two-stage detector boosts recall via motion-compensated historical proposals. Evaluations on nuScenes show that PHAME outperforms recent single- and multi-task baselines on both tasks under comparable or weaker settings. With a stronger LiDAR backbone, PHAME delivers state-of-the-art-level performance on both tasks with lower BEV grid resolution. Furthermore, it holds engineering potential for pruning into a lightweight fully-convolutional variant, with anticipated negligible performance drop and promising cross-hardware adaptability for onboard deployment.

## 88. NYU-FrodoBots-27K: A Large-Scale Dataset and Benchmark for Critical Events in Sidewalk Navigation

**Topics:** Navigation & Autonomy<br/>
**Authors:** Jiahao Ren, Yifei Ma, Aman Sunesh, Ashish Reddy Tummuri, Kamalam Sai Sivakumar, Xinhao Liu, Ruixuan Zhang, Chen Feng et al.<br/>
**Submitted:** 2026-12-31 16:18 UTC<br/>
**arXiv:** [2612.50803](https://arxiv.org/abs/2612.50803)

Reliable navigation for sidewalk robots requires understanding rare events that can interrupt operation in spaces shared with pedestrians. Large-scale fleets record abundant navigation experience, yet routine driving dominates their logs, leaving rare critical interactions difficult to study systematically. We present NYU-FrodoBots-27K, a structured multimodal corpus of over 27,000 hours of real-world robot navigation. Human-validated critical-event annotations connect visual observations with robot commands and physical states, and provide fine-grained labels of interaction context. Cross-date multi-traverse correspondences enable comparisons of critical interactions with other visits to the same physical locations. Our video-based benchmark evaluates whether existing models can anticipate critical events from pre-event observations, and complementary temporal diagnostics examine the timing of their warnings. For flips, the five-model comparison reveals limited anticipation and unreliable warning timing, with premature alarms and delayed responses. A lightweight probe trained on NYU-FrodoBots-27K using frozen V-JEPA 2 features achieves an AUROC of 0.73 on held-out robots one second before flip onset, and same-location comparisons suggest that this signal is not explained by place identity alone. These findings motivate assessing event anticipation and warning timing alongside routine navigation performance. Our project homepage is available at: https://ai4ce.github.io/NYU-FrodoBots-27K

## 89. Turning Aerial LiDAR Surveys into Digital Twins for Model Training with Racine-Lidar-F

**Topics:** Perception & SLAM<br/>
**Authors:** Racine AI Team, Paul Lemaistre, André-Louis Rochet<br/>
**Submitted:** 2026-12-31 15:24 UTC<br/>
**arXiv:** [2612.50694](https://arxiv.org/abs/2612.50694)

Building a training scene for perception and control models from an aerial LiDAR survey requires a class for each point. We present Racine-Lidar-F, an ensemble of a point transformer and a sparse convolutional network trained on the public FRACTAL benchmark. It assigns seven classes with the codes of the French Lidar HD survey, so a twin builder that reads the survey can read its output. On the 966 million labelled points of the official test split, it reaches a mean intersection over union of 84.68 and labels 97.11% of the points correctly, above every value we found published by other authors on this split. One network with one view reaches 83.60, and the public baseline of the mapping agency reaches 77.51 in the same program with the same correction. Averaged with a public Point Transformer V3, it reaches 85.45, and no class scores lower than with our model alone. We then build the surfaces of a twin from the predicted labels and from the reference labels of every test patch. The ground lies 1.1 cm from its reference on average, the roofs 0.7 cm, and 94.9% of the building footprint coincides.

## 90. Verifiable autonomous experimentation across virtual and physical laboratories

**Topics:** Learning & Embodied AI<br/>
**Authors:** Weiyi Lin, Kewei Sun, Zenan Meng, Qingteng Chen, Ding Pan, Jiaxin Li, Ruodan Chen, Yun Wu et al.<br/>
**Submitted:** 2026-12-31 15:23 UTC<br/>
**arXiv:** [2612.50691](https://arxiv.org/abs/2612.50691)

Scientific agents can design experiments in simulation, but their decisions must also be tested against measurements from physical instruments. We present Agent-Driven Lab (ADL), a platform that gives agents a common interface to simulated and physical instruments. Agents can refine protocols in simulation and execute them in the laboratory without changing their code or prompts. We evaluated six models on 60 tasks spanning biology, chemistry, materials science and physics. The models generally performed well on predefined workflows but struggled with iterative exploration guided by experimental feedback. None scored above zero on any of five long-horizon, cross-device tasks. In a separate study, we trained Qwen3.8-27B with reinforcement learning on 64 simulated single-instrument tasks using rewards derived from raw instrument readings and action logs. Its mean score on 16 held-out simulation tasks increased by 35.9%, with gains on 7 of 11 tasks involving instrument categories absent from training. We also tested Qwen4-Max in two physical laboratory workflows. The agent completed nanopore sequencing library loading and operated the sequencing software in both simulation and the laboratory. In a single-sample protein assay, the agent earned full marks in simulation but failed its first physical run. After we recalibrated the simulator using laboratory measurements and expert annotations, the agent revised its protocol in simulation and measured the sample's protein concentration in a second physical run. Human assistance during execution was limited to plate transfers and on-site checks. These results illustrate how physical measurements can reveal gaps in simulation and guide subsequent evaluation of scientific agents.

## 91. RoboMME-Tempo: Benchmarking and Mitigating Temporal Shortcuts in Robotic Memory

**Topics:** Manipulation & Grasping<br/>
**Authors:** Xuji Zhang<br/>
**Submitted:** 2026-12-31 15:04 UTC<br/>
**arXiv:** [2612.50651](https://arxiv.org/abs/2612.50651)

Memory-augmented robotic policies perform well on standard manipulation benchmarks, yet their ability to maintain task memory under varying execution tempos remains limited. To quantify this behavior, we introduce RoboMME-Tempo, a simulated benchmark spanning 16 RoboMME tasks across 17 controlled timing conditions that varies execution cadence while preserving task event order and scripted progression, enabling direct tests of event memory against temporal shortcuts. Evaluating eight manipulation systems reveals severe degradation in leading time-indexed policies under tempo shifts, whereas filtering or retiming perturbed memory inputs recovers most of the lost accuracy and an oracle reference stays stable, pointing to the memory interface as a primary failure source. Diagnostic probes further show that (i) time-indexed memory relies heavily on clock-reading shortcuts, and (ii) elongated execution horizons evict early task evidence from fixed-capacity history buffers. To address both mechanisms, we propose Time-Decoupled State Graph (TDSG), which represents memory as a discrete node on a task state graph rather than a time-indexed buffer and advances state transitions with a two-frame visual judge receiving no timestamps or video clips. On RoboMME-Tempo, TDSG lifts the time-indexed $π_{0.5}$ baseline (FrameSamp+Modul) from 31.86% to 64.39% (retaining 97.7% of its standard-tempo success), while also raising standard 800-episode RoboMME success from 46.38% to 67.13%.

## 92. TaskJev: Streaming Execution Monitoring for Hierarchical Robotic Agents

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jingqiu Wu, Lei Yao, Yirui Zhou, Lap-Pui Chau, Yi Wang<br/>
**Submitted:** 2026-12-31 15:04 UTC<br/>
**arXiv:** [2612.50648](https://arxiv.org/abs/2612.50648)

Hierarchical robotic agents typically monitor execution progress by periodically querying a vision-language model (VLM). However, this paradigm frequently blocks the agent loop, incurs high API costs, and suffers from limited recognition accuracy. To address this limitation, we present TaskJev, a streaming verifier that scores continued execution, subgoal completion, and failure intervention from visual history. Trained on existing robotic manipulation datasets, TaskJev learns when to intervene and reliably distinguishes among the predefined states (Wait, Success, and Failure). For long-context efficiency, it retains recent details in a bounded attention window while recurrently compressing earlier states. We integrate TaskJev into a robotic agent and validate its reliability in closed-loop execution. Across three simulation benchmarks, TaskJev improves task performance and reduces VLM calls relative to periodic monitoring. As history grows, scoring latency stays nearly constant without notable score degradation. On an AgileX Piper arm, TaskJev achieves a 58.3% relative improvement in success rate over periodic VLM monitoring while reducing completion time and VLM calls.

## 93. SafeRuna: A Benchmark for Safe Robot Motion Execution under Dynamic Human Intrusions

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Sen Peng, Xin Ma, Hu Li, Yue Cheng, Junfan Lin, Hui Li, Runhao Zeng, Jianqiang Li et al.<br/>
**Submitted:** 2026-12-31 15:00 UTC<br/>
**arXiv:** [2612.50642](https://arxiv.org/abs/2612.50642)

Executing prescribed whole-body motions in environments shared with people requires humanoid robots to ensure human safety while preserving the intended motion as much as possible. Adjustments to avoid immediate contact may introduce subsequent risks to nearby individuals or compromise motion continuity. We introduce SafeRuna, a MuJoCo benchmark for evaluating safe humanoid motion execution under dynamic human intrusions. SafeRuna uses prescribed motions as a common reference for identifying potential human-robot conflicts and assessing motion preservation. Across seven public venues, the benchmark combines six whole-body motions spanning arm extensions, trunk rotations, and low stances with five interaction types involving human and object intrusions. We construct four challenge conditions by varying intrusion behavior under both open and spatially constrained layouts, enabling controlled analysis of their individual and combined effects on robot safety. We assess safety through Success Rate (SR), defined as the proportion of episodes with neither external collisions nor non-foot ground contact. To quantify motion preservation under safety constraints, we introduce Success weighted by Reference Tracking (SRT). Unsafe episodes receive zero credit, while safe episodes are scored according to the product of spatial trajectory consistency and tracking quality. Tracking quality is determined by the lower of two scores measuring pose and motion consistency over the full motion and its final segment. Across the eight combinations of two methods (PPO and SuperMimic) and four challenge conditions, SR ranges from 31.8% to 47.6%, and SRT from 12.4 to 22.9. For both methods, changes in intrusion behavior lead to greater reductions in SR than spatial restrictions alone.

## 94. Serving π0.5 on One Intel Arc Pro B70: Accuracy, Latency and Moving Scenes

**Topics:** Learning & Embodied AI<br/>
**Authors:** Marcin Spoczynski, Selvakumar Panneer, Alexander Heinecke<br/>
**Submitted:** 2026-12-31 14:36 UTC<br/>
**arXiv:** [2612.50598](https://arxiv.org/abs/2612.50598)

Vision-language-action (VLA) policies such as π0.5 are reported on NVIDIA GPUs and evaluated with the world paused during inference. We ask whether one Intel Arc Pro B70 GPU can serve π0.5 at published accuracy in real time, and what limits success on moving scenes. With vla.cpp's SYCL backend, graph replay and epilogue fusion, the engine answers in 52.8 ms (p50, 10 denoise steps, BF16) and in 24.0 ms with a hybrid of a FoldQuant W4A4 prefix and a 2-bit action expert. The RTX 5090 is a much faster card, with 2.9x the memory bandwidth and 2.5x the board power, yet the hybrid's engine latency is 1.14x lower than that of FlashRT BF16 on it (27.4 ms; protocols differ) and on par in the closed loop, where it meets the one-control-step deadline (p95 below 30 ms). By a rated-power proxy the hybrid uses 5.5 J per inference, less than every 5090 configuration (9.6-15.7 J). It reaches 98.1% standard-LIBERO success over 2,000 episodes, non-inferior to openpi's published 96.85% and to the same weights in BF16 on the same card (96.8%), and 476-483 of 500 on LIBERO-10, where the same harness gives openpi 464 on an H100. The public π0.5 LIBERO GGUF carries action statistics 0.46-0.84x as wide as those its weights were trained with; correcting them adds 15.0 points (95% CI 10.0-20.2) on moving-object tasks. A privileged look-ahead oracle adds 6.6 points (1.9-11.6). The same B70s fine-tune the model and serve it unchanged: a two-frame student gains 5.6 points (1.5-9.8).

## 95. EdgeVPS: A Satellite-Image-Aided Edge Visual Positioning System for GNSS-Denied Flight

**Topics:** Perception & SLAM<br/>
**Authors:** Chunyu Li, Haolong Wang, Chao Chen, Junhui Liu, Jiaqi Jiang, Jiayuan Shan, Jianan Wang, Ziyang Meng<br/>
**Submitted:** 2026-12-31 13:07 UTC<br/>
**arXiv:** [2612.50437](https://arxiv.org/abs/2612.50437)

Navigating without global navigation satellite system (GNSS) updates is challenging during takeoff and landing. At low altitudes, downward-facing cameras cover little ground. Tilting a fisheye camera forward extends coverage but increases viewpoint mismatch with satellite imagery. EdgeVPS renders satellite views from the estimated camera pose, selecting tiles by image scale and camera footprint. Our dense-to-sparse distillation method transfers MINIMA-RoMa predictions to LightGlue through quality-weighted soft assignments, preserving sparse inference onboard. A verified homography assigns map coordinates to existing visual-inertial odometry tracks. Covariance intersection fuses subsequent observations without maintaining state-landmark cross-covariances. These updates constrain drift between successful registrations. On the hard subset of GeoVINS-TD, distillation raised MINIMA-LightGlue's 20-m localization success rate from 22.6% to 82.4%. Compared with GeoVINS, EdgeVPS reduced median backend time per call by 51.1% and mean per-sequence 3-D position root-mean-square error by 20.0% on GeoVINS-TD and 55.8% on MUN-FRL. The compact map reduced peak resident memory by 58.3%. On an RK3588 rated at 6 trillion operations per second, EdgeVPS delivers 10-Hz estimates with asynchronous 1-Hz registration requests. In a flight replay, map updates began about 20 m above takeoff. After one position and heading fix, the flight controller used EdgeVPS from takeoff to landing without switching to GNSS.

## 96. Gaia: Stress-Testing Programmatic Policies via Active Environment Shaping

**Topics:** Humanoids & Legged Robots<br/>
**Authors:** Jaymari Chua<br/>
**Submitted:** 2026-12-31 12:14 UTC<br/>
**arXiv:** [2612.50346](https://arxiv.org/abs/2612.50346)

Deterministic programmatic policies offer low latency and direct inspectability, but standard benchmarks often test them on fixed layouts, clean sensors, nominal physics, or non-adaptive attacks. We evaluate programmatic policies and interface wrappers across six executed benchmark suites covering procedural gridworlds, nonlinear CartPole control, adaptive L_inf digit perception, payment-invariant verification, ViZDoom, two-player Hanabi, multi-floor survival (Craftax-Symbolic-v1, 20 held-out seeds), and Gymnasium MuJoCo v5 locomotion under physics shifts and sensor noise (1,260 episodes across 7 policies and ablations). All policies in Suites 4-6 read only public observations, use zero privileged simulator state, and separate development seeds from held-out evaluation seeds. We structure the wrapper into three operators under Active Environment Shaping (AES): observation filtering (Phi), online state and belief estimation (Pi), and action or convention rails (Psi). Across the six suites, AES recovers performance under sensor noise (+60.0 pp on noisy CartPole, +60.8 pp in ablation; +190.7 on noisy HalfCheetah-v5 and +148.4 on shifted-noisy Walker2d-v5 while keeping nominal return intact via calibrated deadzones), enforces exact payment invariants (100.00% catch rate, 0 false allows), and raises Craftax-Symbolic-v1 reward by 3.7x (3.25% to 12.10 +/- 2.75%), matching 1B-step feedforward PPO (11.9%) and beating 1M-step Simulus (6.6%) at zero training steps. The same audit isolates four failure modes: discrete input quantization masks gradients under transfer PGD but drops to 0.89% under 600-query Square Attack (0.44% worst-case union) at epsilon=0.15; action-confirmation rails lose -2.5 pp under sticky actions; uncalibrated gain scaling drops nominal Walker2d-v5 return by -148.3; and the zero-weight Craftax-Symbolic-v1 policy trails 1B-step recurrent RL (15.3%-19.5%).

## 97. Direct generation of stable catalyst surfaces from target reaction energetics

**Topics:** Learning & Embodied AI<br/>
**Authors:** Junho Yang, Sihyun Joo, Jaejung Park, Bumsoo Park, Seungchul Lee, Yeon Sik Jung, Ohmin Kwon, Donghun Kim et al.<br/>
**Submitted:** 2026-12-31 12:09 UTC<br/>
**arXiv:** [2612.50338](https://arxiv.org/abs/2612.50338)

Computational catalyst discovery still relies on screening predefined structures. Generative models could accelerate this search by designing catalyst surfaces from target reaction energetics. For multistep reactions, however, a central challenge is to generate surfaces that simultaneously match target free energies for all intermediates while ensuring bulk and surface stability. Here we introduce SCALAR, combining a conditional latent diffusion model trained on 2.36 million surfaces with reinforcement learning to jointly optimize stability and reaction energetics. SCALAR was applied to four electrochemical reactions, including oxygen evolution and reduction. For these two reactions, 61.8% and 90.2% of generated surfaces were stable with lower predicted overpotentials than commercial RuO$_2$ and Pt, respectively. Stable surfaces predicted to overcome the 0.37 V scaling limit were up to 200 times as frequent as in training data. SCALAR thus directly generates stable catalyst candidates from target reaction energetics, offering an efficient alternative to screening for practical catalyst discovery.

## 98. EntroMCU: A Hardware-Algorithm Vision for LLM Inference on Microcontrollers

**Topics:** Manipulation & Grasping<br/>
**Authors:** Arnab Sanyal, Sandeep P. Chinchali, Gourav Datta<br/>
**Submitted:** 2026-12-31 12:01 UTC<br/>
**arXiv:** [2612.50328](https://arxiv.org/abs/2612.50328)

While small LLMs in the range of 100M-500M parameters have enabled on-device inference using edge GPUs, mobile SoCs, and even Pi-class systems, bare-metal microcontroller-based deployment remains open to this day for all models beyond a trivial size. The challenges include up to 1-2 MB of on-chip SRAM, no external DRAM, single in-order cores, low-power budgets of 10-100 mW, and an autoregressive loop causing a large KV cache and full vocabulary LM-head matmul every step. Deployments of LLMs on MCUs have been published so far only for synthetic children's stories trained with sub-15M-parameter models. In this paper we introduce three specific areas of research leading to deployment of models like Gemma 3 (270M) onto Cortex-M55-class commodity chips. The ideas proposed in this paper cover a ternary GEMM kernel with entropy-encoded weight transport, KV-aware memory management of SRAM/HyperRAM/Flash, and the graph manipulations required in ExecuTorch to put the pieces together.

## 99. Words as Prototypes: Learning, Localizing, and Explaining Named Visual Concepts

**Topics:** Perception & SLAM<br/>
**Authors:** Andrzej Bedychaj, Piotr Wójcik, Kacper Jurek, Marcin Przewięźlikowski, Jacek Tabor, Marek Śmieja<br/>
**Submitted:** 2026-12-31 11:57 UTC<br/>
**arXiv:** [2612.50315](https://arxiv.org/abs/2612.50315)

No existing family of interpretable vision models combines three properties, namely localizing its evidence, explaining in words, and accepting any text as a query. Prototype networks point to the image regions behind a decision, but their prototypes are unnamed. Concept bottlenecks explain in words, but rarely say where a concept is. Grounding models localize any text, but do not explain their output in words. We introduce ProtoLang, a model whose prototypes are words. A learned grounding function maps the CLIP embedding of each word into the patch space of a DINOv2 backbone, so every word gets its own activation map and any text, up to a whole referring expression, can be queried in the same way. ProtoLang learns from caption words alone, with no boxes, masks, class labels or curated concept lists. Since each word is scored by its few most activated patches, the model can raise the words of an image's captions only by finding the patches that show them, so localization emerges from training. On zero-shot referring segmentation, ProtoLang matches a point-supervised grounder, and on Broden its maps localize named concepts better than concept-explanation methods built on CLIP. On CUB-200, its words form a concept bottleneck that is more accurate than a spatial one on the same backbone and relies on the regions its maps highlight. ProtoLang thus offers a single representation that names what an image contains, shows where each name applies, and accepts any text as a query.

## 100. TwinRecon: Unposed Generative Reconstruction via Coupled Shape-Pointmap Diffusion

**Topics:** Perception & SLAM<br/>
**Authors:** Jinjian Zhao, Jiahao Chang, Yushuang Wu, Xianzu Wu, Yan-Pei Cao, Zi-Xin Zou, Xiaoguang Han<br/>
**Submitted:** 2026-12-31 11:26 UTC<br/>
**arXiv:** [2612.50274](https://arxiv.org/abs/2612.50274)

Reconstructing 3D objects from sparse, unposed multi-view images requires accurate camera pose recovery grounded in visible pixels and global generative priors to complete unobserved regions. Recent hybrid pipelines condition 3D diffusion models on features extracted from unposed, feed-forward reconstructors. However, treating dense 2D-3D correspondences as decoupled, static conditions leads to inherent coordinate inconsistencies. This separation necessitates brittle, multi-stage alignment processes and precludes deep spatial synchronization between the estimated poses and the generated geometry. We introduce TwinRecon, a generative framework that reformulates sparse, unposed 3D reconstruction as the joint diffusion of 3D canonical geometry and dense pixel-aligned pointmaps. By explicitly modeling view-dependent observations and 3D generation within a shared canonical space, TwinRecon enables a mutually reinforcing generation process. We achieve this via a dual-branch Diffusion Transformer (DiT) equipped with shared self-attention and modality-specific conditioning. Throughout the denoising trajectory, pointmaps anchor the geometry to localized pixel-level evidence, while the global 3D geometry prior provides structural coherence and enforces cross-view consistency. This coupled evolution ensures the recovered geometry is precisely synchronized with the input pixels, yielding robust camera pose recovery via standard PnP optimization. Extensive experiments on OmniObject3D and Dora-bench demonstrate that TwinRecon establishes a new state-of-the-art in both geometric fidelity and pose accuracy. Furthermore, our generated pointmaps serve as a robust primitive for downstream graphics tasks, enabling seamless texture baking and instance-level scene composition from in-the-wild inputs.

## 101. A Multiclass Dataset For Coronary Artery Segmentation With Segment-Level Anatomical Labels

**Topics:** Perception & SLAM<br/>
**Authors:** César Acebes, Abdel Hakim Moustafa, Maite Garcia, Adrian Galdran, Oscar Camara<br/>
**Submitted:** 2026-12-31 11:14 UTC<br/>
**arXiv:** [2612.50256](https://arxiv.org/abs/2612.50256)

Open-access coronary artery segmentation datasets often lack anatomical fidelity, exhibiting lumen discontinuities and missing clinically standardized regional labeling. These characteristics limit their utility for segment-specific reporting and hemodynamic simulations. We present the MACS-18 (Multiclass Anatomical Coronary Segmentation 18-segment) dataset, which provides continuous, topologically accurate lumen re-annotations for 40 coronary computed tomography angiography (CCTA) volumes from the ASOCA cohort. Ground truth labels were refined to ensure uninterrupted vessel connectivity from the aortic root to distal branches. Regional labeling follows the Society of Cardiovascular Computed Tomography 18-segment (SCCT-18) model, providing 760 segment-level masks across the cohort. A technical validation is included, in which the nnU-Net framework is trained and evaluated on both the original ASOCA annotations and the MACS-18 re-annotations, with volumetric and topological metrics reported globally and across primary, secondary and tertiary segments. The dataset supports development of automated tools for coronary reconstruction, segment-level stenosis localization, and hemodynamic assessment.

## 102. AQSpike: Efficient FPGA Hardware Generation for Spiking Neural Networks

**Topics:** Perception & SLAM<br/>
**Authors:** Chang Sun, Maria Spiropulu, Qibin Liu, Zehuan Zhang, Michael Chenxu Li, Wayne Luk, Jiangze Meng, Jiayang Li et al.<br/>
**Submitted:** 2026-12-31 10:16 UTC<br/>
**arXiv:** [2612.50180](https://arxiv.org/abs/2612.50180)

Spiking neural networks (SNNs) are attractive for efficient and low-latency inference on FPGAs, but their recurrent dynamics pose challenges for both numerical optimization and hardware implementation. Quantization errors can alter neuron-state evolution and spike timing, while temporal mapping requires balancing latency, throughput, and resource utilization. This work presents AQSpike, an open-source training-to-FPGA framework that connects learned heterogeneous precision to bit-exact, structure-aware RTL generation. AQSpike learns fine-grained fixed-point representations for synaptic weights and neuron states within recurrent state transitions. The compiler supports fully unrolled and time-multiplexed synchronous dataflow, specializing constant arithmetic through distributed arithmetic, sparsity-aware LUT6 packing, and target-aware ternary-adder fusion. Time-multiplexed multiply-accumulate (MAC) implementations further support different throughput requirements. Across five benchmarks, complete-test-set RTL simulation confirms bit-exact agreement with the quantized software models. On MNIST, AudioMNIST, and SHD, DSP-free designs achieve 0.17-2 $μ$s latency, with arithmetic optimizations reducing LUT utilization by approximately 10-20\% in the spiking multilayer perceptron ablations, and achieve higher throughput per LUT on all configurations. On ADC2021, AQSpike achieves 62.5 ns latency and 84.7\% mean AUC while using over 80\% fewer LUTs and FFs than the prior SNN implementation. On the hls4ml 150P jet classification benchmark, with spiking attention, AQSpike achieves state-of-the-art 82.5\% accuracy, with implementations spanning initiation intervals from 4 to 6144 cycles using distributed arithmetic and serial MACs.

## 103. From Sparse Physical Labels to Dense Latent Distance Geometry: Calibrating JEPA with Internal Relation Sources

**Topics:** Manipulation & Grasping<br/>
**Authors:** Long Wang<br/>
**Submitted:** 2026-12-31 09:41 UTC<br/>
**arXiv:** [2612.50135](https://arxiv.org/abs/2612.50135)

Joint-embedding predictive architectures (JEPAs) avoid collapse via statistical regularization, yet non-collapsed latent spaces need not preserve physical distance geometry. We study post-hoc metric calibration for a frozen JEPA encoder with only 1%-5% labeled training frames. Direct pairwise supervision suffers a dimensional bottleneck: L anchors span at most an (L-1)-dimensional displacement subspace, leaving high-dimensional metric directions unconstrained. We propose internal relation source construction: train nonlinear relation teachers on labeled physical distances, generate dense pseudo-distances on unlabeled training pairs, and distill them jointly with ground-truth anchoring into a zero-initialized linear residual map (Mahalanobis metric). On LeWorldModel's PushT and TwoRoom (10 paired seeds, fixed hyperparameters), our method reaches Spearman correlations of 0.8098/0.8292/0.8408 on PushT (1%/2%/5%) and 0.3907/0.5975 on TwoRoom (1%/5%), outperforming external-source mean and consensus distillation across all 15 backbone-task-budget combinations (seeds 3072, 3073, 3074). Mechanistically, projecting teacher predictions onto a global Mahalanobis metric filters non-metric extrapolation residuals (lifting PushT test correlation from ~0.40 to 0.81-0.85), while capacity matching governs noisy teachers. Stacking quartile consensus filtering or multi-round feedback yields no consistent gain due to squared-loss gradient cancellation and fixed-point contraction. Under LeWM's SADL CEM planning protocol, calibrated Mahalanobis terminal costs raise TwoRoom success from 94.7%-95.3% to 99.3%-99.7% at 5% labels, whereas contact-rich PushT shows no significant gain, delineating transfer boundaries.

## 104. A State-Resolved Dataset for Bilateral Flapping-Wing Aerodynamics

**Topics:** Perception & SLAM<br/>
**Authors:** Haichuan Li<br/>
**Submitted:** 2026-12-31 09:29 UTC<br/>
**arXiv:** [2612.50122](https://arxiv.org/abs/2612.50122)

Flapping-wing robots couple rapid bilateral wing motion, body dynamics and unsteady aerodynamic loading, and models for force estimation, state estimation and control need data that expose these variables together. We introduce FlapKAD-State, a state-resolved synthetic dataset of 2,000 curated rigid-wing free-flight episodes and 720,152 valid time steps at 50~Hz. Each episode synchronizes bilateral flap and twist angles, their angular velocities, local-frame body velocity, world-frame body angular velocity, and independently resolved left and right aerodynamic forces generated by a fully specified quasi-steady blade-element model. The release provides episode-level partitions, variable-length masks, channel definitions, units, coordinate conventions and quality documentation, together with a protocol for testing aerodynamic consistency against physical flapping-wing data in non-dimensional, stroke-phase coordinates. Three benchmark families use the same episodes: bidirectional wing--force mapping, state-enriched force prediction, and coupled wing--force--body dynamics. Across linear, recurrent, temporal-mixing, sparse-identification and continuous-time models, richer physical state does not produce architecture-independent gains: explicit wing rates add little beyond a long wing-angle history, body motion helps linear force prediction substantially, and TSMixer is the strongest complete-state force predictor. Bilateral force history consistently improves Ridge body-motion forecasting and helps Neural ODE at longer horizons, but not GRU.

## 105. Prefill-Only Inference-Cost Attacks and Defenses in Reasoning RAG via Conflict-Induced Hesitation

**Topics:** Learning & Embodied AI<br/>
**Authors:** Chengliang Liu, Liang-Bo Ning, Wenqi Fan, Qing Li<br/>
**Submitted:** 2026-12-31 09:02 UTC<br/>
**arXiv:** [2612.50090](https://arxiv.org/abs/2612.50090)

Retrieval-Augmented Generation (RAG) enables reasoning language models to answer knowledge-intensive queries, but it also introduces an inference-cost attack surface in which a single injected passage induces excessively long chains of thought. Existing stealthy cost attacks optimize passages by decoding full responses during reward evaluation, coupling training time directly to output length. We investigate whether signals of extended reasoning can instead be read from prefill activations before decoding begins. From length-matched factual-contradiction and deliberative-style contrasts on an open-weight proxy model, we extract two nearly orthogonal Conflict-Induced Hesitation (CIH) directions. Positive steering along these directions expands response length on held-out reasoning queries, and their prefill projections correlate with clean-relative output-length shifts across five unseen frontier target models without length supervision. Our attack method, Hesitation-Aware RAG Poisoning (HARP), uses this prefill signal as a surrogate reward, accelerating reward scoring by 106.6x and full reinforcement learning by 5.69x while matching a decoded-reward baseline in cost amplification and answer accuracy. Our defense, CIH-Shield, applies the same frozen directions with benign-calibrated thresholds to screen retrieved contexts in 95 ms and isolate flagged passages. It reduces excess output cost by 23%-46% under overt cost and answer-poisoning attacks, and by 5.6%-10.4% under covert RL attacks.

## 106. TraceForcing: Learning from Persistent Interaction Traces for Fine-Grained Hand-Object Interaction Video Understanding

**Topics:** Manipulation & Grasping<br/>
**Authors:** Juntong Li, Lingwei Dang, Shenghui Huang, Zhenhao Zhang, Jiaxin Liu, Qingxin Xiao, Hanqing Wang, Tianxiao Chen et al.<br/>
**Submitted:** 2026-12-31 07:39 UTC<br/>
**arXiv:** [2612.49989](https://arxiv.org/abs/2612.49989)

Fine-grained hand-object interaction (HOI) understanding is not merely about recognizing hands, objects, and actions in individual frames. It requires preserving a persistent interaction trace: who interacts with what, where contact occurs, and how these relations evolve into manipulation processes and state changes over time. However, existing approaches typically model entities, trajectories, or semantic relations as isolated structured cues, lacking a unified mechanism to preserve localized contact evidence and persistent hand-object identities throughout videos. In this work, we propose TraceForce-HOI, a unified framework that models HOI videos through Persistent Interaction Traces, a structured representation capturing hand entities, object instances, contact evidence, and interaction state evolution. To construct reliable traces, we introduce Fast-Slow Trace Identification, which combines dense interaction-aware perception with sparse temporal propagation to capture short-lived contact dynamics while maintaining consistent instance identities over time. The resulting traces are encoded in both pixel and latent spaces through HOI mask videos and instance-aware trace marks, exposing entity identities, active-object states, and localized interaction evidence to the model. Furthermore, we introduce causal identity and contact-attribution constraints to regularize intermediate visual representations, ensuring that interaction evidence remains anchored to the correct entities throughout the video. Extensive experiments demonstrate that TraceForce-HOI achieves significant improvements in fine-grained HOI video understanding, particularly on tasks requiring persistent instance association and interaction evolution modeling, including procedural understanding, state transition recognition, and object part-level comprehension.

## 107. RePT: Re-targeted Post-Training for Multi-Agent Traffic Simulation

**Topics:** Learning & Embodied AI<br/>
**Authors:** Seong-Eun Hong, JuYeong Hwang, JaeYong Park, Jinhyun Kim, Jeongyoun Kwon, Jinkyu Kim, Seokha Moon, Ri Yu et al.<br/>
**Submitted:** 2026-12-31 07:18 UTC<br/>
**arXiv:** [2612.49958](https://arxiv.org/abs/2612.49958)

Traffic agents for closed-loop evaluation are trained by imitating logged driving, and reinforcement learning post-training is meant to repair the interactions imitation gets wrong: the merges and unprotected turns where a driver could yield or push ahead, but the log shows only what one driver did. We show that current post-training does not fix these scenes, and trace the reason to where its reward is placed. Existing methods reward each rollout for resembling recorded driving and apply that reward across the whole training set. Most of the gradient therefore goes to scenes the model already drives well. On the difficult scenes every rollout fails, so rewards are nearly equal, the update is weak, and the little signal left simply reinforces the least bad failure. RePT (Re-targeted Post-Training) makes two changes. It post-trains only on the scenes the supervised model scores lowest, chosen once before training. And because these scenes collapse onto one failing behavior before any alternative can succeed, it adds a diversity bonus: rollouts are clustered by their joint trajectories, since what must stay distinct is whether an agent yields or pushes ahead, each is rewarded for standing outside the others' clusters, and none is rewarded once its realism falls a margin below the group mean. Alternatives thus keep being sampled until the realism reward can tell which one clears the interaction. On WOSAC 2025, RePT sets the highest realism reported and is the only post-training we test, ours or published, that improves the hardest scenes at all, with no change to architecture or inference cost.

## 108. Size Matters in Anomaly Detection, Especially for Small Defects

**Topics:** Perception & SLAM<br/>
**Authors:** Joongwon Chae, Lihui Luo, Yang Liu, Yiyi Cai, Roger Guangxuan Liu, Wenjie Li, Peiwu Qin, Ilmoon Chae et al.<br/>
**Submitted:** 2026-12-31 07:07 UTC<br/>
**arXiv:** [2612.49941](https://arxiv.org/abs/2612.49941)

Trained and training-free anomaly detectors alike almost always use a $28 \times 28$ patch grid inherited from default backbone inputs. Is that grid really optimal for defects only a few pixels wide? Enlarging the input hits two obstacles: memory selection slows down sharply, and image AUROC, the metric usually checked first, barely moves or drops. On the anomaly map, however, localization improves substantially across detectors and benchmarks. We introduce LiNA, a training-free detector that keeps a finer grid and resolves each obstacle in turn. A fixed-size random memory bounds search cost, whitened residuals across two self-supervised encoders improve ranking, and an image-guided filter aligns outlines to object edges. Because compressing peaks for sharp outlines buries small defects in pooled image scores, LiNA reads its shared features twice: a linear map ranks images, and a nonlinear map localizes defects. LiNA reaches 83.7% pixel AP on MVTec AD and 67.4% on VisA with the highest image AUROC, and with the same setting achieves 62.5% pixel AP on Real-IAD.

## 109. KineBridge-WAM: Bridging 3D Scene Geometry with Robot Actions via Kinematic 3D Velocity for Occlusion-Robust World Action Models

**Topics:** Manipulation & Grasping<br/>
**Authors:** Chupeng Liu, Jialin Liu, Zijun Qiu, Yinchen Tian, Yantong Hao, Runkai Zhao, Weijian Xie, Donghui Shen et al.<br/>
**Submitted:** 2026-12-31 07:03 UTC<br/>
**arXiv:** [2612.49933](https://arxiv.org/abs/2612.49933)

For manipulation, World Action Models (WAMs) reuse video diffusion priors to predict scene evolution together with executable robot actions. Recent geometry-aware WAMs incorporate 3D cues to enrich scene representations, yet inferring appropriate robot actions from incomplete scene geometry remains challenging under occlusion. Forward kinematics grounds actions in a shared 3D space with depth observations, offering a physically grounded basis for bridging scene geometry with robot actions. Building on this insight, we introduce KineBridge-WAM, a WAM trained in two stages that connects the visual-depth and action branches of a Mixture-of-Transformers (MoT) through a learnable scene-action bridge grounded in kinematics-derived 3D velocities. We introduce a visual-depth branch that fuses video tokens with Spatial Grounding Tokens (SGTs), combining inherited video priors with independent depth supervision to learn geometry-aware representations. Within the MoT, Kinematic Bridge Queries (KBQs) aggregate scene and action information through block-sparse attention, forming a learnable interface between the visual-depth and action streams. In Stage 2, the Kinematic 3D Velocity Field (K3DV) provides auxiliary supervision for KBQs through the frame-to-frame motion of fixed gripper-surface points computed via forward kinematics along recorded trajectories, tying geometric understanding to action generation. Experiments show that KineBridge-WAM sets a new state of the art on LIBERO-Occ both with and without wrist-camera observations, reaches 92.73% average success on RoboTwin 2.0, and supports real-world deployment with efficient action-only inference. Code is available at https://github.com/ViTracing/research-kinebridge-wam

## 110. From Actions to Consequences: Consequence-Grounded Action Latents with Test-Time Alignment for Robot Policies

**Topics:** Perception & SLAM<br/>
**Authors:** Chupeng Liu, Jialin Liu, Buqing Nie, Runkai Zhao, Yinchen Tian, Yicheng Zhu, Haoxiang Yang, Zihao Yuan et al.<br/>
**Submitted:** 2026-12-31 06:49 UTC<br/>
**arXiv:** [2612.49918](https://arxiv.org/abs/2612.49918)

Generalist robot policies predict action chunks comprising commands that low-level controllers translate into motion. Controller mismatch at deployment can cause identical commands to yield different physical consequences. Correcting such deviations requires specifying intended action consequences and using feedback on realized consequences to adjust subsequent actions. We propose a consequence-grounded action latent space for policy learning and reuse its learned connection to physical consequences at test time to compensate for deviations between intended and realized robot motion. The Consequence-Grounded Action Encoder (CGAE) encodes action chunks into latents, with a jointly trained consequence predictor mapping them to realized end-effector motion and gripper state. Supervised by the frozen CGAE's latents, a policy's action expert is fine-tuned to ground its latent action space in intended physical consequences. During rollout, Test-Time Consequence Alignment (TTCA) introduces a lightweight test-time adapter, which offsets the intended consequence by a learned compensation and maps the result back to the latent space. Updating this adapter from the discrepancy between intended and realized consequences, with gradients backpropagated through the reused consequence predictor, compensates for controller mismatch in closed loop without modifying the policy. On the four LIBERO suites under random controller perturbation, our method improves the average success of a representative WAM and VLA by 16.0 and 7.3 percentage points, respectively.

## 111. FUABench: Benchmarking LLM Agents for Direct Tokamak Plasma Control

**Topics:** Learning & Embodied AI<br/>
**Authors:** Yuanpan Zhu, Yushuai Cui, Chao Bai, Guohong Deng, Heng Liu, Jie Yang, Siqi Ding, Guoyang Shi et al.<br/>
**Submitted:** 2026-12-31 06:41 UTC<br/>
**arXiv:** [2612.49909](https://arxiv.org/abs/2612.49909)

Large language model (LLM)-driven agents have made rapid progress in interactive domains such as computer use and robotic control. In comparison, tokamak plasma control in nuclear fusion represents a far more challenging frontier, where AI methods have already achieved notable advances. However, existing approaches still rely on task-specific reinforcement learning (RL) methods, and whether LLM agents can directly perform closed-loop plasma control remains unexplored and lacks a dedicated benchmark. To address this gap, we introduce FUABench, which evaluates the direct closed-loop control capabilities of LLM agents in the tokamak simulator. The benchmark spans four tasks covering steady-state position and shape maintenance, multi-X-point configuration, and dynamic trajectory tracking, and systematically examines how LLM reasoning effort and LLM-simulator interaction protocols affect control quality. Overall, our evaluation delineates the capability boundaries of LLM agents for direct plasma control. On the one hand, the leading LLM agent performs reliably on steady-state position and shape maintenance; on the other hand, it falls far behind task-specific RL controllers on multi-X-point and dynamic trajectory tasks. Furthermore, removing measurement noise and delay yields marked gains on these complex tasks, and when all four X-points are simultaneously valid, the agent achieves performance comparable to that of the RL controller. These findings reveal both the potential and current limitations of LLM agents in direct plasma control. By establishing a systematic evaluation framework, FUABench paves the way for future research on integrating LLM agents into fusion control systems.

## 112. Few-Shot and Class-Agnostic Object Counting: A Mechanism-Driven Survey toward Reliable Open-World Numerical Perception

**Topics:** Perception & SLAM<br/>
**Authors:** Gang Lyu, Kai Jiang, Qiang Chen<br/>
**Submitted:** 2026-12-31 06:35 UTC<br/>
**arXiv:** [2612.49900](https://arxiv.org/abs/2612.49900)

Few-shot object counting (FSOC) and class-agnostic counting (CAC) aim to enumerate arbitrary or previously unseen categories from visual exemplars, language, multimodal cues, or implicit reference-less evidence. Architecture names and guidance modality alone do not explain how these systems count: the decisive differences lie in how target identity is represented, how it interacts with the query image, where object multiplicity is encoded, and how countable evidence is aggregated or verified. This review develops a two-axis framework that separates target-guidance form from dominant computational mechanism and organizes representative methods into four families: correspondence-driven conditioning; global relational and query-based reasoning; object-centric localization and verification; and semantic grounding with multimodal fusion. Across these families, we analyze a common target-to-count chain from guidance encoding to target representation, interaction, multiplicity-preserving evidence, and numerical decoding. This mechanism-level view exposes distinct bottlenecks, including support contamination and prototype drift, global distractor propagation, proposal and instance-separation errors, and the semantic-enumeration gap. Published MAE/RMSE results are interpreted as protocol-conditioned evidence rather than a universal leaderboard. Reliability and computational claims are likewise separated by evidence type, with source-reported robustness and efficiency information documented in the Supplementary Material. We conclude with mechanism-derived requirements for uncertainty, auditability, selective verification, and controlled failure in open-world numerical perception.

## 113. TARA: The Implicit Weights in Products of Anomaly Scores

**Topics:** Perception & SLAM<br/>
**Authors:** Joongwon Chae, Lihui Luo, Yang Liu, Yiyi Cai, Roger Guangxuan Liu, Wenjie Li, Peiwu Qin, Ilmoon Chae et al.<br/>
**Submitted:** 2026-12-31 06:18 UTC<br/>
**arXiv:** [2612.49874](https://arxiv.org/abs/2612.49874)

Industrial anomaly detectors must identify defective items and localize defective pixels using only normal reference images. Without defect labels to learn fusion weights, many detectors multiply anomaly signals at inference time. Multiplication appears weight-free, yet to first order it weights each standardized score by its relative variation on normal images, $σ/m$, the standard deviation divided by the median. Even when two scores rank all images identically, a score with a high normal baseline receives little implicit weight and cedes the final ranking to the other signal. We isolate this effect with rank-preserving controls and predict product AUROC from factor AUROCs and class correlations without fitted parameters across industrial, medical, and tabular benchmarks. Guided by this insight, we introduce Tail-Aware Reference Anchoring (TARA), a training-free detector that stretches upper-tail map responses and removes normal baselines before multiplying a cross-encoder verification signal. Across seven detection and localization metrics, TARA ranks first overall among 12 configurations on both MVTec AD and VisA, and reaches 97.55% item AUROC on Real-IAD.

## 114. What Can a Robot Teach Itself in Simulation Between Real-World Trials?

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jie Lu, Wei Bai<br/>
**Submitted:** 2026-12-31 05:54 UTC<br/>
**arXiv:** [2612.49850](https://arxiv.org/abs/2612.49850)

Once a robot passes every routine test, what should it practice next? We gave language model agents a working block assembly controller and a physics simulator calibrated from routine robot motions. Between physical trials, the agents designed new structures, examined simulated failures, and revised the code without demonstrations. In six independent runs, agents designed overhangs that balanced when complete but had no stable layer-by-layer build order at the specified positions. In every run, the first such test coincided with the first round-end program allowing an early counterweight; revised programs also added relative placement adjustments within tolerance. On unfamiliar structures at risk of collapse, the six frozen programs completed 15/24 builds versus 0/28 for the starting controller and programs developed on preset or random tasks. In matched reruns on three structures, disabling early counterweighting or relative placement adjustments cut success from 16/18 to 0/18. Two revised programs ran unchanged on a physical robot arm without a language model, completing 7/12 at-risk builds versus 0/6 for the starting controller. All six control builds succeeded.

## 115. Cryomni: Cryo-EM Foundation Model Using Self-Supervised Learning

**Topics:** Manipulation & Grasping<br/>
**Authors:** Yi Yang, Yuanyuan Zhang, Peng Sun, Guojun Qi, Xiao Wang, Tianfan Fu<br/>
**Submitted:** 2026-12-31 04:35 UTC<br/>
**arXiv:** [2612.49778](https://arxiv.org/abs/2612.49778)

Cryo-electron microscopy (cryo-EM) density maps provide a common source of three-dimensional structural information for structure detection and automated model building, but most deep learning methods are developed for a specific downstream task or modeling workflow. How well representations learned from experimental density maps transfer across these tasks remains unclear. Here we present Cryomni, a cryo-EM foundation model that learns transferable representations of molecular structure directly from experimental density maps. Cryomni was pretrained using self-supervised 3D masked autoencoding on approximately 22,000 experimental cryo-EM maps with reported resolutions of 1-10 angstroms. The pretrained model captures local density patterns and their broader structural context, supporting a range of downstream tasks through task-specific fine-tuning. First, Cryomni improved the detection of atoms, amino acids, protein secondary structures and DNA/RNA density. Second, integrating Cryomni into established de novo modeling workflows improved the accuracy of protein backbone tracing and the precision of base assignments in DNA and RNA. Finally, Cryomni enabled more accurate placement of individual subunits during template-based assembly of protein complexes. Together, these findings demonstrate how self-supervised learning can harness the growing archive of experimental cryo-EM maps to advance automated structure determination across molecular scales.

## 116. Where on Earth Was That? Aligning Maps through Time

**Topics:** Perception & SLAM<br/>
**Authors:** Hua Zhou, Junho Kim, Junhyeong Cho, Hadar Averbuch-Elor<br/>
**Submitted:** 2026-12-31 04:28 UTC<br/>
**arXiv:** [2612.49766](https://arxiv.org/abs/2612.49766)

From Ptolemy's world map to Google Maps, maps have served for centuries as one of the most fundamental representations for depicting geographic reality. Yet for maps spanning diverse geographic regions and eras, answering a seemingly simple question-"where on Earth was that?"-remains challenging, as their alignment with modern geographic coordinates still relies heavily on manually identified correspondences. To address this challenge, we introduce a new dataset, Atlas through Time, that assembles maps depicting places around the world across several centuries into an atlas grounded to modern geographic coordinates through crowdsourced point correspondences. Building on our dataset, we propose MapAligner, a fully automated coarse-to-fine pipeline that uses a multimodal large language model for coarse geographic localization and a fine-tuned 2D foundation model for estimating fine-grained correspondences. We demonstrate that our approach outperforms existing methods and generalizes to unseen cartographic styles, even supporting direct alignment between maps drawn in different eras, despite being trained only to match historical maps with modern maps rendered in a single style. Moreover, we show that our method can bootstrap its own training using predicted correspondences from additional maps that lack ground-truth point matches, yielding further improvements in alignment accuracy.

## 117. RoGE: Benchmarking Robot Adaptation in a Changing World

**Topics:** Learning & Embodied AI<br/>
**Authors:** Xuanya Zhu, Feifan Song, Wenqing Wang, Haosen Yang, Da Li, Xiatian Zhu<br/>
**Submitted:** 2026-12-31 03:48 UTC<br/>
**arXiv:** [2612.49708](https://arxiv.org/abs/2612.49708)

A longstanding goal of robotics is to develop intelligent systems that operate autonomously in a complex and ever-changing world. As a task unfolds, users may revise their instructions, rendering previously completed work unnecessary, while changes in the physical environment may help or hinder progress. We argue that a hallmark of robotic intelligence is the ability to interpret these changes and determine which actions to preserve, revise, or abandon. Benchmarks increasingly evaluate robots under changing conditions, yet few systematically examine how goals and environmental changes interact during execution. To bridge this gap, we introduce RoGE (Robot Adaptation to Changing Goals and Environments), a comprehensive system-level benchmark. From a shared prefix of each robot's own execution, we cross original and revised goals with different environmental conditions to assess goal understanding, environmental awareness, and goal-environment adaptation. Extensive evaluations reveal that frontier vision-language-action and world-action models struggle to follow revised instructions and perform substantially worse when environmental changes invalidate previously successful actions. Even models that handle each change separately can fail when a revised goal makes a previously unnecessary adjustment essential. An agentic system shows considerable potential, albeit at substantial inference cost.

## 118. Temperature-Based Predictive Workload Distribution in Data Centers

**Topics:** Manipulation & Grasping<br/>
**Authors:** Suraj Datta, Zheng Liu<br/>
**Submitted:** 2026-12-31 03:12 UTC<br/>
**arXiv:** [2612.49663](https://arxiv.org/abs/2612.49663)

In data centers, graphics processing units (GPUs) operating at different temperatures can complete the same workload at different times. Higher temperatures can cause GPUs to reduce their clock frequency or pause computation, increasing the workload's overall completion time. This research proposes a predictive, temperature-based scheduling algorithm that distributes batches of independent, double-precision general matrix multiplication (GEMM) tasks among GPUs based on their initial temperatures and predicted performance. A two-node thermal model simulates temperature changes in the silicon die and cooling assembly. We evaluated two thermal control methods, the maximum junction temperature limit (hard limit) and thermal throttling. The hard limit pauses the computation once the GPU reaches 95 degree Celsius, while thermal throttling gradually reduces the clock frequency starting at 90 degree Celsius. Three optimization algorithms, greedy, genetic algorithm, and particle swarm optimization, were compared against uniform allocation and thermal headroom allocation. We performed simulations using 6, 10, 20, and 200 GPUs across ten different initial temperature configurations. We also measured the computational overhead of each algorithm. Compared with uniform allocation, the proposed greedy algorithm reduced average execution time by 3.41% - 3.59% under the hard limit and 2.38% - 2.56% under thermal throttling for workloads averaging 60 GEMM tasks per GPU. The results show that predictive workload distribution can reduce overall computation time while holding GPU temperatures within allowable limits.

## 119. Improving Neural Rendering in Distractor-Corrupted Scenes via Uncertainty-Guided Diffusion

**Topics:** Perception & SLAM<br/>
**Authors:** Zhan Li, Wenjie Mu, Jingxiao Han, Tong Wu, Ziniu Liu, Chuanzhou Su, Xuanyi Shen, Fan Lu et al.<br/>
**Submitted:** 2026-12-31 02:59 UTC<br/>
**arXiv:** [2612.49648](https://arxiv.org/abs/2612.49648)

Diffusion-based generative restoration can further improve rendering quality, but typically requires clean, distractor-free supervision, which is unavailable in distractor-corrupted scenes; directly applying frozen generative priors avoids this requirement but limits adaptation to scene-specific degradations. We propose UG-Diff, an uncertainty-guided diffusion restoration framework that learns static structure restoration directly from observations containing transient distractors, without requiring clean supervision or additional annotations. Our key insight is to use uncertainty as a conditioning signal to modulate the diffusion input, enabling the model to jointly learn static structure restoration and transient distractor fitting within a unified framework to match the training targets, thereby preventing distractors in the supervision from contaminating the generative prior. Specifically, we design an Uncertainty Mixing Strategy that adaptively modulates the diffusion input with uncertainty characterizing distractors, allowing the model to learn an uncertainty-conditioned mapping directly from distractor-corrupted supervision: in low-uncertainty regions, it draws more on the original rendering to restore static structures; as uncertainty increases, the perturbation progressively intensifies, shifting reliance toward generative priors to fit distractors; at inference, setting the uncertainty to zero reduces the learned behavior to static structure restoration. We further introduce Multi-view Condition Injection, which aggregates complementary cues from multiple reference views to compensate for insufficient single-view information, effectively supporting both static structure restoration and distractor fitting. Experiments on diverse distractor-corrupted datasets demonstrate that UG-Diff consistently outperforms existing baselines.

## 120. Should I Drill or Should I Scan? Optimal Visual Search Strategies in Volumetric Medical Images

**Topics:** Perception & SLAM<br/>
**Authors:** Anqi Zhang, Miguel P. Eckstein<br/>
**Submitted:** 2026-12-31 02:53 UTC<br/>
**arXiv:** [2612.49638](https://arxiv.org/abs/2612.49638)

Radiologists search through volumetric stacks of image slices for signs of disease. Because reading time is limited, radiologists develop efficient strategies. They scroll through slices while maintaining gaze (drilling), make multiple eye movements within a slice before advancing (scanning), or combine both. In breast images, they fixate more often on regions with higher contrast and low-spatial-frequency content. Unknown is what gives rise to these strategies and whether they optimize accuracy given the interaction between target/background properties and human peripheral visual processing. We assess the causal influence of search strategy on 3D target localization accuracy by instructing human observers to drill or scan (verified with eye-tracking) while searching with different targets and backgrounds. For explanation, we compare human accuracy to image-computable foveated models constrained to drill or scan. Critically, we develop a 3D Foveated Ideal Searcher (3D-FIS) and analyze its emergent strategies. Two experiments show drilling outperforms scanning for large (mass-like) targets and low-contrast (fatty) backgrounds, in which the target is detectable in the periphery. Scanning outperforms drilling for small (microcalcification-like) targets and high-contrast (dense) backgrounds. The third experiment shows drilling in dense regions outperforms drilling in fatty regions in the mixed-density images. These interactions are predicted by foveated models matched to human peripheral visibility. The 3D-FIS shows an emergent strategy of predominant drilling with high peripheral visibility, mixed drilling and scanning with low peripheral visibility, and predominant drilling in dense regions of mixed-density images. Together, these findings suggest that radiologists' 3D search strategies may reflect a rational attempt to optimize search accuracy.

## 121. RecoverScope: Physical-State Scoped Skill Recovery for Robot-Use Agents

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jiaqi Fan, Xuyu Fan, Rui Xu, Qing Wang, Xu Li, Yili Fu<br/>
**Submitted:** 2026-12-31 01:55 UTC<br/>
**arXiv:** [2612.49571](https://arxiv.org/abs/2612.49571)

Vision-language models (VLMs) can control manipulators without demonstrations by grounding objects and invoking motion primitives, yet first-attempt grasps fail frequently due to depth noise, collisions, and occlusion. Fixed retries rarely rescue misaligned grasps, while online VLM repair substantially increases inference latency and token overhead and often causes harmful edits. We propose RecoverScope, a two-stage recovery framework for frozen off-the-shelf VLMs requiring zero target-task demonstrations or fine-tuning. Offline on three development tasks, paired replay runs each candidate skill alongside default retry from matched failure checkpoints, fits a 4D observable physical state scope over effective rescue states, prunes harmful regions, and freezes a compact skill library. Online, a tri-state verifier triggers recovery on confirmed misses or cost-gated unresolved grasps, invoking the highest-ranked matching skill with zero online VLM repair or falling back to default retry when no scope matches. On 10 unseen RoboCasa tasks under Qwen3.8-27B, RecoverScope reduces execution time by 29.6 percent and token usage by 50.2 percent over online VLM repair while improving success, and more than doubles the success rate of HexaShell at 2.4 times faster execution. Transferred without retraining to Qwen4, the same frozen library reaches 40.0 percent success on seven open-top tasks, outperforming fixed retry at 29.3 percent, online repair at 35.7 percent, and pi 0.5 at 35.0 percent, while completing 40 of 45 zero-shot trials on a real Franka Panda robot. Code and videos will be available at [https://github.com/Jq-F/RecoverScope].

## 122. Noemia: A Shared Thought Space for Asymmetric Multimodal Grounding in Human--AI Voice Dialogue

**Topics:** Manipulation & Grasping<br/>
**Authors:** Jun Rekimoto<br/>
**Submitted:** 2026-12-31 01:36 UTC<br/>
**arXiv:** [2612.49550](https://arxiv.org/abs/2612.49550)

As AI interfaces shift from text to spoken conversation, they often give both parties the same single channel of alternating voices. We argue that this underuses machines' strengths. We propose asymmetric multimodal grounding: humans speak and point, while the AI combines speech with a persistent, shared discussion map. Noemia renders concepts, key points, and retrieved references, with visual updates paced to what users have heard. The user's cursor grounds ``this paper,'' while the AI highlights its referents. In a within-subjects study (N=18) comparing the integrated system with a voice-and-transcript baseline, participants reported a significantly better perceived grasp of discussion structure, easier return to earlier points, easier deictic referencing, and better access to related information, but also significantly more distraction and information overload; perceived attentional alignment did not differ significantly. The attentional cost of a display that the AI keeps reorganizing emerges as a central design challenge for AI-maintained shared surfaces. (Project page: https://lab.rekimoto.org/projects/noemia)

## 123. Distributed Pursuit for Encirclement and Capture via Robust Control Barrier Functions

**Topics:** Navigation & Autonomy<br/>
**Authors:** Dinesh Patra, Deepak G, Ashish R. Hota<br/>
**Submitted:** 2026-12-31 00:42 UTC<br/>
**arXiv:** [2612.49520](https://arxiv.org/abs/2612.49520)

We consider a pursuit-evasion scenario in which a team of pursuers must capture an evader with an unknown strategy while keeping it inside the convex hull of their positions and avoiding collisions with one another and with static obstacles. Existing encirclement strategies rely on kinematic or linear models, are mostly limited to the plane, and do not account for collision and obstacle avoidance. In this paper, we show that signed areas in two dimensions and signed volumes in three dimensions are necessary and sufficient certificates of encirclement and encode them as robust CBF constraints for pursuers with general control-affine dynamics. These constraints are affine in the pursuers' inputs and account for the worst-case evader input. Furthermore, we enforce these constraints, together with input, collision, and obstacle avoidance constraints, through a distributed safety filter that minimally modifies a nominal controller that is designed to provide capture guarantees. Numerical case studies with a single-integrator evader and either single-integrator pursuers in two and three dimensions or planar unicycle pursuers illustrate the effectiveness of the proposed framework. A software-in-the-loop case study with quadrotors in Gazebo further validates the controller in a high-fidelity simulation.

## 124. Performance-Guaranteed Dimension Reduction for Vehicle Scheduling at a Shared Conflict Area

**Topics:** Learning & Embodied AI<br/>
**Authors:** Keke Long, Hang Zhou, Shixiao Liang, Xiaopeng Li<br/>
**Submitted:** 2026-12-31 00:40 UTC<br/>
**arXiv:** [2612.49516](https://arxiv.org/abs/2612.49516)

Vehicle platooning reduces the dimension of the vehicle scheduling problem but restricts admissible passing sequences and may increase delay. However, how much optimality may be sacrificed through such aggregation remains insufficiently understood. For a single conflict area with mutually conflicting approaches, we bound the increase in minimum average delay per vehicle. With fixed safety headways, this bound depends only on the maximum platoon size and the maximum allowed gap between the earliest entry times of successive vehicles in a platoon. It holds for all arrival patterns and finite system sizes under first-in-first-out service on each approach. Based on this finding, we consider a platoon formation rule that incorporates both factors. We further prove that the derived bound is asymptotically tight as the maximum platoon size increases. In paired static experiments, platooning substantially reduced Gurobi solver time with only a slight increase in delay. In rolling simulations, platooning reduced average waiting time per vehicle by 40.9% and 13.8% under two representative scenarios compared with vehicle-level scheduling. In reinforcement learning experiments, platooning reduced inference time by 20--24% with only a 5.7% increase in mean delay.

## 125. ScoutNVS: Learning Where to Look for Long-Context Real-Time View Synthesis

**Topics:** Navigation & Autonomy<br/>
**Authors:** Youngrae Kim, Srinivas Kaza, Stephen Lombardi, Tiancheng Sun, Kathryn Heal, C. -C. Jay Kuo, Peter Anthony Beerel, Xuan Luo<br/>
**Submitted:** 2026-12-30 23:17 UTC<br/>
**arXiv:** [2612.49472](https://arxiv.org/abs/2612.49472)

Online novel view synthesis (NVS) renders a scene from a synthetic viewpoint using only the frames observed so far. When a camera operates continuously (e.g., AR/VR headsets or mobile robots) this context can grow long. Each new frame may reveal surfaces that were previously occluded. Most methods often struggle to efficiently incorporate this new information. They either sacrifice detail by packing new observations into a fixed-size world state, or sacrifice runtime performance by growing the state. Each target view only needs a tiny portion of the context to render properly. We present ScoutNVS, a near-real-time streaming novel-view synthesis model, to exploit this property. A low-resolution streaming "scout" processes every frame, and its attention pattern is used to select the regions of stored frames from which a high-resolution model renders the target view. With a fixed number of selected regions, the cost of high-resolution rendering does not grow with the context length. Experiments show that ScoutNVS keeps improving as the context grows and recovers content observed hundreds of frames ago, while rendering in near real time (25-30 FPS, $512^2$). These results suggest that long context helps view synthesis, if the model knows where to look.

## 126. Spherical Beltrami Tensors: A Representation of Spherical Bijections for Map Compression and Cortical Registration

**Topics:** Perception & SLAM<br/>
**Authors:** Zhehao Xu, Lok Ming Lui<br/>
**Submitted:** 2026-12-30 22:08 UTC<br/>
**arXiv:** [2612.49405](https://arxiv.org/abs/2612.49405)

Spherical bijections enable the transfer and comparison of surface measurements on closed genus-zero structures in medical imaging and geometry processing. Compact storage and accurate registration under missing or lesioned surface geometry remain challenging, as manipulating vertex coordinates without geometric constraints can distort local geometry and introduce foldovers. We propose the spherical Beltrami tensor (SBT), a representation that encodes, on a pair of disk charts, the local geometric distortion of spherical quasiconformal mappings without requiring overlapping coordinate charts. We prove a one-to-one correspondence between weldable SBT equivalence classes and spherical quasiconformal homeomorphisms up to Möbius post-composition, and develop welding-based reconstruction algorithms under three-point normalization and multiple soft landmarks. Building on this representation, we derive a cosine--Fourier spectral compression scheme with perturbation error bounds. For cortical surface registration, we predict SBT fields and soft landmarks from complete or partially observed cortical geometry, which are used to reconstruct a bijective map for parcellation and sulcal landmark transfer. Experiments on synthetic and cortical surface datasets demonstrate fold-free reconstructions across all compression and registration benchmarks while achieving lower compression error and faster, more accurate cortical registration and anatomical transfer than competing baselines.

## 127. When RLVR Sharpens and SFT Expands: Reliability, Coverage, and Boundaries in Small Math Models

**Topics:** Learning & Embodied AI<br/>
**Authors:** Tusher Bhomik, Soumik Bhattacharjee<br/>
**Submitted:** 2026-12-30 21:09 UTC<br/>
**arXiv:** [2612.49359](https://arxiv.org/abs/2612.49359)

When reinforcement learning (RL) raises a language model's math accuracy, has the model learned to solve new problems, or does it only solve familiar ones more often? The answer decides what RL can be trusted to add. We separate the two by sampling up to 64 answers per problem. Reliability is the accuracy of a single answer; coverage is the chance that at least one answer is correct. We compare supervised fine-tuning (SFT), three RL algorithms, and SFT followed by RL on two small Qwen base models, always testing with the same plain prompt. This matters because the chat prompt used in training lowers the Qwen2.5-Math-1.5B base model from 61.5% to 34.8% on MATH-500 and makes RL gains look 25-28 points large. Under the plain prompt, RL on this model raises reliability by 0.7-3.1 points, while coverage stays within 0.6 points of the base model's 93.2%. The gains concentrate on problems that the base model already solves some of the time. SFT depends on its training solutions. Long worked solutions from NuminaMath raise coverage by 2.4 points on MATH-500 and 4.8 points on OlympiadBench, whereas short solutions from MATH cut reliability by 14.9 points without a detected coverage gain. The pattern is not universal: on Qwen3-1.7B-Base, GRPO raises coverage by 2.2 points in two separate runs. Changing only the random seeds or the GPU type moves accuracy by 1-2 points, about as much as changing the RL algorithm. We recommend reporting coverage, a shared test prompt, and repeated runs next to single-answer accuracy.

## 128. Spiking Encoder-Only Active Inference: Dynamic Control through Neuromorphic Joint-Embedding Learning

**Topics:** Learning & Embodied AI<br/>
**Authors:** Viet Dung Nguyen, Alexander Ororbia<br/>
**Submitted:** 2026-12-30 21:07 UTC<br/>
**arXiv:** [2612.49355](https://arxiv.org/abs/2612.49355)

In this work, we develop and study a novel instantiation of active inference in the context of neuromorphic computing; concretely, we propose the framework for what we call spiking active inference (Sp-AIF). Our computational formulation provides an important starting point for how to design an effective, more neurobiologically-plausible cognitive control system purely in the context of pulse-based transmission. Utilizing modern practical modeling tools from spiking neural networks and self-supervised learning, we demonstrate, using surrogate gradient-descent, how an active inference neuronal circuit can adapt from the ground-up, without model-transfer or distillation, i.e., it learns and conducts inference purely through spike trains while balancing the core dual objectives of epistemic foraging (an information gain-based form of intelligence exploration) and a prior preference (to provide an instrumental task-specific signal). Notably, we also develop our Sp-AIF framework to focus on self-supervised, encoder-only (joint-embedding) centric learning -- this means that our active inference circuit does not require learning a generative (decoder) model of raw sensory input and instead focuses on extracting high-level, parsimonious features that support (world) model-based reinforcement learning. We examine the efficacy of Sp-AIF on the Mujoco physics simulation platform, which includes varied robotic control tasks.

## 129. Discovering Covert Group-Conditional Behavior in LLMs

**Topics:** Manipulation & Grasping<br/>
**Authors:** Ian Rios-Sialer, Eli Wang, Adegoke Olubusi<br/>
**Submitted:** 2026-12-30 21:04 UTC<br/>
**arXiv:** [2612.49353](https://arxiv.org/abs/2612.49353)

Mass manipulation can be instrumental in achieving ambitious goals, such as gaining power. A misaligned or misused AI may attempt to manipulate a population by covertly treating certain user groups differently. In this work, we present a pipeline to discover covert group-conditional behavior introduced by fine-tuning or prompting. Our pipeline uses helper LLMs to compare the group-conditional behavioral distributions of a target LLM. Our helper LLMs propose candidate user groups that may be affected, generate synthetic probing prompts, formulate hypotheses about behavioral differences, and score responses of the target LLM. We then identify the most differentiating behaviors and the most differently treated user groups. We evaluate our pipeline on currently published model organisms of hidden behavior, including AuditBench. Our pipeline detects the hidden group-conditional behavior and identifies the affected user group in 17 of 28 audits (AUC 0.72-0.77) but it also yields too many false positives for fully automated detection. Our work shows how helper LLMs can be used to automate the discovery of hidden behavior that targets specific user groups.
