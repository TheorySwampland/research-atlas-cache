# 三次取样给双点距离的质量下界

Lacia。用[距离稿](cusp.md)的逐份无原子和内部质量型，仍为同一枚实际切线的翻号偶空间。这个估计可用于任意 $v\in\operatorname{Dom}M^2$，不要求调和性。以 $E$ 表 $v$ 给出的未归一谱积分。$p$ 为去质心后的条件概率，同一谱点上取三份样本。

## 固定窗

取 $0\le f\le1$ 光滑紧支，在开区间 $I$ 恒一，$J\Subset I$ 为有内点的闭区间。置
$$
  C=\tfrac12\int f(x)f(y)|x-y|\,dp(x)dp(y),\qquad
  B_R=\|M^2(R^2+M^2)^{-1/2} C v\|.
$$
则对充分小的 $h>0$，
$$
  \boxed{\quad
   E\int_{x\in J}p([x-h,x+h])^2\,dp(x)
          \le C_{f,J}\big[B_{1/h}^2+
                       h(\|v\|^2+\|v\|\,\|M^2v\|)\big].
       \quad}                                                        \tag{1}
$$
特别，若 $\sup_{x\in J}p([x-h,x+h])$ 达到某个固定正数，就要在右端付与该正数三次方同阶的代价，只需先把 $J$ 在 $I$ 内稍扩大。其余质量可以任意分布。在 (1) 中没有先把整份概率限制到两位置管。

## 截断距离和有序三点

取 $g\in C_c^\infty(I)$，$0\le g\le1$，在 $J$ 的一份邻域内恒一。取
$$
 \begin{aligned}
   A_h&=-\tfrac12\iint g(x)g(y)(h-|x-y|)_+\,dp(x)dp(y),\\
   T_h&=\int_{x<t<y<x+h} g(x)g(y)\,dp(x)dp(t)dp(y).
 \end{aligned}
$$
记 $\Gamma$ 如距离稿。逐谱点有
$$
 \boxed{\begin{aligned}
    |\Gamma(A_h,C)-2T_h|&\le C_g h,\\
    \Gamma(A_h)+h^{-2} A_h^2&\le C_g(T_h+h).
 \end{aligned}}                                                      \tag{2}
$$
第一式用[距离稿 (2)](cusp.md)中的 $d_p$。$A_h$ 的一阶变分的空间导数为
$$
       a(x)=g(x)\!\int_{|x-y|<h}g(y)\operatorname{sgn}(x-y)\,dp(y)
                                                     +O_g(h).
$$
第一项的 $p$ 均值为零。故协方差主项为
$$
   \tfrac12\iint_{|x-y|<h}g(x)g(y)\operatorname{sgn}(x-y)
                       (d_p(x)-d_p(y))\,dp(x)dp(y).
$$
在权非零处，符号乘差是两点之间开区间内质量的两倍。两种次序合并得到 $2T_h$。普通范数和一次图的逼近与距离稿相同。无原子使 $x=y$ 及 $|x-y|=h$ 都可以在一阶梯度中略去。

第二式右端只需控制
$$
             \int_{\operatorname{diam}(x_1,x_2,x_3)\le2h}
                   g(x_1)^2g(x_2)g(x_3)\,dp^{\otimes3} .
$$
这是把 $a(x)$ 主项取平方、把 $A_h/h$ 先对第一点用 Cauchy 得到的共同上盖。将实轴划成宽 $h/2$ 的半开格 $I_j$，设 $m_j=p(I_j)$，$g_j=\inf_{I_j}g$。上述三点只落在相距至多五格的格中，权至多是这几格中任一份 $g_j^2+C_g h$。三格质量的积用三次幂均值上盖，于是总费用至多
$$
                 C\sum_j g_j^2 m_j^3+C_g h
                    \ \le\ 6C T_h+C_g h .
$$
末步把每一格中的三点排序。这里也用了无原子。相同的分格上盖表明 (1) 左边逐份被 $C T_h$ 控制，因为涉及的格子连同全部邻格都在 $g=1$ 内。

## 留在一次质量图

写 $P=E T_h$，$L=\|v\|^2+\|M^2v\|\|v\|$。由质量型、(2) 及 $|A_h|\le h/2$，
$$
   \begin{aligned}
   2P&\le \Re\langle M A_h v,M Cv\rangle +O_{f,g}(hL),\\
   \|(M^2+h^{-2})^{1/2}A_hv\|^2
                &\le C_{f,g}(P+hL).
   \end{aligned}
$$
第一式把两份导数移给 $v$ 后只余 $\Re\langle M^2v,A_h C v\rangle$。对交叉项在谱上插入第二行平方根和其逆，得 $P\le C_{f,g} (B_{1/h}\sqrt{P+hL}+hL)$。用平方配方即得 (1)。

## 与单团下盖的接口

令 $\delta_+=\beta-\tfrac12$，$\beta<3/4$ 为磁上幂。只要上述固定 $v$ 在 $J$ 内满足
$$
 E\mathbf1_{\{\exists x\in J:\ p([x-h,x+h])\ge c_0\}}
                     \ \gtrsim\ 1/(h K_X(h)),\qquad c_0>0 ,
                                                                    \tag{3}
$$
就得到
$$
       \boxed{\quad
          \liminf_{R\to\infty}\sqrt{K_X(1/R)/R}\, B_R>0,\qquad
          \int_1^T R^{2\delta_+}B_R^2\,d\log R\ \gtrsim\ \log T .
              \quad}                                                \tag{4}
$$
确实 (1) 用 $2h$ 及扩大后的 $J$，而 $B_{1/(2h)}\le2 B_{1/h}$。滑动上幂给 $1/(h K_X(h))\gtrsim h^{2\delta_+}$，正好吸收 (1) 的一次误差。于是固定迹波上的临界质量阶可从双团所需的 $2\beta$ 降为 $1+\delta_+=\beta+1/2<5/4$。对一般 $v$，(3) 是额外输入。对[距离稿](cusp.md)的 $v=J_\ell F(M)$，若线段内部缺陷不恒为零，则 02 [单团 (1)、(3)、(6)][cluster]（d1bd06d1）已把[选带 (5)][one]与[内段一次转移 (2)](interior.md)对接，给出 (3)。具体取正位置在 $J$ 内部，另一位置足够远，使两点的真长度超过 $F$ 所需的稳定门槛。再取充分小的固定 $W_2$ 邻域，其内 $v=-2Z$。本结论保留 02 的候选前提。故[距离稿](cusp.md)第一种选择在 (1) 中的 $\theta$ 可换为 $\delta_+$。

[cluster]: ../../20261211-ising-c4-02-entropy/vertex/cluster.md
[one]: ../../20261211-ising-c4-02-entropy/infinite/selection.md
