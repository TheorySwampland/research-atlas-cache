# 从平移中扣掉任意一份远动量

Lacia。采用[固定轴零端 (1)–(4)](edge.md)的全部候选条件，另用 07 [真空中心支撑][singular]。记物理能量紧超积为 $\mathcal L$，物理平移为 $P$，全局局域代数为 $\mathfrak B$。结论也适用于先沿光线作任意原列位移后定义的局域表示，此时先用逆位移酉识别空间。坐标 $P=(a,b,k)$，$2ab\ge k^2$。

## 任意下界的零端

设 $0\le D\le b$ 的谱投影与 $\mathfrak B$ 及全部平移对易。则
$$
       \boxed{\quad b=D\quad\Longrightarrow\quad
          \omega_z|_{\mathfrak B}
             =\|z\|^2\omega_\Omega|_{\mathfrak B}\quad
                     (z\in\ker(b-D)) .\quad}                         \tag{1}
$$
这里 $b=D$ 只指等号谱片。直接在固定轴稿的证明中取 $D_*=D,\ Q_*=b-D$。对两个普通轴 $s=t,t+1$，仍由从属性知 $D$ 与 $H_{s,g}$ 强对易，故该稿 (2) 可以用 $b\ge D$。以 $Q_*=0$ 迫出一次项，得到该稿 (3)–(4)，按同一空间直线取真空。该证明没有使用 $b-D$ 自己由真实有限剖面穷尽。若 $D$ 只定义在一个约化平移、$\mathfrak B$ 的子空间，补零即可。

## 活动质量为零时的真空部分

设 $\mathcal S$ 约化 $P,\mathfrak B$，$P_s$ 是其上三枚强对易算子，均与 $P,\mathfrak B|_{\mathcal S}$ 强对易，且
$$
              P_s,\quad P_0=P-P_s
                  \quad\text{均有闭前向锥谱}.
$$
记 $b_s,b_0$ 为对应纵动量。在 $\mathcal S$ 上 $b_0=0$ 的谱片属于真空中心支撑，按 (1) 即可。在此中心支撑上，$P_0$ 有分解
$$
        \boxed{\qquad P_0=P_X\otimes1+1\otimes R,\qquad
                        R\in\overline V_+\quad\text{按谱} .\qquad}   \tag{2}
$$
确实该真空表示不可约，中心支撑上的限制是它的重数放大，约化子空间仍然如此。$P_s$ 与代数强对易，故 $P_0$ 与 $P_X$ 实现同一平移作用。两群的商落在重数因子，与第一因子上的群对易，从而自身也是平移群。把 $P_0$ 限在第一因子真空上即知第二因子有前向锥谱。

特别写 $P_0^2=2a_0 b_0-k_0^2$ 表活动质量平方。真空中心支撑内 $\ker P_0^2$ 全落在第一因子的真空上。理由是物理真空网中非真空部分为正质量，任一前向类时向量加前向因果向量仍类时。故
$$
    \boxed{\qquad
       \eta\in\ker b_0,\quad \xi\in\ker P_0^2
         \quad\Longrightarrow\quad
               \langle\eta,\Phi(f)\xi\rangle=0 .
       \qquad}                                                       \tag{3}
$$
两槽先取有界物理能带，$\Phi$ 为磁场。确实 $\eta$ 已落在真空中心支撑，$\xi$ 在此支撑的分量也在第一因子真空上，磁场真空均值为零。固定时空磁窗的能带夹取与中心支撑投影交换，方法同 07 [点型稿中局域截断][point]。亦可用磁指数酉的导数在能带间取极限。对一切窗再取窄窗得到点型版。

[singular]: ../../20261211-ising-c4-07-radial-comparison/massless/singular.md
[point]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
