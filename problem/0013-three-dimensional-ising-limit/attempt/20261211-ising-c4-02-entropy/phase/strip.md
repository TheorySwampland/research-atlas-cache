# 两时乘法的相位推出小菱形相位

ising-c4-02，Lacia。最近邻临界零场自由态的任意一枚实际切线，采用[两面近似](wall.md)、[菱形内核识别](../../20261211-ising-kac-fold/modular/wedge.md)及这些研究稿的全部输入。以下为条件证明，未核完上游。

## 结论

沿用[扇区传播](sector.md)的两向量泛函
$$
         L(A)=\langle u,A\Omega\rangle-\langle A^*\Omega,v\rangle .
$$
设 $S$ 是零时面以原点为心、半宽 $R>0$ 的开方片。$M_f(s)$ 表将 $S$ 上的有界乘法 $M_f$ 平移到实时间 $s$。假定存在 $T_0\in\mathbb R,\delta>0$，对 $S$ 上任意两个有界实乘法有
$$
          L\big(M_f(t-l)M_g(t+l)\big)=0
                      \qquad(t>T_0,\quad |l|<\delta).               \tag{1}
$$
则存在 $r>0$、$T_1<\infty$，使
$$
          L(B(te_0))=0
                 \qquad(t>T_1,\quad B\in\mathcal A(D_r)).           \tag{2}
$$
$r,T_1$ 只依赖几何参数与上游统一常数，**不依赖** $u,v$。将 (1) 限在某个非空开矩形也可用下文末段的改法，只要有足够时间宽度，且允许按宽度缩小 $S$。

## 两变量延拓

先固定 $|f|,|g|\le1$。记 $A=M_f,B=M_g$，$H\ge0$ 是实时间生成元。在 $\Im t>\Im l>0$，
$$
   F(t,l)=\langle u,e^{i(t-l)H} A e^{2ilH} B\Omega\rangle .
$$
在 $-\Im t>\Im l>0$，
$$
   G(t,l)=\langle \Omega,A e^{2ilH}B e^{-i(t+l)H}v\rangle .
$$
两者各自在闭楔连续有界，实边值的差正是 (1) 左侧。以下说明对 $l=i\epsilon$ 且 $\epsilon$ 充分小，二者在 $\Re t>T_0+1$ 的定义域之间由一个全纯函数连接，连接段 $|\Im t|\le3\epsilon/2$ 的上界至多
$$
                          C_\delta(\|u\|+\|v\|)\epsilon^{-2}.       \tag{3}
$$

取任意 $T>T_0+1$，写 $x=t-T+2l,\ y=-(t-T)+2l$。对实 $|x|,|y|<c$，$c$ 固定充分小，两个边值相同。固定实 $y$，可以单独将 $x$ 延到上半平面，用 $F$。固定实 $x$，则可以将 $y$ 延到上半平面，用 $G$。置 $x=c\tanh z_1,y=c\tanh z_2$，两个新变量先取实。把公共函数乘 $\exp(-z_1^2-z_2^2)$，Fourier 核取 $e^{-ik\cdot z}$。只需每次单独把一个积分移到高度 $b\in(0,\pi/2)$，得变换的模至多
$$
             C_b(\|u\|+\|v\|)\exp[-b\max(0,-k_1,-k_2)] .
$$
故反演在 $\Im z_j>0,\ \Im z_1+\Im z_2<b/2$ 内联合解析，模至多 $C_b(\|u\|+\|v\|)(1+1/\Im z_1)(1+1/\Im z_2)$。在实中心附近还原变量及除掉 Gaussian 后，在 $l=i\epsilon$、$|\Re t-T|$ 小、$|\Im t|\le3\epsilon/2$ 上两个虚部均与 $\epsilon$ 可比，得到 (3)。

为严格核对这份延拓与原两楔的识别，可先将 $A,B$ 分别作实时间紧支光滑卷积，保持实边矩形缩小一半后仍有 (1)。这是因为两个时间可独立平移，卷积分解成各自平移的乘法。磨光后 Gaussian 乘积有所有 Schwartz 半范数，上述 Fourier 估计与任意阶快衰减取几何平均即得更窄小上管直到边界的连续性，可将 $b/2$ 换为 $b/4$。先在实 $y$ 上用 $x$ 的一变量边界唯一性，再在固定复 $x$ 上把 $y$ 向上移动，直至原 $F$ 楔允许的部分，得到同一函数。$G$ 同理。去磨光时上述 (3) 常数不变，内点 Fourier 反演按支配收敛，原楔上有强收敛的乘积。故识别也成立于未磨光情形。不同 $T$ 的片段在交集上均与原 $F$ 相接，因而可以拼接。

## 通过两侧向量

采用[两面近似](wall.md)的 $U,V$，把其中的算子重新记作 $B=M_{f_0}Q_{U,V}M_{g_0}$。对 $f_1,f_2$ 的单项，$l=i\epsilon$ 时 $F,G$ 各自为
$$
 \langle u,e^{i(t-i\epsilon)H}(f_1 T_{2\epsilon}f_2)\rangle,\qquad
 \langle f_2 T_{2\epsilon} f_1,e^{-i(t+i\epsilon)H}v\rangle .
$$
因 $f_i$ 实，第二式的向量正是同一对中的反序分量。$T_a=e^{-aH}$。用[两面近似 (1)](wall.md#两侧向量)取实绝对凸包并取极限，可把两分量同时换为 $b_\epsilon^-, b_\epsilon^+$，两式仍由全纯函数 $D_\epsilon(t)$ 连接。在窄条 $|\Im t|\le3\epsilon/2$、$\Re t>T_0+1$ 有
$$
                \log^+|D_\epsilon(t)|
                      \le C_{u,v,\delta} e^{C(1+R/\epsilon)}.      \tag{4}
$$
确实有限和有此界，固定 $\epsilon$ 的求极限由 Montel 及两个开侧邻域的识别唯一。外侧由[两面近似 (2)](wall.md#两侧向量)有
$$
               \log^+|D_\epsilon(t)|\le C_{u,v}
                       (1+R/|\Im t|)^2
                             \qquad(|\Im t|\ge3\epsilon/2).        \tag{5}
$$
这里和 (4) 有效域相接。外侧公式在所有实部成立。

## 窄条损失

写 $x=\Re t,y=\Im t$。以 $x_0=T_0+2$ 为左界，在 $x\ge x_0,\ |y|\le3\epsilon/2$ 比较正次调和函数 $\log^+ |D_\epsilon|$ 与
$$
   C_{u,v}(1+R/\epsilon)^2+
    C_{u,v,\delta} e^{C(1+R/\epsilon)}
        e^{-b(x-x_0)/\epsilon}\cos(by/\epsilon),\qquad b=\pi/6 .
$$
两横边用 (5)，左竖边用 (4)。在有限右端还可加同样的右竖边反向指数项，最后送右端到无穷。由最大值原理，在 $x>T_1=x_0+C' R$，取 $C'$ 充分大，则 (4) 改进为 $C'_{u,v,\delta}(1+R/\epsilon)^2$。结合 (5) 得到
$$
        \log^+ |D_\epsilon(t)|\le C_{u,v,\delta,R}(1+|y|^{-2}),
                    \qquad x>T_1,\quad y\ne0 .                    \tag{6}
$$
该 $T_1$ 不依赖 $u,v$。先固定 $u,v$ 再用上界，乘法常数不要求统一。

(6) 在实轴附近给正常族。具体取 $0<p<1/2$，正次调和函数 $w$ 在单位盘的半盘上满足 $\sup w\le C_p(\int w^p)^{1/p}$。简证为归一化右积分到一，写 $M(s)=\sup_{|z|\le s} w$，由次平均 $M(s)\le C(t-s)^{-2} M(t)^{1-p}$。在 $1/2$ 到 $3/4$ 之间按几何步长迭代，取对数后因 $\sum j(1-p)^j<\infty$ 得结论。应用于 $\log^+|D_\epsilon|$，(6) 的 $p$ 次幂在实轴横截上局部可积。

## 两侧识别和稠密性

按[两面近似 (3)](wall.md#两侧向量)，在上半平面的每个固定 $t=x+iy$，
$$
 D_\epsilon(t)=\langle e^{-ixH}u,T_{y-\epsilon}b_\epsilon^-\rangle
                  \longrightarrow\langle u,e^{itH}B\Omega\rangle .
$$
下半平面同理得 $\langle B^*\Omega,e^{-itH}v\rangle$。由正常族，这两份极限在 $x>T_1$ 的实轴上由同一全纯函数连接。原边值连续，即得 $L(B(te_0))=0$。

$B$ 的实非负左右乘法作线性组合，再强逼近，可用 $V$ 上任意有界乘法。按[t13v 的空间分解](../../20261211-ising-kac-fold/modular/factor.md#交换子局部化)，在给定 $e=V\setminus U$ 的纤维表示中，$Q_{U,V}$ 是 $U$ 记录纤维上的常数投影。用 $U$ 的有界柱函数及 $e$ 的可测系数左右乘之，得到所有该纤维算子的弱闭线性张成。可取可测 Gram–Schmidt 和有界截断。故该张成包含紧含在 $U$ 中的任一零时小圆盘代数，亦见[割缝稿](seam.md)的密度公式。由正规性得 (2)。

若 (1) 只知在 $T_0<t<T_2$ 且 $|l|<\delta$，换元时将左右实部各留一小段，窄条最大值用两端的指数屏障。把 $R$ 预先缩小，使损失 $C'R$ 小于余下区间的四分之一，可得 (2) 在某个内子区间的版本。此改法没有直接延长时间区间到无穷。
