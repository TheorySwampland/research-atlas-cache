# 缩小片的最高投影在算子范数中恢复 Appell 磁乘积

采用[联合预测](predict.md)的输入，取单条切线的平面实 Hilbert 空间 $\mathcal H=L^2(\pi)$。本页不要求尺度律。对固定 $n$ 取 $n$ 个两两正距的有界开方块 $O_i$，$O=\prod_i O_i$。对 $x=(x_i)\in O$，在每个 $x_i$ 取半径 $h$ 的开盘，$h$ 充分小。记 $\Pi_{x,h}$ 为只读这些盘且正交于一切真子组读数的投影，定义见[联合预测稿](predict.md)。该投影完全由各局部条件期望决定。

在一点 $z$ 取[联合预测稿 (2)](predict.md)的 $\ell_{z,h}$，统一用以 $z$ 为基点平移同一枚标准远窗，令

$$
         c_h=\|\ell_{z,h}\|_2\asymp d_h=1/g_X(h).
$$

每个 $\ell_{z,h}$ 只需本盘与其固定远窗的配对。不同中心的远窗可相交，单盘秩一证明中远窗只与本盘分离。$c_h$ 与 $z$ 无关。

**命题。** 记 $W_n$ 为磁场的 Appell 乘积，即对点标签作形式展开
$$
    W_n(x)=
     [s_1\cdots s_n]\,
       \frac{\exp\{\sum_i s_i X(x_i)\}}
                         {E\exp\{\sum_i s_i X(x_i)\}} .
$$
点表达式只在分离矩或涂抹下使用。记 $W:L^2(O)\to\mathcal H$ 为 $W H=\int H(x)W_n(x)\,dx$。则 $W$ 紧，并对任意 $H\in L^\infty(O)$，在算子范数中有

$$
     \boxed{\quad
        c_h^{-2n}\int_O H(x)\Pi_{x,h}\,dx
                              \longrightarrow W M_H W^* .
            \quad} \tag{1}
$$

误差对 $\|H\|_\infty\le1$ 一致，$M_H$ 为 $L^2(O)$ 的乘法。下文悬空的范数一律为 Hilbert 或算子范数。积分可用弱积分定义。投影族强可测，因各局部 $L^2$ 子空间由固定盘内的可数柱函数平移后生成，用有限子族 Gram–Schmidt 和强极限求出正交投影。真子组的和同样处理，再将两个嵌套投影相减。

## 乘积和协方差核

先取分离方块上的光滑乘积测试定义 $W$，用形式式中实际有限个磁乘积和矩。其 Gram 核为
$$
      A_n(x,y)=E[W_n(x)W_n(y)]
       =[s_1\cdots s_n t_1\cdots t_n]\,
       \frac{E\exp\{\sum s_i X(x_i)+\sum t_jX(y_j)\}}
            {E\exp\{\sum s_i X(x_i)\}\,E\exp\{\sum t_jX(y_j)\}} .
 \tag{2}
$$

写 $r_i=|x_i-y_i|$。因不同方块正距，[滑动幂与 Wick 界][main]给
$$
                            |A_n(x,y)|\le C\prod_i r_i^{-2\beta},
                       \qquad\beta<3/4 .
 \tag{3}
$$
在各项积中每个标签只出现一次，故同一 $r_i$ 不需支付两次。这个核在每个变量有一致的可积行和。略去 $\min r_i\le\delta$ 的核为 Hilbert–Schmidt，略去部分算子范数至多 $C\delta^{2-2\beta}$。因此 $W$ 延为有界算子，$A=W^*W$ 紧，$W$ 也紧。对离全部中心有正距的读数 $F$，$(W^*F)(x)$ 是 $\kappa(F;x_1,\ldots,x_n)$，可按[联合预测稿](predict.md)的固定壳上条件均值取点或取平滑极限。在下文识别时只需 $F$ 是面磁多项式，此时由分离矩及 Wick 上盖直接得到。

## 两个局部空间的夹角

为 $x$ 的 $n$ 盘写边际积 $\mu_x$、实际密度 $p_x$。若 $f$ 在 $\Pi_{x,h}$ 的值域，表示成盘记录的函数，则 $f p_x$ 对 $\mu_x$ 中每一坐标积分为零，且

$$
                     \|f p_x\|_{L^2(\mu_x)}\le C\|f\|.
$$

确实，$f$ 与每个真子组函数正交，而 $p_x$ 一致有界。令
$$
 u_{x,h}=\frac{\prod_i\ell_{x_i,h}}{p_x},\qquad
 b_{x,h}=u_{x,h}/\|u_{x,h}\|.
$$
这属于同一值域，且 $\|u_{x,h}\|=(1+O(d_h))c_h^n$，由 $p_x=1+O(d_h)$。

有以下两式，第二式在 $\min_i r_i\ge\delta>0$ 上一致。

$$
 \begin{aligned}
   c_h^{-2n}\|\Pi_{x,h}\Pi_{y,h}\|
                              &\le C\prod_i r_i^{-2\beta}, \tag{4}\\
   c_h^{-2n}\Pi_{x,h}\Pi_{y,h}
               &= A_n(x,y)\,|b_{x,h}\rangle\langle b_{y,h}|+o(1).
                                                          \tag{5}
 \end{aligned}
$$

先证 (5)。全部 $2n$ 盘均有固定正距。记其联合密度相对 $2n$ 份边际的乘积为 $p_{x,y}$，另令 $Q_x,Q_y$ 为各自独立积下逐变量去均值的投影。在 $f\in\operatorname{ran}\Pi_{x,h}$、$k\in\operatorname{ran}\Pi_{y,h}$ 的配对中，以独立积测度写成
$$
  E[f k]=
  \int (f p_x)(k p_y)\, Q_xQ_y\!\left(\frac{p_{x,y}}{p_x p_y}\right)
                                              \,d\mu_x\,d\mu_y .
$$

用[联合预测稿 (3)–(5)](predict.md)的有限次数展开，同时对两个倒数作到次数 $2n$。缺任何一个标签即消失，标签全部出现却有重复则是 $O_\delta(d_h^{2n+1})$。各标签恰一次的项对应 (2) 的分子与两分母，首项为
$$
      A_n(x,y)\prod_i\ell_{x_i,h}\ell_{y_i,h}
                                    +o_\delta(d_h^{2n})
$$
且余项按上确界计。因为各磁点在固定分离紧集上，换窗到点一致成立。又 $\int f p_x \prod_i\ell_{x_i,h}\,d\mu_x$ 与 $\langle f,u_{x,h}\rangle$ 的差为 $O(d_h c_h^n)\|f\|$，由 $p_x-1$ 的上盖。对 $y$ 同理。故得 (5) 的算子范数结论。

再证 (4)。取固定小 $a>0$ 小于方块间距的十分之一，$I$ 为 $r_i\ge C_0 h$ 的标签，其余记为 $J$。对 $i\in I$，绕 $x_i,y_i$ 各取半径 $\asymp a\wedge(r_i/10)$ 的开壳，彼此不交，$C_0$ 充分大。给定这些壳及 $J$ 中全部记录，$I$ 的 $2|I|$ 片条件独立。对单一边际的条件密度为 $1+\delta_i$，在两端各有
$$
               |\delta_i|\le C d_h r_i^{-\beta}.
$$
这是[任意图样比较][mix]和滑动幂。条件积分 $x$ 端的 $f$ 时，先写成 $(fp_x)/p_x$，对 $I$ 用逐变量中心化。将 $1/p_x$ 依[联合预测稿 (4)](predict.md)按 $p_x-1$ 展开到 $n$ 次，该稿中的 $p_x$ 只涉及一组 $n$ 个固定正距的小片。于是
$$
   \left\|Q_I\left(p_x^{-1}\prod_{i\in I}(1+\delta_i)\right)\right\|_\infty
                          \le C\prod_{i\in I}d_h r_i^{-\beta}.
$$
确实每个 $I$ 的标签至少出现一次，在 $p_x$ 里需付 $O(d_h)$，在相应 $\delta_i$ 里需付 $O(d_hr_i^{-\beta})$。因 $r_i$ 有统一上界，前者可同样上盖。未展开的余项 $O(d_h^{n+1})$ 亦足够。故条件均值绝对值至多为这个乘积乘上按 $I$ 边际积积分的 $|f p_x|$。$y$ 端同理，再取期望用 Cauchy。只需各自 $J$ 的边际对边际积有固定密度上界，不需要两端 $J$ 同时有密度。于是
$$
       |E[f k]|\le C\|f\|\|k\|\prod_{i\in I}d_h^2 r_i^{-2\beta}.
$$
对 $i\in J$ 用 $1\le C d_h^2 r_i^{-2\beta}$ 即得 (4)。这一点允许两枚近盘重叠。

## 合成算子

定义 $V_h:\mathcal H\to L^2(O;\mathcal H)$，$(V_h f)(x)=c_h^{-n}\Pi_{x,h}f$。另设 $U_h:L^2(O)\to L^2(O;\mathcal H)$ 是等距 $u\mapsto b_{x,h}u(x)$。由 (4)、(5)，有
$$
                         \|V_h V_h^*-U_h A U_h^*\|\to0 .
 \tag{6}
$$
事实上左边积分核之差在远离对角处一致趋零，在其余部分以 (3)、(4) 的可积核作 Schur 上盖，先固定 $\delta$ 再令它趋零。故 $V_h$ 一致有界。记 $R_h=V_h^*U_h$，则
$$
                \|R_h^* R_h-A\|\to0,\qquad
                     \|V_h-U_h R_h^*\|\to0 . \tag{7}
$$
第二式把 (6) 两边压到 $U_h$ 值域的正交补。

为证 $R_h\to W$，先证弱算子收敛。若 $F$ 是面磁多项式且支撑与各中心 $x_i$ 拉开固定正距，则
$$
                 (R_h^* F)(x)
                     =c_h^{-n}\langle b_{x,h},F\rangle
                      =\kappa(F;x_1,\ldots,x_n)+o(1)
 \tag{8}
$$
一致成立。这是[联合预测稿 (5)](predict.md)与 $u_{x,h}$ 配对，公式仅用 $F$ 与各中心分离，不要求 $F$ 线性。固定的各阶矩也可用同一壳的分隔和 Wick 上盖确认。

取消分离时，取 $F=\prod_{j=1}^m X(f_j)$，先取有界紧支窗，并与 $H\in L^\infty(O)$ 配对。沿各方块按边长 $\epsilon$ 切格，把落在各中心格块 $C_i$ 的 $x_i$ 归一组。在此组把每个 $f_j$ 切掉全部 $C_i$ 的三倍邻域，再用 (8)。切除的误差在 $R_h$ 与 $W$ 上都一致小。具体展开差值，每一项有 $k\ge1$ 个因子限于某个 $3C_i$，涉及 $l\le k$ 个不同 $i$。不同 $O_i$ 的小格邻域互不相交，只须 $\epsilon$ 充分小。限制后的磁乘积 $L^2$ 范数由 Wick 和 Hölder 至多 $C\epsilon^{k(2-\beta)}$。对于这项只需分组所涉及的 $l$ 个格，其他变量的格限制可求和恢复。每组的 $H$ 限制有 $L^2$ 范数 $O(\epsilon^l)$。按 $\|R_h\|+\|W\|\le C$，加总 $O(\epsilon^{-2l})$ 组的费用为 $O(\epsilon^{k(2-\beta)-l})=o(1)$。切窗用有界指示亦可，由固定正距和均方逼近。于是对全体面磁多项式有配对收敛，由稠密性及一致上盖得到 $R_h\to W$ 弱算子收敛。

现由 (7) 和 $A=W^*W$ 知 $R_h$ 逐向量强趋 $W$。给小 $\epsilon>0$，取 $A$ 的有限秩谱投影 $P$，使 $\|(1-P)A(1-P)\|<\epsilon^2$。则 $\|R_h(1-P)\|$ 的上极限至多 $\epsilon$，$\|W(1-P)\|\le\epsilon$，而 $\|(R_h-W)P\|\to0$。因此有算子范数收敛。最后 (1) 左边是 $V_h^*M_H V_h$，由 (7) 及 $U_h^*M_H U_h=M_H$ 得证。

[main]: ../../20261211-tangent-uniqueness/ATTEMPT.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
