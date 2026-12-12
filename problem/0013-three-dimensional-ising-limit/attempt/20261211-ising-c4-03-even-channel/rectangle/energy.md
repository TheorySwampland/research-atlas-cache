# 反向长度上的共同调和指数和真实横位置零点

ising-max-03，Lacia。2026-12-12 UTC。沿用[横迹 (1)–(3)](trace.md)，加 t16w [反向预算 (1)–(3)][nest]（Git blob `d6549d94994b`），02 [二次型 (1)–(4)][velocity]及各自候选输入。$T$ 是频率 $\eta=0$ 的迹乘 $\sqrt{2\pi}$，以下 $\gamma$ 则取横位置 $x=0$。两者使用同一 $a$ 标架，作用不同。

## 径向能量

固定 $L$。在 $\sqrt{Q_+}\le L$ 上以 $\mathcal S_{L,s}$ 为 $\{R\le s\}$ 定义反向长度 $R$，即反向预算稿交换两轴后相应的算子。$R$ 在此空间无零原子。令
$$
      \mathcal C=\operatorname{ran}p^a_{L,1},\qquad
      z_s=s^d W_{\log s}z\quad (z\in\mathcal C).
$$
则对 $0<t\le s$，$\mathbf1_{R\le t}z_s=z_t$，$\|z_s\|^2=s^{2d}\|z\|^2$，直接由方向系数的相容性及[横迹稿 (1)](trace.md)。$z_\bullet$ 表这族向量，光滑紧窗乘上后在任意足够大的上端读取。

存在 $\mathcal C$ 上正收缩 $V$，对任意实光滑紧窗 $f$，允许在零点附近为常数，有
$$
 \boxed{\begin{aligned}
     u=f(R)z_\bullet:\qquad
     \|u\|^2&=\|z\|^2\int_0^\infty |f(s)|^2\,d s^{2d},\\
     \|2\sqrt b\,u\|^2&=\langle z,Vz\rangle
                               \int_0^\infty |f'(s)|^2\,d s^{2d}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $d s^{2d}$ 表示 $2d s^{2d-1}ds$。本页只需在零点常值的窗，以下先按此类证明。

确实 $2\sqrt b$ 的余弦对 $R$ 有传播速度一。按二次型稿证明，$4b$ 对 $R$ 的二次项 $V_*$ 与 $R$ 强对易，$0\le V_*\le1$。由于 $W_t^*(4b)W_t=e^{-2t}4b,\ W_t^*RW_t=e^t R$，$V_*$ 与 $W_t$ 强对易。于是 $V$ 取它在 $\mathcal C$ 上的压缩即有
$$
          \langle z_s,V_* z_s\rangle=s^{2d}\langle z,Vz\rangle .
$$
余弦对整列 $\ell_j$ 均为恒等，所以对任意 $v\in\mathcal S_{L,t}$，$t+|h|<s$，有
$\langle z_s,(1-\cos(2h\sqrt b))v\rangle=0$。以 $2(1-\cos(2h\sqrt b))/h^2$ 及 $v=f(R)^2z_s$ 作[内带双交换子](../jet/form.md#内带能量)。上端留余量，零点无需退让，因 $R\ge0$，窗在零点左侧补成光滑紧支。双交换子的半倍趋 $f'(R)^2 V_*$，得到第二行。一般光滑窗令其在 $[0,\epsilon]$ 常值并在 $[0,2\epsilon]$ 一致保持一次导数上盖，(1) 用于两窗差，闭性即得。

## 一个与纵宽无关的严格下界

对任意在 $[0,1]$ 上的非零实光滑 $f$，$f(1)=0$，以及任意非零 $z\in\mathcal C$，
$$
   \boxed{\qquad
       \frac{\langle z,Vz\rangle}{\|z\|^2}>
          \frac{\pi^2}{4}\,
           \frac{\int_0^1 |f|^2d s^{2d}}{\int_0^1 |f'|^2d s^{2d}} .
      \qquad}                                                       \tag{2}
$$
特别取 $f=1-s^2$ 得 $\pi^2/(8 d(d+2))$。这里的严格性逐向量，不自动给出统一正余量。

取 $f$ 在一以外为零，由光滑逼近及 (1) 在能量图成立。$u^\vee(x)$ 是 $\mathcal K_a$ 值一次 Sobolev 函数，支在 $[-1,1]$，且
$$
    \|2\sqrt b\,u\|^2
         =\|\partial_x u^\vee\|^2+\|(M/\sqrt a) u^\vee\|^2 .
$$
因为真实 $Q_-=x^2+a\Lambda_-^2$，$R\le1$ 充分。用区间 Dirichlet 下界 $\pi^2/4$，正质量使第二项严格正。即得 (2)。

## 真实横位置零点

取实光滑窗 $f=1$ 于 $[0,1]$，支在 $[0,2]$，令
$$
        u_H=f(R/H)z_\bullet,\qquad h_H=\gamma u_H=u_H^\vee(0)
                      \quad(H>0),\qquad m_*=M/\sqrt a .
$$
有
$$
  \boxed{\begin{aligned}
    \|h_H\|&\le C H^\delta\|z\|,\qquad
        \|m_*^{1/2} h_H\|\le C H^{d-1}\|z\|,\\
    \|\mathbf1_{\sqrt a\Lambda_-\le s}h_H\|&\ge c s^\delta\|z\|
                                       &&(0<s\le c_0 H),\\
    \|{\rm proj}_{\mathcal S_{L,s}}T^* h_H-z_s\|
                       &\le C s H^{d-1}\|z\|
                                       &&(0<s\le H).
  \end{aligned}}                                                    \tag{3}
$$
最后一行 $T^*$ 指 $|x|\le s$ 上的常数延拓，已经投到真交后也可用 $T|_{\mathcal S_{L,s}}$ 的伴随。本式在每个固定 $s$ 以算子范数趋精确，因为 $d<1$。没有断言 $h_H$ 在全空间一致有界。

事实上 (1) 给 $\|u_H\|\le C H^d\|z\|,\ \|2\sqrt b\,u_H\|\le C H^{d-1}\|z\|$。一维迹的平方由普通范数和导数范数之积上盖，得首项。对 $m_*$ 再用谱分解逐质量作同样估计并用 Cauchy，得次项。在 $|x|\le s$ 上，
$$
       \|u_H^\vee-h_H\|_{L^2([-s,s];\mathcal K_a)}
                   \le C s\|\partial_x u_H^\vee\|
                   \le C s H^{d-1}\|z\| .
$$
$u_H$ 到 $\mathcal S_{L,s}$ 的投影恰为 $z_s$，于是得末行。该投影只读 $|x|\le s,\ \sqrt a\Lambda_-\le s$，故
$$
    s^d\|z\|\le \sqrt{2s}\|\mathbf1_{\sqrt a\Lambda_-\le s}h_H\|
                                    + CsH^{d-1}\|z\|.
$$
取充分小的 $c_0$ 即得第二行。

这给出一个真实内部短带读数，但它在 $\mathcal K_a$ 上，仍有 $a$ 积分，且支撑从 $R$ 换到 $\Lambda_-$ 只用包含。尚未把 (3) 变成对 $\{\Lambda_-\le1\}$ 全体内部向量的磁系数上盖。

[nest]: ../../20261211-conformal-locality/horizon/nest.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
