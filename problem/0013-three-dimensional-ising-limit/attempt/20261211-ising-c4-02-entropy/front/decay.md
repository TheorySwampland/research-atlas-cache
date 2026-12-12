# 无原子给变动切线上的强振荡衰减

Lacia，`ising-02`。模型同[原子排除](../infinite/atom.md)。本页采用其[完整扇区前提](../infinite/scope.md)、[内部型 (1)](../review/internal.md)、[有界位置强连续 (1)](../infinite/operator.md)及[公用测试约定](../infinite/weak.md#结论及收敛约定)。06 [质量分辨 (1)–(3)](../../20261211-c4-06-exterior-response/scalar/mass.md)已给单个固定空间的质量极限。本页允许所有输入随切线强变化，使用同一速度型与变动谱上的一次分部。未得速度幂。

## 结论

取轴距一二点为一，$X_i\to X$ 是任一实际切线列，$\xi_i\to\xi$ 强，均在光向动量 $b>0$ 的部分。内部算子在外坐标上张量恒等。写 $p$ 为每份谱点的内部位置概率，$G_i(f)=\mu_{X_i}(f)$。若 $|q_i|\to\infty$，则
$$
         \boxed{\qquad
            \|G_i(e^{iq_i x})\xi_i\|\ \longrightarrow 0 .
          \qquad}                                                    \tag{1}
$$
不用对 $q_i$ 或切线作平均。允许把相位乘以趋于固定函数的一致有界、局部一致收敛的连续窗。更一般地，固定 $n$，$\boldsymbol q_i\in\mathbb R^n$，$|\boldsymbol q_i|\to\infty$，对任何固定有界连续 $a$，
$$
     \left\|
      \left(\int a(\mathbf x)e^{i\boldsymbol q_i\cdot\mathbf x}
                                  dp^{\otimes n}(\mathbf x)\right)
                           \xi_i\right\|\longrightarrow0 .            \tag{2}
$$
括号内表示在第 $i$ 份内部交换谱上的标量乘子。特别在任意强紧的测试族上一致。不能换成算子范数收敛。

## 一次分部

写 $M_i$ 为内部质量。对每个固定有界连续的质量谱函数及强列，其作用仍强收敛。可先用时空平移特征函数的收敛与连续函数演算，再对谱尾用紧性。因而可在 (2) 先给 $\xi_i$ 乘固定光滑紧质量窗，令 $M_i^2\xi_i$ 也强收敛，末了由 (2) 所用乘子的共同上盖去窗。

在一份空间中，令 $H=M^2$，写 $\Gamma(F,G)=[F,[H,G]]/2$。对自伴的光滑实位置乘子，用 (1) 所引的内部型和 06 质量稿的乘积法则，
$$
 \begin{aligned}
   \|MF\xi\|^2
      &=\Re\langle H\xi,F^2\xi\rangle+\langle\xi,\Gamma(F,F)\xi\rangle,\\
   \langle\xi,\Gamma(F,G)\xi\rangle
      &=\Re\langle MF\xi,MG\xi\rangle-\Re\langle H\xi,FG\xi\rangle .
 \end{aligned}                                                       \tag{3}
$$
取 $F=\int f(\mathbf x)\,dp^{\otimes k}$，$f$ 实光滑紧支，$G=\mu(g)$，$g$ 实光滑紧支。则
$$
       \Gamma(F,G)
       =\int\sum_j\partial_j f(\mathbf x)
             (g'(x_j)-p(g'))\,dp^{\otimes k}(\mathbf x).
$$
一般 $f$ 先在一阶一致范数中以有限个分离变量和逼近，质量图收敛由 (3) 和 $\Gamma(F,F)\le k^2\|\nabla f\|_\infty^2$。对固定 $g$，$M_iG_i(g)\xi_i$ 强收敛。确实 $G_i(g)\xi_i$ 强，乘 $M_i$ 后用光滑质量窗测试有弱极限，范数由 (3) 和固定位置乘子的强连续性收敛。

反之若 $f_i\to0$ 一致，且一阶导数有统一上盖，则 $M_i F_i\xi_i$ 弱趋零。由 (3) 可知有界，测试用相同的质量截断即可。于是
$$
                     \langle\xi_i,\Gamma(F_i,G_i(g))\xi_i\rangle
                                  \longrightarrow0 .               \tag{4}
$$
分实、虚部后可对复 $f_i$ 线性使用 (4)，未要求 $H_i G_i(g)\xi_i$ 有界。

## 远离重合点和靠近重合点

展开 (2) 左边的平方，得 $k=2n$ 的积分。相位向量 $Q_i=(\boldsymbol q_i,-\boldsymbol q_i)$ 的分量和为零。令
$$
      \lambda_i(d\mathbf x)
           =\langle \xi_i,p^{\otimes k}(d\mathbf x)\xi_i\rangle .
$$
由有限个固定位置乘子的强连续性，$\lambda_i$ 弱收敛于极限空间同一定义的 $\lambda$。确实在紧盒内分离变量积稠密，各一维边际紧给整体紧性。由[原子排除 (1)](../infinite/exclude.md)，$\lambda$ 对任意 $x_j=x_l,\ j\ne l$ 的质量为零。

沿任一子列可再取 $j$ 固定、$|(Q_i)_j|\ge |Q_i|/\sqrt k$。在各坐标落在两两分离区间的开矩形上，取任意实光滑紧支 $\chi$，选 $g$ 在第 $j$ 段导数为一，在其它段导数为零。取
$$
                f_i(\mathbf x)=\chi(\mathbf x)
                      e^{i Q_i\cdot\mathbf x}/(i(Q_i)_j).
$$
代入 (4)。落在 $\chi$ 的导数只付 $O(1/|Q_i|)$，落在相位的各项中 $p(g')$ 的系数恰为零，故
$$
               \int\chi(\mathbf x)e^{i Q_i\cdot\mathbf x}
                                    d\lambda_i(\mathbf x)\to0 .
$$
在任意给定精度可先舍去一个大盒外及重合面的闭窄带，费用由弱收敛和极限无原子控制。剩余紧集取有限个上述矩形的分割，光滑逼近连续振幅即可。故平方趋零，证 (1)–(2)。

## 两项应用

对支在正 $b$ 带上的强收敛且 $M_i^2\xi_i$ 强收敛的列，任取固定实 $f\in C_c^\infty$，令
$u_i=G_i(f\cos(q_i x))\xi_i,\ v_i=G_i(f\sin(q_i x))\xi_i$。有
$$
  \begin{aligned}
     \|u_i\|+\|v_i\|&\to0,\\
     q_i^{-2}(\|M_i u_i\|^2+\|M_i v_i\|^2)
                      &\to\langle\xi,\mu_X(f^2)\xi\rangle .
  \end{aligned}                                                       \tag{5}
$$
第二式由 (3) 分实部计算，主项为 $\mu_i(f^2)-|\mu_i(f e^{iq_i x})|^2$ 的期望，余项 $O(|q_i|^{-1})$。故任一固定 $M_i\le L |q_i|$ 的带都不贡献 (5) 第二式的极限。对固定 $X$，这是 06 [无穷质量比](../../20261211-c4-06-exterior-response/scalar/mass.md#能量权和无穷远点)的同类现象。

其次保留 06 [逐起点 (1)](../../20261211-c4-06-exterior-response/invariant/orbit.md)所列的**非零缺陷和穿孔临界上盖**。令 $K$ 为该稿的短距聚点集，$Y^{[q]}$ 表缩短长度单位至 $1/q$，$c_j$ 是[低带磁系数](coefficient.md)。则其逐起点结论可改为
$$
                \boxed{\quad \lim_{j\to\infty}
                               \sup_{Y\in K}|c_j(Y)|=0 .\quad}       \tag{6}
$$
确实取 $q=\sqrt j$，对变化的 $Y$ 用 06 稿 (3) 的统一截断误差。每个固定长度截断 $R$ 的配对向量范数至多 $C R^\delta$，不用它随 $Y$ 强变化。另一槽的
$J_Y[(1+N^2/j)^{-j}]$ 可在普通范数中一致换成 $J_Y e^{-N^2}$。这族波乘固定单位外波后强紧，由[单磁质量带](coefficient.md)的共同连续性及指数尾，亦可用 06 稿 (3) 前的换元。故 (1) 直接给这一槽乘 $\mu_Y(\cos(qx))$ 后在 $Y$ 上一致趋零。先令 $j\to\infty$ 再令 $R\to\infty$，由 $C_v\ne0$ 得 $c_j(Y^{[q]})$ 一致趋零。最后 $K$ 在每个固定倍率下满射不变，证 (6)。这里仍然没有一般穿孔临界上盖。

主要版本为原子结论 `66b1f3d27c40`、连续性 `b5d5703e0595`、内部型 `117ab71c6d9a`、06 质量稿 `c30e5fffc10c`。
