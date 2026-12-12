# 平方根相位的共同谱前沿留在定宽带

Lacia，t16v。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际切线，取增广网，去掉真空。采用 02 [角表示与整延拓 (1)–(3)](../../../20261211-ising-c4-02-entropy/front/hankel.md)、t16y [全向谱带 (1)](../../../20261211-scale-rigidity/traceprobe/band.md)和[整乘子 (3)–(4)](../../../20261211-scale-rigidity/sphere/velocity.md)及各自前提，特别是没有非真空零质量部分。沿用 $u=t-x,\ v=t+x$ 的光轴规范。这里及同组各页的 $t$ 作大参数时独立于时空坐标。

## 两个投影方向

$E,\mathbf p,M$ 是物理能量、空间动量和质量。$P$ 的低谱是所有方向的二次光荷 $Q_n$ 的低谱交。置
$$
     A=2\sqrt P,\quad F=\sqrt{E-M},\quad G=\sqrt{E+M},
              \qquad L_t=e^{it F},\quad R_t=A-t.
$$
对每个固定的物理向量 $v$ 有
$$
 \boxed{\qquad
     \lim_{B\to\infty}\sup_{t\ge0}
              \|\mathbf1_{|R_t|>B} L_t v\|=0 .
       \qquad}                                                       \tag{1}
$$
以下还给出对单侧的精确投影上盖。这一步不把 $F$ 的半波当成有有限传播的算子。

用 02 的无旋转标架分解，质量 $M>0$ 允许任意重数，普通转角为 $m$，静止自旋为 $j$，物理波的角依赖为 $e^{i(j-m)\varphi}$。取
$$
       r=F>0,\quad a=\sqrt{2M},\quad
       l=|j-m|,\quad n=|j+m|,\quad
       H_v(r)=\sqrt{2r}\,v_{m,j}(M,M+r^2) .
$$
这里 $v_{m,j}$ 表去角因子的振幅。角测度按概率归一。把所有质量、重数和角行合为同一个 Hilbert 空间 $\mathcal I$，从物理空间到 $L^2(\mathbb R_+,dr;\mathcal I)$ 的变换 $v\mapsto H_v$ 酉。定义等距
$$
       (\mathcal T v)(r)=T(r) H_v(r),\qquad
       T_{m,j}(r)=\left(\frac{r-ia}{\sqrt{r^2+a^2}}\right)^n
                       \qquad(r>0),
$$
在负轴补零。对任意 $\ell\in\mathbb R$，
$$
   \boxed{\quad
        \|\mathbf1_{R_t\le\ell} L_t v\|^2\le
              2\int_{-\infty}^\ell
                      \|\widehat{\mathcal T v}(s)\|^2_{\mathcal I}\,ds .
        \quad}                                                       \tag{2}
$$
Fourier 变换用 $(2\pi)^{-1/2}e^{-isr}$。也可将 $(r-ia)^n$ 换成 $(r-ia)^{n-k}(r+ia)^k$，逐行 $0\le k\le n$。用下半面开方固定两个半轴的相位。t16y 在同期讨论中用单轴聚焦得到相关两岸相位。

## 外端的有限传播

由整乘子 (3)–(4) 后的余弦版，
$$
       B(t)=2\cos(tF)+2\cos(tG),\qquad
       B(t)\,\mathbf1_{A\le b}\mathcal H
                         \subset\mathbf1_{A\le b+|t|}\mathcal H .
                                                                    \tag{3}
$$
这里只用上盖。确实两项相加消去质量奇幂，负能锥上沿每个零方向的指数型系数为 $|t|$。$F,G$ 分别取某一个符号的余弦不在此论证内。

由于 $G>F>0$ 几乎处处，可将 $v$ 以任意精度逼近为有限和，每一项上 $F$ 与 $G$ 的谱分别留在两个不交的正紧区间。对一项取 Schwartz 核 $h$，$\int h(u)e^{iu r}du$ 在前一区间为一，在后一区间及两区间的负值为零。于是
$$
          L_t v=\int h(u)B(t+u)v\,du .
$$
先截 $|u|\le b$ 再把 $v$ 换成 $\mathbf1_{A\le b}v$，普通范数误差随 $b\to\infty$ 一致趋零，因 $\|B\|\le4$。余项在 (3) 下支于 $A\le t+2b$，给 (1) 的上侧。这里先对原 $v$ 分支，近似输入不必保有质量或能量支撑。

## 内端的单边 Fourier 支撑

若 $w=\mathbf1_{A\le b}w$，$b>0$，则固定 $M,m,j$ 后依 02 的角表示，
$$
      w_{m,j}(M,E)=(E-M)^{l/2}(E+M)^{n/2}\,B_{m,j}(E)
$$
其中 $B_{m,j}$ 为整函数，$B_{m,j}(M+z^2)$ 增长至多为常数乘多项式和 $e^{b|\Im z|}$ 的积。直接在 02 稿四个复点后的表达式取一枚良好的正光动量，解横动量的平方根，所得虚部至多为固定常数加该动量的两倍平方根乘 $|\Im z|$。多项式的有限个根已消。此处常数可以依赖质量及角行。

把正半轴上的 $\mathcal T w$ 延成下半平面的函数
$$
     \sqrt{2z}\ z^l(z-ia)^n B_{m,j}(M+z^2),
                              \qquad -\pi<\arg z<0 .
$$
两边界半轴上的模互为镜像。全实边 Fourier 支撑于 $s\le b$。例如取支在 $s>b$ 的紧支光滑测试，将积分移向下半面，指数余量压掉全部固定多项式。原点可先避开半径 $\epsilon$ 的半圆再送 $\epsilon\downarrow0$。按各行各质量积分，有一份全轴延拓 $W$ 满足
$$
       \mathbf1_{r>0}W=\mathcal T w,\quad
       \|W\|^2=2\|w\|^2,\quad
       \mathbf1_{s>b}\widehat W=0 .                                \tag{4}
$$
只需几乎每个质量上的支撑，对变动常数无一致要求。用 $W$ 测 $\mathcal T L_t v=e^{itr}\mathcal T v$，取 $b=t+\ell$，得 (2)。非正门槛由 $P$ 无零原子。由右边的平方可积性给 (1) 下侧。

**边界。** (2) 支配的是移位后的物理投影在整条半波上的范数，不给出不同方向的光荷相互对易。定宽紧性只对每个固定输入及其普通范数紧集。
