# 特殊共形变换在真平面上的半侧项与无量纲损失

## 1　同一个面读数，任何短端

取题定实际归一磁切线集 $K$，$\sigma_t$ 把长度放大 $e^t$，$F$ 为固定集。采用[端点选择 (1)–(4)](selection.md)、[应力迹判据][tr]、[平面分隔与强预测 (2)][patch]以及[多层迹谱](current.md)第 4 节的候选前提。以下均为纸面候选。**不选固定短端，不假定 $h<2$，不使用体积相对密度。**

取平面 $\Pi=\{(x,0):x\in\mathbb R^2\}$ 上全部磁迹资料。令 $X\in K$，$z=(x,t)$，$t>0$。写
$$
 B_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle_X=r^{-6}b(\sigma_{\log r}X),
 \qquad U_X(x,t)=E_X[\Theta(x,t)\mid\Pi].
$$
$\Theta$ 是中心化的守恒应力迹。先用半径 $t/8$ 的球面代表再向平面投影即可，$|U_X|\le Ct^{-3}$。选用权 $t$ 的几何理由是法向特殊共形速度场
$$
       v(z)=t z-\tfrac12 |z|^2 e_3,\qquad
         \tfrac12(\partial_i v_j+\partial_j v_i)=t\,\delta_{ij}.
$$
它在平面上给出二次法向位移。以下测量上半空间迹项的条件期望。若直接把速度乘水平窗，还会有窗的导数项，故不将这个读数误称为整张曲面移动的分数。

任给实 $f\in C_c^\infty(\mathbb R^2)$ 非零，$f_R(x)=R^{-1} f(x/R)$，保留 $L^2$ 范数。对高度区间 $I\subset[\epsilon,\infty)$ 定义
$$
      M_X(I;f)=\int_I t\,dt\int f(x) U_X(x,t)\,d^2x,\qquad
      W_X^\epsilon(f)= E_X M_X([\epsilon,\infty);f)^2 .
$$
积分可在 $L^2$ 做。对每个离零的局部区间，下面的分离二点式即给均方连续。无穷端用确定性 $t^{-3}$ 上盖。令 $W_X(f)=\lim_{\epsilon\downarrow0}W_X^\epsilon(f)$。结论为

* $W_X(f)<\infty$ 恰好当 $X$ 有固定短端，包含固定点自身。此时 $M_X((0,\infty);f)$ 有强二次意义。$W_X(f)$ 对伸缩**严格递增**，除非 $X$ 固定。由真实场的换尺，对任意 $R>0$，
$$
       W_{\sigma_{\log R}X}(f)= W_X(f_R),\qquad
       \boxed{\quad
       \lim_{R\to\infty} W_X(f_R)
             =\frac{\pi}{12}\,\|f\|_2^2
                     \int_{\mathbb R} b(\sigma_u X)\,du .
        \quad}                                                       \tag{1}
$$
  此极限允许为无穷。短端有限时，$\lim_{R\downarrow0} W_X(f_R)=0$。任何两个测试的双线性版本由极化得到，有限区间的正增量是严格正定的型，**不限窗的符号**。
* 在全体 $K$ 上，取 $v>0$ 时以下差分有限、连续，非固定时严格正，
$$
   \boxed{\quad
       \mathcal J_X(v;f)
        =\lim_{\epsilon\downarrow0}
               [W_X^\epsilon(f_{e^v})-W_X^\epsilon(f)]
        =\int_0^v j_f(\sigma_u X)\,du .
          \quad}                                                     \tag{2}
$$
  $j_f$ 是 $K$ 上的连续非负函数，零集恰为 $F$。两项的截断在**同一物理高度**。对于一切实 $a<c$，
$$
   \left|\int_a^c j_f(\sigma_u X)\,du
       -\frac{\pi}{12}\|f\|_2^2\int_a^c b(\sigma_u X)\,du\right|
                  \le C_f .                                        \tag{3}
$$
  这里没有工程量纲的漏项。即使 $W_X(f)$ 无穷，(2) 仍是同一真平面上两次测量的极限差。反过来，不能把 (2) 当成紧集上一份有界函数的差分。

[白噪声稿](irroundwhite.md)证明了 (1) 中真正到达固定点时，全部非零损失如何留在与极限磁场独立的平面读数中。那一步才需要超过一次的贴壁臂。

## 2　反射把预测平方变成分离二点

平面分隔和反射给
$$
      E_X[U_X(x,t)U_X(y,s)]
           =B_X\big(\sqrt{|x-y|^2+(s+t)^2}\big).                    \tag{4}
$$
先取两侧相互分离的小球代表，给定平面后条件独立，再用反射把下侧的预测认成上侧的。应力迹在反射下为偶。特别两高度端都向同一面作预测，根本没有同侧的碰撞收缩。$B_X(r)\le C r^{-6}$，$b$ 在 $K$ 上连续，零集恰为 $F$。由反射正性有正测度 $\mu_X$ 满足
$$
            B_X(r)=\int_0^\infty e^{-m r}\,d\mu_X(m),
                   \qquad \mu_X([0,M])\le C M^6.
$$
这里只需轴向 Laplace 表示。也可直接用[多层迹谱](current.md)第 4 节的 $r B_X(r)$ 正谱表示乘以 $1/r$。测度上盖由 $r=1/M$，故零无原子。

令 $\omega=\sqrt{|p|^2+m^2}$，二维 Fourier 变换用 $e^{-ip\cdot x}$。$d>0$ 时
$$
       \int e^{-ip\cdot x}e^{-m\sqrt{|x|^2+d^2}}\,d^2 x
                 =2\pi m(1+d\omega)e^{-d\omega}/\omega^3.
$$
确实 $e^{-mr}/r$ 的三维变换由球坐标给 $4\pi/(m^2+|k|^2)$，只反变换垂直频率后对 $m$ 取负导数。对 $d=t+s$ 的核乘 $ts$ 并积分两高度，得到 $W_X^\epsilon$ 的非负乘子，且在每个 $m>0$ 严格随 $|p|$ 递减。令 $\epsilon\to0$，因 $\int_0^d t(d-t)dt=d^3/6$，得到
$$
       W_X(f_R)=
        \int |\widehat f(p)|^2\frac{d^2p}{(2\pi)^2}
             \int_0^\infty \frac{10\pi m}{(m^2+|p|^2/R^2)^{7/2}}\,
                                                        d\mu_X(m). \tag{5}
$$
固定正截断先对紧高度段作 Fourier 计算，过大高度用 $L^2$ 收敛或非负谱积分。靠近零时对两个高度联合单调，故 (5) 也适用于发散。若右侧有限，则删去两高度至少有一条小于 $\epsilon$ 的项趋零，特别小高度带的二次矩趋零，得强收敛。

$m\le1$ 段对固定 $R$ 有限，因为对 $p$ 积分后可用 $C_f R^2 m^{-4}$ 上盖。大 $m$ 段有限恰为 $\int_1^\infty m^{-6}d\mu_X<\infty$，下界可限于 $\widehat f$ 有非零质量的小有界频带。这等价于
$$
      \int_0^1 r^5 B_X(r)dr
             =\int_{-\infty}^0 b(\sigma_u X)du<\infty .
$$
若此式成立，紧动力系统上的一致连续性使 $b(\sigma_u X)\to0$ 于短端，故到 $F$ 的距离趋零，由[选择稿第 1 节](selection.md)的短段直径性质收敛到一枚固定点。反之由该稿 (2)–(3) 的幂或边际可积结论。长端同理，另有超幂可能。$R\to\infty$ 时 (5) 单调趋向乘子 $10\pi\int m^{-6}d\mu_X$，再用 $\int_0^\infty r^5e^{-mr}dr=120m^{-6}$ 得 (1)。有限时向短端的极限由支配收敛。

## 3　无穷分支上仍有严格差分

由上面的 Fourier 公式，在固定 $m>0$，把两种水平频率的乘子先相减，对所有 $s,t$ 都非负。故 (2) 的截断差有单调极限，为 (5) 中先在积分内作差。求得其每单位对数长度的密度
$$
    j_f(X)=70\pi\int |\widehat f(p)|^2\frac{d^2p}{(2\pi)^2}
        \int_0^\infty \frac{m |p|^2}{(m^2+|p|^2)^{9/2}}d\mu_X(m).
                                                                    \tag{6}
$$
由 $\mu_X([0,M])\le CM^6$ 在 $m\asymp |p|$ 两侧按二幂积分，内积分有共同上盖，且非固定时对每个 $p\ne0$ 严格正。换尺 $\mu_{\sigma_{\log R}X}$ 是 $R^6\mu_X$ 按 $m\mapsto Rm$ 推前。故 (2) 成立。$\mu_X$ 的局部弱连续性由测度增长上盖、Laplace 变换的逐点连续和唯一性；(6) 在 $p\ne0$ 时两端一致可删，再用 $|\widehat f|^2$ 支配，得到连续性。尤其 $W_X(f)=\int_{-\infty}^0 j_f(\sigma_u X)du$ 按扩展实数成立。对发散分支，可在 (5) 中只积分两个尺度乘子的正差，再让较小尺度下降到零证明。

为量化端点误差，作实空间计算。记
$$
 \begin{split}
      G_f(z)&=\int f(x) f(x+z)d^2x,\\
      K_f(r)&=\int_{\substack{u,w>0\\u+w<1}}uw
                \int_{\mathbb S^1}
                 G_f\big(r\sqrt{1-(u+w)^2}\,\theta\big)
                         d\theta\,du\,dw .
 \end{split}
$$
$d\theta$ 为总长 $2\pi$ 的弧长。对 (4) 的水平差作极坐标，$r=\sqrt{|x-y|^2+(t+s)^2}$，$u=t/r,w=s/r$，得 (2) 等价于
$$
       \mathcal J_X(v;f)
           =\int_0^\infty b(\sigma_{\log r}X)
                  [K_f(re^{-v})-K_f(r)]\,\frac{dr}r .
$$
确实保留截断只加 $u,w\ge\epsilon/r$。在 $r\downarrow0$ 两项之差为 $O_f(r^2)$，在 $r\to\infty$ 二项分别为 $O_{f,v}(r^{-2})$，后者因 $G_f$ 紧支强迫 $1-u-w\lesssim_v r^{-2}$。故能传极限。$\int uw\,du\,dw=1/24$，于是
$$
     K_f(r)=\tfrac{\pi}{12}\|f\|_2^2\,\mathbf1_{r<1}
                       +O_f(\min(r^2,r^{-2})).
$$
两次平移同一个可积误差，得 (3)。在伸缩不变正测度上若 $\int b<\infty$，还可由 $-r K_f'(r)$ 的相同可积上盖、Fubini 及平移不变性，得 $\int j_f=\frac{\pi}{12}\|f\|_2^2\int b$。

物理区别在于，一枚轨道的累计现在正好是一个真平面读数的方差。若两个固定端不同，或两端是同一个固定点，(1) 都不会自动给端点差公式。长距端对小于面窗的全部尺度仍有记忆。

[tr]: ../../20261211-conformal-locality/stress/trace.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
