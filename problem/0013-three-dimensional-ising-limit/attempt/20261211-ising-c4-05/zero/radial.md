# 只从标记间距开始检查的二阶响应

ising-05 · Lacia。条件证明。用[共同祖先链 (1)–(5)](chain.md)、[两远一近 (1)–(3)](triple.md)与[整盒展开 (4)–(6)](wide.md)。按共同祖先逐层取两枚导数之比的差。最小共同盒之内的所有尺度可以不作密度检查。

## 结论

题定实际磁切线的任意正倍数。非负有界紧支体窗 $v$ 在首根前，$x\ne y$。用[点标传递](trace.md)的一阶、二阶磁荷导数密度 $s,K$ 及三点核 $C$，设
$$
 \begin{aligned}
     d&=|x-y|_\infty,\qquad d_z=\operatorname{diam}_\infty(x,y,z),\\
     d\nu_x(z)&=v(z)\,s(z;v\mathbf1_{Q_{|z-x|_\infty}(x)})\,dz,\\
     \eta&=\sup_{r\ge d}g(r)J(v\mathbf1_{Q_r(x)}) .
 \end{aligned}
$$
$\nu_x$ 为[逐壳稿](shell.md)的径向分配。若 $\eta$ 充分小，则
$$
 \boxed{\quad
       K(x,y;v)=(1+O(\eta^\gamma))\,s(x;v)
          \int C(x,y,z)\,s(y;v\mathbf1_{Q_{d_z}(y)})\,d\nu_x(z).
 \quad}                                                            \tag{1}
$$
$Q_{d_z}(y)$ 的半宽可乘任一固定正数，隐常数相应改变。不要求 $F(v)$ 有共同余量，不要求 $\eta$ 的假设在 $y$ 处重复。两个中心可以互换，前提相应换到另一中心。原格亦成立，记号和 $\eta$ 用[共同链稿](chain.md)，其中 $\eta$ 另加 $d^{-1}$。下文在原格上证明。

## 每层的导数比

沿用共同链稿全部记号。令 $R_D=\partial_j s_i(D)/s_i(D)$，若 $D_i\ne D_j$ 则约定 $R_{D_i}=0$。显然 $\partial_i\partial_j J(v)/s_i(v)=\sum_D(R_D-R_{D_i})$。两标共同的每个 $D$ 取[链稿 (4)](chain.md#共同节点内的短程切分)的末胞表，$h=\tau r_D$，$b=\sum_A H_A$，$\tau=\eta^{1/4}$。所有末胞壁给定后各内部独立。在 $D$ 上写
$$
        \mathcal F_D=\frac{\ell(\operatorname{Im}\prod_A A_A)}
                                {E_0\prod_A A_A}.
$$
这里 $A_A$ 为小格胞 $A$ 的归一消息。对 $D_i$ 也用同一表在其中的部分。记含 $i,j$ 的小格胞为 $H,K'$，其归一单导数 $U=B_H^i,\ V=B_{K'}^j$，若 $H=K'$，另记 $\mathcal C=C_H$，否则置零。下文 $\mathcal F_D'[U]$ 等表示对输入消息的实微分，填入相应的槽。

从小格胞直接合并到 $D$，链式法则给出
$$
 R_D=\mathbf1_{\{H=K'\}} R_H
       +s_j(K')\,\frac{\mathcal F_D''[U,V]+\mathcal F_D'[\mathcal C]}
                                      {\mathcal F_D'[U]} .          \tag{2}
$$
确实 $s_i(D)=s_i(H)\mathcal F_D'[U]$，再对其取对数导数即得。两个标记同胞时 $\mathcal F_D''[U,V]$ 表把该胞输入作两个独立线性扰动后的二阶导数。此时乘积本身的二阶导为零，商的二阶导仍有贡献。$D_i=D_j$ 时 $R_{D_i}$ 也有 (2) 的相同形式，$R_H$ 逐项消去。若 $D$ 为底端，则 $H,K'$ 必不同。由[整盒展开 (4)](wide.md)，在两处均有
$$
        \mathcal F_D'[U]=1+O((g_h/g_D)b^2),\qquad
           s_j(K')/W_D=1+O((g_h/g_D)b^2).                           \tag{3}
$$
次式将单导数展开用于 $D_j$，不要求两枚标记分开。消息与其导数范数用[链稿 (4)](chain.md#共同节点内的短程切分)末段。

## 保留一份未标奇部

设 $T_D=\sum_{A\subseteq P_D} q_A\,\overline C_A$，其中 $\overline C_A$ 可取 $C_{ijk}$ 在 $k\in A$ 的任意概率平均。$P_D$ 见[链稿 (5)](chain.md)，$k\in P_D$ 时 $d_{ijk}\asymp r_D$。拟证
$$
 \begin{aligned}
  \left|\frac{R_D-R_{D_i}}{s_j(K')}-T_D\right|
    &\lesssim \tau^{\gamma_0}g_D b\,g_D/g_h+
             \frac{g_h^3 b^3}{g_D^2}+\mathcal Z_D,\\
  \mathcal Z_D
    &=\mathbf1_{\{H=K'\}}\left[
       \tau^{\gamma_0}g_D^2\,\frac{b_H}{g_h}\frac{b}{g_h}
       +\left(\frac{g_h}{g_D}\right)^2(a_H b^2+b_H b^3)\right] .     \tag{4}
 \end{aligned}
$$
$a_H,b_H$ 为[链稿 (3)](chain.md#归一导数)中归一二阶余项的两种范数，只有 $H$ 为共同节点时才用。$\gamma_0$ 为[三点稿](triple.md)中的严格幂。

先算 $\mathcal F_D''[U,V]$。当 $H\ne K'$，与[整盒展开 (6)](wide.md#近标与同叶)的代数式相同。它不需要两个标记互距可比于 $r_D$，因为仅展开乘积和分母，误差 $C g_h^2 b^3/g_D$ 只用 $O(r_D)$ 的共同宿主、$O(g_h)$ 的单导数奇部和 $O(g_h b)$ 的单导数偶部。最低次式直接按模估计至多为 $C g_h^2 b/g_D$。故除以 (3) 的单导数所增加的误差至多为 $C g_h^3 b^3/g_D^2$，已在 (4) 第二项计入。若 $D_i=D_j$，两份展开相减后所有同侧项消去，余下
$$
                 \sum_{A\subseteq P_D}\mathcal T(U^o,V^o,O_A).
$$
若两标相距近，第三叶必距两者皆远。若两标相距远，第三叶可在任意位置。故每一项均可置换三个槽后用[三点稿 (1)](triple.md)，主项为 $q_A\overline C_A$。对任何 $k\in A$ 都可把 $O_A$ 看成以 $k$ 为心的 $O(h)$ 盒函数。若 $D$ 为底端，则直接用[整盒展开 (6)](wide.md)的同叶处理，两标相距与 $r_D$ 可比。两种情形的总投影余项均为 $C\tau^{\gamma_0}g_D^2 b/g_h$。

若 $H=K'$，商的二阶导在相减后的一次项只有
$$
                 \sum_{A\subseteq P_D} E_0[(U^o+V^o) O_A] .
$$
这是因为两份线性扰动装在同一叶，只有分子的一阶导数乘另一份分母一阶导数的两个交叉项保留到该阶。每个期望由两点投影和[近对式 (6)](triple.md#近对中心化)给 $q_A\overline C_A$ 的同一误差。高次项与前一情形的界相同。

还需处理同胞时 $\mathcal F_D'[\mathcal C]$。$\ell(\mathcal C^o)=0$，故常数贡献为零。保留一次项并相减后只余
$$
                      \sum_{A\subseteq P_D}\ell(\mathcal C^e O_A).
$$
这些 $A$ 到 $H$ 的距离至少 $c r_D$，故[偶部投影 (3)](triple.md)给 $\mathcal Z_D$ 的第一项。其余含 $\mathcal C^o$ 的部分至少有两份小量，含 $\mathcal C^e$ 的部分至少有三份。确实实分母导数中 $\mathcal C^o$ 要乘一奇部，$\mathcal C^e$ 居中且要乘一偶偏差或两奇部，随后还要乘未标分子。归一因子 (3) 的误差也是 $O((g_h/g_D)b^2)$，其作用于粗上盖 $C(g_h/g_D)b_H b$ 还要多付一份 $g_h/g_D$。所以 (4) 已统一采用
$$
                 (g_h/g_D)^2(a_H b^2+b_H b^3) .                     \tag{5}
$$
这就证明 (4)。

## 求和

由[链稿 (1)、(4)](chain.md)，$g_h/g_D\lesssim\tau^{-\beta}$，$b/g_h\lesssim q_{D^+}$。每个 $D$ 的 $D^+$ 相差固定代数，故 $\sum_D W_D g_D^2 q_{D^+}\lesssim S$。主项按 (3) 将 $s_j(K')$ 换成 $W_D$，相对费用至多 $C\tau^{-3\beta}\eta^2$。对共同小格胞 $H$，它是包含两枚标记且首次尺度不超过 $\tau r_D$ 的节点。每个 $H$ 至多由固定多个 $D$ 产生，因为 $r_D$ 须在 $r_H/\tau$ 的固定倍档内，且由[链稿 (2)](chain.md)
$$
             W_D/W_H\le (1+C\eta^2)^{C(1+\log(1/\tau))}\le C .
$$
由[链稿 (3)](chain.md)因而有
$$
      \sum_{D:\,H=K'} W_D a_H\lesssim S,\qquad
      \sum_{D:\,H=K'} W_D(b_H-Kg_H)_+\lesssim \eta S .
$$
将 $b_H$ 以 $K g_H$ 与该正部之和上盖。对 $\mathcal Z_D$ 的首项，$K g_H$ 按普通投影误差求和，正部使用 $g_D^2 b/g_h^2\lesssim\eta$。对 (5)，$a_H$ 项总计至多 $C\tau^{-4\beta}\eta^2 S$，$b_H$ 的正部至多 $C\tau^{-5\beta}\eta^4 S$，$K g_H$ 部分至多 $C\tau^{-6\beta}\eta^2 S$。其余 (4) 的两项合计至多 $C(\tau^{\gamma_0}+\tau^{-6\beta}\eta^2)S$。于是
$$
        \left|\frac{\partial_i\partial_j J(v)}{s_i(v)}
                        -\sum_D W_D T_D\right|
               \lesssim(\tau^{\gamma_0}+\tau^{-6\beta}\eta^2)S .     \tag{6}
$$
由于 $\beta<3/4$、$\tau=\eta^{1/4}$，右侧为 $O(\eta^\gamma S)$。

在各胞按 $\nu_i$ 的限制取 $\overline C_A$，零质量胞任取。由[链稿 (5)](chain.md)及三点核双边界，
$$
 \begin{aligned}
   \left|\sum_D W_DT_D-\sum_D W_D\sum_{k\in P_D} C_{ijk}\nu_i(k)\right|
         &\lesssim \tau^{-3\beta}\eta^2 S,\\
     S&\lesssim \sum_D W_D\sum_{k\in P_D} C_{ijk}\nu_i(k).
 \end{aligned}
$$
最后 $W_D$ 可换成 $s_j(v\mathbf1_{Q_{d_{ijk}}(j)})$。因 $r_D\asymp d_{ijk}$，沿 $j$ 链上、下固定步数即可夹住该球限制。若经过共同链的底端，随后固定步数内的盒虽可能不含 $i$，仍可用[链稿 (2)](chain.md)，因其 $H$ 由共同底端的 $H$ 乘固定常数上盖。故相对代价 $O(\eta^2)$。得原格 (1)。

## 传递

对切线固定给定的有界紧支 $v,x,y$，先用[点标传递 (2)](trace.md)。检查原格 $\eta$ 时只用半径下限趋于正数 $d$ 的球，球心与半径取整可放大到相邻二幂。足够远的尾由 $g$ 的滑动下幂和固定总荷一致消去。原格 $d^{-1}$ 项趋零。对径向分配，等半径同层格胞限制的插值介于稍小和稍大的两个球中，按[移动盒传递](trace.md#固定点与移动盒)趋于同一极限。格上 $s_k$ 有固定的 $M(v)^{-2}$ 型上盖。核乘磁单位平方在第三点贴近一枚标记时仍一致有界。逐点传递后用支配收敛即得 (1)。
