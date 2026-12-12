# 首根附近的跨壳衰减与截断宽度

本端 ising-c4-01。候选。沿用[分区稿](local.md)的约定，$F$ 为首根倒数，$G$ 是零场协方差，$K_B(u,v)=-D_uD_v\log M(B)$。本稿的切比雪夫及多项式端点步骤由本端主任务和复核任务各自得到。这里写一条只用[合并前缀](block.md)、09 端[局部指数势][potential]与[首根能量][energy]的推导。

## 结论

$B,u,v$ 为任意非负有界紧支体窗，不要求相互分离。只要求有一枚共同中心 $o$ 使
$$
     \operatorname{supp}u\subset B_r(o),\qquad
     \operatorname{supp}v\subset B_R(o)^c,\qquad R\ge 8r .
$$
球取最大范数。对 $0<\delta\le1/2$ 有
$$
   \boxed{\quad
   F(B)\le1-\delta
    \ \Longrightarrow\
     0\le K_B(u,v)\le
             C\delta^{-4}(r/R)^{c\sqrt\delta}\,F(u)F(v).
   \quad}                                                          \tag{1}
$$
常数只依赖题定模型。这里允许 $u,v$ 都不是 $B$ 的子窗，也不限制任一方差。若在两侧再加总计 $k-2$ 个非负探测窗 $w_i$，则 $-D_uD_v\prod_i D_{w_i}\log M(B)$ 的上盖为 (1) 的右端再乘 $C_k\delta^{2-k}\prod_i F(w_i)$，可将 $c$ 换成 $c/\sqrt2$。的确，各阶虚场导数有非负系数，先归一各 $F(w_i)=1$，把 $B$ 加上 $\delta\sum_i w_i/(2(k-2))$，用首根次可加性与 (1) 即得。零窗可先删去。

取[分区稿 (2)](local.md)的记号，$\lambda_n(f)=1,\ F(f)\le H$。则
$$
    \boxed{\qquad
     \sum_{i\in\mathcal B_l}\alpha(u_i)
            \le C H^2\delta^{-5}\exp(-c\sqrt\delta\,l).
   \qquad}                                                         \tag{2}
$$
特别地，任意中心的首根截断都有
$$
        \sup_i F\left(\sum_{|j-i|\le l}u_j\right)
              \ge\left(1-C\frac{\log^2(2+l)}{l^2}\right) F(f).
                                                                    \tag{3}
$$
取 $H=1$ 即可，无需任何排名或幂和的额外控制。

## 小参数处的幂衰减

以下归一 $F(u)=F(v)=1$，令 $h=B+u+v$。由次可加性 $F(h)\le3$。用[局部衰减稿 (5)–(6)](../walk/attenuation.md#小参数的局部指数势)相同的原格传递，得模型常数 $\tau,c_0>0$，
$$
   \sup_{|z|\le\tau}|K_{zB}(u,v)|
                        \le C(r/R)^{c_0}.                          \tag{4}
$$
此处说明端点并非 $B$ 的子窗时的用法。先用 [09 端 (3)、(7)][potential] 的正系数把左侧上盖至 $K_{\tau h}(u,v)$。在给出切线的格序列上，令 $g_*(s)$ 表示归一后的格二点平方根，$s\asymp2^k$ 以格为单位计，以下所用 $r,R$ 同样换成格单位。对互距在 $s$ 层的两点，虚场核上盖为
$$
       C g_*(s)^2 E_x(k)E_y(k),\qquad
       \sum_{x\in B_{C's}(o)} h_x E_x(k)^2\lesssim 1/g_*(s).
$$
$E$ 是所引稿对 $\tau h$ 的指数势，$h_x$ 为格胞质量。第二式只需先选 $\tau$ 足够小以允许指数加倍，再以固定个数的球覆盖并用该稿 (6)。格能量的统一控制由[固定窗的传递][energy]得到。对有界紧支密度，也可在每次取格极限前先用同一紧支与密度上盖磨光，保留 $r,R$ 的固定倍数距离余量。

这里只出现 $s\gtrsim R$，故两端都在相应的 $B_{C's}(o)$ 中。内腿 $u$ 用 Cauchy 付 $C\sqrt{|u|/g_*(s)}$，外腿 $v$ 付 $C/g_*(s)$，其中 $|u|=\int u$。乘回核因子，几何求和后得 $C\sqrt{g_*(R)|u|}$。固定尺度取格极限，$|u|\le C/g(r)$ 及滑动下幂给 (4)。固定模型上 $g$ 表示该切线的二点平方根。原格与切线的虚参数都可在一枚共同小圆读数，因为固定窗收敛且 $F(h)\le3$。

## 切比雪夫展开的跨壁系数

取 $L=1-\delta/2$。给 $0\le a,b\le\delta/4$，设 $U=B+a u+b v$，有 $F(U)\le L$。选一枚半径在 $[2r,4r]$ 的壁，将 $U$ 分成内外两份 $U_1,U_2$，使
$$
                       G(U_1,U_2)\le C                              \tag{5}
$$
对这些 $a,b$ 同时成立。只需对 $h$ 用[分区稿 (4)–(5)](local.md#选壁)的平均选壁。调整墙的位置不允许分割任一探针，给定支撑条件正好保证这点。

记 $\lambda$ 为合窗倒根表，$\rho$ 为两份的并表。两表的支撑都在 $[0,L]$。对任意二次连续可微函数 $P$ 满足 $P(0)=P'(0)=0$，
$$
       \left|\sum_j P(\lambda_j)-\sum_j P(\rho_j)\right|
             \le \tfrac12\|P''\|_\infty G(U_1,U_2).                \tag{6}
$$
事实上，函数 $x\mapsto\|P''\|_\infty x^2/2\pm P(x)$ 凸且非减，用[全部前缀 (1)](block.md)对这两个函数分别求和即可。也可先用前缀得到每个阈值的正部和有序，再对二阶导数积分。平方和差恰为 (5) 的左边。

取
$$
      z=\frac{2w}{L(1+w^2)},\qquad
      A(w;a,b)=-\log M(zU)+\log M(zU_1)+\log M(zU_2).
$$
对数从原点规定，在 $|w|<1$ 内全纯。单个正倒根 $x$ 对负对数的第 $m$ 个系数是
$$
      [w^m]\big\{-\log(1-z^2 x^2)\big\}
       =
       \begin{cases}
          \dfrac4m\big(T_m(x/L)-T_m(0)\big),& m>0\text{ 偶},\\
          0,& m\text{ 奇}.
       \end{cases}
$$
这里 $T_m(\cos\theta)=\cos(m\theta)$。将 $1\pm z x$ 的分子分解成两枚线性因子即可。因平方和有限且无高斯余项，可逐项求和。用区间 $[-1,1]$ 上 Markov 多项式不等式两次，$\|T_m''\|_\infty\le m^4$。故由 (5)–(6)，
$$
                \sup_{0\le a,b\le\delta/4}
                       |[w^m]A(w;a,b)|\le C m^3 .                 \tag{7}
$$
这一估计不含 $V(U)$。

## 探测强度与圆盘半径

原点的负对数级数按总次齐次，$z(w)$ 从一次开始，故 $[w^m]A$ 关于 $(a,b)$ 是总次至多 $m$ 的多项式。在正方形上对两个方向各用一次 Markov 不等式，即使在角点 $(0,0)$ 也有
$$
    \left|[w^m]\left(z(w)^2 K_{z(w)B}(u,v)\right)\right|
                                  \le C\delta^{-2}m^7.             \tag{8}
$$
确实，混合导数消去单侧的两项，且 $z$ 不随 $a,b$ 变化。先在原点附近求导即可，左侧函数在整个单位圆盘内全纯。此步避开了在 $B$ 未覆盖探针支撑时对复探测强度的限制。直接用下文的小圆和大圆系数分段可得 (1) 中 $\delta^{-4}$ 换成 $\delta^{-6}$ 的版本。

为节省两次幂，用复核任务提出的四次差。记 $q=\delta/4$，
$$
       D(w)=A(w;q,q)-A(w;q,0)-A(w;0,q)+A(w;0,0).
$$
各内外单边项完全相消，所以
$$
       D(w)=z(w)^2\int_0^q\int_0^q K_{z(w)(B+a u+b v)}(u,v)\,da\,db.
$$
式 (7) 给 $|[w^m]D|\le C m^3$。

取固定小圆 $|w|=\sigma$ 使 $|z(w)|\le\tau$，由 (4) 的证明，背景场在 $B$ 与 $h$ 间时同样适用小圆上盖，故 $D$ 的同一系数还至多为 $C\sigma^{-m}(r/R)^{c_0}$。在
$$
          w_0=\frac{L}{1+\sqrt{1-L^2}},\qquad z(w_0)=1,\qquad
          1-w_0\asymp\sqrt\delta
$$
处求和。令 $N=\lfloor c_1\log(R/r)\rfloor$，其中 $c_1$ 充分小。前 $N$ 项至多 $C(r/R)^{c_0/2}$。后续项由 (7) 上盖于
$$
   C\sum_{m>N}m^3 e^{-c\sqrt\delta m}
                     \le C'\delta^{-2}e^{-c'\sqrt\delta N}.
$$
由虚场导数的系数正性，$D(w_0)\ge q^2 K_B(u,v)$，得到 (1)。

## 施于全部壳

对每个 $i\in\mathcal B_l$ 直接令 $B=\sum_{|j-i|\le l}u_j$，余下各壳为外片，无需再选壁。由[分区稿 (1)](local.md)与 (1) 得
$$
   {\bf1}_{i\in\mathcal B_l}\sqrt{\alpha(u_i)}
       \le CH\delta^{-2}\sum_{|i-j|>l}
                 e^{-c\sqrt\delta |i-j|}\sqrt{\alpha(u_j)} .
$$
卷积核的一次范数除去前置因子至多 $C\delta^{-1/2}e^{-c'\sqrt\delta l}$。取二次范数平方即得 (2)。对第一根取 $\delta=A\log^2(2+l)/l^2$，常数 $A$ 充分大且 $l$ 足够大时右边严格小于一。其余 $l$ 放大常数，得 (3)。

(3) 控制一个中心下的相对径向宽度。若要同时在许多不同中心截断，仍须控制被舍去部分的法向总权与多次改变窗后的误差。

[potential]: ../../20261211-ising-c4-09/radius.md
[energy]: ../../20261211-ising-c4-09/limit.md
