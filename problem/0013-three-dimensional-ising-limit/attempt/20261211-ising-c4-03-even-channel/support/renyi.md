# 真面条件密度的两种 Rényi 二阶型

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[单面纤维 (1)–(3)](fiber.md)及其候选前提。固定一个圆盘、一个非零三次相容标量外响应 $H$ 及一条实际切线。下文只用有限矩阵的二阶导数与正项求和，**不假设** $\rho_e+tD_e$ 在任何非零实区间上为正。事实上[无限指数](index.md)排除了这一前提。记 $d_e=\operatorname{tr}D_e$，取归一化的一阶方向

$$
               Z_e=D_e-d_e\rho_e,\qquad \operatorname{tr} Z_e=0.
$$

以下省略下标 $e$，所有平均都在最后按环带律 $\pi(de)$ 取。$r$ 为内盘半径。

## 结论

在 $\rho$ 的任意递增穷尽特征基的有限截断上，把 $\rho,Z$ 同时双边压缩。对每个截断单独在零附近计算下列两个普通实函数的二阶导数，再让截断趋于无穷，记结果为 $I_\alpha$ 与 $\widetilde I_\alpha$。

$$
 \begin{aligned}
  P_\alpha(t)&=\frac{\operatorname{tr}[(\rho+tZ)^\alpha\rho^{1-\alpha}]
                                  -\operatorname{tr}(\rho+tZ)}{\alpha-1},\\
  S_\alpha(t)&=\frac{\operatorname{tr}
      [\rho^{(1-\alpha)/(2\alpha)}(\rho+tZ)\rho^{(1-\alpha)/(2\alpha)}]^\alpha
                                  -\operatorname{tr}(\rho+tZ)}{\alpha-1}.
 \end{aligned}                                                      \tag{1}
$$

第二式上标 $\alpha$ 作用在整个方括号内的矩阵上，取幂后再取迹。$\alpha=1$ 时两式均取 $\operatorname{tr}[(\rho+tZ)(\log(\rho+tZ)-\log\rho)]$。这是 Petz 型和夹心型的准熵二阶型。有限压缩一般不保迹，因此直接采用 (1)，不在有限维中无条件替换为对数形式。

对几乎每个 $e$ 同时有

$$
 \boxed{\quad
 I_\alpha<\infty\quad(1\le\alpha<2),\qquad
 I_\alpha=\infty\quad(\alpha\ge2),\qquad
 \widetilde I_\alpha<\infty\quad(1\le\alpha<\infty).
 \quad}                                                            \tag{2}
$$

记 $A=C_H^2r^6$。积分后有绝对常数上界

$$
   E I_\alpha\le C A(2-\alpha)^{-6}\ (1\le\alpha<2),\qquad
   E\widetilde I_\alpha\le C A\,\alpha^6\ (\alpha\ge1).             \tag{3}
$$

若 $h=H(\Theta)\ne0$，则在 $\alpha\uparrow2$ 和 $\alpha\to\infty$ 两处，(3) 各有相同六次阶的下盖，常数可依赖 $H,h$。即使 $h=0$，(2) 的分界仍成立，但尚无统一的发散速度下盖。相对熵二阶型只用到指数衰减的尾。

## 二阶导数

设 $\lambda_i,\lambda_j$ 是两个本征值，写 $a=\lambda_i,b=\lambda_j$，$Z_{ij}$ 为对应矩阵元。有限截断上的二阶导数都是 $\sum_{i,j} G(a,b)|Z_{ij}|^2$，其中

$$
 \begin{aligned}
 G_\alpha(a,b)&=
    \frac{(b^\alpha-a^\alpha)(a^{1-\alpha}-b^{1-\alpha})}
                         {(\alpha-1)(b-a)^2},\\
 \widetilde G_\alpha(a,b)&=
    \frac{\alpha}{\alpha-1}(ab)^{(1-\alpha)/\alpha}
           \frac{b^{1-1/\alpha}-a^{1-1/\alpha}}{b^{1/\alpha}-a^{1/\alpha}} .
 \end{aligned}                                                      \tag{4}
$$

两者在 $a=b$ 均为 $\alpha/a$，在 $\alpha=1$ 均为 $(\log b-\log a)/(b-a)$。说明计算。有限维中可取不碰负实轴的轮廓，对 $f(x)=x^\alpha$ 用 Cauchy 积分，将 $(z-\rho-tZ)^{-1}$ 展至二次。第 $i$ 个对角元的二次系数为

$$
               \sum_j |Z_{ij}|^2
                  \frac{f(b)-f(a)-f'(a)(b-a)}{(b-a)^2}.
$$

乘 $a^{1-\alpha}$ 后将 $i,j$ 交换平均，因 $a^{1-\alpha}f'(a)=\alpha$，导数项抵消。乘 $2/(\alpha-1)$ 即第一式。夹心型则以 $a^{1/\alpha},b^{1/\alpha}$ 为基准本征值，以 $(ab)^{(1-\alpha)/(2\alpha)} Z_{ij}$ 为方向矩阵元。无额外对角权，作相同平均即第二式。取 $\alpha\to1$ 得所列值。

所有系数正，故极限由正项和定义，与基的穷尽无关。若直接用 $D$ 作方向，则全和比用 $Z$ 多 $\alpha |d_e|^2$，由对角项和 $\operatorname{tr}\rho=1$ 计算。这里 $\lvert d_e\rvert\le C C_H r^3$，由纤维稿 (3)。

## 本征值比

按 $u=\log(b/a)\ge0$ 排序，两个权乘 $a$ 后分别变成

$$
 \begin{aligned}
    p_\alpha(u)
      &=\frac{(e^{\alpha u}-1)(1-e^{-(\alpha-1)u})}
                               {(\alpha-1)(e^u-1)^2},\\
    s_\alpha(u)
      &=\frac{\alpha}{\alpha-1}
                   \frac{1-e^{-(1-1/\alpha)u}}{e^{u/\alpha}-1}.
 \end{aligned}                                                      \tag{5}
$$

对 $u=0$ 两者取 $\alpha$，$\alpha=1$ 时为 $u/(e^u-1)$。因此只须将这些权对

$$
          dV_e(u)=
                \sum_{\lambda_i\le\lambda_j}
                   \frac{|Z_{ij}|^2}{\lambda_i}
                     \,\delta_{\log(\lambda_j/\lambda_i)}(du)
$$

积分，所得数与全和相差因子在 $1$ 到 $2$ 之间。由纤维稿 (1)，$V_e([0,L])$ 的平均上界为 $C A(1+L)^6$。同一稿中全部 $\lambda_j\le\lambda_i$ 的贡献平均有限，故几乎处处 $V_e([0,\infty))=\infty$，且发散来自 $u\to\infty$。对角修正只改变有限质量。

当 $3/2\le\alpha<2$，$p_\alpha(u)$ 与 $e^{-(2-\alpha)u}$ 在全部 $u\ge0$ 上一致可比。当 $1\le\alpha\le3/2$，它至多 $C(1+u)e^{-u/2}$。而 $\alpha\ge2$ 时由 (5) 可直接见 $p_\alpha(u)$ 在 $u\ge1$ 有正下界，允许依赖 $\alpha$。特别 $I_2=2\sum_{i,j}|Z_{ij}|^2/\lambda_i$。因此得到 Petz 型的断言，靠近二时以分部积分处理六次累积上盖。对 $\alpha=1$，$u>L$ 的贡献平均至多 $C A(1+L)^7e^{-L}$。

夹心型在 $1\le\alpha\le2$ 可用 $C(1+u)e^{-u/2}$。当 $\alpha\ge2$，$0\le u\le\alpha$ 时 $s_\alpha(u)\asymp\alpha/(1+u)$，$u\ge\alpha$ 时 $s_\alpha(u)\asymp e^{-u/\alpha}$。在前段按 $1+u$ 的二幂带求和，得到 $C A\alpha^6$，后段用分部积分同阶。取各有限参数区间的可数穷尽并用以上统一包络，可在 (2) 中共用满测集。

若 $h\ne0$，纤维稿 (2) 给 $E V_e([0,L])\ge c r^6L^6$ 对充分大的 $L$ 成立。取 $L=(2-\alpha)^{-1}$ 或 $L=\alpha$，相应的权在 $[0,L]$ 内有共同正下界，即得 (3) 两端所述的匹配下盖。

## 仍缺的比较

因此，只要对任一非零候选标量 $H$ 在正概率环带集合上证明 Petz 型二阶型在 $\alpha=2$ 有限，即可排除该 $H$。已有的 $\alpha=1$ 或任一固定有限阶的夹心型控制没有给出这一端点。这个区别对法向轴对称的[自旋二对照](spin.md)同样存在。
