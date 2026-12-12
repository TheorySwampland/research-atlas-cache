# 随剂量积分的代价必让分盒损失逃向细端

采用 09 的[硬钉变分](../../20261211-ising-c4-09/polar/variation.md)、[分盒计费 (1)–(2)](../../20261211-ising-c4-09/cell.md)、[反复微替换 (1)](../../20261211-ising-c4-09/cascade.md)和[紧化选权 (1)–(3)](../../20261211-ising-c4-09/audit/compact.md)。损失比较只用[截断矩 (1)](../plane/deficit.md)的 $p=1$，可直接换成 09 [三次比较 (1)](../../20261211-ising-c4-09/polar/deficit.md)。本文的剂量积分源于本端平面支线提出的尝试。结论为候选反例，针对**额外的**对数剂量代价。09 的[原有联合紧化 (7)](../../20261211-ising-c4-09/polar/tail.md)没有加这一项。

## 一个定量不相容式

$X,Y$ 取二点双向可比的两枚实际切线的正倍数，例如 $Y=X(k\,\cdot)$。将固定有界域 $D$ 包在大立方内，用 $B$ 进制作等分，$B$ 为足够大的二次幂。记第 $j$ 层为 $\mathcal P_j$，胞宽 $r_j$，$g_j=\sqrt{K_X(r_j)}$。$g$ 为 $D$ 内非负光滑紧支体窗，$g_C=g\mathbf1_C$，$m=|g|=\int g$，$Q$ 是单腿归一的磁荷。写
$$
    R_j^Z(g)=\sum_{C\in\mathcal P_j}Q_Z(g_C),\qquad
    E_j(g)=m-R_j^Y(g)=\sum_{l\ge j}\big(R_{l+1}^Y-R_l^Y\big)(g).
$$
令 $e_C\ge0$ 满足 $\sup_{j\ge j_0}\sum_{C\in\mathcal P_j} e_C/g_j\le K<\infty$。对 $p>2$ 设
$$
   \mathcal Z_t(g)=
    \sum_{j\ge j_0}\sum_{C\in\mathcal P_j}
       \frac1{g_j}\int_0^{1/t}
           [g_j Q_X(sg_C)-e_C]_+^{p+1}\,\frac{ds}{s}.
                                                                    \tag{1}
$$
由分盒计费，上盖为 $C_p m/t$。只要 $t_n\downarrow0$，$\liminf_n |g_n|\ge m_0>0$ 且 $\sup_n\mathcal Z_{t_n}(g_n)<\infty$，便有
$$
 \boxed{\qquad
       \inf_{j\ge j_0}\liminf_{n\to\infty} E_j(g_n)
                \ \ge\ \frac{c}{\lambda^2}
                         \left(m_0-\frac K\lambda\right)>0 .
       \qquad}                                                       \tag{2}
$$
这里 $\lambda>\max(K/m_0,1/t_0)$ **固定**，$t_0,c>0$ 是小剂量比损失的常数。无须活跃点、逐点梯度下盖或接触变分。

确实，任意固定 $j,C$ 在 $\lambda\le s\le1/t_n$ 用单调性即得
$$
 [g_j Q_X(\lambda g_{n,C})-e_C]_+^{p+1}
       \le g_j\,\mathcal Z_{t_n}(g_n)/\log(1/(\lambda t_n)).
$$
故 $\limsup_n R_j^X(\lambda g_n)\le K$，每次只用了有限个胞。对每胞的 $\lambda g_{n,C}$ 用剂量比 $1/\lambda$ 的损失比较并求和，
$$
      E_j(g_n)\ \ge\ \frac{c}{\lambda^2}
           \big(|g_n|-\lambda^{-1}R_j^X(\lambda g_n)\big).
$$
先令 $n\to\infty$，再对 $j$ 取下确界，证 (2)。即使用每层不同的严格正系数乘 (1) 的各项，只要代价沿所用列有界，结论仍成立。若使用二进网格，先在 $B$ 进子列应用 (2)，再用 $E_j$ 非增。

## 压到同一张表的检验

不能只凭 $X$ 侧的单调性、代价导数和微替换补入 (1) 后的联合紧性。下面取 $X=Y$，将 09 目标中的 $B_X$ 暂换成 $1-\epsilon Q_X$。原探针的 $D_Y(g)=DQ_Y(g)[f]$ 保留，$f$ 是与 $D$ 相隔正距的非负光滑紧支概率窗。于是
$$
     F_{t,w}(g)
        =1-\epsilon Q_X(g/t)-D_Y(g)-\delta m-\mathcal Z_t(g)
              -\sum_{j\ge0}w_j(R_{j+1}^Y-R_j^Y)(g),
       \qquad 0\le w_j\le \delta/4,\quad w_j\uparrow w_\infty .
                                                                    \tag{3}
$$
取固定非零光滑非负 $g_*$，以及充分小 $b>0$，使
$$
               1-D_Y\big(g_*/\sqrt{1+b^2}\big)=d>0 .
$$
可用固定三标下盖取弱源，见 09 [积分势 (1)](../../20261211-ising-c4-09/deform/potential.md)或[逐点低阶比较](../plane/marked.md)。选 $\epsilon,\delta>0$ 足够小，使 $\epsilon |g_*|/b+(5\delta/4)|g_*|<d/2$。取 $e_C=g_j |g_{*,C}|/b$，故 $K=|g_*|/b$。则
$$
       M_t(w):=\sup_g F_{t,w}(g)\ \ge d/2
                    \qquad(t>0,\ \text{全部允许的 }w).            \tag{4}
$$

证明 (4)。取任一共同短距极限与固定微观模板，三次系数 $A>0$。用反复微替换将 $g_*$ 在两张表上同时换成 $g_n$，强度参数 $2A L=b^2$。对每个固定 $t>0$，除分离探针及质量、全盒磁荷外，可同时使
$$
       Q_X(s g_{n,C})\ \longrightarrow\
                 Q_X\left(\frac{s g_{*,C}}{\sqrt{1+b^2 s^2}}\right)
                         \quad(0\le s\le1/t,\ C\text{ 固定}),\qquad
       \mathcal Z_t(g_n)\longrightarrow0 .                          \tag{5}
$$
前一项按 09 [慢增权稿 (3) 前后](../../20261211-ising-c4-09/polar/tail.md)的固定胞取法，先作稠密剂量，再用质量 Lipschitz 性即可。其极限不超过 $e_C/g_j$。为核对后一项，对 $N$ 重替换用单步强度 $\eta=\sqrt{L/N}$，所有中间剂量 $s'$ 均不超过初始 $s$。每一步的固定层按磁荷传递，超出固定层的新增 (1) 被未截阈值的分盒计费尾支配。用该稿引自[分盒计费 (2)](../../20261211-ising-c4-09/cell.md)的三段计数，上盖 $C_p(s\eta)^p s |g_*|$，先对一次替换的半径送零，再送层数到无穷。对剂量积分可在固定 $N,t$ 下用 $C_p s|g_*|$ 支配每层尾之和，在 $s=0$ 也可积。故从最细层依次取极限，总附加量至多 $C_{p,t,g_*}N\eta^p=o(1)$。有限步复合后的光滑原窗乘中间剂量，利用质量上盖逐层支配及固定 $t$ 的一致脉冲极限即可得 (5)。最后一项权的损失至多 $\delta |g_*|/4$。因 $Q_X(g_n/t)$ 的极限至多 $|g_*|/b$，故 (4) 成立。

## 无法一致地取硬端

对任何近极值列，(3)–(4) 与 [09 的探针导数 (1)](../../20261211-ising-c4-09/polar/contact.md)给出 $m\ge m_0>0$、$m\le1/\delta+o(1)$、$\mathcal Z_t\le1$，常数与权及 $t$ 无关。事实上 $1-D_Y(g)\le C_f m$。由 (2)，任一固定权沿 $t\to0$ 的近极值列均无法满足联合紧化的分盒损失结论。

更具体地，令 $w^{(N)}_j=(\delta/4)\mathbf1_{j\ge N}$。对每份 $w$，$M_0(w)=\lim_{t\downarrow0}M_t(w)$ 存在，因 (3) 对 $t$ 非减且有界。固定 $t>0$ 先取 $N\to\infty$，用任意一枚固定光滑近极值作竞争者，$E_N\downarrow0$，所以
$$
 \lim_{N\to\infty} M_t(w^{(N)})=M_t(0).
$$
但对每个固定 $N$，在 $w^{(N)}$ 的近极值列上取 $t\downarrow0$，由 (2) 有
$$
        M_0(w^{(N)})\le M_0(0)-\frac{\delta c}{4\lambda^2}
                              (m_0-K/\lambda).
                                                                    \tag{6}
$$
因此不存在关于 $w$ 一致趋零的 $M_t(w)-M_0(w)$ 上盖。固定极限权的版本也由这里的同一族 $w^{(N)}$ 排除。若直接比较微替换的变分和 $t$ 导数，前者在 $s$ 处多一个 $s^2$，在积分小剂量端丢掉该因子无依据。

**范围**　(2) 对 09 的真实变分也适用。(3)–(6) 仅用来分辨方法，不能代替真实 $B_X$。若有希望由 (1) 和联合紧化推出 C，必须在某处真正利用两侧的梯度来自同一个探针，或改变所加代价。09 原版的固定 $t$ 紧化及未加 (1) 的联合紧化不受此例影响。
