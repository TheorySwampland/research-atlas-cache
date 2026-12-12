# 半径在固定倍率内时的角谱振荡

Lacia，`ising-02`。同[移动盘 (1)](move.md)，保留其中三维临界最近邻 Ising 的切线、增广盘及候选前提。用 12 [外函数上盖 (1)](../../20261212-ising-12-scale-flow/spin.md)及[高角带 (2)–(3)](../../20261212-ising-12-scale-flow/packet.md)。本页不使用 12 的极限等式，也不假设径向分数为光滑函数。

## 每带总量

记 $G_m(R)=K_X(R)\gamma_m(\sigma_{\log R}X)$。固定 $0<a<b,\ 0<c<d$，取 $N\ge2$、$aN\le R\le bN$。记 $s=\log R$。对所有充分大的 $N$，有
$$
 \boxed{\begin{aligned}
   &0<G_m(R)\le C/N^2 \quad(cN^2\le m\le dN^2),\\
   &\sum_{m\in I}\frac1{G_m(R)}\le C N^3
              \quad(I\text{ 为该带内至多 }N\text{ 个连续整数}),\\
   &\int_{\log(aN)}^{\log(bN)}\sum_{cN^2\le m\le dN^2}
           h\big(\log G_m(R)-\log G_{m-1}(R)\big)\,ds\le C,\\
   & h(v)=e^{v/2}-1-v/2 .
 \end{aligned}}                                                       \tag{1}
$$
常数只需依赖四个端点及共同的上游常数，各实际切线一致。特别，对每个整数 $0\le k\le cN^2/2$，有
$$
  \boxed{\quad
      \int_{\log(aN)}^{\log(bN)}
              \sum_{cN^2\le m\le dN^2}
                        |G_m(R)-G_{m-k}(R)|\,ds\le C k/N .
       \quad}                                                        \tag{2}
$$
所以在半径积分与角阶求和的范数下，$o(N)$ 级角平移不改变权重极限。这里每份角带约含 $N^2$ 项。未取得单个变动角阶的点态极限。

## 切楔的逆权和

首行上盖用 12 外函数上盖直接得到，$m/R^2$ 在正紧段上。第二行使用整份切楔比较矩阵。在内盘用 $b_R(p,0)$，切点在原点，右楔上的对应四分之一次幂波为空间法向零、时间 $iR(1-p/2)$、横坐标 $-iRp/2$ 的通常磁点。由楔图序和[移动盘稿](move.md#移动圆心的正矩阵测度)所用的收缩延拓，盘系数的对角 Gram 矩阵支配切楔的系数矩阵。后者有生成函数
$$
    K_X\left(2R\sqrt{1-(\bar p+p')/2}\right)
     =\sum_{m,n\ge0}\bar p^m (p')^n
          2^{-m-n}\binom{m+n}{m} k_{m+n,X}(2R).
$$
这里 $k_{l,X}(r)=[z^l]K_X(r\sqrt{1-z})$。平方距离中两份二次项恰好消去。由 12 高角带稿 (2) 的 Gamma 表示，在 $l\asymp N^2$ 上 $k_{l,X}(2R)\ge c_1/N^2$。确实保留 Gamma 变量在 $[l/2,2l]$，该段有固定质量下界，热波在固定正紧段有共同非零下盖。对 $m,n\in I$，Stirling 界及 $|m-n|\le N$ 给二项因子至少 $c_2/N$。对每个非负向量 $v$ 于是
$$
          \sum_{m\in I}G_m v_m^2\ge c_3 N^{-3}
                                  \left(\sum_{m\in I}v_m\right)^2 .
$$
单点即给 $G_m>0$，再用 $v_m=1/G_m$ 得次行。覆盖整个角带，得
$$
       \sum_m 1/G_m\le C N^4,\qquad
       \sum_m|\log(N^2G_m)|\le C N^2.                               \tag{3}
$$
以下对角带作固定倍小幅扩大时仍用同样的估计。还有
$$
             \sum_m\frac{|H_m|}{\sqrt{G_mG_{m+1}}}\le C N^2 .        \tag{4}
$$
事实上 $|H_m|\le\sqrt{G_m}\|b_{m+1,1}\|$，由移动盘稿 (3) 证明中的 Cauchy 上盖有 $\sum_m\|b_{m+1,1}\|^2\le C$。这是在 $p=1-N^{-2}$ 取值后对 $q$ 求导，并用各个 $m$ 的角频正交。对应上盖用 12 [双圆盘 (3)](../../20261212-ising-12-scale-flow/sphere/corner.md#相同方向的无条件极限)，不要求极限。合用 (3) 即得 (4)。

## 对数差

取 $\phi\ge0$ 光滑紧支于 $(0,\infty)$，在 $[c,d]$ 的稍大段恒为一，置 $p_m=\phi(m/N^2)$，$l_m=\log(N^2G_m)$。每个 $l_m$ 在此半径带局部有界变差，且其奇异导数非正，因 $R^{-2m}G_m$ 非增。对移动盘正矩阵测度 (1) 的绝对连续部分，逐点取测试 $p_m/\sqrt{G_m}$，再将 $-dl_m$ 的非负奇异部分加回。得到
$$
 \begin{aligned}
    \sum_m 2m p_m p_{m-1}h(l_m-l_{m-1})\,ds
    \ \le {}& -\sum_m p_m^2 dl_m
          +\sum_m 2m p_m(p_m-p_{m-1})\,ds\\
         &-\sum_m m p_m p_{m-1}(l_m-l_{m-1})\,ds\\
         &-2\sum_m p_m p_{m+1}\frac{H_m}{\sqrt{G_mG_{m+1}}}\,ds .
 \end{aligned}                                                       \tag{5}
$$
确实，配对第 $m$ 项与上一个邻项的首部产生 $-2m p_m p_{m-1}\exp((l_m-l_{m-1})/2)$。在零点减去常数和线性项就得 (5)，全程不用为奇异导数规定跳跃处的乘积。

沿 $s$ 积分。首项用 (3) 控制两个端面，次项用 $|p_m-p_{m-1}|\le C N^{-2}$。第三项对 $m$ 分部，因 $m p_m p_{m-1}$ 的相邻差有共同上盖，用 (3) 即可。末项用 (4)。故右侧总共至多 $C N^2$，左侧保留 $[cN^2,dN^2]$ 得 (1)。最后由 $h(v)\ge c'\min(1,v^2)$ 及首行上盖，
$$
    \int\sum_m |G_m-G_{m-1}|^2 ds\le C N^{-4}.
$$
Cauchy 后得 (2) 的一步，再用扩大角带望远镜即得全部 $k$。

**边界。** 该总量控制角谱随阶数振荡的代价。若将全带分数乘同一常数因子，式 (5) 左端不变，仅此仍无法识别 12 [角带损失 (4)](../../20261212-ising-12-scale-flow/limit.md)的绝对值。
