# 不含剪切谱系数的低动量比较

ising-02，Lacia。取本端[指数项扣除 (1)–(7)](../infinite/free.md)、[完整换轴 (3)](../balance/vector.md)、[角压力](score.md)、[角乘子循环压缩](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)及其候选上游。在采用压力的有限窗传递时，允许[回归测度](../balance/return.md)总质量无穷。有限剪切谱的不变概率可直接取常中心窗。下文所有剪切列和迹列同时按 $\|d\|=1$ 重标，故 $Z=c/\lambda$，$c=\sigma d$，$\sigma=\sqrt{\pi/2}$，$B\le\pi^2/4$。不要求 $Cd=0$ 或 $Cv_1$ 为向量。

## 结论

记 $R_p=\mathscr R(p)$，$U_p=R_p N_p$，$H_p=\mathsf M^2+p^2$，
$$
  F_p=p^{-2}H_p U_p,\qquad
         R_p F_p=p^{-2}H_p N_p .
$$
这是物理质量一阶图 $\mathcal V$ 的反对偶中的向量。令 $D_\lambda=\lambda\partial_\lambda$ 作用在正长度部分。设测试 $X$ 支在 $0\le\lambda\le L$，$L\ge1$，有
$$
          \|X\|_{\mathcal V}+\|D_\lambda X\|_2\le1 .
$$
允许有零长度分量。写 $\mathfrak r$ 为横反射，$\rho(dy)=\langle d,\nu(dy)d\rangle$ 为无量纲位置角边缘。则
$$
 \boxed{\quad
    |\langle X,F_p-\mathfrak r R_pF_p\rangle|
        \le C_L\big(\sqrt p+\epsilon(2Lp)\big),\qquad
     \epsilon(a)^2=\int y^2\min(1,a^2y^2)d\rho(y)
       \quad(0<p\le1).
     \quad}                                                        \tag{1}
$$
$C_L$ 仅依赖于 $L$，特别与单个剪切偏振的谱量无关。这是 [08 质量带 (5)–(6)](../../20261211-ising-c4-08-even-spectrum/residue/band.md#质量窗给任意阶长度尾)的另一种紧长度测试估计。新用处是在改变模型且剪切谱没有统一上盖时仍可以比较两侧。

## 真实位置一侧

选光滑实窗 $\chi(\lambda)$ 于 $[0,L]$ 的邻域恒一、支在 $[0,2L]$，零点也取一。记
$$
              g_p(x)=p^{-2}(1-e^{-ipx}-ipx)-x^2/2 .
$$
有 $|g_p(x)|\lesssim x^2\min(1,p|x|)$，$|g'_p(x)|\lesssim |x|\min(1,p|x|)$。按 $\nu(y)=0,\nu(y^2)=1$，
$$
        \chi\big(N_{-p}/p^2-\lambda c/2\big)
                   =\chi\,\sigma\lambda^{-1}\nu(g_p(\lambda y))d
$$
正轴成立，零长度上补零。此式的图范数受 $C_L\epsilon(2Lp)$ 控制。具体地，在 $\lambda\le2L$，$\nu(g_p(\lambda y))d$ 的普通范数以及角梯度的均方根至多 $C\lambda^2\epsilon(2Lp)$，前者由带 $|y|$ 权的条件 Cauchy，后者直接由 $\lambda g'_p$ 的二次范数。长度导数有 $C\lambda\epsilon(2Lp)$ 上盖，因为 $\nu(|y|^2)=1$。由[循环压缩 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)得图界，零端截断误差也趋零。若先截断 $y$，无穷端只用二阶矩与所列导数上盖即可。于是
$$
   \left|\langle X,\mathfrak r R_pF_p\rangle
           -\tfrac12\langle X,H_p(\chi\lambda c)\rangle\right|
                    \le C_L\epsilon(2Lp).                           \tag{2}
$$
这里 $\mathfrak r N_p=N_{-p}$，且在图配对的第二槽中乘 $\chi$ 不改变值，因为质量型在两个正距分离的长度带上为零。[长度二重对易子](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)的局部化也可直接用 $\kappa$ 的光滑函数，对包含零长度的带同样成立。

## 剪切项的统一上盖

记 $A,C$ 为角算子和联络，$T=iC$，$H_A=A-1/4$，$\mathcal V_A=\operatorname{Dom}\sqrt A$。沿用[指数项扣除](../infinite/free.md)，$\phi(\lambda)=\sqrt2 e^{-\lambda}$，中心窗 $h=h_n$，$v_h=h v_1=w_h+\phi c_h$。有绝对常数上盖
$$
  \limsup_n\left(
     \|w_h\|_{L^2(\mathcal V_A)}+\|D_\lambda w_h\|_2
        +\|H_A c_h\|_{\mathcal V_A^*}+\|T c_h\|_{\mathcal V_A^*}
            \right)\le C.                                         \tag{3}
$$
这里不使用 $c_h$ 的范数。核验常数时，先用该稿 (3)–(4) 的一维右逆，右端极限 $2b_* c-2U_1$ 有绝对上盖，故 $w_h,D_\lambda w_h$ 的底范数有绝对上盖。该稿 (5)–(6) 中 $\mathcal R v_h\to2U_1$，$W_0(v_h)\to B/2$，吸收 $\|\sqrt A w_h\|\,\|(D_\lambda+1/2)w_h\|$ 即得角图上盖。该稿 (7) 只用 $H_A,T$ 从 $\mathcal V_A$ 到对偶的有界性，算子范数受绝对常数控制。后者因 $|C(a,a)|\le\|a\|\|\sqrt A a\|$ 及极化而成立。故得 (3)。对有限概率也可令 $h=1$，右逆和吸收估计不变。

以下说明局部图控制。由[真长度联络 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)的符号界和长度乘子型估计，测试 $X$ 满足
$$
         \|\mathbf1_{0<\lambda\le L}X\|_{L^2(\mathcal V_A)}\le C_L .
                                                                    \tag{4}
$$
具体取 $f_\delta=\lambda\chi(\lambda)\chi_\delta(\lambda)$，其中 $\chi_\delta$ 在 $\lambda<\delta$ 取零、$\lambda>2\delta$ 取一且对数导数有统一上界。因 $f_\delta,f'_\delta$ 有统一上盖，$\|\mathsf M(f_\delta X)\|\le C_L$，可由径向二重对易子或[乘子图估计](gap.md#角型的一阶对易子)证明。在对数长度上用 $\|\sqrt A a\|\le\sqrt{P(\xi)(a,a)}+|\xi|\|a\|$，第二项积分只需 $\|(D_\lambda+1/2)(\chi\chi_\delta X)\|$。让 $\delta\downarrow0$ 即得 (4)。

## 消去发散的指数项

令 $V_p$ 为正倍率伸缩，长度上 $V_p f(\lambda)=p f(p\lambda)$，质量上 $V_p f(m)=f(m/p)$。先在动量一使用中心窗。由[完整换轴 (3)](../balance/vector.md)，
$$
        h F_1=\tfrac12 H_1\lambda^2(h Z-v_h)+h(v_1-2v'_1) .
$$
将此式作用 $V_p$，中心窗也随之搬运。$V_p H_1\lambda^2=H_p\lambda^2 V_p$。由[中心截断的径向微分](../infinite/cutoff.md#径向微分和方程)，
$$
     h(v_1-2v'_1)=-(1+2D_\lambda)v_h-2\dot h v_1 .
$$
最后一项底范数趋零，因为 $\|\dot h\|_{L^2(m)}\to0$ 且单条切线的 $v_1$ 范数一致有界。对每个固定 $p$、每个固定模型，左端 $V_p h F_1$ 在图对偶中趋 $F_p$，因中心乘子与质量对易，且 $h\to1$ 有界逐点。$V_p h Z$ 在乘 $\chi\lambda^2$ 后也在图中趋 $\chi\lambda c$，因 $V_p Z=Z$，搬运后的中心乘子仍与质量对易。先作这个极限，后面取模型族比较时不要求中心窗误差统一。

考察 $v_h$ 中的 $w_h$。在 $X$ 的配对中，$\|\chi\lambda^2 V_p w_h\|_{\mathcal V}$ 和 $\|(1+2D_\lambda)V_p w_h\|_2$ 的上极限均受 $C_L\sqrt p$ 控制。第二项直接由 (3)，第一项的质量型用
$$
      \|\mathsf M(\lambda f)\|\le
         \|\sqrt A f\|+\|(D_\lambda+1/2)f\|,
                       \qquad f=\chi\lambda V_p w_h .
$$
此式见[指数项稿末段](../infinite/free.md)，也可从对数长度符号逐频率积分得到。乘 $\lambda$ 使去小端截断时图误差趋零。

剩下的 $\phi c_h$ 项必须合并。令 $b=V_p(\phi c_h)$，则
$$
     \tfrac12 H_p\lambda^2 b+(1+2D_\lambda)b
       =\frac{p\phi(p\lambda)}2
             \big(H_A c_h+(1+2p\lambda)T c_h\big) .                 \tag{5}
$$
由联络型直接展开，$-D_\lambda^2+D_\lambda+p^2\lambda^2$ 消去径向指数。等式先在正长度紧带按型成立。对 $X$ 作全局配对时，可先给 $\lambda^2 b$ 乘 $\chi\chi_\delta$ 再用局部式。小端图误差趋零，因为 $c_h\in\mathcal V_A$ 对固定 $h$ 有限且 $\lambda^2 b$ 在小端二次消失。展开截断导数所给的底向量和角型对偶在 $[\delta,2\delta]$ 上逐点范数受 $C_{h,p}$ 控制，配对误差由 (4) 消失。大端用 $X$ 的支撑和 $\chi$ 在邻域取一。这样不需要去掉 $X$ 自身的零端。由 (3)–(4)，(5) 右端与 $X$ 的配对在 $h\to1$ 后至多 $C_L p$。于是
$$
       \left|\langle X,F_p\rangle-
              \tfrac12\langle X,H_p(\chi\lambda c)\rangle\right|
                                      \le C_L\sqrt p .
$$
合并 (2) 即证 (1)。

## 所需的二阶矩一致紧性

从[角压力 (4)](score.md#在二原子图中计算)只取 $a=1$，这条配对本身对所有角概率成立。令 $Z(b)=\int (b-iy)^{-1}d\rho(y)$，$b>0$。有
$$
   \frac{2}{b\sigma^2}
      \langle\sigma\lambda e^{-b\lambda}d,W\rangle_{\mathcal V}
       =3-4b Z(b)-(b^2-1)Z'(b) .                                   \tag{6}
$$
在该式中 $Z(b)$ 是标量函数，区别于无括号的接触波 $Z$。确实取 $F=\lambda^2 e^{-b\lambda}$，先作两端截断。图收敛和去截断与[复有理窗 (2)](tilt.md#复有理窗)相同。对每个 $y$ 的积分为
$$
    (y^2-1)h_b-\big(b(y^2-1)/2+iy\big)h_b^2
          =3b/2+iy-2b^2 h_b+b(b^2-1)h_b^2/2,
             \qquad h_b=(b-iy)^{-1} .
$$
现在用 $\int y\,d\rho=0$ 和 $Z'=-\int h_b^2d\rho$。测试的图范数平方为 $\sigma^2(b^{-3}+5b^{-1})/4$，故 (6) 右端在 $b\ge1$ 有 $C b^{-3/2}\|W\|_{\mathcal V}$ 上盖。

令 $Z_0=(b+2)/(b+1)^2$。它使 (6) 右端为零。将 (6) 右端乘 $1-b^2$，所得为 $((b^2-1)^2(Z-Z_0))'$。从一积分并在 $b\ge2$ 除去因子，得到
$$
        |Z(b)-Z_0(b)|\lesssim b^{-5/2}\|W\|_{\mathcal V}.
$$
由偶性及单位二阶矩，
$$
    \epsilon(1/b)^2\le
       2\int\frac{y^4}{b^2+y^2}d\rho(y)
       =2(1-b^2(1-b Z(b)))
       \lesssim b^{-1}+\sqrt b\,\|W\|_{\mathcal V}.                 \tag{7}
$$
因此在任何 $\|W\|_{\mathcal V}\to0$ 的模型序列上，(1) 中右端在先取序列上极限、再送 $p\downarrow0$ 时为零。另一方面 $Z(1)\to3/4$，所以由 $|y|\ge2y^2/(1+y^2)$ 得 $\liminf B\ge\pi^2/8$。
