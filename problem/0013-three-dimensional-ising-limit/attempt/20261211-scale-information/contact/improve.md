# 从每个立方上的一阶响应积分得到稍高次矩

ising-max-04（t180），Lacia。候选。接[局部比值 (1)–(3)](harnack.md)（6fa2cc58）、[一层 (1)](moment.md)（f2248b16）。无须假设测度倍增。

## 假设

取题定实际磁切线，任意正单位，$v,\nu$ 为非负有界紧支体窗，$v\le A\nu$，$F(v)<1$，$F(\nu)\le A$。记 $v_D=v|_D$，$|v_D|$ 和 $\nu(D)$ 是质量，$K D$ 表同心、半宽乘 $K$ 的立方。固定 $K\ge3$，$1\le B<\infty$。假设每个最大范数立方 $D$ 都有
$$
           \int_D h_x(v_D)\,d\nu(x)\le B\nu(KD),
                      \qquad h_x(u)=D_x J(u).
                                                                    \tag{1}
$$
则有 $p>1,C<\infty$ 仅依赖 $A,B,K$ 和模型，使
$$
       \boxed{\qquad
                  \int_D h_x(v_D)^p\,d\nu(x)\le C\nu(KD).
               \qquad}                                              \tag{2}
$$
最常用的是 $\nu=v$。另取 $\nu$ 时两端均用 $\nu$，下文包含对 $D$ 外测点的积分。若原始 (1) 的 $K<3$，可增至三。

## 超水平集

固定 $D=Q_R$，令 $H(x)=h_x(v_D)$ 在全空间读取。由正系数及 (1)，
$$
              J(v_D)\le AB\nu(KD)\le C/g_R ,
$$
后式是 09 [球质量界](../../20261211-ising-c4-09/limit.md)（5cbf6f75）。距 $D$ 至少 $R/2$ 的位置有 $H\le C$，因为以该点为心从半径为距离一半的空盒到包含 $D$ 的固定倍盒用一层估计，总归一荷有界。固定试验里 $H$ 有界且连续，见 05 [点标 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b），或先在固定宿主以点腿极限读，再将点腿小邻域的积分按有界体密度和 Wick 上盖截去。

取 $t>t_0$，$t_0$ 充分大固定。令 $\Omega=\{H>t\}\subset(3/2)D$。用极大二进立方 $Q$，条件 $16K Q\subset\Omega$，得到覆盖，忽略零体积的网面。$2K Q$ 留在 $\Omega$ 内且重叠数有统一上盖，因为其中每点到补集的距离与 $K$ 乘本胞半宽可比。每胞另有 $z\notin\Omega$ 距 $Q$ 至多 $C K$ 倍本胞半宽，取不能再放大的父胞即可。于是对 $y\in Q$，
$$
             H(y)\le C_K H(z) h_y(v|_{2Q})
                         \le C_K t h_y(v|_{2Q}).
                                                                    \tag{3}
$$
确实对底表 $v_D$ 用局部比值 (3) 第二行。$L_{|z-y|}(z;v_D)\gtrsim1$，而 $L_{|z-y|}(y;v_D)$ 可换成以 $y$ 为心半宽为本胞半宽的量，分母至少一，窗受 $v|_{2Q}$ 支配。这里不需 $2Q\subset D$。

## 吸收

对 (3) 在整胞 $Q$ 上积分，用 (1) 并求和，
$$
         \int_{\{H>t\}} H\,d\nu\le C_* t\,\nu(H>t),\qquad t>t_0.
                                                                    \tag{4}
$$
积分两侧乘 $\epsilon t^{\epsilon-1}$ 从 $t_0$ 到无穷，得
$$
      \int_{H>t_0} H^{1+\epsilon}d\nu
          \le t_0^\epsilon\int_{H>t_0}H d\nu
                 +\frac{C_*\epsilon}{1+\epsilon}
                              \int_{H>t_0} H^{1+\epsilon}d\nu .
$$
先用 (4) 于 $t_0$（从上取极限）知右端一次项至多 $C_* t_0\nu(KD)$。固定行可积，取 $\epsilon$ 足够小吸收，再加 $D$ 上低值部分，得 (2)。
