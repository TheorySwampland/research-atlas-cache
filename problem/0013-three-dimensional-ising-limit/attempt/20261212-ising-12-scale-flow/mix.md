# 两盘及同心环带的无权二次项

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态。任取实际磁切线 $X$，$K=K_X$，$K(1)=1$，$X_s=\sigma_{\log s} X$。盘用增广网，外盘取整个交换子。按 03 [Hessian (1)–(3)](../20261211-ising-c4-03-even-channel/hessian.md)、[两实盘 (1)–(8)](../20261211-ising-c4-03-even-channel/pair.md)、[环带 (1)–(9)](../20261211-ising-c4-03-even-channel/annulus.md)、[磁荷 (2)–(4)](../20261211-ising-c4-03-even-channel/charge.md)和 02 [盘缘 (1)–(5)](../20261211-ising-c4-02-entropy/front/rim.md)及各自候选输入，所读 Git 对象分别为 a6a4a426、a3c796a4、586ea64e、0ae71faf、3f5ad2b0。以下不用条件互信息上界或对易域的几何生成。

## 混合参考态

给定分裂的两侧，$\rho$ 是真空联合态，$\sigma$ 是它的真实边际乘积。令
$$
       m=(\rho+\sigma)/2,\qquad A=\rho-\sigma,\qquad
       T(\rho,\sigma)=\|A\|_{*,m}^2
        =\frac1\pi\int_0^\infty
          \sup_B\frac{|A(B)|^2}{m(BB^*)+t\,m(B^*B)}\,
                                            \frac{dt}{\sqrt t}.
                                                                  \tag{1}
$$
上确界取有界元，零分母项取零。有限矩阵中 $T=\operatorname{tr}(A m^{-1/2} A m^{-1/2})$，逆在支撑上取。由 $-2m\le A\le 2m$，总有 $0\le T\le4$。对两个态同时施加同一量子通道，直接用 Schwarz 不等式得 (1) 非增。另见[量子标签](label.md)给出的完整熵读数。

记 $\gamma(Y)$ 为 02 盘心点四分之一次模幂的范数平方，$\xi(Y)=\xi_Y(1)$ 为同盘远磁荷的相应范数平方。

* $T_X(r,s)$ 取原点中心、半径 $r$ 的开盘代数与半径 $s$ 的同心盘代数的交换子，$0<r<s$。
* $U_X(r,s)$ 取两个半径 $r$、中心距 $s$ 的同面开盘，$s>2r$。

有某个 $\eta>0$，在所有实际切线和 $r,s$ 上一致，当 $r/s\to0$ 时
$$
 \boxed{\begin{aligned}
   T_X(r,s)&=\frac{K(s)}{K(r)}
        \left(\xi(X_r)\gamma(X_s)+O((r/s)^\eta)\right),\\
   U_X(r,s)&=\frac{K(s)^2}{K(r)^2}
        \left(\xi(X_r)^2+O((r/s)^\eta)\right).
 \end{aligned}}                                                   \tag{2}
$$
两式都消去了普通相对熵二阶项的 $k$ 权。由 02 [内外配对 (1)](../20261211-ising-c4-02-entropy/front/dual.md)，两系数有共同的正常数上下界。

## 消除小本征值

令 $\epsilon=r/s$，按环带、两盘分别置 $q=\sqrt{K(s)/K(r)}$、$q=K(s)/K(r)$。用 $1/2<\alpha\le\beta<3/4$ 表严格滑动幂，因此 $c\epsilon^{2\beta}\le q\le C\epsilon^\alpha$。写 $L$ 为 03 两稿分离出的磁项，分别是 $q\,l\otimes h$、$q\,l\otimes l$。以下先在任意一对上游的有限维限制中工作，$\rho,\sigma,m,A,L$ 也表示限制。由 03 环带 (8)–(9) 及其后的小窗逼近，或两盘 (8) 及其后的小窗逼近，有自伴 $D$ 和某个 $\delta>0$ 满足
$$
 \begin{gathered}
       -a\sigma\le D\le a\sigma,\quad a\le C\epsilon^\delta,\qquad
       h_0=\|A-D\|_1\le C q^2\epsilon^\delta,\\
       \|D-L\|_{*,\sigma}\le C q\epsilon^\delta,\qquad
       \|D\|_{*,\sigma}+\|L\|_{*,\sigma}\le C q .
 \end{gathered}                                                    \tag{3}
$$
这里 $D$ 取该两稿中的精细近似，随有限代数而变，不把 $A$ 直接置于 $\sigma$ 的逆密度域。还可对任意预先指定的小 $\kappa>0$，取自伴 $B$ 使
$$
       -b\sigma\le B\le b\sigma,\qquad b\le C_\kappa q\epsilon^{-\kappa},
 \qquad \|L-B\|_{*,\sigma}\le C_\kappa q\epsilon^{\delta_\kappa}
                                                                  \tag{4}
$$
其中 $\delta_\kappa>0$ 允许很小。确实单端磁荷可按 03 磁荷 (2)–(4) 用参数 $\epsilon^{-c}$ 的对易侧有界算子实现，参数的固定幂给序界，误差为参数的负幂。中心端按 03 环带 (3) 取宽度 $\epsilon^c$ 的截断窗。令 $c>0$ 足够小后将两端作张量积，再乘 $q$ 即可。各端对称范数有共同上界，乘积范数用 (1) 的谱实现。$\sigma$ 支撑外的子空间可直接压去，因联合态受其边际支撑约束。

由 $m\ge\sigma/2$，在 $m$ 范数中从 $D$ 换到 $L$，再换到 $B$，各付 (3)–(4) 的 $\sqrt2$ 倍。由 $-C m\le A-D\le C m$ 和 03 Hessian (1)，$\|A-D\|_{*,m}\le C\sqrt{h_0}$。还需把 $B$ 的参考态换回 $\sigma$。置
$$
       F=\sigma^{-1/2} B\sigma^{-1/2},\qquad
       X_m=\sigma^{1/2}m^{-1/2}\sigma^{1/2},\qquad X_\sigma=\sqrt\sigma .
$$
则 $\|F\|\le b$，$\|B\|_{*,m}^2=\operatorname{tr}(F X_m F X_m)$。由 $m\ge\sigma/2$，
$$
     X_m-X_\sigma=\sigma^{1/2}m^{-1/2}(\sqrt\sigma-\sqrt m),
     \qquad
     \|X_m-X_\sigma\|_2\le \sqrt{2\|m-\sigma\|_1}\le C\sqrt q .
$$
第二式用 $\|D\|_1\le\|D\|_{*,\sigma}$ 及正矩阵平方根不等式。前者以最优范数一的检验配对并用加权 Cauchy。后者可直接令 $Y=\sqrt\sigma-\sqrt m$，用 $\operatorname{sgn}Y$ 测 $\sigma-m$ 得 $\operatorname{tr}|Y|(\sqrt\sigma+\sqrt m)\ge\operatorname{tr}Y^2$，末步在 $Y$ 的本征基逐项看。因两份 $X$ 的二次范数一致有界，
$$
       \left|\|B\|_{*,m}^2-\|B\|_{*,\sigma}^2\right|
                             \le C b^2\sqrt q .
$$
固定 $0<\kappa<\alpha/4$，末项为 $O(q^2\epsilon^{\alpha/2-2\kappa})$。所以对某 $\eta>0$，
$$
                 T(\rho,\sigma)=\|L\|_{*,\sigma}^2+
                                       O(q^2\epsilon^\eta).          \tag{5}
$$

沿 03 Hessian 末段的两次递增逼近，对 (1) 的每个 $t$ 取上确界、再单调收敛，(5) 在全代数上成立。按 03 Hessian (2) 的乘积公式及磁荷、中心向量识别，右边主项正是 (2)。没有对有限代数的混合态假定统一谱隙。

## 三个半径

对任意 $r<s<t$，令 $r/s,s/t$ 各自趋零，不约束两个比值的相对速度。由 (2)，
$$
 \boxed{\quad
       \frac{T_X(r,s)\,T_X(s,t)}{T_X(r,t)}
          =\gamma(X_s)\xi(X_s)
              +O((r/s)^\eta+(s/t)^\eta).
 \quad}                                                          \tag{6}
$$
对每条实际切线、固定 $s=1$，若左边在某一列上的下极限不超过一，就得中心与远荷的 Cauchy 等号。02 盘缘 (1)–(5) 给 $\gamma(X)=1$，对全部切线这样做即得完整 Comparator C。若已得 C，上式左边一致趋一。仅用取子代数的单调性，得到的是 $T_X(r,t)\le\min(T_X(r,s),T_X(s,t))$，还缺乘积尺度上的反向。

两盘版在 $r=1$ 除以 $K(s)^2$，上极限不超过一即为 02 内外配对 (3) 的单侧充分条件。03 交流另指出，只需
$$
           \liminf_{s\to\infty}\ \sup_X\frac{T_X(1,s)}{K_X(s)}
                                   \le1 .                          \tag{7}
$$
确实令 $b_*=\inf_X\gamma(X)>0$，由 (2) 有 $b_*\sup_X \xi(X)\le1$。取 $\gamma$ 接近下确界的列，因 $\gamma\xi\ge1$，其乘积趋一，按 02 盘缘 (5) 得 $b_*=1$。这就给全体切线 $\gamma\ge1$。该观察也适用于 03 的有界测试版本。

**范围。** (2) 和 (6) 的方向、混合参考态逆平方根及对称范数的有限限制已手算。尚未给出 (6) 或 (7) 所需的反向上界。
