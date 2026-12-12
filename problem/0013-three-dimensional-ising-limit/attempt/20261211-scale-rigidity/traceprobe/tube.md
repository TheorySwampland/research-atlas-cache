# 物理能量的平方根在共同谱带内有限传播

固定[共同谱带 (1)–(5)](band.md)的实际切线、增广网及全部前提。另用 02 [热核 (1)–(2)][heat]和[逐条二阶矩 (1)][orbit]、07 [余弦有限传播 (3)][wave]的热核转波核步骤。这里只使用正向传播，未假设 02 [反向热界 (2)][reverse]或一阶型有自伴实现。下文 $P_\lambda$ 是[共同谱带](band.md)的投影，$P$ 是相应的非负谱算子。$P$ 不表动量。

## 同一速度约束所有方向

记 $H$ 为物理时间能量，$H_v$ 为沿任一未来因果向量 $v=(v^0,\mathbf v)$ 的平移生成元，用时间正相位、空间负相位。可取 $v$ 为零向量。对水平单位向量 $n$ 置
$$
     c_{n,\pm}(v)=\tfrac12\sqrt{v^0\mp\mathbf v\cdot n},
       \qquad c(v)=\tfrac12\sqrt{v^0+|\mathbf v|}.
$$
对每个 $Q=Q_{n,\pm}$，
$$
 \boxed{\quad
       \cos(t\sqrt{H_v})\,
           {\bf1}_{[0,r]}(\sqrt Q)\mathcal H
                  \subset
           {\bf1}_{[0,r+c_{n,\pm}(v)|t|]}(\sqrt Q)\mathcal H .
       \quad}                                                       \tag{1}
$$
交起来得
$$
      \cos(t\sqrt{H_v})\,\mathcal B_{r^2}
                  \subset\mathcal B_{(r+c(v)|t|)^2} .               \tag{2}
$$
特别 $v=e_0$ 时，$\sqrt P$ 的统一传播速度为 $1/2$。这不声称单独的复半波群具有相同支撑。

按 02 [单侧标架][cap]取 $u=t-x,w=t+x$，$x$ 沿 $n$，$a,b$ 为两光坐标的平移生成元，$4ab=k^2+M^2$。在 $b>0$ 的适配分解有
$$
          Q_{n,+}=b(Y^2+\Lambda^2),\qquad
                    Y=i\partial_k,\quad H=a+b .
$$
$\Lambda^2$ 是内部位置二阶矩。$b=0$ 处该荷为零。记 $\alpha_v=v^0-\mathbf v\cdot n$，$\beta_v=v^0+\mathbf v\cdot n$，$\gamma_v$ 为横向分量。若 $\alpha_v=0$，$H_v=\beta_v b$，结论直接成立。否则
$$
      H_v=\frac{\alpha_v}{4b}
                  \big((k-2b\gamma_v/\alpha_v)^2+M^2\big)
                           +b(\beta_v-\gamma_v^2/\alpha_v).
$$
末项非负，移 $k$ 的乘子只看 $b,Y$，不改 $\sqrt Q$ 的谱带。故由[热核 (1)][heat]中带横坐标的版本，$d,\tau>0$ 时，
$$
    \|{\bf1}_{\sqrt Q\ge r+d}e^{-\tau H_v}
                         {\bf1}_{\sqrt Q\le r}\|
                         \le \exp[-d^2/(\alpha_v\tau)] .
$$
原稿的光坐标对 $u$ 另除以二，此处直接对 $k^2+M^2$ 使用其热核。按[余弦式 (3)][wave]的象限估计，将 $\tau$ 变为 $1/(4z)$，再用 Gaussian 反演给余弦配对在 $|t|<2d/\sqrt{\alpha_v}$ 为零。送 $d$ 到门槛得 (1) 正侧。时间反射将空间动量反号，故也得另一侧。

## 一组共同光滑向量

令 $\mathscr B=\bigcup_{r>0}\mathcal B_{r^2}$。由 (1)–(2)，任一实偶 Schwartz 函数 $h$ 若 Fourier 支撑在 $[-a,a]$，则
$$
       h(\sqrt{H_v})\mathcal B_{r^2}
                    \subset\mathcal B_{(r+c(v)a)^2} .              \tag{3}
$$
各单独方向的半径亦可各付自己的 $c_{n,\pm}(v)a$。例如沿 $(1,n)$ 的物理平移频率加任意这种窗，$Q_{n,+}$ 的谱门槛完全不增。若 $\xi\in\mathscr B\cap\operatorname{Dom}H_v$，则由余弦在零处的二阶差和谱族从右连续，
$$
          \xi\in\mathcal B_{\lambda}
                 \quad\Longrightarrow\quad H_v\xi\in\mathcal B_{\lambda}.
                                                                    \tag{4}
$$
线性组合给全部平移生成元在共同能量光滑向量上的结论。

还可取包括 Lorentz 微分的共同稠密族。说明所用支撑变换。若 $G$ 为正时向连通 Lorentz 变换，
$$
     U(G)\mathcal B_\lambda
                \subset\mathcal B_{C(G)\lambda},\qquad
     C(G)=\max_{n}(G(1,n))^0 .
                                                                    \tag{5}
$$
先对正侧。将 $G(1,n)=a(1,n')$，有 $U(G)Q_{n,+}U(G)^*=a Q_{n',+}$。旋转和同轴推进已由定义及[仿射关系][cap]给出。剩下保持该零向量的零旋转在 $u=0$ 把 $w$ 加一份线性横坐标，横坐标不变，因而将楔与截锥的两份切口剖面加同一个仿射函数。按[08 剖面 (1)–(2)][profile]，模生成元之差不变；也可在模酉的相对乘积中直接消去公共剖面。这里先用纯几何搬运增广网，几何归一中 $u$ 的倍数不影响该消去。对负侧用时间反射。$a^{-1}$ 的上盖是 $C(G^{-1})=C(G)$，得 (5)。

由 (1) 的稠密性结论所在的[谱带稿](band.md)，对 $\xi\in\mathscr B$ 先用 $h(\epsilon\sqrt H)$ 磨光，$h(0)=1$，再用靠恒等元的 Lorentz 光滑紧支卷积。前者给各次平移域，后者保留这些域，因正能量锥上紧组 Lorentz 变换后的能量至多为固定倍物理能量。二者只需任意小的共同谱半径余量，所得向量 Poincaré 光滑且仍在 $\mathscr B$。由 (4)、(5) 的小元差商，每个有限阶群微分均不增大已得的谱半径。送两份磨光趋恒等得普通范数稠密。对每个 $m\ge0$，这些向量也在 $(1+H)^m$ 图中稠密，先固定 $h(\epsilon\sqrt H)$ 用其从底空间到图空间的有界性，再送 $\epsilon$ 到零。

这里的共同稠密族与 12 [单方向门槛 (1)–(2)][cut]不同。后者对单方向的任一门槛上下分别给 Lorentz 光滑核；上述推导没有给出 $\mathscr B\cap{\bf1}_{[0,l]}(Q)\mathcal H$ 在该整个低侧的稠密性。

[heat]: ../../20261211-ising-c4-02-entropy/heat.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[reverse]: ../../20261211-ising-c4-02-entropy/review/reverse.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[cut]: ../../20261212-ising-12-scale-flow/cone/cut.md
