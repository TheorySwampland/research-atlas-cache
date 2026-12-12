# 任意正下界强制磁荷比取精确值

取三维最近邻临界零场自由态的两份独立副本。采用[单根稿](root.md)的 $\ell$、[远端恢复](../transport/charge.md)以及[原格稿](../transport/mesh.md)给定的方差规范 $X_t=u_t\sigma_{\lfloor t\,\cdot\rfloor}$ 和律 $\mu_t$。所有结论沿用其候选输入，不先假定伸缩对称。下文把第二份自旋翻号，因而两方向都用递增读数。

本页的关键区别是可以让**固定倍率的下界任意小**。只要在全部有限递增测试上仍有正下界，它就自动提升为一个完全确定的数。再用[相对分支](../transport/tree.md)，只看每一层磁荷的分账比例，即可处理无界倍率。实际格上的正性仍未证。

## 固定倍率与任意有限初值

固定正整数 $m,n$。用 $T_i$ 表两份自旋同时平移，位移分别是 $mi,ni$。令 $V$ 只读两份格上某个有限集，整体翻号奇且分别递增，$Z_i=T_i V$。对任意两层局部读数 $W$ 记
$$
         \alpha(W)=\ell(E[W\mid\sigma]),\qquad
         \beta(W)=\ell(E[W\mid\tau]).
$$
采用 $\alpha(V),\beta(V)>0$ 的初值。二者均在平移下保持。定义
$$
  \rho(V)=\inf\left\{\frac{\alpha(F(Z))}{\beta(F(Z))}:
         F\ \text{只读有限点、递增、奇},\ \beta(F(Z))>0\right\}.      \tag{1}
$$
不设统一支撑、振幅或二次范数限制。每个固定读数在本身的有限表上有界。由 FKG 两个系数非负，故 $\alpha(F(Z))\ge\rho(V)\beta(F(Z))$ 对所有这些读数成立。取消奇性限制也不改变下确界。

**极值结论。** 若 $\rho(V)>0$，则
$$
 \boxed{\quad
   d(\mu_{mR},\mu_{nR})\longrightarrow0,\qquad
     \frac{u_{mR}}{u_{nR}}\longrightarrow\rho(V)
               \qquad(R\to\infty).\quad}                          \tag{2}
$$
因此所有给出正下界的初值必给出同一个精确下界。若只需一个倍率的伸缩律，哪怕在某一张任意稀疏的固定子网取 $m$ 与 $n=km$，也可用 (2)。[单根稿 (1)](root.md)若成立，就是 $m=1,n=k,V=\sigma_0+\tau_0$ 的充分条件，先把根移到无穷远即可。

### 极值附近的平滑

对任一 $R\to\infty$ 的序列，沿子列设
$$
          X_{mR}\Rightarrow X,\qquad Y_{nR}\Rightarrow Y,\qquad
              u_{nR}/u_{mR}\to a\in(0,\infty),
$$
其中 $Y$ 用第二份自旋，和 $X$ 独立。比值预紧由[滑动磁幂](../transport/sum.md)及定倍尺度比较。固定 $\rho=\rho(V)>0$，先取一枚 (1) 的读数 $W=F(Z)$，除以正数使 $\beta(W)=1$，记 $\alpha(W)=r$。

对任意非负光滑紧支 $f$，写
$$
      W_R=u_{nR} R^{-3}\sum_i f(i/R)\,T_i W .
$$
则
$$
   W_R-r\frac{u_{nR}}{u_{mR}}X_{mR}(f)-Y_{nR}(f)\ \longrightarrow0
                                       \quad\text{在 }L^2\text{ 中}. \tag{3}
$$
这是[双缓冲平滑 (3)–(4)](../transport/tree.md)在固定有限初值的直接用法。具体地，在 $W$ 中减去 $r$ 倍第一格胞的 $m^3$ 站平均和第二格胞的 $n^3$ 站平均。余项两枚原格磁荷均为零。相距 $D\gg1$ 的平移余项协方差至多 $C_{W,m,n} g_D^2D^{-2\eta}$，由各自两份[有号投影](../higher/signed.md)在不交缓冲内相乘，均值为零。近邻及重合项用固定二阶矩。按二幂距离求和，$g_D/g_R\lesssim(R/D)^b$，$b<3/4$，取 $2b+2\eta<3$，得到 (3)。把格点权换成格胞积分的误差为 $O_f(1/R)$，由光滑性与二点行和。这里允许平滑的起始半径依赖 $W,m,n$，先送 $R\to\infty$。

给定单变量递增奇 Lipschitz 函数 $J$，$J(W_R)$ 仍属于 (1) 的读数类。把 $\alpha\ge\rho\beta$ 除以 $u_{mR}$，由[远端恢复 (3)](../transport/charge.md)和 (3) 得
$$
 \mathcal L_X\!\left(J(raX(f)+Y(f))\right)
       \ge \rho a\,\mathcal L_Y\!\left(J(raX(f)+Y(f))\right).       \tag{4}
$$
对两层读数，$\mathcal L_X$ 先平均掉 $Y$，另一层亦然。确实，两份原格泛函各除以相应的 $u$ 后，在所读物理盒上都由统一的一阶范数控制，故 (3) 足够代换。余下柱函数的传递也可先与固定远端窗配对，再送远端趋于无穷。

### 线性取等后的全部双向扰动

取一列固定有限初值使 $r\downarrow\rho$，每次均已先送 $R\to\infty$。由一阶范数界，(4) 可令 $r=\rho$。此时 $J(z)=z$ 使两端相等，均为 $\rho a\int f$。对任意奇 Lipschitz 函数 $H$，$J(z)=z\pm\varepsilon H(z)$ 在 $\varepsilon>0$ 充分小时均递增。因此令 $c=\rho a$，
$$
       \mathcal L_X(H(cX(f)+Y(f)))
                 =c\,\mathcal L_Y(H(cX(f)+Y(f))).                    \tag{5}
$$
由指数矩与一阶范数界，可截断再取 $H=\sinh$。两个泛函都杀掉整体偶函数，因此把 $\sinh$ 换成指数不改变 (5)。两层独立，除以共同的指数期望，得到
$$
                     L_X(cf)=c L_Y(f),\qquad L_{cX}(f)=L_Y(f).
$$
这里 $L$ 是[远端恢复 (1)](../transport/charge.md)的倾斜磁荷。对一切非负小源相等即给 $cX$ 与 $Y$ 同律。两者各自原来的正高斯窗方差都是一，故 $c=1$。这给出 (2) 的两项，因为任取子列都得到同一结论。

## 一个不要求跨倍率一致常数的全极限判据

对每个正整数 $k$ 定义
$$
     b_k=\liminf_{R\to\infty} u_R/u_{kR},\qquad
     \overline\tau^{(k)}_i=k^{-3}\!\sum_{v\in\{0,\ldots,k-1\}^3}
                                   \tau_{ki+v}.
$$
由滑动磁幂，每个 $b_k>0$。给定固定 $1<C<\infty$，以 $m=1,n=k$ 和下列格胞读数应用 (1)：
$$
                    Z_i=C b_k\sigma_i+\overline\tau^{(k)}_i .
$$
若对每个 $k\ge2$ 都有
$$
             \boxed{\qquad \rho(C b_k\sigma_0+
                          \overline\tau^{(k)}_0)>0,\qquad}          \tag{6}
$$
则全体正高斯窗方差一的切线相同，得到 C 的场律唯一性。各个 $k$ 的正性证明可以完全不同。也可把 $Cb_k$ 换成任意 $a_k\in[b_k,Cb_k]$，只要求每个倍率至少有一个这样的选择。在已由其他方法得到全部固定倍率的伸缩和同一幂 $\Delta$ 后，$b_k=k^{-\Delta}$，无需再取下极限。

确实，(2) 首先给每个倍率 $\rho=b_k$，从而 (6) 的实际内容立即加强为
$$
                \frac{\alpha(F(Z))}{C b_k}\ge\frac{\beta(F(Z))}{C}   \tag{7}
$$
对全部有限递增读数成立。接着对 $[1,R]$ 上的历史，取[原格稿](../transport/mesh.md)中含有 $d(\mu_t,\mu_{kt})\ge\delta$ 的二幂区间数 $N$。从上述读数开始分支。初始两枚原格系数为 $A=C b_k$ 与 $B=1$，两份对应的偏差二次范数分别至多 $A$ 与 $C_0 g_k B$，后者由 $k$ 盒行和。故在两层各自的场单位中恰好满足[相对不变量 (5)](../transport/tree.md)，常数独立于 $k$。不要求 $g_k/b_k$ 有统一上下界。

取固定大倍率间隔，在至少 $c_\delta N-C_\delta$ 个好区间分支，其间作正平滑，沿用[格上版第 1–4 步](../transport/mesh.md)。不需要末端测试及代价估计。所有叶片 $V_j$ 仍是 (1) 的有限递增读数，平滑保持系数，分支使两个子系数之和分别等于父系数。记
$$
                 p_j=\alpha(V_j)/A,\qquad q_j=\beta(V_j)/B .
$$
两个和均为一。在[分支 (8)–(9)](../transport/tree.md)中每步使用的是相对各自父节点的分账比例，所以分别除以初始值 $A,B$ 后仍有
$$
                \sum_j\sqrt{p_j q_j}\le C_\delta e^{-c_\delta N}.
$$
这里两份原格系数同各自归一场系数只差一个整棵树不变的因子。相反，(7) 对每个叶片给 $p_j\ge q_j/C$，故左侧至少 $C^{-1/2}$。于是 $N$ 一致有界。这正给出[原格稿 (5)](../transport/mesh.md)，结合 (2) 的固定倍率结论和该稿的慢漂移论证，即得全极限。

## 局限

对一枚固定初值，(2) 只在 $\rho>0$ 的一侧作出结论。反过来，同律和倍率极限不保证所有微观读数都满足正性。一个简单限制是若 $\alpha(V)/\beta(V)<b_k$，取 $m=1,n=k$ 时必有 $\rho(V)=0$，即便初始两枚系数都严格正。即使 $\alpha(V)/\beta(V)=b_k$，正性也会迫使**原来有限格**上所有奇 Lipschitz 函数 $H$ 都有 $\alpha(H(V))=b_k\beta(H(V))$，应用 $V\pm\varepsilon H(V)$ 即可。这也是 (6) 预留固定倍率余量的原因。
