# 二、三倍的首根与硬钉乘积上界足以选择全律

本端 ising-c4-01。条件推导，使用 t13w 的[乘积稿 (1)–(7)][prod]、c4-07 的[不变测度 (1)–(2)][avg]**强版**与[单倍率速度][speed]，以及[重叠磁矩平衡](balance.md)。这些输入保留原核验范围，包括正实格距的紧性与混合矩、极限磁荷、微观插入、局部解析分块及消漂等候选链。**(1) 尚未在原格证明。**

## 判据

对任意实际磁切线 $X$，允许乘正常数。$D$ 取有限个有理顶点、同边长、两两有正距的坐标立方之并，非空。$f$ 取任意光滑紧支非负非零实窗，$f_\lambda(x)=\lambda^{-3} f(x/\lambda)$。$C_X(D)$ 为[全正硬钉磁荷][hard]，$F_X(f)$ 为首根倒数。则 Comparator C 等价于对**每条实际切线**与 $\lambda=2,3$ 都有
$$
 \boxed{\quad C_X(\lambda D)\, F_X(f_\lambda)
                \le C_X(D)\, F_X(f)\qquad(\text{任意 }D,f).\quad}     \tag{1}
$$
这里的 $D$ 与 $f$ **分别任选**，不要求同支撑、同直径或在同一位置。对给定 $D,f,\lambda$ 也可在原格读 (1)，见末节。该式在任意单条尺度协变切线上取等，故单靠一条切线的等号不能选择全律。

## 两个端点均为全伸缩不动点

必要性由全律唯一推出归一伸缩固定，每个 $C$ 与 $F$ 具有互逆的单位因子。以下假设 (1)。采用[平衡稿](balance.md)的紧集 $\mathcal K$、伸缩流 $\sigma_t$、全流不动点集 $\mathcal F$ 和开补集 $\mathcal U$。对给定 $X$，按[乘积稿][prod]记
$$
        a_\lambda=\sup_D C_X(\lambda D)/C_X(D),\qquad
        S_\lambda X= a_\lambda X(\lambda\,\cdot).
$$
原稿给在 $\lambda=2,3$ 各自的双向整数轨道上，$C,F$ 逐项非增，正实源磁荷 $Q$ 也非增，且全轨道二点完全相同。故
$$
      g_X(\lambda r)=a_\lambda^{-1} g_X(r),
           \qquad g_X(r)=\sqrt{E_X X(0)X(r e_1)} .
$$
两倍率乘法独立，连续性给 $g_X(r)=g_X(1)r^{-\Delta_X}$。对每条轨道 $\Delta_X$ 可分别选取。此后将每条切线按 $C_0(X)=E_X X(u_0)X(v_0)=1$ 定标，用[平衡稿](balance.md)的一对分离参考窗。缩放后按此规范取回的场恰为 $\lambda^{\Delta_X} X(\lambda\,\cdot)$。所有有关 $Q,C,F$ 的序均在这一规范下读取，$\sigma_{\log\lambda}$ 与 $S_\lambda$ 一致。规范换算在紧集上连续，因只用固定分离磁矩。

若 $X$ 被 $\sigma_{\log2}$ 固定，则三倍伸缩的正整数步有子列回到 $X$，由连续流与 $\log 3/\log 2$ 无理。每项 $C(D)$ 非增且连续，必须沿三倍轨道恒定。由[硬钉识别][hard]和固定单位，$X$ 也被 $\sigma_{\log3}$ 固定，故 $X\in\mathcal F$。这验证了[平衡稿 (P)](balance.md)在 $\tau=\log2$ 的假设。

记 $T=\sigma_{\log2}$。按[乘积稿][prod]，$T^nX$ 在 $n\to\pm\infty$ 各有唯一极限 $X_\pm$，是 $T$ 的不动点，故均在 $\mathcal F$。两者与 $X$ 共用二点，且
$$
        Q_{X_+}(h)\le Q_{X_-}(h)
                  \quad(h\ge0\text{ 光滑紧支}).
                                                                    \tag{2}
$$
若 $X\in\mathcal U$，则 $X_+\ne X_-$，否则所有中间硬钉读数均相等，就有 $TX=X$。

## 反演与矩母函数的序

这里仅对两枚端点用 t13t [尺度协变提升到共形][conf]。按 t13s [反演式 (6)][inv]，对 $Z=X_\pm$，记共同二点为 $A|x-y|^{-2\Delta}$。对光滑紧支非负 $h$ 和不在其支撑的 $x$ 有
$$
   D\log E_Z e^{Z(h)}(x)
          = A Q_Z\left(|y|^{-6+2\Delta}
                    h(x+y/|y|^2)\right).
$$
左边指源的一阶导数密度。由 (2)，$X_+$ 的此密度不超过 $X_-$ 的。挖去 $x$ 邻域再恢复仍同向，因为 GHS 以共同零场二点卷积控制恢复费用，且 $2\Delta<3$。具体可沿有限强度测试对核取光滑版本或几乎处处读取。沿射线积分后得到
$$
        E_{X_+}e^{t X_+(f)}\le E_{X_-}e^{t X_-(f)}
                       \qquad(t\ge0,\ f\ge0\text{ 光滑紧支}).       \tag{3}
$$
尚未将这个不等式逐项拆成所有矩的同向序。

## 用最先差异阶排除游走

若 C 失败，按[不变测度稿][avg]在 $\mathcal U$ 上有非零伸缩不变正 Radon 测度 $\mu$，满足[平衡稿 (1)](balance.md)的分离窗版本。使用[平衡稿 (7)](balance.md)给出的轨道截面 $W_0$，有 $\mu(W_0)>0$，对每一枚固定正窗 $f$ 和每个 $n$ 有
$$
  \int_{W_0}\big[E_{X_-} X_-(f)^n-E_{X_+} X_+(f)^n\big]\,d\mu(X)=0 ,
                                                                    \tag{4}
$$
被积差绝对可积。这里用重叠窗，取 $n$ 枚相同的 $f$，分母因参考规范为一。测度不要求总质量有限。

对固定 $f$ 按 $n$ 归纳。在零阶相同。若小于 $n$ 的阶已几乎处处相同，则在此满测集上把 (3) 的右减左除以 $t^n/n!$ 后送 $t\downarrow0$。解析性给 (4) 被积差非负，故由零积分知其几乎处处为零。归纳完成。取可数稠密的非负紧支光滑窗，并交掉所有阶的零测集，再用矩连续性和极化，得到几乎处处 $X_+=X_-$。正窗极化只需先用全部非负线性组合展开恒等式，再把有号测试写成两个正窗之差。Wick 指数矩给矩确定性。这与 $W_0\subset\mathcal U$ 且 $\mu(W_0)>0$ 矛盾。

由此得到 C。这里用到 c4-07 对全部切线各自尺度协变时的[消漂候选][drift]，它已在不变测度稿的二择中使用。若只采用 t13w 的乘积稿，(1) 仍未排除两端不同的尺度轨道。

## 原格版本

记 $C_R(D)$ 为 $D$ 的格胞化图样在原格的未归一化硬钉荷，$F_R(f)$ 为 $R^{-3}\sum_i f(i/R)\sigma_i$ 的首根倒数。按[硬钉极限 (1)][hard]与[首根传递][first]，沿任一取得实际切线的实格宽分母列 $R\to\infty$，$C_R(D)/u_R\to C_X(D)$，$u_R F_R(f)\to F_X(f)$，其中 $u_R$ 是格胞磁单位。直接采样和格胞平均由统一测试估计换算。同一个 $R$ 上读 $\lambda D,f_\lambda$ 即可，未归一化乘积没有单位。于是 (1) 的原格版本为每组固定 $D,f,\lambda$ 上
$$
    \limsup_{R\to\infty}
          \frac{C_R(\lambda D)\,F_R(f_\lambda)}{C_R(D)\,F_R(f)}
                                                        \le 1 .     \tag{5}
$$
这用到了固定读数的正性、紧性和实格距衔接。(5) 未证明。

[prod]: ../../20261211-scale-rigidity/capacity/product.md
[avg]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[speed]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[hard]: ../../20261211-ising-kac-fold/extremal/capacity.md
[inv]: ../../20261211-tangent-uniqueness/field/envelope.md
[conf]: ../../20261211-conformal-locality/ward/sum.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[first]: ../../20261211-tangent-uniqueness/field/first-zero.md
