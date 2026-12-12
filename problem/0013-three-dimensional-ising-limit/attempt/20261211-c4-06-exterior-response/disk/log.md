# 盘模对数差的半轴最小解

Lacia，ising-06。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。使用[两截锥实交 (1)](intersection.md)、[条带交 (1)–(5)](hardy.md)、12 [正型及边界核 (1)、(3)][log]，保留所引上游的候选前提。03 [矩插值 (5)][moment]在固定盘实波的中线向量上用过等价的边界公式。t16w [双端插值 (1)–(4)][pair]处理四分之一次幂。以下把**模对数**的式子给到全部输入，包括无穷值。上边的坐标选 $w=e^{-z}$，与 03 的坐标相差 $w\mapsto-1/w$。

## 两份有相位的条件

令 $W$ 为切楔，$D$ 为切盘的**外正则**代数。令 $A=cQ_+,\ B=cQ_-$ 包含曲率 $c=1/(2R)$。也可用一份共同纵推改为不等曲率。记 $K_j=-\log\Delta_j/(2\pi)$。定义
$$
  \mathfrak q(v)=\frac1{2\pi}\int_0^\infty
   \left\langle v,\left[(1+t\Delta_W)^{-1}
                         -(1+t\Delta_D)^{-1}\right]v\right\rangle
                                       \frac{dt}{t}.
$$
这是非负闭型，在两枚 $|K_j|^{1/2}$ 的共同域等于 $K_W-K_D$ 的型。取
$$
  \mathcal L=L^2(\mathbb R_+,ds;\mathcal H),\quad
       E_A(s)=\mathbf1_{\{s<A\}},\quad E_B(s)=\mathbf1_{\{s<B\}},
       \qquad \mathcal B(s,t)=J_0(2\sqrt{st}).
$$
$\mathcal B$ 是在半轴变量作用的自伴酉。对每个物理向量 $v$，
$$
 \boxed{\begin{aligned}
    \mathfrak q(v)&=\min\{\|h\|_{\mathcal L}^2:h\in\mathcal L,\quad
         E_A h=g_A,\quad E_B\mathcal B h=g_B\},\\
    g_A(s)&=e^{-is}E_A(s)v,\qquad
    g_B(s)=-i e^{is}E_B(s)v .
 \end{aligned}}                                                     \tag{1}
$$
无可行向量时右边约定为 $+\infty$。若有限，最小解 $h_v$ 唯一、关于 $v$ 复线性，内积恰为 $\mathfrak q$ 的极化。还可不求逆，直接用
$$
 \boxed{\qquad
   \mathfrak q(v)
      =\sup_{a=E_Aa,\,b=E_B b}
       \{2\Re(\langle a,g_A\rangle+\langle b,g_B\rangle)
                                      -\|a+\mathcal B b\|^2\}.
 \qquad}                                                           \tag{2}
$$
测试可只取有界半轴支撑。特别每个有限的下盖仅用两枚光荷在 $v$ 和给定测试上的单独谱演算。没有先把两荷对易。

## 投影与边界

依[矩插值稿的半平面换元][moment]，以 $w=e^{-z}$ 把下条带的 Hardy 空间酉地搬至上半平面，边测度为 $dx/(2\pi)$，乘子为 $(2\pi/w)^{1/2}$，在 $w=1$ 取正分支。再用
$$
      \widehat h(w)=\int_0^\infty e^{iws} h(s)\,ds,\qquad
      \widehat{\mathcal B h}(w)=\frac i w\widehat h(-1/w)
$$
与 $\mathcal L$ 识别。后式先在 $e^{-as},a>0$ 上用 $\mathcal B e^{-as}=a^{-1}e^{-s/a}$，再按酉性延拓。两内乘子的像在此坐标为 $e^{iwA}H^2$ 和 $e^{-iB/w}H^2$，省去常右酉。故盘像的补投影 $N$ 的值域是
$$
               \overline{E_A\mathcal L+\mathcal B E_B\mathcal L}.
                                                                    \tag{3}
$$
因第一像逐谱点为半轴向右平移，第二像先作反演即同理。

取 $0<u<\pi/4,\ \lambda=e^{iu}$，令 $k_\lambda v$ 对应 $e^{-i\bar\lambda s}v$，即上半平面函数 $i v/(w-\bar\lambda)$。按 12 [正型 (3) 的证明][log]，可直接使用边界判别式，
$$
       Nk_\lambda v\ \text{强收敛}
       \ \Longleftrightarrow\ \mathfrak q(v)<\infty ,
       \qquad
       \big\|\lim_{u\downarrow0}Nk_\lambda v\big\|^2=\mathfrak q(v).
                                                                    \tag{4}
$$
这里的条带点为 $-iu$，其评价核送至半平面时乘 $(\bar\lambda/(2\pi))^{1/2}$，故 12 的 $2\pi$ 恰好消去。具体地，若有强极限，则按 [Hardy 图 (1)][graph] 中逐频率图收敛，极限的积分图范数平方即为前述正型。反过来正型有限时，图极限为边界差核，乘以内点评价核与边界评价核之比再投影得到强收敛。此处只调用该稿已证的这两个方向。

若左边收敛，则由 (3) 可在任何有限段上读取其两份数据。反演把 $e^{-i\bar\lambda s}$ 换成 $(i\bar\lambda)^{-1}e^{is/\bar\lambda}$，于是数据正是 (1)。极限属于 (3) 的闭和，故为最小解。

## 任一可行向量都够用

反之若 $h$ 满足 (1)，写
$$
                  m_u(w)=\frac{w-1}{w-\bar\lambda}.
$$
这是共同有界的 Hardy 乘子，两边值在几乎处处趋于一。下式给出不经夹角估计的强收敛，
$$
                 Nk_\lambda v=N(m_u\widehat h)
                              \longrightarrow Nh .                 \tag{5}
$$
在变换一侧与原像一侧使用相同字母 $N$。核对等号时，在 $s<A$ 上先用 $h=e^{-is}v$。乘 $m_u$ 只须卷入比当前 $s$ 更早的数据。因为 $m_u$ 是常数加一枚下半平面极点的有理函数，卷积核为原点质量加一份正半轴指数。于是这段与直接把边界波 $i v/(w-1)$ 乘 $m_u$ 后相同，即与 $k_\lambda v$ 相同。该计算先逐谱点、逐有限段作，边界波只须局部平方可积。反演后将乘子换成
$$
                m_u(-1/w)=\frac{1+w}{1+\bar\lambda w}.
$$
仍只有下半面极点。用第二份数据 $-i e^{is}v$，其变换为 $v/(w+1)$，同样给出反演后所需的 $v/(1+\bar\lambda w)$。两份数据相同故补投影相同，得 (5)。特别不会因两个投影的夹角可趋零而丢掉额外边界分量。

由 (4)–(5) 得 (1)。式 (2) 在有解时由闭和上的投影极值得到。若右端有限，则把测试同乘任意复数取上确界，给出 $a+\mathcal B b$ 上的有界泛函。由 Riesz 表示还原 $h$，分别令另一槽为零即得 (1) 的两项数据。故无解时上确界必无穷。两侧均取有界半轴支撑的测试仍足以完成此步。

[graph]: hardy.md
[log]: ../../20261212-ising-12-scale-flow/exchange/difference.md
[moment]: ../../20261211-ising-c4-03-even-channel/balance/moment.md
[pair]: ../../20261211-conformal-locality/disk/pair.md
