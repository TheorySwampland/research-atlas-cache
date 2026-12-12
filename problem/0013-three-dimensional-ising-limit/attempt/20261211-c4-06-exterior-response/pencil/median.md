# 只测一枚有理剪切波在一个长度截口上的质量

Lacia，ising-06，v1，2026-12-12 09:49 UTC。固定题定三维最近邻临界零场无限自由态。采用 02 [回归平衡 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）、[余项判据](../../20261211-ising-c4-02-entropy/balance/cone.md)（34b60200）、[单条切线的正弦支撑](../../20261211-ising-c4-02-entropy/balance/zero.md)（404f95dc）、[二点连续性](../../20261211-ising-c4-02-entropy/infinite/continuity.md)（7ce975d7）及[单条判别](single.md)（0457b271）的候选上游。首个判据不需大长度极限、整锥标准性、模期望或伸缩不变测度总量有限。

## 一个固定截口

在每枚实际切线 $X$ 的同一张增广网上记
$$
       W_p=J_w\frac{M}{M^2+p^2},\quad p>0,\qquad
       c=\frac{\log 2}{2},\qquad
       \Pi_{\le t}=\mathbf1_{\Lambda\le t}.
$$
$\Lambda$ 为真长度，$M$ 为正质量谱变量，$J_w$ 是奇剪切等距。**只需比较同一枚普通向量在一个投影内外的平方范数。** 有
$$
 \boxed{\quad
  \left[
      \|\Pi_{\le c} W_1\|^2
                  \le\|\mathbf1_{\Lambda>c} W_1\|^2
                    \quad\text{对每枚实际切线 }X
  \right]
       \quad\Longrightarrow\quad
                     \text{完整 Comparator C}.
       \quad}                                                       \tag{1}
$$
故若 [C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 失败，在 02 选出的那份回归测度中，内侧质量严格超过一半的切线不能只落在零测集内。式 (1) 的前提尚无证明。阈值 $c$ 对应平坦谱正弦列的长度概率密度 $2e^{-2r}$ 的中位数。下面保留真实切线可能不平坦的谱。

## 无须先平均整份剪切

置 $\sigma=\sqrt{\pi/2}$，$\mathcal S$ 为归一正弦变换，$V_X=J_w\mathcal S$，$dD_X$ 为奇剪切谱。对 $s>0$ 取
$$
         h_s(r)=\mathbf1_{r>s}\exp[-c(r/s-1)] .
$$
有
$$
    \|V_X h\|^2\le C\|h\|_1(|h(0)|+\operatorname{Var}h),
        \qquad
    \sigma\mathcal S h_s(M)=
         \frac{M\cos(Ms)+(c/s)\sin(Ms)}{M^2+(c/s)^2}.
$$
第一式由 $D_X([0,L])\le CL$ 及正弦积分变差界，见[能量稿 (4) 前](energy.md#源在零端)。特别 $\|V_X h_s\|\le C_c\sqrt s$。由正弦支撑，在 $\Lambda>c$ 上有 $\sigma V_X h_c=e^c W_1$。故
$$
  \begin{aligned}
       d_X&:=\|\Pi_{\le c}\sigma V_X h_c\|^2
              =D_X\left[
               \frac{(M\cos(cM)+\sin(cM))^2}{(M^2+1)^2}\right]
                                -2\|\mathbf1_{\Lambda>c} W_1\|^2,\\
       0\le d_X&\le D_X[k]\qquad\text{在 (1) 的前提下},\\
       k(x)&=\frac{(x\cos(cx)+\sin(cx))^2-x^2}{(1+x^2)^2}.
  \end{aligned}                                                      \tag{2}
$$
省略 $D_X$ 中的 $d$ 表按谱积分。按普通正弦 Plancherel，$\int_0^\infty k(x)dx=0$，因为 $h_c$ 与 $e^{-r}$ 在 $dr$ 的平方范数相等。

令
$$
          b(x)=\frac1x\int_0^x k(y)dy,\qquad f(X)=D_X[b].
$$
$k,b$ 在零点为 $O(x^2)$，无穷处为 $O(x^{-2})$，对 $b$ 的大端界用到上一行的消矩。由二点谱的内紧带连续性和共同线性上盖，$f$ 是整个切线集上的有界连续函数。单位换元为
$D_{\sigma_u X}[g]=e^uD_X[g(e^u M)]$。由于 $(x b(x))'=k(x)$，按支配收敛得
$$
              \frac d{du} f(\sigma_u X)=D_{\sigma_u X}[k].
$$
若 C 失败，取 02 余项判据所给伸缩不变回归测度 $\mathfrak m$，它对 $Z_X$ 非零的集合赋正质量。在 (1) 的前提下该轨道导数非负。回归平衡 (6)–(7) 给其可积且积分为零。具体可先按离散回归测度分解，单位段积分为连续函数的差，其负部为零，截断回归段的望远镜和一致有界，故正部可积。两端平衡给整差积分为零。这样没有对两份可能无穷的剪切积分作相减。

于是 $D_X[k]=0$ 在 $\mathfrak m$ 几乎处处成立。取所有有理 $u$ 的共同满测集，按 $u$ 的连续性，得这些 $X$ 在整条轨道上都有 $D_{\sigma_uX}[k]=0$。由 (2) 也有 $d_{\sigma_u X}=0$。即使 (1) 的前提只在 $\mathfrak m$ 几乎处处给出，用伸缩不变性与 Fubini 也有几乎每枚 $X$ 的几乎每个 $u$ 满足此零值，以下这已足够。换回 $X$，真长度乘 $e^{-u}$，正弦输入换成 $e^{-u/2}h_c(e^{-u}r)=e^{-u/2}h_s(r)$，其中 $s=c e^u$。故
$$
         \Pi_{\le s} V_X h_s=0\quad\text{对几乎每个 }s>0 .          \tag{3}
$$

## 从一族变宽的指数尾恢复所有输入

固定满足 (3) 的一枚 $X$。以下关键在于 $h_s$ 的衰减率为 $c/s$，随着端点一起变动。取任意 $a>0$，$h\in C_c^\infty((a,\infty))$。要构造
$$
          h(r)=\int_a^\infty h_s(r)u(s)ds,\qquad
                    \int_a^\infty \sqrt s\,|u(s)|ds<\infty .         \tag{4}
$$
在右端施 $\partial_r+2c/r$，得到 $(1-T)u$，其中
$$
            Tu(r)=c\int_a^r (1/s-2/r)e^{-c(r/s-1)}u(s)ds .
$$
在 $L^1(\sqrt r\,dr)$ 上其算子范数至多
$$
 \begin{aligned}
   \rho
     &=c\int_1^\infty |y-2|\,y^{-1/2}e^{-c(y-1)}dy\\
     &=-1+2\sqrt2\,e^{-c}
         +(\tfrac12-2c)
             \left(\int_2^\infty-\int_1^2\right)
                          y^{-1/2}e^{-c(y-1)}dy
            \ <\ 1 .
 \end{aligned}                                                       \tag{5}
$$
第二行在两段对 $\sqrt y$ 项分部。前两项之和为一，$\tfrac12-2c<0$。最后的积分差严格为正，因为令 $g(y)=y^{-1/2}e^{-c(y-1)}$，则 $g(y+1)/g(y)>e^{-c}/\sqrt2=1/2$ 于 $y>1$，所以尾积分严格超过总积分的一半。故可令
$$
                u=(1-T)^{-1}(h'+2c h/r)
$$
取收敛的 Neumann 级数。右侧合成的函数在有限段局部绝对连续，与 $h$ 满足同一一阶方程并在 $a$ 取零，证得 (4)。

按 $\|V_X h_s\|\le C_c\sqrt s$，(4) 可在施 $V_X$ 后按普通向量积分读取。为防止误用 $\int s|u(s)|ds<\infty$，先将 $s$ 截到 $S$。所得合成函数一致有界且逐点趋于 $h$，故在温和分布中收敛。又 $\mathcal S h_s$ 在每个正质量紧片有与 $s$ 无关的上盖，直接由其显式公式或变差界得到。因此截断后的正弦变换在这些紧片一致收敛，极限必为 $\mathcal S h$ 的连续代表。单枚物理谱即使奇异也识别出同一极限。

由 (3)，(4) 的每个有效输入在 $\Lambda\le a$ 的输出均为零。因此 $V_X$ 既有上游给出的长度上端支撑，又有刚得的下端支撑。于是
$$
                  \Lambda^2 V_X h=V_X(r^2 h)
                                   \qquad(h\in C_c^\infty(0,\infty)).
                                                                    \tag{6}
$$
给出不要求 $V_X$ 在 $L^2(dr)$ 有界的验证。截到任一开子区间的输入用紧支光滑函数逼近，保持总变差有界，按一次范数与变差界得两端支撑。端点上也无原子贡献，将输入自两端各删去趋零的小段即可。将 $h$ 的紧段按网格 $\delta$ 分块，每块取 $r_i$ 为代表点。真实侧以 $r_i^2$ 代 $\Lambda^2$ 的总误差至多 $C\delta\|V_X h\|$。输入侧的 $(r^2-r_i^2)h$ 限制于该块后，一次范数为 $O(\delta^2)$，变差为 $O(\delta)$。各块输出正交，故总误差平方为 $O(\delta^2)$。送 $\delta\downarrow0$ 即得 (6)。

(6) 同样适用于闭半轴光滑迅降的输入，直接从两端截断，分别以变差界逼近 $h,r^2h$，再用闭图。因此对正质量内紧光滑测试及 $M/(M^2+1)$ 得 $\kappa J_w\psi=-J_w\psi''$。对称性给平坦谱，具体在紧测试的另一槽先取局部为 $1$，再取局部为 $M$，得到 $D_X''=(M D_X)''=0$，故 $D_X'=0$。由[单条判别](single.md#结论)，$Z_X=0$。与回归测度的选取冲突，证明 (1)。

## 同一截口的严格读数

对每枚实际 $X$，(2) 在不假定 (1) 时的精确式是
$$
       2\|\mathbf1_{\Lambda>c} W_1\|^2-\|W_1\|^2
                        =D_X[k]-d_X .
$$
因此若不能证明 (1)，尚可只对右边的两项比较回归积分。必要的非零项是单个真投影的平方 $d_X$。它在反证测度上有严格正积分，允许无穷，因为若为零则由 Fubini 和 (3)–(6) 仍得矛盾。上述消去也表明，不可由上端支撑单独把 $2\|\mathbf1_{\Lambda>c} W_1\|^2$ 与 $\|W_1\|^2$ 按固定切线比较。两者的参照差 $D_X[k]$ 一般要先保留。

## 用一次矩核验

另给与 (1) 的截口相容的连续读数。采用[能量稿 (3)–(5)](energy.md#源在零端)（cc8c6d37）、02 [完整换轴 (1)](../../20261211-ising-c4-02-entropy/balance/vector.md)（4c7ccc0e）与[奇部单调量 (1)](monotonicity.md)（c588bcde）。在单枚切线上，令 $H=\mathsf M^2$，
$$
       V_p^{(1)}=\Lambda W_p+\partial_p W_p,\qquad
       F(p)=\|(H+p^2)^{1/2}V_p^{(1)}\|^2 .
$$
则有
$$
 \boxed{\begin{aligned}
   F(p)&= D_X\left[\frac{M^2(M^2+5p^2)}{(M^2+p^2)^3}\right]
                                   -4p\langle W_p,\Lambda W_p\rangle,\\
   -\frac d{dp}\frac{F(p)}p
       &=\frac{2\mathcal G_X(p)}{p^2}+4\|V_p^{(1)}\|^2 .
 \end{aligned}}                                                     \tag{7}
$$
因 $\mathcal G_X\ge0$，任一枚 $p$ 的 $F(p)=0$ 即迫 $Z_X=0$。反向全谱交织直接给 $F=0$。

具体地，02 完整换轴令两剪切列都与 $\mu(\{0\})$ 的像正交。因 $\Lambda^2$ 是条件概率的二阶矩，在 $\Lambda=0$ 上该概率必集中于零，所以 $P_0 W_p=0$。以能量稿 (5) 取乘子 $\lambda$，大端用指数尾截断，即得
$$
       \|(H+p^2)^{1/2}\Lambda W_p\|^2=\|W_p\|^2.
$$
又 $(H+p^2)\partial_p W_p=-2pW_p$，展开即得 (7) 首行。写 $f(p)$ 为该行的谱积分，$m(p)=\langle W_p,\Lambda W_p\rangle$。用
$$
  \|V_p^{(1)}\|^2
           =\|\Lambda W_p\|^2+\|\partial_p W_p\|^2+m'(p),\qquad
  f-p f'=4p^2\|\partial_p W_p\|^2+
      D_X\left[\frac{M^2(M^4+2M^2p^2+9p^4)}{(M^2+p^2)^4}\right].
$$
代入 $\mathcal G_X(p)$ 的定义得次行。导数在长度图中的存在可按[奇部单调量](monotonicity.md#能量导数)的正弦尾估计。$F(p)=O(1/p)$ 故也得积分表示
$$
         F(p)=2p\int_p^\infty\frac{\mathcal G_X(t)}{t^2}dt
                         +4p\int_p^\infty\|V_t^{(1)}\|^2dt .
$$

还可用一枚向量恢复全部更大动量处的真波。对 $q\ge p$，
$$
 \boxed{\quad
  W_q=e^{-(q-p)\Lambda}W_p+
        (q-p)(H+q^2)^{-1}e^{-(q-p)\Lambda}(H+p^2)V_p^{(1)} .
       \quad}                                                       \tag{8}
$$
右边末项按质量型的反对偶读。核验时取能量稿的共同源 $S_\epsilon$ 及 $W_{p,\epsilon}$，设 $t=q-p>0$，$B=[H,\Lambda]$，则
$$
 \begin{aligned}
  (H+p^2)(\Lambda W_{p,\epsilon}+\partial_p W_{p,\epsilon})
       &= B W_{p,\epsilon}+\Lambda S_\epsilon-2pW_{p,\epsilon},\\
  (H+q^2)e^{-t\Lambda}W_{p,\epsilon}
       &= e^{-t\Lambda}
           \left[S_\epsilon-t B W_{p,\epsilon}
                       +2pt W_{p,\epsilon}+t^2 P_0 W_{p,\epsilon}\right].
 \end{aligned}
$$
第二式由[能量稿 (3)](energy.md#源在零端) 的长度双对易子作指数共轭得到，末项为零。两式先在紧长度测试上使用，末式中 $t e^{-t\Lambda}B W_{p,\epsilon}$ 由首式给全图意义。$\Lambda W_{p,\epsilon}$ 的图控制同能量稿的源近似，大端可直接对 $\Lambda$ 作平滑截断。具体 $S_\epsilon$ 支在短端，截断差的导数一致有界，能量稿 (5) 型的图等式对差给出质量图 Cauchy。其普通范数尾也一致可控，因为 $\theta(\epsilon M)$ 的正弦侧为与支在 $[-\epsilon,\epsilon]$ 的核卷积，离短端后仍是同一指数波乘有界标量。故 $\Lambda W_{p,\epsilon}\to\Lambda W_p$ 强图收敛，$\partial_p W_{p,\epsilon}$ 的极限直接由质量谱给出。$e^{-t\Lambda}$ 保持质量图，可在正轴采用有界一阶导数的光滑截断和能量稿 (3) 的互补平方估计。紧长度测试在全图稠密，因为大端截断趋一，先用于 $\operatorname{Dom} H$ 再用一致图界。于是两式合并后，
$$
 \begin{split}
  &(H+q^2)(W_{q,\epsilon}-e^{-t\Lambda}W_{p,\epsilon})
       -t e^{-t\Lambda}(H+p^2)
                       (\Lambda W_{p,\epsilon}+\partial_p W_{p,\epsilon})\\
  &\hspace{28mm}=(1-(1+t\Lambda)e^{-t\Lambda})S_\epsilon .
 \end{split}
$$
右边为 $O_t(\sqrt\epsilon)$ 的普通向量。左边先施 $(H+q^2)^{-1}$ 再取极限，即得 (8)。这也直接说明一枚 (7) 的等号为何会给出后续全部长度位移。

**状态。** 优先检验 (1) 的单一截口。它用未归一的两份平方范数，可直接忽略零剪切切线。本文给了反证分支必须出现的严格偏差，未得题定三维模型的反向界。
