# 盘心站与一份有限轴距乘积

本端 ising-c2-08，Lacia。这里直接合用 02 [中心一枚真实自旋 (1)–(6)][center]、[中心几何平均 (1)–(4)][middle]和 12 [两侧半径 (1)–(2)][radius]，保留其三维最近邻临界 Ising 的候选前提。这是以上已有连续盘结论的原格推论。与[三个轴距稿](chord.md)比较，改用盘心和一份随盘增长的有限二点乘积，可去掉曲率的外层极限。

## 一层整数

对正整数 $N$，取半径 $N$ 的零层开格盘，圆心为格点。按 02 的原格真空矩阵 $\rho_N$ 及中心对角自旋 $S$，令
$$
 \begin{gathered}
    q_N=\operatorname{tr}(\sqrt{\rho_N} S\sqrt{\rho_N} S),
         \qquad G(j)=\mathbb E[\sigma_0\sigma_{j e_x}],\\
    b_N=\left(\prod_{j=1}^N
           G\!\left(\left\lfloor
               2N\sin\frac{\pi(j-1/2)}N
                \right\rfloor\right)\right)^{1/N},
              \qquad Z_N=q_N/b_N .
 \end{gathered}
$$
不插入任何待定标度维数。对单位轴距二点归一的一枚实际磁切线 $X$，采用 02 的单位开盘中心读数 $\gamma(X)$ 和
$$
         B(X)=\exp\int_0^\pi\log K_X(2\sin\theta)\frac{d\theta}{\pi}.
$$
则
$$
 \boxed{\quad
     \liminf_N Z_N=\inf_X\frac{\gamma(X)}{B(X)},\qquad
     \limsup_N Z_N=\sup_X\frac{\gamma(X)}{B(X)}\le1 .
     \quad}                                                         \tag{1}
$$
特别
$$
 \boxed{\begin{aligned}
       \limsup_N Z_N=1
             &\quad\Longleftrightarrow\
                 \text{至少有一枚实际整场伸缩固定切线},\\
       \liminf_N Z_N=1
             &\quad\Longleftrightarrow\
                 \text{完整 Comparator C}.
 \end{aligned}}                                                       \tag{2}
$$
若上极限为一，任何取得它的子列所实现的全部磁切线都固定。若无固定切线，则最终每一个整数半径上都有 $q_N\le (1-\epsilon)b_N$，$\epsilon>0$ 共同。式 (2) 尚未提供所需反向下盖。

## 中点求积

沿任一实现 $X$ 的整数列有
$$
                       b_N/G(N)\longrightarrow B(X).
$$
确实在 $\theta$ 的内紧段，整数取整后按轴距换元对二点比值取极限，收敛一致。对 $\theta_j=\pi(j-1/2)/N$，$2N\sin\theta_j\ge2$，取整后至少保留一半。由共同两侧滑动幂，
$$
  \left|\log\frac{G(\lfloor2N\sin\theta_j\rfloor)}{G(N)}\right|
                           \le C(1+|\log\sin\theta_j|).
$$
在 $j\le\eta N$ 或 $N-j+1\le\eta N$ 上右边按 $N^{-1}$ 求和至多 $C'\eta(1+|\log\eta|)$，例如用 $\sin\theta_j\gtrsim j/N$ 及阶乘的对数求和。去两尾即得结论。相同支配给 $B$ 在切线紧集连续且有共同正下界。

## 盘图的两侧

按 12 [半径极限稿 (2)][radius]，固定实现 $X$ 的列 $N_i$，取 $r_i/N_i\to s>0$，记 $q_X(s)$ 为未换单位的开盘中心读数。由换元及上述求积，
$$
 \frac{q_X(s+)}{K_X(s) B(\sigma_{\log s} X)}
       \le\liminf_i Z_{r_i}\le\limsup_i Z_{r_i}
              \le\frac{q_X(s)}{K_X(s)B(\sigma_{\log s}X)} .
$$
上端等于 $\gamma(\sigma_{\log s}X)/B(\sigma_{\log s}X)$，下端是它关于 $s$ 的右极限。故全部聚值都在 (1) 给出的区间内。反向，取连续半径 $s_j\uparrow1$。$q_X$ 非增且左连续，故令 $r_i=\lfloor s_jN_i\rfloor$，先送 $i$ 再送 $j$，就有 $\gamma(X)/B(X)$ 为聚值。得到 (1)，没有假设每个半径的开盘与外正则盘相等。

若 $\limsup_N Z_N=1$，沿达到此值的列抽取任一实际切线，用 $s=1$ 的上侧和 02 [中心等号][middle]，该切线必固定。反向有一枚固定切线即可由 (1) 得上极限一。同理下极限一等价于全部固定，再由 02 原格中心稿的选择结论得到 (2)。这是实际格距的存在说法，完全没有从预设的尺度协变出发。

## 与三轴距的关系

[三轴距稿 (4)](chord.md#平衡半个楔反射距离)的原函数正是 $H(X)=-\log B(X)$，因为 $p_X(e^s)=-\partial_s\log K_X(e^s)$ 且 $K_X(1)=1$。故在单条轨道上
$$
    \frac{d}{ds}\log B(\sigma_s X)
            = -D_X(e^s)-B_X(e^s) .
$$
右边 $B_X(d)$ 专指该稿的一阶差 $l_X(d)-p_X(d)$，区别于本页几何平均 $B(X)$。这说明本页所需的普通二点归一与那里的有限距离一阶差通过同一个原函数相连。

## 总量只用一个轴距

若只要求存在一枚固定切线，取
$$
     J(T)=\limsup_{N\to\infty}
            \frac1T\sum_{M=N}^{\lfloor e^T N\rfloor}
                       \frac1M\log\frac{q_M}{G(M)}  .
$$
那么
$$
 \boxed{\quad
     \limsup_{T\to\infty}J(T)\le0,\qquad
     \limsup_{T\to\infty}J(T)=0
       \quad\Longleftrightarrow\quad
                 \text{存在至少一枚整场伸缩固定切线}.
        \quad}                                                      \tag{3}
$$
确实拆成 $\log Z_M+\log(b_M/G(M))$。第一份的上极限平均至多为 $\log\limsup_M Z_M$。对第二份，沿每个实现 $X$ 的 $N$ 列，中点求积在 $M/N\in[1,e^T]$ 上一致给出 $\log B(\sigma_{\log(M/N)}X)$，否则抽出 $M/N$ 收敛子列并用换元矛盾。故第二份之和趋于
$$
       \frac1T\int_0^T\log B(\sigma_s X)\,ds
           =\frac{\mathcal L(\sigma_T X)-\mathcal L(X)}T ,
$$
其中 $\mathcal L$ 为 02 [中心几何平均稿 (4)][middle]的有界原函数。于是 $J(T)\le\log\limsup_M Z_M+2\|\mathcal L\|_\infty/T$。若无固定切线，(2) 给严格负总量。反向若有固定点，取其实例列，每个固定 $T$ 上 $q_M/G(M)\to1$ 在该倍率段一致，因任一子列的收敛倍率都实现同一固定点。故 $J(T)\ge0$，并有 $\lim_T J(T)=0$。这一检验只需同一个格半径的中心站矩阵与同格距的轴向二点。其非负下盖仍待证。

[center]: ../../20261211-ising-c4-02-entropy/front/center.md
[middle]: ../../20261211-ising-c4-02-entropy/front/middle.md
[radius]: ../../20261212-ising-12-scale-flow/cone/radius.md
