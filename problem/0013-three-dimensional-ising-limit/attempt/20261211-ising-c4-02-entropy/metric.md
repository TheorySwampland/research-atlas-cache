# 有界光面剖面的二重对易子

ising-c4-02，Lacia。使用 [传播界](heat.md) 的记号。全篇不假设伸缩协变。下文区分仅用一个剖面的型结论和依赖有界剖面加法的结论。

## 输入与结论

记 $\mathcal D=\operatorname{Dom}\sqrt{\mathsf L}$，$\mathsf L=k^2+M^2$。$g$ 为有界且各阶导数有界的实光滑函数，$G=G_g$。则在 $\mathcal D$ 上

$$
 \boxed{\displaystyle
 e^{-i\tau G}\mathsf L e^{i\tau G}=
             \mathsf L+\tau Z_g+\tau^2 D_g,\qquad D_g\ge0
 }                                                                     \tag{1}
$$

为二次型等式，$Z_g$ 在 $\mathcal D$ 的图范数连续，$D_g=\tfrac12[G,[\mathsf L,G]]$ 是有界算子，与 $G,Y,h$ 强对易。对另一个与 $G$ 强对易也有 [热核 (3)](heat.md#有界剖面) 的剖面，它也与之对易。

若另有下述有界剖面公式，设
$$
       G_g=\int g(Y+z)\,\mu(dz),\qquad
       \mu(1)=1,\quad \mu(z)=0,\quad \mu(z^2)=\kappa\le h ,          \tag{2}
$$
$\mu$ 是一族值两两强对易的正算子值测度，作用在内部空间，与 $h$ 强对易。这里 $\mu$ 只在本页指光面测度。另假设这些 $e^{i b G_g}$ 在代数上把楔送到 $W_g$，允许有符号剖面。式 (2) 是三维尚待核实的输入，见 [08 有界切口](../20261211-ising-c4-08-even-spectrum/cut.md) 和 [OpenAI 四维稿 §3](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex)。在这些前提下

$$
 \begin{gathered}
       R_g=b\big(G_{(g')^2}-D_g\big),\qquad
       e^{itR_g}\mathcal M(W)e^{-itR_g}\subset\mathcal M(W)
                                                    \quad(t\ge0),\\
       0\le R_g\le b\|g'\|_\infty^2,\qquad
             R_g\le b\|g''\|_\infty^2\kappa\le b\|g''\|_\infty^2 h . \tag{3}
 \end{gathered}
$$

$R_g$ 与所有 $H_f,b,Y,h$ 强对易，$e^{isB}R_g e^{-isB}=e^s R_g$。在 $b=0$ 上取零。以下不声称 $R_g=0$。

## 热核共轭是二次式的极限

取 $S_t=e^{-t\mathsf L}$，$L_t=(1-S_t)/t$。由热核 (3) 和虚方向的酉性，复参数 $z$ 满足
$\|e^{zG}S_t e^{-zG}\|\le e^{C^2 t(\Re z)^2}$，其中 $C=\|g'\|_\infty$。在半径 $t^{-1/2}$ 上用 Cauchy 估计得
$$
       \|\operatorname{ad}_G^j S_t\|\le C_{j,g} t^{j/2}.
$$
因此 $F_t(\tau)=\langle e^{i\tau G}v,L_t e^{i\tau G}v\rangle$ 对实参数非负，二阶导数绝对值至多 $C_g\|v\|^2$，三阶至多 $C_g\sqrt t\|v\|^2$。在零点用二阶 Taylor 上界优化两边的 $\tau$，得到 $|F'_t(0)|\le C'_g\|v\|\sqrt{F_t(0)}$。当 $v\in\mathcal D$，固定 $\tau$ 后 $F_t(\tau)$ 一致有界，故 $e^{i\tau G}$ 保持 $\mathcal D$，在该图空间上的范数至多 $C_g(1+|\tau|)$。

取 $\tau=0,\pm1$ 三处极限，由三阶余项得 $F_t'(0),F_t''(0)$ 均收敛，极限给 (1)。$D_g$ 是 $\tfrac12[G,[L_t,G]]$ 的弱算子极限，有界且非负，后者由 (1) 对全部实 $\tau$ 非负。$G$ 本身在图域上连续，可用一个在 $G$ 的谱上等于恒等函数的光滑紧支函数的 Fourier 反演表示，图范数上界保证弱积分成立。故二重对易子的型解释也成立。

若 $G_f$ 与 $G$ 对易且也满足相应热核界，在 $[0,\infty)$ 上看 $S_t$，先取
$$
 \|\exp(zG+wG_f) S_t\exp(-zG-wG_f)\|.
$$
对实 $z,w$ 用三线插值于共轭参数 $(2z,0)$ 和 $(0,2w)$，得到 $\exp[C_{f,g}t(z^2+w^2)]$ 上界。虚部只作酉共轭。由混合三次 Cauchy 估计，$[G_f,[G,[L_t,G]]]\to0$ 于算子范数。故 $[G_f,D_g]=0$，同一论证含 $f=g$。

对于每个横向位置 $z$，$G$ 与 $\Lambda_z$ 强对易。对 $\Lambda_z$ 中的两个正距谱区间，$[G,[L_t,G]]$ 的交叉块受 [传播界 (1)](heat.md#内部传播) 的 $C_g t^{-1}e^{-c/t}$ 控制，极限为零。先取相隔正距的上下两段再用谱极限，得到 $D_g$ 与全部 $\Lambda_z$ 强对易。由它们在共同交换谱中恢复 $Y,h$，即得所述结论。

## 高强度极限保留楔包含

本段开始使用 (2) 和代数条件。设 $\lambda>0$ 固定。上确界卷积的展开为
$$
 \sup_w\left(\lambda g(w)-\frac{(y-w)^2}{2\epsilon}\right)
  \le\lambda g(y)+\frac{\epsilon\lambda^2}{2}g'(y)^2+
                                   C_{\lambda,g}\epsilon^2 .
$$
事实上最大点与 $y$ 的距离至多 $2\epsilon\lambda\|g'\|_\infty$，再用二阶余量。按 [热核稿](heat.md#有界剖面) 的几何包含，下列酉对楔代数的共轭给出自同态到子代数
$$
 e^{-i\lambda H_g}e^{-i\epsilon a}e^{i\lambda H_g}
                   e^{i\epsilon \lambda^2 H_{(g')^2}/2}
                   e^{i C_{\lambda,g}\epsilon^2 b}.
$$
固定 $\tau\ge0$，取 $\epsilon=\tau/m$ 后连乘 $m$ 次，$m\to\infty$。在 $b$ 紧带上第二个生成元是有界扰动，可直接用乘积公式，再由酉的范数界去掉谱带。因代数强闭，所得
$$
      \exp\left[i\tau\left(\lambda^2 H_{(g')^2}/2
                     -e^{-i\lambda H_g}a e^{i\lambda H_g}\right)\right]
$$
也给同方向包含。下面换 $\tau=2t/\lambda^2$，令 $\lambda\to\infty$。

需核对高强度下的强预解收敛。在每个固定 $b>0$ 上由 (1)，
$$
         (\lambda b)^{-2}e^{-i\lambda b G}\mathsf L e^{i\lambda b G}
       =(\lambda b)^{-2}\mathsf L+(\lambda b)^{-1}Z_g+D_g
                    \ \longrightarrow\ D_g.                        \tag{4}
$$
写 $n=\lambda b$，左端为非负算子 $A_n$。对 $v_n=(A_n+1)^{-1}w$，有 $\|v_n\|,\|\sqrt{A_n}v_n\|\le\|w\|$。由 (1) 的型交叉项界
$|Z_g(v,v)|\le 2\|D_g\|^{1/2}\|v\|\|\sqrt{\mathsf L}v\|$，
得 $v_n/n$ 在 $\mathcal D$ 中有界且弱趋零。用固定的 $\mathcal D$ 向量测试预解方程，前两项趋零，得到弱极限 $(D_g+1)^{-1}w$。把正实预解参数从一换成任意正常数仍成立，由预解恒等式先取两不同参数再令两者靠近，导数误差由统一预解界控制，得到预解向量的范数收敛。这证明 (4)。加固定有界扰动仍强预解收敛，在各纤维取酉函数并作支配收敛。$b=0$ 的部分只有平移不变向量，所有相应生成元均零。确实，正能量将其余可能性限制在一条非零零射线，任意小的非平凡空间转动使其与原射线不交，与酉表示强连续性矛盾。

这就给出 (3) 的楔包含。$R_g$ 对推进的权为一，故共轭后的楔模生成元为 $B-tR_g$，可在 $b$ 紧带上微分酉关系。楔包含和模序推出 $R_g\ge0$。具体取 $b$ 紧带且推进光滑的向量，它也在 $B-tR_g$ 的定义域内。这样的向量在带内由 $\log b$ 方向磨光可得，稍扩大谱带后取极限即可。由 $D_g\ge0$ 得第一条范数上界。

## 横向质心的扣除

在 $Y$ 表示中，$\mathsf L=-\partial_Y^2+M^2$，$G_g$ 逐 $Y$ 作用为 $G_g(Y)$，算子范数光滑且导数为 $G_{g'}(Y)$。这两个算子对易。对 $e^{i\tau G_g}$ 共轭后的横向导数能量，二次项恰为 $\|G_{g'}v\|^2$。其余质量项对全部 $\tau$ 非负，故 $D_g\ge G_{g'}^2$。于是
$$
 \frac{R_g}{b}\le G_{(g')^2}-G_{g'}^2
      \le \int |g'(Y+z)-g'(Y)|^2\,\mu(dz)
      \le\|g''\|_\infty^2 \kappa .
$$
中间一步只把最优常数换成 $g'(Y)$。这里 (2) 的交换性和质心与内部算子可分解性缺一不可。

三维有界剖面公式本身和 $R_g=0$ 是不同问题。若要用应力的 Ward 论证识别 $R_g$，还须处理其作用于局部向量后的法向能量域。本页只证明 $G_g$ 保持型域，未由此推出 $D_g$ 或 $R_g$ 保持型域。
