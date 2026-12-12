# 真实切线上的份额相位反测

ising-max-03，Lacia。用[强双副本 (1)](copy.md)、[第三份 (1)](third.md)（`1dd23d27`）、[纵位 (1)–(3)](reach.md)、[双奇稿](oddpair.md)（`6d221586`）所引 02 统一首项与余弦不动及全部候选前件。本页不假设线段缺陷存在。固定一枚实际切线 $X_*$，原列可以恒为该条，横中心取 $0,R_i$，$R_i\to\infty$。取任意 $1\ll N_i\ll R_i^2$。

## 问题的边界

即使要求两楔制备的代价低于预给的**任意慢**发散列 $L_i$，仍可有两正份额的归一波 $z\in\mathcal P_0$，使
$$
 \boxed{\begin{aligned}
        &Pz=0,\qquad (a+V/2)[z]\le p_0,\qquad
                          k_j z=iG_j z\quad(j=1,2),\\
        &\mathcal Z=e^{V/2}z,\qquad
             \cos(t\sqrt{2ba})\mathcal Z=\mathcal Z,\qquad
            \|\mathbf1_{\sqrt{V/b}\le r}\mathcal Z\|
                              \le C r/m(1/r)^2\quad(r\ge1).
 \end{aligned}}                                                      \tag{1}
$$
任给 $2\beta<p_0<3/2$，$m(u)=\sqrt{K_{X_*}(1/u)/u}$。$P$ 是有界两楔支撑。总纵推进有任意阶图，$z$ 翻号偶。这里是极限型和有限窗配对。可取连续统多枚两两正交的这样的 $z$。制备按普通范数误差趋零，可在两份未平移的原楔上分别作。这个结论**不包括**一枚固定迹应力真空腿在连续中心盒中的选取，也不要求在固定物理单位把各个 $z$ 认成同一输入的换单位轨道。

## 从强副本起步

以 $Z_*$ 表奇磁首项。令 $Q=\Lambda^2$，$v_s=e^{-s Q/2}Z_*$，$s>0$。有
$$
          \|M v_s\|^2=s^2\|\sqrt Q v_s\|^2,\qquad
        l(s)=s\|\sqrt Q v_s\|^2/\|v_s\|^2
                        =-s\partial_s\log\|v_s\|^2 .                \tag{2}
$$
例如用 $u_\epsilon=\mathbf1_{M\le\epsilon}\Phi/
\|\mathbf1_{M\le\epsilon}\Phi\|^2$，低质量统一首项的伴随给乘 Gaussian 后在任意固定长度多项式图趋于 $v_s$。$\|M^2 u_\epsilon\|\lesssim\epsilon^2/m(\epsilon)$。对 $u_\epsilon$ 及两项差 $w$ 用
$$
       \|M e^{-s Q/2}w\|^2
            =\Re\langle M^2w,e^{-sQ}w\rangle+
                              s^2\|\sqrt Q e^{-sQ/2}w\|^2 .
$$
给质量图收敛和 (2)。由 $\|v_s\|^2\lesssim s^{-\delta_+}$ 于 $s\le1$，$\delta_+=\beta-1/2$，任一 $\epsilon'>0$ 均有正开段使 $l(s)<\delta_++\epsilon'$，否则积分矛盾。

在强双副本取
$$
       \mathcal Z_0=F(b)c(\tau)\,Z_*\otimes Z_* ,
              \qquad z_0=e^{-V/2}\mathcal Z_0,\qquad \tau=b_2/b ,
$$
如双奇稿 (1) 的坐标。$F,c$ 取光滑非零紧支，使两份 $b_j$ 均在上述开段，$\tau$ 离零和一，最后归一 $z_0$。给定 $b_1,b_2$ 时振子商为 $1+l(b_1)+l(b_2)$，故可取小于 $p_0$。总推进只微分 $\log b$，保任意阶。两份奇方向的范数上盖及质心盘面积给 (1) 的增长。内部余弦不动可直接用 $u_\epsilon\otimes u_\epsilon$ 验证，两份质量平方作用后的范数为 $O(\epsilon^2/m(\epsilon)^2)$，在紧份额带趋零。对紧长度测试移余弦，有限传播后用低质量代表的局部收敛。加上常数质心由质心 Fourier 零频，和[内调和稿末段](twin.md)相同。

## 同时变化的相位

选光滑实 $0\le d\le1$，在零的邻域为零，在一的邻域为一。令
$$
         \tau_i=H_{d(y/R_i)}/b_i,\qquad
                 D_i(t)=\exp(i t n_i\tau_i) ,
$$
真空上 $\tau_i=0$。取 $n_i\to_\omega\infty$ 充分慢且 $n_i/R_i\to_\omega0$，具体选法在下段。$D_i(t)$ 与 $b_i,V_i,B_i$ 的群精确对易。对固定正紧 $b$ 带，$\Gamma_{a_i}(\tau_i)\lesssim R_i^{-2}$。故它及伴随保能量紧性并与极限 $a$ 的群对易。由共轭型的一次项用正性和极化，半阶图两槽的型差至多 $C_t(n_i/R_i+n_i^2/R_i^2)$ 乘图范数积。夹两份预解即得预解对易，且共同能量带的输入经相位后能量尾由半阶图控制。与 $k$ 的群对易由横移和 Lipschitz 界。任一有限横测量的同向荷与它精确对易。

在 $\mathcal S$ 的两份额正紧带，记超积相位为 $D(t)$。固定实数 $p$ 时，$[e^{ip\tau_i}]$ 在此处就是 $e^{ip\tau}$，用 $V_i$ 紧及 $d$ 的平台即可。固定紧 $p$ 段上矩阵元一致收敛，由 $\|\tau_i\|\le1$。对 $\mathcal S$ 可数稠密向量表取对角列，使前 $n_i$ 枚对应矩阵元在 $|p|\le n_i^2$ 的偏差至多 $1/n_i$。可以再减慢。因 $d\tau$ 绝对连续，Riemann–Lebesgue 给出
$$
            \boxed{\qquad D(t)\mathcal S\perp D(s)\mathcal S
                                         \quad(t\ne s) \qquad}      \tag{3}
$$
于上述带内。取参数 $p=(t-s)n_i$ 即可，不需要对不可数表分别取对角列。其它份额带本来由谱正交分开。

还可同时使 $D(t)z_0$ 的两侧制备代价不超过 $\min(L_i,N_i)$。具体对每个整数 $n$，在 $|p|\le n^2$ 上取网距 $1/n$ 的有限表。强副本中每个 $e^{ip\tau}z_0$ 均在两楔支撑，分别选制备普通误差小于 $1/n$ 的有界代表。有限表代价上界记作 $C_n$。因固定频率时 $[e^{ip\tau_i}]z_0=e^{ip\tau}z_0$，可在超滤大集上要求每枚代表与对应原列波差小于 $2/n$，且 $C_n\le\min(L_i,N_i)$。与上面的矩阵元条件一起选 $n_i$，对每个固定 $t$ 用最近的网点。纵位稿 (1)–(2) 因而给 $D(t)z_0\in\mathcal P_0$。同样可对可数稠密表安排此条件，使 $D(t)$ 将所需整个强副本带送进粗零空间。在该空间由两时轨道，$D(t)$ 交织 $G_j,k_j$，故两质心方程仍在。总推进各阶图在极限由对易保留。

## 支撑消失

取 $t\ne0$，$z=D(t)z_0$。有限窗上 $\mathcal Z=D(t)\mathcal Z_0$，余弦和增长由对易保留。对 $\mathcal T\ominus\mathcal S$ 的有限窗向量用第三份稿 (1) 及其末段，因 $1+2\delta_+<3/2$ 得 $Pz=\Pi_\mathcal S z$。再用 (3) 得 $Pz=0$。各个 $t\ne0$ 之间也正交。若要求 $B_i$ 原列各阶范数上盖，可对 $z_0$ 用逐步放开的连续谱截断选代表，按每个固定阶先收敛再对角化，相位与 $B_i$ 对易。普通范数等价的改变不影响制备结论。

此反测用的是真实模型切线的乘积强腿和同向位置群，代价可以比双团提取中的多项式任意缓慢。因而只改进制备范数的发散速度，并保留以上极限数据，不足以识别有界支撑。固定迹应力输入还限制了不同尺度、相邻中心和份额相位间的共同关系。
