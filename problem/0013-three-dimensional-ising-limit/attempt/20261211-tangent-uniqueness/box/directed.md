# 单向倾斜任意两张格会把第一层的整个磁场传给第二层

令 $R=Nr,\ S=Ns$ 为正整数，$r,s\ge1$ 任意，$N\to\infty$。两个原格场采用物理格胞密度
$$
        X_P=\sigma/g_S,\qquad X_Q=\tau/g_R,\qquad
        k=\lambda\,\frac{g_s g_r}{N^3 g_S g_R}\in[c_0,C_0].
$$
取固定有界开立方 $D$，先抽原全格零场 $\sigma$，再按
$$
      \pi(d\tau\mid\sigma)=
           \frac{\exp(\lambda\int_D X_P X_Q)}
                {\mathbb E_Q\exp(\lambda\int_D X_P X_Q)}\,Q(d\tau)   \tag{1}
$$
抽第二层。这里 $P,Q$ 为原零场边际。第一层保持精确原边际，第二层一般已被改变。采用[混合长度屏蔽](cross.md)及[任意图样的奇投影](../higher/signed.md)。

**结论。** 存在 $c_{s,r,k}$ 和 $\epsilon>0$，$0<c_*\le c_{s,r,k}\le C_*$，对每个实 $f\in C_c^\infty(D)$ 有
$$
     \left\|\frac{g_R g_s}{g_r g_S}X_Q(f)
                       -c_{s,r,k}X_P(f)\right\|_{L^2(\pi)}
                  \le C_f N^{-\epsilon}.                           \tag{2}
$$
常数对两格宽之比及 $k$ 的所给区间一致。若分别按同一非负非零紧内窗的实际标准差归一，(2) 就给两份读数在此耦合下的均方接近。它识别了一次行归一造成的宏观律，没有把行归一后的第二层当成原 $Q$。

## 在相接格块上做局部预测

改用边长 $1/N$ 为物理单位。两格宽为 $1/s,1/r$，每个单位立方 $B_i=i+[0,1)^3$ 内的交叉配分指数是
$$
                       k\int_{B_i}\frac{\sigma}{g_s}
                                              \frac{\tau}{g_r}.
$$
右侧解释为零阶格胞函数的积分。记竖键矩阵为 $H$，所以 $H_{ab}=k|E_a\cap F_b|/(g_sg_r)$，$E_a,F_b$ 是新单位的两层格胞。第二层每个单位块的读数
$$
                U_i=v_r^{-1}\sum_{b\in B_i}\tau_b,\qquad v_r=r^3g_r
$$
有一致的任意固定阶矩。这里及以后 $b\in B_i$ 表其格胞落在其中。事实上，对一个固定倍数较大的盒，用[局部换律 (5)](cross.md)将其改成第二层零场的同一读数，后者用 Wick。这个论证也给出在 $B_i$ 内读系数绝对值至多一的任意加权和的同一矩界。

令 $F_M$ 为 $U_0$ 在第一层图样下的后验均值，但第二层只取单位块周围半径 $M$ 的自由盒，按原规则加竖键，$M$ 取充分大的二幂整数。约定盒面沿单位网格，支撑中心的固定偏移不影响估计。$F_M$ 只读第一层半宽 $O(Ms)$ 的盒，翻号为奇，递增，且二范数一致有界。对任意 $l>0$，
$$
              \|F_M-F_{2M}\|_2\le C_l M^{-l}.                         \tag{3}
$$
同样，若 $B_i$ 周围半径 $M$ 的盒落在 $ND$ 内，(1) 下 $U_i$ 的条件均值与 $F_M$ 的相应平移有相同误差上盖。确实，内外的差别只在距 $B_i$ 至少 $cM$ 的外部。给出两图共用的一圈外自旋后内部条件核一致。由[混合长度屏蔽 (3)](cross.md)作用于半宽同阶 $M$ 的环域，内块条件密度的双向对数误差有统一上盖，均值为任意负幂。大盒的物理单位改为 $M$ 后，(2) 的混合强度仍是同一个 $k$，因为每个单位块的原交叉指数不变。条件均值之差用该对数误差乘两份条件绝对一阶矩的常数倍上盖，再用高阶矩和 Hölder 即得 (3)。

(1) 下的真实样本和条件均值的误差也受控。对相距 $d\gg1$ 的 $B_i,B_j$，测试支撑到 $D$ 边界有固定正距时，两个归一块读数的条件协方差的平均绝对值至多为 $C_{f,l}(1+d)^{-l}$。在距第一块中心 $c_f d$ 的厚环域上使用同一相对混合，再用条件矩即可。相邻块用二阶矩。因此
$$
 \left\|\frac{g_s}{N^3 g_S}\sum_i f(i/N)
             (U_i-\mathbb E_\pi[U_i\mid\sigma])\right\|_2
                    \le C_f(g_s/g_S)N^{-3/2}.                      \tag{4}
$$
将 $f$ 在每块换为角点值，左层或右层的误差至多 $C_f(g_s/g_S)/N$，由块内任意加权读数的二阶界和三角不等式。这里 $g_s/g_S\lesssim N^b$，$1/2<a\le b<3/4$ 如[局部读数稿 (1)](../transport/local.md)。

## 确定磁系数

记 $\ell$ 为第一层[图样远端系数](../higher/signed.md)，定义
$$
                      c_{s,r,k}=\lim_{M\to\infty} g_s\ell(F_M).
$$
因为 $g_s|\ell(F_{2M}-F_M)|\le C M^b\|F_{2M}-F_M\|_1$，由 (3) 可见极限存在，误差为任意负幂，系数一致有界。

为核实 (2) 的上盖，使用[局部读数公式 (3)](../transport/local.md)，但要允许 $M$ 增大。若 $F$ 只读半宽 $C M s$ 的盒，令 $W=F-\ell(F)s^{-3}\sum_{a\in B_0}\sigma_a$，则 $\ell(W)=0$，$\|W\|_2\le C M^b\|F\|_2$。两块相距 $d\ge C' M$ 时，给出各自半径 $ds/4$ 的盒外部，两个 $W$ 条件独立，且每个的条件均值由奇投影至多为
$$
             C\|W\|_2 (M/d)^\eta\,g_{ds}/g_{Ms}.
$$
相乘、近对用 $\|W\|_2^2$、再按块距离求和，可取固定 $\eta>0$ 使
$$
 \left\|\frac{g_s}{N^3 g_S}\sum_i f(i/N) W\circ\theta_{si}\right\|_2
        \le C_f \|F\|_2 M^{C'} N^{-\eta}.                            \tag{5}
$$
具体将 $\eta$ 减至 $2b+2\eta<3$，近对平方至多 $C_f\|W\|_2^2 M^3 N^{2b-3}$，远对至多 $C_f\|W\|_2^2 M^{2b+2\eta}N^{-2\eta}$。以一个固定初始 $F_{M_0}$ 加二幂差 $F_{2M}-F_M$ 展开，截止在 $M\asymp c_f N$，用 (3) 支付 (5) 的多项式因子。末项和系数截断的误差任意小幂。结合 (4) 与替换块角点读数的误差，即得 (2)，尚须证明系数不为零。

## 远处条件响应不会因分母而消失

取第一层距 $B_0$ 约 $L\ge 10M$ 的边长 $L$ 盒，令 $U_L^P$ 为其中自旋和除以 $v_{Ls}=(Ls)^3g_{Ls}$。对每个 $\theta>0$ 有
$$
                 \mathbb E_P F_M U_L^P
                    \ge c_\theta (g_{Ls}/g_s)^{1+\theta}.           \tag{6}
$$
完整证明如下。

取两份独立原第一层 $\sigma,\sigma'$，对其分歧 FK 簇 $C$ 记 $m_C$ 为它在远盒里的站数。可先在足够大的自由宿主取样，固定尺度后耗尽。按[单簇翻号 (9)](cross.md)，左端是
$$
       \mathbb E\sum_C \frac{m_C}{v_{Ls}}
                          [F_M(\sigma^{C,+})-F_M(\sigma^{C,-})].
$$
每项非负。沿簇上共同符号从 $-1$ 至 $1$ 积分求导。只保留第一层 $a\in C$、第二层 $b\in B_0$ 的竖键。导数贡献为
$$
             \frac{1}{v_r}\sum_{a\in C,\ b,j\in B_0}
                                 H_{ab}\operatorname{Cov}_h(\tau_b,\tau_j).
$$
协方差是两份相同背景的第二层分歧 FK 同簇率的两倍。下盖它时只计在半宽 $K$ 的固定局部盒中由实路径接通的概率，其中 $K$ 足够大，初始 $M_0\gg K$。给定第一层后，在两倍局部盒里保留真实场，外部改成自由边界，由[任意背景交叉比](posterior.md)局部事件概率至多相差固定倍数。

再把该两倍盒改成无场的两份第二层自由样本 $\tau,\tau'$，簇同号的导数按[似然比较 (10)](cross.md)支付。更明确地，令 $B(\omega,\tau)$ 表两倍局部盒所含竖键的双线性和，并置
$$
   T(\tau)=|B(\sigma,\tau)|+
               2\max_C\left|\sum_{a\in C,b}H_{ab}\tau_b\right|,\qquad
   V=e^{T(\tau)+T(\tau')}(\mathbb E_{\tau,0} e^{T(\tau)})^2 .
$$
这里后一个求和只用该两倍盒的竖键。所有簇、所有插值参数下的两份似然都不小于 $1/V$。由[混合指数矩 (4)](cross.md)和该稿对 $V$ 的独立簇符号平均，每个固定 $p$ 有 $\mathbb E V^p\le C_p$。若 $b\sim_K j$ 表示上述局部实路径，则得原左端下盖于 $c\,\mathbb E(W/V)$，其中
$$
           W=\sum_C\frac{m_C}{v_{Ls}v_r}
                 \sum_{a\in C,\ b,j\in B_0}H_{ab}{\bf1}_{b\sim_K j}. \tag{7}
$$
在独立的两个零场分区上计算。令 $C'$ 跑遍第二层分歧簇，$n_{C'}$ 为其在 $B_0$ 的站数。放开路径限制后，用两次 Cauchy，
$$
 W^2\le \left(\sum_C m_C^2/v_{Ls}^2\right)
           \left(\sum_{C'}n_{C'}^2/v_r^2\right)
           \sum_{C,C'}\left(\sum_{a\in C,\ b\in C'\cap B_0}
                                                  H_{ab}\right)^2 .
$$
前两项为自由簇符号下的条件二阶矩，有任意固定阶矩界。末项是两层分歧自旋双线性和的条件二阶矩，按 (4) 的混合指数矩和 Jensen 也有所有矩界。因此 $\mathbb E W^p\le C_p$，常数不随 $L,M$ 变化。

对 $b,j\in B_0$，零场两倍局部盒有 $\Pr(b\sim_K j)\ge c q_r$。不限制路径的概率是该盒二点的一半，至少为 $c_0 q_r$。若同簇却无此局部路径，二者在半宽 $K$ 的内盒中属于不同的两枚分歧簇，且都走到盒边。先揭第一枚局部簇，看第二枚由[删簇后单臂上盖](sector.md)至多 $C g_{Kr}$，第一枚也有同一上盖。总损失至多 $C q_{Kr}$，取 $K$ 足够大即可。重合时直接使用单站的分歧率。另对与 $B_0$ 相交的第一层 $a$，
$$
       \mathbb E\sum_C m_C{\bf1}_{a\in C}/v_{Ls}
             =\frac1{2v_{Ls}}\sum_{l\ {\rm 在远盒}}G(a,l)
             \ge c g_{Ls}.
$$
代入 (7)，用 $\sum_a H_{ab}=k/(r^3g_sg_r)$ 得 $\mathbb E W\ge c g_{Ls}/g_s$。Hölder 遂给 $\mathbb E[W/V]\ge c_\theta(\mathbb E W)^{1+\theta}$，证明 (6)。

## 正的统一下界

奇投影的两端估计给
$$
   \left|\mathbb E_P F_M U_L^P
           -\ell(F_M)\mathbb E_P[\sigma_0 U_L^P]\right|
            \le C(g_{Ls}/g_{Ms})(M/L)^\eta ,
           \qquad \mathbb E_P[\sigma_0U_L^P]\asymp g_{Ls}.
$$
取 $L$ 为 $M^A$ 的整数近似，先固定大 $A$ 使 $b-\eta(A-1)<-1$，再取 $\theta>0$ 使 $A b\theta<1/2$。则误差除以 $g_{Ls}/g_s$ 至多 $C M^{-1}$，(6) 除以同量后至少为 $c_\theta M^{-1/2}$。故 $g_s\ell(F_M)\ge c M^{-1/2}$ 于所有足够大的 $M$。极限误差由 (3) 以任意负幂下降，固定一个充分大的 $M$ 即得所需 $c_*>0$。
