# 两端点上的局部推进配对

使用[端点配对](endpoint.md)的候选前提和测试族。记 $p(f)=G_f$ 为实际横向坐标的概率读数，$L=M^2+k^2$，$Y=i\partial_k$。对 $g\in C_c^\infty(\mathbb R)$ 取实值，并先设 $\int g=0$，使得取
$$
              l'=x g'-g
$$
时可令 $l$ 也光滑紧支。以下只需这类 $g$。写 $\{A,B\}=AB+BA$。定义
$$
    D^0_g=[J,G_g]+\tfrac12[L,YG_g-G_l]+i\{k,G_g\}.
$$
在[端点稿 (3)](endpoint.md#测试与正则性余量)的 $\psi$ 上它属于 $\mathcal H^{-\alpha}$，$1/2<\alpha<1-s$。这是内部公式，它来自下列物理对易子，其中 $a=L/(2b),\, H_g=bG_g,\,B=-ib\partial_b$，
$$
      [N,H_g]-[a,H_l]=D^0_g+iG_{g'}B .
$$
确实按[自旋表达 (2)](../commutator/spin.md#半阶估计)，
$N=ik\partial_b+aY+b^{-1}J$。对第一项与 $H_g$ 的交换得到 $ikG_g+iG_{g'}B$，对第二项得到 $[L,G_g]Y/2=[L,YG_g]/2+i G_g k$。最后一项给 $[J,G_g]$。可在 $b$ 正紧带张量光滑外变量测试使用，全部对易子均由弱型定义。按[反向旋转 (5)](../commutator/rotation.md#反向零旋转)，两项物理对易子的形式差与光线上 $v g'(y)T_{vv}$ 的积分相关。

## 一份端点差

对 $h$ 实光滑紧支，仍令 $A_h$ 为两端在 $Y$ 的仿射插值，$\Delta_h=G_h-A_h$。则
$$
 \boxed{\begin{gathered}
      [G_h,D^0_g]=-\operatorname{Cov}_p(h,g'),\\
      [\Delta_h,D^0_g]\zeta=0,\\
      \lim_{\epsilon\downarrow0}
        \langle D^0_g(\Delta_h\psi),E_\epsilon\zeta\rangle=0 .
 \end{gathered}}                                                     \tag{1}
$$
第一式按双对易子解释。对 $G_h$ 的 $J$ 贡献及 $L$ 贡献分别是
$$
  p((x-Y)h'g')-\operatorname{Cov}_p(h',g)-\operatorname{Cov}_p(g',h),
       \qquad
  p\big(h'(Yg'+G_g-l')\big).
$$
后者用 $Y=p(x)$，故 $YG_g$ 的一阶变分给 $G_g+Yg'$。最后的 $i\{k,G_g\}$ 给 $-2G_gG_{h'}$。代入 $l'=xg'-g$ 后只剩第一式。对 $h(x)=x$，$J$ 部分为零，其余按 $Y$ 微分直接核对，亦得 $[Y,D^0_g]=-\operatorname{Cov}_p(x,g')$。故
$$
      [\Delta_h,D^0_g]=
             -\operatorname{Cov}_p(h-d_h x,g') .
$$
在两端点处 $h-d_h x$ 为同一常数，故此乘子作用在 $\zeta$ 上为零。含 $Y$ 的项可局部截断，或分别以 $Y\zeta$ 作负阶配对。

对第三式，$D^0_g(\Delta_h\psi)$ 在 $\mathcal H^{-1}$ 按[幂稿 (1)](../commutator/power.md#结论)及相应质量型解释，展开为
$$
         \Delta_h D^0_g\psi-[\Delta_h,D^0_g]\psi .
$$
第一项移一份 $\Delta_h$ 给热波，由[端点稿 (5)](endpoint.md#换轴与热截断)其配对至多为 $C\epsilon^{1-s-\alpha}$。第二项本身属于 $\mathcal H^s$，极限为零已由第二式给出。整个计算沿用端点稿对 $y,z$ 系数的有限展开约定。

## 范围

这表明在该局部推进组合中，**一枚**端点差已足以给出零读数。未带端点差的 $\langle D_g^0\psi,E_\epsilon\zeta\rangle$ 尚未证明有极限。若只取 $g'$ 避开两窗，也不能仅凭 (1) 作出这种结论。直接把完整 $v g'T_{vv}$ 放到两个磁点旁使用类空性，有一个未受控的远端。具体地，取法向宽度 $\delta$ 与纵向大窗 $L_0$，类空间隙要求 $\delta L_0$ 受上界限制；纵窗的一次因子使 $T_{vv}$ 的 $b^2$ 在真空波中抵消，于 $b\asymp1/L_0$ 仍有常数阶上盖。此处可以同时有 $a\asymp L_0$、$M,k$ 有界，故仅在大 $M$ 或大 $k$ 处的估计也不能去掉该项。
