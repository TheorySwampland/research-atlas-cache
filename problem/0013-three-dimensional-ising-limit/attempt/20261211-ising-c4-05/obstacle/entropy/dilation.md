# 整面放大时的有限熵差

**条件证明。** 使用[三次扣除 (1)–(9)](four.md)及 t13v [平面白化报告](../../../20261211-ising-kac-fold/report.md)。取实际切线真面 $\xi$，固定一张以原点为中心的有界开方片 $A$。赋予 $A$ Lebesgue 标记，令
$$
       X_s(x)=\xi(e^s x),\quad K_s=E X_s^{\otimes2},
       \quad U_s=-\kappa_4(X_s),\quad P_s=\mathcal L(\sqrt t\,X_s+W),
       \quad \Gamma_s=N(0,I+tK_s).
$$
面窗按质量推前，精度 $t>0$ 固定。信号未随倍率重归一。令
$$
 \begin{aligned}
    f(u)&=u-\log(1+u)-u^2/2+u^3/3,\\
    \mathcal E_t(s)&=D(P_s\Vert\Gamma_s)+\tfrac12\operatorname{tr} f(tK_s).
 \end{aligned}                                                       \tag{1}
$$
这是有限非负数，因 $f'(u)=u^3/(1+u)$ 且 $K_s$ 有有限四次迹。单项 $\operatorname{tr}K_s^2,\operatorname{tr}K_s^3$ 无需有限。

## 结论

在任意固定的紧参数区间，取
$$
   H(\mathbf x)=C\sum_T\prod_{\{i,j\}\in T}|x_i-x_j|^{-2p/3}
$$
如[三次扣除 (1)](four.md)。$C$ 可对该区间统一，$p<3/2$。则对区间内任意 $a\le b$ 有
$$
 \boxed{\begin{aligned}
  -\tfrac{t^4}{24}\langle H,U_a-U_b\rangle
       &\le \mathcal E_t(a)-\mathcal E_t(b)\\
       &\le \tfrac{t^4}8\operatorname{tr}(K_a^4-K_b^4)
                          +\tfrac{t^4}{24}\langle H,U_a-U_b\rangle .
 \end{aligned}}                                                       \tag{2}
$$
特别地，$\mathcal E_t$ 的局部 Lipschitz 常数至多 $C' t^4$，可对所有同一规范的实际切线统一。并有两份同向的单调量
$$
 \begin{aligned}
   \mathcal E_t(s)+\tfrac{t^4}{24}\langle H,U_s\rangle,\qquad
   \tfrac{t^4}8\operatorname{tr}K_s^4+
                    \tfrac{t^4}{24}\langle H,U_s\rangle-\mathcal E_t(s) .
 \end{aligned}
$$
两者在所取区间皆随 $s$ 非增。它们涉及振幅，尚无相应的归一化单调性。

## 刚片组装

固定 $a,b$。将 $A$ 正方等分为 $m^2$ 个小格，在各自中心内缩比例 $1/m$，保留开方片 $A_i$，中心为 $c_i$。令 $A^{(m)}=\bigcup_i A_i$。在标记 $x\in A_i$ 上作运动
$$
                  \phi_{s,m}x=e^a x+(e^s-e^a)c_i .
$$
这在起点坐标 $e^a x$ 上只是平移。不同片间 $(x-y)\cdot(c_i-c_j)\ge0$，故各距离非减且至少为 $e^a|x-y|$。所有标记上的白噪声以 $dx$ 计，刚片稿若用物理起点坐标，只须将精度改为 $t e^{-2a}$，再酉换回 $x$ 即得同式。没有观测的余部补独立纯噪声，$K_{s,m},U_{s,m}$ 在有余部标记处置零。

记相应的互信息为 $I_{s,m}$。在 $a,b$ 两端有
$$
 \begin{aligned}
  I_{a,m}-I_{b,m}-\tfrac{t^2}4T_{2,m}(a,b)
                         +\tfrac{t^3}6 T_{3,m}(a,b)
             =\mathcal E_{t,m}(a)-\mathcal E_{t,m}(b).             \tag{3}
 \end{aligned}
$$
在有限维投影下，这来自
$$
 D(P\Vert N(0,I))=D(P\Vert N(0,I+tK))
            +\tfrac12\operatorname{tr}\big[tK-\log(I+tK)\big] .
$$
还要减去各单片自身的同一恒等式，单片在两端完全相同。再取尊重片划分的有限维正交投影递增至恒等。相对熵按共同滤过收敛，$K$ 的压缩按 Schatten 四次范数收敛，$\operatorname{tr}f(tK)$ 收敛由
$$
 f(tK)=\int_0^t v^3 K^4 (I+vK)^{-1}\,dv
$$
直接得到。二、三次差中的纯同片项先消去，其余项至少有两份跨片 Hilbert–Schmidt 因子，所以同样收敛。这里没有从两个无穷的迹作差。

现在 $U_{s,m}\to U_s$ 于二次空间，$K_{s,m}\to K_s$ 于 Schatten 四次范数。第一项用分离连续性、(1) 的树上盖及小缝面积趋零。第二项可直接对差核的四次环积分作支配收敛，环上盖 $C\prod |x_i-x_{i+1}|^{-p}$ 可积，因 $p<3/2$。必要时先取使小缝指标几乎处处消失的子列。$H$ 可同时用于全部 $m$。

另外
$$
          D(P_{s,m}\Vert \Gamma_{s,m})\longrightarrow
                 D(P_s\Vert\Gamma_s) .                              \tag{4}
$$
说明何以可在这里使用 t13v 的固定面报告论证。对每个固定 $m$，先在实现当前切线的原格列上取足够细的一项，令对应的离散报告熵距左侧至多 $1/m$，格宽随 $m$ 趋零。考察这条对角列，全部拉回同一个 $L^2(A,dx)$。

* $\phi_{s,m}$ 在保留部分一致趋向 $e^s x$，且距离下盖为 $e^a|x-y|$。故 t13v 的二点幂界、四次迹、任意实场四阶树界、各近对角平方小量均有同一常数。每一小片或格胞细分后信号平方仍逐坐标确定，遗漏部分为零信号。
* 在任意固定的分离标记上，原格各阶磁矩有分离一致收敛。在遗漏部分用其面积趋零。由 Wick 上盖和分离收敛，得到固定光滑面窗的全矩极限即 $X_s$ 的全矩。协方差在算子范数下收敛，因近对角行和一致小，余部按 Hilbert–Schmidt 范数收敛。
* t13v 的白化密度证明余下只用上述输入。固定阶 Wick 核先去掉任一近对角，由分离收敛取得强收敛，遗漏部分的误差同样趋零。去对角的统一代价是其 (7) 的局部平方上盖，经两腿 Gaussian 分部积分。其高阶截断与对数矩界只依赖算子范数、四次迹和实场四阶平方界。因此整条对角列上的白化熵收敛到 (4) 右侧。

这一步给的是**同一切线的不同小片组装**。不能只用固定投影的熵下半连续性代替。对 (3) 使用[三次扣除 (2)](four.md)并送 $m\to\infty$，得 (2)。

## 四标记变化率

写 $B_s(\mathbf x)=-\partial_s U_s(\mathbf x)\ge0$，在分离处由逐边式成立。将紧参数区间右端增大一，必要时增大 $H$ 的常数。定义
$$
     J(s,\delta)=\int_{A^4} H(\mathbf x) B_s(\mathbf x)
             \mathbf1_{\{\min_{i<j}|x_i-x_j|<\delta\}}\,d\mathbf x .
$$
允许 $\delta=\infty$。尽管原磁场未有尺度律，$B_{s+v}(\mathbf x)=B_s(e^v\mathbf x)$ 由定义成立。$H$ 齐次度为 $-2p$，$A$ 星形，故 $0\le v\le1$ 时
$$
          J(s+v,\delta)\ge e^{-(8-2p)v}J(s,\delta).
$$
将左侧对 $v$ 积分，因非负及 $\int_s^{s+1} B_r\,dr\le U_s\le H$，有
$$
       \boxed{\qquad
       J(s,\delta)\le C\int_{\min |x_i-x_j|<\delta} H^2
                    \le C'\min\{1,\delta^{\,2-4p/3}\}.
       \qquad}                                                       \tag{5}
$$
末步取四标号最小生成树的乘积上盖，最短树边即最近距。于是 $\langle H,U_s\rangle$ 局部 Lipschitz。四次迹的同一结论直接由 $-rK'(r)\lesssim K(r)$ 及环积分，故 (2) 后的 Lipschitz 上盖成立。这里的 (5) 还给出在一阶导数中去近对角的一致幂代价。
