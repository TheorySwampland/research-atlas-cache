# 若唯一性失败，有限截锥的正增量必超过逆平方根

## 1　一个不要求知道全锥值的结果

用[截锥压力 (1)](boostcone.md)、[质量输运 (2)](currenttransport.md)及[移动窗 (1)](transportgain.md)的全部候选前提。$k_X^+(R)$ 是增广网在半单位正虚时磁点波上的截锥期望，$R$ 是 02 未除 $\sqrt2$ 的光参数。它对每个固定 $R$ 有限，关于 $R$ 非降。在本文单位下设
$$
       B_X(R)=k_X^+(2R)-k_X^+(R)\ge0,\qquad
       \theta=\frac12-\frac{\epsilon}{2},\qquad
       0<\epsilon<\frac{1/4-\delta_+}{4}.
$$
**候选定理。** 若 Comparator C 失败，则存在一条实际磁切线 $Z$，对每个充分大的实数 $T$，有整数
$0\le j\le \lceil(\log T)/2\rceil+3$ 及
$R\in\{Te^j/2,Te^j,2Te^j\}$，使
$$
 \boxed{\qquad
    \int_{-j-2}^{-j+1} B_{\sigma_t Z}(R)\,dt\ \ge R^{-\theta}.
 \qquad}                                                             \tag{1}
$$
因此，只要存在无穷大的 $T$ 使全部实际切线在 $T/2\le R\le 2e^4T^{3/2}$ 内一致有 $B_X(R)\le C_0 R^{-1/2}$，就可得 C。也允许对每条 $Z$ 分别选无穷列，只要求该轨道上的 (1) 左边有 $O_Z(R^{-1/2})$ 上盖，$j$ 仍取所列全部整数。

这里允许每个待测切线的全锥模期望未知，允许固定正的全锥极限进入上盖假设的检验。固定切线上由前稿 $P_y=0$ 得 $k_X^+(R)=-h(X)/(8R)$，故 $B_X(R)=h(X)/(16R)$。只需达到这一收敛阶数的一半，且在上述稀疏组段上即可。不从模单调性假设任何幂次。

## 2　把输出质量写成截面导数

单个固定场 $W$ 上取[输运稿](currenttransport.md)的直积分，仍记 $H=2M^2/x,\ Q=x\Lambda^2/2,\ C=i[H,Q]$，$u=F_W(0)$，$\|u\|=1$。定义
$$
    b=1+y^2,\qquad \chi_y=e^{iyH/4}u,\qquad
    T_W(y)=\langle\chi_y,Q\chi_y\rangle,\qquad
    q_W=L'_W(0)=(h(W)-1)/2 .
$$
有
$$
     H[u]=2q_W,\qquad T_W(y)=bq_W/2-2P_y(W),\qquad
     T'_W(y)=-C[\chi_y]/4 .
$$
第二式在单条线段公式中取 $4l=x$ 即得，参考质量导数贡献 $bq_W$，实际贡献 $2T_W$。最后一式先对 $\chi_y$ 微分。局部 $y$ 紧段上由[复高斯长度域 (3)](anglegap.md)及其 Cauchy 导数界，$Q\chi_y$ 与质量微分的配对可直接计算，因为 $x$ 系数消去热参数的 $1/x$。再按输运稿 (2) 的一阶型解释。特别 $k^+(R)$ 在有限正截面实解析。

取 $X=\sigma_{\frac12\log b}W$。在 $W$ 的质量坐标中 $H_X=bH,\ Q_X=Q/b$，按时间、长度相反单位换元，磁单位的共同因子由分母消去。$F_X(y)/\sqrt{N_X(y)}$ 便对应 $e^{iyQ/b}\chi_y$。在全内部空间使用二次相位公式，得
$$
 \begin{aligned}
 \mathscr M_{\sigma_{\frac12\log b}W}(y)
    &= 2bq_W-4y T'_W(y)+\frac{4y^2}bT_W(y)\\
    &= 2q_W+8yP_y'(W)-\frac{8y^2}b P_y(W)\\
    &= -1+\frac{h(W)}b+\frac{4y}b k_W^+(y/2)
                               +2y^2(k_W^+)'(y/2).
 \end{aligned}                                                       \tag{2}
$$
这里撇号分别对 $y$ 和截面半径求导，**求导时 $W$ 固定**。末式使用 $P_y(W)=y k_W^+(y/2)/2+h(W)/8$。截锥公式中的荷非负，故 $k_W^+(R)\le h(W) R/2$，于是
$$
         \mathscr M_{\sigma_{\frac12\log b}W}(y)
                      \le C+2y^2(k_W^+)'(y/2).
                                                                    \tag{3}
$$
不能直接在移动窗定理中将最后一项按 $y$ 积掉。那里的 $W$ 也随 $y$ 走。

## 3　把起点放宽一倍

取移动窗定理的 $Z$，$\lambda=1/2+\epsilon$。让 $Y$ 在 $[T,2T]$ 变化，对该定理的所有允许 $j$ 之并集求和。每个 $Y$ 至少有一项严格大于一，故
$$
 \log 2 \le \sum_{j=0}^{\lceil(\log T)/2\rceil+3}
     \int_T^{2T}\frac{dY}{Y}\,(Y e^j)^{-\lambda}
     \int_{Ye^j}^{Ye^{j+1}}\mathscr M_{\sigma_{\frac12\log b_Y}Z}(y)
                      \frac{dy}{y},\qquad b_Y=1+Y^2.
$$
对固定 $j$ 写 $r=Te^j$，在二重积分中换元
$$
        (Y,y)\mapsto (t,y),\quad t=\tfrac12\log(b_Y/b_y),
      \qquad dY/Y=(1+Y^{-2})\,dt\quad(y\text{ 固定}).
$$
所得区域包含于 $-j-2\le t\le-j+1,\ r\le y\le 2er$。此时 (3) 的 $W=\sigma_t Z$，能在固定 $t$ 时按截面积分。所有增量非负，放大积分域后该项至多
$$
   C r^{-\lambda}
     +C r^{1-\lambda}\int_{-j-2}^{-j+1}
                    [k_{\sigma_tZ}^+(4r)-k_{\sigma_tZ}^+(r/2)]\,dt .
$$
常数项之和趋零。方括号恰为三个连续二倍段的增量，故某个 $j$ 的某一段 $R$ 上，积分至少为
$c R^{-1/2+\epsilon}/\log T$。对充分大的 $T$，这给 (1)。

**尚缺。** 有限极限只给各切线上的 $\sum_{n\ge0} B_X(2^n)<\infty$，与 (1) 可以相容。要求上盖的对象已经是同一高度两枚嵌套截锥的正差。直接用楔上界给 $O(R)$，离所需 $O(R^{-1/2})$ 仍远。此处未由有限性或可和性推断幂收敛。
