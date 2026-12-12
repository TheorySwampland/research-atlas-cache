# 远离指定集合的小分歧簇控制有号磁窗

固定临界三维最近邻零场自由格，$G$ 为二点，$g$ 为谱密度，$\chi_s=\sum_{|x|_\infty\le s}G(x)$，$q_s=G(se_1)$。用最大范数及[严格滑动界](upper.md)中的 $3/2<p_-<p_+<2$。取两份独立自旋，令 $Z=(\sigma-\tau)/2$，$Y=(\sigma+\tau)/2$。在分歧域 $\{Z\ne0\}$ 和一致域 $\{Y\ne0\}$ 内分别按双倍耦合作 FK 分簇，记分歧簇为 $C$。给定两种域和实键后，每个簇独立取公平符号。参见[分区稿](../box/sector.md)。由该稿 (2) 两种簇均几乎必然有限，故可先在有限自由图作分解再取极限。

给定非空站集 $F$，记 $d(x)=\operatorname{dist}(x,F)$，$\mathcal E$ 为全格逆能量。写
$$
 \begin{aligned}
   G^F(f)&=\inf_{\substack{b\text{ 有限支撑}\\
                        \operatorname{supp} b\subset F}}
                          \langle f-b,G(f-b)\rangle,\\
   \mathcal E(v)&=\int_{\mathbb T^3}|\widehat v(k)|^2/g(k)\,d_*k .
 \end{aligned}
$$
$G^F$ 是扣去 $F$ 上最佳线性预测后的方差。对有限 $F$ 即通常的 Schur 补。以下只需 $F$ 满足
$$
           \sum_{x\notin F}\frac{|v(x)|^2}{\chi_{d(x)}}
            \le H\mathcal E(v)\qquad(v|_F=0,\ v\text{ 有限支撑}).    \tag{1}
$$
有限个点、平行于格轴的直线、坐标面和坐标半空间的并均可，常数只依赖个数。

**定理。** 固定任意 $A\ge1$。取分歧簇中满足
$$
             C\cap F=\varnothing,\qquad
             \operatorname{dist}(C,F)\ge A\operatorname{diam}(C)    \tag{2}
$$
的部分，称这些簇合格。特别地，$F$ 外的单点簇全部合格。对任意有限支撑实权 $f$，写 $f(C)=\sum_{x\in C} f(x)$，则
$$
 \boxed{\qquad c_{A,H}\,G^F(f)\le E\!\sum_{C\ {\rm 合格}} f(C)^2
                      \le \tfrac12 G^F(f).\qquad}                  \tag{3}
$$
上界由分歧簇着色及合格簇不碰 $F$，对 $f-b$ 应用完整分解再取下确界。下界的关键是先以直径分带，再对**同一个有号窗**进行对偶估计。

## 逆能量和 Hardy 界

按[全尺度谱比较][scale]和滑动增长，
$$
 \mathcal E(v)\asymp
             \sum_{s=2^j,\ j\ge0}\frac1{\chi_s\,s^3}
                       \sum_x\sum_{|z|\le s}|v(x+z)-v(x)|^2 .      \tag{4}
$$
对频率 $k$，每带的平均差分乘子至多 $C\min(1,s^2|k|^2)$。$s\asymp1/|k|$ 处单带有正下界，小尺度求和用 $p_+<2$，大尺度用 $p_->0$。高频用 $s=1$ 处理。这个证明也给出只在 $m$ 个坐标上作差分且将 $s^3$ 换成 $s^m$ 时，右边仍由 $C\mathcal E(v)$ 上盖。

为证 (1)，先取 $F$ 为一个坐标仿射子格，余维 $m=1,2,3$。逐个固定切向坐标，在法向 $\mathbb Z^m$ 中令 $B_0=\{0\}$，$B_j=\{2^{j-1}\le |x|<2^j\}$ 于 $j\ge1$，记 $v_j$ 为该截线或截面上的 $B_j$ 均值。由 (4) 的法向版本，以下两项之和再对切向坐标求和由 $C\mathcal E(v)$ 上盖
$$
     \sum_{j\ge0}\frac1{\chi_{2^j}}\sum_{B_j}|v-v_j|^2,\qquad
     \sum_{j\ge0}\frac{2^{mj}}{\chi_{2^j}}|v_{j+1}-v_j|^2 .
$$
这只需对同壳和相邻壳点对取平均，使用半径 $2^{j+2}$ 的差分。$m\ge2$ 时权 $2^{mj}/\chi_{2^j}$ 按固定幂向上增长，将 $v_j$ 写成从 $j$ 到无穷的均值差和。$m=1$ 时该权按固定幂衰减，由 $v_0=0$ 写成从零到 $j$ 的差和。在两个方向上，将权的平方根移入求和以后都有一个可和几何核，上述第二项控制 $\sum_j 2^{mj}|v_j|^2/\chi_{2^j}$。这就给 (1)。半空间只需取其边界层。有限并用最近距离权至多是各项权之和。

另有对偶等式
$$
           G^F(f)=\sup_{\substack{v\ne0,\ v|_F=0\\v\text{ 有限支撑}}}
                            \frac{|\langle f,v\rangle|^2}{\mathcal E(v)} .
                                                                         \tag{5}
$$
若 $F$ 为全格取零。确实，有限支撑的完备化是 Fourier 侧 $L^2(1/g)$，逐点值连续，向量 $G(\cdot-x)$ 表示在 $x$ 处的取值。Hilbert 空间投影先给出允许所有有限能量 $v$ 的公式。将任一这样的 $v$ 乘以在半径 $R$ 盒内为一、在两倍盒外为零的固定伸缩光滑截断，能量算子范数一致有界，见[子列稿 §6 的乘子估计][energy]。在有限支撑稠密集上截断趋于恒等，故对全部 $v$ 强收敛，并保留 $F$ 上的零值。这证明 (5)，也处理无限 $F$。

## 按簇直径分带

令 $s_j=D^j$，$j\ge0$，$D$ 为充分大的固定二幂。第零带只取直径为零的簇，第一带取 $1\le\operatorname{diam}(C)\le D$，其余带取 $s_{j-1}<\operatorname{diam}(C)\le s_j$。令
$$
        K_j(x)=\Pr(0,x\text{ 同在第 }j\text{ 带某枚分歧簇中}),
                         \qquad m_j=\sum_x K_j(x).
$$
这些核非负、对称，支撑于 $|x|\le s_j$。有
$$
                    m_j\asymp\chi_{s_j}.                            \tag{6}
$$
上界由 $K_j\le G/2$。首带有正的一致下界由有限能量。为证大带，在 $s=s_j$ 取 $r=\lfloor\theta s\rfloor$，先固定小的 $\theta$，再使 $D$ 足够大。记 $X$ 为原点分歧簇在 $Q_r$ 内的质量，原点不属分歧域时取零。由赋号及 Wick，
$$
    E X=\chi_r/2,\qquad
    E X^3\le E[Z_0(\sum_{Q_r} Z_x)^3]\le C r^3\chi_r^2 .
$$
由[分区单臂上盖](../box/sector.md)，原点簇直径超过 $s$ 的概率至多 $C\sqrt{q_s}$。所以这部分对 $E X$ 的贡献至多 $C\chi_r(q_s/q_r)^{1/3}$，按 $\theta$ 可使之至多 $\chi_r/8$。直径至多 $s/D$ 的簇只贡献至多 $\chi_{s/D}/2$，按 $D$ 可使之也至多 $\chi_r/8$。这给 (6)。

写 $P_j=K_j/m_j$，它们是紧支的对称概率卷积，$P_0$ 为恒等卷积。对任意有限支撑的实 $f,w$，
$$
       \langle f,P_j w\rangle
               =m_j^{-1} E\sum_{C\ {\rm 第}\ j\ {\rm 带}} f(C)w(C).
                                                                         \tag{7}
$$

## 对偶窗的分解

给定有限支撑 $v$，$v|_F=0$。令 $\xi$ 为非减 Lipschitz 函数，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一，取
$$
              v_l(x)=v(x)
              [\xi(d(x)/2^{l-1})-\xi(d(x)/2^l)],\qquad l\ge0 .
$$
则 $\sum_l v_l=v$，每份支在距 $F$ 为 $\asymp 2^l$ 的范围，且
$$
       \sum_{l\ge0}\big[\mathcal E(v_l)+\chi_{2^l}^{-1}\|v_l\|_2^2\big]
                               \le C_H\mathcal E(v).                \tag{8}
$$
第二项直接用 (1)。对第一项用 (4) 的差分乘积公式。截断差的平方对 $l$ 求和在 $x\notin F$ 处至多 $C\min(1,|z|^2/d(x)^2)$，因为每个端点只落在有界个支撑内且短位移时局部 Lipschitz 常数为 $C/d(x)$。逐带乘 $1/\chi_s$ 求和的结果至多 $C/\chi_{d(x)}$，由 (1) 支付。另一项用截断的有限重叠性直接支付。

每份 $v_l$ 选最大的 $J\ge1$ 使 $s_J\le c_A 2^l$，无此项则 $J=0$。令 $P_{<j}=P_0\cdots P_{j-1}$，空积为恒等。写
$$
 v_l=\sum_{j=0}^{J} P_j w_{l,j},\qquad
 w_{l,j}=
 \begin{cases}
    P_{<j}(I-P_{j+1})v_l,&j<J,\\
    P_{<J}v_l,&j=J .
 \end{cases}
$$
这是从 $P_0=I$ 起的望远镜恒等式。$J>0$ 时卷积使支撑最多扩大 $2s_J$，$J=0$ 时不扩大。固定 $c_A$ 足够小，则任何碰到 $w_{l,j}$ 支撑的第 $j$ 带簇都合格。在 $j=0$ 这只需支撑避开 $F$。令 $w_j=\sum_l w_{l,j}$，对每个 $j$，各 $l$ 的支撑仍仅有固定重叠数。因此
$$
           v=\sum_j P_j w_j,\qquad
           \sum_j m_j^{-1}\|w_j\|_2^2\le C_{A,H}\mathcal E(v).       \tag{9}
$$
确实 $P_{<j}$ 在 $\ell^2$ 上收缩，且
$|1-\widehat P_{j+1}(k)|\le C\min(1,s_{j+1}^2|k|^2)$。
对 $j<J$ 的平方按 $1/\chi_{s_j}$ 求和，由 (4) 同样的乘子上盖，至多 $C_D\mathcal E(v_l)$。最后一项按 $s_J\asymp_{A,D}2^l$ 估计，连同 $J=0$ 的有限个 $l$ 一并由 (8) 支付。

现在对 (7) 求和，$w_j(C)$ 非零只可能在合格簇内。由 Cauchy 及 (9)，
$$
 \begin{aligned}
  |\langle f,v\rangle|^2
  &\le E\sum_{C\ {\rm 合格}} f(C)^2\ \cdot
          \sum_j m_j^{-2} E\sum_{C\ {\rm 第}\ j\ {\rm 带}} w_j(C)^2\\
  &\le E\sum_{C\ {\rm 合格}} f(C)^2\ \cdot
                                  C_{A,H}\mathcal E(v).
 \end{aligned}
$$
最后用 (5) 得 (3)。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
