# 用单键热连续性排除面长程序的跳变

## 结果

沿用[弱缝相界](incline.md)的模型，在固定小增强 $u>0$ 下取 $\beta_*=\beta_s(u)<\beta_c$。可取全空间，也可取足够厚的固定对称自由薄膜。以下只需阈值低于纯体临界、严格热侧唯一且指数衰减和[直线判据 (1)](defect.md)，不涉及斜率估计。写 $G_\beta(x)$ 为第零层两点自由相关，$x\in\mathbb Z^2$ 是水平差，$h_\beta(n)=G_\beta(ne_1)$，星号表示取阈值。定义一枚**水平近邻键**的差
$$
       E(\delta)=h_*(1)-h_{\beta_*-\delta}(1),\qquad
       A(t)=\log[1/E(e^{-t})].
$$
有限自由图 GKS、直接对该键求导及自由耗尽给 $E(\delta)\ge c\delta$，所用紧段内有限能量使键方差有一致正下界。自由二点作为递增连续函数的上确界在左侧连续，故 $E(\delta)\downarrow0$。

下列为纸面候选。
$$
      \boxed{\quad
        \int^\infty\frac{A(t)}{t^2}\,dt=\infty
                   \quad\Longrightarrow\quad
                 H_*=\lim_{n\to\infty} h_*(n)=0 .
              \quad}                                                \tag{1}
$$
特别地，仅沿一列 $\delta\downarrow0$ 有 $E(\delta)\le C\delta^\gamma$，$\gamma>0$，就排除了自由面长程序的跳变。若对所有充分小 $\delta$ 有此界，则存在 $a>0$ 使
$$
                       h_*(n)\le C(\log(2+n))^{-a}.                 \tag{2}
$$
若 $H_*>0$，则 $E(\delta)$ 必须慢于**每一个**正幂，而且即使 $E(\delta)\le\exp[-|\log\delta|/\log|\log\delta|]$ 的一致上盖也不可能。没有证明原格一定满足 (1) 的积分条件，也没有将自由长程序为零等同于全正磁化为零。

## 1. 水平平面上的谱约束

先固定任一严格热侧参数，省略下标。令
$$
   P(k)=\sum_{x\in\mathbb Z^2}G(x)e^{ik\cdot x},\qquad
   \lambda(k)=2\sum_{j=1}^2(1-\cos k_j),\qquad -\pi\le k_j\le\pi .
$$
指数衰减使 $P$ 连续。它非负，对每个坐标单独从 $0$ 到 $\pi$ 非增，且
$$
        (1-\cos k_1)P(k_1,k_2)
             \quad\text{对 }k_1\in[0,\pi]\text{ 非减}.              \tag{3}
$$
坐标可互换。

说明证明。对固定切向频率 $k_2$，$a_n=\sum_y G((n,y))e^{ik_2 y}$。用穿站及穿键水平法向镜，得 $(a_{i+j})_{i,j\ge0}$ 与 $(a_{1+i+j})_{i,j\ge0}$ 半正定。具体取沿切向长段的复指数自旋和，除以长度平方根，用镜反射与复共轭配对后送段长到无穷。穿站时条件于镜上自旋，穿键时逐键正系数展开。有限盒取镜对称再作自由耗尽。故 $a_n=\int_0^1 b^n d\mu(b)$。确实在第一张矩表的多项式内积中，乘变量对称且非负，任意多项式 $p$ 的 $\|x^n p\|$ 有界并对数凸，故 $\|xp\|\le\|p\|$，零范数情形用 Cauchy 即可。正收缩的谱定理给所说表示。因 $a_n$ 指数衰减，可逐项求和得
$$
      P(k_1,k_2)=\int_0^1
           \frac{1-b^2}{(1-b)^2+2b(1-\cos k_1)}\,d\mu(b).
$$
这就给单调性与 (3)。

再把水平面限制到偶子格 $(x,y)=(l+j,l-j)$。沿 $j$ 的两个镜分别是 $x-y=0,1$，都穿原格站，均有反射正性。偶子格的 Fourier 和为
$$
 \frac12\left[P\!\left(\frac{p+q}2,\frac{p-q}2\right)
    +P\!\left(\frac{p+q}2+\pi,\frac{p-q}2+\pi\right)\right],
$$
其中 $p,q$ 分别对偶于 $l,j$。于是对 $0\le q\le p\le1$，此和不小于在 $q=p$ 处的值。两个分量中第二个由第一轴、第二轴单调性至多为第一个，故
$$
             P\!\left(\frac{p+q}2,\frac{p-q}2\right)
                                 \ge \tfrac12 P(p,0).              \tag{4}
$$
这一项控制动量扇形的面积，仅有坐标镜时上界可能聚在细轴附近。

以 $d\bar k$ 表归一化 Lebesgue 测度。定义
$$
       F(r)=\int e^{-r^2\lambda}P\,d\bar k,\qquad
       D(r)=-\frac{d F}{d\log r}
          =\int 2r^2\lambda e^{-r^2\lambda}P\,d\bar k.
$$
则有统一的
$$
      D(r)\asymp r^{-2}P(1/r,0),\qquad
            D(r)\ge cD(R)\quad(2\le r\le R).                       \tag{5}
$$
事实上由 (3) 和单调性，
$P(k)\le C[1+(r|k|)^{-2}]P(1/r,0)$，用较大的坐标即可。代入且 $\lambda\asymp |k|^2$ 得上界。取 (4) 的 $1/(2r)\le p\le1/r,\ 0\le q\le p$，有面积至少 $c r^{-2}$，权重有绝对正下界，得到下界。再用 (3) 即得第二式。这里的常数同严格热侧参数无关。

## 2. 五点不等式控制热侧逼近

对 $0<\delta$ 小有
$$
     0\le G_*(x)-G_{\beta_*-\delta}(x)
                       \le C(|x|_1 E(\delta))^{1/3}.                \tag{6}
$$
取 $\gamma$ 为连接两水平点 $0,x$ 的水平坐标单调最短路。若区间 $[\beta_0,\beta_*]$ 的左端 $G_{\beta_0}(x)\ge a>0$，沿路任一点与任一端的二点也至少为 $a$，因实空间水平轴镜比较使各坐标绝对值增大时相关非增，见[直线判据第一节](defect.md)。自由耗尽中固定 $x,\beta_0$ 后，充分大有限图中这些下界可换为 $a/2$，整段由 GKS 保留。

对任一体键 $ij$，将[五点稿 (1)](triangle.md) 的加权伪距离沿 $\gamma$ 相加。对路径边 $zz'$，有 $Q_{iz}\ge Q_{i0}Q_{0z}$ 和 $Q_{iz'}\ge Q_{ix}Q_{xz'}$。故在上述有限图中
$$
     \partial_{J_{ij}} G(0,x)
         \le 4a^{-2}\sum_{zz'\in\gamma}\partial_{J_{ij}}G(z,z').
$$
求和所有体键后积分，耗尽并用对称性，右边至多 $4a^{-2}|x|_1 E(\delta)$，只要 $\beta_0\ge\beta_*-\delta$。取 $a=G_*(x)/2$。若起点已达 $a$，全段都可用；否则取首次达到 $a$ 处作左端，此时后半段的增量等于 $a$。这样的点存在，因严格热侧唯一时 Gibbs 态连续，而阈值上有左连续。两种情形均给 (6)。

在实空间 $F(r)$ 是连续时间格点热核在时刻 $r^2$ 对 $G$ 的平均。在阈值也用这一平均定义 $F_*(r)$。由二阶位移矩及 (6)，
$$
              0\le F_*(r)-F_{\beta_*-\delta}(r)
                          \le C(r E(\delta))^{1/3}.                \tag{7}
$$
另有 $F_*(r)\to H_*$，且 $F_*(r)\ge c h_*(\lceil r\rceil)$，由两种实空间镜夹逼 $h(|x|_1)\le G(x)\le h(|x|_\infty)$ 和热核中心极限定理。按[直线判据 (1)](defect.md)，对 $\beta=\beta_*-\delta$，
$$
         h_\beta(n)\le C/(\delta n),\qquad
         F_\beta(R)\le C/(\delta R)\quad(R\ge2).
$$
前者只须在 $\beta$ 处单独增加面强 $\delta/2$，由 GKS 仍在无序侧。后者用热核最大值 $C R^{-2}$，这从 $\int e^{-R^2\lambda}d\bar k$ 立即得到。

## 3. 在对数尺度上累积

取 $\delta=e^{-t},\ R=e^{2t},\ 2\le\sqrt r<r<R$。严格热侧的 (5) 在对数区间 $[\sqrt r,r]$ 和 $[r,R]$ 上作平均，得
$$
 F_\beta(\sqrt r)-F_\beta(r)
         \ge c \frac{\log r}{t}\big(F_\beta(r)-F_\beta(R)\big).     \tag{8}
$$

先反设 $H_*>0$。对所有充分大的二幂 $s$，取 $t_s$ 使 $A(t_s)=2s$，可由热侧连续性和严格单调性选取。已知 $t_s\ge 2s-C$。在 (8) 置 $r=e^s,\ t=t_s$，由 (7) 及 $F_\beta(R)\le C e^{-t_s}$，得到
$$
 F_*(e^{s/2})-F_*(e^s)
             \ge c H_*\, s/t_s - C e^{-s/3}.
$$
二幂上望远镜，故 $\sum_s s/t_s<\infty$。而
$$
           \int_{t_s}^{t_{2s}}\frac{A(t)}{t^2}\,dt
                           \le \frac{4s}{t_s}.
$$
这证明 (1)。若沿一列 $t\to\infty$ 有 $A(t)\ge\gamma t-O(1)$，在互离子列的 $[t,2t]$ 上积分即知发散。

若一致有 $A(t)\ge\gamma t-O(1)$，对每个大 $r$ 在 (8) 取 $t=K\log r$，$K>\max(2/\gamma,1)$ 固定。用 (7) 得
$$
             F_*(r)\le \rho F_*(\sqrt r)+C r^{-1/3},
                       \qquad \rho<1.
$$
对 $\log r$ 逐次减半直到固定区间，几何级数或归纳给 $F_*(r)\le C(\log r)^{-a}$，其中 $a>0$ 可取到 $\rho 2^a<1$。由点上盖即得 (2)。

二维谱约束在这里仅用于严格热侧。它不排斥在极限频率零处集中原子，因此需要用单键差给出一段仍贴近阈值态的尺度，才能让 (8) 在越来越大的不交区间上产生矛盾。现有相界斜率只比较两种改键，未给这枚水平键的热连续速度。

