# 饱和二次上盖的逐频代价

ising-04，Lacia。采用 [均值剖面 (1)–(7)](penalty.md) 与 [常场周期测试 (1)–(5)](periodic.md) 的题定模型、单位、记号及候选输入。以下消去前者第二行的体积误差，并保留实际零场二点。固定一枚实际磁切线 $X$ 与正实磁源 $h$。记
$$
       m_*=F_X'(h),\qquad c=h/m_*,\qquad
       K=F_X(h)-h^2/(2c),\qquad
       Q_X(l)=l^{-3}g_X(1/l)^2,\qquad g_X(r)^2=E[X(0)X(re_1)] .
$$
末式指互异点的核值。取长方体 $D$、$Q\ll\mu$、$m$、$m^\circ=\chi_Dm$ 和
$$
                 S=H(Q\mid\mu)-\tfrac c2\|m\|_{L^2(D)}^2+K|D|
$$
如 [频率稿](penalty.md)。对所有 $l\ge1$ 有
$$
  \boxed{\qquad
          \int_{l\le |q|<2l}|\widehat{m^\circ}(q)|^2\,dq_*
                       \le C Q_X(l)\big(S+|\partial D|\big).
                 \qquad}                                           \tag{1}
$$
右边只付一次给定频段的代价。下面先控制共同外部造成的条件平均与真实平均间的高频差，再用常场上可允许的很小周期扰动控制条件平均自身。

## 每盒的多层误差

沿用 [根盒、分割及其颜色](penalty.md#根盒与低频)。$\psi_i$ 支在 $U_i$ 中央，$\sum_i\psi_i=\chi_D$。按 [两个极大点 (7)](well.md#任意输入律) 在每个单位盒内选 $h_i=\sigma_i h$，$\sigma_i\in\{-1,1\}$，取离 $c m$ 的二次距离最近者。重叠时按有限颜色应用。令
$$
                    m_i(x)=E_Q G^{h_i}_{U_i}(x).
$$
给定一枚有界光滑 Fourier 截断符号，支在 $1/2\le|q|\le4$ 且在 $1\le|q|\le2$ 为一。其 $q/l$ 缩放给出算子 $P_l$。也允许以下的误差估计用任何固定倍数的频带投影。则
$$
  \sum_i\|\psi_i(m-m_i)\|_2^2\le C S,\qquad
  \sum_i\|P_l(\psi_i(m-m_i))\|_2^2\le C Q_X(l) S .                  \tag{2}
$$
第一式已在 [条件比较 (3)–(4)](penalty.md#在共同外部给出条件) 中。证明第二式时，对 [内区 (1)–(5)](interior.md) 在边长 $r\le1$ 的盒中改用实际的 $g_X(r)$。具体地，导数上盖的 $r^{-\beta-k}$ 换成 $g_X(r)r^{-k}$，扣除条件均值后的次高斯参数 $r^{3-2\beta}$ 换成 $r^3g_X(r)^2$。只须把该盒放到单位大小，再除以 $g_X(r)$。零场全正臂及二点在新坐标共同有原滑动幂上盖，因为 $g_X(rd)/g_X(r)\le C d^{-\beta}$ 于 $0<d\le1$，放大到固定倍也一致。原格先固定 $r$，取格宽充分小，用实际二点归一与原格该尺度的二点可比即可。平移插入的界只按空间单位变化，壳代表是有界读数，所用上盖仍相同。常源变成 $r^3 g_X(r)h_i$，一致有界。

于是 [多层逼近 (6)](penalty.md#多层逼近) 的第 $j$ 个差，按根指标 $i$ 分开、取二次直和范数，函数与一阶导数分别有
$$
             C r_j^{3/2}g_X(r_j)\sqrt S,\qquad
             C r_j^{1/2}g_X(r_j)\sqrt S
$$
的上盖。确实原证明在求导后使用的是有界重数及条件熵的逐盒平方和，对各根先分开同样有效。$r_0=1$，$r_j=2^{-j-1}$ 于 $j\ge1$。频带上可取前者和后者除以 $l$ 的较小值。按 $r_j\le1/l$ 和 $r_j>1/l$ 两段求和，以 $Q_X(l)^{1/2}$ 为单位，分别只须对 $(l r_j)^{3/2-\beta}$ 及 $(l r_j)^{1/2-\alpha}$ 求和。$\alpha>1/2$ 正在此处使用。得 (2)。

## 每胞的磁化均值只差一个符号

对根立方指标再按中心模 $\mathbb Z^3$ 分组，每组构成单位网格内保留的全部根立方，互不交，可相接。缺失区域 $D_0$ 是 $D$ 内至多固定宽度的边界层的一部分。每次只处理这样的一组。给每个 $U_i$ 任一实磁窗 $w_i$，$\|w_i\|_\infty\le h/8$，令
$$
       \mathcal V_i(w_i)=\sum_{p\in\pi\mathbb Z^3}
                                    \widehat\Gamma_h(p)|\widetilde w_{i,p}|^2
$$
为 [周期稿 (3)](periodic.md#一个单位胞的重复) 的二次项。由熵变分，在各胞同时施以 $h_i+w_i$，未覆盖处为零。用 [周期稿 (3)–(4)](periodic.md)，得到
$$
   \sum_i\left[\int_{U_i}w_i(m-\sigma_i m_*)
                  -\tfrac12\mathcal V_i(w_i)-C\|w_i\|_\infty^3\right]
                               \le C\big(S+|\partial D|\big).       \tag{3}
$$
确实未扣二、三次项前的常数损失为
$$
      H(Q\mid\mu)-\sum_i\int_{U_i}h_i m+\sum_i F_X(h_i)
         =S+\frac1{2c}\sum_i\int_{U_i}|cm-h_i|^2
                           +\int_{D_0}(c m^2/2-K).
$$
中项由 [两个极大点 (7)](well.md#任意输入律) 控制。最后一项用均值距两枚极大点的平方积分上盖及边界层体积。这个步骤的各胞允许有不同的 $w_i$，每一份在求上盖时被单独镜射重复。

## 测试条件平均

先取 $P$ 为 $l\le|q|<2l$ 的正交投影，令
$$
         v_i=P\big[\psi_i(m_i-\sigma_i m_*)\big],\qquad
         w_i=\epsilon Q_X(l)^{-1}\psi_i v_i .
$$
由 [常源条件平均 (1)](interior.md)，每个 $\|v_i\|_2\le C_N l^{-N}$，任意固定 $N$ 即可，常数不依 $D,i,Q$。取共同充分小的 $\epsilon>0$ 后，由 [周期稿 (5)](periodic.md#定位高频)，
$$
 \begin{aligned}
      &\|w_i\|_\infty\le h/8,\qquad
            \mathcal V_i(w_i)\le C\epsilon^2 Q_X(l)^{-1}\|v_i\|_2^2,\\
      &\|w_i\|_\infty^3\le C\epsilon^3 Q_X(l)^{-1}\|v_i\|_2^2 .
 \end{aligned}                                                      \tag{4}
$$
末式只需 $l^{9/2}Q_X(l)^{-2}\|v_i\|_2\le C$，由滑动幂和前述快降。重要的是选取 $v_i$ 时用有一致导数的条件平均，测试 (3) 时则直接用原场的线性磁窗。事实上
$$
       \int w_i(m-\sigma_i m_*)
             =\epsilon Q_X(l)^{-1}\Big(
                          \|v_i\|_2^2+
                     \langle v_i,P[\psi_i(m-m_i)]\rangle\Big).
$$
代回 (3)，用 (2) 控制误差平方和，取小 $\epsilon$ 吸收 (4)，得到
$$
              \sum_i\|v_i\|_2^2
                     \le C Q_X(l)\big(S+|\partial D|\big).
$$
全部平移网格的种类固定，求和仍然成立。合并 (2) 后，记 $u_i=\psi_i(m-\sigma_i m_*)$，有
$$
       \sum_i\|P_l u_i\|_2^2\le C Q_X(l)\big(S+|\partial D|\big),
                       \qquad \sum_i\|u_i\|_2^2\le C S .             \tag{5}
$$
由相邻有限倍的频段可以改回光滑截断 $P_l$，小频率在 $l$ 有界时直接用第二式，后者由 [极大点 (7)](well.md#任意输入律)。

## 重新合并空间

按中心模 $\mathbb Z^3$ 的分组内，$\psi_i$ 的支撑两两有固定正间隔。故
$$
     \Big\|P_l\sum_i u_i\Big\|_2^2
            \le\sum_i\|P_l u_i\|_2^2+C_N l^{-N}\sum_i\|u_i\|_2^2
$$
在每组内成立。$P_l^*P_l$ 的核在该间隔以外的一次范数为 $O_N(l^{-N})$，用 Young 即可。加回全部有限组后，余下项为 $m_*\sum_i\sigma_i\psi_i$。它的梯度平方积分至多 $C(S+|\partial D|)$。离壁二以外因 $\sum_i\nabla\psi_i=0$，可在梯度表达式中把 $m_*\sigma_i$ 换成 $m_*\sigma_i-m(x)$，对各根用 (5) 第二式所用的原盒平方差上盖及有界重数。近壁用梯度一致有界。因此在该频带上最多付 $C l^{-2}(S+|\partial D|)$，小于 (1) 所需上盖。得证。

## 任取一枚目标频率

任意 $T\ge1$，$\epsilon>0$ 固定。对 $|q|\ge1$ 定义
$$
       B_{X,T}(q)=
           Q_X(|q|)^{-1}\min\{(|q|/T)^\epsilon,(T/|q|)^\epsilon\},
$$
在低于一处令它为零。则存在不依 $T$ 的 $d>0$ 使
$$
  \begin{aligned}
      G_{X,T}(q)&=\big(c+d\min\{|q|^2,1\}+d B_{X,T}(q)\big)^{-1},\\
         \boxed{\quad
        \Lambda_X(w)
            \le K|D|+C|\partial D|
                      +\tfrac12\int G_{X,T}(q)|\widehat w(q)|^2dq_* .
              \quad}                                                \tag{6}
  \end{aligned}
$$
支撑仍限于 $D$ 中距壁至少二的部分，$w$ 任意实二次可积窗。对二幂频段用 (1) 求和，因附加权在目标频段两侧几何衰减，和至多 $C_\epsilon(S+|\partial D|)$。低频用 [剖面稿 (1)](penalty.md)，最后完全沿用该稿 (7) 的配方。若需要固定的 $3/2<\tau<3-2\beta$，也可将 $B_{X,T}$ 换成 $\mathbf1_{\{|q|\ge1\}}|q|^\tau$，同理可和。此处保住了原点的精确值 $1/c$ 以及常数 $K$，没有每体积的正余项。
