# 任意内段测试上的局部推进

Lacia，ising-06。沿用[独立法向热时 (1)–(3)](affine.md)和 07 [端点配对 (4)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md#换轴与热截断)的候选输入。真实变换的符号用 t16w [反向零旋转 (1)–(3)、(9)](../../20261211-conformal-locality/shellflux/turn.md)与[静止转动 (4)–(5)](../../20261211-conformal-locality/shellflux/moment.md)（Git blob `5b6140c9`）。一般 $g$ 的局部推进已由 [t16w 双楔推进 (1)](../../20261211-conformal-locality/shellflux/widen.md)（`fcf73546`）在其指定的 Gaussian 测试族上给出。下面从混合差直接计算内部截面，去掉测试来源与热时平均，换用横质心在两磁端点内段的限制。

## 一次端点差

在每枚实际切线上，沿用 $\eta,\zeta=\zeta_\eta,L,Y,\Delta_g,d_g,D_i g$ 和 $x_i$ 的记号。置 $J=MS$，$S$ 为静止自旋，方向取 $\mathscr R'(k)=(2iJ/L)\mathscr R(k)$。在双磁波上只用
$$
                2J\zeta=L(\mathscr R-1)Y\zeta ,
$$
热截断后右边为通常向量。这来自 $\mathscr R(k)\zeta=\zeta$ 在正质量带上的一次导数。零壳处理采用 [07 排除稿](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)，或按 t16w 该式对热波的弱定义。记 $E_t=e^{-tL}$。

令 $K\Subset(\sup I,\inf J)$，$\delta<r<1/2$。以下误差均解释为与支在 $Y\in K$ 的 $\psi$ 配对后至多
$$
          C t^\gamma \sum_{j\le n}\|(1+L)^r k^j\psi\|               \tag{1}
$$
其中 $\gamma>0,n<\infty$，依赖固定的窗与 $r$。允许对右槽作任意固定次数的 $t\partial_t$ 微分。令 $g$ 有界实光滑且各阶导数有界。若在两窗邻域分别仿射，则
$$
  \boxed{\begin{aligned}
      \tfrac12\Delta_g L E_t\zeta
          &=\sum_i \zeta_{\partial_i((D_i g)\eta)}
                                         +O(t^\gamma),\\
       \Delta_g J E_t\zeta
          &=\sum_i\left(\zeta_{x_i(D_i g)\partial_i\eta}
                             -Y\zeta_{(D_i g)\partial_i\eta}\right)
                                         +O(t^\gamma).
  \end{aligned}}                                                     \tag{2}
$$
第二式的导数只作用于 $\eta$。不要求 $\psi$ 属于 $J$ 的域，也不要求自旋或质量有紧支撑。

## 取两端的不同组合

先取 $t_y=t_z=1$，用[独立热时 (3)](affine.md#结论)求和。在物理测试上，$b a=L/2$，故给出首式在 $t=\epsilon/(2b)$ 的版本。再对第 $i$ 项将 $\eta$ 换为 $x_i\eta$。在 $a$ 标架第 $i$ 项乘了相应的端点权。回到 $b$ 标架，因横质心在 $a$ 标架是 $Y^{(a)}$，有
$$
 \begin{aligned}
   \sum_i b a_i e^{-\epsilon a} \Psi_{x_i\eta}
       &=\tfrac L2 E_t\mathscr R Y\zeta\\
       &=\tfrac L2 E_t Y\zeta+ J E_t\zeta .
 \end{aligned}                                                      \tag{3}
$$
这里是 $b$ 截面，不把换轴前的 $Y$ 当成换轴后的 $Y$。具体在 $a$ 标架 $a_y\Psi_{y\eta}+a_z\Psi_{z\eta}=aY^{(a)}\zeta_\eta$，先限 $a$ 正紧带，再用两真坐标的谱换元，因 $\zeta_\eta$ 不依赖外纵动量，得到 (3) 的第一行。$N=aY^{(a)}$ 是反向零旋转，也可由相应物理恒等式取得。两边均可把 $\eta$ 换成与端点函数的乘积。

将上述物理估计变成 (1)，固定 $b\in[1,2]$ 的任意二次测试及同一横向测试。由估计对热时导数有效，按[撤平滑稿的取截面方式](sharp.md#取内部截面)得到固定 $t$ 的式子。这一步对以下一般的 $g,l$ 的组合也有效，因为 (3) 只含 $t$ 的变化，没有单独的 $b$ 多项式。

用 $[L,Y]=-2i k$，得
$$
     \tfrac L2 E_t Y\zeta=\tfrac12 Y L E_t\zeta
                                     -i k(1-tL)E_t\zeta .          \tag{4}
$$
共同横移给 $k\zeta=-i\zeta_{(\partial_y+\partial_z)\eta}$。由 $\zeta\in\mathcal H_*^{-s}$，可取 $2\delta<s<\min(2r,1/2)$，且 $G_g$ 保持 $\mathcal H_*^{2r}$，故在配对中 $\Delta_g k(1-tL)E_t\zeta$ 可以换成 $\Delta_g k\zeta$，误差有正幂。后者等于 $i(G_{g'}-d_g)\zeta=i\sum_i\zeta_{w_i(D_i g)\eta}$，含 $Y$ 的权 $w_y=(z-Y)/(z-y),w_z=(Y-y)/(z-y)$ 按输出读。此为 $[\Delta_g,k]$ 的作用，因 $\Delta_g\zeta=0$。

由 (3)–(4) 及首式，第二式待得的主项是
$$
  \sum_i\left(\zeta_{\partial_i(x_i D_i g\,\eta)}
         -Y\zeta_{\partial_i(D_i g\,\eta)}
         -\zeta_{w_i D_i g\,\eta}\right).
$$
$(x_i-Y)\partial_i D_i g=-(1-w_i)D_i g$，由 $g''(x_i)=0$ 直接求导。这消去未微分 $\eta$ 的全部项，证 (2)。

## 任意光滑剖面

取 $g\in C_c^\infty(\mathbb R)$ 实，令 $l(x)=xg(x)-2\int_{-\infty}^x g(v)\,dv$。则 $l'=xg'-g$，$l''=xg''$。有
$$
   \boxed{\quad
        \Delta_g J E_t\zeta
        +\tfrac12(Y\Delta_g-\Delta_l)L E_t\zeta
                  = i\Delta_g k\zeta
                       +\zeta_{(\partial_y+\partial_z)((c_g+d_l)\eta)}
                       +O(t^\gamma) .
        \quad}                                                      \tag{5}
$$
两主项中的后者等于 $i k\zeta_{(c_g+d_l)\eta}$。证明只需对每个 $i$ 在[独立热时 (2)–(3)](affine.md)中取
$$
                   (g,x_i\eta),\quad (l,-\eta).
$$
因为 $x_i g''(x_i)-l''(x_i)=0$，当前腿的曲率恰好消失。且
$$
                  x_iD_i g-D_i l=g(x_i)-x_i d_g+d_l=c_g+d_l .
$$
求和即用到 (3) 的第一行，代入 (4) 得 (5)。这也解释了为何无需假定两枚磁点上 $g''$ 分别为零。

为与 t16w 的局部推进比较，取
$$
          D_g^0=[J,G_g]+\tfrac12[L,G_g]Y
                         -\tfrac12[L,G_l]+i k G_g .
$$
此处右端的 $k$ 在 $G_g$ 左侧。取 $\psi$ 为光滑横窗乘内部向量的有限和，横窗支在 $K$，内部向量在 $M^3$ 和 $(1+M)J$ 的域内。则
$$
       \boxed{\qquad
          \langle D_g^0\psi,E_t\zeta\rangle=O_\psi(t^\gamma).
          \qquad}                                                   \tag{6}
$$
配对中把最左边的无界 $J,L,k$ 移到热波。前两类测试中有 $G_g E_t\zeta$ 或 $G_l E_t\zeta$ 时可按负阶将其换成 $A_g\zeta$ 或 $A_l\zeta$，误差有正幂。直接核算如下。把 $G_g= A_g+\Delta_g$、$G_l=A_l+\Delta_l$ 同时用于展开，端点系数均先乘 $\eta$。$\Delta$ 项中需要保留的是
$$
       \Delta_g J E_t\zeta+
        \tfrac12(Y\Delta_g-\Delta_l)L E_t\zeta-i\Delta_g k E_t\zeta,
$$
其余项有 $\Delta_g E_t\zeta,\Delta_l E_t\zeta$ 作右槽，极限为零且有正幂。由 (5) 保留项的极限是 $i k\zeta_{(c_g+d_l)\eta}$。对仿射的 $A_g,A_l$，$[J,A_g]=0$，$[L,A_g]=-2i d_g k$，故第一槽的组合化简为 $i(c_g+d_l)k$。因第一槽反线性，正好抵消。全程未将 $G_g\psi$ 假定在 $J$ 或 $L$ 的算子域。

**范围。** (5) 比直接在光滑测试上写 (6) 保留更低的法向阶数。(2) 与 (5) 均保留横质心内段的限制。它们只给出导数型的读数，不是逆质量迹配对消失的证明。
