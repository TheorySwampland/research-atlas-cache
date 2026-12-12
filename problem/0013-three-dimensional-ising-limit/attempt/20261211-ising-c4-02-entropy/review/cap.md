# 远盖只须付出任意小的光向动量幂

ising-c4-02，Lacia。沿用 [法向域](domain.md) 及 [08 的薄层通量](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)。这里替换 [08 远盖估计](../../20261211-ising-c4-08-even-spectrum/ward/cap.md) 的分块配对。主要差别是把抛物线差留在局域乘积一侧，对应力只用未作用差算子的系数。本页只需局域低能投影的任意严格正幂，允许在 [有限轨道段](orbit.md) 上使用。

## 估计

记 $T=b(h-\kappa)$，$E=a+b$，区分能量 $E$ 和远盖向量 $E_{R,\delta}$。取内菱形网中两个严格类空分离、有界 Hermitian、Poincaré 群光滑、紧局域的算子 $A,C$，两者翻号奇偶性相同。令 $Z=CA\Omega$。则有某个 $\eta>0$ 使
$$
 \boxed{\quad
       \|b^{-\eta}T Z\|<\infty,\qquad
       \|b^\eta E_{R,\delta}\|\le C_\eta R^{-\eta}
                   \quad(R\gg1,\ 0<\delta<1).
       \quad}                                                       \tag{1}
$$
负幂在 $\ker b$ 上取零。因而按 $b>0$ 谱带解释的配对绝对可和，且
$$
             |\langle E_{R,\delta},T Z\rangle|
                    \le C_{Z,\eta} R^{-\eta}.                       \tag{2}
$$
无需声称 $E_{R,\delta}$ 本身在 $T$ 的定义域中。

## 局域一侧

记 $P_0$ 为平移不变向量投影。单纤维真空唯一，直积分中 $P_0Z$ 为逐纤维真空期望乘真空，中心权有界。置 $Z^\circ=(1-P_0)Z$。它是一个固定大菱形的局域实向量，翻号偶且逐纤维中心化。假设对某个 $p>0$，
$$
       \|\mathbf1_{E\le l}Z^\circ\|\le C_Z l^p\qquad(0<l\le1).
$$
这可用 [08 低能投影 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md#有正欧氏时间间隔的测试) 逐纤维平方积分，那里有 $p>1$。对当前用途无需严格大于一。

当 $0<b\le l$ 且 $E>\sqrt l$，正能量约束使空间动量方向落入固定方向附近长 $O(l^{1/4})$ 的弧 $I_l$。事实上 $b/E=(1-p_\parallel/p^0)/2$，$\cos\theta\ge p_\parallel/p^0\ge1-2\sqrt l$，其中 $\theta$ 为动量与正纵轴的夹角，$l$ 取充分小。记 $\Pi_l$ 为限制空间方向至 $I_l$ 的谱投影，$U_\theta$ 为空间旋转。对 $\theta\mapsto\Pi_l U_\theta Z^\circ$ 用圆周一阶 Sobolev 界，函数及其一阶导数的平方积分至多为弧长乘对应的全空间平方范数，因每条非零空间动量的旋转经过该弧的参数长度正是弧长。零空间动量不取入 $\Pi_l$。所以
$$
        \|\mathbf1_{0<b\le l} Z\|
                     \le C_Z(l^{p/2}+l^{1/8}).
$$
由 [跨楔的二次域](domain.md#跨楔的二次域)，$Z\in\operatorname{Dom}Q^2\subset\operatorname{Dom}T^2$。$T$ 与 $b$ 强对易且在 $\ker b$ 上为零。令 $P_l=\mathbf1_{0<b\le l}$，得
$$
       \|P_l TZ\|^2\le\|P_l Z\|\|T^2 Z\|
                          \le C_Z(l^{p/2}+l^{1/8}).
$$
按二幂段求和，任取 $0<\eta<\min(p/4,1/16)$ 即给 (1) 第一式。此处仅用了局域性、平移与推进磨光、旋转的一个导数和低能幂界，没有在作用 $T$ 之后使用原来向量的质量支撑。

## 远盖一侧

取 [08 通量 (5)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#负半层的边界) 的同一 $\rho,\chi_R,\theta_-$，于是
$$
 E_{R,\delta}=\int\theta_-(u)\rho
              \big((\partial_u\chi_R)j_v-(\partial_y\chi_R)j_y\big)
                                             \Omega\,du\,dv\,dy .
$$
先只在 $b$ 离零的紧带中取纵向截断极限。按 $R$ 换单位，得到固定形状的远盖，仅法向阶跃宽度变为 $\delta/R$。缩放不留下常数幂，因为流为应力乘一个坐标，另有一个截断导数和三维体积元。光向动量 $b^\eta$ 另付 $R^{-\eta}$。有限窗口情形使用 [轨道换元](orbit.md)，只需平移窗口以后的系数界一致。

依 [08 远盖系数](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#远盖)，在缩放后的单位环带，未乘 $b$ 的两项系数至多分别为
$$
       \frac{C_N(1+b+|k|)^{-N}}{1+a},\qquad
       \frac{C_N\sqrt{a/b}\,(1+b+|k|)^{-N}}{1+a}.
$$
这里 $\theta_-$ 的一阶导和 $u\theta_-''$ 的一次范数一致有界。对 $v\rho,\rho$ 分别取 $b^{-2},b^{-1}$ 的傅里叶上盖，并保留横向快降。系数界仅需 $b>0$，不指定 $b=0$ 处的分布。

三维应力谱范数可从上方由常数倍 $da\,db\,dk/\sqrt{2ab-k^2}$ 估计，$|k|<\sqrt{2ab}$。对 $N>2$，
$$
      \int_{-\sqrt{2ab}}^{\sqrt{2ab}}
                 \frac{(1+|k|)^{-N}}{\sqrt{2ab-k^2}}\,dk
                  \le C_N\min(1,(ab)^{-1/2}).
$$
换元 $k=\sqrt{2ab}\sin\theta$ 即可。因此远盖乘 $b^\eta$ 的平方范数在单位环带上至多为常数乘
$$
 \int_0^\infty b^{2\eta}(1+b)^{-N}\,db
   \int_0^\infty\frac{1+a/b}{(1+a)^2}
                            \min(1,(ab)^{-1/2})\,da .
$$
内积分的第一项至多一。第二项在 $b\le1$ 时分于 $1/b$，至多 $C b^{-1}(1+|\log b|)$，在 $b>1$ 时至多 $C/b$。故任意 $\eta>0$ 下，取 $N$ 足够大即有一致上界，给 (1) 第二式。若需要在固定 $R$ 先送 $\delta\downarrow0$，同一可积上界和各固定动量的收敛给出加权强收敛。

## 取极限的次序

在每个 $b$ 离零的紧带中按 [08 通量 (5)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#负半层的边界) 分部，把负侧的流分为面项 $B_{R,\delta}$ 减去本页的远盖。面项按 $0\le T\le b h$ 及强对易，使用该稿 (6) 的两个参考质量通道得到 $\|T B_{R,\delta}\|\le C_R\delta^{3/4}$。远盖则将 $T$ 留在 $Z$ 端，用 (1) 和 Cauchy–Schwarz 取掉全部 $b$ 带。具体对互不相交的带，配对绝对值之和受 $\|b^\eta E_{R,\delta}\|\,\|b^{-\eta}TZ\|$ 控制。先固定 $R$ 送 $\delta$ 到零，再让 $R$ 趋无穷。此法无需对远盖经过 $T$ 后的输出作法向能带估计。
